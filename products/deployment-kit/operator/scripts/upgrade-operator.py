"""Stage an upgrade from a published SkLC Operator release."""

import argparse
import hashlib
import json
import re
import shutil
import subprocess
import tempfile
from pathlib import Path, PurePosixPath
from urllib.parse import quote
from zipfile import BadZipFile, ZipFile

UPSTREAM = "Code-dot-mil/SkLC"
MANIFEST = "kit-managed-files.json"


def download(tag: str, directory: Path) -> Path:
    endpoint = f"repos/{UPSTREAM}/releases/tags/{quote(tag, safe='')}"
    release = json.loads(subprocess.check_output(["gh", "api", endpoint]))
    if release["draft"] or release["tag_name"] != tag:
        raise ValueError(f"Expected a published release for {tag}")
    name = f"deployment-kit-operator-{tag[1:]}.zip"
    assets = [asset for asset in release["assets"] if asset["name"] == name]
    digest = assets[0].get("digest") if len(assets) == 1 else None
    if not digest or not re.fullmatch(r"sha256:[0-9a-f]{64}", digest):
        raise ValueError(f"Expected one {name} asset with a GitHub SHA-256 digest")
    subprocess.run(
        ["gh", "release", "download", tag, "--repo", UPSTREAM, "--pattern", name, "--dir", str(directory)],
        check=True,
    )
    archive = directory / name
    with archive.open("rb") as stream:
        actual = hashlib.file_digest(stream, "sha256").hexdigest()
    if f"sha256:{actual}" != digest:
        raise ValueError(f"Checksum mismatch for {name}")
    return archive


def read_manifest(contents: bytes) -> dict[str, str]:
    files = json.loads(contents)
    if not isinstance(files, dict) or "VERSION" not in files or "scripts/upgrade-operator.py" not in files:
        raise ValueError("Invalid Operator file manifest")
    for name, digest in files.items():
        path = PurePosixPath(name)
        parts = tuple(part.casefold() for part in path.parts)
        if (
            not parts or path.is_absolute() or path.as_posix() != name
            or ".." in parts or ".git" in parts or "\\" in name or ":" in name
            or parts[0] in {"skills", "evidence", ".exchange", MANIFEST}
            or not isinstance(digest, str) or not re.fullmatch(r"[0-9a-f]{64}", digest)
        ):
            raise ValueError(f"Invalid Operator manifest entry {name!r}")
    if len({name.casefold() for name in files}) != len(files):
        raise ValueError("Operator manifest contains paths that differ only by case")
    return files


def write_file(root: Path, name: str, data: bytes) -> None:
    path = root / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)


def prepare_upgrade(root: Path, archive: Path, version: str, staging: Path) -> tuple[bytes, list[str]]:
    before = staging / "before"
    after = staging / "after"
    manifest = root / MANIFEST
    if manifest.is_symlink() or not manifest.is_file():
        raise ValueError(f"An installed Operator kit with {MANIFEST} is required")
    installed_manifest = manifest.read_bytes()
    installed = read_manifest(installed_manifest)
    conflicts = []

    with ZipFile(archive) as kit:
        paths = kit.namelist()
        if len(set(paths)) != len(paths):
            raise ValueError("Operator archive contains duplicate paths")
        incoming_manifest = kit.read(MANIFEST)
        incoming = read_manifest(incoming_manifest)
        if kit.read("VERSION").decode().strip() != version:
            raise ValueError("Operator VERSION does not match the requested release tag")

        for name in sorted(installed.keys() | incoming.keys()):
            path = root / name
            if path.is_symlink() or any(parent.is_symlink() for parent in path.parents if parent != root):
                raise ValueError(f"Kit path contains a symbolic link: {name}")
            if path.exists() and (name not in installed or not path.is_file()):
                raise ValueError(f"Kit path collides with a client-owned file or directory: {name}")
            local = path.read_bytes() if path.is_file() else None
            local_hash = hashlib.sha256(local).hexdigest() if local is not None else None
            base_hash = installed.get(name)
            target_hash = incoming.get(name)
            target = kit.read(name) if target_hash is not None else None
            if target is not None and hashlib.sha256(target).hexdigest() != target_hash:
                raise ValueError(f"Archive file does not match its manifest: {name}")

            if target_hash == base_hash or target_hash == local_hash:
                continue
            if local_hash != base_hash:
                conflicts.append(name)
            if local is not None:
                write_file(before, name, local)
                shutil.copymode(path, before / name)
            if target is not None:
                write_file(after, name, target)
                if local is not None:
                    shutil.copymode(path, after / name)

    write_file(before, MANIFEST, installed_manifest)
    write_file(after, MANIFEST, incoming_manifest)
    patch = subprocess.run(
        ["git", "diff", "--no-index", "--binary", "--no-renames", "--no-color",
         "--no-ext-diff", "--src-prefix=a/", "--dst-prefix=b/", "--", "before", "after"],
        cwd=staging, capture_output=True,
    )
    if patch.returncode not in (0, 1) or (patch.returncode == 1 and not patch.stdout):
        raise ValueError(f"Could not prepare the upgrade patch: {patch.stderr.decode(errors='replace').strip()}")
    return patch.stdout, conflicts


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tag", required=True, help="Exact published SkLC tag, such as v1.4.0")
    parser.add_argument("--apply", action="store_true", help="Stage the reviewed upgrade in Git")
    args = parser.parse_args()
    identifier = r"[0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*"
    if not re.fullmatch(rf"v[0-9]+\.[0-9]+\.[0-9]+(?:-{identifier})?(?:\+{identifier})?", args.tag):
        parser.error("provide an exact SkLC release tag")

    root = Path(__file__).resolve().parents[1]
    try:
        top = subprocess.check_output(["git", "rev-parse", "--show-toplevel"], cwd=root, text=True).strip()
        if Path(top).resolve() != root:
            raise ValueError("Install the Operator kit at the root of its Git checkout")
        if subprocess.check_output(["git", "status", "--porcelain", "--untracked-files=all"], cwd=root):
            raise ValueError("Start from a clean checkout")
        with tempfile.TemporaryDirectory(prefix="operator-upgrade-") as temporary:
            staging = Path(temporary)
            archive = download(args.tag, staging)
            patch, conflicts = prepare_upgrade(root, archive, args.tag[1:], staging)
        if patch:
            command = ["git", "apply", "-p2", "--index", "--whitespace=nowarn"]
            if not args.apply:
                command.append("--check")
            subprocess.run(command, cwd=root, input=patch, check=True)
    except (OSError, KeyError, ValueError, BadZipFile, subprocess.CalledProcessError) as error:
        parser.exit(1, f"Upgrade stopped: {error}\n")

    if conflicts:
        print("The operator and the release changed these files differently:")
        for name in conflicts:
            print(f"  {name}")
    if not patch:
        print(f"The installed kit already matches {args.tag}.")
    elif args.apply:
        print(f"Staged {args.tag}. Review git diff --cached before committing.")
        if conflicts:
            print("The release versions of the listed paths are staged. Keep, restore, or edit them before committing.")
    else:
        print("No changes staged. Run with --apply to stage the release for review.")


if __name__ == "__main__":
    main()

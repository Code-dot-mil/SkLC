"""Stage an upgrade from a published SkLC Operator release."""

import argparse
import hashlib
import json
import re
import subprocess
import tempfile
from pathlib import Path, PurePosixPath
from urllib.parse import quote
from zipfile import BadZipFile, ZipFile

UPSTREAM = "Code-dot-mil/SkLC"
MANIFEST = "operator-manifest.json"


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


def stage_upgrade(root: Path, archive: Path, version: str, staging: Path) -> bool:
    before = staging / "before"
    after = staging / "after"
    manifest = root / MANIFEST
    if manifest.is_symlink() or not manifest.is_file():
        raise ValueError(f"An installed Operator kit with {MANIFEST} is required")
    installed_manifest = manifest.read_bytes()
    installed = read_manifest(installed_manifest)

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
            if name in installed:
                if not path.is_file() or hashlib.sha256(data := path.read_bytes()).hexdigest() != installed[name]:
                    raise ValueError(f"Installed kit file was modified or removed: {name}")
                write_file(before, name, data)
            elif path.exists():
                raise ValueError(f"New kit file would overwrite a client path: {name}")
            if name in incoming:
                data = kit.read(name)
                if hashlib.sha256(data).hexdigest() != incoming[name]:
                    raise ValueError(f"Archive file does not match its manifest: {name}")
                write_file(after, name, data)

    write_file(before, MANIFEST, installed_manifest)
    write_file(after, MANIFEST, incoming_manifest)
    # Git checks the complete patch before applying it to the checkout and index.
    patch = subprocess.run(
        ["git", "diff", "--no-index", "--binary", "--no-renames", "--no-color",
         "--src-prefix=a/", "--dst-prefix=b/", "--", "before", "after"],
        cwd=staging, capture_output=True,
    )
    if patch.returncode == 0:
        return False
    if patch.returncode != 1 or not patch.stdout:
        raise ValueError(f"Could not prepare the upgrade patch: {patch.stderr.decode(errors='replace').strip()}")
    subprocess.run(
        ["git", "apply", "-p2", "--index", "--whitespace=nowarn"],
        cwd=root, input=patch.stdout, check=True,
    )
    return True


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tag", required=True, help="Exact published SkLC tag, such as v1.4.0")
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
            changed = stage_upgrade(root, archive, args.tag[1:], staging)
    except (OSError, KeyError, ValueError, BadZipFile, subprocess.CalledProcessError) as error:
        parser.exit(1, f"Upgrade failed: {error}\n")

    if changed:
        print(f"Staged {args.tag}. Review git diff --cached before committing.")
    else:
        print(f"The installed kit already matches {args.tag}.")


if __name__ == "__main__":
    main()

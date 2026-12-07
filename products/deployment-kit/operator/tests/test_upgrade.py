import hashlib
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path
from zipfile import ZipFile

import pytest

SCRIPT = "scripts/upgrade-operator.py"
MANIFEST = "operator-manifest.json"


def kit_files(version, script, wheel):
    managed = {"VERSION": f"{version}\n".encode(), SCRIPT: script, wheel: b"\0wheel"}
    manifest = {name: hashlib.sha256(data).hexdigest() for name, data in managed.items()}
    return {
        **managed,
        MANIFEST: json.dumps(manifest).encode(),
        "skills/starter/SKILL.md": f"starter {version}".encode(),
        "evidence/starter/adjudication.json": f"report {version}".encode(),
    }


@pytest.fixture
def instance(tmp_path, monkeypatch):
    consumer = tmp_path / "consumer"
    consumer.mkdir()
    script = (Path(__file__).resolve().parents[1] / SCRIPT).read_bytes()

    def git(*args):
        return subprocess.check_output(["git", "-C", str(consumer), *args])

    git("init", "-q")
    git("config", "user.name", "Test")
    git("config", "user.email", "test@example.invalid")
    git("config", "commit.gpgsign", "false")

    for name, data in kit_files("1.1.0", script, "assessment/old.whl").items():
        path = consumer / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)
    (consumer / "client-config").write_text("A client setting")

    def commit():
        git("add", "-A")
        git("commit", "-qm", "Record instance")

    commit()

    release = tmp_path / "deployment-kit-operator-1.2.0+build.2.zip"
    incoming = kit_files("1.2.0+build.2", script + b"\n# New upgrader version\n", "assessment/new.whl")
    incoming["skills/new-starter/SKILL.md"] = b"A new bundled starter"
    with ZipFile(release, "w") as archive:
        for name, data in incoming.items():
            archive.writestr(name, data)

    # Simulate the public release metadata and download boundary only.
    binary = tmp_path / "bin"
    binary.mkdir()
    gh = binary / "gh"
    gh.write_text(
        f"#!{sys.executable}\n"
        """import json, os, shutil, sys
from pathlib import Path

archive = Path(os.environ["RELEASE_ARCHIVE"])
if sys.argv[1] == "api":
    print(json.dumps({
        "tag_name": "v1.2.0+build.2",
        "draft": False,
        "assets": [{"name": archive.name, "digest": os.environ["RELEASE_DIGEST"]}],
    }))
elif sys.argv[1:4] == ["release", "download", "v1.2.0+build.2"]:
    directory = Path(sys.argv[sys.argv.index("--dir") + 1])
    shutil.copyfile(archive, directory / archive.name)
else:
    sys.exit(1)
"""
    )
    gh.chmod(0o755)
    monkeypatch.setenv("RELEASE_ARCHIVE", str(release))
    monkeypatch.setenv("RELEASE_DIGEST", "sha256:" + hashlib.sha256(release.read_bytes()).hexdigest())
    monkeypatch.setenv("PATH", f"{binary}{os.pathsep}{os.environ['PATH']}")

    def upgrade():
        return subprocess.run(
            [sys.executable, SCRIPT, "--tag", "v1.2.0+build.2"], cwd=consumer, capture_output=True, text=True,
        )

    return consumer, git, commit, upgrade, incoming


def test_upgrade_stages_kit_and_preserves_client_files(instance):
    consumer, git, commit, upgrade, incoming = instance
    result = upgrade()
    assert result.returncode == 0, result.stderr
    assert not (consumer / "assessment/old.whl").exists()
    for name in ("VERSION", SCRIPT, "assessment/new.whl", MANIFEST):
        assert (consumer / name).read_bytes() == incoming[name]
    assert (consumer / "skills/starter/SKILL.md").read_bytes() == b"starter 1.1.0"
    assert (consumer / "evidence/starter/adjudication.json").read_bytes() == b"report 1.1.0"
    assert (consumer / "client-config").read_text() == "A client setting"
    assert not (consumer / "skills/new-starter").exists()
    assert git("diff", "--cached", "--name-only", "--no-renames").splitlines() == [
        b"VERSION", b"assessment/new.whl", b"assessment/old.whl", b"operator-manifest.json", SCRIPT.encode(),
    ]
    commit()
    assert upgrade().returncode == 0
    assert not git("status", "--porcelain")


@pytest.mark.parametrize("problem", ["checksum", "customization", "collision", "symlink"])
def test_upgrade_rejects_changes_without_leaving_a_partial_upgrade(instance, monkeypatch, tmp_path, problem):
    consumer, git, commit, upgrade, _ = instance
    if problem == "checksum":
        monkeypatch.setenv("RELEASE_DIGEST", "sha256:" + "0" * 64)
    elif problem == "customization":
        (consumer / "assessment/old.whl").write_bytes(b"client-modified wheel")
    elif problem == "collision":
        (consumer / "assessment/new.whl").write_bytes(b"client file at a new kit path")
    elif problem == "symlink":
        shutil.move(consumer / "assessment", tmp_path / "outside")
        (consumer / "assessment").symlink_to(tmp_path / "outside")
    if problem != "checksum":
        commit()
    before = git("rev-parse", "HEAD")
    result = upgrade()
    assert result.returncode != 0
    assert (consumer / "VERSION").read_bytes() == b"1.1.0\n"
    assert not git("status", "--porcelain")
    assert git("rev-parse", "HEAD") == before
    if problem == "symlink":
        assert (tmp_path / "outside/old.whl").read_bytes() == b"\0wheel"
        assert not (tmp_path / "outside/new.whl").exists()

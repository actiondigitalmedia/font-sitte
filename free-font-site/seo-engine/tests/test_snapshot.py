import subprocess
from pathlib import Path

from framework.core.registry import repo_root

ROOT = repo_root()


def test_snapshot_restore_round_trip(tmp_path):
    dest = tmp_path / "snap"
    subprocess.run(["bash", str(ROOT / "scripts" / "snapshot.sh"), "unit", str(dest)], check=True)
    assert (dest / "checksums.sha256").is_file()
    restored = tmp_path / "restored"
    subprocess.run(
        ["bash", str(ROOT / "scripts" / "restore.sh"), str(dest), str(restored)],
        check=True,
    )
    assert (restored / "memory-bank" / "projectbrief.md").is_file()
    assert (dest / "memory-bank" / "projectbrief.md").is_file()
    subprocess.run(["sha256sum", "-c", "checksums.sha256"], cwd=dest, check=True)

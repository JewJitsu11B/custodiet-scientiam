"""Regression test: concurrent workers serialize & deduplicate cold Lake initialization."""
from __future__ import annotations

import subprocess
import sys
import tempfile
import threading
import time
import unittest
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from gates import common


class TestG0LakePrewarm(unittest.TestCase):
    def test_ensure_lake_workspace_ready_serializes_cold_clone(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            tmp_path = Path(td)
            proj = tmp_path / "cold_lean_proj"
            proj.mkdir()
            (proj / "lakefile.toml").write_text('name = "cold_test"\n', encoding="utf-8")

            active = 0
            max_active = 0
            calls = 0
            state_lock = threading.Lock()

            def fake_run(cmd: list[str], cwd: Path, timeout: int) -> subprocess.CompletedProcess[str]:
                nonlocal active, max_active, calls
                with state_lock:
                    active += 1
                    max_active = max(max_active, active)
                    calls += 1
                time.sleep(0.05)
                with state_lock:
                    active -= 1
                return subprocess.CompletedProcess(cmd, 0, "", "")

            with patch.object(common, "_WARMED_LAKE_ROOTS", set()), \
                 patch.object(common, "WORK", tmp_path / ".work"), \
                 patch.object(common, "run", side_effect=fake_run):
                with ThreadPoolExecutor(max_workers=4) as pool:
                    futs = [pool.submit(common.ensure_lake_workspace_ready, proj) for _ in range(4)]
                    for fut in futs:
                        fut.result()

            self.assertEqual(max_active, 1, "Lake initialization ran concurrently across workers!")
            self.assertEqual(calls, 1, f"Expected single cold prewarm before workers proceed, got {calls}")


if __name__ == "__main__":
    unittest.main()

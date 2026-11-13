"""Offline consumer journey for the shipped m11 CLI and metadata store.

Drives ``python -m m11`` and ``MetadataStore`` from a fresh process. The
assertions compare CLI output to ``m11.demo.build_demo`` and store read-back
to the record this test wrote. They do not reimplement either path.
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SRC = Path(__file__).resolve().parents[1] / "src"
ZERO = "0" * 64


def _env() -> dict[str, str]:
    env = os.environ.copy()
    env["PYTHONPATH"] = str(SRC)
    env.pop("M11_METADATA", None)
    return env


def _run_cli(args: list[str]) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, "-m", "m11", *args],
        cwd=tempfile.gettempdir(),
        env=_env(),
        text=True,
        capture_output=True,
        check=False,
    )


class ShippedJourney(unittest.TestCase):
    def test_status_and_offline_demo_repeat(self) -> None:
        from m11.demo import build_demo

        expected = build_demo()
        self.assertTrue(expected["rows"])
        self.assertTrue(all(row["dispatched"] is False for row in expected["rows"]))
        for _ in range(2):
            status = _run_cli(["status"])
            self.assertEqual(status.returncode, 0, status.stderr)
            status_body = json.loads(status.stdout)
            self.assertEqual(status_body["p0"], "PENDING")
            self.assertEqual(status_body["spend_authorized_usd"], "0")
            self.assertTrue(status_body["status"])
            demo = _run_cli(["demo", "--offline"])
            self.assertEqual(demo.returncode, 0, demo.stderr)
            body = json.loads(demo.stdout)
            self.assertEqual(body, expected)
            self.assertGreater(len(demo.stdout.strip()), 0)

    def test_metadata_store_survives_process_restart(self) -> None:
        from m11.campaign import PlannedCell, ScheduleManifest

        schedule = ScheduleManifest(
            registration_id="sfconv-reg",
            campaign_id="sfconv-campaign",
            suite_sha256=ZERO,
            cells=(
                PlannedCell(
                    cell_id="sfconv-cell-0",
                    campaign_id="sfconv-campaign",
                    registration_id="sfconv-reg",
                    ordinal=0,
                    task_id="synthetic-task",
                    task_sha256=ZERO,
                    task_class="decision",
                    treatment_id="M0",
                    harness_id="null",
                    repeat=0,
                    opaque_task_id="opaque-sfconv",
                ),
            ),
        )
        parent = Path(tempfile.mkdtemp(prefix="m11-sfconv-store-"))
        self.assertNotIn("onedrive", str(parent).casefold())
        path = parent / "metadata.sqlite"
        writer = (
            "import json, sys\n"
            "from m11.campaign import ScheduleManifest\n"
            "from m11.store import MetadataStore\n"
            "path, raw = sys.argv[1], sys.argv[2]\n"
            "store = MetadataStore(path)\n"
            "store.initialize()\n"
            "store.record_schedule(ScheduleManifest.model_validate_json(raw))\n"
            "store = MetadataStore(path)\n"
            "loaded = store.get_schedule('sfconv-reg')\n"
            "print(json.dumps(loaded.model_dump(mode='json'), sort_keys=True))\n"
        )
        raw = schedule.model_dump_json()
        first = subprocess.run(
            [sys.executable, "-c", writer, str(path), raw],
            cwd=tempfile.gettempdir(),
            env=_env(),
            text=True,
            capture_output=True,
            check=False,
        )
        self.assertEqual(first.returncode, 0, first.stderr)
        reader = (
            "import json, sys\n"
            "from m11.store import MetadataStore\n"
            "store = MetadataStore(sys.argv[1])\n"
            "loaded = store.get_schedule('sfconv-reg')\n"
            "cell = store.get_cell('sfconv-cell-0')\n"
            "print(json.dumps({'schedule': loaded.model_dump(mode='json'), 'cell_id': cell.cell_id}, sort_keys=True))\n"
        )
        second = subprocess.run(
            [sys.executable, "-c", reader, str(path)],
            cwd=tempfile.gettempdir(),
            env=_env(),
            text=True,
            capture_output=True,
            check=False,
        )
        self.assertEqual(second.returncode, 0, second.stderr)
        reopened = json.loads(second.stdout)
        self.assertEqual(reopened["schedule"], json.loads(schedule.model_dump_json()))
        self.assertEqual(reopened["cell_id"], "sfconv-cell-0")
        self.assertEqual(json.loads(first.stdout), json.loads(schedule.model_dump_json()))


if __name__ == "__main__":
    unittest.main()

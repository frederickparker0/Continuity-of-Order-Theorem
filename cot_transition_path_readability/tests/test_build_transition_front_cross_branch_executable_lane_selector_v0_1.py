import csv
import json
import subprocess
import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
SCRIPT = (
    ROOT
    / "cot_transition_path_readability"
    / "src"
    / "build_transition_front_cross_branch_executable_lane_selector_v0_1.py"
)
DOC_PATH = (
    ROOT
    / "cot_transition_path_readability"
    / "docs"
    / "COT_TRANSITION_FRONT_CROSS_BRANCH_EXECUTABLE_LANE_SELECTOR_v0_1.md"
)
TABLE_PATH = (
    ROOT
    / "cot_transition_path_readability"
    / "tables"
    / "transition_front_cross_branch_executable_lane_selector_v0_1.csv"
)
SUMMARY_PATH = (
    ROOT
    / "cot_transition_path_readability"
    / "outputs"
    / "transition_front_cross_branch_executable_lane_selector_summary_v0_1.json"
)


class CrossBranchExecutableLaneSelectorTest(unittest.TestCase):
    def test_freezes_no_score_selector_and_source_intake_blocker_after_tf98(self):
        self.assertTrue(SCRIPT.exists(), f"expected builder script: {SCRIPT.name}")

        result = subprocess.run(
            [sys.executable, str(SCRIPT)],
            check=True,
            capture_output=True,
            text=True,
            cwd=ROOT,
        )

        summary = json.loads(result.stdout)

        self.assertEqual(
            summary["status"],
            "cross_branch_executable_lane_selector_frozen_no_score",
        )
        self.assertEqual(
            summary["selector_id"],
            "TF99_CROSS_BRANCH_EXECUTABLE_LANE_SELECTOR_V0_1",
        )
        self.assertEqual(
            summary["upstream_boundary_id"],
            "TF98_PROTEINGYM_LANE_SATISFACTION_AND_CROSS_BRANCH_ROLLOVER_DECISION_V0_1",
        )
        self.assertTrue(summary["selector_frozen"])
        self.assertEqual(summary["eligible_admitted_execution_lane_count"], 0)
        self.assertEqual(summary["selected_execution_lane"], "none")
        self.assertEqual(summary["selected_branch_id"], "none")
        self.assertTrue(summary["source_intake_blocker_frozen"])
        self.assertEqual(summary["source_intake_blocker_lane"], "LANE_04")
        self.assertEqual(summary["source_intake_blocker_branch"], "future_plasma_reconnection")
        self.assertFalse(summary["scoring_admitted"])
        self.assertFalse(summary["promotion_language_admitted"])
        self.assertFalse(summary["evidence_import_admitted"])
        self.assertEqual(summary["next_work_id"], "TF100")
        self.assertEqual(
            summary["next_gate"],
            "future_plasma_reconnection_source_protocol_intake_packet_or_user_source_blocker",
        )

        self.assertTrue(DOC_PATH.exists())
        self.assertTrue(TABLE_PATH.exists())
        self.assertTrue(SUMMARY_PATH.exists())

        with TABLE_PATH.open("r", encoding="utf-8", newline="") as handle:
            rows = list(csv.DictReader(handle))

        self.assertEqual(len(rows), summary["selector_entry_count"])
        row_by_lane = {row["lane_id"]: row for row in rows}
        self.assertEqual(row_by_lane["LANE_01"]["selector_disposition"], "held")
        self.assertEqual(row_by_lane["LANE_02"]["selector_disposition"], "blocked")
        self.assertEqual(row_by_lane["LANE_03"]["selector_disposition"], "satisfied_hold")
        self.assertEqual(
            row_by_lane["LANE_04"]["selector_disposition"], "source_intake_blocker"
        )
        self.assertEqual(
            row_by_lane["LANE_04"]["next_gate"],
            "TF100_future_plasma_source_protocol_intake_packet_or_user_source_blocker",
        )


if __name__ == "__main__":
    unittest.main()

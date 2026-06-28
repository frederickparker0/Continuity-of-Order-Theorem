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
    / "build_transition_front_future_plasma_reconnection_source_protocol_intake_blocker_v0_1.py"
)
DOC_PATH = (
    ROOT
    / "cot_transition_path_readability"
    / "docs"
    / "COT_TRANSITION_FRONT_FUTURE_PLASMA_RECONNECTION_SOURCE_PROTOCOL_INTAKE_BLOCKER_v0_1.md"
)
TABLE_PATH = (
    ROOT
    / "cot_transition_path_readability"
    / "tables"
    / "transition_front_future_plasma_reconnection_source_protocol_intake_blocker_v0_1.csv"
)
SUMMARY_PATH = (
    ROOT
    / "cot_transition_path_readability"
    / "outputs"
    / "transition_front_future_plasma_reconnection_source_protocol_intake_blocker_summary_v0_1.json"
)
DATA_ACCESS_PATH = (
    ROOT
    / "cot_transition_path_readability"
    / "outputs"
    / "transition_front_data_access_required_future_plasma_reconnection_TF100_v0_1.md"
)


class FuturePlasmaSourceProtocolIntakeBlockerTest(unittest.TestCase):
    def test_freezes_no_score_source_protocol_blocker_after_tf99(self):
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
            "future_plasma_source_protocol_intake_blocker_frozen_no_score",
        )
        self.assertEqual(
            summary["blocker_id"],
            "TF100_FUTURE_PLASMA_RECONNECTION_SOURCE_PROTOCOL_INTAKE_BLOCKER_V0_1",
        )
        self.assertEqual(
            summary["upstream_selector_id"],
            "TF99_CROSS_BRANCH_EXECUTABLE_LANE_SELECTOR_V0_1",
        )
        self.assertTrue(summary["source_protocol_intake_blocker_frozen"])
        self.assertFalse(summary["observed_source_indexed"])
        self.assertTrue(summary["data_access_required"])
        self.assertEqual(
            summary["required_source_family"],
            "observed_magnetic_reconnection_plasma_source",
        )
        self.assertFalse(summary["adapter_admission_allowed"])
        self.assertFalse(summary["scoring_admitted"])
        self.assertFalse(summary["promotion_language_admitted"])
        self.assertFalse(summary["evidence_import_admitted"])
        self.assertFalse(summary["cross_branch_evidence_import_admitted"])
        self.assertEqual(
            summary["minimal_user_action"],
            "provide_or_index_observed_plasma_reconnection_source_and_protocol_packet",
        )
        self.assertEqual(summary["next_work_id"], "TF101")
        self.assertEqual(
            summary["next_gate"],
            "STOP_FOR_USER_DATA_ACCESS_future_plasma_observed_source_protocol_packet",
        )

        required_fields = set(summary["required_protocol_fields"])
        for field in {
            "source_admission",
            "phi_D",
            "Gamma_D",
            "time_state_ordering",
            "pre_event_fields",
            "future_target",
            "split",
            "baselines",
            "wrong_controls",
            "validity_floors",
            "claim_boundary",
        }:
            self.assertIn(field, required_fields)

        self.assertTrue(DOC_PATH.exists())
        self.assertTrue(TABLE_PATH.exists())
        self.assertTrue(SUMMARY_PATH.exists())
        self.assertTrue(DATA_ACCESS_PATH.exists())

        with TABLE_PATH.open("r", encoding="utf-8", newline="") as handle:
            rows = list(csv.DictReader(handle))

        self.assertEqual(len(rows), summary["blocker_entry_count"])
        row_by_key = {row["blocker_key"]: row for row in rows}
        self.assertEqual(
            row_by_key["blocker_decision"]["blocker_value"],
            "freeze_user_source_blocker_no_observed_source_packet_indexed",
        )
        self.assertIn("phi_D", row_by_key["required_protocol_fields"]["blocker_value"])
        self.assertIn("Gamma_D", row_by_key["required_protocol_fields"]["blocker_value"])
        self.assertIn("wrong_time", row_by_key["required_controls"]["blocker_value"])
        self.assertIn("wrong_front", row_by_key["required_controls"]["blocker_value"])
        self.assertIn("synthetic_only", row_by_key["forbidden_substitutes"]["blocker_value"])
        self.assertEqual(
            row_by_key["next_gate"]["blocker_value"],
            "STOP_FOR_USER_DATA_ACCESS_future_plasma_observed_source_protocol_packet",
        )


if __name__ == "__main__":
    unittest.main()

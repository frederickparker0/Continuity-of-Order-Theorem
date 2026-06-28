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
    / "build_transition_front_mms_public_reconnection_source_route_protocol_packet_v0_1.py"
)
DOC_PATH = (
    ROOT
    / "cot_transition_path_readability"
    / "docs"
    / "COT_TRANSITION_FRONT_MMS_PUBLIC_RECONNECTION_SOURCE_ROUTE_PROTOCOL_PACKET_v0_1.md"
)
TABLE_PATH = (
    ROOT
    / "cot_transition_path_readability"
    / "tables"
    / "transition_front_mms_public_reconnection_source_route_protocol_packet_v0_1.csv"
)
SUMMARY_PATH = (
    ROOT
    / "cot_transition_path_readability"
    / "outputs"
    / "transition_front_mms_public_reconnection_source_route_protocol_packet_summary_v0_1.json"
)


class MMSPublicReconnectionSourceRouteProtocolPacketTest(unittest.TestCase):
    def test_freezes_public_mms_source_route_below_source_admission(self):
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
            "mms_public_reconnection_source_route_protocol_packet_frozen_no_score",
        )
        self.assertEqual(
            summary["packet_id"],
            "TF101_MMS_PUBLIC_RECONNECTION_SOURCE_ROUTE_PROTOCOL_PACKET_V0_1",
        )
        self.assertEqual(
            summary["upstream_blocker_id"],
            "TF100_FUTURE_PLASMA_RECONNECTION_SOURCE_PROTOCOL_INTAKE_BLOCKER_V0_1",
        )
        self.assertTrue(summary["source_route_frozen"])
        self.assertTrue(summary["observed_source_route_indexed"])
        self.assertFalse(summary["source_admission_frozen"])
        self.assertFalse(summary["local_observed_files_manifested"])
        self.assertFalse(summary["adapter_admission_allowed"])
        self.assertFalse(summary["scoring_admitted"])
        self.assertFalse(summary["promotion_language_admitted"])
        self.assertFalse(summary["evidence_import_admitted"])
        self.assertFalse(summary["cross_branch_evidence_import_admitted"])
        self.assertEqual(summary["event_file_count"], 12)
        self.assertEqual(summary["next_work_id"], "TF102")
        self.assertEqual(
            summary["next_gate"],
            "mms_public_reconnection_local_manifest_and_source_admission_or_download_blocker",
        )

        dataset_ids = set(summary["dataset_ids"])
        for dataset_id in {
            "MMS1_FGM_BRST_L2@0",
            "MMS1_FGM_BRST_L2@1",
            "MMS1_FPI_BRST_L2_DES-MOMS",
            "MMS1_FPI_BRST_L2_DIS-MOMS",
        }:
            self.assertIn(dataset_id, dataset_ids)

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
            "local_file_manifest_hashes",
        }:
            self.assertIn(field, required_fields)

        self.assertTrue(DOC_PATH.exists())
        self.assertTrue(TABLE_PATH.exists())
        self.assertTrue(SUMMARY_PATH.exists())

        with TABLE_PATH.open("r", encoding="utf-8", newline="") as handle:
            rows = list(csv.DictReader(handle))

        self.assertEqual(len(rows), summary["packet_entry_count"])
        rows_by_type = {}
        for row in rows:
            rows_by_type.setdefault(row["entry_type"], []).append(row)

        self.assertEqual(len(rows_by_type["dataset_id"]), 4)
        self.assertEqual(len(rows_by_type["event_file"]), 12)
        self.assertIn("wrong_time", rows_by_type["required_controls"][0]["entry_value"])
        self.assertIn("wrong_front", rows_by_type["required_controls"][0]["entry_value"])
        self.assertEqual(
            rows_by_type["next_gate"][0]["entry_value"],
            "mms_public_reconnection_local_manifest_and_source_admission_or_download_blocker",
        )


if __name__ == "__main__":
    unittest.main()

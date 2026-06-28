import csv
import json
from datetime import datetime, timezone
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
TABLE_DIR = ROOT / "cot_transition_path_readability" / "tables"
DOC_DIR = ROOT / "cot_transition_path_readability" / "docs"
OUTPUT_DIR = ROOT / "cot_transition_path_readability" / "outputs"

TF98_SUMMARY_PATH = (
    OUTPUT_DIR
    / "transition_front_proteingym_lane_satisfaction_and_cross_branch_rollover_decision_summary_v0_1.json"
)
LANE_REGISTRY_PATH = TABLE_DIR / "transition_front_lane_execution_registry_v0_1.csv"
BRANCH_MAP_PATH = TABLE_DIR / "transition_front_branch_map_v0_1.csv"

DOC_PATH = (
    DOC_DIR / "COT_TRANSITION_FRONT_CROSS_BRANCH_EXECUTABLE_LANE_SELECTOR_v0_1.md"
)
TABLE_PATH = TABLE_DIR / "transition_front_cross_branch_executable_lane_selector_v0_1.csv"
SUMMARY_PATH = (
    OUTPUT_DIR / "transition_front_cross_branch_executable_lane_selector_summary_v0_1.json"
)

SELECTOR_ID = "TF99_CROSS_BRANCH_EXECUTABLE_LANE_SELECTOR_V0_1"
UPSTREAM_BOUNDARY_ID = (
    "TF98_PROTEINGYM_LANE_SATISFACTION_AND_CROSS_BRANCH_ROLLOVER_DECISION_V0_1"
)
CLAIM_BOUNDARY = (
    "cross_branch_executable_lane_selector_only_no_scoring_no_promotion_"
    "no_theorem_no_evidence_import_no_cross_branch_evidence_import_"
    "source_protocol_intake_blocker_only"
)


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def read_csv(path):
    with path.open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def require(condition, message):
    if not condition:
        raise ValueError(message)


def selector_row(lane, branch, disposition, selected, next_gate, note):
    return {
        "selector_id": SELECTOR_ID,
        "lane_id": lane["lane_id"],
        "lane_priority": lane["lane_priority"],
        "branch_id": lane["branch_id"],
        "lane_label": lane["lane_label"],
        "lane_role": lane["lane_role"],
        "current_status": lane["current_status"],
        "selector_disposition": disposition,
        "selected_execution_lane": "true" if selected else "false",
        "source_intake_required": "true"
        if disposition == "source_intake_blocker"
        else "false",
        "next_gate": next_gate,
        "scoring_admitted": "false",
        "promotion_language_admitted": "false",
        "evidence_import_admitted": "false",
        "claim_boundary": CLAIM_BOUNDARY,
        "note": note,
    }


def build_doc(summary):
    generated = datetime.now(timezone.utc).astimezone().isoformat(timespec="seconds")
    lines = [
        "# COT Transition-Front Cross-Branch Executable Lane Selector v0.1",
        "",
        f"status: {summary['status']}",
        f"selector_id: {SELECTOR_ID}",
        f"timestamp_local: {generated}",
        "source_family: TF98 ProteinGym lane-satisfaction rollover decision",
        "",
        "## Purpose",
        "",
        "Freeze TF99 as a no-score selector over the current transition-front lanes.",
        "",
        "TF99 does not score or promote any branch. It reads the lane registry and determines that no currently admitted lane is executable for scoring or advancement. The only queued lane is future plasma reconnection, which remains source/protocol blocked.",
        "",
        "## Upstream Lock",
        "",
        "```text",
        UPSTREAM_BOUNDARY_ID,
        "```",
        "",
        "## Selector Decision",
        "",
        "```text",
        "NO_CURRENTLY_ADMITTED_EXECUTABLE_LANE",
        "SOURCE_INTAKE_BLOCKER_FROZEN_FOR_LANE_04_FUTURE_PLASMA_RECONNECTION",
        "```",
        "",
        "## Lane Dispositions",
        "",
        "```text",
        "LANE_01 turbulence: held",
        "LANE_02 fracture: blocked",
        "LANE_03 protein_folding: satisfied_hold",
        "LANE_04 future_plasma_reconnection: source_intake_blocker",
        "```",
        "",
        "## Non-Instantiation Receipt",
        "",
        "```text",
        "scoring_admitted=false",
        "promotion_language_admitted=false",
        "evidence_import_admitted=false",
        "cross_branch_evidence_import_admitted=false",
        "```",
        "",
        "## Next Gate",
        "",
        "```text",
        "TF100 freezes a future plasma reconnection source/protocol intake packet or user-source blocker before any adapter admission, scoring, promotion, or evidence import.",
        "```",
        "",
        "## Allowed Claim",
        "",
        "```text",
        "The transition-front machine has no currently admitted executable lane and must next address source/protocol intake for the queued plasma candidate.",
        "```",
        "",
        "## Forbidden Claim",
        "",
        "```text",
        "TF99 selects plasma as evidence, admits plasma data, imports protein/turbulence/fracture evidence, scores a branch, or promotes COT.",
        "```",
        "",
    ]
    return "\n".join(lines)


def main():
    tf98_summary = read_json(TF98_SUMMARY_PATH)
    lanes = read_csv(LANE_REGISTRY_PATH)
    branches = {row["branch_id"]: row for row in read_csv(BRANCH_MAP_PATH)}

    require(
        tf98_summary["status"]
        == "proteingym_lane_satisfaction_and_cross_branch_rollover_frozen_no_score",
        "TF98 ProteinGym lane satisfaction is not frozen",
    )
    require(tf98_summary["next_work_id"] == "TF99", "TF98 no longer points to TF99")
    require(
        tf98_summary["protein_lane_locally_satisfied_for_discovery_profile"] is True,
        "TF98 did not satisfy the protein discovery profile lane",
    )
    require(tf98_summary["scoring_admitted"] is False, "TF98 admitted scoring")
    require(
        tf98_summary["evidence_import_admitted"] is False,
        "TF98 admitted evidence import",
    )

    lane_by_id = {row["lane_id"]: row for row in lanes}
    require(
        lane_by_id["LANE_01"]["current_status"]
        == "locally_satisfied_for_discovery_phase_no_promotion_held_pending_new_turbulence_gate",
        "LANE_01 turbulence hold state drifted",
    )
    require(
        lane_by_id["LANE_02"]["current_status"]
        == "blocked_no_admitted_fracture_reentry_route",
        "LANE_02 fracture blocker state drifted",
    )
    accepted_protein_statuses = {
        "proteingym_lane_locally_satisfied_for_discovery_profile_held_below_promotion_pending_cross_branch_executable_lane_selector_or_source_intake_blocker",
        "locally_satisfied_for_discovery_profile_no_promotion_held_pending_new_protein_gate",
    }
    require(
        lane_by_id["LANE_03"]["current_status"] in accepted_protein_statuses,
        "LANE_03 protein satisfaction state drifted",
    )
    accepted_plasma_statuses = {
        "queued",
        "plasma_source_protocol_intake_blocker_pending",
        "plasma_source_protocol_intake_blocker_frozen_pending_observed_source_packet_or_user_action",
        "mms_public_source_route_protocol_packet_frozen_pending_local_manifest_and_source_admission",
    }
    require(
        lane_by_id["LANE_04"]["current_status"] in accepted_plasma_statuses,
        "LANE_04 plasma queued state drifted",
    )
    accepted_plasma_artifacts = {
        "not_yet_indexed_in_current_scaffold",
        "cot_transition_path_readability/docs/COT_TRANSITION_FRONT_CROSS_BRANCH_EXECUTABLE_LANE_SELECTOR_v0_1.md",
        "cot_transition_path_readability/docs/COT_TRANSITION_FRONT_FUTURE_PLASMA_RECONNECTION_SOURCE_PROTOCOL_INTAKE_BLOCKER_v0_1.md",
        "cot_transition_path_readability/docs/COT_TRANSITION_FRONT_MMS_PUBLIC_RECONNECTION_SOURCE_ROUTE_PROTOCOL_PACKET_v0_1.md",
    }
    require(
        branches["future_plasma_reconnection"]["primary_artifact"]
        in accepted_plasma_artifacts,
        "plasma source artifact unexpectedly indexed",
    )
    require(
        branches["future_plasma_reconnection"]["evidence_import_allowed"] == "no",
        "plasma evidence import unexpectedly allowed",
    )

    rows = [
        selector_row(
            lane_by_id["LANE_01"],
            branches["turbulence"],
            "held",
            False,
            "held_pending_new_turbulence_gate",
            "turbulence is locally satisfied below promotion and has no new independent source or protocol reentry trigger",
        ),
        selector_row(
            lane_by_id["LANE_02"],
            branches["fracture"],
            "blocked",
            False,
            "held_pending_new_fracture_source_or_temporal_reconstruction_lock",
            "fracture remains blocked at source reentry under the v2.4 pause",
        ),
        selector_row(
            lane_by_id["LANE_03"],
            branches["protein_folding"],
            "satisfied_hold",
            False,
            "held_below_promotion_after_local_discovery_profile_satisfaction",
            "protein is locally satisfied for discovery-profile extraction only and cannot be used as cross-branch evidence",
        ),
        selector_row(
            lane_by_id["LANE_04"],
            branches["future_plasma_reconnection"],
            "source_intake_blocker",
            False,
            "TF100_future_plasma_source_protocol_intake_packet_or_user_source_blocker",
            "plasma is the only queued candidate, but it needs observed source/protocol intake before adapter admission",
        ),
    ]

    with TABLE_PATH.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(
            handle, fieldnames=list(rows[0].keys()), lineterminator="\n"
        )
        writer.writeheader()
        writer.writerows(rows)

    summary = {
        "status": "cross_branch_executable_lane_selector_frozen_no_score",
        "selector_id": SELECTOR_ID,
        "upstream_boundary_id": UPSTREAM_BOUNDARY_ID,
        "selector_frozen": True,
        "eligible_admitted_execution_lane_count": 0,
        "selected_execution_lane": "none",
        "selected_branch_id": "none",
        "source_intake_blocker_frozen": True,
        "source_intake_blocker_lane": "LANE_04",
        "source_intake_blocker_branch": "future_plasma_reconnection",
        "selector_entry_count": len(rows),
        "scoring_admitted": False,
        "promotion_language_admitted": False,
        "evidence_import_admitted": False,
        "next_work_id": "TF100",
        "next_gate": "future_plasma_reconnection_source_protocol_intake_packet_or_user_source_blocker",
        "claim_boundary": CLAIM_BOUNDARY,
    }

    DOC_PATH.write_text(build_doc(summary), encoding="utf-8")
    SUMMARY_PATH.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()

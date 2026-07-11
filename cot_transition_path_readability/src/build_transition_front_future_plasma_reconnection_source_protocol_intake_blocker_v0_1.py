import csv
import json
from datetime import datetime, timezone
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
TABLE_DIR = ROOT / "cot_transition_path_readability" / "tables"
DOC_DIR = ROOT / "cot_transition_path_readability" / "docs"
OUTPUT_DIR = ROOT / "cot_transition_path_readability" / "outputs"

TF99_SUMMARY_PATH = (
    OUTPUT_DIR / "transition_front_cross_branch_executable_lane_selector_summary_v0_1.json"
)
LANE_REGISTRY_PATH = TABLE_DIR / "transition_front_lane_execution_registry_v0_1.csv"
BRANCH_MAP_PATH = TABLE_DIR / "transition_front_branch_map_v0_1.csv"
SOURCE_INDEX_PATH = TABLE_DIR / "source_material_index_v0_1.csv"

DOC_PATH = (
    DOC_DIR
    / "COT_TRANSITION_FRONT_FUTURE_PLASMA_RECONNECTION_SOURCE_PROTOCOL_INTAKE_BLOCKER_v0_1.md"
)
TABLE_PATH = (
    TABLE_DIR
    / "transition_front_future_plasma_reconnection_source_protocol_intake_blocker_v0_1.csv"
)
SUMMARY_PATH = (
    OUTPUT_DIR
    / "transition_front_future_plasma_reconnection_source_protocol_intake_blocker_summary_v0_1.json"
)
DATA_ACCESS_PATH = (
    OUTPUT_DIR
    / "transition_front_data_access_required_future_plasma_reconnection_TF100_v0_1.md"
)

BLOCKER_ID = "TF100_FUTURE_PLASMA_RECONNECTION_SOURCE_PROTOCOL_INTAKE_BLOCKER_V0_1"
UPSTREAM_SELECTOR_ID = "TF99_CROSS_BRANCH_EXECUTABLE_LANE_SELECTOR_V0_1"
REQUIRED_SOURCE_FAMILY = "observed_magnetic_reconnection_plasma_source"
NEXT_GATE = "STOP_FOR_USER_DATA_ACCESS_future_plasma_observed_source_protocol_packet"
CLAIM_BOUNDARY = (
    "future_plasma_source_protocol_intake_blocker_only_no_adapter_admission_"
    "no_scoring_no_promotion_no_theorem_no_evidence_import_"
    "no_cross_branch_evidence_import"
)
REQUIRED_PROTOCOL_FIELDS = [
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
]
REQUIRED_CONTROLS = [
    "persistence_history",
    "domain_physics",
    "magnetic_topology",
    "source_position_geometry",
    "random_null",
    "shuffled_label",
    "wrong_time",
    "wrong_front",
    "wrong_orientation",
]
FORBIDDEN_SUBSTITUTES = [
    "synthetic_only",
    "analogy_only",
    "cross_branch_evidence_import",
    "post_hoc_target_definition",
    "theory_first_rescue",
    "adapter_admission_without_source_protocol_packet",
]
OBSERVED_SOURCE_MARKERS = {
    "OBSERVED_MAGNETIC_RECONNECTION_SOURCE",
    "PLASMA_RECONNECTION_OBSERVED_SOURCE_PACKET",
    "MMS_RECONNECTION_OBSERVED_SOURCE_PACKET",
    "BLASTNET_PLASMA_RECONNECTION_OBSERVED_SOURCE_PACKET",
}


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def read_csv(path):
    with path.open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def require(condition, message):
    if not condition:
        raise ValueError(message)


def source_index_contains_observed_plasma_packet(rows):
    for row in rows:
        source_id = row.get("source_id", "")
        if any(marker in source_id for marker in OBSERVED_SOURCE_MARKERS):
            return True
    return False


def blocker_row(key, value, required_before_release, note):
    return {
        "blocker_id": BLOCKER_ID,
        "blocker_key": key,
        "blocker_value": value,
        "required_before_release": required_before_release,
        "scoring_admitted": "false",
        "promotion_language_admitted": "false",
        "evidence_import_admitted": "false",
        "claim_boundary": CLAIM_BOUNDARY,
        "note": note,
    }


def build_table_rows():
    fields_value = ";".join(REQUIRED_PROTOCOL_FIELDS)
    controls_value = ";".join(REQUIRED_CONTROLS)
    forbidden_value = ";".join(FORBIDDEN_SUBSTITUTES)
    return [
        blocker_row(
            "blocker_decision",
            "freeze_user_source_blocker_no_observed_source_packet_indexed",
            "observed source/protocol packet must be indexed before adapter admission",
            "TF100 narrows the queued plasma candidate to a data-access and protocol-intake blocker.",
        ),
        blocker_row(
            "upstream_selector",
            UPSTREAM_SELECTOR_ID,
            "TF99 selector remains frozen with no admitted executable lane",
            "This blocker is downstream of the cross-branch lane selector, not a branch promotion.",
        ),
        blocker_row(
            "required_source_family",
            REQUIRED_SOURCE_FAMILY,
            "source must be observed magnetic reconnection plasma data, not a synthetic surrogate",
            "Acceptable intake can be a user-provided source packet or locally indexed observed dataset route.",
        ),
        blocker_row(
            "required_protocol_fields",
            fields_value,
            "all fields must be frozen before adapter admission or scoring",
            "The protocol packet must bind source admission, phi_D, Gamma_D, ordering, target, split, controls, floors, and claim boundary.",
        ),
        blocker_row(
            "required_controls",
            controls_value,
            "all controls must be named before scoring is allowed",
            "Controls must include physics, geometry, null, shuffled, wrong-time, wrong-front, and wrong-orientation rivals.",
        ),
        blocker_row(
            "forbidden_substitutes",
            forbidden_value,
            "none of these can release the blocker",
            "Creative COT hypotheses can guide source search, but they cannot replace observed source/protocol intake.",
        ),
        blocker_row(
            "minimal_user_action",
            "provide_or_index_observed_plasma_reconnection_source_and_protocol_packet",
            "user or automation must provide the observed source route and protocol packet",
            "Until this action happens, the correct next state is data access required.",
        ),
        blocker_row(
            "next_gate",
            NEXT_GATE,
            "stop advancement until a source/protocol packet exists",
            "No adapter admission, score, promotion, or evidence import is open past this gate.",
        ),
    ]


def build_doc(summary):
    generated = datetime.now(timezone.utc).astimezone().isoformat(timespec="seconds")
    fields_value = "\n".join(f"- {field}" for field in REQUIRED_PROTOCOL_FIELDS)
    controls_value = "\n".join(f"- {control}" for control in REQUIRED_CONTROLS)
    forbidden_value = "\n".join(f"- {item}" for item in FORBIDDEN_SUBSTITUTES)
    lines = [
        "# COT Transition-Front Future Plasma Reconnection Source/Protocol Intake Blocker v0.1",
        "",
        f"status: {summary['status']}",
        f"blocker_id: {BLOCKER_ID}",
        f"timestamp_local: {generated}",
        "source_family: future plasma reconnection observed-source intake",
        "",
        "## Purpose",
        "",
        "Freeze TF100 as a no-score source/protocol blocker for the queued future plasma reconnection lane.",
        "",
        "This artifact does not admit plasma evidence. It names the exact missing observed-source and protocol packet needed before any plasma adapter admission, scoring, promotion, or evidence import can occur.",
        "",
        "## Upstream Lock",
        "",
        "```text",
        UPSTREAM_SELECTOR_ID,
        "```",
        "",
        "## Blocker Decision",
        "",
        "```text",
        "NO_OBSERVED_PLASMA_RECONNECTION_SOURCE_PROTOCOL_PACKET_INDEXED",
        "DATA_ACCESS_REQUIRED_BEFORE_ADAPTER_ADMISSION",
        "```",
        "",
        "## Required Source Family",
        "",
        "```text",
        REQUIRED_SOURCE_FAMILY,
        "```",
        "",
        "## Required Protocol Fields",
        "",
        fields_value,
        "",
        "## Required Controls",
        "",
        controls_value,
        "",
        "## Forbidden Substitutes",
        "",
        forbidden_value,
        "",
        "## Non-Instantiation Receipt",
        "",
        "```text",
        "adapter_admission_allowed=false",
        "scoring_admitted=false",
        "promotion_language_admitted=false",
        "evidence_import_admitted=false",
        "cross_branch_evidence_import_admitted=false",
        "```",
        "",
        "## Next Gate",
        "",
        "```text",
        NEXT_GATE,
        "```",
        "",
        "## Allowed Claim",
        "",
        "```text",
        "Future plasma reconnection is a queued candidate whose source/protocol intake is blocked until an observed reconnection source and frozen protocol packet are indexed.",
        "```",
        "",
        "## Forbidden Claim",
        "",
        "```text",
        "TF100 admits plasma evidence, scores COT, promotes COT, imports another branch's evidence, or treats plasma reconnection as proof of COT.",
        "```",
        "",
    ]
    return "\n".join(lines)


def build_data_access_report(summary):
    lines = [
        "# DATA_ACCESS_REQUIRED: Future Plasma Reconnection TF100",
        "",
        f"status: {summary['next_gate']}",
        f"blocker_id: {BLOCKER_ID}",
        "",
        "## Missing External Item",
        "",
        "An observed magnetic reconnection plasma source/protocol packet is not indexed locally.",
        "",
        "## Minimum Packet Required",
        "",
        "```text",
        "source_admission: exact dataset/source route and license/access note",
        "phi_D: pre-event field map or admissible plasma-state descriptor",
        "Gamma_D: reconnection/front/separatrix/current-sheet boundary definition",
        "time_state_ordering: ordering that prevents future leakage",
        "pre_event_fields: fields available before the target event/state",
        "future_target: target label/value defined before scoring",
        "split: frozen train/validation/test or holdout discipline",
        "baselines: persistence/history physics geometry/source-position random/null",
        "wrong_controls: shuffled-label wrong-time wrong-front wrong-orientation",
        "validity_floors: minimum data and validity thresholds",
        "claim_boundary: source/protocol intake only until adapter admission passes",
        "```",
        "",
        "## User Action",
        "",
        "Provide or index an observed plasma reconnection source plus the protocol packet above. Without that packet, the branch must remain below adapter admission and scoring.",
        "",
        "## Hard Stop",
        "",
        "```text",
        "no adapter admission",
        "no scoring",
        "no promotion",
        "no theorem claim",
        "no evidence import",
        "```",
        "",
    ]
    return "\n".join(lines)


def main():
    tf99_summary = read_json(TF99_SUMMARY_PATH)
    lanes = {row["lane_id"]: row for row in read_csv(LANE_REGISTRY_PATH)}
    branches = {row["branch_id"]: row for row in read_csv(BRANCH_MAP_PATH)}
    source_rows = read_csv(SOURCE_INDEX_PATH)

    require(
        tf99_summary["status"] == "cross_branch_executable_lane_selector_frozen_no_score",
        "TF99 selector is not frozen",
    )
    require(
        tf99_summary["selector_id"] == UPSTREAM_SELECTOR_ID,
        "TF99 selector id drifted",
    )
    require(tf99_summary["next_work_id"] == "TF100", "TF99 no longer points to TF100")
    require(
        tf99_summary["source_intake_blocker_branch"] == "future_plasma_reconnection",
        "TF99 no longer blocks future plasma reconnection intake",
    )
    require(tf99_summary["scoring_admitted"] is False, "TF99 admitted scoring")
    require(
        tf99_summary["evidence_import_admitted"] is False,
        "TF99 admitted evidence import",
    )

    plasma_lane = lanes["LANE_04"]
    require(
        plasma_lane["branch_id"] == "future_plasma_reconnection",
        "LANE_04 no longer maps to future plasma reconnection",
    )
    accepted_lane_statuses = {
        "plasma_source_protocol_intake_blocker_pending",
        "plasma_source_protocol_intake_blocker_frozen_pending_observed_source_packet_or_user_action",
        "mms_public_source_route_protocol_packet_frozen_pending_local_manifest_and_source_admission",
    }
    require(
        plasma_lane["current_status"] in accepted_lane_statuses,
        "LANE_04 plasma source-intake blocker state drifted",
    )
    require(
        branches["future_plasma_reconnection"]["evidence_import_allowed"] == "no",
        "plasma evidence import unexpectedly allowed",
    )
    accepted_primary_artifacts = {
        "cot_transition_path_readability/docs/COT_TRANSITION_FRONT_CROSS_BRANCH_EXECUTABLE_LANE_SELECTOR_v0_1.md",
        "cot_transition_path_readability/docs/COT_TRANSITION_FRONT_FUTURE_PLASMA_RECONNECTION_SOURCE_PROTOCOL_INTAKE_BLOCKER_v0_1.md",
        "cot_transition_path_readability/docs/COT_TRANSITION_FRONT_MMS_PUBLIC_RECONNECTION_SOURCE_ROUTE_PROTOCOL_PACKET_v0_1.md",
    }
    require(
        branches["future_plasma_reconnection"]["primary_artifact"]
        in accepted_primary_artifacts,
        "plasma primary artifact unexpectedly points to an admitted source",
    )
    require(
        not source_index_contains_observed_plasma_packet(source_rows),
        "an observed plasma reconnection source packet appears indexed; do not freeze this blocker",
    )

    rows = build_table_rows()
    with TABLE_PATH.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(
            handle, fieldnames=list(rows[0].keys()), lineterminator="\n"
        )
        writer.writeheader()
        writer.writerows(rows)

    summary = {
        "status": "future_plasma_source_protocol_intake_blocker_frozen_no_score",
        "blocker_id": BLOCKER_ID,
        "upstream_selector_id": UPSTREAM_SELECTOR_ID,
        "source_protocol_intake_blocker_frozen": True,
        "observed_source_indexed": False,
        "data_access_required": True,
        "required_source_family": REQUIRED_SOURCE_FAMILY,
        "required_protocol_fields": REQUIRED_PROTOCOL_FIELDS,
        "required_controls": REQUIRED_CONTROLS,
        "forbidden_substitutes": FORBIDDEN_SUBSTITUTES,
        "minimal_user_action": "provide_or_index_observed_plasma_reconnection_source_and_protocol_packet",
        "adapter_admission_allowed": False,
        "scoring_admitted": False,
        "promotion_language_admitted": False,
        "evidence_import_admitted": False,
        "cross_branch_evidence_import_admitted": False,
        "blocker_entry_count": len(rows),
        "next_work_id": "TF101",
        "next_gate": NEXT_GATE,
        "claim_boundary": CLAIM_BOUNDARY,
        "data_access_report": str(DATA_ACCESS_PATH.relative_to(ROOT)).replace("\\", "/"),
    }

    DOC_PATH.write_text(build_doc(summary), encoding="utf-8")
    DATA_ACCESS_PATH.write_text(build_data_access_report(summary), encoding="utf-8")
    SUMMARY_PATH.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()

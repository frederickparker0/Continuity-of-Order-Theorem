import csv
import json
from datetime import datetime, timezone
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
TABLE_DIR = ROOT / "cot_transition_path_readability" / "tables"
DOC_DIR = ROOT / "cot_transition_path_readability" / "docs"
OUTPUT_DIR = ROOT / "cot_transition_path_readability" / "outputs"

TF100_SUMMARY_PATH = (
    OUTPUT_DIR
    / "transition_front_future_plasma_reconnection_source_protocol_intake_blocker_summary_v0_1.json"
)
LANE_REGISTRY_PATH = TABLE_DIR / "transition_front_lane_execution_registry_v0_1.csv"
BRANCH_MAP_PATH = TABLE_DIR / "transition_front_branch_map_v0_1.csv"

DOC_PATH = (
    DOC_DIR
    / "COT_TRANSITION_FRONT_MMS_PUBLIC_RECONNECTION_SOURCE_ROUTE_PROTOCOL_PACKET_v0_1.md"
)
TABLE_PATH = (
    TABLE_DIR
    / "transition_front_mms_public_reconnection_source_route_protocol_packet_v0_1.csv"
)
SUMMARY_PATH = (
    OUTPUT_DIR
    / "transition_front_mms_public_reconnection_source_route_protocol_packet_summary_v0_1.json"
)

PACKET_ID = "TF101_MMS_PUBLIC_RECONNECTION_SOURCE_ROUTE_PROTOCOL_PACKET_V0_1"
UPSTREAM_BLOCKER_ID = (
    "TF100_FUTURE_PLASMA_RECONNECTION_SOURCE_PROTOCOL_INTAKE_BLOCKER_V0_1"
)
CLAIM_BOUNDARY = (
    "mms_public_reconnection_source_route_protocol_packet_only_no_source_"
    "admission_no_adapter_admission_no_scoring_no_promotion_no_theorem_"
    "no_evidence_import_no_cross_branch_evidence_import"
)
NEXT_GATE = (
    "mms_public_reconnection_local_manifest_and_source_admission_or_download_blocker"
)

DATASET_IDS = [
    "MMS1_FGM_BRST_L2@0",
    "MMS1_FGM_BRST_L2@1",
    "MMS1_FPI_BRST_L2_DES-MOMS",
    "MMS1_FPI_BRST_L2_DIS-MOMS",
]
SOURCE_DIRECTORIES = [
    "https://lasp.colorado.edu/mms/sdc/public/data/mms1/fgm/brst/l2/2015/10/16/",
    "https://lasp.colorado.edu/mms/sdc/public/data/mms1/fpi/brst/l2/des-moms/2015/10/16/",
    "https://lasp.colorado.edu/mms/sdc/public/data/mms1/fpi/brst/l2/dis-moms/2015/10/16/",
]
CDAWEB_METADATA_ROUTES = [
    "https://cdaweb.gsfc.nasa.gov/hapi/info?id=MMS1_FGM_BRST_L2%400",
    "https://cdaweb.gsfc.nasa.gov/hapi/info?id=MMS1_FGM_BRST_L2%401",
    "https://cdaweb.gsfc.nasa.gov/hapi/info?id=MMS1_FPI_BRST_L2_DES-MOMS",
    "https://cdaweb.gsfc.nasa.gov/hapi/info?id=MMS1_FPI_BRST_L2_DIS-MOMS",
]
EVENT_FILES = [
    "mms1_fgm_brst_l2_20151016130224_v4.18.1.cdf",
    "mms1_fgm_brst_l2_20151016130334_v4.18.1.cdf",
    "mms1_fgm_brst_l2_20151016130524_v4.18.1.cdf",
    "mms1_fgm_brst_l2_20151016130904_v4.18.1.cdf",
    "mms1_fpi_brst_l2_des-moms_20151016130224_v3.3.0.cdf",
    "mms1_fpi_brst_l2_des-moms_20151016130334_v3.3.0.cdf",
    "mms1_fpi_brst_l2_des-moms_20151016130524_v3.3.0.cdf",
    "mms1_fpi_brst_l2_des-moms_20151016130904_v3.3.0.cdf",
    "mms1_fpi_brst_l2_dis-moms_20151016130224_v3.3.0.cdf",
    "mms1_fpi_brst_l2_dis-moms_20151016130334_v3.3.0.cdf",
    "mms1_fpi_brst_l2_dis-moms_20151016130524_v3.3.0.cdf",
    "mms1_fpi_brst_l2_dis-moms_20151016130904_v3.3.0.cdf",
]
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
    "local_file_manifest_hashes",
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
KEY_VARIABLES = [
    "mms1_fgm_b_gse_brst_l2_clean",
    "mms1_fgm_b_gsm_brst_l2_clean",
    "mms1_fgm_r_gse_brst_l2",
    "mms1_des_numberdensity_brst",
    "mms1_des_bulkv_gse_brst",
    "mms1_des_temppara_brst",
    "mms1_des_tempperp_brst",
    "mms1_dis_numberdensity_brst",
    "mms1_dis_bulkv_gse_brst",
]


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def read_csv(path):
    with path.open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def require(condition, message):
    if not condition:
        raise ValueError(message)


def packet_row(entry_key, entry_type, entry_value, role, note):
    return {
        "packet_id": PACKET_ID,
        "entry_key": entry_key,
        "entry_type": entry_type,
        "entry_value": entry_value,
        "source_or_protocol_role": role,
        "admission_state": "route_indexed_source_admission_not_frozen",
        "scoring_admitted": "false",
        "promotion_language_admitted": "false",
        "evidence_import_admitted": "false",
        "claim_boundary": CLAIM_BOUNDARY,
        "note": note,
    }


def build_table_rows():
    rows = [
        packet_row(
            "source_route_decision",
            "decision",
            "freeze_public_mms_source_route_pending_local_manifest_hash",
            "source_route",
            "Observed-source route is identified, but local file manifest and source admission are not frozen.",
        )
    ]
    for dataset_id in DATASET_IDS:
        rows.append(
            packet_row(
                dataset_id,
                "dataset_id",
                dataset_id,
                "cdaweb_hapi_dataset_id",
                "CDAWeb/HAPI dataset identifier verified from the public catalog/info route.",
            )
        )
    for route in CDAWEB_METADATA_ROUTES:
        rows.append(
            packet_row(
                route.split("id=", 1)[-1],
                "metadata_route",
                route,
                "cdaweb_hapi_metadata",
                "Metadata route used to verify dataset identity and variable surface.",
            )
        )
    for directory in SOURCE_DIRECTORIES:
        rows.append(
            packet_row(
                directory.rstrip("/").rsplit("/", 1)[-1],
                "source_directory",
                directory,
                "mms_sdc_public_file_index",
                "Public MMS Science Data Center source directory for the 2015-10-16 event date.",
            )
        )
    for filename in EVENT_FILES:
        rows.append(
            packet_row(
                filename,
                "event_file",
                filename,
                "event_window_cdf_file",
                "Candidate observed event-window file; local download and hash manifest are still required.",
            )
        )
    rows.extend(
        [
            packet_row(
                "required_protocol_fields",
                "required_protocol_fields",
                ";".join(REQUIRED_PROTOCOL_FIELDS),
                "protocol_gate",
                "All fields remain required before source admission or adapter admission.",
            ),
            packet_row(
                "required_controls",
                "required_controls",
                ";".join(REQUIRED_CONTROLS),
                "control_gate",
                "Control families required before any scoring surface can open.",
            ),
            packet_row(
                "key_variable_surface",
                "key_variable_surface",
                ";".join(KEY_VARIABLES),
                "variable_readback_surface",
                "Readback-only variable surface; no phi/Gamma computation or score is instantiated.",
            ),
            packet_row(
                "event_window",
                "event_window",
                "2015-10-16T13:02:24Z_to_2015-10-16T13:10:14Z_file_start_bounds",
                "time_state_ordering_candidate",
                "This is a file-window route, not a finalized target window or split.",
            ),
            packet_row(
                "next_gate",
                "next_gate",
                NEXT_GATE,
                "handoff",
                "Next step must download or manifest files and decide source admission before adapter admission.",
            ),
        ]
    )
    return rows


def build_doc(summary):
    generated = datetime.now(timezone.utc).astimezone().isoformat(timespec="seconds")
    lines = [
        "# COT Transition-Front MMS Public Reconnection Source Route Protocol Packet v0.1",
        "",
        f"status: {summary['status']}",
        f"packet_id: {PACKET_ID}",
        f"timestamp_local: {generated}",
        "source_family: observed magnetic reconnection plasma source route",
        "",
        "## Purpose",
        "",
        "Freeze TF101 as a no-score public source-route/protocol packet for MMS burst observations around the 2015-10-16 reconnection event window.",
        "",
        "This packet does not admit plasma evidence. It only replaces the TF100 unknown-source blocker with a named public source route and a stricter next gate: local manifest, hashes, and source-admission decision before adapter admission.",
        "",
        "## Upstream Lock",
        "",
        "```text",
        UPSTREAM_BLOCKER_ID,
        "```",
        "",
        "## Source Route Decision",
        "",
        "```text",
        "PUBLIC_MMS_SOURCE_ROUTE_INDEXED",
        "SOURCE_ADMISSION_NOT_FROZEN",
        "LOCAL_FILE_MANIFEST_AND_HASHES_REQUIRED",
        "```",
        "",
        "## Dataset IDs",
        "",
        "\n".join(f"- {dataset_id}" for dataset_id in DATASET_IDS),
        "",
        "## CDAWeb Metadata Routes",
        "",
        "\n".join(f"- {route}" for route in CDAWEB_METADATA_ROUTES),
        "",
        "## MMS SDC Public Source Directories",
        "",
        "\n".join(f"- {directory}" for directory in SOURCE_DIRECTORIES),
        "",
        "## Candidate Event-Window Files",
        "",
        "\n".join(f"- {filename}" for filename in EVENT_FILES),
        "",
        "## Required Protocol Fields",
        "",
        "\n".join(f"- {field}" for field in REQUIRED_PROTOCOL_FIELDS),
        "",
        "## Required Controls",
        "",
        "\n".join(f"- {control}" for control in REQUIRED_CONTROLS),
        "",
        "## Readback-Only Variable Surface",
        "",
        "\n".join(f"- {variable}" for variable in KEY_VARIABLES),
        "",
        "## Non-Instantiation Receipt",
        "",
        "```text",
        "source_admission_frozen=false",
        "local_observed_files_manifested=false",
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
        "TF101 identifies a public observed MMS source route for future source-admission work, while keeping all adapter admission and scoring closed.",
        "```",
        "",
        "## Forbidden Claim",
        "",
        "```text",
        "TF101 admits MMS plasma evidence, computes phi/Gamma, scores COT, promotes COT, or treats magnetic reconnection as proof.",
        "```",
        "",
    ]
    return "\n".join(lines)


def main():
    tf100_summary = read_json(TF100_SUMMARY_PATH)
    lanes = {row["lane_id"]: row for row in read_csv(LANE_REGISTRY_PATH)}
    branches = {row["branch_id"]: row for row in read_csv(BRANCH_MAP_PATH)}

    require(
        tf100_summary["status"]
        == "future_plasma_source_protocol_intake_blocker_frozen_no_score",
        "TF100 source/protocol blocker is not frozen",
    )
    require(
        tf100_summary["blocker_id"] == UPSTREAM_BLOCKER_ID,
        "TF100 blocker id drifted",
    )
    require(tf100_summary["next_work_id"] == "TF101", "TF100 no longer points to TF101")
    require(tf100_summary["adapter_admission_allowed"] is False, "TF100 opened adapter admission")
    require(tf100_summary["scoring_admitted"] is False, "TF100 admitted scoring")
    require(
        tf100_summary["evidence_import_admitted"] is False,
        "TF100 admitted evidence import",
    )

    plasma_lane = lanes["LANE_04"]
    accepted_statuses = {
        "plasma_source_protocol_intake_blocker_frozen_pending_observed_source_packet_or_user_action",
        "mms_public_source_route_protocol_packet_frozen_pending_local_manifest_and_source_admission",
    }
    require(
        plasma_lane["current_status"] in accepted_statuses,
        "LANE_04 plasma source route state drifted",
    )
    require(
        branches["future_plasma_reconnection"]["evidence_import_allowed"] == "no",
        "plasma evidence import unexpectedly allowed",
    )

    rows = build_table_rows()
    with TABLE_PATH.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(
            handle, fieldnames=list(rows[0].keys()), lineterminator="\n"
        )
        writer.writeheader()
        writer.writerows(rows)

    summary = {
        "status": "mms_public_reconnection_source_route_protocol_packet_frozen_no_score",
        "packet_id": PACKET_ID,
        "upstream_blocker_id": UPSTREAM_BLOCKER_ID,
        "source_route_frozen": True,
        "observed_source_route_indexed": True,
        "source_admission_frozen": False,
        "local_observed_files_manifested": False,
        "adapter_admission_allowed": False,
        "scoring_admitted": False,
        "promotion_language_admitted": False,
        "evidence_import_admitted": False,
        "cross_branch_evidence_import_admitted": False,
        "dataset_ids": DATASET_IDS,
        "source_directories": SOURCE_DIRECTORIES,
        "cdaweb_metadata_routes": CDAWEB_METADATA_ROUTES,
        "event_files": EVENT_FILES,
        "event_file_count": len(EVENT_FILES),
        "required_protocol_fields": REQUIRED_PROTOCOL_FIELDS,
        "required_controls": REQUIRED_CONTROLS,
        "key_variable_surface": KEY_VARIABLES,
        "packet_entry_count": len(rows),
        "next_work_id": "TF102",
        "next_gate": NEXT_GATE,
        "claim_boundary": CLAIM_BOUNDARY,
    }

    DOC_PATH.write_text(build_doc(summary), encoding="utf-8")
    SUMMARY_PATH.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()

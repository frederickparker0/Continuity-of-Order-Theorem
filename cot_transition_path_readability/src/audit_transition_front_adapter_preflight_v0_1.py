from __future__ import annotations

import csv
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
TABLES = ROOT / "tables"
OUT_DIR = ROOT / "outputs" / "transition_front_adapter_preflight_v0_1"

SCHEMA_PATH = TABLES / "front_row_schema_v0_1.csv"
BRANCH_MAP_PATH = TABLES / "transition_front_branch_map_v0_1.csv"
CLAIM_LADDER_PATH = TABLES / "transition_front_claim_ladder_v0_1.csv"
EXAMPLE_ROWS_PATH = TABLES / "front_adapter_example_rows_v0_1.csv"


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def write_csv(path: Path, rows: list[dict[str, object]], fieldnames: list[str]) -> None:
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def classify_adapter(row: dict[str, str]) -> tuple[str, str]:
    branch_id = row["branch_id"]
    status = row["domain_adapter_status"]
    evidence_import_allowed = row["evidence_import_allowed"].strip().lower()
    has_phi = row["phi_candidate"].strip().lower() not in {"", "not_applicable"}
    has_gamma = row["gamma_candidate"].strip().lower() not in {"", "not_applicable"}
    claim_status = row["current_claim_status"].strip()

    if evidence_import_allowed != "no":
        return "blocked", "evidence import must remain disabled"
    if branch_id in {"fracture", "turbulence"} and has_phi and has_gamma:
        return "ready_for_no_score_row_design", "primary physical-front adapter with phi/Gamma candidates"
    if "donor" in status and "primary" not in status:
        return "discipline_donor_only", "not admitted as physical front adapter"
    if branch_id.startswith("future_"):
        return "candidate_requires_source_intake", "future adapter needs source and protocol admission"
    if "promotion" in claim_status and "blocked" not in claim_status and "no promotion" not in claim_status:
        return "review", "claim status needs manual boundary review"
    return "adapter_candidate_needs_definition", "phi/Gamma or source status needs tightening"


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    schema_rows = read_csv(SCHEMA_PATH)
    branch_rows = read_csv(BRANCH_MAP_PATH)
    claim_rows = read_csv(CLAIM_LADDER_PATH)
    example_rows = read_csv(EXAMPLE_ROWS_PATH) if EXAMPLE_ROWS_PATH.exists() else []

    schema_field_names = [row["field_name"] for row in schema_rows]
    required_schema_rows = [row for row in schema_rows if row["required"].strip().lower() == "yes"]
    leakage_fields = [row["field_name"] for row in schema_rows if row["leakage_risk"].strip().lower() == "high"]

    preflight_rows: list[dict[str, object]] = []
    for row in branch_rows:
        readiness, reason = classify_adapter(row)
        preflight_rows.append(
            {
                "branch_id": row["branch_id"],
                "domain_adapter_status": row["domain_adapter_status"],
                "readiness": readiness,
                "reason": reason,
                "evidence_import_allowed": row["evidence_import_allowed"],
                "current_claim_status": row["current_claim_status"],
                "next_front_step": row["next_front_step"],
            }
        )

    ready_primary_count = sum(
        1
        for row in preflight_rows
        if row["readiness"] == "ready_for_no_score_row_design"
    )
    evidence_import_violations = [
        row["branch_id"]
        for row in branch_rows
        if row["evidence_import_allowed"].strip().lower() != "no"
    ]
    example_field_violations: list[str] = []
    if example_rows:
        with EXAMPLE_ROWS_PATH.open(newline="", encoding="utf-8") as handle:
            example_header = next(csv.reader(handle))
        missing = [field for field in schema_field_names if field not in example_header]
        extra = [field for field in example_header if field not in schema_field_names]
        if missing:
            example_field_violations.append("missing:" + ";".join(missing))
        if extra:
            example_field_violations.append("extra:" + ";".join(extra))
        for row in example_rows:
            missing_required = [
                field
                for field in [item["field_name"] for item in required_schema_rows]
                if not row.get(field, "").strip()
            ]
            if missing_required:
                example_field_violations.append(
                    f"{row.get('row_id', 'unknown')}:missing_required:" + ";".join(missing_required)
                )
    current_ladder_rows = [
        row for row in claim_rows if row["current_status"].strip().lower() in {"active_current_scaffold", "next"}
    ]

    status = (
        "FRONT_ADAPTER_PREFLIGHT_READY_FOR_NO_SCORE_ROW_DESIGN"
        if ready_primary_count >= 2 and not evidence_import_violations and not example_field_violations
        else "FRONT_ADAPTER_PREFLIGHT_BLOCKED"
    )

    summary = {
        "status": status,
        "schema_field_count": len(schema_rows),
        "required_schema_field_count": len(required_schema_rows),
        "high_leakage_field_count": len(leakage_fields),
        "branch_adapter_count": len(branch_rows),
        "ready_primary_adapter_count": ready_primary_count,
        "evidence_import_violation_count": len(evidence_import_violations),
        "example_row_count": len(example_rows),
        "example_field_violation_count": len(example_field_violations),
        "current_or_next_ladder_rows": [row["level"] for row in current_ladder_rows],
        "claim_boundary": "schema and branch-adapter preflight only; no scoring, evidence import, or promotion",
    }

    (OUT_DIR / "transition_front_adapter_preflight_summary_v0_1.json").write_text(
        json.dumps(summary, indent=2) + "\n",
        encoding="utf-8",
    )
    write_csv(
        OUT_DIR / "transition_front_adapter_preflight_rows_v0_1.csv",
        preflight_rows,
        [
            "branch_id",
            "domain_adapter_status",
            "readiness",
            "reason",
            "evidence_import_allowed",
            "current_claim_status",
            "next_front_step",
        ],
    )

    report_lines = [
        "# Transition-Front Adapter Preflight v0.1",
        "",
        f"Status: `{status}`",
        "",
        "This audit checks schema and adapter readiness only. It does not score COT, import evidence, or promote any branch.",
        "",
        "## Summary",
        "",
        f"- schema fields: `{summary['schema_field_count']}`",
        f"- required schema fields: `{summary['required_schema_field_count']}`",
        f"- high-leakage fields requiring controls: `{summary['high_leakage_field_count']}`",
        f"- branch adapters mapped: `{summary['branch_adapter_count']}`",
        f"- primary adapters ready for no-score row design: `{summary['ready_primary_adapter_count']}`",
        f"- evidence-import violations: `{summary['evidence_import_violation_count']}`",
        f"- example rows: `{summary['example_row_count']}`",
        f"- example-field violations: `{summary['example_field_violation_count']}`",
        "",
        "## Adapter Readiness",
        "",
        "| branch | readiness | reason |",
        "|---|---|---|",
    ]
    for row in preflight_rows:
        report_lines.append(f"| {row['branch_id']} | {row['readiness']} | {row['reason']} |")
    report_lines.extend(
        [
            "",
            "## Boundary",
            "",
            "Allowed: front-row schema and adapter completeness work.",
            "",
            "Forbidden: using this preflight as evidence for fracture, turbulence, folding, DESI, or any theorem claim.",
            "",
        ]
    )
    (OUT_DIR / "transition_front_adapter_preflight_report_v0_1.md").write_text(
        "\n".join(report_lines),
        encoding="utf-8",
    )

    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()

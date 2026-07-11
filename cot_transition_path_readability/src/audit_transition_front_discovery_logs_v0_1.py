from __future__ import annotations

import csv
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
TABLES = ROOT / "tables"
DOCS = ROOT / "docs"
OUT_DIR = ROOT / "outputs" / "transition_front_discovery_logs_v0_1"

GAP_MATRIX_PATH = TABLES / "transition_front_gap_exposure_matrix_v0_1.csv"
PATTERN_LEDGER_PATH = TABLES / "transition_front_pattern_failure_ledger_v0_1.csv"
PROMOTION_LADDER_PATH = TABLES / "transition_front_observed_data_promotion_ladder_v0_1.csv"
DISCOVERY_RULE_PATH = DOCS / "COT_TRANSITION_FRONT_DISCOVERY_OPERATING_RULE_v0_1.md"

FORCED_PROMOTION_TERMS = [
    "therefore it is promoted",
    "proves cot",
    "theta_cot active",
    "theorem proven",
    "forced promotion",
]


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def write_csv(path: Path, rows: list[dict[str, object]], fieldnames: list[str]) -> None:
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def contains_forced_language(row: dict[str, str]) -> bool:
    text = " ".join(str(value).lower() for value in row.values())
    return any(term in text for term in FORCED_PROMOTION_TERMS)


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    gap_rows = read_csv(GAP_MATRIX_PATH)
    pattern_rows = read_csv(PATTERN_LEDGER_PATH)
    ladder_rows = read_csv(PROMOTION_LADDER_PATH)
    discovery_text = DISCOVERY_RULE_PATH.read_text(encoding="utf-8")

    audit_rows: list[dict[str, object]] = []
    blockers: list[str] = []

    for row in gap_rows:
        status = "pass"
        issue = ""
        if not row.get("required_next_evidence", "").strip():
            status = "fail"
            issue = "missing required_next_evidence"
        elif not row.get("claim_effect", "").strip():
            status = "fail"
            issue = "missing claim_effect"
        elif contains_forced_language(row):
            status = "fail"
            issue = "forced promotion language"
        if status == "fail":
            blockers.append(f"gap:{row.get('gap_id', 'unknown')}:{issue}")
        audit_rows.append(
            {
                "source_table": "gap_matrix",
                "row_id": row.get("gap_id", ""),
                "status": status,
                "issue": issue,
            }
        )

    for row in pattern_rows:
        status = "pass"
        issue = ""
        if not row.get("entry_type", "").strip():
            status = "fail"
            issue = "missing entry_type"
        elif not row.get("claim_effect", "").strip():
            status = "fail"
            issue = "missing claim_effect"
        elif not row.get("next_action", "").strip():
            status = "fail"
            issue = "missing next_action"
        elif row.get("entry_type", "") == "promotion_evidence":
            status = "fail"
            issue = "promotion evidence not allowed in v0.1 discovery ledger"
        elif contains_forced_language(row):
            status = "fail"
            issue = "forced promotion language"
        if status == "fail":
            blockers.append(f"pattern:{row.get('entry_id', 'unknown')}:{issue}")
        audit_rows.append(
            {
                "source_table": "pattern_failure_ledger",
                "row_id": row.get("entry_id", ""),
                "status": status,
                "issue": issue,
            }
        )

    for row in ladder_rows:
        stage = row.get("stage", "")
        required = row.get("required_evidence", "").lower()
        status = "pass"
        issue = ""
        if stage.startswith("OD") and int(stage[2:]) >= 3 and "observed" not in required:
            status = "fail"
            issue = "promotion-stage row does not explicitly require observed evidence"
        elif contains_forced_language(row):
            status = "fail"
            issue = "forced promotion language"
        if status == "fail":
            blockers.append(f"ladder:{stage}:{issue}")
        audit_rows.append(
            {
                "source_table": "observed_data_promotion_ladder",
                "row_id": stage,
                "status": status,
                "issue": issue,
            }
        )

    required_phrases = [
        "DISCOVERY_FIRST_OBSERVED_DATA_ONLY_NO_FORCED_PROMOTION",
        "Promotion can use only real observed data",
        "Failure is not a reason to erase the branch",
    ]
    missing_phrases = [phrase for phrase in required_phrases if phrase not in discovery_text]
    if missing_phrases:
        blockers.append("discovery_rule:missing_required_phrase")
        audit_rows.append(
            {
                "source_table": "discovery_operating_rule",
                "row_id": DISCOVERY_RULE_PATH.name,
                "status": "fail",
                "issue": "missing phrases: " + ";".join(missing_phrases),
            }
        )
    else:
        audit_rows.append(
            {
                "source_table": "discovery_operating_rule",
                "row_id": DISCOVERY_RULE_PATH.name,
                "status": "pass",
                "issue": "",
            }
        )

    status = (
        "TRANSITION_FRONT_DISCOVERY_LOGS_PASS_NO_FORCED_PROMOTION"
        if not blockers
        else "TRANSITION_FRONT_DISCOVERY_LOGS_BLOCKED"
    )
    summary = {
        "status": status,
        "gap_row_count": len(gap_rows),
        "pattern_row_count": len(pattern_rows),
        "promotion_ladder_row_count": len(ladder_rows),
        "audit_row_count": len(audit_rows),
        "blocker_count": len(blockers),
        "blockers": blockers,
        "claim_boundary": "discovery log audit only; no scoring, evidence import, promotion, or theorem claim",
    }

    (OUT_DIR / "transition_front_discovery_logs_summary_v0_1.json").write_text(
        json.dumps(summary, indent=2) + "\n",
        encoding="utf-8",
    )
    write_csv(
        OUT_DIR / "transition_front_discovery_logs_audit_rows_v0_1.csv",
        audit_rows,
        ["source_table", "row_id", "status", "issue"],
    )

    report_lines = [
        "# Transition-Front Discovery Logs Audit v0.1",
        "",
        f"Status: `{status}`",
        "",
        "This audit checks discovery-rule, gap-matrix, pattern-ledger, and observed-data ladder consistency. It does not score COT or promote any claim.",
        "",
        "## Summary",
        "",
        f"- gap rows: `{summary['gap_row_count']}`",
        f"- pattern/failure rows: `{summary['pattern_row_count']}`",
        f"- promotion ladder rows: `{summary['promotion_ladder_row_count']}`",
        f"- blockers: `{summary['blocker_count']}`",
        "",
        "## Boundary",
        "",
        "Allowed: use the logs to locate missing structure and next observed-data requirements.",
        "",
        "Forbidden: treating repeated survival or logged hypotheses as promotion evidence.",
        "",
    ]
    (OUT_DIR / "transition_front_discovery_logs_report_v0_1.md").write_text(
        "\n".join(report_lines),
        encoding="utf-8",
    )

    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()

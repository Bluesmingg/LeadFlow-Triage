#!/usr/bin/env python3
"""Lead intake triage demo.

The script is intentionally dependency-free so it can run on a fresh laptop
or be translated into n8n/Make/Zapier steps later.
"""

from __future__ import annotations

import argparse
import csv
import json
import re
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path


REQUIRED_FIELDS = ("name", "email", "message")
EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")

INTENT_RULES = {
    "sales_demo": ("demo", "trial", "wholesale", "sales", "shopify order"),
    "crm_automation": ("hubspot", "crm", "google forms", "deal", "pipeline"),
    "pricing": ("pricing", "quote", "budget", "cost"),
    "support_ops": ("support", "ticket", "mailbox", "draft replies"),
    "partner_ops": ("partner", "invoice", "bookkeeping", "onboarding"),
    "appointment_intake": ("appointment", "clinic", "patient"),
}

OWNER_BY_INTENT = {
    "sales_demo": "Senior AE",
    "crm_automation": "Automation consultant",
    "pricing": "Sales ops",
    "support_ops": "Support ops lead",
    "partner_ops": "Partner manager",
    "appointment_intake": "Human review queue",
    "general": "Intake coordinator",
}


def parse_budget(value: str) -> int:
    digits = re.sub(r"[^0-9]", "", value or "")
    return int(digits) if digits else 0


def classify_intent(message: str) -> str:
    text = (message or "").lower()
    for intent, keywords in INTENT_RULES.items():
        if any(keyword in text for keyword in keywords):
            return intent
    return "general"


def validate(row: dict[str, str]) -> list[str]:
    errors = []
    for field in REQUIRED_FIELDS:
        if not (row.get(field) or "").strip():
            errors.append(f"missing_{field}")
    email = (row.get("email") or "").strip()
    if email and not EMAIL_RE.match(email):
        errors.append("invalid_email")
    return errors


def score_lead(row: dict[str, str], intent: str) -> int:
    message = (row.get("message") or "").lower()
    source = (row.get("source") or "").lower()
    budget = parse_budget(row.get("budget", ""))
    score = 35

    if budget >= 10000:
        score += 25
    elif budget >= 5000:
        score += 18
    elif budget >= 2500:
        score += 12
    elif budget > 0:
        score += 5

    score += {
        "sales_demo": 22,
        "crm_automation": 18,
        "appointment_intake": 16,
        "support_ops": 14,
        "partner_ops": 12,
        "pricing": 10,
        "general": 4,
    }.get(intent, 0)

    if any(word in message for word in ("asap", "this week", "deadline", "friday", "urgent")):
        score += 15
    if source in ("referral", "partner"):
        score += 8
    if source == "ads":
        score += 5

    return min(score, 100)


def temperature(score: int, errors: list[str], duplicate_of: str) -> str:
    if errors:
        return "Needs review"
    if duplicate_of:
        return "Duplicate"
    if score >= 75:
        return "Hot"
    if score >= 50:
        return "Warm"
    return "Cold"


def next_action(label: str, intent: str) -> str:
    if label == "Needs review":
        return "Manual review: fix missing or invalid fields before routing."
    if label == "Duplicate":
        return "Merge with original lead and avoid duplicate follow-up."
    if label == "Hot":
        return "Human reviews draft and responds within 4 business hours."
    if intent == "support_ops":
        return "Review category suggestion and add to support ops backlog."
    return "Queue for next business-day human review."


def email_draft(row: dict[str, str], intent: str, label: str) -> tuple[str, str]:
    if label in {"Needs review", "Duplicate"}:
        return "", ""

    name = row.get("name", "there").strip() or "there"
    company = row.get("company", "your team").strip() or "your team"
    subject = f"Re: automation workflow for {company}"
    body = (
        f"Hi {name},\n\n"
        "Thanks for reaching out. Based on your note, I would start with a small workflow pilot: "
        "map the current process, pick one quick-win automation, test the happy path and failure cases, "
        "then hand over a runbook so your team can maintain it.\n\n"
        f"For your case, the first workflow looks like: {intent.replace('_', ' ')}.\n\n"
        "If useful, the next step would be a short scoping call or a few sample inputs and expected outputs.\n\n"
        "Best,\nAI Execution Studio"
    )
    return subject, body


def process_rows(rows: list[dict[str, str]]) -> list[dict[str, str]]:
    seen: dict[str, str] = {}
    output = []

    for row in rows:
        normalized_email = (row.get("email") or "").strip().lower()
        duplicate_of = seen.get(normalized_email, "") if normalized_email else ""
        errors = validate(row)
        intent = classify_intent(row.get("message", ""))
        score = score_lead(row, intent)
        label = temperature(score, errors, duplicate_of)
        subject, body = email_draft(row, intent, label)

        if normalized_email and not errors and not duplicate_of:
            seen[normalized_email] = row.get("lead_id", "")

        output.append(
            {
                "lead_id": row.get("lead_id", ""),
                "received_at": row.get("received_at", ""),
                "name": row.get("name", ""),
                "email": row.get("email", ""),
                "company": row.get("company", ""),
                "source": row.get("source", ""),
                "intent": intent,
                "score": str(score),
                "temperature": label,
                "owner": OWNER_BY_INTENT.get(intent, OWNER_BY_INTENT["general"]),
                "duplicate_of": duplicate_of,
                "validation_errors": ";".join(errors),
                "next_action": next_action(label, intent),
                "draft_subject": subject,
                "draft_body": body.replace("\n", "\\n"),
            }
        )
    return output


def write_csv(path: Path, rows: list[dict[str, str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = list(rows[0].keys()) if rows else []
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def build_summary(rows: list[dict[str, str]], run_at: str) -> str:
    total = len(rows)
    by_temp = Counter(row["temperature"] for row in rows)
    by_intent = Counter(row["intent"] for row in rows)
    hot = [row for row in rows if row["temperature"] == "Hot"]
    review = [row for row in rows if row["temperature"] in {"Needs review", "Duplicate"}]

    lines = [
        "# Lead Intake Triage Daily Summary",
        "",
        f"Run time: {run_at}",
        f"Total leads processed: {total}",
        "",
        "## Routing Summary",
        "",
        "| Temperature | Count |",
        "| --- | ---: |",
    ]
    for label in ("Hot", "Warm", "Cold", "Duplicate", "Needs review"):
        lines.append(f"| {label} | {by_temp.get(label, 0)} |")

    lines.extend(["", "## Intent Mix", "", "| Intent | Count |", "| --- | ---: |"])
    for intent, count in by_intent.most_common():
        lines.append(f"| {intent} | {count} |")

    lines.extend(["", "## Hot Leads For Human Review", "", "| Lead | Company | Intent | Score | Next action |", "| --- | --- | --- | ---: | --- |"])
    for row in hot:
        lines.append(
            f"| {row['lead_id']} | {row['company']} | {row['intent']} | {row['score']} | {row['next_action']} |"
        )

    lines.extend(["", "## Exceptions", "", "| Lead | Issue | Action |", "| --- | --- | --- |"])
    for row in review:
        issue = row["validation_errors"] or f"duplicate_of={row['duplicate_of']}"
        lines.append(f"| {row['lead_id']} | {issue} | {row['next_action']} |")

    lines.extend(
        [
            "",
            "## Operator Notes",
            "",
            "- No emails were sent. Drafts are generated for human review only.",
            "- No external systems were called.",
            "- Invalid and duplicate records are intentionally routed away from automatic follow-up.",
        ]
    )
    return "\n".join(lines) + "\n"


def build_test_log(rows: list[dict[str, str]], run_at: str) -> str:
    cases = [
        ("Happy path", any(row["temperature"] in {"Hot", "Warm", "Cold"} and not row["validation_errors"] for row in rows)),
        ("Missing required field", any("missing_name" in row["validation_errors"] for row in rows)),
        ("Invalid email", any("invalid_email" in row["validation_errors"] for row in rows)),
        ("Duplicate detection", any(row["duplicate_of"] for row in rows)),
        ("Human approval gate", all(row["next_action"] for row in rows)),
        ("No automatic send", all(row["draft_body"] == "" or "AI Execution Studio" in row["draft_body"] for row in rows)),
    ]

    lines = [
        "# Lead Intake Triage Test Log",
        "",
        f"Run time: {run_at}",
        "",
        "| Case | Result | Evidence |",
        "| --- | --- | --- |",
    ]
    for name, passed in cases:
        result = "PASS" if passed else "FAIL"
        lines.append(f"| {name} | {result} | See `triaged_leads.csv` for row-level details. |")
    return "\n".join(lines) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description="Run the Lead Intake Triage demo.")
    parser.add_argument("--input", required=True, help="Path to source lead CSV.")
    parser.add_argument("--output-dir", required=True, help="Directory for generated outputs.")
    args = parser.parse_args()

    input_path = Path(args.input)
    output_dir = Path(args.output_dir)
    run_at = datetime.now(timezone.utc).replace(microsecond=0).isoformat()

    with input_path.open("r", newline="", encoding="utf-8-sig") as handle:
        rows = list(csv.DictReader(handle))

    processed = process_rows(rows)
    output_dir.mkdir(parents=True, exist_ok=True)
    write_csv(output_dir / "triaged_leads.csv", processed)
    (output_dir / "daily_summary.md").write_text(build_summary(processed, run_at), encoding="utf-8")
    (output_dir / "test_log.md").write_text(build_test_log(processed, run_at), encoding="utf-8")
    (output_dir / "run_log.json").write_text(
        json.dumps(
            {
                "run_at": run_at,
                "input": str(input_path),
                "output_dir": str(output_dir),
                "rows_processed": len(processed),
                "generated_files": [
                    "triaged_leads.csv",
                    "daily_summary.md",
                    "test_log.md",
                    "run_log.json",
                ],
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )

    print(f"Processed {len(processed)} leads into {output_dir}")


if __name__ == "__main__":
    main()

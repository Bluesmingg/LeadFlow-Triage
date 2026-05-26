# Runbook: Lead Intake Triage

## Purpose

This workflow helps an operator turn raw inbound leads into a clean review queue with validation status, intent, score, owner, next action, and email draft.

## Required Inputs

CSV columns:

- `lead_id`
- `received_at`
- `name`
- `email`
- `company`
- `source`
- `message`
- `budget`
- `region`

Required fields:

- `name`
- `email`
- `message`

## Run Command

From this directory:

```powershell
py triage_leads.py --input data\sample_leads.csv --output-dir outputs
```

If `python` is configured directly:

```powershell
python triage_leads.py --input data\sample_leads.csv --output-dir outputs
```

## Expected Outputs

- `outputs/triaged_leads.csv`: row-level operational result.
- `outputs/daily_summary.md`: summary for the client or sales owner.
- `outputs/test_log.md`: acceptance evidence.
- `outputs/run_log.json`: run metadata.

## Operating Procedure

1. Export new leads from the client source system as CSV.
2. Confirm the column names match the required input shape.
3. Run the command above.
4. Open `outputs/daily_summary.md`.
5. Review Hot leads first.
6. Review `Needs review` and `Duplicate` rows before any outreach.
7. Copy approved email drafts into the client's email or CRM manually.

## Failure Handling

| Symptom | Likely cause | Action |
| --- | --- | --- |
| Script cannot start | Python launcher missing | Try `python` instead of `py`, or install Python 3.12+ |
| Empty output | CSV has no rows | Check source export |
| Missing columns | Client CSV changed | Map columns before running |
| Many `Needs review` rows | Bad source data | Fix source form validation |
| Duplicate false positives | Shared team email | Add company or phone matching rules |

## Human Approval Gates

- Email drafts are never sent automatically.
- Duplicate rows require human merge/review.
- Invalid rows require data cleanup before routing.
- High-risk verticals such as healthcare or finance should keep manual approval before every customer-facing message.

## Maintenance Notes

- Update `INTENT_RULES` in `triage_leads.py` when the client adds new lead categories.
- Update `OWNER_BY_INTENT` when routing owners change.
- Keep a small regression CSV with happy path, duplicate, invalid email, and missing field cases.
- For production, add logging/monitoring in the workflow platform, not only local files.

## Rollback / Disable

This local demo is disabled by not running the script. In a production workflow tool, disable the trigger first, then pause downstream send/write actions.

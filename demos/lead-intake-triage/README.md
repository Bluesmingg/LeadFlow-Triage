# Lead Intake Triage Demo

This is a local, no-token demo for the AI Execution Studio offer.

It simulates a common SMB workflow:

1. Import leads from a CSV export.
2. Validate required fields.
3. Detect duplicate contacts.
4. Classify lead intent.
5. Score urgency.
6. Assign a human owner or queue.
7. Draft follow-up emails for human review.
8. Generate an operator-facing summary and test log.

## Run

```powershell
py triage_leads.py --input data/sample_leads.csv --output-dir outputs
```

If `python` is configured directly on your machine, this also works:

```powershell
python triage_leads.py --input data/sample_leads.csv --output-dir outputs
```

## Outputs

- `outputs/triaged_leads.csv`: clean operational output.
- `outputs/daily_summary.md`: customer-facing summary.
- `outputs/test_log.md`: QA evidence for handoff.
- `outputs/run_log.json`: machine-readable run metadata.

## Scope

This demo uses mock data only. It does not call external APIs, send emails, write to a CRM, or require customer credentials.

## Handoff Assets

- `docs/DELIVERY_REPORT_SAMPLE.md`: sample client-facing delivery report.
- `docs/RUNBOOK.md`: operator runbook and maintenance notes.
- `docs/HANDOVER_SCRIPT.md`: 3-minute walkthrough script.

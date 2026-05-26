# Sample Delivery Report: Lead Intake Triage Pilot

Client: Demo SMB
Workflow: Lead intake triage from CSV export
Delivery date: 2026-05-23

## Executive Summary

This pilot converts a manual lead review process into a local workflow that validates incoming leads, detects duplicates, classifies intent, scores urgency, assigns an owner, and drafts follow-up emails for human review.

No emails are sent automatically. No CRM, inbox, or third-party API is called. The demo uses mock CSV data only.

## Delivered Assets

- Runnable triage script: `triage_leads.py`
- Mock source data: `data/sample_leads.csv`
- Triaged output: `outputs/triaged_leads.csv`
- Daily summary: `outputs/daily_summary.md`
- Test evidence: `outputs/test_log.md`
- Run metadata: `outputs/run_log.json`
- Operator runbook: `docs/RUNBOOK.md`
- Handover script: `docs/HANDOVER_SCRIPT.md`

## Workflow Implemented

1. Read new leads from a CSV export.
2. Validate required fields: name, email, message.
3. Validate email format.
4. Detect duplicate contacts by normalized email.
5. Classify lead intent with deterministic keyword rules.
6. Score lead urgency using budget, intent, source, and urgency language.
7. Assign an owner or queue.
8. Generate a follow-up email draft for human review.
9. Write output files and QA evidence.

## Sample Run Results

Run file: `outputs/daily_summary.md`

| Metric | Result |
| --- | ---: |
| Leads processed | 10 |
| Hot leads | 2 |
| Warm leads | 5 |
| Duplicate leads | 1 |
| Needs review | 2 |
| Automatic sends | 0 |

## Exceptions Found

| Lead | Issue | Handling |
| --- | --- | --- |
| L-1005 | Duplicate of L-1002 | Merge with original lead and avoid duplicate follow-up |
| L-1006 | Missing name | Manual review before routing |
| L-1007 | Invalid email | Manual review before routing |

## Acceptance Evidence

| Case | Result |
| --- | --- |
| Happy path lead routing | PASS |
| Missing required field handling | PASS |
| Invalid email handling | PASS |
| Duplicate detection | PASS |
| Human approval gate | PASS |
| No automatic send | PASS |

## Recommended Production Next Step

For a real client, the next implementation would replace the CSV export with one controlled integration:

- Google Forms or Typeform trigger.
- HubSpot, Airtable, or Google Sheets output.
- Slack/email notification to the human reviewer.
- Optional AI enrichment only after deterministic validation is stable.

## Known Limitations

- Intent classification is keyword-based for transparency.
- No live CRM writeback is included in this demo.
- Email drafts are plain text and must be reviewed by a human before sending.
- Duplicate detection uses email only; production may also use company, phone, and CRM IDs.

## Security Notes

- No customer credentials are required.
- No token is read, stored, or printed.
- No external network call is made.
- Production access should use client-owned OAuth or limited invited access, not shared passwords.

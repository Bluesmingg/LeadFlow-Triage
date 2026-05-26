# LeadFlow Triage

A portfolio-ready lead intake automation demo for a small AI execution studio.

This project shows how a messy inbound lead list can be turned into a clean, human-reviewed sales/ops queue with validation, duplicate detection, intent classification, urgency scoring, owner routing, draft follow-up emails, QA evidence, and handoff documentation.

It is designed for Upwork proposals, client discovery calls, and first-pilot conversations around production-grade workflow automation.

**GitHub description:** No-token lead intake automation demo that validates, deduplicates, scores, routes, and drafts follow-ups for human-reviewed SMB workflows.

![Lead Intake Triage case study](portfolio/lead-intake-case-study/lead-intake-case-study-full.png)

## What It Does

The demo processes a mock CSV export of inbound leads and generates:

- A triaged lead queue with intent, score, temperature, owner, and next action.
- Duplicate and invalid lead handling.
- Human-reviewed email draft suggestions.
- A daily summary report.
- A QA test log.
- Run metadata.
- A client-facing delivery report, runbook, and 3-minute handover script.
- A screenshot-ready one-page portfolio case study.

The current version is intentionally local and safe: it does not call external APIs, send emails, write to a CRM, or require customer credentials.

## Best-Fit Client Scenarios

This workflow pattern fits teams that receive inbound leads from:

- Website forms
- Google Forms or Typeform
- HubSpot or other CRM exports
- Gmail/shared inboxes
- Shopify wholesale inquiries
- Ad landing pages
- Support tickets that may contain sales opportunities

Typical buyers:

- B2B service firms
- Agencies
- Local service businesses
- Clinics or appointment-based teams
- Bookkeeping/accounting firms
- Ecommerce brands handling wholesale or partnership requests
- Small teams with no internal automation engineer

## Demo Output

Sample run summary:

| Metric | Result |
| --- | ---: |
| Leads processed | 10 |
| Hot leads surfaced | 2 |
| Warm leads queued | 5 |
| Duplicates caught | 1 |
| Needs review | 2 |
| Automatic sends | 0 |

QA cases currently covered:

- Happy path routing
- Missing required field
- Invalid email
- Duplicate detection
- Human approval gate
- No automatic send

## Project Structure

```text
.
|-- demos/
|   `-- lead-intake-triage/
|       |-- data/sample_leads.csv
|       |-- docs/
|       |   |-- DELIVERY_REPORT_SAMPLE.md
|       |   |-- HANDOVER_SCRIPT.md
|       |   `-- RUNBOOK.md
|       |-- outputs/
|       |   |-- daily_summary.md
|       |   |-- run_log.json
|       |   |-- test_log.md
|       |   `-- triaged_leads.csv
|       |-- README.md
|       `-- triage_leads.py
|-- portfolio/
|   `-- lead-intake-case-study/
|       |-- index.html
|       |-- lead-intake-case-study.png
|       `-- lead-intake-case-study-full.png
|-- proposals/
|   `-- TAILORED_UPWORK_PROPOSALS.md
|-- ACCEPTANCE_CHECKLIST.md
|-- CLIENT_INTAKE.md
|-- DELIVERY_PLAYBOOK.md
|-- DEMO_BACKLOG.md
|-- LANDING_PAGE_DECISION.md
|-- OFFER_ONE_PAGER.md
`-- UPWORK_PROPOSAL_TEMPLATES.md
```

## Run The Demo

Requirements:

- Python 3.12+ recommended.
- No package install required.

From the demo directory:

```powershell
cd demos\lead-intake-triage
py triage_leads.py --input data\sample_leads.csv --output-dir outputs
```

If your machine maps Python directly:

```powershell
python triage_leads.py --input data\sample_leads.csv --output-dir outputs
```

Generated files:

- `outputs/triaged_leads.csv`
- `outputs/daily_summary.md`
- `outputs/test_log.md`
- `outputs/run_log.json`

## Portfolio Assets

Use this image as proof in proposals:

- `portfolio/lead-intake-case-study/lead-intake-case-study-full.png`

Open this file locally to view or print the case study:

- `portfolio/lead-intake-case-study/index.html`

## How This Becomes A Paid Pilot

The mock demo can be adapted into a 5-10 day paid workflow pilot:

1. Replace CSV input with a client-owned source such as Typeform, Google Forms, HubSpot, Shopify, Zendesk, or a shared inbox export.
2. Keep the first version in draft-only mode.
3. Write reviewed outputs to HubSpot, Airtable, Google Sheets, Slack, or an email draft queue.
4. Add visible logs, failure handling, duplicate handling, and a human approval point.
5. Deliver a test log, runbook, and handover video.

## Security Boundary

This repo contains mock data only.

The workflow is designed around a no-secret handoff model:

- Do not ask clients for raw passwords or tokens.
- Use client-owned OAuth, screen share setup, or limited invited access.
- Keep customer-facing messages in draft mode until the client approves.
- Do not commit `.env` files, private keys, real customer exports, or production credentials.

## Status

Completed as a portfolio/proposal proof.

Not yet a production client integration.

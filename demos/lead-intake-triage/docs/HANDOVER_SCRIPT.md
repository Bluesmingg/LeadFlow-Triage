# 3-Minute Handover Script

## 0:00-0:20 - What this workflow does

This demo shows a lead intake triage workflow for a small business. It takes a raw CSV of inbound leads, validates the data, detects duplicates, classifies the request, scores urgency, assigns an owner, and creates follow-up email drafts for human review.

The important safety boundary is that it does not send emails, call a CRM, or require any credentials.

## 0:20-0:50 - Show the input

Open `data/sample_leads.csv`.

Point out the fields:

- lead id
- timestamp
- name and email
- company and source
- message
- budget and region

Explain that this could come from Google Forms, Typeform, HubSpot, Airtable, or a website form export in a production setup.

## 0:50-1:20 - Run the workflow

Run:

```powershell
py triage_leads.py --input data\sample_leads.csv --output-dir outputs
```

Explain that the workflow is local and deterministic. In production, this logic could be translated into n8n, Make, Zapier, Google Apps Script, or a small hosted job.

## 1:20-2:00 - Review operational output

Open `outputs/triaged_leads.csv`.

Show these columns:

- `intent`
- `score`
- `temperature`
- `owner`
- `duplicate_of`
- `validation_errors`
- `next_action`
- `draft_subject`
- `draft_body`

Call out that Hot and Warm leads get drafts, while duplicates and invalid rows are held for manual review.

## 2:00-2:35 - Review summary and QA evidence

Open `outputs/daily_summary.md`.

Mention the demo result:

- 10 leads processed.
- 2 Hot leads.
- 5 Warm leads.
- 1 duplicate.
- 2 rows needing review.

Open `outputs/test_log.md` and show that the happy path, missing required field, invalid email, duplicate detection, human approval gate, and no-send behavior passed.

## 2:35-3:00 - Explain production handoff

For production, the next step would be connecting one client-owned source and one client-owned destination, such as Google Forms to HubSpot, or website form to Google Sheets and Slack.

The safe rollout path is:

1. Run in draft-only mode.
2. Review outputs with the client.
3. Add notifications.
4. Add CRM writes only after the client accepts the test log.

No shared passwords or raw tokens are needed. Access should use client-owned permissions, screen share, or limited invited access.

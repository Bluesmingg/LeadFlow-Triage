# Lead Intake Triage Daily Summary

Run time: 2026-05-26T04:16:06+00:00
Total leads processed: 10

## Routing Summary

| Temperature | Count |
| --- | ---: |
| Hot | 2 |
| Warm | 5 |
| Cold | 0 |
| Duplicate | 1 |
| Needs review | 2 |

## Intent Mix

| Intent | Count |
| --- | ---: |
| crm_automation | 2 |
| pricing | 2 |
| general | 2 |
| sales_demo | 1 |
| support_ops | 1 |
| partner_ops | 1 |
| appointment_intake | 1 |

## Hot Leads For Human Review

| Lead | Company | Intent | Score | Next action |
| --- | --- | --- | ---: | --- |
| L-1001 | Northstar Retail | sales_demo | 97 | Human reviews draft and responds within 4 business hours. |
| L-1009 | Rossi Foods | pricing | 83 | Human reviews draft and responds within 4 business hours. |

## Exceptions

| Lead | Issue | Action |
| --- | --- | --- |
| L-1005 | duplicate_of=L-1002 | Merge with original lead and avoid duplicate follow-up. |
| L-1006 | missing_name | Manual review: fix missing or invalid fields before routing. |
| L-1007 | invalid_email | Manual review: fix missing or invalid fields before routing. |

## Operator Notes

- No emails were sent. Drafts are generated for human review only.
- No external systems were called.
- Invalid and duplicate records are intentionally routed away from automatic follow-up.

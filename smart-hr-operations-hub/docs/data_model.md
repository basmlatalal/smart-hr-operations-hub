# Data Model

Google Sheets is used as a teaching database for **fictional** records only. Import each CSV from `data/sheets/` as a tab in one spreadsheet named `Smart HR Hub DB`, keeping the tab names below.

| Tab | Purpose | Key |
|---|---|---|
| Jobs | Open roles and required skills | `job_id` |
| Candidates | One row per application | `application_id` (unique `request_key` = hash of lowercased email + job_id, used for duplicate detection) |
| Employees | Employee master records | `employee_id` (mock ID, never a national ID number) |
| Documents | Onboarding document tracking | `document_id` |
| Requests | Certificate and other HR requests | `request_id` (unique `request_key` for idempotency) |
| AuditLogs | Who did what and when, no sensitive payloads | `event_id` |
| HR_Reviewers | Allow-list used to verify the acting reviewer | `reviewer_email` |

## Status enumerations

- **Candidates.stage:** `Applied` → `Under Review` → `Interview` → `Offer` → `Hired` / `Closed`; plus `Manual Review` (unreadable or unsupported file) and `Duplicate (Flagged)`.
- **Documents.review_status:** `Received`, `Missing`, `Needs Review`.
- **Documents.extraction_status:** `Not Started`, `Extracted`, `Unreadable`, `Failed`.
- **Requests.status:** `Request Received` → `Record Validation` → `Draft Prepared` → `Pending HR Approval` → `Approved` / `Rejected` → `PDF Exported` → `Delivered`; plus `Blocked`, `Failed (Retryable)`, `Failed (Permanent)`.
- **Employees.employment_status:** `Active`, `Former`.

## Shared-state fields on every request

`request_id`, `actor_role`, `request_type`, `status`, `owner`, `next_action`, audit timestamp. Every decision that changes a stage or certificate status is written to the sheet and to `AuditLogs`, never only held in LLM memory.

## Idempotency keys

- Candidate: `sha256(lower(email) + "|" + job_id)`
- Certificate request: `sha256(request_type + "|" + employee_id)` while an open or completed request exists
- Check the key and the current status **before** every create / send / export step.

## Onboarding completeness

`completeness % = Received documents / required documents × 100`. Required: national ID mockup, employment contract, qualification document. The experience record is optional and excluded from the denominator.

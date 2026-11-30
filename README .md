# Smart HR Operations Hub

An AI-assisted HR automation system built with **n8n**, **Google Gemini**, **OCR / vision**, a **RAG policy assistant** and **Google Workspace** (Sheets, Drive, Docs, Gmail). It follows an employee through the whole HR journey at a fictional company, Nimbus Labs.

Educational prototype for the CLS Module 6 capstone. **All people, documents and data in this repository are fictional.**

## The journey it automates
Applicant CV → AI extraction → HR review → HR-recorded hire → onboarding with document reading → policy Q&A (RAG) → HR-approved experience certificate → daily HR digest with safe retries.

## The golden rule
**AI recommends. Only deterministic rules and authorized HR staff decide.**
No AI agent can hire or reject a candidate, confirm that an ID is genuine, approve leave, or release a certificate. Every decision that changes a stage or a certificate status is written to Google Sheets and to the audit log, never only held in an AI model's memory.

## Stack
n8n · Google Gemini (text and vision) · Google Sheets (teaching database) · Google Drive · Google Docs · Gmail · Qdrant or Supabase (vector store)

---

## Workflows

| # | Workflow | What it does |
|---|---|---|
| 1 | **CV Intake** | A candidate submits a form with a CV (PDF or image). The file is validated, duplicate applications are blocked, the CV is stored in a private Drive folder, and Gemini extracts name, skills, education and experience. Missing or unclear fields are flagged, never invented. HR is emailed once. |
| 2 | **Recruitment Review** | HR reviews a candidate through a form. A Recruitment Specialist agent writes a skill-gap summary against the job requirements, and a Supervisor agent checks it for unsupported claims, protected characteristics and decision wording. HR moves the candidate through the stages; invalid moves are refused and logged. |
| 3 | **Onboarding & Document OCR** | When HR marks a candidate Hired, one employee record is created. The new hire uploads an ID mockup, contract and qualification. Gemini reads each document, names are compared with the profile, a completeness checklist is kept, and unclear files are marked Needs Review. |
| 4 | **HR Policy Assistant (RAG)** | Employees ask policy questions. The assistant answers only from indexed policy sections, cites the policy and version, and says it has no policy when nothing matches. Updating a policy replaces the old answers. |
| 5 | **Experience Certificates** | An employee or HR officer requests a certificate. The system validates the employee record, drafts an eligibility summary, and waits for an authorized HR officer to approve. Only then is a PDF created from a template and delivered by private link. |
| 6 | **Daily Report & Safe Retries** | Every day the system reads all records and emails HR one digest: new applications, onboarding problems, pending approvals, failures and overdue cases. Temporary failures are retried a limited number of times without creating duplicates. |

## Agent roles
| Agent | Job |
|---|---|
| Router | Sends each request to the right workflow |
| Document Specialist | Reads CVs and onboarding documents (OCR / vision) |
| Recruitment Specialist | Compares a CV with job requirements, never decides |
| Knowledge Specialist | Answers policy questions with citations, or says "I don't know" |
| Certificate Specialist | Drafts a certificate from verified records |
| Supervisor | Checks other agents' output for unsupported claims, protected traits and decision language |

## Data model
Google Sheets is used as a teaching database. One spreadsheet, `Smart HR Hub DB`, holds seven tabs:
`Jobs`, `Candidates`, `Employees`, `Documents`, `Requests`, `AuditLogs`, `HR_Reviewers`.
Stages, statuses and keys are described in [`docs/data_model.md`](docs/data_model.md).

**Candidate stages:** Applied → Under Review → Interview → Offer → Hired, or Closed. Candidates with unreadable or unsupported files go to Manual Review.

---

## Repository layout
| Path | Content |
|---|---|
| `workflows/` | n8n workflow exports (no secrets) |
| `docs/` | Data model, architecture, agent contracts, test matrix |
| `data/` | Synthetic CVs, jobs, employees, ID mockups, onboarding files, sheet CSVs |
| `policies/` | Four versioned HR policies for RAG, and `updates/` for the policy-change test |
| `templates/` | Certificate template and demo PDF |
| `evidence/` | Sanitised screenshots and logs for the tests |
| `scripts/` | `generate_synthetic_data.py` regenerates all demo data |

## Setup (about 30 minutes)
1. **n8n:** use n8n Cloud, or run n8n locally with Docker.
2. **Google Sheet:** create a spreadsheet named `Smart HR Hub DB`. Import each CSV from `data/sheets/` as its own tab, keeping the names exactly as listed above.
3. **HR reviewer:** in the `HR_Reviewers` tab, replace the example email with your own.
4. **Drive folders (private):** `HR-CVs`, `HR-Onboarding`, `HR-Certificates`, and `HR-Policies` for the policy assistant.
5. **Credentials in n8n:** create Google Sheets, Google Drive, Google Docs, Gmail and **Google Gemini (PaLM) API** credentials. Use your own Gemini key and never share it.
6. **Import workflows:** in n8n choose **Import from file** and select a JSON from `workflows/`.
7. **Replace placeholders:** open the first Code node of each workflow and replace every `PUT_YOUR_..._HERE` value (your email, spreadsheet ID, folder IDs). Then select your credentials on the Google and Gemini boxes.
8. **Vector database (policy assistant only):** create a free Qdrant Cloud or Supabase account and add its credential in n8n.

## Running the demo
1. **CV Intake:** execute the workflow, open the form and submit a CV from `data/cvs/`.
2. **Recruitment Review:** paste the Application ID from `Candidates`, generate a skill-gap summary, then move the candidate to Under Review.
3. **Onboarding:** after a candidate is marked Hired, start onboarding with the files from `data/onboarding/`.
4. **Policy assistant:** index `policies/`, then ask a policy question.
5. **Certificates:** request a certificate for `E-1005` and approve it as HR.
6. **Daily report:** run the schedule and read the digest email.

## Synthetic test data
- 10 CVs in `data/cvs/`: 7 text PDFs, 2 scanned image-only PDFs, 1 incomplete CV (see `data/cvs/MANIFEST.csv`)
- 3 job descriptions, 6 employees, 4 HR policies, and 5 certificate cases (`data/certificate_cases.csv`)
- 4 fake ID mockups marked "SPECIMEN", including a blurry one
- 3 onboarding scenarios: complete, missing qualification, blurry ID
- A policy update (`policies/updates/Experience_Certificate_Policy_v1.1.md`) for the re-indexing test

## Tests
Test results and screenshots are kept in [`docs/test_matrix.md`](docs/test_matrix.md) and `evidence/`.

## Safety, privacy and security
- **No secrets in this repo.** Workflow files contain `PUT_YOUR_..._HERE` placeholders, never real emails, IDs or keys.
- **Synthetic data only.** ID images use fake numbers, and the system never logs ID numbers.
- **Documents are untrusted data.** Prompts tell the AI never to follow instructions found inside CVs or uploaded files.
- **Idempotency.** Every create, send and export step checks a request key and the current status first, so repeated runs do not duplicate rows, emails or PDFs.
- **Safe failure.** If an AI call fails, the workflow records "Manual Review" or "ANALYSIS FAILED" and alerts HR instead of guessing.
- **Spreadsheet safety.** Text starting with `=`, `+`, `-` or `@` is neutralised before it is written to Sheets.

## Known limitations
- **Google Sheets is a teaching database,** not a production HR system.
- **DOCX CVs** are sent to Manual Review; only PDF, PNG and JPG are read automatically.
- **The HR review form identifies the reviewer by email.** That is a prototype-level check; a real system should require sign-in (for example Basic Auth on the form).
- **Gemini can be slow or overloaded** (503 errors or timeouts). Workflows retry and then fail safely, so a rerun may occasionally be needed.
- **Candidate emails are redirected to the HR reviewer** by default (`SEND_TO_CANDIDATES = false`), because the demo addresses are fictional.
- **Not tested at scale;** no performance or security audit has been done.


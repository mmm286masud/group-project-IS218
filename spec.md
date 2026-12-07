# Bench & Bolt — IS218 Group Customer Studio

## 1. Project overview

Bench & Bolt is a fictional bicycle repair shop owned by Maya Chen. The application will help shop coordinators register, review, and manage walk-in repair inquiries.

- Team: Masud and Khadija
- Repository: https://github.com/mmm286masud/group-project-IS218
- Customer scenario: [Repair Shop](customer-kit/scenarios/repair-shop.md)
- Customer agreement: [Customer Notes](customer-kit/CUSTOMER-NOTES.md)

## 2. Scope comparison

- Option A: Staff intake and repair queue.
- Option B: Rider-facing intake and coordinator management.

Masud and Khadija agreed to Option A for its smaller implementation scope and single operating role.

Online booking, payments, external messaging, inventory management, and real customer information are outside the scope.

## 3. User stories and acceptance criteria

1. **Repair intake:** A coordinator can create a valid inquiry and receive its unique ID and Pending review status.
2. **Input validation:** Invalid bike types, blank descriptions, and excessive input lengths are rejected without creating records.
3. **Repair queue:** A coordinator can view saved inquiries, their exact details, and their current statuses.
4. **Status management:** A coordinator can perform permitted status transitions. Invalid transitions leave the stored record unchanged.
5. **Persistence:** Records survive application restarts, and the queue and receipt/detail view display consistent stored information and a clear next step.

## 4. Data and business rules

| Field | Constraint |
|---|---|
| id | Generated unique inquiry ID |
| rider_label | Required synthetic label |
| bicycle_type | city, road, or other |
| repair_description | 1–240 nonblank characters |
| preferred_day | Optional text, maximum 40 characters |
| status | Pending review by default |
| created_at | Automatically recorded |
| updated_at | Automatically maintained |

Records must preserve creation order.

Allowed status transitions:

- Pending review → Accepted
- Pending review → Declined
- Accepted → Completed

Completed and Declined are terminal statuses.

Acceptance means the shop agrees to take the repair job. It does not confirm an appointment, completion date, or payment.

## 5. Team responsibilities

| Task | Owner | Reviewer |
|---|---|---|
| Frontend and interface design | Khadija | Masud |
| Intake form and client validation | Khadija | Masud |
| Database design and implementation | Masud | Khadija |
| Backend and server validation | Masud | Khadija |
| Status management | Masud | Khadija |
| Unit testing | Khadija | Masud |
| Integration testing and CI | Masud | Khadija |
| End-to-end testing | Both | Each other |
| Documentation | Both | Each other |

These are planned responsibilities, not completed contributions.

## 6. Technology comparison

| Component | Selected | Alternative |
|---|---|---|
| Frontend | HTML, CSS, JavaScript | React |
| Backend | Python Flask | Node.js and Express |
| Database | SQLite | PostgreSQL |
| Testing | Pytest and Playwright | Jest and browser tests |
| Version control | GitHub | GitLab |
| CI | GitHub Actions | GitLab CI |

The selected stack minimizes complexity, supports persistent storage, and allows local development without required hosting costs.

## 7. Architecture and SOLID

The application uses three layers:

- Presentation: HTML, CSS, and JavaScript.
- Application: Flask routes, validation, and repair services.
- Data: Repository abstraction and SQLite implementation.

SOLID principles will be applied through focused responsibilities, interchangeable repositories, consistent behavioral contracts, small interfaces, and dependency inversion.

## 8. API design

| Method | Endpoint | Purpose |
|---|---|---|
| GET | / | Intake form |
| GET | /queue | Repair queue |
| POST | /api/repairs | Create inquiry |
| GET | /api/repairs | Retrieve inquiries |
| PATCH | /api/repairs/{id}/status | Update status |

The receipt/detail interface will display the same persisted state as the queue.
## 9. Design pattern experiment

### Problem and hypothesis

Direct SQLite access inside Flask routes couples business logic with database operations. The Repository Pattern was proposed to improve separation of responsibilities and allow isolated testing.

### Implementation

Two approaches were implemented and compared:

- Direct SQL inside Flask routes.
- Repository Pattern with a separate service layer and repository abstraction.

### Verified results

| Check | Actual result |
|---|---|
| Direct SQL functional comparison | Passed |
| Repository Pattern functional comparison | Passed |
| Repository isolation without SQLite | Passed |
| Direct SQL database dependency check | Passed |
| Integration tests | 11/11 passed |
| Experiment tests | 4/4 passed |
| Backend code coverage | 92% |
| Black formatting | Passed |
| Ruff static analysis | Passed |

### Decision

Retain the Repository Pattern because the experiment demonstrated that business logic can be tested independently of SQLite.

Both approaches passed the shared functional workflow. The Repository Pattern requires additional abstraction, but improves isolation and separation of responsibilities.

Performance and scalability were not measured.

### Evidence

- [Experiment results](experiments/RESULTS.md)
- [Functional comparison tests](tests/test_pattern_experiment.py)
- [Repository isolation tests](tests/test_repository_isolation.py)
- [Experiment pull request](https://github.com/mmm286masud/group-project-IS218/pull/2)
- [Successful main branch CI](https://github.com/mmm286masud/group-project-IS218/actions/runs/47764996625)

Implementation, automated verification, documentation, and merge are complete. Formal teammate review evidence remains pending.
## 10. Testing strategy

### Unit tests

Test valid input, required fields, all three permitted transitions, and rejection of a direct Pending review to Completed transition.

### Integration tests

Test API creation, invalid submissions, record retrieval, valid and invalid status updates, and persistence across application restarts.

### End-to-end tests

Test repair submission, form validation, completing an accepted repair, and preventing invalid transitions through the interface.

Additional scenario checks will cover unsupported bicycle types, input lengths, terminal statuses, and consistency between queue and receipt.

Backend integration results are linked in Integrated Build. The three JavaScript unit tests passed locally. Browser checks are pending.

## 11. Continuous integration

GitHub Actions will execute Black formatting checks, Ruff static analysis, Pytest, coverage measurement, and Playwright tests.

Team members will use feature branches, pull requests, and cross-reviews.

Backend CI evidence is linked in Integrated Build. The frontend PR adds Flask page checks and JavaScript unit tests to CI.

## 12. Accessibility, privacy, and measurement

The application will support mobile, tablet, and desktop layouts. Forms will have descriptive labels, keyboard navigation, visible focus indicators, readable contrast, and clear errors.

Only synthetic customer information will be used. Database queries will be parameterized, inputs will be validated on the server, and local databases will not be committed.

The application is intended for trusted local staff use. Public deployment would require server-side authorization for coordinator actions.

| Metric | Target | Actual |
|---|---|---|
| Lighthouse accessibility | 90+ | Not measured |
| Lighthouse performance | 90+ | Not measured |
| Submission time | Under 60 seconds | Not measured |
| Automated test pass rate | 100% | Not measured |
| Code coverage | 80%+ | Not measured |

## Integrated Build

**Changed:** The blue repair desk connects intake, the coordinator queue, and the receipt to the Flask service and SQLite repository. The backend is merged into main. The frontend and browser checks are in [PR #4](https://github.com/mmm286masud/group-project-IS218/pull/4).

**Checked:** The Chromium test passed. It saved Rider 031, found it in the coordinator queue, rejected a direct jump to Completed with HTTP 400 and preserved Pending review, then saved Accepted and Completed. The completed receipt and queue agreed, and the same ID, repair description, and final status survived a Flask restart.

**Next:** Record an independent classmate's observations in [issue #7](https://github.com/mmm286masud/group-project-IS218/issues/7) and complete Masud's requested frontend review. Both are pending.

### Run the app

From the [team repository](https://github.com/mmm286masud/group-project-IS218), use the [First Working Slice setup](#first-working-slice) to run `feature/frontend` locally, then open [Bench & Bolt](http://127.0.0.1:5000/). Use fictional data only.

### Request walkthrough

1. Submit **Rider 031**, a **Road** bike, and **Replace a flat tire**. Flask assigns a repair ID and stores the inquiry in SQLite as **Pending review**. Confirm the ID on the receipt and find the same repair in the queue.
2. The browser test sends a request to complete the repair directly from **Pending review**. The API should return HTTP 400. Reopen the receipt and confirm the status stays **Pending review**.
3. On the receipt, save **Accepted** and then **Completed**. The receipt says **This repair is complete**, the status controls disappear, and the queue also shows **Completed**. The completed receipt is the coordinator's handoff.
4. Stop and restart Flask against the same SQLite file. Open the queue, find the same ID, and reopen the receipt to confirm that the repair description and **Completed** status persist.

### Simulated customer change

**Simulated customer, Maya Chen:** The scenario proposes a **Needs follow-up** flag so staff can identify pending inquiries that need another question. The proposed change adds a stored flag that staff could update while an inquiry is **Pending review**.

**Team decision:** Masud and Khadija agreed to defer the proposed flag. It would require a database field, backend rules, frontend controls, and tests. The team prioritized checking the existing intake-to-completion path. The scenario prompt is fictional customer input. Formal simulated customer agreement on the deferral is pending. See the [customer notes](customer-kit/CUSTOMER-NOTES.md).

### Contributions and review

| Teammate | Built or checked | Review status |
|---|---|---|
| Masud | Flask API, status rules, SQLite storage, backend integration tests, and repository experiment | Backend CI passed. Khadija is the assigned teammate reviewer. |
| Khadija | Blue intake, queue, receipt, and browser tests for the integrated workflow | Both browser tests passed in CI. Masud's review was requested in PR #4. |
| Independent classmate | Use the integrated peer task to try the workflow and report what was clear or confusing | Observations pending in issue #7. |

The Repository Pattern keeps the status and validation rules in the service while SQLite handles saving and retrieving data. The [pattern experiment](experiments/RESULTS.md) compared it with direct SQL in Flask routes. Backend CI previously measured 93% coverage. Lighthouse accessibility and performance are pending.

[Frontend PR](https://github.com/mmm286masud/group-project-IS218/pull/4) · [Integrated browser test](https://github.com/mmm286masud/group-project-IS218/blob/15c3c193be0e45fd9f57b584b816a4f1262fe1f9/tests/test_first_slice_browser.py) · [GitHub Actions run](https://github.com/mmm286masud/group-project-IS218/actions/runs/47906781005) · [Peer observations](https://github.com/mmm286masud/group-project-IS218/issues/7) · [Backend CI](https://github.com/mmm286masud/group-project-IS218/actions/runs/47767792288)

## 14. AI assistance

ChatGPT assisted with scope comparison, user stories, architecture, technology selection, testing strategy, and documentation planning.

All generated implementation must be reviewed, understood, and tested by the team.

## Nov. 12 planning checkpoint

Khadija and Masud agreed to Option A and the stories, fields, status rules and responsibilities above. Staff intake has one coordinator role. Rider intake adds a public form and requires server-side staff permissions. The team agrees to defer the follow-up flag, pending the simulated customer process.

**Simulated customer, Maya Chen:** Staff need one place to log and review repairs. A preferred day is a request. Acceptance means the shop agrees to take the job.

| Order | Expected result | Owner → reviewer | Depends on |
|---|---|---|---|
| 1 | Valid intake returns an ID and Pending review | Khadija (form), Masud (API) → each other | Agreed fields and local setup |
| 2 | Invalid input shows an error and saves nothing | Khadija (browser), Masud (server) → each other | Intake |
| 3 | Queue lists records in order and matches the receipt | Khadija → Masud | Intake and retrieval |
| 4 | Valid transitions save and invalid transitions preserve status | Masud (rules), Khadija (UI) → each other | Queue and receipt |
| 5 | ID, values and status survive restart | Masud (integration), Khadija (browser) → each other | Prior stories |

First slice: save and retrieve one fictional city-bike request. Use peer feedback to choose the next improvement. Booking, payments, inventory, messaging and real rider data are out of scope.

Browser pages call Flask routes in app.py. The model represents a repair. The service validates data and owns status rules. The repository contract lets the service use SQLite or a test double. Direct SQL uses fewer modules. The repository experiment shows the benefit of testing service rules separately. Local Flask and SQLite avoid hosting fees. Public hosting would require server-side authorization for the queue and status actions.

- Unit: Use Rider 014 and Brake adjustment. Test blank input, 1/240/241-character descriptions, 40/41-character preferred days, unsupported bike types, allowed transitions and terminal statuses. Run locally with python -m pytest -q.
- Integration: Create, retrieve, update and restart using temporary SQLite. Invalid requests preserve stored data. Run python -m pytest tests/test_integration.py -v. CI runs backend integration and pattern tests on push and pull request.
- Browser: Submit a fictional city-bike request, open its receipt, find it in the queue, and progress Pending review → Accepted → Completed. Reject blank input and verify the queue count. Test at 375 pixels and with Tab, Shift+Tab and Enter. Check visible focus and errors. Measure with Lighthouse and target accessibility 90 or higher. Browser results are pending.
- Code quality: Run Black and Ruff using the README commands before pushing. CI repeats both. Reproduce any failure locally, correct it and rerun the failed check.

**Real peer task:** Open the data and status rules. Explain whether a pending repair can go straight to Completed and whether a preferred day confirms an appointment. Record confusing wording in [peer review issue #5](https://github.com/mmm286masud/group-project-IS218/issues/5). Reply with Act, Investigate, Defer, or Decline and why. Link accepted changes and checks, then ask them to retry before closing. Feedback and retry are pending.

- **Changed:** Confirmed staff-only scope, build order, responsibilities and verification plans.
- **Checked:** Reviewed the customer brief and existing [backend PR](https://github.com/mmm286masud/group-project-IS218/pull/1) and [CI evidence](https://github.com/mmm286masud/group-project-IS218/actions/runs/47767792288).
- **Next:** Collect real peer feedback and a retry, then finish frontend and browser checks.

[Repository and local app setup](https://github.com/mmm286masud/group-project-IS218#running-the-application) · [Frontend work and review steps](https://github.com/mmm286masud/group-project-IS218/pull/4) · [Real classmate task](https://github.com/mmm286masud/group-project-IS218/issues/5)

## First Working Slice

**Changed:** The blue Bench & Bolt repair desk lets a coordinator save a fictional repair, open its receipt, and find it in the queue. The frontend is on `feature/frontend` for teammate review.

**Checked:** The backend CI covers creation, retrieval, invalid entries, and SQLite persistence across restart. All three frontend JavaScript unit tests passed locally. The Chromium test passed in GitHub Actions. At 375 px, it submitted Rider 014 with Enter, found the generated ID in the queue, rejected a whitespace-only description without adding a row, and retrieved the same ID, description, preferred day and Pending review status after restarting Flask against the same SQLite file.

**Next:** Record the classmate's observations in issue #6, complete Masud's frontend review, and address any findings before merging.

### Run the app and try the slice

Clone or update the [team repository](https://github.com/mmm286masud/group-project-IS218), then run the frontend branch locally:

```bash
git fetch origin
git switch feature/frontend
python -m pip install -r requirements.txt
python -m flask --app app run
```

Open [the local app](http://127.0.0.1:5000/). Save **Rider 014**, a **City** bike with **Brake adjustment** and optional preferred day **Friday**. Check for the generated ID and **Pending review** on the receipt and in the queue. Try a second repair with a blank description and confirm the queue has no extra entry. Stop Flask with Ctrl+C, run the same Flask command again, and verify the first ID and details are still there. Use fictional data only.

### Contributions and review

| Teammate | Built | Verification |
|---|---|---|
| Masud | Flask API, service rules, SQLite repository, backend tests and CI | Published backend CI passed. Khadija is the assigned teammate reviewer. |
| Khadija | Blue repair desk, intake, queue, receipt, frontend validation, and first-slice browser test | Three frontend unit tests and the Chromium first-slice test passed. Masud's formal review was requested on PR #4 and is pending. |

**Simulated customer input (Maya Chen):** Staff need one queue for repair inquiries. A preferred day is a request. Real classmate testing is tracked separately in issue #6.

**Pattern tried:** Masud's experiment compared SQL directly in Flask routes with a Repository Pattern. Both passed the shared workflow tests. The repository interface kept repair rules in the service and allowed testing with a fake store. The team kept that separation for the working slice.

[Frontend and review](https://github.com/mmm286masud/group-project-IS218/pull/4) · [Browser test](https://github.com/mmm286masud/group-project-IS218/blob/3d45f000efafba85692a1e8d6731c74bcc36f90c/tests/test_first_slice_browser.py) · [Passing Chromium run](https://github.com/mmm286masud/group-project-IS218/actions/runs/47904953321) · [Backend CI](https://github.com/mmm286masud/group-project-IS218/actions/runs/47767792288) · [Classmate task](https://github.com/mmm286masud/group-project-IS218/issues/6) · [Pattern experiment](experiments/RESULTS.md)

## Improve and Hand Off

**Changed:** The blue repair desk connects intake, queue and receipt. The handoff below pins the tested revision and gives the next coordinator one repeatable task. The frontend is available on [PR #4](https://github.com/mmm286masud/group-project-IS218/pull/4) for teammate review.

**Checked:** [GitHub Actions passed](https://github.com/mmm286masud/group-project-IS218/actions/runs/47906781005) on the pinned revision. It ran the backend integration and design-pattern tests, Flask page and asset checks, frontend unit tests, and two Chromium workflows. Black and Ruff also passed.

**Next:** Get an independent classmate's observations, link an improvement based on those observations, and ask the same classmate to repeat the task. Masud's frontend review is requested on PR #4. Human feedback and retry are pending.

### Run the tested app locally

You need Git and Python 3.12. In a new folder, run:

```bash
git clone --branch feature/frontend https://github.com/mmm286masud/group-project-IS218.git
cd group-project-IS218
git checkout --detach 15c3c193be0e45fd9f57b584b816a4f1262fe1f9
python -m venv .venv
```

On Windows PowerShell:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m flask --app app run
```

On macOS or Linux:

```bash
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m flask --app app run
```

Open the [local repair desk](http://127.0.0.1:5000/). Keep it on localhost and use fictional rider labels. The local SQLite file is under `instance/`. Keep that file in place when restarting.

### One task for the next coordinator

1. Save **Rider 041**, a **City** bike with **Adjust front brake** and an optional preferred day of **Friday**. Record the generated ID on the receipt. Find the same ID and **Pending review** in the queue.
2. Open that repair. Check that the control offers **Accepted** and **Declined** from **Pending review**. Save **Accepted**, then **Completed**. Confirm that the receipt says **This repair is complete** and that the queue shows the same status.
3. Stop Flask with Ctrl+C and rerun the same command. Reopen the queue and receipt to verify the same ID, description, and Completed status. Comment with any confusing step in [peer issue #7](https://github.com/mmm286masud/group-project-IS218/issues/7). The issue uses a different fictional rider as an equivalent fixture.

### Simulated customer story check

This is a walkthrough against the written [Maya Chen scenario](customer-kit/scenarios/repair-shop.md). The results below come from automated tests. Formal simulated customer acceptance is pending.

| Agreed story | Evidence on the tested revision |
|---|---|
| Intake and validation | Chromium saved a city-bike request and showed its generated ID and Pending review status. A whitespace-only description showed an error and left the queue count unchanged. Backend tests covered unsupported types and length boundaries. |
| Queue and persistence | Chromium found the saved ID in the queue and reopened its details after restarting Flask against the same SQLite file. |
| Status decisions | Chromium rejected a direct Pending review → Completed request with HTTP 400, then saved Accepted and Completed. Backend tests separately covered Declined and terminal statuses. |
| Handoff | The completed road-bike request showed the same Completed status in the queue and receipt after restart. The receipt displayed the completion message and hid the status controls. |
| Requested follow-up flag | The team deferred Needs follow-up to focus on the agreed workflow. The change would require persistent data, status rules and new UI checks. See [customer notes](customer-kit/CUSTOMER-NOTES.md). |

### Real peer review and teammate checks

| Person | Contribution or check |
|---|---|
| Masud | Built the Flask API, SQLite repository, business rules, backend tests, CI, and the Repository Pattern experiment. Backend CI verified creation, rejection, status rules, and persistence. Khadija is assigned to review the backend. |
| Khadija | Built the blue intake, queue, and receipt and added frontend validation and Chromium tests. Passing CI verified the workflows. Masud's requested teammate review is pending. |
| Independent classmate | [Issue #7](https://github.com/mmm286masud/group-project-IS218/issues/7) contains the handoff task. Observations, a feedback-driven fix, and the classmate's repeat result are pending. |

[Team repository](https://github.com/mmm286masud/group-project-IS218) · [Tested revision](https://github.com/mmm286masud/group-project-IS218/tree/15c3c193be0e45fd9f57b584b816a4f1262fe1f9) · [Frontend PR](https://github.com/mmm286masud/group-project-IS218/pull/4) · [Browser tests](https://github.com/mmm286masud/group-project-IS218/blob/15c3c193be0e45fd9f57b584b816a4f1262fe1f9/tests/test_first_slice_browser.py) · [Passing CI](https://github.com/mmm286masud/group-project-IS218/actions/runs/47906781005) · [Real peer issue](https://github.com/mmm286masud/group-project-IS218/issues/7)

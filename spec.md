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

Masud selected Option A. It provides a smaller application with one operating role and fewer security and implementation complexities. Khadija's agreement remains pending.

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

Compare direct SQLite access in Flask routes with the Repository Pattern.

The hypothesis is that repositories improve separation of responsibilities and isolated testing, at the cost of additional abstraction.

Actual implementation, test results, AI suggestion evaluation, and final conclusions: Pending.

## 10. Testing strategy

### Unit tests

Test valid input, required fields, all three permitted transitions, and rejection of a direct Pending review to Completed transition.

### Integration tests

Test API creation, invalid submissions, record retrieval, valid and invalid status updates, and persistence across application restarts.

### End-to-end tests

Test repair submission, form validation, completing an accepted repair, and preventing invalid transitions through the interface.

Additional scenario checks will cover unsupported bicycle types, input lengths, terminal statuses, and consistency between queue and receipt.

All results are currently pending.

## 11. Continuous integration

GitHub Actions will execute Black formatting checks, Ruff static analysis, Pytest, coverage measurement, and Playwright tests.

Team members will use feature branches, pull requests, and cross-reviews.

CI results: Not yet available.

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

## 13. Integrated Build

Implementation: Not started.

- First working feature: Pending.
- Setup and execution instructions: Pending.
- Automated test evidence: Pending.
- Customer change request: Not introduced.
- Real peer feedback issue: Pending.
- Feedback-driven changes: Pending.
- Retest: Pending.
- Individual contributions and reviews: Pending.
- Simulated customer acceptance: Pending.

## 14. AI assistance

ChatGPT assisted with scope comparison, user stories, architecture, technology selection, testing strategy, and documentation planning.

All generated implementation must be reviewed, understood, and tested by the team.
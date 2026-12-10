# Our simulated customer agreement

This is fictional customer practice. The simulated customer is Maya Chen of Bench & Bolt.

- Team: Masud and Khadija.
- Repository: https://github.com/mmm286masud/group-project-IS218
- Authoritative specification: [spec.md](../spec.md), including the planning checkpoint.
- Protected finishing week: Pending confirmation.

## Discovery and scope

- Customer need: One bicycle repair inquiry queue for shop coordinators.
- Options compared: Staff intake and rider-facing intake.
- Team agreement: Masud and Khadija chose Option A, staff intake, for its single role and smaller implementation scope. Both agreed to the stories, data rules, and work split in the specification.
- Statuses: Pending review → Accepted or Declined. Accepted → Completed. Declined and Completed are terminal.
- Out of scope: Booking, payments, inventory and external messaging.
- Data and deployment: Synthetic rider information only, for trusted local staff use.
- Simulated customer scope acceptance: Pending.

## Implementation and check evidence

- Backend implemented and merged. [Backend PR](https://github.com/mmm286masud/group-project-IS218/pull/1)
- Repair creation, retrieval, validation, status transitions, and persistence verified through backend integration tests. Published evidence reports 17 integration tests and 93% backend coverage. [CI run](https://github.com/mmm286masud/group-project-IS218/actions/runs/47767792288)
- Integrated frontend working slice and browser checks: Pending.

## Potential change

Masud proposed deferring a Needs follow-up flag. Khadija agrees. The estimate was 3–5 development hours and covers persistent storage, backend validation, frontend controls and tests. This is a team planning decision. Formal simulated customer introduction and agreement are pending.

## Final acceptance

- Chosen revision and reproducible setup: Pending.
- Happy path, rejected action, and restart demonstration: Pending.
- Simulated customer acceptance: Pending.
- Real classmate feedback, issue, change decision, and retry: Pending.

## AI assistance

ChatGPT helped review the customer brief, suggest stories and verification steps, and document the decisions confirmed by the team.
## Final acceptance walkthrough

The integrated Bench & Bolt application supports repair intake, input validation, repair status management, and persistent SQLite storage.

Local verification completed with 24 passing Python tests and 94% code coverage. The frontend and backend have been merged into main through PR #4.

The Needs follow-up feature was deferred to preserve the agreed project scope.

The implemented functionality satisfies the documented core requirements. Formal simulated customer acceptance has not yet been recorded.
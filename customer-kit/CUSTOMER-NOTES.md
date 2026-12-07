# Our simulated customer agreement

This is fictional customer practice, not a real client interview.

- Team members: Masud and Khadija.
- Shared repository: https://github.com/mmm286masud/group-project-IS218
- Selected scenario: Bench & Bolt.
- Simulated customer: Maya Chen.
- Current stage: Backend implemented and verified; frontend development in progress.
- Authoritative specification: [spec.md](../spec.md)
- Protected finishing week starts: Pending confirmation.

## Discovery and scope

- Customer need: A centralized bicycle repair inquiry queue.
- Intended user: Shop coordinator.
- Options compared: Staff intake and rider-facing intake.
- Selected option: A — Staff intake.
- Proposed reason: Lower implementation complexity and one operating role.
- Scope and stories: Approved by Masud; Khadija's agreement pending.
- User stories and acceptance criteria: See [spec.md](../spec.md).
- Statuses: Pending review, Accepted, Declined, Completed.
- Allowed transitions: Pending review to Accepted or Declined; Accepted to Completed.
- Completed and Declined are terminal.
- Deferred features: Online booking, payments, inventory, and external messaging.
- Data boundary: Synthetic customer information only.
- Deployment proposal: Trusted local staff application.
- Simulated customer scope agreement: Pending.
- Open questions: Team agreement and protected finishing week.
- Development and QA responsibilities: See [spec.md](../spec.md).
## Change request: Not introduced

- Backend working slice: Implemented and merged into main.
- Integrated frontend working slice: Pending.
- Repair creation, retrieval, validation, status transitions, and persistence: Verified through automated integration tests.
- Integration tests: 17/17 passed.
- Backend code coverage: 93%.
- Actual check evidence: https://github.com/mmm286masud/group-project-IS218/actions/runs/47767792288
- Change request and impact estimate: Pending.
- Implement or defer decision: Pending.
- Simulated customer agreement: Pending.
- Protected finishing week: Not yet confirmed.

### Proposed change request evaluation

**Potential change:** Allow coordinators to mark pending repair inquiries as Needs follow-up.

**Estimated implementation impact:**

| Component | Required changes |
|---|---|
| Database | Add a persistent boolean field |
| Backend | Implement flag update operations and validation |
| Business rules | Allow flag changes only while Pending review |
| Frontend | Add flag controls and display indicators |
| Testing | Verify persistence, permissions, status restrictions, and consistency |
| Estimated effort | 3–5 development hours, not measured |

**Masud's proposed decision:** Defer.

**Reason:** Prioritize the original repair inquiry workflow, frontend integration, testing, and submission requirements. The additional feature would increase implementation complexity and testing requirements.

**Team agreement:** Pending Khadija's confirmation.

**Simulated customer agreement:** Pending.

**Formal change introduction:** Pending confirmation of the first working slice and protected finishing week.

The original project scope remains unchanged.

## Final acceptance: Pending

- Chosen revision and reproducible setup: Pending.
- Happy path, rejected action, and restart evidence: Pending.
- Simulated customer acceptance: Pending.
- Real peer feedback issue: Pending.
- Meaningful change and retest: Pending.
- Individual contributions and reviews: Pending.

## AI assistance

ChatGPT assisted with project planning, scope comparison, architecture, testing strategy, and documentation.
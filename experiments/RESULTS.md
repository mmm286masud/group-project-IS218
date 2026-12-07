# Repository Pattern Experiment

## Objective

Evaluate whether the Repository Pattern improves testability and separation of responsibilities compared with direct SQLite access inside Flask routes.

## Hypothesis

The Repository Pattern allows business logic to be tested independently of the database, although it introduces additional classes and files.

## Approaches

- Approach A: Direct SQL inside Flask routes.
- Approach B: Flask routes, repair service, repository abstraction, and SQLite repository.

## Actual results

| Check | Result |
|---|---|
| Direct SQL functional comparison | Passed |
| Repository Pattern functional comparison | Passed |
| Repository isolation without SQLite | Passed |
| Direct SQL database dependency check | Passed |
| Existing integration tests | 11/11 passed |
| Experiment tests | 4/4 passed |
| Backend code coverage | 92% |
| Black formatting | Passed |
| Ruff static analysis | Passed |

Total automated test cases: 15 passed.

## Evidence

- Verified commit: 2d0ba4b2c658b6cc65e8707deed77da286c638cb
- GitHub Actions: https://github.com/mmm286masud/group-project-IS218/actions/runs/47763842909
- Functional comparison: ../tests/test_pattern_experiment.py
- Isolation experiment: ../tests/test_repository_isolation.py
- Direct SQL implementation: direct_sql.py

## AI suggestion evaluation

ChatGPT suggested using the Repository Pattern and dependency inversion to separate business rules from persistent storage. It also assisted with creating the alternative implementation and automated comparison tests.

The executed checks support the testability claim. The repair service successfully performed validation, record creation, and status transitions using a fake repository while SQLite connections were blocked.

Both implementations passed the shared functional workflow. Therefore, the experiment does not demonstrate that direct SQL produces incorrect functionality.

## Tradeoffs

The Repository Pattern requires additional abstractions and files. Direct SQL is simpler initially but couples the tested routes to database access.

The fake repository does not provide permanent storage and is intended only for testing.

Performance, scalability, and long-term maintenance costs were not measured.

## Conclusion

The experimental evidence supports retaining the Repository Pattern for Bench & Bolt because it allows business logic to be tested independently of SQLite.

## Proposed future improvements

- Define the repository contract before implementing storage.
- Introduce isolated business logic tests earlier in development.
- Expand the experiment to cover additional boundary cases.
- Evaluate whether the abstraction remains appropriate as the application grows.

Team review and individual reflections remain pending.
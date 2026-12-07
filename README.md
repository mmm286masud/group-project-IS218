# Bench & Bolt

## IS218 Group Customer Studio

Bench & Bolt is a bicycle repair inquiry management application developed for a fictional neighborhood bicycle repair shop. It allows shop coordinators to register, review, and manage repair requests.

## Team

- Masud — Backend development, database, integration testing, CI, and design pattern experiment.
- Khadija — Frontend development, interface design, and unit testing.

## Features

### Implemented backend

- Create repair inquiries.
- Validate submitted information.
- Retrieve saved repair inquiries.
- Manage repair status transitions.
- Preserve records across application restarts.
- Reject invalid requests and status transitions.

### In progress

- Frontend interface.
- Responsive design and accessibility.
- Browser-based end-to-end testing.

## Technology stack

- HTML, CSS, and JavaScript
- Python 3.12
- Flask
- SQLite
- Pytest
- Playwright
- Black
- Ruff
- GitHub Actions

## Architecture

The application follows a three-tier architecture and uses the Repository Pattern to separate business logic from database operations.

## Installation

Clone the repository:

```bash
git clone https://github.com/mmm286masud/group-project-IS218.git
cd group-project-IS218
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the virtual environment on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

On Linux or macOS:

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## Running the application

```bash
python -m flask --app app run
```

Backend health check:

http://127.0.0.1:5000/health

Repair queue API:

http://127.0.0.1:5000/api/repairs

## API endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | /health | Server health check |
| POST | /api/repairs | Create repair inquiry |
| GET | /api/repairs | Retrieve all inquiries |
| GET | /api/repairs/{id} | Retrieve individual inquiry |
| PATCH | /api/repairs/{id}/status | Update inquiry status |

## Status transitions

- Pending review → Accepted
- Pending review → Declined
- Accepted → Completed

Completed and Declined are terminal statuses.

## Automated testing

```bash
python -m pytest tests/test_integration.py tests/test_pattern_experiment.py tests/test_repository_isolation.py -v
```

## Code quality

```bash
python -m black --check app.py models repositories services tests experiments
python -m ruff check app.py models repositories services tests experiments
```

## Verified development results

| Check | Result |
|---|---|
| Integration tests | 17/17 passed |
| Design pattern experiment | 4/4 passed |
| Total automated tests | 21/21 passed |
| Backend code coverage | 93% |
| Black | Passed |
| Ruff | Passed |

[Verified GitHub Actions results](https://github.com/mmm286masud/group-project-IS218/actions/runs/47767792288)
## Design pattern experiment

The team compared direct SQL access with the Repository Pattern. Both approaches passed the shared functional checks, while the Repository Pattern demonstrated isolated business logic testing without SQLite.

[Read the experiment results](experiments/RESULTS.md).

## Project documentation

- [Project specification](spec.md)
- [Customer agreement](customer-kit/CUSTOMER-NOTES.md)
- [Customer scenario](customer-kit/scenarios/repair-shop.md)
- [Design pattern experiment](experiments/RESULTS.md)

## Privacy

This application is intended for trusted local staff use. All customer information must be fictional. Public deployment would require additional server-side access controls.

## Project status

Development is ongoing. Frontend integration, complete testing, real peer feedback, and final customer acceptance remain pending.
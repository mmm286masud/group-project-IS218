import pytest

from app import create_app
from experiments.direct_sql import create_direct_app


@pytest.mark.parametrize(
    "factory",
    [create_direct_app, create_app],
    ids=["Direct-SQL", "Repository-Pattern"],
)
def test_pattern_comparison(factory, tmp_path):
    db_path = tmp_path / "experiment.db"

    client = factory(db_path).test_client()

    data = {
        "rider_label": "Rider 001",
        "bicycle_type": "city",
        "repair_description": "Broken chain",
        "preferred_day": "Monday",
    }

    # 1. Create a valid repair.
    response = client.post("/api/repairs", json=data)
    assert response.status_code == 201

    repair = response.get_json()
    repair_id = repair["id"]

    assert repair["status"] == "Pending review"

    for field, value in data.items():
        assert repair[field] == value

    # 2. Reject invalid input.
    invalid = {**data, "repair_description": ""}

    response = client.post("/api/repairs", json=invalid)
    assert response.status_code == 400

    # 3. Reject an invalid status transition.
    url = f"/api/repairs/{repair_id}/status"

    response = client.patch(url, json={"status": "Completed"})
    assert response.status_code == 400

    saved = client.get(f"/api/repairs/{repair_id}")
    assert saved.get_json()["status"] == "Pending review"

    # 4. Accept valid status transitions.
    for status in ["Accepted", "Completed"]:
        response = client.patch(url, json={"status": status})
        assert response.status_code == 200
        assert response.get_json()["status"] == status

    # 5. Verify persistence after creating a new app.
    restarted = factory(db_path).test_client()

    saved = restarted.get(f"/api/repairs/{repair_id}")
    assert saved.status_code == 200
    assert saved.get_json()["status"] == "Completed"

    for field, value in data.items():
        assert saved.get_json()[field] == value

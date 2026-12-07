import pytest

from app import create_app

VALID_REPAIR = {
    "rider_label": "Rider 001",
    "bicycle_type": "city",
    "repair_description": "Broken chain",
    "preferred_day": "Monday",
}


@pytest.fixture
def client(tmp_path):
    app = create_app(tmp_path / "test.db")
    app.config["TESTING"] = True

    return app.test_client()


def create_repair(client):
    response = client.post("/api/repairs", json=VALID_REPAIR)

    assert response.status_code == 201

    return response.get_json()


# I01 - Create a valid repair
def test_create_repair(client):
    repair = create_repair(client)

    assert repair["id"] is not None
    assert repair["status"] == "Pending review"

    for field, value in VALID_REPAIR.items():
        assert repair[field] == value


# I02 - Reject invalid submissions
@pytest.mark.parametrize(
    "changes",
    [
        {"rider_label": ""},
        {"bicycle_type": "invalid"},
        {"repair_description": ""},
        {"repair_description": "   "},
        {"repair_description": "x" * 241},
        {"preferred_day": "x" * 41},
    ],
)
def test_invalid_repair(client, changes):
    data = {**VALID_REPAIR, **changes}

    response = client.post("/api/repairs", json=data)

    assert response.status_code == 400
    assert client.get("/api/repairs").get_json() == []


# I03 - Retrieve saved records
def test_retrieve_repairs(client):
    repair = create_repair(client)

    response = client.get("/api/repairs")

    assert response.status_code == 200
    assert response.get_json() == [repair]

    detail = client.get(f"/api/repairs/{repair['id']}")

    assert detail.status_code == 200
    assert detail.get_json() == repair


# I04 - Valid status transitions
def test_valid_status_changes(client):
    repair = create_repair(client)
    repair_id = repair["id"]

    for status in ["Accepted", "Completed"]:
        response = client.patch(
            f"/api/repairs/{repair_id}/status",
            json={"status": status},
        )

        assert response.status_code == 200
        assert response.get_json()["status"] == status


# I05 - Reject an invalid status transition
def test_invalid_status_change(client):
    repair = create_repair(client)
    repair_id = repair["id"]

    response = client.patch(
        f"/api/repairs/{repair_id}/status",
        json={"status": "Completed"},
    )

    assert response.status_code == 400

    saved = client.get(f"/api/repairs/{repair_id}")

    assert saved.get_json() == repair


# I06 - Persistence across application instances
def test_restart_persistence(tmp_path):
    db_path = tmp_path / "persistence.db"

    first_app = create_app(db_path)
    first_client = first_app.test_client()

    repair = create_repair(first_client)
    repair_id = repair["id"]

    response = first_client.patch(
        f"/api/repairs/{repair_id}/status",
        json={"status": "Accepted"},
    )

    assert response.status_code == 200

    second_app = create_app(db_path)
    second_client = second_app.test_client()

    saved = second_client.get(f"/api/repairs/{repair_id}")

    assert saved.status_code == 200
    assert saved.get_json() == response.get_json()
    assert saved.get_json()["status"] == "Accepted"


def test_decline_repair(client):
    repair = create_repair(client)

    response = client.patch(
        f"/api/repairs/{repair['id']}/status",
        json={"status": "Declined"},
    )

    assert response.status_code == 200
    assert response.get_json()["status"] == "Declined"


@pytest.mark.parametrize(
    "transitions",
    [
        ["Declined"],
        ["Accepted", "Completed"],
    ],
)
def test_terminal_status(client, transitions):
    repair = create_repair(client)
    repair_id = repair["id"]

    for status in transitions:
        response = client.patch(
            f"/api/repairs/{repair_id}/status",
            json={"status": status},
        )
        assert response.status_code == 200

    before = response.get_json()

    response = client.patch(
        f"/api/repairs/{repair_id}/status",
        json={"status": "Pending review"},
    )

    assert response.status_code == 400

    after = client.get(f"/api/repairs/{repair_id}")

    assert after.get_json() == before


def test_creation_order(client):
    first = create_repair(client)
    second = create_repair(client)
    third = create_repair(client)

    response = client.get("/api/repairs")

    assert response.get_json() == [first, second, third]


def test_maximum_input_lengths(client):
    data = {
        **VALID_REPAIR,
        "repair_description": "x" * 240,
        "preferred_day": "x" * 40,
    }

    response = client.post("/api/repairs", json=data)

    assert response.status_code == 201
    assert response.get_json()["repair_description"] == data["repair_description"]
    assert response.get_json()["preferred_day"] == data["preferred_day"]


def test_nonexistent_repair(client):
    response = client.get("/api/repairs/999")

    assert response.status_code == 404

    response = client.patch(
        "/api/repairs/999/status",
        json={"status": "Accepted"},
    )

    assert response.status_code == 404

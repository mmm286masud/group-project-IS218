from app import create_app


def test_repair_pages_and_assets(tmp_path):
    client = create_app(tmp_path / "repairs.db").test_client()
    response = client.post(
        "/api/repairs",
        json={
            "rider_label": "Rider 014",
            "bicycle_type": "city",
            "repair_description": "Brake adjustment",
        },
    )
    assert response.status_code == 201
    repair_id = response.get_json()["id"]

    for path, title in (
        ("/", b"Repair intake"),
        ("/queue", b"Repair queue"),
        (f"/repairs/{repair_id}", b"Repair receipt"),
    ):
        page = client.get(path)
        assert page.status_code == 200
        assert title in page.data
        assert b"/static/repairs.css" in page.data
        assert b"/static/repairs.mjs" in page.data

    assert client.get("/static/repairs.css").mimetype == "text/css"
    script = client.get("/static/repairs.mjs")
    assert script.status_code == 200
    assert script.mimetype in {"text/javascript", "application/javascript"}

from contextlib import contextmanager
from threading import Thread

from playwright.sync_api import expect
from werkzeug.serving import make_server

from app import create_app


@contextmanager
def running_app(database):
    server = make_server("127.0.0.1", 0, create_app(database))
    thread = Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        yield f"http://127.0.0.1:{server.server_port}"
    finally:
        server.shutdown()
        thread.join()
        server.server_close()


def test_save_invalid_and_restart(page, tmp_path):
    database = tmp_path / "first-slice.db"
    page.set_viewport_size({"width": 375, "height": 812})

    with running_app(database) as url:
        page.goto(url)
        page.get_by_label("Fictional rider label").fill("Rider 014")
        page.get_by_label("Bicycle type").select_option("city")
        description = page.get_by_label("Repair description")
        description.fill("Brake adjustment")
        page.get_by_label("Preferred day").fill("Friday")
        page.get_by_role("button", name="Save repair inquiry").press("Enter")
        expect(page.get_by_role("heading", name="Repair receipt")).to_be_visible()
        expect(page.get_by_text("Pending review", exact=True)).to_be_visible()
        expect(page.get_by_text("Brake adjustment", exact=True)).to_be_visible()

        page.get_by_role("link", name="Back to repair queue").click()
        rows = page.get_by_role("listitem")
        expect(rows).to_have_count(1)
        repair = page.get_by_role("link", name="Rider 014")
        expect(repair).to_be_visible()
        detail_path = repair.get_attribute("href")

        page.get_by_role("link", name="Intake", exact=True).click()
        page.get_by_label("Fictional rider label").fill("Rider 015")
        page.get_by_label("Bicycle type").select_option("road")
        description.fill("   ")
        page.get_by_role("button", name="Save repair inquiry").press("Enter")
        expect(page.get_by_role("alert")).to_contain_text("1–240 characters")
        expect(description).to_be_focused()

        page.get_by_role("link", name="Repair queue", exact=True).click()
        expect(rows).to_have_count(1)
        expect(repair).to_have_attribute("href", detail_path)

    with running_app(database) as url:
        page.goto(f"{url}/queue")
        expect(rows).to_have_count(1)
        expect(repair).to_have_attribute("href", detail_path)
        repair.click()
        expect(page.get_by_text("Rider 014", exact=True)).to_be_visible()
        expect(page.get_by_text("Brake adjustment", exact=True)).to_be_visible()
        expect(page.get_by_text("Friday", exact=True)).to_be_visible()
        expect(page.get_by_text("Pending review", exact=True)).to_be_visible()


def test_integrated_repair_handoff(page, tmp_path):
    database = tmp_path / "integrated.db"

    with running_app(database) as url:
        page.goto(url)
        page.get_by_label("Fictional rider label").fill("Rider 031")
        page.get_by_label("Bicycle type").select_option("road")
        page.get_by_label("Repair description").fill("Replace a flat tire")
        page.get_by_role("button", name="Save repair inquiry").click()
        expect(page.get_by_role("heading", name="Repair receipt")).to_be_visible()

        page.get_by_role("link", name="Back to repair queue").click()
        repair = page.get_by_role("link", name="Rider 031")
        row = page.get_by_role("listitem").filter(has=repair)
        expect(row).to_contain_text("Pending review")
        repair.click()
        repair_id = page.url.rsplit("/", 1)[-1]

        rejected = page.request.patch(
            f"{url}/api/repairs/{repair_id}/status", data={"status": "Completed"}
        )
        assert rejected.status == 400
        page.reload()
        expect(page.get_by_text("Pending review", exact=True)).to_be_visible()

        status = page.get_by_label("Change status")
        save_status = page.get_by_role("button", name="Save status")
        status.select_option("Accepted")
        save_status.click()
        expect(page.get_by_role("status")).to_contain_text("Status saved: Accepted")

        status.select_option("Completed")
        save_status.click()
        expect(page.get_by_role("status")).to_contain_text("Status saved: Completed")
        expect(page.get_by_text("This repair is complete.")).to_be_visible()
        expect(status).to_be_hidden()

        page.get_by_role("link", name="Back to repair queue").click()
        expect(row).to_contain_text("Completed")

    with running_app(database) as url:
        page.goto(f"{url}/queue")
        expect(row).to_contain_text("Completed")
        expect(repair).to_have_attribute("href", f"/repairs/{repair_id}")
        repair.click()
        expect(page.get_by_text("Replace a flat tire", exact=True)).to_be_visible()
        expect(page.get_by_text("This repair is complete.")).to_be_visible()

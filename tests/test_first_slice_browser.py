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

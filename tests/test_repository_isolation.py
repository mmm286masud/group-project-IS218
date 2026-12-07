import sqlite3
from dataclasses import replace
from datetime import UTC, datetime
from unittest.mock import patch

import pytest

from experiments.direct_sql import create_direct_app
from repositories.repair_repository import RepairRepository
from services.repair_service import RepairService


class FakeRepository(RepairRepository):

    def __init__(self):
        self.records = {}

    def add(self, repair):
        repair_id = len(self.records) + 1

        saved = replace(repair, id=repair_id)
        self.records[repair_id] = saved

        return saved

    def list_all(self):
        return list(self.records.values())

    def get_by_id(self, repair_id):
        return self.records.get(repair_id)

    def update_status(self, repair_id, expected_status, new_status):
        repair = self.get_by_id(repair_id)

        if repair is None or repair.status != expected_status:
            return False

        self.records[repair_id] = replace(
            repair,
            status=new_status,
            updated_at=datetime.now(UTC).isoformat(),
        )

        return True


def test_repository_without_sqlite():

    with patch.object(
        sqlite3,
        "connect",
        side_effect=AssertionError("SQLite must not be used"),
    ) as connection:

        service = RepairService(FakeRepository())

        repair = service.create_repair("Rider 001", "city", "Broken chain")

        assert repair.status == "Pending review"

        with pytest.raises(ValueError, match="Cannot change status"):
            service.change_status(repair.id, "Completed")

        assert service.get_repair(repair.id).status == "Pending review"

        with pytest.raises(ValueError, match="Repair description"):
            service.create_repair("Rider 002", "road", "")

        assert len(service.list_repairs()) == 1

        service.change_status(repair.id, "Accepted")
        service.change_status(repair.id, "Completed")

        assert service.get_repair(repair.id).status == "Completed"

        connection.assert_not_called()


def test_direct_sql_requires_database(tmp_path):

    with patch.object(
        sqlite3,
        "connect",
        side_effect=AssertionError("SQLite must not be used"),
    ), pytest.raises(AssertionError, match="SQLite must not be used"):
        create_direct_app(tmp_path / "direct.db")

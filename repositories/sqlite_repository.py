import sqlite3
from contextlib import closing
from dataclasses import replace
from datetime import datetime, timezone
from pathlib import Path

from models.repair_request import RepairRequest
from repositories.repair_repository import RepairRepository


class SQLiteRepository(RepairRepository):

    def __init__(self, db_path):
        self.db_path = Path(db_path)
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self.initialize_database()

    def _connect(self):
        connection = sqlite3.connect(self.db_path)
        connection.row_factory = sqlite3.Row
        return connection

    def initialize_database(self):
        with closing(self._connect()) as conn, conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS repair_requests (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    rider_label TEXT NOT NULL,
                    bicycle_type TEXT NOT NULL,
                    repair_description TEXT NOT NULL,
                    preferred_day TEXT NOT NULL DEFAULT '',
                    status TEXT NOT NULL DEFAULT 'Pending review',
                    created_at TEXT NOT NULL,
                    updated_at TEXT NOT NULL
                )
            """)

    def add(self, repair):
        with closing(self._connect()) as conn, conn:
            cursor = conn.execute(
                """
                INSERT INTO repair_requests (
                    rider_label,
                    bicycle_type,
                    repair_description,
                    preferred_day,
                    status,
                    created_at,
                    updated_at
                )
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
                (
                    repair.rider_label,
                    repair.bicycle_type,
                    repair.repair_description,
                    repair.preferred_day,
                    repair.status,
                    repair.created_at,
                    repair.updated_at,
                ),
            )

            return replace(repair, id=cursor.lastrowid)

    def list_all(self):
        with closing(self._connect()) as conn:
            rows = conn.execute(
                "SELECT * FROM repair_requests ORDER BY id ASC"
            ).fetchall()

            return [RepairRequest(**dict(row)) for row in rows]

    def get_by_id(self, repair_id):
        with closing(self._connect()) as conn:
            row = conn.execute(
                "SELECT * FROM repair_requests WHERE id = ?",
                (repair_id,),
            ).fetchone()

            return RepairRequest(**dict(row)) if row else None

    def update_status(self, repair_id, expected_status, new_status):
        now = datetime.now(timezone.utc).isoformat()

        with closing(self._connect()) as conn, conn:
            cursor = conn.execute(
                """
                UPDATE repair_requests
                SET status = ?, updated_at = ?
                WHERE id = ? AND status = ?
            """,
                (new_status, now, repair_id, expected_status),
            )

            return cursor.rowcount == 1

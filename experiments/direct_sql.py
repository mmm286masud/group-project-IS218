import sqlite3
from contextlib import closing

from flask import Flask, jsonify, request


def create_direct_app(db_path):
    app = Flask(__name__)

    with closing(sqlite3.connect(db_path)) as conn, conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS repairs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                rider_label TEXT NOT NULL,
                bicycle_type TEXT NOT NULL,
                repair_description TEXT NOT NULL,
                preferred_day TEXT NOT NULL,
                status TEXT NOT NULL
            )
        """)

    @app.post("/api/repairs")
    def create_repair():
        data = request.get_json(silent=True)

        if not isinstance(data, dict):
            return jsonify({"error": "Invalid data"}), 400

        rider = data.get("rider_label")
        bike = data.get("bicycle_type")
        description = data.get("repair_description")
        day = data.get("preferred_day", "")

        if (
            not isinstance(rider, str)
            or not rider.strip()
            or bike not in ("city", "road", "other")
            or not isinstance(description, str)
            or not description.strip()
            or len(description) > 240
            or not isinstance(day, str)
            or len(day) > 40
        ):
            return jsonify({"error": "Invalid repair"}), 400

        with closing(sqlite3.connect(db_path)) as conn, conn:
            cursor = conn.execute(
                """
                INSERT INTO repairs (
                    rider_label, bicycle_type,
                    repair_description, preferred_day, status
                )
                VALUES (?, ?, ?, ?, ?)
                """,
                (
                    rider.strip(),
                    bike,
                    description.strip(),
                    day.strip(),
                    "Pending review",
                ),
            )

            repair_id = cursor.lastrowid

        return get_repair(repair_id), 201

    @app.get("/api/repairs/<int:repair_id>")
    def get_repair(repair_id):
        with closing(sqlite3.connect(db_path)) as conn:
            conn.row_factory = sqlite3.Row
            row = conn.execute(
                "SELECT * FROM repairs WHERE id = ?",
                (repair_id,),
            ).fetchone()

        if row is None:
            return jsonify({"error": "Not found"}), 404

        return jsonify(dict(row))

    @app.patch("/api/repairs/<int:repair_id>/status")
    def update_status(repair_id):
        data = request.get_json(silent=True)

        if not isinstance(data, dict):
            return jsonify({"error": "Invalid data"}), 400

        new_status = data.get("status")

        transitions = {
            "Pending review": ("Accepted", "Declined"),
            "Accepted": ("Completed",),
            "Completed": (),
            "Declined": (),
        }

        with closing(sqlite3.connect(db_path)) as conn, conn:
            row = conn.execute(
                "SELECT status FROM repairs WHERE id = ?",
                (repair_id,),
            ).fetchone()

            if row is None:
                return jsonify({"error": "Not found"}), 404

            if new_status not in transitions.get(row[0], ()):
                return jsonify({"error": "Invalid transition"}), 400

            cursor = conn.execute(
                """
                UPDATE repairs SET status = ?
                WHERE id = ? AND status = ?
                """,
                (new_status, repair_id, row[0]),
            )

            if cursor.rowcount != 1:
                return jsonify({"error": "Status conflict"}), 409

        return get_repair(repair_id)

    return app

from pathlib import Path

from flask import Flask, jsonify, render_template, request

from repositories.sqlite_repository import SQLiteRepository
from services.repair_service import (
    RepairNotFoundError,
    RepairService,
    StatusConflictError,
)


def create_app(db_path=None):
    app = Flask(__name__)

    if db_path is None:
        db_path = Path(app.instance_path) / "repairs.db"

    repository = SQLiteRepository(db_path)
    service = RepairService(repository)

    @app.get("/")
    def repair_intake_page():
        return render_template("repairs.html", page="intake", title="Repair intake")

    @app.get("/queue")
    def repair_queue_page():
        return render_template("repairs.html", page="queue", title="Repair queue")

    @app.get("/repairs/<int:repair_id>")
    def repair_receipt_page(repair_id):
        return render_template(
            "repairs.html", page="receipt", title="Repair receipt", repair_id=repair_id
        )

    @app.get("/health")
    def health():
        return jsonify({"status": "ok"})

    @app.post("/api/repairs")
    def create_repair():
        data = request.get_json(silent=True)

        if not isinstance(data, dict):
            return jsonify({"error": "Invalid JSON data."}), 400

        repair = service.create_repair(
            rider_label=data.get("rider_label"),
            bicycle_type=data.get("bicycle_type"),
            repair_description=data.get("repair_description"),
            preferred_day=data.get("preferred_day", ""),
        )

        return jsonify(repair.to_dict()), 201

    @app.get("/api/repairs")
    def list_repairs():
        repairs = service.list_repairs()

        return jsonify([repair.to_dict() for repair in repairs])

    @app.get("/api/repairs/<int:repair_id>")
    def get_repair(repair_id):
        repair = service.get_repair(repair_id)

        return jsonify(repair.to_dict())

    @app.patch("/api/repairs/<int:repair_id>/status")
    def update_status(repair_id):
        data = request.get_json(silent=True)

        if not isinstance(data, dict):
            return jsonify({"error": "Invalid JSON data."}), 400

        repair = service.change_status(
            repair_id,
            data.get("status"),
        )

        return jsonify(repair.to_dict())

    @app.errorhandler(ValueError)
    def handle_validation_error(error):
        return jsonify({"error": str(error)}), 400

    @app.errorhandler(RepairNotFoundError)
    def handle_not_found(error):
        return jsonify({"error": str(error)}), 404

    @app.errorhandler(StatusConflictError)
    def handle_conflict(error):
        return jsonify({"error": str(error)}), 409

    return app


app = create_app()

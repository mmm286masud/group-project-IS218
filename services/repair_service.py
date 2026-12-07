from typing import ClassVar

from models.repair_request import RepairRequest
from repositories.repair_repository import RepairRepository


class RepairNotFoundError(Exception):
    pass


class StatusConflictError(Exception):
    pass


class RepairService:

    VALID_BIKE_TYPES = ("city", "road", "other")

    ALLOWED_TRANSITIONS: ClassVar[dict[str, tuple[str, ...]]] = {
        "Pending review": ("Accepted", "Declined"),
        "Accepted": ("Completed",),
        "Completed": (),
        "Declined": (),
    }

    def __init__(self, repository: RepairRepository):
        self.repository = repository

    def create_repair(
        self,
        rider_label,
        bicycle_type,
        repair_description,
        preferred_day="",
    ):
        if not isinstance(rider_label, str) or not rider_label.strip():
            raise ValueError("Rider label is required.")

        if bicycle_type not in self.VALID_BIKE_TYPES:
            raise ValueError("Bike type must be city, road, or other.")

        if not isinstance(repair_description, str):
            raise ValueError("Repair description must be text.")  # noqa: TRY004

        if not repair_description.strip():
            raise ValueError("Repair description is required.")

        if len(repair_description) > 240:
            raise ValueError("Repair description cannot exceed 240 characters.")

        if not isinstance(preferred_day, str):
            raise ValueError("Preferred day must be text.")  # noqa: TRY004

        if len(preferred_day) > 40:
            raise ValueError("Preferred day cannot exceed 40 characters.")

        repair = RepairRequest(
            rider_label=rider_label.strip(),
            bicycle_type=bicycle_type,
            repair_description=repair_description.strip(),
            preferred_day=preferred_day.strip(),
        )

        return self.repository.add(repair)

    def list_repairs(self):
        return self.repository.list_all()

    def get_repair(self, repair_id):
        repair = self.repository.get_by_id(repair_id)

        if repair is None:
            raise RepairNotFoundError("Repair request not found.")

        return repair

    def change_status(self, repair_id, new_status):
        repair = self.get_repair(repair_id)

        allowed = self.ALLOWED_TRANSITIONS.get(repair.status, ())

        if new_status not in allowed:
            raise ValueError(
                f"Cannot change status from " f"{repair.status} to {new_status}."
            )

        updated = self.repository.update_status(repair_id, repair.status, new_status)

        if not updated:
            raise StatusConflictError("Status changed. Please refresh and try again.")

        return self.get_repair(repair_id)

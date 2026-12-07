from dataclasses import dataclass, asdict
from datetime import datetime, timezone


@dataclass
class RepairRequest:
    rider_label: str
    bicycle_type: str
    repair_description: str
    preferred_day: str = ""
    status: str = "Pending review"
    id: int | None = None
    created_at: str = ""
    updated_at: str = ""

    def __post_init__(self):
        now = datetime.now(timezone.utc).isoformat()

        if not self.created_at:
            self.created_at = now

        if not self.updated_at:
            self.updated_at = now

    def to_dict(self):
        return asdict(self)

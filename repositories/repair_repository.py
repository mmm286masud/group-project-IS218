from abc import ABC, abstractmethod

from models.repair_request import RepairRequest


class RepairRepository(ABC):

    @abstractmethod
    def add(self, repair: RepairRequest) -> RepairRequest:
        pass

    @abstractmethod
    def list_all(self) -> list[RepairRequest]:
        pass

    @abstractmethod
    def get_by_id(self, repair_id: int) -> RepairRequest | None:
        pass

    @abstractmethod
    def update_status(
        self, repair_id: int, expected_status: str, new_status: str
    ) -> bool:
        pass

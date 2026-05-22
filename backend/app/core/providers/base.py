from abc import ABC, abstractmethod

from app.core.models.lab_spec import LabSpec


class CloudProvider(ABC):

    @abstractmethod
    def provision(self, spec: LabSpec):
        pass

    @abstractmethod
    def destroy(self, lab_id: str):
        pass

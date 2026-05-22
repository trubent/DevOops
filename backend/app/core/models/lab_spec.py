from pydantic import BaseModel
from typing import List, Dict


class Topology(BaseModel):
    masters: int
    workers: int


class LabSpec(BaseModel):
    provider: str
    platform: str
    difficulty: str

    topology: Topology

    failures: List[str]

    metadata: Dict = {}

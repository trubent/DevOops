from pydantic import BaseModel


class LabState(BaseModel):

    lab_id: str

    workspace: str

    master_ip: str
    worker_ip: str

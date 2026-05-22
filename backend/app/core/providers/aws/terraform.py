from pathlib import Path
import shutil
import uuid


BASE_DIR = Path("tmp/labs")


def create_workspace():

    lab_id = str(uuid.uuid4())

    workspace = BASE_DIR / lab_id

    workspace.mkdir(parents=True, exist_ok=True)

    return lab_id, workspace

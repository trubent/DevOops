from pathlib import Path
from app.core.providers.aws.inventory import generate_inventory
import json
import subprocess
import shutil
from app.core.models.lab_state import LabState
from app.core.providers.base import CloudProvider
from app.core.models.lab_spec import LabSpec
from app.core.providers.aws.ansible import run_playbook
from app.core.providers.aws.terraform import create_workspace
from app.core.failures.engine import inject_failures
import time

BASE_DIR = Path(__file__).resolve().parent

PROJECT_ROOT = BASE_DIR.parent.parent.parent.parent.parent

TERRAFORM_TEMPLATE_DIR = (
    PROJECT_ROOT
    / "infrastructure"
    / "terraform"
).resolve()


class AWSProvider(CloudProvider):

    def provision(self, spec: LabSpec):

        lab_id, workspace = create_workspace()

        shutil.copytree(
            TERRAFORM_TEMPLATE_DIR,
            workspace,
            dirs_exist_ok=True
        )

        terraform_vars = {
            "masters": spec.topology.masters,
            "workers": spec.topology.workers
        }

        with open(workspace / "terraform.tfvars", "w") as f:

            for key, value in terraform_vars.items():
                f.write(f'{key} = {value}\n')

        subprocess.run(
            ["terraform", "init"],
            cwd=workspace,
            check=True
        )

        subprocess.run(
            ["terraform", "apply", "-auto-approve"],
            cwd=workspace,
            check=True
        )

        output = subprocess.check_output(
            ["terraform", "output", "-json"],
            cwd=workspace
        )

        outputs = json.loads(output.decode())

        master_ip = outputs["master_public_ip"]["value"]

        worker_ip = outputs["worker_public_ip"]["value"]

        inventory_path = generate_inventory(
            workspace,
            master_ip,
            worker_ip
        )
        run_playbook(
            inventory_path,
            "cluster.yml"
        )
        time.sleep(60)
        inject_failures(
            master_ip,
            spec.failures
        )
        return LabState(
            lab_id=lab_id,
            workspace=str(workspace),

            master_ip=master_ip,
            worker_ip=worker_ip
        )

    def destroy(self, lab_id: str):

        workspace = Path("tmp/labs") / lab_id

        subprocess.run(
            ["terraform", "destroy", "-auto-approve"],
            cwd=workspace,
            check=True
        )

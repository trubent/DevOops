import subprocess

from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent

PROJECT_ROOT = BASE_DIR.parent.parent.parent.parent.parent


ANSIBLE_DIR = (
    PROJECT_ROOT
    / "infrastructure"
    / "ansible"
).resolve()


def run_playbook(inventory_path, playbook):

    playbook_path = ANSIBLE_DIR / playbook

    subprocess.run(
        [
            "ansible-playbook",
            "-i",
            str(inventory_path),
            str(playbook_path)
        ],
        check=True
    )
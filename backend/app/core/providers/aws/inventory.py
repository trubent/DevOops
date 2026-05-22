from pathlib import Path


def generate_inventory(workspace, master_ip, worker_ip):

    inventory = f"""
[master]
{master_ip} ansible_user=ubuntu

[worker]
{worker_ip} ansible_user=ubuntu

[all:vars]
ansible_ssh_private_key_file=~/.ssh/id_rsa
ansible_ssh_common_args='-o StrictHostKeyChecking=no'
"""

    inventory_path = Path(workspace) / "inventory.ini"

    with open(inventory_path, "w") as f:
        f.write(inventory)

    return inventory_path
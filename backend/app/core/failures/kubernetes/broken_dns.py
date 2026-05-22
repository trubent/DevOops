import subprocess


def inject(master_ip):

    cmd = f"""
    ssh ubuntu@{master_ip} \
    "sudo kubectl scale deployment coredns \
    -n kube-system --replicas=0"
    """

    subprocess.run(
        cmd,
        shell=True,
        check=True
    )

import subprocess


def validate(master_ip):

    cmd = f"""
    ssh ubuntu@{master_ip} '
    sudo kubectl get deployment coredns \
    -n kube-system \
    -o jsonpath="{{.status.readyReplicas}}"
    '
    """

    result = subprocess.check_output(
        cmd,
        shell=True
    )

    replicas = result.decode().strip()

    return replicas != ""

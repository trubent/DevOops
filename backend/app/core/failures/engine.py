from app.core.failures.kubernetes.broken_dns import inject as broken_dns


FAILURES = {
    "broken_dns": broken_dns
}


def inject_failures(master_ip, failures):

    for failure in failures:

        injector = FAILURES.get(failure)

        if injector:
            injector(master_ip)

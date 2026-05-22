from app.core.validators.kubernetes.dns_validator import validate


VALIDATORS = {
    "broken_dns": validate
}


def validate_lab(master_ip, failures):

    results = {}

    for failure in failures:

        validator = VALIDATORS.get(failure)

        if validator:
            results[failure] = validator(master_ip)

    return results

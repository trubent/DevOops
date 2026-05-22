from app.core.models.lab_spec import LabSpec, Topology
from app.core.providers.aws.provider import AWSProvider


spec = LabSpec(
    provider="aws",
    platform="k3s",
    difficulty="hard",

    topology=Topology(
        masters=1,
        workers=1
    ),

    failures=[
        "broken_dns"
    ]
)

provider = AWSProvider()

result = provider.provision(spec)

print(result)
# provider.destroy(result.lab_id)
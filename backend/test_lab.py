from app.core.models.lab_spec import LabSpec, Topology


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

print(spec.model_dump())

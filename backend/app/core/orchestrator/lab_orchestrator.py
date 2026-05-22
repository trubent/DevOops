from app.core.providers.aws.provider import AWSProvider


class LabOrchestrator:

    def __init__(self):
        self.provider = AWSProvider()

    def create_lab(self, spec):
        self.provider.provision(spec)

    def destroy_lab(self, lab_id):
        self.provider.destroy(lab_id)

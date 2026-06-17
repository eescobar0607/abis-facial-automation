from dataclasses import asdict
from services.base_client import BaseClient
from utils.config import Config
from models.face_models import AgreementProcessFindRequest


class AgreementProcessService(BaseClient):

    def __init__(self, token=None):

        super().__init__(
            base_url=Config.CONSOLA_URL,
            token=token
        )

    def find(
        self,
        request: AgreementProcessFindRequest
    ):

        return self.post(
            "/api/AgreementProcess/find",
            json=asdict(request)
        )

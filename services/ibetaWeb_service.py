from dataclasses import asdict
from services.base_client import BaseClient
from utils.config import Config
from models.face_models import ValidacionEstadoRequest, ConsultarValidacionRequest


class ValidacionEstadoService(BaseClient):

    def __init__(self, token=None):

        super().__init__(
            base_url=Config.IBETA2_URL,
            token=token
        )

    def validacion_estado_ibetaWeb(
        self,
        request: ValidacionEstadoRequest
    ):

        return self.post(
            "/Validacion/SolicitudValidacionEstado",
            json=asdict(request)
        )

    def consultar_validacion(
        self,
        request: ConsultarValidacionRequest
    ):

        return self.post(
            "/Validacion/ConsultarValidacion",
            json=asdict(request)
        )

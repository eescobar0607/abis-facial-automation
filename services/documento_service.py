import json
from pathlib import Path
from services.base_client import BaseClient
from utils.config import Config


class DocumentoService(BaseClient):

    def __init__(self, token=None, timeout: int = 60):

        super().__init__(
            base_url=Config.API_URL,
            token=token,
            timeout=timeout
        )

    def guardar_documento_ambas_caras_v3(
        self,
        guid_proceso_convenio: str,
        guid_ciudadano: str,
        anverso_path: Path,
        reverso_path: Path,
        datos_adicionales: str = "CC",
        usuario: dict = None
    ):
        # El campo 'usuario' se envía como string JSON dentro del form-data
        if usuario is None:
            usuario = {
                "camara": "",
                "tiempo": 0,
                "ip": "",
                "resolucion": "",
                "navegador": "Chrome-Windows",
                "resolucionCamera": "1280x720",
                "versionNavegador": "",
                "device": "Unknown",
                "userAgent": ""
            }

        with open(anverso_path, "rb") as anv, open(reverso_path, "rb") as rev:

            return self.post(
                "/GuardarDocumentoAmbasCarasV3",
                data={
                    "guidProcesoConvenio": guid_proceso_convenio,
                    "guidCiu":             guid_ciudadano,
                    "datosAdi":            datos_adicionales,
                    "usuario":             json.dumps(usuario)
                },
                files={
                    "anverso": (anverso_path.name, anv, "image/jpeg"),
                    "reverso": (reverso_path.name, rev, "image/jpeg")
                }
            )

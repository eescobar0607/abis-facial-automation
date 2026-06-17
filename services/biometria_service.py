from pathlib import Path
from services.base_client import BaseClient
from utils.config import Config


class BiometriaService(BaseClient):

    def __init__(self, token=None):

        # Timeout extendido: el procesamiento de video biométrico puede tardar más de 10s
        super().__init__(
            base_url=Config.API_URL,
            token=token,
            timeout=60
        )

    def validar_biometria_v3(
        self,
        guid_ciudadano: str,
        biometria_path: Path,
        biometria_gesto_path: Path,
        subtipo: str = "Frontal",
        id_servicio: int = 5
    ):
        with open(biometria_path, "rb") as img, open(biometria_gesto_path, "rb") as vid:

            return self.post(
                "/ValidarBiometriaV3",
                data={
                    "guidCiudadano": guid_ciudadano,
                    "subtipo": subtipo,
                    "idServicio": id_servicio
                },
                files={
                    "biometria": (biometria_path.name, img, "image/png"),
                    "biometriaGesto": (biometria_gesto_path.name, vid, "video/webm")
                }
            )

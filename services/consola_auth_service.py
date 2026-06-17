from services.base_client import BaseClient
from utils.config import Config


class ConsolaAuthService(BaseClient):

    def __init__(self):

        super().__init__(
            base_url=Config.CONSOLA_URL
        )

    def login(self, username: str, password: str):

        return self.post(
            "/api/auth/loginReconoSER",
            json={
                "email": username,
                "password": password
            }
            
        )
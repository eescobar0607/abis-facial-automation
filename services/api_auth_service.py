from services.base_client import BaseClient
from utils.config import Config


class ApiAuthService(BaseClient):

    def __init__(self):

        super().__init__(
            base_url=Config.API_URL
        )

    def login_api(self, username: str, password: str):

        return self.post(
            "/Login",
            json={
                "email": username,
                "password": password
            }
        )
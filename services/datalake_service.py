from services.base_client import BaseClient
from utils.config import Config

class DataLakeService(BaseClient):

    def __init__(self, token=None):

        super().__init__(
            base_url=Config.CONSOLA_URL,
            token=token
        )

    def get_all_info(
        self,
        document: str,
        doc_type: str,
        param3: int,
        param4: int
    ):

        url = f"/api/DataLake/GetAllInfo/{document}/{doc_type}/{param3}/{param4}"

        return self.get(url)
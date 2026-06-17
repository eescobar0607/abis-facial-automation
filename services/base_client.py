import json
import httpx
import allure
from utils.logger import get_logger

# verify=False: el servidor usa certificado SSL autofirmado (entorno corporativo interno).

logger = get_logger("base_client")


class BaseClient:

    def __init__(self, base_url: str, token: str | None = None, timeout: int = 60):

        self.base_url = base_url
        self.token = token

        self.client = httpx.Client(
            base_url=self.base_url,
            timeout=timeout,
            verify=False
        )

    def _get_headers(self):

        headers = {}

        if self.token:
            headers["Authorization"] = f"Bearer {self.token}"

        return headers

    # ─────────────────────────────────────────────────────────
    # ALLURE HELPERS
    # ─────────────────────────────────────────────────────────

    def _attach_request(self, method: str, url: str, **kwargs):
        """Adjunta los detalles de la request como JSON en Allure."""
        full_url = f"{self.base_url}{url}"
        info: dict = {
            "method": method,
            "url": full_url,
        }

        # Headers — enmascarar Bearer token por seguridad
        headers = self._get_headers().copy()
        if "Authorization" in headers:
            headers["Authorization"] = "Bearer ***"
        info["headers"] = headers

        # Body JSON
        if "json" in kwargs:
            info["body"] = kwargs["json"]

        # Form-data (multipart sin archivos)
        if "data" in kwargs:
            info["form_data"] = kwargs["data"]

        # Archivos (multipart) — solo metadatos, nunca contenido binario
        if "files" in kwargs:
            info["files"] = {
                field: {
                    "filename": val[0] if isinstance(val, tuple) else str(val),
                    "content_type": val[2] if isinstance(val, tuple) and len(val) > 2 else "binary",
                }
                for field, val in kwargs["files"].items()
            }

        # Query params (GET)
        if "params" in kwargs:
            info["params"] = kwargs["params"]

        allure.attach(
            json.dumps(info, indent=2, default=str),
            name=f"📤 Request — {method} {url}",
            attachment_type=allure.attachment_type.JSON,
        )

    def _attach_response(self, response: httpx.Response):
        """Adjunta la response como JSON (o texto) en Allure."""
        status = response.status_code
        try:
            body = response.json()
            allure.attach(
                json.dumps(body, indent=2, ensure_ascii=False),
                name=f"📥 Response — {status}",
                attachment_type=allure.attachment_type.JSON,
            )
        except Exception:
            allure.attach(
                response.text or "(sin cuerpo)",
                name=f"📥 Response — {status}",
                attachment_type=allure.attachment_type.TEXT,
            )

    # ─────────────────────────────────────────────────────────
    # HTTP METHODS
    # ─────────────────────────────────────────────────────────

    def get(self, url, **kwargs):
        full_url = f"{self.base_url}{url}"
        logger.info(f"GET {full_url}")

        with allure.step(f"GET {url}"):
            self._attach_request("GET", url, **kwargs)
            response = self.client.get(url, headers=self._get_headers(), **kwargs)
            logger.info(f"GET {full_url} → {response.status_code}")
            if not response.is_success:
                logger.error(f"Response body: {response.text}")
            self._attach_response(response)

        return response

    def post(self, url, **kwargs):
        full_url = f"{self.base_url}{url}"
        logger.info(f"POST {full_url}")

        with allure.step(f"POST {url}"):
            self._attach_request("POST", url, **kwargs)
            response = self.client.post(url, headers=self._get_headers(), **kwargs)
            logger.info(f"POST {full_url} → {response.status_code}")
            logger.debug(f"Response body: {response.text}")
            if not response.is_success:
                logger.error(f"Response body: {response.text}")
            self._attach_response(response)

        return response

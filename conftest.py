import os
import pytest
from pathlib import Path
from datetime import datetime, timedelta
from playwright.sync_api import sync_playwright
from models.face_models import (
    LoginResponse, ValidacionEstadoRequest, ValidacionEstadoResponse,
    ConsultarValidacionRequest, ConsultarValidacionResponse,
    AgreementProcessFilter, AgreementProcessFindRequest, AgreementProcessFindResponse
)
from services.api_auth_service import ApiAuthService
from services.consola_auth_service import ConsolaAuthService
from services.ibetaWeb_service import ValidacionEstadoService
from services.agreement_process_service import AgreementProcessService
from pages.login_consola import LoginPage
from utils.config import Config


# ======================
# ALLURE ENVIRONMENT
# ======================

@pytest.fixture(scope="session", autouse=True)
def allure_environment(request):
    """Escribe environment.properties en el mismo directorio que allure usa para los JSONs."""
    allure_dir = request.config.getoption("--alluredir", default=None)
    if not allure_dir:
        return  # Allure no está activo en esta ejecución

    # Resolver ruta relativa contra el rootdir de pytest
    if not os.path.isabs(allure_dir):
        allure_dir = os.path.join(str(request.config.rootdir), allure_dir)

    os.makedirs(allure_dir, exist_ok=True)
    env_path = os.path.join(allure_dir, "environment.properties")
    with open(env_path, "w", encoding="utf-8") as f:
        f.write("Environment=PRO\n")
        f.write(f"API_URL={Config.API_URL}\n")
        f.write(f"CONSOLA_URL={Config.CONSOLA_URL}\n")



# ======================
# SERVICES API FIXTURE
# ======================

@pytest.fixture
def test_user_api():
    return {
        "username": Config.API_USUARIO,
        "password": Config.API_PASSWORD,
        "documento": Config.DOCUMENTO,
        "doc_type": Config.TIPO_DOCUMENTO
    }

@pytest.fixture
def api_auth_service():
    return ApiAuthService()





@pytest.fixture(scope="session")
def token_api():
    auth = ApiAuthService()
    response = auth.login_api(
        username=Config.API_USUARIO,
        password=Config.API_PASSWORD
    )
    data = LoginResponse(**response.json())  # ← Validación con pydantic
    return data.accessToken

@pytest.fixture(scope="session")
def test_convenios():
    return {
        "convenio_ibetaWeb": Config.CONVENIO_FLUJO_ONBOARDING,
        "convenio_ibetaweb": Config.CONVENIO_CERTIFICACION
    }

@pytest.fixture(scope="session")
def test_usuario_ibetaWeb():
    return {
        "documento": Config.DOCUMENTO,
        "doc_type": Config.TIPO_DOCUMENTO,
        "convenio": Config.CONVENIO_FLUJO_ONBOARDING,
        "celular": Config.CELULAR,
        "usuario_red": Config.USUARIO_RED,
        "correo": Config.CONSOLA_EMAIL
    }

# ======================
# FLUJO IBETA2 FIXTURES
# ======================

@pytest.fixture(scope="session")
def solicitud_validacion(token_api, test_convenios, test_usuario_ibetaWeb):
    """Llama a SolicitudValidacionEstado UNA vez por sesión y retorna el objeto de datos completo."""
    service = ValidacionEstadoService(token=token_api)

    request = ValidacionEstadoRequest(
        guidConv=test_convenios["convenio_ibetaWeb"],
        tipoValidacion=4,
        asesor=test_usuario_ibetaWeb["usuario_red"],
        sede=14141414,
        tipoDoc=test_usuario_ibetaWeb["doc_type"],
        numDoc=test_usuario_ibetaWeb["documento"],
        email=test_usuario_ibetaWeb["correo"],
        celular=test_usuario_ibetaWeb["celular"],
        usuario=test_usuario_ibetaWeb["usuario_red"]
    )

    response = service.validacion_estado_ibetaWeb(request)
    data = ValidacionEstadoResponse(**response.json())
    return data.data  # retorna ValidacionEstadoData completo

@pytest.fixture(scope="session")
def guid_ciudadano(solicitud_validacion):
    return solicitud_validacion.guidCiudadano

@pytest.fixture(scope="session")
def proceso_convenio_guid(solicitud_validacion):
    return solicitud_validacion.procesoConvenioGuid

@pytest.fixture(scope="session")
def consulta_validacion(token_api, proceso_convenio_guid, test_convenios):
    """Llama a ConsultarValidacion UNA vez por sesión y retorna el objeto de datos completo."""
    service = ValidacionEstadoService(token=token_api)

    request = ConsultarValidacionRequest(
        guidConv=test_convenios["convenio_ibetaWeb"],
        procesoConvenioGuid=proceso_convenio_guid,
        usuario=Config.API_USUARIO,
        clave=Config.CONSULTA_VALIDACION_PASSWORD
    )

    response = service.consultar_validacion(request)
    data = ConsultarValidacionResponse(**response.json())
    return data.data  # retorna ConsultarValidacionData completo

@pytest.fixture(scope="session")
def consulta_solicitudes(token, proceso_convenio_guid):
    """Llama a AgreementProcess/find con ventana móvil de 90 días y retorna los items."""
    service = AgreementProcessService(token=token)

    desde = (datetime.now() - timedelta(days=90)).strftime("%Y-%m-%d")

    request = AgreementProcessFindRequest(
        filter=AgreementProcessFilter(
            numeroDocumento=Config.DOCUMENTO,
            desde=desde
        )
    )

    response = service.find(request)
    data = AgreementProcessFindResponse(**response.json())
    return data.items

# ======================
# BIOMETRIA FIXTURES
# ======================

@pytest.fixture(scope="session")
def test_biometria_files():
    base = Path(__file__).parent / "data"
    return {
        "biometria": base / "biometria.png",
        "biometria_gesto": base / "biometria_gesto.webm"
    }

# ======================
# DOCUMENTO FIXTURES
# ======================

@pytest.fixture(scope="session")
def test_documento_files():
    base = Path(__file__).parent / "data"
    return {
        "anverso": base / "anverso.jpg",
        "reverso":  base / "reverso.jpg"
    }

# ======================
# SERVICES CONSOLA FIXTURE
# ======================

@pytest.fixture
def test_user():
    return {
        "email": Config.CONSOLA_EMAIL,
        "password": Config.B64_CONSOLA_PASSWORD
    }

@pytest.fixture(scope="session")
def token():
    auth = ConsolaAuthService()

    response = auth.login(
        username=Config.CONSOLA_EMAIL,
        password=Config.B64_CONSOLA_PASSWORD
    )

    data = response.json()

    return data["accessToken"]

@pytest.fixture
def consola_auth_service():
    return ConsolaAuthService()

# ======================
# POM FIXTURE
# ======================

@pytest.fixture
def login_page(page):
    return LoginPage(page)

# ======================
# PLAYWRIGHT FIXTURE
# ======================

@pytest.fixture
def page():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()

        yield page

        browser.close()
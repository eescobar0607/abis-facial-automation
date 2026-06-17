import allure
from services.ibetaWeb_service import ValidacionEstadoService
from models.face_models import ValidacionEstadoRequest, ValidacionEstadoResponse

pytestmark = [
    allure.epic("ABIS Facial — PRO"),
    allure.feature("Flujo ibetaWeb"),
]


@allure.story("Solicitud de Validación de Estado")
@allure.title("Solicitud ibetaWeb — retorna GUID de proceso y ciudadano")
@allure.severity(allure.severity_level.CRITICAL)
def test_validacion_ibetaWeb(test_convenios, token_api, test_usuario_ibetaWeb):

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

    # ── Validación HTTP ───────────────────────────────────────────────────────
    assert response.status_code == 200

    # ── Validación del contrato de respuesta (Pydantic) ───────────────────────
    data = ValidacionEstadoResponse(**response.json())

    assert data.code == 200
    assert data.codeName == "OK"

    # ── Validación de datos del proceso ───────────────────────────────────────
    assert data.data.procesoConvenioGuid is not None
    assert data.data.url is not None
    assert data.data.estadoProceso is not None
    assert data.data.guidCiudadano is not None

import allure
from services.documento_service import DocumentoService
from models.face_models import GuardarDocumentoResponse

pytestmark = [
    allure.epic("ABIS Facial — PRO"),
    allure.feature("Documento de Identidad"),
]


@allure.story("Guardar Documento Ambas Caras V3")
@allure.title("GuardarDocumentoAmbasCarasV3 — anverso y reverso exitosos")
@allure.severity(allure.severity_level.CRITICAL)
def test_guardar_documento_ambas_caras_v3(
    token_api,
    proceso_convenio_guid,
    guid_ciudadano,
    test_documento_files
):
    """
    Flujo encadenado:
      1. solicitud_validacion (fixture) llama a SolicitudValidacionEstado
      2. proceso_convenio_guid y guid_ciudadano vienen de esa misma solicitud
      3. Este test usa ambos GUIDs + imágenes para llamar a GuardarDocumentoAmbasCarasV3
    """
    service = DocumentoService(token=token_api)

    response = service.guardar_documento_ambas_caras_v3(
        guid_proceso_convenio=proceso_convenio_guid,
        guid_ciudadano=guid_ciudadano,
        anverso_path=test_documento_files["anverso"],
        reverso_path=test_documento_files["reverso"]
    )

    # ── Validación HTTP ───────────────────────────────────────────────────────
    assert response.status_code == 200

    # ── Validación del contrato (Pydantic) ────────────────────────────────────
    data = GuardarDocumentoResponse(**response.json())

    # ── Validación de negocio ─────────────────────────────────────────────────
    assert data.anvExitoso is True
    assert data.revExitoso is True
    assert data.respuestaTransaccion.esExitosa is True
    assert data.guidBioAnv is not None
    assert data.guidBioRev is not None

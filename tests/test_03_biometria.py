import allure
from services.biometria_service import BiometriaService
from models.face_models import ValidarBiometriaResponse

pytestmark = [
    allure.epic("ABIS Facial — PRO"),
    allure.feature("Biometría Facial"),
]


@allure.story("Validación Biométrica V3")
@allure.title("ValidarBiometriaV3 — liveness y score válidos")
@allure.severity(allure.severity_level.CRITICAL)
def test_validar_biometria_v3(token_api, guid_ciudadano, test_biometria_files):
    """
    Flujo encadenado:
      1. guid_ciudadano (fixture) llama a SolicitudValidacionEstado
      2. Este test usa ese guid para llamar a ValidarBiometriaV3
    """
    service = BiometriaService(token=token_api)

    response = service.validar_biometria_v3(
        guid_ciudadano=guid_ciudadano,
        biometria_path=test_biometria_files["biometria"],
        biometria_gesto_path=test_biometria_files["biometria_gesto"]
    )

    # ── Validación HTTP ───────────────────────────────────────────────────────
    assert response.status_code == 200

    # ── Validación del contrato (Pydantic) ────────────────────────────────────
    data = ValidarBiometriaResponse(**response.json())

    # ── Validación de negocio ─────────────────────────────────────────────────
    assert data.esValido is True
    assert data.resultado == "OK"
    assert data.spoofDetected is False
    assert data.faceRiskDetected is False
    assert data.score > 0
    assert data.respuestaTransaccion.esExitosa is True

import allure
from utils.config import Config

pytestmark = [
    allure.epic("ABIS Facial — PRO"),
    allure.feature("Consultar Validación OCR"),
]


@allure.story("Consulta del Estado Final del Proceso")
@allure.title("ConsultarValidacion — OCR del reverso y servicios correctamente registrados")
@allure.severity(allure.severity_level.CRITICAL)
def test_consultar_validacion(consulta_validacion, proceso_convenio_guid, test_convenios):
    """
    Flujo encadenado:
      1. solicitud_validacion (fixture) generó el proceso en test_02
      2. test_03 envió la biometría facial
      3. test_04 envió el documento (anverso y reverso)
      4. Este test consulta el estado final y valida que todo quedó registrado
    """
    data = consulta_validacion

    # ── Validación del proceso general ────────────────────────────────────────
    assert data.finalizado is True
    assert data.aprobado is True
    assert data.cancelado is False
    assert data.estadoProceso == 2
    assert data.estadoDescripcion == "Proceso finalizo correctamente"

    # ── Validación de identidad del proceso ───────────────────────────────────
    assert data.numDoc == Config.DOCUMENTO
    assert data.procesoConvenioGuid == proceso_convenio_guid
    assert data.guidConv == test_convenios["convenio_ibetaWeb"]

    # ── Validación biométrica ─────────────────────────────────────────────────
    assert data.comparacionRostroDocumento is True
    assert data.scoreRostroDocumento > 0

    # ── Validación de servicios ───────────────────────────────────────────────
    assert len(data.servicios) == 3

    servicios = {s.subTipos: s for s in data.servicios}

    facial   = servicios["Frontal"]
    anverso  = servicios["Anverso"]
    reverso  = servicios["Reverso"]

    # Todos terminados
    assert facial.terminado is True
    assert anverso.terminado is True
    assert reverso.terminado is True

    # Score facial (generado en test_03)
    assert facial.score > 0

    # Documentos válidos (generados en test_04)
    assert anverso.documentIsValid is True
    assert reverso.documentIsValid is True

    # Barcode del reverso — OCR correcto
    assert reverso.barcode is not None
    assert reverso.barcode.numDoc == Config.DOCUMENTO

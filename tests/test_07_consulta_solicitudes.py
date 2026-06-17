import allure
from utils.config import Config

pytestmark = [
    allure.epic("ABIS Facial — PRO"),
    allure.feature("Consulta de Solicitudes"),
]


@allure.story("Búsqueda de Procesos por Filtro")
@allure.title("AgreementProcess/find — el proceso de esta corrida aparece en los resultados")
@allure.severity(allure.severity_level.NORMAL)
def test_consulta_solicitudes(consulta_solicitudes, proceso_convenio_guid):
    """
    Flujo encadenado:
      1. solicitud_validacion (fixture) generó el proceso en test_02
      2. Este test busca ese proceso vía AgreementProcess/find filtrando por
         documento + ventana móvil de 90 días, y confirma que aparece en los resultados
    """
    guids = [item.guid for item in consulta_solicitudes]
    assert proceso_convenio_guid in guids

    proceso = next(item for item in consulta_solicitudes if item.guid == proceso_convenio_guid)
    assert proceso.numeroDocumento == Config.DOCUMENTO

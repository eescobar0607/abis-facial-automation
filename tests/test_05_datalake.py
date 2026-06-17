import allure
from services.datalake_service import DataLakeService

pytestmark = [
    allure.epic("ABIS Facial — PRO"),
    allure.feature("DataLake"),
]


@allure.story("Consulta de Información Biográfica")
@allure.title("GetAllInfo — retorna datos biográficos del documento consultado")
@allure.severity(allure.severity_level.NORMAL)
def test_get_all_info(test_user_api, token):

    service = DataLakeService(token=token)

    response = service.get_all_info(
        document=test_user_api["documento"],
        doc_type=test_user_api["doc_type"],
        param3=8,
        param4=0
    )

    assert response.status_code == 200

    data = response.json()
    documento_respuesta = data["informacionBiograficaActualizada"]["numeroDoc"]

    assert documento_respuesta == test_user_api["documento"]
    assert data is not None

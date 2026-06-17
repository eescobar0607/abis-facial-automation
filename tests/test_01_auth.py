import allure
import pytest

pytestmark = [
    allure.epic("ABIS Facial — PRO"),
    allure.feature("Autenticación"),
]


@allure.story("Login API")
@allure.title("Login API exitoso — credenciales válidas")
@allure.severity(allure.severity_level.CRITICAL)
def test_login_api_success(api_auth_service, test_user_api):
    response = api_auth_service.login_api(
        username=test_user_api["username"],
        password=test_user_api["password"]
    )
    assert response.status_code == 200

    data = response.json()
    assert "accessToken" in data


@allure.story("Login API")
@allure.title("Login API fallido — credenciales inválidas")
@allure.severity(allure.severity_level.NORMAL)
def test_login_api_invalid_credentials(api_auth_service):

    response = api_auth_service.login_api(
        username="wronguser",
        password="wrongpass"
    )

    assert response.status_code == 400

    data = response.json()
    assert data["error"] == "Invalid Username or Password"


@allure.story("Login Consola")
@allure.title("Login Consola exitoso — credenciales válidas")
@allure.severity(allure.severity_level.CRITICAL)
def test_login_consola_success(consola_auth_service, test_user):
    response = consola_auth_service.login(
        username=test_user["email"],
        password=test_user["password"]
    )
    assert response.status_code == 200

    data = response.json()
    assert "accessToken" in data

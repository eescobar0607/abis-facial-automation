import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    API_URL = os.getenv("API_URL")
    IBETA2_URL = os.getenv("IBETA2_URL")
    CONSOLA_URL = os.getenv("CONSOLA_URL")
    CONSOLA_EMAIL = os.getenv("CONSOLA_EMAIL")
    CONSOLA_PASSWORD = os.getenv("CONSOLA_PASSWORD")
    B64_CONSOLA_PASSWORD = os.getenv("B64_CONSOLA_PASSWORD")
    API_USUARIO = os.getenv("API_USUARIO")
    API_PASSWORD = os.getenv("API_PASSWORD")
    DOCUMENTO = os.getenv("DOCUMENTO")
    CELULAR = os.getenv("CELULAR")
    USUARIO_RED = os.getenv("USUARIO_RED")
    TIPO_DOCUMENTO = os.getenv("TIPO_DOCUMENTO")
    CONVENIO_FLUJO_ONBOARDING = os.getenv("CONVENIO_FLUJO_ONBOARDING")
    CONVENIO_CERTIFICACION = os.getenv("CONVENIO_CERTIFICACION")
    CONSULTA_VALIDACION_PASSWORD = os.getenv("CONSULTA_VALIDACION_PASSWORD")


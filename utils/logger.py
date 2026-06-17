import logging
import os
from datetime import datetime, timedelta

LOG_DIR = os.path.join(os.getcwd(), "logs")
os.makedirs(LOG_DIR, exist_ok=True)

# Un archivo por día — todas las ejecuciones del día se acumulan en él
LOG_FILE = os.path.join(LOG_DIR, f"{datetime.now().strftime('%Y-%m-%d')}.log")


def _limpiar_logs_antiguos(dias: int = 7):
    """Elimina archivos de log con más de `dias` días de antigüedad."""
    limite = datetime.now() - timedelta(days=dias)
    for archivo in os.listdir(LOG_DIR):
        if not archivo.endswith(".log"):
            continue
        ruta = os.path.join(LOG_DIR, archivo)
        try:
            fecha_archivo = datetime.fromtimestamp(os.path.getmtime(ruta))
            if fecha_archivo < limite:
                os.remove(ruta)
        except (OSError, ValueError):
            pass


# Ejecutar limpieza al importar el módulo (una vez por sesión de pytest)
_limpiar_logs_antiguos(dias=7)


def get_logger(name: str) -> logging.Logger:
    """
    Retorna un logger configurado para escribir en el archivo del día actual.
    Todas las ejecuciones del mismo día se acumulan en el mismo archivo.
    """
    logger = logging.getLogger(name)
    logger.setLevel(logging.DEBUG)

    if logger.handlers:
        return logger

    formatter = logging.Formatter(
        "%(asctime)s | %(name)s | %(levelname)s | %(message)s",
        "%Y-%m-%d %H:%M:%S"
    )

    # mode='a' → append, acumula todas las ejecuciones del día
    file_handler = logging.FileHandler(LOG_FILE, mode="a", encoding="utf-8")
    file_handler.setFormatter(formatter)
    file_handler.setLevel(logging.DEBUG)

    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)
    console_handler.setLevel(logging.INFO)

    logger.addHandler(file_handler)
    logger.addHandler(console_handler)

    return logger

# tests/conftest.py
# --- Garantizar que pytest vea el paquete "src" ---
import os
import sys
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SRC_DIR = os.path.join(BASE_DIR, "src")
if SRC_DIR not in sys.path:
    sys.path.insert(0, SRC_DIR)
# --------------------------------------------------

import pytest
from dotenv import load_dotenv

# Cargar variables del .env del proyecto
load_dotenv(os.path.join(BASE_DIR, ".env"))

# Importar usando el paquete dentro de src/
from src.services.auth import settings
from src.audius_api.audius_client import AudiusClient

@pytest.fixture(scope="session")
def client():
    """
    Cliente básico para Audius.
    Usa AUDIUS_API_KEY/JWT/HOST/CONTENT_NODE desde .env
    """
    if not settings.api_key:
        pytest.skip("AUDIUS_API_KEY no está configurado en .env", allow_module_level=True)

    c = AudiusClient(
        api_key=settings.api_key,
        jwt=settings.jwt or None,
        host=settings.host or None,
        content_node=settings.content_node or None,
    )
    return c
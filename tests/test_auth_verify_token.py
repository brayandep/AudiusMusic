import pytest
from src.services.auth import settings

@pytest.mark.smoke
def test_verify_token_smoke(client):
    if not settings.jwt:
        pytest.skip("AUDIUS_JWT no configurado. Genera el JWT y colócalo en .env para esta prueba.")
    res = client.verify_token()
    assert "data" in res
    data = res["data"]
    # Muestra info útil en la consola de pytest
    print("userId:", data.get("userId"))
    print("handle:", data.get("handle"))
    print("verified:", data.get("verified"))

    # Puedes validar tu handle si quieres (ajusta el valor esperado):
    # assert data.get("handle") == "brayandep12"
    assert data.get("userId") or data.get("handle")
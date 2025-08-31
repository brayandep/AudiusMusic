# src/audius_api/endpoints.py
from dataclasses import dataclass

@dataclass(frozen=True)
class ContentNodeEndpoints:
    # Subir audio como archivo binario (form-data key: "track")
    upload_audio: str = "/track_content"
    # Subir metadata del track (JSON)
    upload_metadata: str = "/tracks/metadata"
    # Registrar track enlazando audio + metadata
    create_track: str = "/tracks"

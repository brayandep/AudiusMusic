# src/audius_api/audius_client.py
from __future__ import annotations
import requests
from typing import Optional, Any, Dict
from .endpoints import ContentNodeEndpoints

DEFAULT_DISCOVERY = "https://discoveryprovider.audius.co"
DISCOVERY_RESOLVER = "https://api.audius.co"


class AudiusClient:
    """
    Cliente HTTP simple para Audius:
    - verify_token() usa el Discovery Host
    - upload_audio / upload_metadata / create_track usan Content Node (para WRITE)
    """

    def __init__(
        self,
        api_key: str,
        jwt: Optional[str] = None,
        host: Optional[str] = None,
        content_node: Optional[str] = None,
        session: Optional[requests.Session] = None,
        endpoints: ContentNodeEndpoints = ContentNodeEndpoints(),
    ) -> None:
        self.api_key = api_key
        self.jwt = jwt
        self.host = host or self._resolve_discovery_host()
        self.content_node = content_node  # requerido para write
        self.session = session or requests.Session()
        self.endpoints = endpoints

    # ----------- Helpers -----------
    def _resolve_discovery_host(self) -> str:
        try:
            r = requests.get(DISCOVERY_RESOLVER, timeout=10)
            r.raise_for_status()
            data = r.json()
            hosts = data.get("data") or []
            return hosts[0] if hosts else DEFAULT_DISCOVERY
        except Exception:
            return DEFAULT_DISCOVERY

    def _auth_headers(self) -> Dict[str, str]:
        headers = {"X-API-KEY": self.api_key}
        if self.jwt:
            headers["Authorization"] = f"Bearer {self.jwt}"
        return headers

    # ----------- READ / VERIFY -----------
    def verify_token(self, jwt: Optional[str] = None) -> Dict[str, Any]:
        token = jwt or self.jwt
        if not token:
            raise ValueError("JWT no configurado. Pásalo como argumento o pon AUDIUS_JWT en .env.")
        url = f"{self.host}/v1/users/verify_token"
        res = self.session.get(url, params={"token": token}, timeout=20)
        res.raise_for_status()
        return res.json()

    # ----------- WRITE (Content Node) -----------
    def upload_audio(self, file_path: str) -> Dict[str, Any]:
        if not self.content_node:
            raise ValueError("AUDIUS_CONTENT_NODE no configurado para operaciones write.")
        url = f"{self.content_node}{self.endpoints.upload_audio}"
        with open(file_path, "rb") as f:
            files = {"track": f}
            res = self.session.post(url, files=files, headers=self._auth_headers(), timeout=120)
        res.raise_for_status()
        return res.json()

    def upload_metadata(self, metadata: Dict[str, Any]) -> Dict[str, Any]:
        if not self.content_node:
            raise ValueError("AUDIUS_CONTENT_NODE no configurado para operaciones write.")
        url = f"{self.content_node}{self.endpoints.upload_metadata}"
        res = self.session.post(url, json=metadata, headers=self._auth_headers(), timeout=60)
        res.raise_for_status()
        return res.json()

    def create_track(self, metadata_uuid: str, track_uuid: str) -> Dict[str, Any]:
        if not self.content_node:
            raise ValueError("AUDIUS_CONTENT_NODE no configurado para operaciones write.")
        url = f"{self.content_node}{self.endpoints.create_track}"
        payload = {
            "metadataFileUUID": metadata_uuid,
            "trackContent": {"trackUUID": track_uuid},
        }
        res = self.session.post(url, json=payload, headers=self._auth_headers(), timeout=60)
        res.raise_for_status()
        return res.json()

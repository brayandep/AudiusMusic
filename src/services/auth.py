import os
from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv()

@dataclass
class Settings:
    api_key: str = os.getenv("AUDIUS_API_KEY", "")
    jwt: str = os.getenv("AUDIUS_JWT", "")
    host: str = os.getenv("AUDIUS_HOST", "")
    content_node: str = os.getenv("AUDIUS_CONTENT_NODE", "")
    enable_write: bool = os.getenv("ENABLE_WRITE", "false").lower() in ("1", "true", "yes")

settings = Settings()
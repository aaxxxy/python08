import os
import sys
import dotenv import load_dotenv


def lod_configuration() -> dict[str, str]:
    load_dotenv()

    config = {
        "MATRIX_MODE": os.getenv("MATRIX_MODE", "development"),
        "DATABASE_URL": os.getenv("DATABASE_URL", ""),
        "API_KEY": os.getenv("API_KEY", ""),
        "LOG_LEVEL": os.getenv("LOG_LEVEL", "DEBUG"),
        "ZION_ENDPOINT": os.getenv("ZION_ENDPOINT", "")
    }

    return config


def get_mode_message(mode: str) -> str:
    if mode == "production":
        return "Connected to production systms"
    return "Connected to local instance"


def check_confirguration(config: dict[str, str]) -> list[str]:
    warnings: list[str] = []

    if not config["DATABASE_URL"]:
        warnings.append("DATBASE_URL is missing")
    if not config["API_KEY"]:
        warnings.append("API_KEY is missing")
    if not config["ZION_ENDPOINT"]:
        warnings.append("ZION_ENDPOINT is missing")
    
    return warnings


def security_check() -> None:
    print("\nEnvironment security check:")

    env_file_exists = os.path.exists(".env")
    hardcoded_secret_found = False
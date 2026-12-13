"""Local path configuration for analysis scripts.

Set CAPSTONE_DATABASE to the local DuckDB file before running database scripts.
"""
import os
from pathlib import Path


def required_path(name: str) -> Path:
    value = os.environ.get(name)
    if not value:
        raise SystemExit(f"Set the {name} environment variable to a local path before running this script.")
    return Path(value).expanduser()


def database_path() -> str:
    return str(required_path("CAPSTONE_DATABASE"))

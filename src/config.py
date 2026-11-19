
import json
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
CONFIG_PATH = PROJECT_ROOT / ".secrets" / "source_ids.json"


def load_source_config() -> dict:
    """Load Google Drive file IDs from private configuration."""

    with CONFIG_PATH.open("r", encoding="utf-8") as file:
        config = json.load(file)

    for key in ("legacy_file_id", "enterprise_file_id"):
        if not config.get(key):
            raise ValueError(f"Missing configuration value: {key}")

    return config

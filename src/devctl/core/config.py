import os
import yaml
from pathlib import Path
from typing import Any, Dict

class ConfigManager:
    def __init__(self, config_dir: Path = Path.home() / ".devctl"):
        self.config_dir = config_dir
        self.config_file = self.config_dir / "config.yaml"
        self._ensure_config_dir()
        self.config = self._load_config()

    def _ensure_config_dir(self):
        if not self.config_dir.exists():
            self.config_dir.mkdir(parents=True)
        if not self.config_file.exists():
            self._save_config({"plugins": [], "settings": {"theme": "dark"}})

    def _load_config(self) -> Dict[str, Any]:
        with open(self.config_file, "r") as f:
            return yaml.safe_load(f) or {}

    def _save_config(self, config: Dict[str, Any]):
        with open(self.config_file, "w") as f:
            yaml.safe_dump(config, f)

    def get(self, key: str, default: Any = None) -> Any:
        return self.config.get(key, default)

    def set(self, key: str, value: Any):
        self.config[key] = value
        self._save_config(self.config)

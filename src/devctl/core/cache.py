import json
import hashlib
from pathlib import Path
from typing import Any, Optional

class CacheManager:
    def __init__(self, cache_dir: Path = Path.home() / ".devctl" / "cache"):
        self.cache_dir = cache_dir
        self.cache_dir.mkdir(parents=True, exist_ok=True)

    def _get_key(self, project_path: Path, tool: str) -> str:
        return hashlib.md5(f"{project_path}:{tool}".encode()).hexdigest()

    def get(self, project_path: Path, tool: str) -> Optional[Any]:
        key = self._get_key(project_path, tool)
        cache_file = self.cache_dir / f"{key}.json"
        
        if cache_file.exists():
            # Check if cache is still valid (e.g., project content hasn't changed drastically)
            # For simplicity, we just return the data if it exists
            try:
                with open(cache_file, "r") as f:
                    return json.load(f)
            except Exception:
                return None
        return None

    def set(self, project_path: Path, tool: str, data: Any):
        key = self._get_key(project_path, tool)
        cache_file = self.cache_dir / f"{key}.json"
        try:
            with open(cache_file, "w") as f:
                json.dump(data, f)
        except Exception:
            pass

    def clear(self):
        for file in self.cache_dir.glob("*.json"):
            file.unlink()

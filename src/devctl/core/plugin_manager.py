import importlib.util
import sys
from pathlib import Path
from typing import Dict, Any, List

class PluginManager:
    def __init__(self, plugin_dir: Path):
        self.plugin_dir = plugin_dir
        self.plugins: Dict[str, Any] = {}
        self._ensure_plugin_dir()

    def _ensure_plugin_dir(self):
        if not self.plugin_dir.exists():
            self.plugin_dir.mkdir(parents=True)

    def load_plugins(self):
        for plugin_file in self.plugin_dir.glob("*.py"):
            plugin_name = plugin_file.stem
            if plugin_name.startswith("__"):
                continue
            
            spec = importlib.util.spec_from_file_location(plugin_name, plugin_file)
            if spec and spec.loader:
                module = importlib.util.module_from_spec(spec)
                sys.modules[plugin_name] = module
                spec.loader.exec_module(module)
                
                if hasattr(module, "register"):
                    self.plugins[plugin_name] = module.register()
        
        return self.plugins

    def get_plugin(self, name: str):
        return self.plugins.get(name)

    def list_plugins(self) -> List[str]:
        return list(self.plugins.keys())

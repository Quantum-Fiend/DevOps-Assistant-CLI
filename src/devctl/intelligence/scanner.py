import os
from pathlib import Path
from typing import List, Dict, Set

class ProjectScanner:
    def __init__(self, root_path: Path):
        self.root_path = root_path
        self.languages: Set[str] = set()
        self.frameworks: Set[str] = set()
        self.build_tools: Set[str] = set()
        self.package_managers: Set[str] = set()

    def scan(self) -> Dict[str, Any]:
        """
        Scans the project directory to detect environment details.
        """
        for root, dirs, files in os.walk(self.root_path):
            # Skip hidden directories
            dirs[:] = [d for d in dirs if not d.startswith('.')]
            
            for file in files:
                self._detect_by_file(file)
        
        return {
            "languages": list(self.languages),
            "frameworks": list(self.frameworks),
            "build_tools": list(self.build_tools),
            "package_managers": list(self.package_managers),
        }

    def _detect_by_file(self, filename: str):
        # Language detection by extension
        ext_map = {
            ".py": "Python",
            ".js": "JavaScript",
            ".ts": "TypeScript",
            ".rs": "Rust",
            ".java": "Java",
            ".cpp": "C++",
            ".c": "C",
            ".go": "Go",
            ".php": "PHP",
        }
        _, ext = os.path.splitext(filename)
        if ext in ext_map:
            self.languages.add(ext_map[ext])

        # Build tools and package managers
        markers = {
            "package.json": ("JavaScript/TypeScript", "npm/yarn/pnpm"),
            "pyproject.toml": ("Python", "poetry/pip"),
            "requirements.txt": ("Python", "pip"),
            "Cargo.toml": ("Rust", "cargo"),
            "pom.xml": ("Java", "maven"),
            "build.gradle": ("Java", "gradle"),
            "go.mod": ("Go", "go-modules"),
            "composer.json": ("PHP", "composer"),
            "CMakeLists.txt": ("C/C++", "cmake"),
            "Makefile": ("generic", "make"),
        }
        
        if filename in markers:
            lang, tool = markers[filename]
            if lang != "generic":
                self.languages.add(lang)
            self.package_managers.add(tool)

        # Framework detection (simplified)
        if filename == "manage.py": self.frameworks.add("Django")
        if filename == "app.py" or filename == "wsgi.py": self.frameworks.add("Flask/FastAPI")
        if filename == "tsconfig.json": self.frameworks.add("TypeScript Config")
        if filename == "next.config.js": self.frameworks.add("Next.js")
        if filename == "vite.config.ts" or filename == "vite.config.js": self.frameworks.add("Vite")

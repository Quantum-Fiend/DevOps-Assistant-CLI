import subprocess
from pathlib import Path
from typing import List, Dict, Any

class DevOpsOrchestrator:
    def __init__(self, project_path: Path):
        self.project_path = project_path

    def run_tests(self) -> Dict[str, Any]:
        """
        Detects and runs tests across supported languages.
        """
        results = {"success": True, "output": ""}
        
        # Python: pytest or unittest
        if (self.project_path / "pyproject.toml").exists() or (self.project_path / "requirements.txt").exists():
            return self._run_command(["pytest"], "Python")
            
        # JS/TS: npm test
        if (self.project_path / "package.json").exists():
            return self._run_command(["npm", "test"], "JavaScript")
            
        # Rust: cargo test
        if (self.project_path / "Cargo.toml").exists():
            return self._run_command(["cargo", "test"], "Rust")

        # Go: go test ./...
        if (self.project_path / "go.mod").exists():
            return self._run_command(["go", "test", "./..."], "Go")

        return {"success": False, "output": "No test framework detected"}

    def run_build(self) -> Dict[str, Any]:
        """
        Detects and runs build process.
        """
        if (self.project_path / "package.json").exists():
            return self._run_command(["npm", "run", "build"], "JavaScript")
        
        if (self.project_path / "Cargo.toml").exists():
            return self._run_command(["cargo", "build"], "Rust")
            
        if (self.project_path / "Makefile").exists():
            return self._run_command(["make"], "Generic")

        return {"success": False, "output": "No build tool detected"}

    def _run_command(self, cmd: List[str], lang: str) -> Dict[str, Any]:
        try:
            process = subprocess.run(
                cmd, 
                cwd=self.project_path, 
                capture_output=True, 
                text=True,
                shell=True # For Windows
            )
            return {
                "language": lang,
                "command": " ".join(cmd),
                "success": process.returncode == 0,
                "output": process.stdout + process.stderr,
                "exit_code": process.returncode
            }
        except Exception as e:
            return {
                "language": lang,
                "command": " ".join(cmd),
                "success": False,
                "output": str(e),
                "exit_code": -1
            }

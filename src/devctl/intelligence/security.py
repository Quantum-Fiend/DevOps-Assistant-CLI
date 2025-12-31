import re
from pathlib import Path
from typing import List, Dict, Any

class SecurityEngine:
    # Common patterns for secrets
    SECRET_PATTERNS = {
        "AWS API Key": r"AKIA[0-9A-Z]{16}",
        "Generic Secret": r"(?i)secret|password|token|key",
        "Private Key": r"-----BEGIN RSA PRIVATE KEY-----",
        "Stripe API Key": r"sk_live_[0-9a-zA-Z]{24}",
        "GitHub Token": r"ghp_[a-zA-Z0-9]{36}",
        "Google Cloud Key": r"AIza[0-9A-Za-z-_]{35}",
        "Azure Secret": r"[a-zA-Z0-9]{3}~[a-zA-Z0-9]{34}"
    }

    def __init__(self, project_path: Path):
        self.project_path = project_path

    def scan_secrets(self) -> List[Dict[str, Any]]:
        findings = []
        # We only scan text files and avoid large binaries/node_modules
        exclude_dirs = {'.git', 'node_modules', '__pycache__', 'dist', 'build'}
        
        for file_path in self.project_path.rglob("*"):
            if any(part in exclude_dirs for part in file_path.parts):
                continue
            
            if file_path.is_file():
                try:
                    content = file_path.read_text()
                    for name, pattern in self.SECRET_PATTERNS.items():
                        matches = re.finditer(pattern, content)
                        for match in matches:
                            # Avoid false positives if it's just the word "secret" in a comment
                            # This is a simple proof-of-concept
                            findings.append({
                                "file": str(file_path.relative_to(self.project_path)),
                                "type": name,
                                "line": content.count('\n', 0, match.start()) + 1
                            })
                except (UnicodeDecodeError, PermissionError):
                    continue
        return findings

    def check_vulnerabilities(self) -> List[Dict[str, Any]]:
        """
        Uses 'safety' for Python and placeholders for others.
        """
        findings = []
        if (self.project_path / "requirements.txt").exists():
            import subprocess
            try:
                # safety check --json (if available)
                result = subprocess.run(["safety", "check", "--json"], capture_output=True, text=True, shell=True)
                # Parse json if needed, for now just a summary
                if result.returncode != 0:
                    findings.append({"type": "Python", "message": "Known vulnerabilities in requirements.txt"})
            except Exception:
                pass
        return findings
        return findings

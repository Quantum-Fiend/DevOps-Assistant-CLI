import json
from pathlib import Path
from typing import Dict, Any

class ReportGenerator:
    def __init__(self, results: Dict[str, Any]):
        self.results = results

    def to_json(self, output_path: Path):
        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(self.results, f, indent=4)

    def to_markdown(self, output_path: Path):
        md = f"# DevOps Assistant Report: {self.results.get('path', 'Unknown Project')}\n\n"
        md += f"## Health Score: {self.results.get('score', 0)}/100\n\n"
        
        # Details
        details = self.results.get("details", {})
        md += "### Project Overview\n"
        md += f"- **Languages:** {', '.join(details.get('languages', []))}\n"
        md += f"- **Frameworks:** {', '.join(details.get('frameworks', []))}\n"
        md += f"- **Package Managers:** {', '.join(details.get('package_managers', []))}\n\n"
        
        # Security
        security = self.results.get("security", [])
        if security:
            md += "### 🔐 Security Findings\n"
            for find in security:
                md += f"- **{find['type']}** in `{find['file']}:L{find['line']}`\n"
            md += "\n"
            
        # Git
        git = self.results.get("git", {})
        if git:
            md += "### 🔄 Git Insights\n"
            md += f"- **Branch:** {git.get('branch')}\n"
            md += f"- **Latest Commit:** `{git.get('latest_commit')}`\n"
            md += "- **Hotspots:** " + ", ".join([f"`{h['file']}` ({h['changes']})" for h in git.get("hotspots", [])]) + "\n\n"
            
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(md)

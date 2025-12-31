from pathlib import Path
from devctl.intelligence.scanner import ProjectScanner
from devctl.core.config import ConfigManager
from devctl.core.plugin_manager import PluginManager
from devctl.git.git_client import GitIntelligence
from devctl.intelligence.static_analysis import PythonAnalyzer, JavaScriptAnalyzer, RustAnalyzer, GoAnalyzer
from devctl.intelligence.security import SecurityEngine
from devctl.core.cache import CacheManager

class DevCtlEngine:
    def __init__(self, project_path: Path):
        self.project_path = project_path
        self.config = ConfigManager()
        self.scanner = ProjectScanner(project_path)
        self.plugin_manager = PluginManager(self.config.config_dir / "plugins")
        self.git = GitIntelligence(project_path)
        self.analyzers = [PythonAnalyzer(), JavaScriptAnalyzer(), RustAnalyzer(), GoAnalyzer()]
        self.security = SecurityEngine(project_path)
        self.cache = CacheManager()

    def run_full_scan(self, use_cache: bool = True):
        """
        Performs a full project scan: auto-detection, static analysis, and git insights.
        """
        if use_cache:
            cached = self.cache.get(self.project_path, "full_scan")
            if cached:
                return cached
                
        # 1. Project Detection
        project_details = self.scanner.scan()
        
        # 2. Static Analysis
        analysis_results = self._run_static_analysis()
        
        # 3. Git Insights
        git_insights = self.git.get_summary() if self.git.is_repo() else None
        git_risks = self.git.detect_risks() if self.git.is_repo() else []
        
        # 4. Security Scan
        security_findings = self.security.scan_secrets()
        vulnerabilities = self.security.check_vulnerabilities()
        
        results = {
            "path": str(self.project_path),
            "details": project_details,
            "analysis": analysis_results,
            "security": security_findings,
            "vulnerabilities": vulnerabilities,
            "git": git_insights,
            "git_risks": git_risks,
            "score": self._calculate_health_score(project_details, git_risks, analysis_results, security_findings)
        }
        
        self.cache.set(self.project_path, "full_scan", results)
        return results

    def _run_static_analysis(self):
        all_files = list(self.project_path.rglob("*"))
        results = {}
        for analyzer in self.analyzers:
            results[analyzer.language] = analyzer.analyze(all_files)
        return results

    def _calculate_health_score(self, details: dict, risks: list, analysis: dict, security: list) -> int:
        # Simple placeholder score logic
        score = 100
        if not details["package_managers"]: score -= 10
        if not details["languages"]: score -= 30
        
        # Penalize for complexity
        py_analysis = analysis.get("Python", {})
        if py_analysis.get("complexity"):
            score -= min(20, len(py_analysis["complexity"]) * 2)
        
        # Penalize for JS findings
        js_analysis = analysis.get("JavaScript", {})
        if js_analysis.get("findings"):
            score -= min(20, len(js_analysis["findings"]) * 5)

        # Penalize for security findings
        score -= min(40, len(security) * 10)

        score -= (len(risks) * 5)
        return max(0, score)

from abc import ABC, abstractmethod
from pathlib import Path
from typing import List, Dict, Any

class BaseAnalyzer(ABC):
    @property
    @abstractmethod
    def language(self) -> str:
        pass

    @abstractmethod
    def analyze(self, files: List[Path]) -> Dict[str, Any]:
        pass

class PythonAnalyzer(BaseAnalyzer):
    @property
    def language(self) -> str:
        return "Python"

    def analyze(self, files: List[Path]) -> Dict[str, Any]:
        from radon.complexity import cc_visit
        from radon.metrics import mi_visit
        
        results = {
            "complexity": [],
            "maintainability": 0,
            "total_functions": 0
        }
        
        mi_scores = []
        for file_path in files:
            if file_path.suffix != ".py":
                continue
            
            try:
                content = file_path.read_text()
                # Cyclomatic Complexity
                cc = cc_visit(content)
                for item in cc:
                    if hasattr(item, 'complexity') and item.complexity > 10:
                        results["complexity"].append({
                            "file": str(file_path.name),
                            "name": item.name,
                            "complexity": item.complexity
                        })
                    results["total_functions"] += 1
                
                # Maintainability Index
                mi = mi_visit(content, multi=False)
                mi_scores.append(mi)
            except Exception:
                continue
        
        if mi_scores:
            results["maintainability"] = sum(mi_scores) / len(mi_scores)
            
        return results

class JavaScriptAnalyzer(BaseAnalyzer):
    @property
    def language(self) -> str:
        return "JavaScript"

    def analyze(self, files: List[Path]) -> Dict[str, Any]:
        # Simple rule-based analysis for JS (since we don't have a specific parser yet)
        results = {"findings": []}
        for file_path in files:
            if file_path.suffix not in [".js", ".ts"]:
                continue
            
            try:
                content = file_path.read_text()
                if "eval(" in content:
                    results["findings"].append({
                        "file": str(file_path.name),
                        "type": "Security",
                        "message": "Usage of 'eval()' detected"
                    })
                if "console.log" in content:
                    results["findings"].append({
                        "file": str(file_path.name),
                        "type": "Best Practice",
                        "message": "Leftover 'console.log' detected"
                    })
            except Exception:
                continue
        return results

class RustAnalyzer(BaseAnalyzer):
    @property
    def language(self) -> str:
        return "Rust"

    def analyze(self, files: List[Path]) -> Dict[str, Any]:
        results = {"findings": []}
        for file_path in files:
            if file_path.suffix != ".rs":
                continue
            try:
                content = file_path.read_text()
                if "unsafe {" in content:
                    results["findings"].append({
                        "file": str(file_path.name),
                        "type": "Safety",
                        "message": "Usage of 'unsafe' code detected"
                    })
                if ".unwrap()" in content:
                    results["findings"].append({
                        "file": str(file_path.name),
                        "type": "Robustness",
                        "message": "Potential panic detected (.unwrap())"
                    })
            except Exception:
                continue
        return results

class GoAnalyzer(BaseAnalyzer):
    @property
    def language(self) -> str:
        return "Go"

    def analyze(self, files: List[Path]) -> Dict[str, Any]:
        results = {"findings": []}
        for file_path in files:
            if file_path.suffix != ".go":
                continue
            try:
                content = file_path.read_text()
                if "panic(" in content:
                    results["findings"].append({
                        "file": str(file_path.name),
                        "type": "Safety",
                        "message": "Usage of 'panic()' detected"
                    })
                if "fmt.Print" in content:
                    results["findings"].append({
                        "file": str(file_path.name),
                        "type": "Best Practice",
                        "message": "Direct 'fmt.Print' in production code"
                    })
            except Exception:
                continue
        return results

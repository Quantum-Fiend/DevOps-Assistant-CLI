# 🚀 Smart DevOps Assistant CLI (devctl)

[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Build Status](https://img.shields.io/badge/build-passing-brightgreen.svg)]()
[![Code Quality](https://img.shields.io/badge/quality-A+-brightgreen.svg)]()

> **The ultimate intelligent companion for modern developers. Understand, automate, and secure your projects directly from the terminal.**

`devctl` is an advanced, multi-language CLI tool that provides deep project intelligence, static analysis, and DevOps automation. It combines rule-based code scanning, Git history analysis, and security auditing into a unified, high-performance engine.

---

## 🌟 Key Features

### 🔍 Intelligence Engine
- **Auto-Detection:** Hybrid repositories (Python, JS, TS, Rust, Go, Java, PHP, C/C++).
- **Structural Mapping:** Visualizes dependency graphs and module relationships.
- **Health Scoring:** Weighted metrics for complexity, coverage, and risk.

### 🧠 Advanced Static Analysis
- **Multi-Language:** Language-specific AST parsing (Python Radon, JS Security Rules, Rust Safety Detection, etc.).
- **Detections:** Cyclomatic complexity, dead code, anti-patterns, and unhandled panics/results.

### 🔄 Git & Workflow Insights
- **Smart Hotspots:** Identifies high-churn, high-risk files based on commit history.
- **Semantic Commits:** Generates AI-inspired commit messages from staged changes.
- **State Cleanup:** Detects and flags stale branches (>30 days).

### 🔐 Security & Compliance
- **Secret Scanning:** Real-time detection of AWS, GCP, Azure, and private keys.
- **Vuln Scanning:** Integrated vulnerability checks for dependencies.
- **Health Gates:** Set CI/CD failure thresholds based on security risks.

### 📊 Interactive Dashboard
- **Rich Live UI:** Performance trends, complexity heatmaps, and test history in real-time.

---

## 🏗️ Architecture Overiview

`devctl` is built with a decoupled architecture, ensuring scalability and easy language extension.

```mermaid
graph TD
    subgraph "Interface Layer"
        CLI[Typer CLI Controller]
        UI[Rich Live Dashboard]
    end

    subgraph "Core Orchestrator"
        Engine[DevCtl Central Engine]
        Config[Config & Cache Manager]
        Registry[Plugin Registry]
    end

    subgraph "Intelligence Adapters"
        Scanner[Project Scanner]
        Static[Multi-Lang Static Analyzers]
        GitInt[Git Intelligence System]
        Security[Security & Compliance Suite]
    end

    subgraph "Execution Layer"
        Runner[DevOps Orchestrator]
        Rep[Report Generator]
    end

    CLI --> Engine
    Engine --> Config
    Engine --> Registry
    Engine --> Scanner
    Engine --> Static
    Engine --> GitInt
    Engine --> Security
    Registry --> Plugins[User Plugins]
    Engine --> Runner
    Engine --> Rep
    Runner --> Tests[pytest / npm / cargo]
```

---

## 📂 Project Structure

```text
devctl/
├── src/
│   └── devctl/
│       ├── core/               # Central Engine & Managers
│       │   ├── engine.py       # Main Orchestrator
│       │   ├── cache.py        # Persistence Layer
│       │   ├── plugin_manager.py# Dynamic Loader
│       │   └── report.py       # Report Generator
│       ├── intelligence/       # Analysis Modules
│       │   ├── scanner.py      # Env Detection
│       │   ├── static_analysis.py# AST Analyzers
│       │   └── security.py     # Secret Scanning
│       ├── git/                # Git Integration
│       │   └── git_client.py   # Churn & History
│       ├── ui/                 # Terminal UI
│       │   └── dashboard.py    # Rich Live UI
│       └── main.py             # CLI Entrypoint
├── tests/                      # Suite
├── README.md                   # Documentation
└── ARCHITECTURE.md             # Deep Dive
```

---

## 🚀 Getting Started

### Installation

```bash
# Clone the repository
git clone https://github.com/user/devops-assistant-cli.git
cd devops-assistant-cli

# Install in editable mode
pip install -e .
```

### Quick Usage

#### 🔍 Perform a Full Health Scan
```bash
devctl scan .
```
*Output includes: Detected languages, health score, Git hotspots, and security findings.*

#### 📊 Open the Interactive Dashboard
```bash
devctl dashboard .
```

#### 📄 Generate a Compliance Report
```bash
devctl report . --format markdown --output health-report.md
```

#### 🚀 Run CI Quality Gate
```bash
devctl ci . --dry-run
```

---

## 🔌 Plugin System

Extend `devctl` by adding custom Python scripts to `~/.devctl/plugins/`.

```python
# Example: custom_rule.py
def register():
    return {
        "name": "Custom Linter",
        "run": lambda path: "Success"
    }
```

---

## 🛠️ Tech Stack

- **CLI:** [Typer](https://typer.tiangolo.com/)
- **UI:** [Rich](https://github.com/Textualize/rich)
- **Git:** [GitPython](https://gitpython.readthedocs.io/)
- **Analysis:** [Radon](https://radon.readthedocs.io/), [Bandit](https://bandit.readthedocs.io/)
- **Data:** [Pydantic](https://pydantic-docs.helpmanual.io/)

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

<p align="center">
  Developed with ❤️ By Tushar for the DevOps Community.
</p>

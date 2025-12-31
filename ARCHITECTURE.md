# 🏗️ Deep-Dive Architecture: Smart DevOps Assistant (devctl)

## 📌 Introduction
The `devctl` system is designed to provide high-fidelity insights into software projects. It operates on three main principles: **Modularity**, **Local-First Analysis**, and **Extensibility**.

---

## 🧩 Component Breakdown

### 1. **Core Orchestration Engine**
The `DevCtlEngine` is the central brain. It maintains the project state and coordinates between various specialized intelligence adapters.
- **Workflow:** Discovery → Static Analysis → Git Intelligence → Security Audit → Aggregation.
- **Persistence:** Uses a high-performance JSON-based caching layer (`CacheManager`) to store analysis results keyed by project path and tool version.

### 2. **Intelligence Adapters**
These modules are responsible for data extraction:
- **ProjectScanner:** Implements heuristic-based detection of languages and frameworks. It identifies key markers like `Cargo.toml`, `go.mod`, and `package.json`.
- **StaticAnalysis Layer:** Implements a plugin-like architecture for language analyzers.
    - **Python:** Uses `Radon` for cyclomatic complexity and maintainability index.
    - **JavaScript/Rust/Go:** Employs rule-based pattern matching for common security pitfalls and best practices.
- **GitIntelligence:** Interfaces with `GitPython` to perform temporal analysis of the repository.
    - **Hotspots:** Calculates churn based on commit frequency.
    - **Smart Log:** Aggregates author statistics and branch stability.

### 3. **Security Engine**
The `SecurityEngine` performs multi-layer audits:
- **Secret Scanning:** Uses optimized regex patterns for AWS, Azure, GCP, and private keys.
- **Vulnerability Check:** Integrated with `safety` for Python and placeholder hooks for other package managers.

### 4. **Plugin Architecture**
`devctl` uses a "Sandboxed Loader" pattern. Users can extend the CLI without modifying the core codebase.
- **Loading:** Dynamically imports Python modules from `~/.devctl/plugins/`.
- **Registration:** Plugins must implement a `register()` hook to expose their capabilities to the engine.

---

## 📊 Data Flow Model

```mermaid
sequenceDiagram
    participant CLI as CLI/Dashboard
    participant Engine as Engine
    participant Cache as CacheManager
    participant Scanner as Scanner
    participant Adapters as Analyzers/Git/Security
    participant Rep as ReportGenerator

    CLI->>Engine: Run Scan (Project Path)
    Engine->>Cache: Request Cached Result
    alt Cache Miss
        Engine->>Scanner: Detect Project Env
        Scanner-->>Engine: Languages, Tools
        Engine->>Adapters: Concurrent Analysis
        Adapters-->>Engine: Complexity, Risky Files, Secrets
        Engine->>Cache: Store Result
    else Cache Hit
        Cache-->>Engine: Returns Serialized Data
    end
    Engine-->>CLI: Return Integrated Results
    CLI->>Rep: Generate Exportable Report
```

---

## 🧪 Implementation Details

- **Concurrency:** Analysis modules are currently sequential but designed for transition to `asyncio` or `multiprocessing` for large-scale enterprise repos.
- **Error Handling:** Implements a "Soft Failure" model—if one analyzer fails (e.g., malformed AST), the engine proceeds with other metrics.
- **Terminal UI:** Leveraging `Rich.Live` and `Rich.Layout` for a state-of-the-art console experience.

---

## 📈 Future Roadmap
- [ ] **AI Integration:** Local LLM integration for code refactoring suggestions.
- [ ] **Custom Rules Engine:** A YAML-based DSL for defining organization-specific static analysis rules.
- [ ] **Full AST Integration:** Moving from pattern matching to full `tree-sitter` integration for all 8 supported languages.
- [ ] **Exporter Plugins:** Direct integration with Slack/Jira for reporting hotspots.

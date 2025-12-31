import typer
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from pathlib import Path
from typing import Optional
from devctl.core.engine import DevCtlEngine
from devctl.core.orchestrator import DevOpsOrchestrator
from devctl.ui.dashboard import DevCtlDashboard
from devctl.core.report import ReportGenerator

app = typer.Typer(
    name="devctl",
    help="Smart DevOps Assistant CLI - Your intelligent project companion.",
    add_completion=False,
)

git_app = typer.Typer(help="🔄 Git intelligence & workflow tools")
app.add_typer(git_app, name="git")

plugin_app = typer.Typer(help="🔌 Extend capabilities with plugins")
app.add_typer(plugin_app, name="plugin")

console = Console()

@app.command()
def scan(
    path: str = typer.Argument(".", help="Path to the project to scan"),
    verbose: bool = typer.Option(False, "--verbose", "-v", help="Enable verbose output"),
):
    """
    🔍 Scan a project and provide intelligence insights.
    """
    project_path = Path(path).resolve()
    console.print(Panel(f"Scanning project at: [bold cyan]{project_path}[/bold cyan]", title="Project Intelligence Engine"))
    
    with console.status("[bold green]Analyzing codebase...") as status:
        engine = DevCtlEngine(project_path)
        results = engine.run_full_scan()
    
    # Display Details
    details = results["details"]
    
    table = Table(title="Project Overview")
    table.add_column("Category", style="cyan")
    table.add_column("Detected", style="magenta")
    
    table.add_row("Languages", ", ".join(details["languages"]) or "None")
    table.add_row("Frameworks", ", ".join(details["frameworks"]) or "None")
    table.add_row("Package Managers", ", ".join(details["package_managers"]) or "None")
    
    console.print(table)

    if results["git"]:
        git = results["git"]
        git_table = Table(title="Git Insights", show_header=False, border_style="dim")
        git_table.add_column("Key", style="cyan")
        git_table.add_column("Value")
        
        git_table.add_row("Active Branch", git["branch"])
        git_table.add_row("Latest Commit", git["latest_commit"])
        git_table.add_row("Authors count", str(git["authors"]))
        
        hotspots = ", ".join([f"{h['file']}({h['changes']})" for h in git["hotspots"]])
        git_table.add_row("Hotspots", hotspots)
        
        console.print(git_table)

    # Static Analysis Display
    if results["analysis"]:
        for lang, data in results["analysis"].items():
            if lang == "Python" and (data.get("complexity") or data.get("maintainability")):
                console.print(f"\n[bold green]{lang} Analysis:[/bold green]")
                console.print(f"  Maintainability Index: [bold cyan]{data['maintainability']:.2f}[/bold cyan]")
                if data["complexity"]:
                    console.print(f"  [bold yellow]Complex functions detected:[/bold yellow]")
                    for item in data["complexity"]:
                        console.print(f"    - {item['name']} ([red]{item['complexity']}[/red]) in {item['file']}")
            
            elif lang == "JavaScript" and data.get("findings"):
                console.print(f"\n[bold yellow]{lang} Analysis:[/bold yellow]")
                for finding in data["findings"]:
                    console.print(f"  [magenta]{finding['type']}:[/magenta] {finding['message']} ([dim]{finding['file']}[/dim])")

    # Security Display
    if results["security"]:
        console.print("\n[bold red]Security Findings:[/bold red]")
        for finding in results["security"]:
            console.print(f"  [red]✖[/red] [bold]{finding['type']}[/bold] detected in {finding['file']}:L{finding['line']}")
    
    if results["vulnerabilities"]:
        console.print("\n[bold red]Dependency Vulnerabilities:[/bold red]")
        for vuln in results["vulnerabilities"]:
            console.print(f"  [red]⚠[/red] {vuln['message']} ({vuln['type']})")

    if results["git_risks"]:
        console.print("\n[bold red]Potential Risks:[/bold red]")
        for risk in results["git_risks"]:
            console.print(f"  [red]⚠[/red] {risk}")
    
    console.print(f"\n[bold green]Health Score:[/bold green] [bold white]{results['score']}/100[/bold white]")

@app.command()
def test(
    path: str = typer.Argument(".", help="Path to the project"),
):
    """
    🧪 Run unified tests across the project.
    """
    project_path = Path(path).resolve()
    console.print(f"Running tests in: [bold green]{project_path}[/bold green]")
    
    with console.status("[bold green]Executing tests...") as status:
        orchestrator = DevOpsOrchestrator(project_path)
        result = orchestrator.run_tests()
    
    if result["success"]:
        console.print("[bold green]✔ Tests passed![/bold green]")
    else:
        console.print("[bold red]🗙 Tests failed or not found.[/bold red]")
        console.print(f"[dim]{result['output']}[/dim]")

@app.command()
def build(
    path: str = typer.Argument(".", help="Path to the project"),
):
    """
    🏗️ Run unified build across the project.
    """
    project_path = Path(path).resolve()
    console.print(f"Building project at: [bold yellow]{project_path}[/bold yellow]")
    
    with console.status("[bold yellow]Executing build...") as status:
        orchestrator = DevOpsOrchestrator(project_path)
        result = orchestrator.run_build()
    
    if result["success"]:
        console.print("[bold green]✔ Build successful![/bold green]")
    else:
        console.print("[bold red]🗙 Build failed or not found.[/bold red]")
        console.print(f"[dim]{result['output']}[/dim]")

@app.command()
def dashboard(
    path: str = typer.Argument(".", help="Path to the project"),
):
    """
    📊 Open the interactive terminal dashboard.
    """
    project_path = Path(path).resolve()
    console.print(f"[bold cyan]Opening Dashboard for {project_path}...[/bold cyan]")
    try:
        dash = DevCtlDashboard(project_path)
        dash.run()
    except KeyboardInterrupt:
        console.print("\n[bold yellow]Exiting Dashboard...[/bold yellow]")

@app.command()
def report(
    path: str = typer.Argument(".", help="Path to the project"),
    format: str = typer.Option("markdown", "--format", "-f", help="Report format (json, markdown)"),
    output: str = typer.Option("report.md", "--output", "-o", help="Output file path"),
):
    """
    📊 Generate a detailed project health report.
    """
    project_path = Path(path).resolve()
    with console.status("[bold green]Generating report...") as status:
        engine = DevCtlEngine(project_path)
        results = engine.run_full_scan(use_cache=False)
        generator = ReportGenerator(results)
        
        output_path = Path(output)
        if format.lower() == "json":
            generator.to_json(output_path)
        else:
            generator.to_markdown(output_path)
            
    console.print(f"[bold green]✔ Report generated at {output_path}[/bold green]")

@app.command()
def ci(
    path: str = typer.Argument(".", help="Path to the project"),
    dry_run: bool = typer.Option(False, "--dry-run", help="Simulate CI run without executing tests"),
):
    """
    🚀 Run CI-style checks (lint, test, build).
    """
    project_path = Path(path).resolve()
    console.print(Panel("🚀 Starting CI Workflow Orchestration", style="bold blue"))
    
    engine = DevCtlEngine(project_path)
    results = engine.run_full_scan()
    
    # 1. Check Score
    if results["score"] < 50:
        console.print("[bold red]🗙 CI FAILED: Project health score too low![/bold red]")
        raise typer.Exit(code=1)
        
    # 2. Check Security
    if results["security"]:
        console.print("[bold red]🗙 CI FAILED: Secrets detected in codebase![/bold red]")
        raise typer.Exit(code=1)

    if dry_run:
        console.print("[bold yellow]⚠ Dry-run: Skipping test/build execution.[/bold yellow]")
        return

    # 3. Execution
    orchestrator = DevOpsOrchestrator(project_path)
    
    console.print("🧪 Running Tests...")
    test_res = orchestrator.run_tests()
    if not test_res["success"]:
        console.print("[bold red]🗙 CI FAILED: Tests failed.[/bold red]")
        raise typer.Exit(code=1)
        
    console.print("🏗️ Running Build...")
    build_res = orchestrator.run_build()
    if not build_res["success"]:
        console.print("[bold red]🗙 CI FAILED: Build failed.[/bold red]")
        raise typer.Exit(code=1)

    console.print("[bold green]✔ CI SUCCESSFUL![/bold green]")

# --- Git Commands ---

@git_app.command("commit-msg")
def git_commit_msg(path: str = "."):
    """
    Generate a smart commit message based on staged changes.
    """
    engine = DevCtlEngine(Path(path).resolve())
    msg = engine.git.generate_commit_message()
    console.print(f"[bold green]Suggested Commit Message:[/bold green]\n\n[cyan]{msg}[/cyan]")

@git_app.command("stale-branches")
def git_stale_branches(path: str = "."):
    """
    List branches that haven't been touched in 30 days.
    """
    engine = DevCtlEngine(Path(path).resolve())
    stale = engine.git.list_stale_branches()
    if stale:
        console.print("[bold yellow]Stale Branches (30+ days):[/bold yellow]")
        for b in stale:
            console.print(f"  - {b}")
    else:
        console.print("[bold green]No stale branches found![/bold green]")

# --- Plugin Commands ---

@plugin_app.command("list")
def list_plugins():
    """
    List all installed plugins.
    """
    engine = DevCtlEngine(Path("."))
    plugins = engine.plugin_manager.load_plugins()
    if not plugins:
        console.print("[dim]No plugins found.[/dim]")
        return
        
    table = Table(title="Installed Plugins")
    table.add_column("Name", style="cyan")
    table.add_column("Description", style="magenta")
    table.add_column("Version", style="green")
    
    for name, info in plugins.items():
        table.add_row(info["name"], info["description"], info["version"])
    
    console.print(table)

@plugin_app.command("run")
def run_plugin(name: str):
    """
    Run a specific plugin.
    """
    engine = DevCtlEngine(Path("."))
    engine.plugin_manager.load_plugins()
    plugin_module = engine.plugin_manager.get_plugin(name)
    
    if not plugin_module:
        console.print(f"[bold red]Plugin '{name}' not found.[/bold red]")
        return
        
    results = plugin_module["run"](engine.project_path)
    console.print(f"[bold green]Plugin Results:[/bold green] {results}")


if __name__ == "__main__":
    app()

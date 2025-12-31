import time
from rich.live import Live
from rich.table import Table
from rich.layout import Layout
from rich.panel import Panel
from rich.console import Console
from rich.progress import Progress, SpinnerColumn, BarColumn, TextColumn
from devctl.core.engine import DevCtlEngine
from pathlib import Path

class DevCtlDashboard:
    def __init__(self, project_path: Path):
        self.project_path = project_path
        self.engine = DevCtlEngine(project_path)
        self.console = Console()

    def make_layout(self) -> Layout:
        layout = Layout()
        layout.split_column(
            Layout(name="header", size=3),
            Layout(name="main"),
            Layout(name="footer", size=3)
        )
        layout["main"].split_row(
            Layout(name="left"),
            Layout(name="right")
        )
        return layout

    def run(self):
        layout = self.make_layout()
        layout["header"].update(Panel("[bold cyan]Smart DevOps Assistant - DASHBOARD[/bold cyan]", style="white on blue"))
        layout["footer"].update(Panel("Press Ctrl+C to exit", style="dim"))

        with Live(layout, refresh_per_second=4, screen=True):
            while True:
                # In a real app, this would refresh periodically or on events
                results = self.engine.run_full_scan()
                
                # Update main panels
                layout["left"].update(self._make_overview_panel(results))
                layout["right"].update(self._make_details_panel(results))
                
                time.sleep(2)

    def _make_overview_panel(self, results) -> Panel:
        table = Table(title="Project Overview", expand=True)
        table.add_column("Key", style="cyan")
        table.add_column("Value", style="magenta")
        
        details = results["details"]
        table.add_row("Languages", ", ".join(details["languages"]))
        table.add_row("Health Score", f"[bold]{results['score']}/100[/bold]")
        
        if results["git"]:
            table.add_row("Git Branch", results["git"]["branch"])
            table.add_row("Last Commit", results["git"]["latest_commit"])
            
        return Panel(table, title="General Stats")

    def _make_details_panel(self, results) -> Panel:
        findings = []
        if results["security"]:
            findings.append(f"[red]Security Issues: {len(results['security'])}[/red]")
        if results["git_risks"]:
            findings.append(f"[yellow]Git Risks: {len(results['git_risks'])}[/yellow]")
            
        content = "\n".join(findings) or "[green]No critical issues detected[/green]"
        return Panel(content, title="Action Items")
        return Panel(content, title="Action Items")

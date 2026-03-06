from rich.console import Console
from rich.panel import Panel

console = Console()

def show_files(files):
    console.print("\n[bold cyan]Changed Files:[/bold cyan]")
    for f in files:
        console.print(f"[bold] • {f}[/bold]")


def show_commit(msg):
    console.print(
        Panel(msg, title="AI Commit Message", border_style="green", expand=False)
    )


def show_diff(diff):
    console.print("\n[bold cyan]Git Diff:[/bold cyan]\n")
    for line in diff.splitlines():
        if line.startswith("+"):
            console.print(f"[green]{line}[/green]")
        elif line.startswith("-"):
            console.print(f"[red]{line}[/red]")
        elif line.startswith("@@"):
            console.print(f"[cyan]{line}[/cyan]")
        elif line.startswith("diff --git"):
            console.print(f"[bold cyan]{line}[/bold cyan]")
        elif line.startswith("index"):
            console.print(f"[yellow]{line}[/yellow]")
        else:
            console.print(line)
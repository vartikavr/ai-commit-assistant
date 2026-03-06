import typer
import subprocess
from git_utils import get_git_diff, get_changed_files, is_git_repo
from llm import generate_commit
from ui import show_files, show_commit, show_diff
from rich.console import Console

app = typer.Typer()
console = Console()  # Rich console for spinner and colored outputs

@app.command()
def run():

    # Check if inside a git repository
    if not is_git_repo():
        console.print("[red]Not inside a git repository.[/red]")
        raise typer.Exit()

    # Get diff
    diff = get_git_diff()
    if not diff:
        console.print("[red]No staged changes found.[/red]")
        raise typer.Exit()

    files = get_changed_files()
    show_files(files)

    # Show colored diff
    show_diff(diff)

    # Generate commit message with spinner
    with console.status("[bold green]Generating AI commit message..."):
        commit_msg = generate_commit(diff)

    while True:

        show_commit(commit_msg)

        action = typer.prompt(
            "Choose: (c)ommit / (r)egenerate / (e)dit / (x)cancel"
        ).lower()

        if action == "c":
            subprocess.run(["git", "commit", "-m", commit_msg])
            console.print("[bold green]✔ Commit successful[/bold green]")
            break

        elif action == "r":
            # Regenerate commit message with spinner
            with console.status("[bold green]Regenerating commit message..."):
                commit_msg = generate_commit(diff)

        elif action == "e":
            commit_msg = typer.prompt("Edit message")

        elif action == "x":
            console.print("[yellow]Cancelled.[/yellow]")
            break

        else:
            console.print("[red]Invalid option. Try again.[/red]")

if __name__ == "__main__":
    app()
"""GitCraft CLI - Craft beautiful GitHub profile READMEs."""

import click
from rich.console import Console

from gitcraft.generator import ProfileGenerator
from gitcraft.stats import GitHubStats

console = Console()


@click.group()
@click.version_option(version="1.0.0")
def main():
    """GitCraft - Generate stunning GitHub profile READMEs from your activity data."""
    pass


@main.command()
@click.argument("username")
@click.option("--theme", "-t", default="default", help="README theme (default, minimal, dark, gradient)")
@click.option("--output", "-o", default="README.md", help="Output file path")
@click.option("--include-stats/--no-stats", default=True, help="Include contribution stats")
@click.option("--include-languages/--no-languages", default=True, help="Include language breakdown")
@click.option("--include-trophies/--no-trophies", default=True, help="Include GitHub trophies")
def generate(username, theme, output, include_stats, include_languages, include_trophies):
    """Generate a profile README for a GitHub user."""
    console.print(f"[bold cyan]Fetching data for @{username}...[/bold cyan]")

    try:
        stats = GitHubStats(username)
        stats.fetch()

        generator = ProfileGenerator(stats, theme=theme)
        readme = generator.render(
            include_stats=include_stats,
            include_languages=include_languages,
            include_trophies=include_trophies,
        )

        with open(output, "w", encoding="utf-8") as f:
            f.write(readme)

        console.print(f"[bold green]Profile README generated: {output}[/bold green]")
    except Exception as e:
        console.print(f"[bold red]Error: {e}[/bold red]")
        raise SystemExit(1)


@main.command()
@click.argument("username")
def stats(username):
    """Display GitHub stats for a user."""
    console.print(f"[bold cyan]Analyzing @{username}...[/bold cyan]")

    try:
        gh = GitHubStats(username)
        gh.fetch()

        console.print(f"\n[bold]@{gh.username}[/bold]")
        console.print(f"  Repositories: {gh.public_repos}")
        console.print(f"  Followers:    {gh.followers}")
        console.print(f"  Following:    {gh.following}")
        console.print(f"  Total Stars:  {gh.total_stars}")
        console.print(f"  Total Forks:  {gh.total_forks}")
        console.print(f"\n[bold]Top Languages:[/bold]")
        for lang, pct in gh.top_languages(5):
            bar = '#' * int(pct / 5) + '-' * (20 - int(pct / 5))
            console.print(f"  {lang:<15} {bar} {pct:.1f}%")
    except Exception as e:
        console.print(f"[bold red]Error: {e}[/bold red]")
        raise SystemExit(1)


@main.command()
@click.option("--theme", "-t", default="default", help="Theme to preview")
def themes(theme):
    """Preview available README themes."""
    from gitcraft.generator import THEMES

    console.print("[bold]Available Themes:[/bold]\n")
    for t in THEMES:
        marker = " [cyan]<<<[/cyan]" if t == theme else ""
        console.print(f"  [bold]{t}[/bold]{marker}")


if __name__ == "__main__":
    main()

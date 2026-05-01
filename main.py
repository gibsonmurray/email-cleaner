#!/usr/bin/env python3
"""Email Cleaner — trash insignificant Gmail emails (no attachments)."""

import sys
from rich.console import Console
from rich.table import Table
from rich.prompt import Confirm, Prompt
from rich.panel import Panel
from rich import box

from auth import get_gmail_service
from categories import CATEGORIES, Category
from cleaner import CategoryResult, scan_categories, trash_messages

console = Console()


def print_banner():
    console.print(
        Panel.fit(
            "[bold cyan]Email Cleaner[/bold cyan]\n"
            "[dim]Trash insignificant Gmail emails with no attachments[/dim]",
            border_style="cyan",
        )
    )
    console.print()


def print_scan_results(results: list[CategoryResult]) -> int:
    table = Table(box=box.ROUNDED, show_footer=True)
    table.add_column("#", style="dim", width=4)
    table.add_column("Category", footer="[bold]Total[/bold]")
    table.add_column("Description", style="dim")
    table.add_column(
        "Emails found",
        justify="right",
        footer=f"[bold]{sum(r.count for r in results):,}[/bold]",
    )

    for i, r in enumerate(results, 1):
        count_style = "green" if r.count == 0 else "yellow"
        table.add_row(
            str(i),
            f"{r.category.emoji}  {r.category.name}",
            r.category.description,
            f"[{count_style}]{r.count:,}[/{count_style}]",
        )

    console.print(table)
    return sum(r.count for r in results)


def select_categories(results: list[CategoryResult]) -> list[CategoryResult]:
    """Let the user pick which categories to trash, or accept all."""
    console.print()
    console.print("[bold]Which categories would you like to trash?[/bold]")
    console.print(
        "  Enter comma-separated numbers (e.g. [cyan]1,3,5[/cyan]), "
        "[cyan]all[/cyan] to select all with matches, "
        "or [cyan]none[/cyan] to cancel."
    )

    non_empty = [r for r in results if r.count > 0]
    if not non_empty:
        console.print("[green]Your inbox is already clean![/green]")
        return []

    while True:
        raw = Prompt.ask("Selection", default="all").strip().lower()

        if raw == "none":
            return []

        if raw == "all":
            return non_empty

        try:
            indices = [int(x.strip()) for x in raw.split(",")]
            selected = []
            for idx in indices:
                if 1 <= idx <= len(results):
                    r = results[idx - 1]
                    if r.count > 0:
                        selected.append(r)
                    else:
                        console.print(f"  [dim]Category {idx} has 0 matches — skipping.[/dim]")
                else:
                    console.print(f"  [red]Invalid number: {idx}[/red]")
            if selected:
                return selected
        except ValueError:
            pass

        console.print("[red]Please enter valid numbers, 'all', or 'none'.[/red]")


def confirm_and_trash(service, selected: list[CategoryResult]):
    total = sum(r.count for r in selected)
    console.print()
    console.print(
        f"[bold yellow]About to move [white]{total:,}[/white] emails to Trash.[/bold yellow]"
    )
    console.print("[dim]Emails go to Trash, not permanently deleted. You can restore them.[/dim]")
    console.print()

    if not Confirm.ask(f"Confirm trashing {total:,} emails?", default=False):
        console.print("[dim]Cancelled — nothing was changed.[/dim]")
        return

    console.print()
    total_trashed = 0
    for r in selected:
        with console.status(f"Trashing {r.category.emoji}  {r.category.name} ({r.count:,} emails)…"):
            n = trash_messages(service, r.message_ids)
            total_trashed += n
        console.print(f"  [green]✓[/green]  {r.category.emoji}  {r.category.name} — {n:,} trashed")

    console.print()
    console.print(
        Panel.fit(
            f"[bold green]Done![/bold green] Moved [bold]{total_trashed:,}[/bold] emails to Trash.",
            border_style="green",
        )
    )


def main():
    print_banner()

    console.print("[dim]Authenticating with Gmail…[/dim]")
    try:
        service = get_gmail_service()
    except FileNotFoundError as e:
        console.print(f"[bold red]Error:[/bold red] {e}")
        sys.exit(1)
    console.print("[green]✓[/green] Authenticated\n")

    console.print("[dim]Scanning mailbox — this may take a moment…[/dim]\n")
    results = scan_categories(service, CATEGORIES)

    total = print_scan_results(results)

    if total == 0:
        console.print("\n[green]Nothing to clean — your mailbox is spotless![/green]")
        return

    selected = select_categories(results)
    if not selected:
        console.print("[dim]Nothing selected. Exiting.[/dim]")
        return

    confirm_and_trash(service, selected)


if __name__ == "__main__":
    main()

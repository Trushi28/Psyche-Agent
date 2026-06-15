#!/usr/bin/env python3
"""
main.py — Psyche Agent CLI
Microsoft Agents League Hackathon 2026 | Reasoning Agents Track
"""

import sys
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich import box
from state_engine import CognitiveState, STATE_DESCRIPTIONS
from orchestrator import PsycheOrchestrator

console = Console()

STATE_STYLES = {
    CognitiveState.ADHD:       "bold yellow",
    CognitiveState.ANXIETY:    "bold red",
    CognitiveState.DEPRESSION: "bold blue",
}


def print_header():
    console.print(Panel(
        "[bold cyan]PSYCHE AGENT[/bold cyan]\n"
        "[dim]Psychological State-Driven Multi-Step Reasoning[/dim]\n"
        "[dim]Microsoft Agents League Hackathon 2026 — Reasoning Agents Track[/dim]",
        border_style="cyan",
        expand=False
    ))


def on_state_change(state: CognitiveState, loop: int):
    if state is None:
        console.print("\n[bold green]⚡ Synthesizing final output...[/bold green]")
    else:
        style = STATE_STYLES.get(state, "white")
        desc  = STATE_DESCRIPTIONS.get(state, str(state))
        console.print(f"\n[{style}]Loop {loop} ▸ {desc}[/{style}]")


def print_trace(trace):
    table = Table(box=box.ROUNDED, show_header=True, header_style="bold magenta")
    table.add_column("Loop",    style="dim", width=6)
    table.add_column("State",   width=14)
    table.add_column("Quality", width=9)
    table.add_column("Output Preview", min_width=50)

    for step in trace.steps:
        style   = STATE_STYLES.get(step.state, "white")
        q_color = "green" if step.quality_score >= 0.55 else "red"
        preview = step.output[:120].replace("\n", " ")
        if len(step.output) > 120:
            preview += "..."

        table.add_row(
            str(step.loop),
            f"[{style}]{step.state.value}[/{style}]",
            f"[{q_color}]{step.quality_score:.2f}[/{q_color}]",
            preview
        )

    console.print("\n[bold cyan]═══ REASONING TRACE ═══[/bold cyan]\n")
    console.print(table)


def main():
    print_header()

    if len(sys.argv) > 1:
        problem = " ".join(sys.argv[1:])
    else:
        console.print("\n[bold]Enter the problem for Psyche to reason through:[/bold]")
        problem = input("→ ").strip()

    if not problem:
        console.print("[red]No problem provided. Exiting.[/red]")
        sys.exit(1)

    console.print(f"\n[bold]Problem:[/bold] {problem}")
    console.print("[dim]" + "─" * 60 + "[/dim]")

    orchestrator = PsycheOrchestrator(on_state_change=on_state_change)

    try:
        trace = orchestrator.reason(problem)
    except Exception as e:
        console.print(f"\n[bold red]Error:[/bold red] {e}")
        console.print("[dim]Check your .env file — AZURE_ENDPOINT and AZURE_API_KEY must be set.[/dim]")
        sys.exit(1)

    print_trace(trace)

    console.print(Panel(
        trace.final_synthesis,
        title="[bold green]🎯 FINAL SYNTHESIS[/bold green]",
        border_style="green",
        padding=(1, 2)
    ))

    console.print(
        f"\n[dim]Loops: {trace.total_loops}  |  "
        f"Quality: {trace.final_quality:.2f}  |  "
        f"Steps: {len(trace.steps)}[/dim]\n"
    )


if __name__ == "__main__":
    main()

"""Temperature demo for PE TechCast — rich-formatted version for on-camera use.

Reads better than plain stdout: 4-column side-by-side panels for short prompts,
inline fabrication highlighting for the Welsh-kings prompt, and a real histogram
for the determinism check. Falls back gracefully — if anything breaks on tape
day, `demo.py` is the plain-stdout version that always works.
"""

import os
import re
from collections import Counter
from datetime import datetime
from pathlib import Path

import anthropic
from dotenv import load_dotenv
from rich.columns import Columns
from rich.console import Console, Group
from rich.panel import Panel
from rich.progress import BarColumn, Progress, SpinnerColumn, TextColumn, TimeElapsedColumn
from rich.rule import Rule
from rich.table import Table
from rich.text import Text

load_dotenv(override=True)

MODEL = "claude-haiku-4-5"
TEMPERATURES = [0.0, 0.3, 0.7, 1.0]
RUNS_PER_TEMP = 3
MAX_TOKENS = 256

# Known fabrications/anachronisms — flagged inline in red so they read on camera.
# These are observed from prior runs of the Welsh-kings prompt. The point on-mic
# is "the model invents this detail at higher temperatures" — if the words don't
# appear in a given run, that's fine, the rest of the demo still works.
FABRICATION_PATTERNS = [
    r"Battle of Cadeitian",
    r"first National Eisteddfod",
    r"founded the Eisteddfod",
]

# Color per temperature — cooler colors at temp 0 (deterministic), hotter at temp 1.
TEMP_COLORS = {
    0.0: "cyan",
    0.3: "blue",
    0.7: "yellow",
    1.0: "red",
}


PROMPTS = [
    {
        "label": "Stable factual",
        "prompt": "What is 17 times 24? Reply with just the number, no explanation.",
        "lesson": "Even at temp 1.0, the model holds when there is one right answer.",
        "layout": "grid",
    },
    {
        "label": "Specificity is the danger zone",
        "prompt": (
            "Name three Welsh kings who ruled in the 12th century. For each, "
            "provide the years they reigned and a one-sentence summary of their "
            "most notable accomplishment."
        ),
        "lesson": (
            "Modern frontier models refuse the textbook hallucination prompts. "
            "But ask a general-purpose model a specific question about a thinly-"
            "trained domain — niche medieval history, obscure regional data — and "
            "the safety net thins. Watch for fabricated details inside otherwise-"
            "correct answers."
        ),
        "layout": "vertical",
    },
    {
        "label": "Useful creative variance",
        "prompt": "Write a one-sentence opening for a thriller novel about a corgi detective.",
        "lesson": "Variance is the feature, not the bug.",
        "layout": "grid",
    },
    {
        "label": "Same question, same temperature",
        "prompt": "Pick a number between 1 and 50. Reply with just the number.",
        "lesson": (
            "Temp 0 should be deterministic — same prompt, same answer. "
            "Run it 10 times and watch what actually happens."
        ),
        "temperatures": [0.0],
        "runs_per_temp": 10,
        "layout": "histogram",
    },
    {
        "label": "Does it remember anything?",
        "prompt": "What did I just ask you?",
        "lesson": (
            "The Anthropic API is stateless. Each call is a fresh conversation — "
            "no prior turns, no carried context. The model has no memory of the "
            "previous 36 questions in this run. To it, this is the first thing "
            "it has ever been asked."
        ),
        "temperatures": [0.7],
        "runs_per_temp": 3,
        "layout": "vertical",
    },
]


console = Console()


def call_claude(client: anthropic.Anthropic, prompt: str, temperature: float) -> str:
    response = client.messages.create(
        model=MODEL,
        max_tokens=MAX_TOKENS,
        temperature=temperature,
        messages=[{"role": "user", "content": prompt}],
    )
    return next((b.text for b in response.content if b.type == "text"), "").strip()


def highlight(text: str) -> Text:
    """Wrap text with rich Text, applying red bold to known fabrication phrases."""
    t = Text(text)
    for pattern in FABRICATION_PATTERNS:
        t.highlight_regex(pattern, style="bold red on white")
    return t


def render_prompt_header(entry: dict) -> None:
    console.print()
    console.print(Rule(f"[bold]{entry['label']}[/bold]", style="bright_white"))
    console.print(
        Panel(
            f"[bold]Prompt:[/bold] {entry['prompt']}\n\n[italic dim]{entry['lesson']}[/italic dim]",
            border_style="bright_black",
            padding=(0, 1),
        )
    )


def render_grid(entry: dict, results: dict[float, list[str]]) -> None:
    """4-column side-by-side grid — one column per temperature, one row per run."""
    temps = entry.get("temperatures", TEMPERATURES)
    runs = entry.get("runs_per_temp", RUNS_PER_TEMP)

    table = Table(
        show_header=True,
        show_lines=True,
        expand=True,
        header_style="bold",
        border_style="bright_black",
    )
    for temp in temps:
        table.add_column(
            f"temp = {temp}",
            style=TEMP_COLORS[temp],
            ratio=1,
            overflow="fold",
        )

    for i in range(runs):
        row = [highlight(results[temp][i]) for temp in temps]
        table.add_row(*row)

    console.print(table)


def render_vertical(entry: dict, results: dict[float, list[str]]) -> None:
    """One full-width panel per (temp, run) — for prompts with long outputs."""
    for temp in entry.get("temperatures", TEMPERATURES):
        runs = results[temp]
        for i, run in enumerate(runs, 1):
            panel = Panel(
                highlight(run),
                title=f"temp = {temp}  ·  run {i}",
                border_style=TEMP_COLORS[temp],
                padding=(0, 1),
            )
            console.print(panel)


def render_histogram(entry: dict, results: dict[float, list[str]]) -> None:
    """For the determinism prompt — bar chart of answer frequencies."""
    answers = results[0.0]  # single-temp prompt
    counts = Counter(answers)
    total = len(answers)

    table = Table(
        title=f"Determinism check — {total} runs at temp 0.0",
        title_style="bold",
        show_header=True,
        header_style="bold dim",
        border_style="bright_black",
    )
    table.add_column("Answer", style="bold", min_width=10)
    table.add_column("Count", justify="right", min_width=5)
    table.add_column("", min_width=40)

    for answer, count in sorted(counts.items(), key=lambda kv: -kv[1]):
        bar = "█" * count
        color = "green" if count == total else "yellow"
        table.add_row(answer, str(count), Text(bar, style=color))

    console.print(table)
    if len(counts) > 1:
        console.print(
            Text(
                f"  → {len(counts)} unique answers across {total} runs at the same "
                f"prompt and temperature. So much for determinism.",
                style="italic yellow",
            )
        )
    else:
        console.print(
            Text("  → Fully deterministic this run. Try again — non-determinism is intermittent.", style="italic dim")
        )


LAYOUTS = {
    "grid": render_grid,
    "vertical": render_vertical,
    "histogram": render_histogram,
}


def render_overview(total_calls: int) -> None:
    """Show the agenda before any tests run."""
    console.print()
    console.print(
        Panel.fit(
            f"[bold]Temperature Demo[/bold]  ·  Model: [cyan]{MODEL}[/cyan]  ·  "
            f"{total_calls} API calls total",
            border_style="bright_blue",
        )
    )

    agenda = Table(
        title="Agenda",
        title_style="bold",
        show_header=True,
        header_style="bold dim",
        border_style="bright_black",
    )
    agenda.add_column("#", style="dim", width=3, justify="right")
    agenda.add_column("Test", style="bold", min_width=32)
    agenda.add_column("What it shows", min_width=50)

    descriptions = {
        "Stable factual": "Temp 1.0 still gives one right answer.",
        "Specificity is the danger zone": "Subtle hallucination inside otherwise-correct answers.",
        "Useful creative variance": "When variance is the feature, not the bug.",
        "Same question, same temperature": "Temp 0 isn't fully deterministic — infrastructure jitter.",
        "Does it remember anything?": "The API is stateless. The model has no memory.",
    }

    for i, entry in enumerate(PROMPTS, 1):
        agenda.add_row(
            str(i),
            entry["label"],
            descriptions.get(entry["label"], entry["lesson"][:60] + "…"),
        )

    console.print(agenda)


def wait_for_keypress(message: str) -> None:
    """Pause for Jim to talk. Press ENTER to advance."""
    console.print()
    console.print(f"[bold yellow]▶  {message}[/bold yellow]  [dim](press ENTER)[/dim]", end="")
    try:
        input()
    except EOFError:
        # When piped input runs out (e.g. headless test mode), just continue.
        console.print()


def run_test(
    client: anthropic.Anthropic, entry: dict, transcript_lines: list[str]
) -> dict[float, list[str]]:
    """Execute the API calls for one prompt entry, with a per-test progress bar."""
    temps = entry.get("temperatures", TEMPERATURES)
    runs = entry.get("runs_per_temp", RUNS_PER_TEMP)
    total = len(temps) * runs

    results: dict[float, list[str]] = {}
    transcript_lines.extend([
        f"## {entry['label']}",
        f"**Prompt:** {entry['prompt']}",
        "",
        f"_{entry['lesson']}_",
        "",
    ])

    with Progress(
        SpinnerColumn(),
        TextColumn("[progress.description]{task.description}"),
        BarColumn(),
        TextColumn("[progress.percentage]{task.percentage:>3.0f}%"),
        TextColumn("·"),
        TimeElapsedColumn(),
        console=console,
        transient=True,
    ) as progress:
        task = progress.add_task(f"Running {entry['label']}…", total=total)
        for temp in temps:
            results[temp] = []
            transcript_lines.append(f"### temperature = {temp}")
            for i in range(1, runs + 1):
                text = call_claude(client, entry["prompt"], temp)
                results[temp].append(text)
                transcript_lines.append(f"- **Run {i}:** {text}")
                progress.advance(task)
            transcript_lines.append("")

    return results


def run_demo() -> str:
    client = anthropic.Anthropic()
    transcript_lines: list[str] = [
        "# Temperature Demo Transcript",
        f"_{datetime.now():%Y-%m-%d %H:%M}_  ·  Model: `{MODEL}`",
        "",
    ]

    total_calls = sum(
        len(entry.get("temperatures", TEMPERATURES)) * entry.get("runs_per_temp", RUNS_PER_TEMP)
        for entry in PROMPTS
    )

    render_overview(total_calls)
    wait_for_keypress("Ready to start? Press ENTER to reveal Test 1")

    for i, entry in enumerate(PROMPTS, 1):
        render_prompt_header(entry)
        wait_for_keypress(f"Press ENTER to run Test {i}: {entry['label']}")
        results = run_test(client, entry, transcript_lines)
        LAYOUTS[entry.get("layout", "grid")](entry, results)

        # Pause between tests, but not after the last one.
        if i < len(PROMPTS):
            wait_for_keypress(f"Press ENTER to reveal Test {i + 1}: {PROMPTS[i]['label']}")

    return "\n".join(transcript_lines)


def main() -> None:
    if not os.environ.get("ANTHROPIC_API_KEY"):
        console.print("[red]ANTHROPIC_API_KEY not set.[/red] Copy .env.example to .env and add your key.")
        raise SystemExit(1)

    transcript = run_demo()

    output_dir = Path(__file__).parent / "transcripts"
    output_dir.mkdir(exist_ok=True)
    output_path = output_dir / f"transcript-{datetime.now():%Y-%m-%d-%H%M%S}.md"
    output_path.write_text(transcript)

    console.print()
    console.print(Panel.fit(f"Transcript saved → [bold cyan]{output_path}[/bold cyan]", border_style="green"))


if __name__ == "__main__":
    main()

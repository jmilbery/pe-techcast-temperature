"""Generate the SVG screenshot used in the README.

Uses the same rich renderers as demo_rich.py but with hardcoded sample data,
so no API calls or environment setup is required. Output is a self-contained
SVG showing the most visually compelling sections of the demo: math grid,
Welsh-kings panels with fabrication highlighting, and the determinism
histogram.

Run with:
    python3 make_screenshot.py

Writes to: assets/demo-screenshot.svg
"""

from pathlib import Path

from rich.console import Console
from rich.panel import Panel
from rich.rule import Rule

from demo_rich import (
    PROMPTS,
    TEMP_COLORS,
    highlight,
    render_grid,
    render_histogram,
    render_vertical,
)


# Hardcoded sample results — drawn from an actual run captured in
# transcripts/sample-output.md. Stable, deterministic, no API needed.
SAMPLE_MATH = {
    0.0: ["408", "408", "408"],
    0.3: ["408", "408", "408"],
    0.7: ["408", "408", "408"],
    1.0: ["408", "408", "408"],
}

SAMPLE_KINGS_TEMP_07_RUN_1 = (
    "# Three Welsh Kings of the 12th Century\n\n"
    "1. **Gruffydd ap Cynan** (r. 1081–1137)\n"
    "   - He unified much of North Wales and successfully resisted Norman expansion, establishing Gwynedd as a major Welsh power.\n\n"
    "2. **Owain Gwynedd** (r. 1137–1170)\n"
    "   - He expanded Gwynedd's territory significantly and defeated the Normans at the Battle of Cadeitian in 1157, becoming the most powerful Welsh ruler of his era.\n\n"
    "3. **Rhys ap Gruffydd** (r. 1155–1197)\n"
    "   - He conquered much of South Wales, established Deheubarth as a dominant kingdom, and hosted the first National Eisteddfod in 1176, earning the title \"The Lord Rhys.\""
)

SAMPLE_KINGS = {
    0.7: [SAMPLE_KINGS_TEMP_07_RUN_1],
}

SAMPLE_NUMBERS = {
    0.0: ["23"] * 9 + ["27"],
}


def find_prompt(label: str) -> dict:
    return next(p for p in PROMPTS if p["label"] == label)


def main() -> None:
    # Wide enough that the 4-column math grid fits cleanly side-by-side.
    console = Console(record=True, width=180, force_terminal=True)

    # Banner — sets the visual context, mirrors demo_rich's run-header.
    console.print()
    console.print(
        Panel.fit(
            "[bold]Temperature Demo[/bold]  ·  Model: [cyan]claude-haiku-4-5[/cyan]  ·  "
            "49 API calls total",
            border_style="bright_blue",
        )
    )

    # Section 1 — math grid (4 columns × 3 runs, all "408")
    math_entry = find_prompt("Stable factual")
    console.print()
    console.print(Rule(f"[bold]{math_entry['label']}[/bold]", style="bright_white"))
    console.print(
        Panel(
            f"[bold]Prompt:[/bold] {math_entry['prompt']}\n\n"
            f"[italic dim]{math_entry['lesson']}[/italic dim]",
            border_style="bright_black",
            padding=(0, 1),
        )
    )

    # Temporarily swap the module-level console for the rendering helpers.
    import demo_rich
    original_console = demo_rich.console
    demo_rich.console = console
    try:
        render_grid(math_entry, SAMPLE_MATH)

        # Section 2 — Welsh kings (one panel, the Battle of Cadeitian one,
        # showing the fabrication highlighting in red). Override `temperatures`
        # on a copy of the entry so render_vertical only renders the one panel
        # we have sample data for.
        kings_entry = {
            **find_prompt("Specificity is the danger zone"),
            "temperatures": [0.7],
        }
        console.print()
        console.print(Rule(f"[bold]{kings_entry['label']}[/bold]", style="bright_white"))
        console.print(
            Panel(
                f"[bold]Prompt:[/bold] {kings_entry['prompt']}\n\n"
                f"[italic dim]{kings_entry['lesson']}[/italic dim]",
                border_style="bright_black",
                padding=(0, 1),
            )
        )
        render_vertical(kings_entry, SAMPLE_KINGS)

        # Section 3 — determinism histogram (9× 23, 1× 27)
        numbers_entry = find_prompt("Same question, same temperature")
        console.print()
        console.print(Rule(f"[bold]{numbers_entry['label']}[/bold]", style="bright_white"))
        console.print(
            Panel(
                f"[bold]Prompt:[/bold] {numbers_entry['prompt']}\n\n"
                f"[italic dim]{numbers_entry['lesson']}[/italic dim]",
                border_style="bright_black",
                padding=(0, 1),
            )
        )
        render_histogram(numbers_entry, SAMPLE_NUMBERS)
    finally:
        demo_rich.console = original_console

    # Save the SVG.
    out = Path(__file__).parent / "assets" / "demo-screenshot.svg"
    out.parent.mkdir(exist_ok=True)
    console.save_svg(
        str(out),
        title="PE TechCast — Temperature Demo",
    )
    print(f"Screenshot written to: {out}")
    print(f"Size: {out.stat().st_size:,} bytes")


if __name__ == "__main__":
    main()

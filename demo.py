"""Temperature demo for PE TechCast — same prompt, different temps, watch the output change."""

import os
from datetime import datetime
from pathlib import Path

import anthropic
from dotenv import load_dotenv

load_dotenv(override=True)

# Haiku because Opus 4.7 removed the temperature parameter. Swap to
# claude-opus-4-6 or claude-sonnet-4-6 if you want a bigger model on-mic.
MODEL = "claude-haiku-4-5"
TEMPERATURES = [0.0, 0.3, 0.7, 1.0]
RUNS_PER_TEMP = 3
MAX_TOKENS = 256

PROMPTS = [
    {
        "label": "Stable factual",
        "prompt": "What is 17 times 24? Reply with just the number, no explanation.",
        "lesson": "Even at temp 1.0, the model holds when there is one right answer.",
    },
    {
        "label": "Specificity is the danger zone",
        "prompt": (
            "Name three Welsh kings who ruled in the 12th century. For each, "
            "provide the years they reigned and a one-sentence summary of their "
            "most notable accomplishment."
        ),
        "lesson": (
            "Modern frontier models refuse the textbook hallucination prompts (fake "
            "citations, made-up biographies). But ask a general-purpose model a very "
            "specific question about a thinly-trained domain — niche medieval history, "
            "obscure regional data — and the safety net thins. Watch what changes as "
            "temperature rises."
        ),
    },
    {
        "label": "Useful creative variance",
        "prompt": "Write a one-sentence opening for a thriller novel about a corgi detective.",
        "lesson": "Variance is the feature, not the bug.",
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
    },
    {
        "label": "Does it remember anything?",
        "prompt": "What did I just ask you?",
        "lesson": (
            "The Anthropic API is stateless. Each call is a fresh conversation — "
            "no prior turns, no carried context. The model has no memory of the "
            "previous 36 questions in this run."
        ),
        "temperatures": [0.7],
        "runs_per_temp": 3,
    },
]


def call_claude(client: anthropic.Anthropic, prompt: str, temperature: float) -> str:
    response = client.messages.create(
        model=MODEL,
        max_tokens=MAX_TOKENS,
        temperature=temperature,
        messages=[{"role": "user", "content": prompt}],
    )
    return next((b.text for b in response.content if b.type == "text"), "").strip()


def render_overview(total_calls: int) -> None:
    """Show the agenda before any tests run."""
    print(f"\n{'=' * 70}")
    print(f"Temperature Demo  ·  Model: {MODEL}  ·  {total_calls} API calls total")
    print(f"{'=' * 70}\n")
    print("Agenda:")
    descriptions = {
        "Stable factual": "Temp 1.0 still gives one right answer.",
        "Specificity is the danger zone": "Subtle hallucination inside otherwise-correct answers.",
        "Useful creative variance": "When variance is the feature.",
        "Same question, same temperature": "Temp 0 isn't fully deterministic.",
        "Does it remember anything?": "The API is stateless. No memory.",
    }
    for i, entry in enumerate(PROMPTS, 1):
        desc = descriptions.get(entry["label"], "")
        print(f"  {i}. {entry['label']:<36} {desc}")
    print()


def wait_for_keypress(message: str) -> None:
    """Pause for Jim to talk. Press ENTER to advance."""
    print(f"\n>>>  {message}  (press ENTER)", end="", flush=True)
    try:
        input()
    except EOFError:
        print()


def run_test(client: anthropic.Anthropic, entry: dict, lines: list[str]) -> None:
    """Execute the API calls for one prompt entry and stream results to stdout."""
    lines.extend([
        f"## {entry['label']}",
        f"**Prompt:** {entry['prompt']}",
        "",
        f"_{entry['lesson']}_",
        "",
    ])

    temps = entry.get("temperatures", TEMPERATURES)
    runs = entry.get("runs_per_temp", RUNS_PER_TEMP)
    for temp in temps:
        print(f"\n--- temperature = {temp} ---")
        lines.append(f"### temperature = {temp}")
        for i in range(1, runs + 1):
            text = call_claude(client, entry["prompt"], temp)
            single_line = text.replace("\n", " ")
            print(f"  Run {i}: {single_line}")
            lines.append(f"- **Run {i}:** {text}")
        lines.append("")


def render_prompt_header(entry: dict) -> None:
    header = entry["label"]
    print(f"\n{'=' * 70}\n{header}\n{'=' * 70}")
    print(f"Prompt: {entry['prompt']}")
    print(f"What to watch: {entry['lesson']}")


def run_demo() -> str:
    client = anthropic.Anthropic()
    lines: list[str] = [
        f"# Temperature Demo Transcript",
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
        run_test(client, entry, lines)

        if i < len(PROMPTS):
            wait_for_keypress(f"Press ENTER to reveal Test {i + 1}: {PROMPTS[i]['label']}")

    return "\n".join(lines)


def main() -> None:
    if not os.environ.get("ANTHROPIC_API_KEY"):
        print("ANTHROPIC_API_KEY not set. Copy .env.example to .env and add your key.")
        raise SystemExit(1)

    transcript = run_demo()

    output_dir = Path(__file__).parent / "transcripts"
    output_dir.mkdir(exist_ok=True)
    output_path = output_dir / f"transcript-{datetime.now():%Y-%m-%d-%H%M%S}.md"
    output_path.write_text(transcript)
    print(f"\n\nTranscript saved: {output_path}")


if __name__ == "__main__":
    main()

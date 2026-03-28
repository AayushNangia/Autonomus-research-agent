"""Run the agent on two topics and write sample_outputs (needs OPENAI_API_KEY or Anthropic in .env)."""

from pathlib import Path

from dotenv import load_dotenv

load_dotenv()

from src.research_agent import extract_report, run_research  # noqa: E402

SAMPLES = [
    ("Impact of AI in Healthcare", "sample_01_impact_of_ai_in_healthcare.md"),
    (
        "Renewable energy and the future of power grids",
        "sample_02_renewable_energy_and_grid_transition.md",
    ),
]


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    out_dir = root / "sample_outputs"
    out_dir.mkdir(exist_ok=True)
    for topic, name in SAMPLES:
        result = run_research(topic)
        text = extract_report(result)
        path = out_dir / name
        path.write_text(text, encoding="utf-8")
        print(f"Wrote {path}")


if __name__ == "__main__":
    main()

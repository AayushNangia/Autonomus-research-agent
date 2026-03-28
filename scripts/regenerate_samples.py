"""Run the agent on two topics and write sample_outputs (needs OPENAI_API_KEY or Anthropic in .env)."""

from __future__ import annotations

import sys
from pathlib import Path

_ROOT = Path(__file__).resolve().parents[1]
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

from dotenv import load_dotenv

load_dotenv(_ROOT / ".env")

from src.research_agent import extract_report, run_research  # noqa: E402

SAMPLES = [
    ("Impact of AI in Healthcare", "sample_01_impact_of_ai_in_healthcare.md"),
    (
        "Renewable energy and the future of power grids",
        "sample_02_renewable_energy_and_grid_transition.md",
    ),
]


def main() -> None:
    out_dir = _ROOT / "sample_outputs"
    out_dir.mkdir(exist_ok=True)
    for topic, name in SAMPLES:
        result = run_research(topic)
        text = extract_report(result)
        path = out_dir / name
        path.write_text(text, encoding="utf-8")
        print(f"Wrote {path}")


if __name__ == "__main__":
    main()

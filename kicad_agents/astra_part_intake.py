"""Launch an interactive Astra session for the ranked catalogue queue."""
import argparse
from pathlib import Path
import shutil
import subprocess


ROOT = Path(__file__).resolve().parents[1]


def positive(value):
    number = int(value)
    if number < 1:
        raise ValueError("Expected a positive integer")
    return number


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    counts = parser.add_mutually_exclusive_group()
    counts.add_argument("--count", type=positive, default=1)
    counts.add_argument("--ask-count", action="store_true")
    parser.add_argument("--start-rank", type=positive)
    parser.add_argument("--show-prompt", action="store_true")
    args = parser.parse_args()
    count = args.count
    if args.ask_count:
        try:
            count = positive(input("How many queue entries should Astra review? "))
        except (EOFError, ValueError):
            parser.error("Enter a positive whole number.")
    start = (f"Start at rank {args.start_rank}." if args.start_rank else
             "Start at the earliest rank without a matching definition. Check existing IDs first.")
    prompt = (f"Read kicad_agents/ASTRA_PART_INTAKE.md. Work through up to {count} entries in "
              f"queue/recommended_parts_ranked.md in rank order. {start} "
              "Add or enrich parts and verify each result. Report the last rank reviewed and the next rank.")
    if args.show_prompt:
        print(prompt)
        return 0
    cli = shutil.which("codex")
    if not cli:
        parser.exit(1, "The Codex CLI is required to launch the Astra intake session.\n")
    return subprocess.call([cli, "--model", "gpt-6.2-astra", "-c", 'model_provider="openai"',
                            "--search", "-c", "sandbox_workspace_write.network_access=true",
                            "-c", "mcp_servers.search_tool_robo.enabled=false",
                            "-c", "mcp_servers.kicad_tool_robo.enabled=false", prompt], cwd=ROOT)


if __name__ == "__main__":
    raise SystemExit(main())

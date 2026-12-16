"""Generate the launcher and agent command help from the pinned releases.

Run it with Python 3.12 in an environment that has exactly the versions in
`cli-reference/requirements.txt` installed:

    uv venv --python 3.12 /tmp/cli-ref
    uv pip install --python /tmp/cli-ref/bin/python -r cli-reference/requirements.txt
    /tmp/cli-ref/bin/python scripts/generate_cli_reference.py

It writes, from each program's own parser:

- `docs/reference/cli-help.md`: usage, descriptions, and options for `openadapt` and
  `openadapt agent` command.
- `tests/fixtures/agent_cli.json` and `tests/fixtures/kernel_cli.json`: long
  options for checking the commands in the agent and standalone kernel guides.

Flow's commands come from `scripts/flow_cli_reference.py` instead. The Flow
pin here only has to match its `FLOW_VERSION`, since the agent runs on Flow.

The CI job `cli-reference` reruns it and fails when the committed files
differ, so the reference can't drift from the pinned releases.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from importlib import metadata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REQUIREMENTS = ROOT / "cli-reference" / "requirements.txt"
PAGE = ROOT / "docs" / "reference" / "cli-help.md"
FIXTURES = ROOT / "tests" / "fixtures"
WIDTH = "100"
# Research commands the launcher still carries. The docs cover the product
# path only, so their help stays out of the reference.
LAUNCHER_RESEARCH = {"capture", "eval", "serve", "train"}


def pinned_versions(path: Path = REQUIREMENTS) -> dict[str, tuple[str, bool]]:
    """Return {distribution: (version, is_release)} from the requirements.

    A line is either `name==version`, a published release, or
    `name @ git+URL@SHA#subdirectory=DIR  # release VERSION`, a source build
    of a release that isn't published yet. VERSION is what the docs call it.
    """
    pins: dict[str, tuple[str, bool]] = {}
    for raw in path.read_text(encoding="utf-8").splitlines():
        if " @ " in raw:
            name = raw.split(" @ ", 1)[0].strip()
            requirement, sep, version = raw.partition("  # release ")
            if not sep or not version.strip():
                raise SystemExit(f"{path}: a source pin needs '  # release VERSION': {raw!r}")
            pins[name] = (version.strip(), False)
            continue
        line = raw.split("#", 1)[0].strip()
        if not line:
            continue
        name, sep, version = line.partition("==")
        if not sep:
            raise SystemExit(f"{path}: pin every package with == or a source URL: {raw!r}")
        pins[name.strip()] = (version.strip(), True)
    return pins


def _check_installed(pins: dict[str, tuple[str, bool]]) -> None:
    wrong = []
    for name, (version, is_release) in pins.items():
        if not is_release:
            continue
        try:
            installed = metadata.version(name)
        except metadata.PackageNotFoundError:
            installed = None
        if installed != version:
            wrong.append(f"{name}: pinned {version}, installed {installed}")
    if wrong:
        raise SystemExit("Install the pinned versions first:\n  " + "\n  ".join(wrong))
    if sys.version_info[:2] != (3, 12):
        raise SystemExit("Run with Python 3.12; help formatting differs between versions")


def _walk_argparse(parser: argparse.ArgumentParser, path: list[str], out: list):
    """Append (path, help text, long options) for the parser and its subcommands."""
    options = sorted(
        option
        for action in parser._actions
        for option in action.option_strings
        if option.startswith("--")
    )
    out.append((path, parser.format_help(), options))
    for action in parser._actions:
        if isinstance(action, argparse._SubParsersAction):
            for name, sub in action.choices.items():
                _walk_argparse(sub, path + [name], out)


def _walk_click(command, path: list[str], out: list) -> None:
    import click

    # Click forwards wrap arguments verbatim, including --help, to Flow.
    if path == ["openadapt", "wrap"]:
        from openadapt_flow.wrap.cli import build_parser

        _walk_argparse(build_parser(), path, out)
        return

    with click.Context(command, info_name=" ".join(path)) as ctx:
        out.append((path, command.get_help(ctx) + "\n", []))
    if isinstance(command, click.Group):
        for name in sorted(command.commands):
            sub = command.commands[name]
            if sub.hidden or (path == ["openadapt"] and name in LAUNCHER_RESEARCH):
                continue
            _walk_click(sub, path + [name], out)


def collect() -> dict[str, list]:
    os.environ["COLUMNS"] = WIDTH
    from openadapt.cli import main as launcher
    from openadapt_agent.cli import build_parser as agent_parser

    programs: dict[str, list] = {"openadapt": [], "openadapt-agent": []}
    _walk_click(launcher, ["openadapt"], programs["openadapt"])
    _walk_argparse(agent_parser(), ["openadapt-agent"], programs["openadapt-agent"])
    return programs


# Keep the pinned parsers' usage, command lists and options. Summarize
# long introductions without depending on a particular line wrap in Click.
LAUNCHER_SUMMARIES = {
    ("openadapt",): """Run an agent under OpenAdapt, check a save or verify a signed receipt.

  Start locally with synthetic data:
      uvx --python 3.12 openadapt@latest quickstart""",
    ("openadapt", "kernel"): """Run the optional kernel. The launcher extra selects an older version.
  For browser drafts, follow the standalone kernel guide.""",
    ("openadapt", "quickstart"): """Run the sample clinic task locally. OpenAdapt reopens the record to
  check the note. After a restart it skips the saved note and finishes
  the batch. The program makes no model calls.""",
    ("openadapt", "test"): "Run local test scenarios and compare results with a stored baseline.",
    ("openadapt", "receipt"): """Use verify to check a receipt and identify the signer. Use view to
  open an offline report. After confirmation, publish uploads a public
  summary. Use unpublish to take it down.""",
}


# Preserve the released option text and flag discrepancies next to it.
USAGE_NOTES = {
    ("openadapt", "quickstart"): (
        "Allow [about four minutes after installation](../tutorials/quickstart.md#run-it). "
        "The estimate in the released help was shorter than our measured runs."
    ),
    ("openadapt", "wrap"): (
        "**Skip `--upload` with Flow 4.2.0.** Despite the help text below, "
        "replay produces an [unsigned local report](../how-to/wrap.md#4-change-one-input-and-check-the-report). "
        "Cloud rejects that format and the exit code ignores upload failures."
    ),
}


def render_page(pins: dict[str, tuple[str, bool]], programs: dict[str, list]) -> str:
    versions = ", ".join(
        f"{name} {version}"
        for name, (version, _) in pins.items()
        if name in {"openadapt", "openadapt-agent", "openadapt-flow"}
    )
    lines = [
        "---",
        "description: >-",
        "  Usage, commands and options from the released launcher and agent parsers.",
        "---",
        "",
        "# Launcher and agent command help",
        "",
        "<!-- Generated by scripts/generate_cli_reference.py. Don't edit by hand. -->",
        "",
        f"Generated from {versions}. Command summaries are edited for clarity.",
        "Use `--help` for the original text. See [Commands](cli.md) for examples",
        "and [All Flow commands](flow-commands.md) for the engine options.",
        "",
        "`openadapt agent ...` runs `openadapt-agent ...`. The help uses the",
        "second name.",
        "",
    ]
    titles = {
        "openadapt": "openadapt",
        "openadapt-agent": "openadapt agent",
    }
    for program, entries in programs.items():
        lines += [f"## {titles[program]}", ""]
        for path, text, _ in entries:
            if summary := LAUNCHER_SUMMARIES.get(tuple(path)):
                usage, description = text.split("\n\n", 1)
                options = description.split("\nOptions:", 1)[1]
                text = f"{usage}\n\n  {summary}\n\nOptions:{options}"
            lines += [f"### `{' '.join(path)}`", ""]
            if note := USAGE_NOTES.get(tuple(path)):
                lines += [note, ""]
            lines += ["```text", text.rstrip("\n"), "```", ""]
    return "\n".join(lines).rstrip("\n") + "\n"


def fixture(program: str, version: str, entries: list) -> str:
    root, *_ = entries
    commands = {
        " ".join(path[1:]): options for path, _, options in entries[1:]
    }
    data = {
        "program": program,
        "version": version,
        "source": f"argparse parser of {program} {version}, long options only. "
        "Generated by scripts/generate_cli_reference.py.",
        "global_options": root[2],
        "commands": dict(sorted(commands.items())),
    }
    return json.dumps(data, indent=2, sort_keys=False) + "\n"


def write_references(pins: dict[str, tuple[str, bool]]) -> None:
    from openadapt_kernel.cli import build_parser as kernel_parser

    programs = collect()
    PAGE.write_text(render_page(pins, programs), encoding="utf-8")
    kernel = []
    _walk_argparse(kernel_parser(), ["openadapt-kernel"], kernel)
    for program, entries in (("openadapt-agent", programs["openadapt-agent"]), ("openadapt-kernel", kernel)):
        path = FIXTURES / f"{program.removeprefix('openadapt-')}_cli.json"
        path.write_text(fixture(program, pins[program][0], entries), encoding="utf-8")


def main() -> int:
    pins = pinned_versions()
    _check_installed(pins)
    write_references(pins)
    print(f"Wrote {PAGE.relative_to(ROOT)} and the agent and kernel CLI fixtures")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

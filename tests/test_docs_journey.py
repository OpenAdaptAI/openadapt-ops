"""Regressions in the released starter, diagrams, buyer links and reviewer workflow."""

import ast
import json
import re
from pathlib import Path

from scripts.check_docs_links import check

DOCS = Path(__file__).resolve().parents[1] / "docs"


def test_starter_files_and_clinic_agree():
    guide = (DOCS / "how-to/wrap.md").read_text()
    example = DOCS / "assets/wrap-example"
    for name in ("agent.py", "sample_app.py", "task.json"):
        assert f'--8<-- "docs/assets/wrap-example/{name}"' in guide
        assert f"(../assets/wrap-example/{name})" in guide
        if name.endswith(".py"):
            ast.parse((example / name).read_text())
    task = json.loads((example / "task.json").read_text())
    assert task["schema"] == "openadapt.wrap-task/v1"
    assert task["url"].startswith(task["verifier"]["base_url"] + "/")
    assert task["verifier"]["kind"] == "rest"
    assert task["parameters"] == ["note"] and "{note}" in task["instruction"]
    assert task["canary_params"][0]["note"] in guide
    # MockMed needs a key to qualify, and a clean fixture before each reuse.
    assert "idempotency=demo" in task["url"]
    assert "db.reset()" in (example / "sample_app.py").read_text()
    assert guide.count("`reset`") >= 2
    agent = (example / "agent.py").read_text()
    for key in ("OPENADAPT_TASK", "OPENADAPT_MCP_URL", "OPENADAPT_MCP_TOKEN"):
        assert key in guide and key in agent


def test_decisions_and_pricing_are_explicit():
    for file in ("cloud/index.md", "cloud/hosted-runs.md", "security/engagements.md", "security/procurement-faq.md"):
        assert (
            "A hosted run counts toward your allowance when it reaches a recorded result, "
            "including a stop for review. Failed runs and requests refused before execution do not count."
        ) in (DOCS / file).read_text()
    buyer = (DOCS / "security/engagements.md").read_text()
    for term in ("(https://openadapt.ai/book)", "$0.05/run", "$0.04/run", "$79/month", "$499/month", "$5,000", "$10,000", "$2,000-$4,000/month"):
        assert term in buyer
    # Until the companion site ships these terms, keep plan comparisons local.
    for page in [*DOCS.rglob("*.md"), DOCS / "llms.txt"]:
        assert not re.search(r"https://openadapt[.]ai/(pricing|book#)", page.read_text()), page
    queue = (DOCS / "cloud/prepare-queue.md").read_text()
    for label in ("Queue", "Trust", "Patient DOB", "Approve sample", "Approve action", "Receipts", "Verify",
                  "Digest matches (unsigned)", "Signature verified", "Assignment to Provider"):
        assert f"**{label}**" in queue
    assert "**Inbox**" not in queue and "**Trust and Progress**" not in queue


def test_all_diagram_nodes_provide_details():
    seen = 0
    for page in DOCS.rglob("*.md"):
        for line in page.read_text().splitlines():
            if 'class="oa-svg-node"' not in line and 'class="oa-stage"' not in line:
                continue
            seen += 1
            for attr in ("data-command", "data-input", "data-outcome"):
                assert attr + '="' in line, (page, line)
            assert 'data-guide="' in line or 'href="' in line
    assert seen >= 50
    home = (DOCS / "index.md").read_text()
    verification = (DOCS / "explanation/verification.md").read_text()
    assert "explanation/verification.md#example-of-saving-a-triage-note" in home
    for case in ("correct", "wrong", "uncertain"):
        assert f'data-case="{case}"' in verification
    assert 'data-command="openadapt flow run"' not in verification


def test_link_checker_checks_native_and_interactive_links(tmp_path):
    root = tmp_path / "index.html"
    root.write_text('<a href="guide/#old"></a><g data-guide="guide/#new"></g><img src="sample.png">')
    assert len(check(tmp_path)) == 3
    guide = tmp_path / "guide"
    guide.mkdir()
    (guide / "index.html").write_text('<span id="old"></span><h2 id="new">Guide</h2>')
    (tmp_path / "sample.png").touch()
    assert check(tmp_path) == []


def test_replay_examples_keep_unsigned_reports_local():
    sandbox = (DOCS / "how-to/verify-cloud-sandboxes.md").read_text()
    assert "receipt_outcome" in sandbox and "unsigned" in sandbox
    for page in ("verify-cloud-sandboxes", "wrap", "deploy"):
        guide = (DOCS / f"how-to/{page}.md").read_text()
        for command in re.findall(r"```bash(.*?)```", guide, re.S):
            for forbidden in ("--upload", "OPENADAPT_CLOUD_KEY", "OPENADAPT_API_KEY"):
                assert forbidden not in command, (page, command)
    table = (DOCS / "security/data-handling.md").read_text().splitlines()
    assert any("attach-seal" in row and "authenticated GET" in row for row in table)
    assert any("wrap --upload" in row and "rejects" in row for row in table)


def test_execute_signature_and_undo_are_not_save_confirmations():
    for page in ("reference/receipts.md", "security/execute.md", "cloud/verify-a-receipt.md"):
        text = " ".join((DOCS / page).read_text().split())
        assert "trusted signer" in text and "`outcome: verified`" in text, page
        assert "any terminal Execute outcome" in text, page
        assert re.search(r"`rolled_back_verified` confirms (only the|an) undo", text), page


def test_agents_check_proof_before_interpreting_done():
    for page, outcome in (
        ("how-to/connect-an-agent.md", "| `done` |"),
        ("reference/outcomes.md", "| `done` |"),
        ("agents.txt", "| `done` |"),
    ):
        text = " ".join((DOCS / page).read_text().split())
        start = text.index("Check `proof` first.")
        rule = text[start:text.index(outcome)]
        assert "If it is `simulated`, no application opened" in rule, page
        assert "even when `outcome` is `done`" in rule, page
        assert "only the synthetic clinic" in rule, page
        assert "--sandbox-engine auto" in text, page


def test_sandbox_commands_and_client_config_choose_the_engine():
    guide = (DOCS / "how-to/connect-an-agent.md").read_text()
    for text in (guide, (DOCS / "agents.txt").read_text()):
        assert "serve --sandbox-engine simulated" in text
        assert "'openadapt-agent[tutorial]==2.3.0' openadapt-agent serve --sandbox-engine flow" in text
    examples = [json.loads(code) for code in re.findall(r"```json(.*?)```", guide, re.S)]
    client = next(item["mcpServers"]["openadapt"] for item in examples if "mcpServers" in item)
    assert client["command"] == "uvx"
    assert "openadapt-agent[tutorial]==2.3.0" in client["args"]
    assert client["args"][-2:] == ["--sandbox-engine", "flow"]

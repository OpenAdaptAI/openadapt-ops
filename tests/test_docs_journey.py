"""Regressions in the released starter, diagrams, buyer links and reviewer workflow."""

import ast
import json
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
    for file in ("cloud/index.md", "cloud/hosted-runs.md", "security/engagements.md"):
        assert (
            "A hosted run counts toward your allowance when it reaches a recorded result, "
            "including a stop for review. Failed runs and requests refused before execution do not count."
        ) in (DOCS / file).read_text()
    buyer = (DOCS / "security/engagements.md").read_text()
    for term in ("/book#test", "$0.05/run", "$79/month", "$499/month", "$5,000", "$10,000", "$2,000-$4,000/month"):
        assert term in buyer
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
    for case in ("correct", "wrong", "uncertain"):
        assert f'data-case="{case}"' in home


def test_link_checker_checks_native_and_interactive_links(tmp_path):
    root = tmp_path / "index.html"
    root.write_text('<a href="guide/#old"></a><g data-guide="guide/#new"></g><img src="sample.png">')
    assert len(check(tmp_path)) == 3
    guide = tmp_path / "guide"
    guide.mkdir()
    (guide / "index.html").write_text('<span id="old"></span><h2 id="new">Guide</h2>')
    (tmp_path / "sample.png").touch()
    assert check(tmp_path) == []

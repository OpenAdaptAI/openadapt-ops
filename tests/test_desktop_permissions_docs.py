"""The Desktop install docs must ask for every macOS permission the app needs.

`MACOS_PERMISSIONS` mirrors the rows of the macOS permissions card in
openadapt-desktop `src/screens/Onboarding.tsx` at `desktop-v0.15.0`. Native
recording on macOS refuses to start without Input Monitoring
(`engine/dispatch.py`), so a reader who grants only the first two stalls with
a permission error the page never mentioned.
"""

from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INSTALL = ROOT / "docs/how-to/desktop.md"
TROUBLESHOOTING = ROOT / "docs/how-to/troubleshoot.md"

MACOS_PERMISSIONS = ("Screen Recording", "Accessibility", "Input Monitoring")
NUMBER_WORDS = {"one": 1, "two": 2, "three": 3, "four": 4}


def _flat(path: Path) -> str:
    return " ".join(path.read_text(encoding="utf-8").split())


def _macos_tab(text: str) -> str:
    start = text.index('=== "macOS"')
    end = text.index("=== ", start + 1)
    return text[start:end]


def test_install_page_asks_for_every_macos_permission() -> None:
    tab = _macos_tab(_flat(INSTALL))
    for permission in MACOS_PERMISSIONS:
        assert f"Privacy & Security → {permission}" in tab, permission


def test_install_page_counts_the_permissions_correctly() -> None:
    tab = _macos_tab(_flat(INSTALL))
    counts = re.findall(r"\b(one|two|three|four) permissions\b", tab)
    assert counts, "the macOS tab should say how many permissions it needs"
    assert {NUMBER_WORDS[word] for word in counts} == {len(MACOS_PERMISSIONS)}
    assert "both toggles" not in tab


def test_troubleshooting_names_every_macos_permission() -> None:
    tab = _macos_tab(_flat(TROUBLESHOOTING))
    for permission in MACOS_PERMISSIONS:
        assert f"Privacy & Security → {permission}" in tab, permission


def test_install_page_explains_the_input_monitoring_error() -> None:
    text = _flat(INSTALL)
    assert "Input Monitoring permission is required" in text


def test_install_page_matches_the_native_release_assets() -> None:
    download = _flat(INSTALL).split("## 2.")[0]
    for marker in ("openadapt-desktop-v0.35.6", "arm64", "x86_64", ".dmg", ".msi",
                   ".exe", ".AppImage", ".deb", "SHA256SUMS", "Ad hoc signature",
                   "No publisher signature", "GitHub attestation"):
        assert marker in download
    assert "pre-release" not in download
    assert "complete" not in download


def test_install_page_points_at_the_permissions_section() -> None:
    text = _flat(INSTALL)
    assert "step 3" not in text

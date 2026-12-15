from __future__ import annotations

import hashlib
import json
import re
import xml.etree.ElementTree as ET
from pathlib import Path


REPO = Path(__file__).parents[1]
CSS = (REPO / "docs/stylesheets/brand.css").read_text(encoding="utf-8")
MKDOCS = (REPO / "mkdocs.yml").read_text(encoding="utf-8")
LOGO = (REPO / "docs/assets/logo.svg").read_text(encoding="utf-8")
THEME = (REPO / "docs/stylesheets/semantic-theme.css").read_text(encoding="utf-8")
VENDOR = json.loads(
    (REPO / "docs/stylesheets/vendor/semantic-theme/semantic-theme.json").read_text()
)["themes"]


def _luminance(hex_color: str) -> float:
    channels = [int(hex_color[index : index + 2], 16) / 255 for index in (1, 3, 5)]
    linear = [
        channel / 12.92
        if channel <= 0.04045
        else ((channel + 0.055) / 1.055) ** 2.4
        for channel in channels
    ]
    return 0.2126 * linear[0] + 0.7152 * linear[1] + 0.0722 * linear[2]


def _contrast(foreground: str, background: str) -> float:
    lighter, darker = sorted(
        (_luminance(foreground), _luminance(background)), reverse=True
    )
    return (lighter + 0.05) / (darker + 0.05)


def test_prose_links_are_visible_without_flattening_material_hierarchy() -> None:
    assert re.search(
        r"\.md-typeset :where\(p, li, dd, blockquote, figcaption, td\) "
        r"a:not\(\.md-button\):not\(\.headerlink\)",
        CSS,
    )
    assert "text-decoration-line: underline" in CSS
    assert ".md-typeset .grid.cards a" in CSS
    assert "text-decoration-line: none" in CSS
    assert ":visited" in CSS


def test_focus_and_reduced_motion_apply_beyond_document_content() -> None:
    assert re.search(r":focus-visible\s*\{[^}]*outline: 3px solid", CSS, re.DOTALL)
    assert "@media (prefers-reduced-motion: reduce)" in CSS
    assert "scroll-behavior: auto !important" in CSS
    assert "transition-duration: 0.01ms !important" in CSS


def test_site_v3_palette_and_contrast() -> None:
    for scheme, base, canvas, link in [
        ("slate", "dark", "#05080d", "#79adff"),
        ("default", "light", "#f7f9fc", "#1f4fbf"),
    ]:
        colors = VENDOR[base].copy()
        # Apply local scheme overrides, followed by shared aliases.
        for selector in (f'[data-md-color-scheme="{scheme}"]', "[data-md-color-scheme]"):
            block = THEME.split(selector + " {", 1)[1].split("}", 1)[0]
            colors.update(re.findall(r"(--oa-[\w-]+): ([^;]+);", block))

        def role(name: str) -> str:
            value = colors[f"--oa-{name}"]
            while value.startswith("var("):
                value = colors[value[4:-1]]
            return value

        assert role("canvas") == canvas
        assert role("link") == link
        for surface in ["canvas", "surface", "surface-raised", "surface-sunken"]:
            for text in ["text", "text-muted", "link", "link-hover", "verified-strong",
                         "stopped-strong", "reconcile"]:
                assert _contrast(role(text), role(surface)) >= 4.5, (scheme, text, surface)
        for state in ["action", "action-hover"]:
            assert _contrast(role("on-action"), role(state)) >= 4.5
        if scheme == "slate":
            assert role("surface-raised") == "#0b111d"
            assert role("verified") == "#3ad69f"
            assert role("stopped") == "#f5b640"


def test_header_uses_local_fonts_and_defaults_to_dark() -> None:
    assert "font: false" in MKDOCS and "generator: false" in MKDOCS
    assert "OpenAdapt.AI and MLDSAI Inc." in MKDOCS
    for host in ["openadapt.ai", "app.openadapt.ai", "blog.openadapt.ai"]:
        assert f"↗: https://{host}" in MKDOCS
    assert MKDOCS.index("scheme: slate") < MKDOCS.index("scheme: default")
    assert "prefers-color-scheme" not in MKDOCS
    assert '--oa-font-mono: "JetBrains Mono", ui-monospace' in THEME
    assert "--oa-display-font: var(--oa-font-display)" in THEME
    assert "--oa-body-font: var(--oa-font-body)" in THEME
    assert ".md-grid" in CSS and "max-width: 72rem" in CSS


def test_logo_keeps_both_apex_gate_paths_in_each_scheme() -> None:
    logo = ET.fromstring(LOGO)
    favicon = ET.parse(REPO / "docs/assets/favicon.svg")
    assert logo.attrib["viewBox"] == "0 0 40 40"
    paths = logo.findall("{*}path")
    assert len(paths) == 2
    assert [p.attrib["d"] for p in paths] == [
        p.attrib["d"] for p in favicon.findall("{*}path")
    ]
    assert "var(--oa-link," in paths[0].attrib["fill"]
    assert "var(--oa-pointer," in paths[1].attrib["fill"]
    assert "--oa-pointer: var(--oa-verified)" in THEME
    assert "--oa-pointer: var(--oa-text)" in THEME
    assert "filter: brightness" not in CSS
    assert re.search(r"\.md-typeset \.md-button\s*\{[^}]*border-radius: 9999px", CSS)


def test_local_jetbrains_mono_font_and_license() -> None:
    fonts = REPO / "docs/stylesheets/vendor/jetbrains-mono"
    assert "vendor/jetbrains-mono/JetBrainsMono-Variable.woff2" in THEME
    for filename, digest in {
        "JetBrainsMono-Variable.woff2": "18be452724bfdc236c074ca94a249a7f41a86752c7d04ab258ce9ed5651f6a7e",
        "OFL.txt": "403581b69dac5cff4079205e01c6b467e56af449ecbd7247693ddb1baafa005b",
    }.items():
        assert hashlib.sha256((fonts / filename).read_bytes()).hexdigest() == digest

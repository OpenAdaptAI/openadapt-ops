"""Check internal links, asset references and fragments in a strict MkDocs build."""

from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit

SITE = Path(__file__).resolve().parents[1] / "site"
ROOT = "https://docs.openadapt.ai/"


class Page(HTMLParser):
    def __init__(self, source: Path):
        super().__init__()
        self.ids = set()
        self.links = set()
        self.feed(source.read_text(encoding="utf-8"))
        self.close()

    def handle_starttag(self, tag, attrs):
        for name, value in attrs:
            if not value:
                continue
            if name == "id" or (tag == "a" and name == "name"):
                self.ids.add(value)
            if name in ("href", "src", "data-guide") and tag != "base":
                self.links.add(value)


def check(site: Path) -> list[str]:
    pages = {p.relative_to(site).as_posix(): Page(p) for p in site.rglob("*.html")}
    if "index.html" not in pages:
        return ["Build the site with mkdocs build --strict first."]
    errors = []
    count = 0
    for path, page in pages.items():
        for url in sorted(page.links):
            dest = urlsplit(urljoin(ROOT + path, url))
            if dest.netloc != "docs.openadapt.ai" or dest.scheme not in ("http", "https"):
                continue
            count += 1
            target = unquote(dest.path).lstrip("/")
            if (site / target).is_dir():
                target = (Path(target) / "index.html").as_posix()
            if not (site / target).is_file():
                errors.append(f"{path} -> {url} (missing file)")
            elif target in pages and dest.fragment and unquote(dest.fragment) not in pages[target].ids:
                errors.append(f"{path} -> {url} (missing anchor)")
    print(f"Checked {count} internal references on {len(pages)} HTML pages.")
    return errors


if __name__ == "__main__":
    problems = check(SITE)
    for problem in problems:
        print(problem)
    raise SystemExit(bool(problems))

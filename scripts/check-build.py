"""Check local Astro output without fetching URLs or printing private values."""
from html.parser import HTMLParser
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import unquote, urljoin, urlsplit


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.ids = set()
        self.links = []
        self.feed(path.read_text())
        self.close()

    def handle_starttag(self, tag, attrs):
        for name, value in attrs:
            if not value:
                continue
            if name == "id":
                self.ids.add(value)
            if name == "href" and tag == "a":
                self.links.append(value)


def check(root):
    pages = {path: Page(path) for path in root.rglob("*.html")}
    if root / "index.html" not in pages:
        sys.exit("Missing homepage. Run npm run build first.")
    errors = set()
    for path, page in pages.items():
        source = path.relative_to(root)
        for link in page.links:
            url = urlsplit(urljoin("/" + source.as_posix(), link))
            if url.scheme or url.netloc:
                continue
            target = (root / unquote(url.path).lstrip("/")).resolve()
            if not target.is_relative_to(root):
                errors.add(f"{source} links outside the site")
                continue
            if target.is_dir():
                target /= "index.html"
            if not target.is_file():
                errors.add(f"{source} links to missing file {target.relative_to(root)}")
            elif url.fragment and target in pages and unquote(url.fragment) not in pages[target].ids:
                errors.add(f"{source} links to missing section {url.path}#{url.fragment}")

    # Detect formatted North American numbers and explicit telephone links.
    phone = re.compile(
        r"tel:|^TEL[;:]|(?<!\w)(?:\+?1[ .-]?)?\(?[2-9]\d{2}\)?[ .-]?[2-9]\d{2}[ .-]?\d{4}(?!\w)",
        re.I | re.M,
    )
    for path in root.rglob("*"):
        if path.suffix.lower() == ".pdf":
            text = subprocess.check_output(["pdftotext", str(path), "-"], text=True)
        elif path.suffix.lower() in {".html", ".vcf", ".txt", ".json", ".webmanifest", ".svg"}:
            text = path.read_text()
        else:
            continue
        if phone.search(text):
            errors.add(f"Review possible phone number in {path.relative_to(root)}")
    if errors:
        sys.exit("\n".join(sorted(errors)))
    print(f"Checked {len(pages)} pages. Local links, section targets and phone checks passed.")


if __name__ == "__main__":
    check(Path(sys.argv[1] if len(sys.argv) > 1 else "dist").resolve())

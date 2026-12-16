"""Check the profile README's local links and repository-owned images."""

from html.parser import HTMLParser
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]
errors = []
links = []
images = set()


class ProfileHTML(HTMLParser):
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "a" and attrs.get("href"):
            links.append(attrs["href"])
        if tag == "img":
            if not attrs.get("alt", "").strip():
                errors.append("README image needs descriptive alt text")
            if not attrs.get("src"):
                errors.append("README image needs a source")
            else:
                images.add(attrs["src"])
        if tag == "source" and attrs.get("srcset"):
            images.update(
                item.strip().split()[0]
                for item in attrs["srcset"].split(",") if item.strip()
            )


def local_file(reference):
    url = urlsplit(reference)
    if url.scheme or url.netloc or not url.path:
        return None
    path = (ROOT / unquote(url.path)).resolve()
    if not path.is_relative_to(ROOT) or not path.is_file():
        errors.append(f"Missing or out-of-repository file: {reference}")
        return None
    return path


readme = (ROOT / "README.md").read_text()
ProfileHTML().feed(readme)
for match in re.finditer(r"(!?)\[([^\]]*)\]\(([^\s)]+)\)", readme):
    if match[1]:
        images.add(match[3])
        if not match[2].strip():
            errors.append("README image needs descriptive alt text")
    else:
        links.append(match[3])
for reference in sorted(set(links)):
    local_file(reference)
for reference in sorted(images):
    path = local_file(reference)
    if path is None:
        if urlsplit(reference).scheme or urlsplit(reference).netloc:
            errors.append(f"Profile images must be repository-owned: {reference}")
if errors:
    for error in errors:
        print(f"FAIL {error}", file=sys.stderr)
    sys.exit(1)
print(
    f"Profile check passed: {len(set(links))} links and {len(images)} images "
    "(external links not fetched)."
)

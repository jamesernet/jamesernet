"""Check the profile README's local links and self-contained image assets."""

from html.parser import HTMLParser
import json
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit
import xml.etree.ElementTree as ET


ROOT = Path(__file__).resolve().parents[1]
SVG = "{http://www.w3.org/2000/svg}"
errors = []
links = []
images = set()
themes = set()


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
            themes.add(attrs.get("media"))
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


def check_svg(path):
    if path.stat().st_size > 64 * 1024:
        errors.append(f"{path.name}: exceeds the 64 KiB asset limit")
    try:
        tree = ET.parse(path).getroot()
    except ET.ParseError as exc:
        errors.append(f"{path.name}: invalid SVG: {exc}")
        return
    if tree.tag != SVG + "svg":
        errors.append(f"{path.name}: expected an SVG root")
    for tag in ("title", "desc"):
        if not tree.findtext(SVG + tag, "").strip():
            errors.append(f"{path.name}: needs an accessible {tag}")
    try:
        metadata = json.loads(tree.findtext(SVG + "metadata", ""))
        required = ("status", "as_of", "baseline", "author", "sources")
        if not isinstance(metadata, dict) or any(not metadata.get(key) for key in required):
            errors.append(f"{path.name}: incomplete provenance metadata")
    except json.JSONDecodeError:
        errors.append(f"{path.name}: needs JSON provenance metadata")
    for element in tree.iter():
        tag = element.tag.removeprefix(SVG)
        if tag in {
            "script", "style", "foreignObject", "image", "use",
            "animate", "animateMotion", "animateTransform", "set",
        }:
            errors.append(f"{path.name}: unsupported self-contained SVG element: {tag}")
        for attribute, value in element.attrib.items():
            if attribute.rsplit("}", 1)[-1] in {"href", "src"} or "url(" in value:
                errors.append(f"{path.name}: fetched or indirect SVG resource")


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
if not images:
    errors.append("README needs its workflow graphic")
if not {"(prefers-color-scheme: light)", "(prefers-color-scheme: dark)"} <= themes:
    errors.append("Workflow graphic needs light and dark theme sources")
for reference in sorted(images):
    path = local_file(reference)
    if path is None:
        if urlsplit(reference).scheme or urlsplit(reference).netloc:
            errors.append(f"Profile images must be repository-owned: {reference}")
    elif path.suffix.lower() != ".svg":
        errors.append(f"Profile graphic must use editable SVG: {reference}")
    else:
        check_svg(path)
if errors:
    for error in errors:
        print(f"FAIL {error}", file=sys.stderr)
    sys.exit(1)
print(
    f"Profile check passed: {len(set(links))} links and {len(images)} SVG assets "
    "(external links not fetched)."
)

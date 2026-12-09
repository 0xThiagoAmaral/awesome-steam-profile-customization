"""Validate catalog entries and optionally report public URL reachability."""
import argparse
import concurrent.futures
import os
import re
import sys
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlsplit
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
ENTRY = re.compile(r"^- \[([^\]]+)\]\((https://[^\s)]+)\) - (.+\.)$")
REQUIRED = ("assets/banner.svg", "contributing.md", "legacy.md",
            "docs/review-queue.md", "docs/maintenance.md")
def validate():
    text = (ROOT / "readme.md").read_text(encoding="utf-8")
    errors, links, seen = [], [], set()
    for path in REQUIRED:
        if not (ROOT / path).is_file():
            errors.append(f"Missing file: {path}")
    for line in text.splitlines():
        if not line.startswith("- [") or "(https://" not in line:
            continue
        match = ENTRY.fullmatch(line)
        if not match:
            errors.append(f"Invalid entry: {line}")
            continue
        name, url, _ = match.groups()
        parsed = urlsplit(url)
        key = (parsed.netloc.lower(), parsed.path.rstrip("/"), parsed.query)
        if key in seen:
            errors.append(f"Duplicate URL: {url}")
        seen.add(key)
        links.append((name, url))
    if not links:
        errors.append("No catalog resources found")
    headings = {re.sub(r"[^\w\- ]", "", h.lower()).replace(" ", "-")
                for h in re.findall(r"^## (.+)$", text, re.M)}
    for anchor in re.findall(r"\]\(#([^\s)]+)\)", text):
        if anchor not in headings:
            errors.append(f"Unknown heading anchor: {anchor}")
    return errors, links

def probe(item):
    name, url = item
    try:
        request = Request(url, headers={"User-Agent": "AwesomeSteamProfileCatalog/1.0"})
        with urlopen(request, timeout=15) as response:
            return name, url, str(response.status), "reachable"
    except HTTPError as exc:
        return name, url, str(exc.code), "review (HTTP error or bot restriction)"
    except (URLError, TimeoutError, OSError, ValueError) as exc:
        return name, url, type(exc).__name__, "review (network or URL error)"

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--network", action="store_true")
    args = parser.parse_args()
    errors, links = validate()
    print(f"Catalog: {len(links)} resource links")
    if errors:
        print("\n".join(errors))
        return 1
    if args.network:
        with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
            rows = list(pool.map(probe, links))
        summary = ["## Resource reachability", "",
                   "HTTP access is not a functionality or security test.", "",
                   "| Resource | Result | Interpretation |", "| --- | --- | --- |"]
        for name, url, status, note in rows:
            summary.append(f"| {name.replace('|', '/')} | {status} | {note} |")
        report = "\n".join(summary) + "\n"
        print(report)
        if os.environ.get("GITHUB_STEP_SUMMARY"):
            with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as handle:
                handle.write(report)
    return 0

if __name__ == "__main__":
    sys.exit(main())

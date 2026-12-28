#!/usr/bin/env python3
"""Check the handbook: citations, links, dates and length. Needs only Python 3.9+.

    python tools/check.py            check everything that can be checked offline
    python tools/check.py --fix      also rewrite the link lists at the end of each page
    python tools/check.py --links    also open every web address (needs curl)

Exits with 1 when something is broken. Warnings don't count as broken.
"""
from __future__ import annotations

import argparse
import datetime as dt
import re
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCES = ROOT / "reference" / "sources.md"
DEADLINES = ROOT / "reference" / "deadlines.md"

LIST_START = "<!-- links: written by tools/check.py --fix -->"
MAX_CHARS = 32_000        # about 8,000 tokens, so that a page can be loaded on its own
SOURCE_AGE_DAYS = 180
DEADLINE_NOTICE_DAYS = 120
# These sites refuse automated requests. Open them by hand.
NO_ROBOTS = ("w3.org", "doi.org", "dl.acm.org")

ROW = re.compile(r"^\| ([a-z0-9][a-z0-9-]*) \| \[([^\]]+)\]\((\S+)\) \| (\w+) \| (\d{4}-\d{2}-\d{2}) \|$")
CITE = re.compile(r"(?<![\]!\\])\[([a-z0-9][a-z0-9-]+)\](?![(\[])(?!: ?https?://)")
CLUMSY = re.compile(r"\[([a-z0-9][a-z0-9-]+), [^\]]*\]")
LINK = re.compile(r"(?<!!)\[[^\]]+\]\(([^)\s]+)\)")
KINDS = {"rule", "guideline", "standard", "study", "expert", "industry", "docs"}


def pages() -> list[Path]:
    return sorted(p for p in ROOT.rglob("*.md") if ".git" not in p.parts)


def name(path: Path) -> str:
    return path.relative_to(ROOT).as_posix()


def split_list(text: str) -> tuple[str, str]:
    """Return the page and the link list at its end."""
    body, _, links = text.partition(LIST_START)
    return body.rstrip() + "\n", links.strip()


def without_code(text: str) -> str:
    text = re.sub(r"^```.*?^```", "", text, flags=re.S | re.M)
    return re.sub(r"`[^`\n]*`", "", text)


def read_sources(errors: list[str]) -> dict[str, dict]:
    found: dict[str, dict] = {}
    for number, line in enumerate(SOURCES.read_text(encoding="utf-8").splitlines(), 1):
        if not line.startswith("| ") or line.startswith(("| Name ", "|--")):
            continue
        row = ROW.match(line)
        if not row:
            errors.append(f"reference/sources.md:{number}: can't read this row")
            continue
        key, title, url, kind, checked = row.groups()
        if key in found:
            errors.append(f"reference/sources.md:{number}: {key} is listed twice")
        if kind not in KINDS:
            errors.append(f"reference/sources.md:{number}: unknown kind {kind}")
        found[key] = {"title": title, "url": url, "checked": dt.date.fromisoformat(checked)}
    return found


def anchors(path: Path) -> set[str]:
    """Heading anchors the way GitHub writes them."""
    result: set[str] = set()
    for heading in re.findall(r"^#{1,6} (.+)$", without_code(path.read_text(encoding="utf-8")), re.M):
        slug = re.sub(r"[^\w\- ]", "", heading.strip().lower()).replace(" ", "-")
        unique, n = slug, 0
        while unique in result:
            n += 1
            unique = f"{slug}-{n}"
        result.add(unique)
    return result


def check_pages(sources: dict[str, dict], fix: bool, errors: list[str], warnings: list[str]) -> set[str]:
    used_anywhere: set[str] = set()
    for page in pages():
        text = page.read_text(encoding="utf-8")
        body, links = split_list(text)
        plain = without_code(body)

        for clumsy in CLUMSY.finditer(plain):
            if clumsy.group(1) in sources:
                errors.append(f"{name(page)}: write [{clumsy.group(1)}] and put the clause after it: {clumsy.group(0)}")

        if page != SOURCES:
            used = set(CITE.findall(plain))
            for key in sorted(used - sources.keys()):
                errors.append(f"{name(page)}: [{key}] isn't in reference/sources.md")
            used &= sources.keys()
            used_anywhere |= used
            wanted = "\n".join(f"[{key}]: {sources[key]['url']}" for key in sorted(used))
            if links != wanted:
                if fix:
                    new = body + (f"\n{LIST_START}\n{wanted}\n" if wanted else "")
                    page.write_text(new, encoding="utf-8", newline="\n")
                else:
                    errors.append(f"{name(page)}: the link list is out of date, run with --fix")

        for target in LINK.findall(plain):
            if re.match(r"[a-z]+:", target):
                continue
            path_part, _, anchor = target.partition("#")
            goal = (page.parent / path_part).resolve() if path_part else page
            if not goal.exists():
                errors.append(f"{name(page)}: {target} doesn't exist")
            elif anchor and goal.suffix == ".md" and anchor not in anchors(goal):
                errors.append(f"{name(page)}: {target} points to a heading that doesn't exist")

        if len(body) > MAX_CHARS and page != SOURCES:
            warnings.append(f"{name(page)}: {len(body):,} characters, split it (limit {MAX_CHARS:,})")
    return used_anywhere


def check_dates(sources: dict[str, dict], warnings: list[str]) -> None:
    today = dt.date.today()
    old = [key for key, row in sources.items() if (today - row["checked"]).days > SOURCE_AGE_DAYS]
    if old:
        warnings.append(f"{len(old)} sources were last checked over {SOURCE_AGE_DAYS} days ago: {', '.join(old[:8])}"
                        + (" ..." if len(old) > 8 else ""))
    if not DEADLINES.exists():
        return
    coming = DEADLINES.read_text(encoding="utf-8").partition("## Coming up")[2].partition("\n## ")[0]
    for line in coming.splitlines():
        found = re.match(r"\| (\d{4}-\d{2}-\d{2}) \|[^|]*\| ([^|]+) \|", line)
        if not found:
            continue
        days = (dt.date.fromisoformat(found.group(1)) - today).days
        what = found.group(2).strip()
        if days < 0:
            warnings.append(f"deadline passed {-days} days ago, move it to \"In force\": {what}")
        elif days <= DEADLINE_NOTICE_DAYS:
            warnings.append(f"deadline in {days} days ({found.group(1)}): {what}")


def open_address(url: str) -> tuple[str, str]:
    try:
        run = subprocess.run(
            ["curl", "-sSL", "-o", "-", "-w", "\n%{http_code}", "--max-time", "25", "--compressed",
             "-A", "Mozilla/5.0 (link check)", url],
            capture_output=True, timeout=40)
    except (OSError, subprocess.TimeoutExpired) as problem:
        return url, type(problem).__name__
    page, _, code = run.stdout.decode("utf-8", "replace").rpartition("\n")
    if code != "200":
        return url, code if code.strip("0") else run.stderr.decode("utf-8", "replace").strip()[:90] or "no answer"
    if re.search(r"<title>[^<]*(not found|404)", page, re.I):
        return url, "says it can't find the page"
    return url, ""


def check_addresses(sources: dict[str, dict], errors: list[str], warnings: list[str]) -> None:
    urls: dict[str, str] = {}
    for key, row in sources.items():
        urls.setdefault(row["url"], key)
    for page in pages():
        for url in re.findall(r"\]\((https?://[^)\s]+)\)", without_code(split_list(page.read_text(encoding="utf-8"))[0])):
            urls.setdefault(url, name(page))
    skipped = [url for url in urls if any(site in url for site in NO_ROBOTS)]
    todo = [url for url in urls if url not in skipped]
    with ThreadPoolExecutor(12) as pool:
        failed = [(url, problem) for url, problem in pool.map(open_address, todo) if problem]
    if failed:  # busy sites often answer the second time, if it's calmer
        time.sleep(5)
        with ThreadPoolExecutor(3) as pool:
            failed = [(url, problem) for url, problem in pool.map(open_address, [url for url, _ in failed]) if problem]
    for url, problem in failed:
        blocked = problem in {"202", "401", "403", "429", "503"}  # the page may be fine, the site just refuses programs
        (warnings if blocked else errors).append(f"{urls[url]}: {url} -> {problem}")
    print(f"opened {len(todo)} addresses, skipped {len(skipped)} that refuse automated requests")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--fix", action="store_true", help="rewrite the link lists")
    parser.add_argument("--links", action="store_true", help="open every web address")
    options = parser.parse_args()

    errors: list[str] = []
    warnings: list[str] = []
    sources = read_sources(errors)
    used = check_pages(sources, options.fix, errors, warnings)
    unused = sorted(sources.keys() - used)
    if unused:
        warnings.append(f"{len(unused)} sources aren't cited anywhere: {', '.join(unused)}")
    check_dates(sources, warnings)
    if options.links:
        check_addresses(sources, errors, warnings)

    for text in warnings:
        print("warning:", text)
    for text in errors:
        print("ERROR:", text)
    print(f"{len(pages())} pages, {len(sources)} sources, {len(errors)} errors, {len(warnings)} warnings")
    return 1 if errors else 0


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8")
    sys.exit(main())

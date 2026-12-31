"""Check the project files and write the lists in README.md.

    python scripts/catalog.py check                   check every file in projects/
    python scripts/catalog.py check --online A B      also look the named files up on GitHub
    python scripts/catalog.py build                   check, then update README.md

Only the Python standard library is used.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OWNER = "karthikrshet"

CATEGORIES = {
    "ai-agents": "AI Agents and LLM Tools",
    "developer-tools": "Developer Tools",
    "payments-and-finance": "Payments and Finance",
    "security-and-privacy": "Security and Privacy",
    "data-and-ml": "Data and Machine Learning",
    "web-and-mobile": "Web and Mobile Apps",
    "games-and-creative": "Games and Creative Coding",
    "learning": "Learning and Education",
    "other": "Everything Else",
}
LOOKING_FOR = ("contributors", "testers", "feedback", "translators", "designers", "maintainers")

FIELDS = {"repo", "description", "category", "added_by", "looking_for"}
REQUIRED = FIELDS - {"looking_for"}
REPO = re.compile(r"[A-Za-z0-9](?:[A-Za-z0-9-]{0,38})/[A-Za-z0-9._-]{1,100}")
USER = re.compile(r"[A-Za-z0-9](?:[A-Za-z0-9-]{0,38})")
HYPE = re.compile(
    r"\b(best|revolutionary|ultimate|world-class|game-chang\w+|cutting-edge|next-gen\w*|blazing\w*|amazing|awesome)\b",
    re.IGNORECASE,
)
MIN_LENGTH, MAX_LENGTH = 30, 160
MAX_AGE_DAYS = 730
RETRY_AFTER = (2, 5, 15)  # seconds, when GitHub has a short problem


def file_name(repo: str) -> str:
    return repo.lower().replace("/", "--") + ".json"


def check_entry(name: str, data: object) -> list[str]:
    if not isinstance(data, dict):
        return ["the file must hold one JSON object"]
    problems = []
    missing, extra = REQUIRED - data.keys(), data.keys() - FIELDS
    if missing:
        problems.append("missing: " + ", ".join(sorted(missing)))
    if extra:
        problems.append("unknown: " + ", ".join(sorted(extra)))

    repo = data.get("repo")
    if "repo" in data:
        if not isinstance(repo, str) or not REPO.fullmatch(repo):
            problems.append('"repo" must look like owner/name, without https://github.com/')
        elif name != file_name(repo):
            problems.append(f"the file must be named {file_name(repo)}")

    text = data.get("description")
    if "description" in data:
        if not isinstance(text, str):
            problems.append('"description" must be text')
        else:
            if not MIN_LENGTH <= len(text) <= MAX_LENGTH:
                problems.append(f'"description" has {len(text)} characters, it needs {MIN_LENGTH} to {MAX_LENGTH}')
            if not text.endswith("."):
                problems.append('"description" must end with a period')
            if text != text.strip() or not text.isprintable():
                problems.append('"description" must be one line without spaces around it')
            if re.search(r"[<>\[\]|`*\\]|https?:|www\.", text):
                problems.append('"description" must be plain text, without links or formatting')
            hype = HYPE.search(text)
            if hype:
                problems.append(f'"description" should say what it does, without "{hype.group(0)}"')

    if "category" in data and (not isinstance(data["category"], str) or data["category"] not in CATEGORIES):
        problems.append('"category" must be one of: ' + ", ".join(CATEGORIES))
    if "added_by" in data and (not isinstance(data["added_by"], str) or not USER.fullmatch(data["added_by"])):
        problems.append('"added_by" must be your GitHub user name, without @')

    wanted = data.get("looking_for", [])
    if not isinstance(wanted, list) or any(w not in LOOKING_FOR for w in wanted) or len(set(wanted)) != len(wanted):
        problems.append('"looking_for" must be a list with any of: ' + ", ".join(LOOKING_FOR))
    return problems


def load(root: Path) -> tuple[list[dict], list[str]]:
    entries, problems = [], []
    for path in sorted((root / "projects").iterdir()):
        if path.suffix != ".json":
            problems.append(f"projects/{path.name}: only .json files belong here")
            continue
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError) as error:
            problems.append(f"projects/{path.name}: not valid JSON ({error})")
            continue
        found = check_entry(path.name, data)
        problems += [f"projects/{path.name}: {p}" for p in found]
        if not found:
            entries.append(data)
    return entries, problems


def check_online(entry: dict, info: dict | None, today: dt.date) -> list[str]:
    """Compare one entry with what GitHub says about the repository."""
    if info is None:
        return ["GitHub has no public repository with this name"]
    problems = []
    if info["full_name"].lower() != entry["repo"].lower():
        problems.append(f"the repository has moved to {info['full_name']}")
    if info.get("archived"):
        problems.append("the repository is archived")
    if info.get("fork"):
        problems.append("the repository is a fork, please add the original project")
    if not info.get("license"):
        problems.append("GitHub finds no licence file, and without one the project is not open source")
    pushed = dt.date.fromisoformat(info["pushed_at"][:10])
    if (today - pushed).days > MAX_AGE_DAYS:
        problems.append(f"the last change was on {pushed}, more than two years ago")
    return problems


def fetch(repo: str) -> dict | None:
    request = urllib.request.Request(
        f"https://api.github.com/repos/{repo}",
        headers={"Accept": "application/vnd.github+json", "User-Agent": "awesome-open-source-projects"},
    )
    if os.environ.get("GITHUB_TOKEN"):
        request.add_header("Authorization", "Bearer " + os.environ["GITHUB_TOKEN"])
    for wait in (*RETRY_AFTER, None):
        try:
            with urllib.request.urlopen(request, timeout=20) as response:
                return json.load(response)
        except urllib.error.HTTPError as error:
            if error.code == 404:
                return None
            if wait is None or error.code < 500:
                raise
        except (urllib.error.URLError, TimeoutError):
            if wait is None:
                raise
        time.sleep(wait)


def render(entries: list[dict], heading: str) -> str:
    blocks = []
    for key, title in CATEGORIES.items():
        rows = sorted((e for e in entries if e["category"] == key), key=lambda e: e["repo"].split("/")[1].lower())
        if not rows:
            continue
        lines = [f"{heading} {title}", ""]
        for e in rows:
            line = f"- [{e['repo'].split('/')[1]}](https://github.com/{e['repo']}) - {e['description']}"
            if e["repo"].split("/")[0].lower() != OWNER:
                line += f" By [{e['repo'].split('/')[0]}](https://github.com/{e['repo'].split('/')[0]})."
            if e.get("looking_for"):
                line += " **Looking for:** " + ", ".join(e["looking_for"]) + "."
            lines.append(line)
        blocks.append("\n".join(lines))
    return "\n\n".join(blocks)


def fill(text: str, marker: str, content: str) -> str:
    start, end = f"<!-- {marker}:start -->", f"<!-- {marker}:end -->"
    if text.count(start) != 1 or text.count(end) != 1:
        raise SystemExit(f"README.md needs {start} and {end} exactly once")
    before, rest = text.split(start)
    return before + start + "\n" + content + "\n" + end + rest.split(end)[1]


def build(entries: list[dict], readme: str) -> str:
    own = [e for e in entries if e["repo"].split("/")[0].lower() == OWNER]
    others = [e for e in entries if e not in own]
    empty = "_No projects here yet. [Add yours](#add-your-project) and be the first._"
    count = f"**{len(entries)} open source projects**" + (f", {len(others)} from the community." if others else ".")
    readme = fill(readme, "count", count)
    readme = fill(readme, "maintainer", render(own, "###"))
    return fill(readme, "community", render(others, "###") or empty)


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("command", choices=("check", "build"))
    parser.add_argument("--online", nargs="*", default=[], metavar="FILE", help="files to look up on GitHub")
    args = parser.parse_args(argv)

    entries, problems = load(ROOT)
    by_name = {file_name(e["repo"]): e for e in entries}
    for path in args.online:
        entry = by_name.get(Path(path).name)
        if entry:
            found = check_online(entry, fetch(entry["repo"]), dt.date.today())
            problems += [f"projects/{Path(path).name}: {p}" for p in found]
    if problems:
        print("Please fix this:\n" + "\n".join("- " + p for p in problems))
        return 1

    if args.command == "build":
        path = ROOT / "README.md"
        path.write_text(build(entries, path.read_text(encoding="utf-8")), encoding="utf-8")
    print(f"{len(entries)} projects, no problems found")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

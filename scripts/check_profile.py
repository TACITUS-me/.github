"""Check the TACITUS directory offline, or compare it to both public GitHub listings."""

import argparse
import hashlib
import json
from pathlib import Path
import re
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
LIMIT = 7
INDEX = "tacitus-me/.github"
OWNERS = {"sargonxg": "users", "tacitus-me": "orgs"}
PERSONAL = {"sargonxg/sargonxg", "sargonxg/baroque-music-room", "sargonxg/poetry-i-like"}
REPO = re.compile(r"[A-Za-z0-9-]+/[A-Za-z0-9_.-]+")
URL = re.compile(r"https://github\.com/([\w-]+/[\w.-]+)", re.I)
DOCUMENTS = ("profile/README.md", "docs/ECOSYSTEM.md", "docs/SYSTEM.md", "docs/ADVANTAGE.md")


def portfolio(names):
    if not isinstance(names, list) or not 1 <= len(names) <= LIMIT:
        raise ValueError(f"The public directory must contain 1 to {LIMIT} entries")
    allowed = set()
    for name in names:
        if not isinstance(name, str) or not REPO.fullmatch(name):
            raise ValueError("Expected an owner/repository pair")
        key = name.casefold()
        owner, repo = key.split("/")
        if (owner not in OWNERS or repo in {".", ".."} or key in PERSONAL
                or key in allowed or repo.endswith(".git")):
            raise ValueError(f"Invalid or repeated project: {name}")
        allowed.add(key)
    if INDEX not in allowed:
        raise ValueError("Count the organization profile in the directory")
    return allowed


def check_links(allowed, body, complete=False):
    linked = {name.casefold().removesuffix(".git") for name in URL.findall(body)
              if name.split("/")[0].casefold() in OWNERS}
    extra = linked - allowed
    missing = allowed - linked if complete else set()
    if extra or missing:
        raise ValueError(f"Unlisted links: {sorted(extra)}. Missing entries: {sorted(missing)}")


def check_local():
    names = json.loads((ROOT / "docs/repositories.json").read_text(encoding="utf-8"))
    allowed = portfolio(names)
    for relative in DOCUMENTS:
        body = (ROOT / relative).read_text(encoding="utf-8")
        check_links(allowed, body, relative in DOCUMENTS[:2])
    assets = ROOT / "profile/assets"
    characters = json.loads((assets / "manifest.json").read_text(encoding="utf-8"))["characters"]
    for entry in characters:
        data = (assets / Path(entry["asset"]).name).read_bytes()
        if len(data) != entry["bytes"] or hashlib.sha256(data).hexdigest() != entry["sha256"]:
            raise ValueError(f'Changed profile asset: {entry["id"]}')
    return allowed


def read_page(url):
    request = Request(url, headers={"User-Agent": "TACITUS-public-directory",
                                   "Accept": "application/vnd.github+json"})
    with urlopen(request, timeout=20) as response:
        return json.load(response)


def public_projects(fetch=read_page):
    for owner, kind in OWNERS.items():
        page = 1
        while True:
            rows = fetch(f"https://api.github.com/{kind}/{owner}/repos?type=public&per_page=100&page={page}")
            if not isinstance(rows, list):
                raise ValueError("Invalid GitHub response")
            for row in rows:
                if row["private"] is False and row["full_name"].casefold().split("/")[0] == owner:
                    yield row
            if len(rows) < 100:
                break
            page += 1


def drift(allowed, rows):
    public = {r["full_name"].casefold(): r["archived"] for r in rows
              if r["private"] is False and r["full_name"].casefold() not in PERSONAL}
    missing = allowed - public.keys()
    archived = {name for name in allowed if public.get(name)}
    extra = public.keys() - allowed
    return len(public), sorted(missing), sorted(archived), sorted(extra)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--live", action="store_true", help="Require an exact match to actual public visibility")
    args = parser.parse_args()
    allowed = check_local()
    print(f"Directory and artwork verified for {len(allowed)} entries (limit {LIMIT}).")
    if args.live:
        count, missing, archived, extra = drift(allowed, public_projects())
        print(f"{count} public TACITUS repositories, including archived projects.")
        for title, names in [("Missing", missing), ("Archived but listed", archived), ("Additional public", extra)]:
            if names:
                print(title, ", ".join(names))
        if missing or archived or extra or count > LIMIT:
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

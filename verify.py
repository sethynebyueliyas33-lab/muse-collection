#!/usr/bin/env python3
"""Verify muse-collection integrity without executing any skill code.

Checks (read-only):
  1. manifest.json / catalog.json totals agree with each other and with
     the number of skills/<name>/SKILL.md bodies on disk.
  2. Category counts: 15 categories, summing to the total, and matching
     the per-skill category tally.
  3. Every manifest entry's file exists, with matching byte size and
     sha256. No extra SKILL.md bodies beyond the manifest.
  4. Relative Markdown links in README.md / SKILLS.md / REPOS.md resolve
     to files in the repo (external URLs are not fetched).
  5. README headline numbers match the manifest total / category count,
     with no stale totals left behind.
  6. Manifest paths are canonical (skills/<name>/SKILL.md) and index-doc
     links stay inside the repo: an absolute or ../-escaping target that
     happens to exist on the verifier's disk is broken on GitHub and
     must not pass on a local file.
  7. Catalog and manifest agree per skill (category/title/description),
     not just on the name set and category tally: a category swap that
     preserves the tally must not pass. skills/ holds nothing but the
     748 skill dirs, each containing exactly one regular SKILL.md file
     (no stray entries, extra files, or symlinks).

Exit code 0 = all checks pass; 1 = at least one failure (each printed).
"""
import hashlib
import json
import os
import re
import sys
import urllib.parse
from collections import Counter

ROOT = os.path.dirname(os.path.abspath(__file__))
EXPECTED_TOTAL = 748
EXPECTED_CATEGORIES = 15
STALE_TOTALS = ("786",)

failures = []


def check(cond, msg):
    if cond:
        print(f"ok   {msg}")
    else:
        print(f"FAIL {msg}")
        failures.append(msg)


def load_json(name):
    with open(os.path.join(ROOT, name), encoding="utf-8") as f:
        return json.load(f)


def main():
    manifest = load_json("manifest.json")
    catalog = load_json("catalog.json")
    skills = manifest["skills"]

    check(manifest["total"] == EXPECTED_TOTAL,
          f"manifest total == {EXPECTED_TOTAL} (got {manifest['total']})")
    check(catalog["total"] == manifest["total"],
          f"catalog total == manifest total ({catalog['total']})")
    check(len(skills) == manifest["total"],
          f"manifest lists {len(skills)} skills")
    check(len(catalog["skills"]) == manifest["total"],
          f"catalog lists {len(catalog['skills'])} skills")
    check(len(manifest["categories"]) == EXPECTED_CATEGORIES,
          f"{EXPECTED_CATEGORIES} categories (got {len(manifest['categories'])})")
    check(sum(manifest["categories"].values()) == manifest["total"],
          "category counts sum to total")
    check(Counter(s["category"] for s in skills) == Counter(manifest["categories"]),
          "per-skill category tally matches category counts")
    check(catalog["categories"] == manifest["categories"],
          "catalog categories match manifest categories")

    names = [s["name"] for s in skills]
    check(len(set(names)) == len(names), "skill names are unique")
    check(set(names) == {s["name"] for s in catalog["skills"]},
          "catalog and manifest name the same skills")
    catalog_by_name = {s["name"]: s for s in catalog["skills"]}
    drift = [s["name"] for s in skills
             if s["name"] in catalog_by_name and any(
                 catalog_by_name[s["name"]].get(k) != s.get(k)
                 for k in ("category", "title", "description"))]
    check(not drift,
          "catalog per-skill category/title/description match manifest"
          + ("" if not drift else f" ({len(drift)} drift, first: {drift[0]})"))

    # Bodies on disk vs manifest, with sha256 + size per entry.
    on_disk = set()
    stray = []
    skills_dir = os.path.join(ROOT, "skills")
    for entry in os.listdir(skills_dir):
        entry_path = os.path.join(skills_dir, entry)
        body_path = os.path.join(entry_path, "SKILL.md")
        if os.path.islink(entry_path) or not os.path.isdir(entry_path):
            stray.append(f"{entry}: not a plain directory")
            continue
        if sorted(os.listdir(entry_path)) != ["SKILL.md"]:
            stray.append(f"{entry}: contents != [SKILL.md]")
        if os.path.islink(body_path) or not os.path.isfile(body_path):
            stray.append(f"{entry}: SKILL.md missing or not a regular file")
            continue
        on_disk.add(entry)
    check(on_disk == set(names),
          f"skills/ bodies == manifest names ({len(on_disk)} on disk)")
    check(not stray, "skills/ has no stray entries, extra files, or symlinks"
          + ("" if not stray else f" ({len(stray)} stray, first: {stray[0]})"))

    noncanonical = [s["name"] for s in skills
                    if s["path"] != f"skills/{s['name']}/SKILL.md"]
    check(not noncanonical,
          "manifest paths are canonical skills/<name>/SKILL.md"
          + ("" if not noncanonical else f" ({len(noncanonical)} off, first: {noncanonical[0]})"))

    bad = []
    for s in skills:
        path = os.path.join(ROOT, s["path"])
        if not os.path.isfile(path):
            bad.append(f"{s['name']}: missing {s['path']}")
            continue
        data = open(path, "rb").read()
        if len(data) != s["bytes"]:
            bad.append(f"{s['name']}: bytes {len(data)} != {s['bytes']}")
        elif hashlib.sha256(data).hexdigest() != s["sha256"]:
            bad.append(f"{s['name']}: sha256 mismatch")
    check(not bad, f"all {len(skills)} bodies match manifest bytes+sha256"
          + ("" if not bad else f" ({len(bad)} bad, first: {bad[0]})"))

    # Relative Markdown links in the three index docs must resolve.
    link_re = re.compile(r"\]\((<[^>]+>|[^)\s]+)(?:\s+\"[^\"]*\")?\)")
    total_links = 0
    broken = []
    for doc in ("README.md", "SKILLS.md", "REPOS.md"):
        text = open(os.path.join(ROOT, doc), encoding="utf-8").read()
        for m in link_re.finditer(text):
            url = m.group(1).strip("<>")
            if re.match(r"^[a-z][a-z0-9+.-]*://|^mailto:|^#", url):
                continue
            target = urllib.parse.unquote(url.split("#")[0].split("?")[0])
            if not target:
                continue
            total_links += 1
            resolved = os.path.normpath(os.path.join(ROOT, target))
            if os.path.isabs(target) or os.path.commonpath(
                    [ROOT, resolved]) != ROOT:
                broken.append(f"{doc} -> {url} (escapes repo)")
            elif not os.path.exists(resolved):
                broken.append(f"{doc} -> {url}")
    check(not broken, f"{total_links} relative links, {len(broken)} broken"
          + ("" if not broken else f" (first: {broken[0]})"))

    readme = open(os.path.join(ROOT, "README.md"), encoding="utf-8").read()
    check(str(EXPECTED_TOTAL) in readme and f"{EXPECTED_CATEGORIES} 大类" in readme,
          f"README headline matches {EXPECTED_TOTAL} / {EXPECTED_CATEGORIES} 大类")
    stale = [t for t in STALE_TOTALS if t in readme]
    check(not stale, f"no stale totals in README {stale or ''}".rstrip())
    check(not os.path.exists(os.path.join(ROOT, "X-COPY.md")),
          "X-COPY.md not in repo")

    if failures:
        print(f"\n{len(failures)} check(s) failed")
        return 1
    print("\nall checks passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Check this repository against itself and against a checkout of google-deepmind/formal-papers.

Usage: python3 scripts/check.py /path/to/formal-papers

It recounts the data files, compares the numbers quoted in README.md and INSTRUCTIONS.md with them, confirms
every module appears once in the lists, and tests every link in the README's table of results against the Lean
source. Prints one line per check and exits non-zero if any fails. Standard library only.
"""
import csv
import glob
import gzip
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(HERE, "scripts"))
import headline  # noqa: E402

csv.field_size_limit(10 ** 9)
FAILED = []


def check(name, ok, detail=""):
    print(("PASS  " if ok else "FAIL  ") + name + (f"  [{detail}]" if detail else ""))
    if not ok:
        FAILED.append(name)


def read(rel):
    return open(os.path.join(HERE, rel), encoding="utf-8").read()


def gz_rows(rel):
    with gzip.open(os.path.join(HERE, rel), "rt", encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def gz_json(rel):
    with gzip.open(os.path.join(HERE, rel), "rt", encoding="utf-8") as fh:
        return [json.loads(line) for line in fh]


def fmt(n):
    return f"{n:,}"


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    up = sys.argv[1]
    src = os.path.join(up, "PaperLib", "Analysis")
    if not os.path.isdir(src):
        sys.exit(f"error: {up} does not look like a formal-papers checkout")

    mods = list(csv.DictReader(open(os.path.join(HERE, "data", "modules.csv"), encoding="utf-8")))
    areas = list(csv.DictReader(open(os.path.join(HERE, "data", "areas.csv"), encoding="utf-8")))
    works = list(csv.DictReader(open(os.path.join(HERE, "data", "works.csv"), encoding="utf-8")))
    megas = list(csv.DictReader(open(os.path.join(HERE, "data", "megatheorems.csv"), encoding="utf-8")))
    stats = json.load(open(os.path.join(HERE, "data", "stats.json"), encoding="utf-8"))
    full = gz_json("data/modules.jsonl.gz")
    results = gz_json("data/results.jsonl.gz")
    named = gz_rows("data/named_results.csv.gz")
    readme, instr = read("README.md"), read("INSTRUCTIONS.md")
    total = lambda rows, k: sum(int(r[k]) for r in rows)  # noqa: E731

    # ---------- 1. the data files agree with each other ----------
    n_lean = sum(1 for _dp, _dn, fn in os.walk(src) for f in fn if f.endswith(".lean"))
    check("one row per Lean file", len(mods) == n_lean == len(full), f"{len(mods)} rows, {n_lean} files")
    check("module names are unique", len({m["module"] for m in mods}) == len(mods))
    check("areas.csv sums match modules.csv", all(
        total(areas, k) == total(mods, k) for k in
        ("public_theorems", "all_theorems", "definitions", "megatheorems", "megatheorem_corollaries", "lines"))
        and total(areas, "modules") == len(mods))
    proved = [r for r in named if r["stated_not_proved"] == "0"]
    expect = {
        "Lean modules": len(mods), "Areas (top-level directories and files)": len(areas),
        "Public theorems and lemmas": total(mods, "public_theorems"),
        "of which named in their docstring": len(proved),
        "Theorems and lemmas including private ones": total(mods, "all_theorems"),
        "Definitions, structures and classes": total(mods, "definitions"), "Lines of Lean": total(mods, "lines"),
        "Distinct books and papers cited in the annotations": len(works),
        "Megatheorems (stated, not proved)": len(megas),
        "Results tagged as depending on a megatheorem": total(mods, "megatheorem_corollaries"),
    }
    check("stats.json matches a recount", stats == expect,
          "; ".join(f"{k}: {stats.get(k)} vs {v}" for k, v in expect.items() if stats.get(k) != v))
    check("megatheorems.csv matches modules.csv", len(megas) == total(mods, "megatheorems"))
    cited = {w["id"] for m in full for w in m["works"]}
    check("every cited work is in works.csv and none is unused", cited == {w["id"] for w in works},
          f"{len(cited)} cited, {len(works)} listed")
    check("literature records only cite listed works",
          all(w["id"] in cited for r in results for w in r["works"]))

    # ---------- 2. "public" recounted independently where a module has no public section ----------
    bad = []
    n_checked = 0
    by_mod = {m["module"]: m for m in mods}
    for dp, _dn, fn in os.walk(src):
        for f in fn:
            if not f.endswith(".lean"):
                continue
            text = open(os.path.join(dp, f), encoding="utf-8", errors="replace").read()
            if re.search(r"^(?:@\[[^\]]*\]\s*)*public\s+(?:noncomputable\s+)?section\b", text, re.M):
                continue
            code = re.sub(r"/-.*?-/", "", text, flags=re.S)
            code = re.sub(r"--[^\n]*", "", code)
            n = len(re.findall(r"^(?:@\[[^\]]*\]\s*)*(?:(?:protected|noncomputable|nonrec)\s+)*public\s+"
                               r"(?:(?:protected|noncomputable|nonrec)\s+)*(?:theorem|lemma)\b", code, re.M))
            rel = os.path.relpath(os.path.join(dp, f), src)[:-5]
            n_checked += 1
            if n != int(by_mod["PaperLib.Analysis." + rel.replace(os.sep, ".")]["public_theorems"]):
                bad.append(rel)
    check("public theorem counts in modules without a public section", not bad,
          f"{n_checked} modules recounted" + (f", differ: {bad[:5]}" if bad else ""))

    # ---------- 3. the lists ----------
    seen = {}
    files = glob.glob(os.path.join(HERE, "results", "**", "*.md"), recursive=True)
    for path in files:
        for m in re.finditer(r"^`(PaperLib\.Analysis\.[^`]+)` · \[source\]", open(path, encoding="utf-8").read(), re.M):
            seen[m.group(1)] = seen.get(m.group(1), 0) + 1
    check("every module appears exactly once in results/", set(seen) == set(by_mod) and set(seen.values()) == {1},
          f"{len(seen)} listed")
    links = re.findall(r"\]\((results/[^) ]+)", read("RESULTS.md"))
    check("RESULTS.md links resolve", links and all(os.path.exists(os.path.join(HERE, l)) for l in links),
          f"{len(links)} links")
    for name, text in (("README.md", readme), ("INSTRUCTIONS.md", instr)):
        rel_links = [t for t in re.findall(r"\]\(([A-Za-z][^):#\s]*)(?:#[^)]*)?\)", text) if not t.startswith("http")]
        missing = [t for t in rel_links if not os.path.exists(os.path.join(HERE, t))]
        check(f"relative links in {name} resolve", not missing, ", ".join(missing[:4]))

    # ---------- 4. numbers quoted in the documentation ----------
    block = readme[readme.index("<!-- stats:start -->"):readme.index("<!-- stats:end -->")]
    check("README numbers table matches stats.json", all(f"| {k} | {fmt(v)} |" in block for k, v in stats.items()))
    n_files = len(files)
    no_main = sum(1 for m in full if not m["main_sections"])
    caveat_mods = sum(1 for m in mods if int(m["caveats"]))
    risky = sum(1 for m in mods if int(m["megatheorems"]) or int(m["megatheorem_corollaries"]))
    stein = "10.1090/s0002-9947-1956-0082586-0"
    n_stein = sum(len(r["declarations"]) for r in results if any(w["id"] == stein for w in r["works"]))
    rt_named = sum(1 for r in named if "Riesz–Thorin" in r["title"])
    rt_files = sum(1 for p in files if "Riesz–Thorin" in open(p, encoding="utf-8").read())
    rt_mods = sum(1 for m in full if "riesz–thorin" in json.dumps(m, ensure_ascii=False).lower())
    interp = sum(1 for m in mods if "interpolation" in m["title"].lower())
    table = readme[readme.index("<!-- results-table:start -->"):readme.index("<!-- results-table:end -->")]
    table_rows = [l for l in table.split("\n") if l.startswith("| [**")]
    claims = [
        (readme, f"| [`results/`](results) | {fmt(n_files)} Markdown files", "README: number of list files"),
        (readme, f"index of all {len(areas)} areas", "README: number of areas"),
        (readme, f"| `data/areas.csv` | {len(areas)} |", "README: areas.csv rows"),
        (readme, f"| `data/modules.csv` | {fmt(len(mods))} |", "README: modules.csv rows"),
        (readme, f"| `data/modules.jsonl.gz` | {fmt(len(full))} |", "README: modules.jsonl rows"),
        (readme, f"| `data/results.jsonl.gz` | {fmt(len(results))} |", "README: results.jsonl rows"),
        (readme, f"| `data/works.csv` | {fmt(len(works))} |", "README: works.csv rows"),
        (readme, f"| `data/megatheorems.csv` | {len(megas)} |", "README: megatheorems.csv rows"),
        (readme, f"| `data/named_results.csv.gz` | {fmt(len(named))} |", "README: named_results rows"),
        (readme, f"{fmt(len(proved))} proved theorems and {len(named) - len(proved)} megatheorems", "README: named split"),
        (readme, f"{fmt(no_main)} modules have no \"Main declarations\" section", "README: modules without main section"),
        (readme, f"The {len(megas)} literature results that PaperLib takes as axioms", "README: megatheorems"),
        (table, f"{len(areas)} in all", "README table: number of areas"),
        (instr, f"searches the {fmt(len(works))} books and papers", "INSTRUCTIONS: cited works"),
        (instr, f"({fmt(no_main)} modules)", "INSTRUCTIONS: modules without main section"),
        (instr, f"{fmt(caveat_mods)} modules carry notes", "INSTRUCTIONS: modules with caveats"),
        (instr, f"of {len(megas)} is in", "INSTRUCTIONS: megatheorems"),
        (instr, f"print(len(hits))                      # {interp}", "INSTRUCTIONS: snippet, modules on a topic"),
        (instr, f"print(len(decls))                     # {n_stein}", "INSTRUCTIONS: snippet, declarations per paper"),
        (instr, f"print(len(risky))                     # {risky}", "INSTRUCTIONS: snippet, megatheorem modules"),
        (instr, f"# {len(named)} {rt_named}", "INSTRUCTIONS: snippet, named theorems"),
        (instr, f"({rt_files} files)", "INSTRUCTIONS: grep example, files"),
        (instr, f"# {rt_mods} module records mention it", "INSTRUCTIONS: grep example, records"),
        (instr, f"{len(named) - len(proved)} megatheorems in this file", "INSTRUCTIONS: megatheorems in named file"),
    ]
    for text, needle, name in claims:
        check(name, needle in text, "" if needle in text else f"expected to find: {needle}")
    check("README table has one row per area", len(table_rows) == len(areas), f"{len(table_rows)} rows")

    # ---------- 5. every link in the README table, against the Lean source ----------
    sha = (re.search(r"formal-papers/blob/([0-9a-f]{40})/", table) or [None, ""])[1]
    try:
        head = subprocess.run(["git", "-C", up, "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    except OSError:
        head = ""
    check("checkout is at the commit the catalog indexes", head == sha, f"checkout {head[:7]}, catalog {sha[:7]}")
    by_line = {(r["module"], r["line"]): r for r in named}
    link = re.compile(r"\[((?:[^\[\]\\]|\\.|\[[^\]]*\])*)\]\(https://github\.com/google-deepmind/formal-papers/blob/"
                      + sha + r"/PaperLib/Analysis/([^)#]+)\.lean(?:#L(\d+))?\)( ‡)?")
    unescape = lambda t: re.sub(r"\\([\\*_\[\]~])", r"\1", t)  # noqa: E731
    problems, n_links, cache, picks = [], 0, {}, 0
    for row in table_rows:
        cell = row.rsplit(" | ", 1)[1]
        found = link.findall(cell)
        if cell.count("](https://") != len(found):
            problems.append(("unparsed link", row[:60]))
        if len(re.findall(r"(?<!\\)\|", re.sub(r"`[^`]*`", "", row))) != 5:
            problems.append(("wrong number of cells", row[:60]))
        for text, path, line, mega in found:
            n_links += 1
            file = os.path.join(src, path + ".lean")
            if not os.path.exists(file):
                problems.append(("no such file", path))
                continue
            if not line:
                continue
            lines = cache.setdefault(path, open(file, encoding="utf-8").read().split("\n"))
            rec = by_line.get(("PaperLib.Analysis." + path.replace("/", "."), line))
            m = re.match(r"(?:@\[[^\]]*\]\s*)*(?:(?:protected|noncomputable|public|nonrec)\s+)*"
                         r"(theorem|lemma|megatheorem)\s+([^\s:({\[]+)", lines[int(line) - 1])
            above = "\n".join(lines[max(0, int(line) - 40):int(line) - 1])
            if rec is None:
                problems.append(("not an exported named theorem", path, line))
            elif not m or m.group(2).rstrip(".") != rec["declaration"] or m.group(1) != rec["kind"]:
                problems.append(("line is not that declaration", path, line))
            elif unescape(text) != (headline.detex(rec["title"]) or rec["title"]):
                problems.append(("title differs from the docstring title", path, line))
            elif bool(mega) != (rec["stated_not_proved"] == "1"):
                problems.append(("megatheorem mark is wrong", path, line))
            elif rec["depends_on_megatheorem"] == "1" or "megatheorem_corollary" in above[above.rfind("-/"):]:
                problems.append(("depends on a megatheorem", path, line))
            elif re.sub(r"\W+", "", rec["title"])[:18] not in re.sub(r"\W+", "", above[above.rfind("/--"):].replace("--", "–")):
                problems.append(("docstring does not carry the title", path, line))
            elif not mega:
                picks += 1
    check("every link in the README table checks out against the source", not problems,
          f"{n_links} links" + (f", problems: {problems[:4]}" if problems else ""))
    check("README table: stated number of named results", f"{fmt(picks)} in total" in table, f"{picks} counted")

    print()
    print("All checks passed." if not FAILED else f"{len(FAILED)} check(s) failed: " + "; ".join(FAILED))
    sys.exit(1 if FAILED else 0)


if __name__ == "__main__":
    main()

# Instructions

How to use this repository: find a result, judge how far to trust it, use it in Lean, query the data,
publish the search page, and rebuild against a newer PaperLib.

Everything here describes [google-deepmind/formal-papers](https://github.com/google-deepmind/formal-papers)
at commit `91adefe6461210c45db016e24d90cbff62062886` (5 December 2026). Paths are relative to the
repository root.

- [1. Find a result](#1-find-a-result)
- [2. Read an entry](#2-read-an-entry)
- [3. Decide how far to trust it](#3-decide-how-far-to-trust-it)
- [4. Use a result in Lean](#4-use-a-result-in-lean)
- [5. Query the data files](#5-query-the-data-files)
- [6. Publish the search page](#6-publish-the-search-page)
- [7. Rebuild against a newer PaperLib](#7-rebuild-against-a-newer-paperlib)

## 1. Find a result

For a first look, the table of results at the top of the [README](README.md#table-of-results) shows a
few named theorems for every area, each linked to its Lean statement. Beyond that there are three
ways in. Pick by what you already know.

**You know the area.** Open [`RESULTS.md`](RESULTS.md), find the area in the table, and follow its
link. Small areas are one file (`results/Interpolation.md`); large ones are split into numbered files
(`results/PDE/01-AiryPropagator--Brinkman.md`), and hovering a number shows which sub-areas it covers.
Each file starts with a table of its modules.

**You know a name, a phrase or an author.** Use the search page (section 6 explains how to open it).
Type words separated by spaces; a module matches when every word appears somewhere in its title,
description, declaration names, literature notes or cited works. Put a phrase in double quotes to
keep it together. Case, accents and dash style are ignored.

| To find | Type |
|---|---|
| a theorem by its usual name | `riesz-thorin` |
| a Lean declaration | `norm_lp_rieszThorin_le_of_finsupp` |
| everything citing an author | `calderon` |
| an exact phrase | `"complex interpolation"` |
| a topic within an area | choose the area in the filter bar, then type |

The **Cited works** tab searches the 12,453 books and papers instead of modules; the link beside
each one lists the modules that cite it.

**You are working from a terminal or a script.** The lists are plain text, so `grep` works:

```bash
grep -rl "Riesz–Thorin" results/                        # which list files mention it (25 files)
grep -n "lpOfFinsupp" results/Interpolation.md           # where a declaration is listed
zcat data/modules.jsonl.gz | grep -ci "riesz–thorin"     # 48 module records mention it
```

For anything more structured, use the data files (section 5).

## 2. Read an entry

One entry is one Lean module. Reading top to bottom:

| Part | What it is | Where it comes from |
|---|---|---|
| Title | The module's own heading | The module's header docstring |
| Module name | What you import, e.g. `PaperLib.Analysis.Interpolation.BochnerRieszThorin` | The file path |
| Counts | Public (exported) theorems and lemmas, definitions, lines | A scan of the source text |
| Flags | Megatheorems, megatheorem dependence, caveats, conjectures | Source and annotation files |
| Description | The first paragraph of the header | The header docstring |
| Main declarations | Declaration names grouped with a short gloss | The header docstring |
| Literature-linked results | What a group of theorems formalizes, and how closely | The annotation files |
| Sources | Books and papers, with DOI links | The annotation files |

Three details save time:

- **Names in "Main declarations" are often relative to a namespace.** The entry may list
  `lpOfFinsupp` where the full name is `Interpolation.lpOfFinsupp`. The fully qualified names are
  in `data/results.jsonl.gz`.
- **"Public" means the module exports the theorem**: it is marked `public`, or it sits inside a
  `public section` and is not marked `private`. Only exported declarations can be used from another
  file.
- **The match label says how close the Lean statement is meant to be to the cited one**: *exact
  match*, *close match*, *related*, *narrower than source* or *broader than source*. These labels were
  assigned by the same automated process that wrote the library.
- **Where a module has no "Main declarations" section** (2,177 modules), the entry shows up to 40
  public declaration names read from the source instead, and says so.

## 3. Decide how far to trust it

PaperLib was written autonomously by AI systems and its maintainers state that they expect mistakes.
Lean guarantees that each proof follows from its statement and the axioms used. It does not
guarantee that the statement says what its name or its description claims. Before building on a
result:

1. **Check the flags.** "Megatheorem" means the result is stated, not proved: it is backed by a
   private Lean axiom. "Depends on megatheorems" means the result is proved from one. The full list
   of 108 is in [`MEGATHEOREMS.md`](MEGATHEOREMS.md). If a megatheorem is mis-stated, nothing in Lean
   will tell you.
2. **Read the caveats.** 3,269 modules carry notes on where a Lean definition departs from the
   textbook one, typically a function made total by returning 0 or an arbitrary value outside its
   natural domain. The notes are on the search page and in the `caveats` field of
   `data/modules.jsonl.gz`.
3. **Read the statement itself.** Follow the entry's source link and compare the hypotheses with
   the theorem you have in mind. Descriptions and literature notes are the library's claims about
   itself, not independent checks.
4. **Ask Lean which axioms it uses** once you have the library built (section 4). Upstream allows
   only `propext`, `Classical.choice` and `Quot.sound` for fully proved results; a megatheorem
   shows up as an extra axiom whose name ends in `megatheoremAx`.

## 4. Use a result in Lean

This repository contains no Lean code. To use a result you depend on PaperLib itself. The commands
in this section are quoted from upstream's README and scripts at the commit above; they were not
run as part of building this catalog, so treat upstream's README as the authority.

**Versions.** At this commit PaperLib pins Lean `v4.36.0` (`lean-toolchain`), Mathlib `v4.36.0` and
TauCeti `v4.36.0` (`lakefile.toml`). A project that depends on it has to be on the same versions.

**Add the dependency.** Upstream's template for downstream projects (`scripts/new_work.py`) puts
this in `lakefile.toml`:

```toml
[[require]]
name = "PaperLib"
git = "https://github.com/google-deepmind/formal-papers"
rev = "91adefe6461210c45db016e24d90cbff62062886"
```

Then fetch the prebuilt caches and build, as upstream's README describes for a downstream paper:

```bash
lake exe cache get
lake build
```

**Import the module.** The catalog entry gives the name:

```lean
import PaperLib.Analysis.Interpolation.BochnerRieszThorin
```

**Try a module without a project of your own.** Upstream's README builds a single library module
from a clone of formal-papers; this is its command with the module name swapped in:

```bash
git clone --filter=blob:none https://github.com/google-deepmind/formal-papers
cd formal-papers && bash scripts/bootstrap.sh
lake build --no-ansi -q PaperLib.Analysis.Interpolation.BochnerRieszThorin
```

**Check a result's axioms.** In the pattern upstream's README uses, with the fully qualified
declaration name from `data/results.jsonl.gz`:

```bash
printf 'import PaperLib.Analysis.Interpolation.BochnerRieszThorin\n#print axioms Interpolation.lpOfFinsupp_apply\n' | lake env lean --stdin
```

PaperLib is large: `PaperLib/Analysis` alone is 18,940 files and about 1.1 GB of source. Depend on
the prebuilt cache rather than compiling it yourself where you can.

## 5. Query the data files

`data/` holds the same information as the lists in machine-readable form. The examples below use
only the Python standard library and were run against these files; the numbers in the comments are
what they print.

| File | One row is | Useful columns or fields |
|---|---|---|
| `areas.csv` | an area | `area`, `modules`, `public_theorems`, `megatheorems` |
| `modules.csv` | a module | `module`, `title`, `public_theorems`, `megatheorems`, `megatheorem_corollaries`, `caveats`, `source_url` |
| `modules.jsonl.gz` | a module, in full | `description`, `main_sections`, `megatheorems`, `caveats`, `works`, `paperlib_imports` |
| `results.jsonl.gz` | a literature-linked group of declarations | `module`, `kind`, `relation`, `note`, `declarations`, `works` |
| `works.csv` | a cited book or paper | `id`, `authors`, `year`, `title`, `doi`, `modules_citing` |
| `megatheorems.csv` | a megatheorem | `declaration`, `title`, `module`, `sources` |
| `stats.json` | (one object) | the headline counts |
| `named_results.csv.gz` | a public theorem with a name in its docstring | `module`, `declaration`, `title`, `line`, `stated_not_proved`, `depends_on_megatheorem`, `source_url` |

A work's `id` is its DOI where it has one, and is the key that links `works.csv` to the `works`
fields of the two JSON files.

**Modules on a topic**

```python
import csv
rows = list(csv.DictReader(open("data/modules.csv", encoding="utf-8")))
hits = [r for r in rows if "interpolation" in r["title"].lower()]
print(len(hits))                      # 219
```

**The full record for one module**

```python
import gzip, json
with gzip.open("data/modules.jsonl.gz", "rt", encoding="utf-8") as fh:
    for line in fh:
        m = json.loads(line)
        if m["module"] == "PaperLib.Analysis.Interpolation.BochnerRieszThorin":
            break
print(m["title"])
print([s["heading"] for s in m["main_sections"]])   # ['Main declarations']
print([w["id"] for w in m["works"]])                # DOIs of the cited works
```

**Every declaration linked to one paper**, here Stein's 1956 paper "Interpolation of linear operators"

```python
import gzip, json
doi = "10.1090/s0002-9947-1956-0082586-0"
decls = []
with gzip.open("data/results.jsonl.gz", "rt", encoding="utf-8") as fh:
    for line in fh:
        r = json.loads(line)
        if any(w["id"] == doi for w in r["works"]):
            decls += [(r["module"], d) for d in r["declarations"]]
print(len(decls))                     # 420
```

**Modules that state or depend on a megatheorem**

```python
import csv
rows = list(csv.DictReader(open("data/modules.csv", encoding="utf-8")))
risky = [r["module"] for r in rows if int(r["megatheorems"]) or int(r["megatheorem_corollaries"])]
print(len(risky))                     # 109
```

**Named theorems by title**, each with a link to the line where it is stated

```python
import csv, gzip
with gzip.open("data/named_results.csv.gz", "rt", encoding="utf-8", newline="") as fh:
    rows = list(csv.DictReader(fh))
hits = [r for r in rows if "Riesz–Thorin" in r["title"]]
print(len(rows), len(hits))           # 62915 49
print(hits[0]["declaration"], "|", hits[0]["title"])
# opNorm_piLpCLM_le_rpow_mul_rpow | Complex Riesz–Thorin interpolation for matrices
```

`stated_not_proved` is 1 for the 103 megatheorems in this file and `depends_on_megatheorem` is 1 for
the 182 named theorems tagged as resting on one.

A script or an automated agent that needs to answer "does PaperLib already have this?" can follow
the same route: search `modules.csv` titles first, then `modules.jsonl.gz` for declaration names
and descriptions, then check `megatheorems` and `caveats` on whatever it finds before using it.

## 6. Publish the search page

`docs/` is a self-contained static site: `index.html` plus 36 JSON files in `docs/data/`.

**Locally**

```bash
python3 -m http.server --directory docs 8000
# open http://localhost:8000
```

Opening `docs/index.html` directly from disk usually does not work, because most browsers block a
page loaded from a `file://` address from fetching its data files.

**On GitHub Pages**

1. On GitHub, open the repository's **Settings**.
2. In the "Code and automation" section of the sidebar, click **Pages**.
3. Under "Build and deployment", under "Source", select **Deploy from a branch**.
4. Under "Branch", choose `main` and the `/docs` folder, then save.

The site then appears at `https://<owner>.github.io/<repository>/` after a minute or two. The
empty `docs/.nojekyll` file tells GitHub to serve the files as they are.

The page loads about 12 MB before it is usable (titles, summaries, cited works) and a further 41 MB
in the background for declaration-name and full-text search. A module's details load when you open
it. Math is rendered with KaTeX and fonts come from Google Fonts, both fetched from public CDNs; if
those are blocked the page still works and shows the TeX source instead.

Links to a view or a module use the address fragment: `#areas`, `#modules`, `#sources`,
`#megatheorems`, `#about`, `#a-Interpolation` for an area, and `#m-1234` for a module. Module numbers are
positions in this snapshot's alphabetical list, so they change when the catalog is rebuilt.

## 7. Rebuild against a newer PaperLib

One script regenerates everything from a checkout of formal-papers. It needs `git` and Python 3 with
no extra packages (it was written and run with Python 3.13), and takes about a minute. Nothing is
compiled.

```bash
git clone --depth 1 https://github.com/google-deepmind/formal-papers /tmp/formal-papers
scripts/update.sh /tmp/formal-papers
git status        # review what changed
```

The clone is large (about 168,000 files). `scripts/update.sh` replaces `results/`, `data/`,
`docs/data/`, `docs/index.html`, `RESULTS.md`, `MEGATHEOREMS.md` and the table of results inside
`README.md` (the text between its two `results-table` markers). Running it against the commit this
repository already describes reproduces the committed files byte for byte, which is a quick way to
confirm the scripts work on your machine.

Afterwards, update by hand the things the script does not touch:

- the commit hash and date in `README.md`, `NOTICE` and this file, and the counts quoted in their
  prose (the numbers table and the table of results at the top of the README are regenerated);
- the example numbers in section 5, by re-running the snippets;
- the "about 41 MB" figure in `scripts/index.template.html` and section 6, if the data has grown.

Then run the checks. They recount the data, compare the numbers quoted in the documentation with
it, and test every link in the README's table of results against the checkout:

```bash
python3 scripts/check.py /tmp/formal-papers
```

To index a different part of PaperLib, change the two `Analysis` paths at the top of
`scripts/extract.py` (`SRC` and `ANN`), and the `SRC_URL` and the `PaperLib.Analysis.` prefix in
`scripts/build.py`. The page template and the list headings also name "Analysis" and would need the
same edit.

The README table shows a few named theorems per area, chosen by `scripts/headline.py`. It ranks
docstring titles: eponymous names and the word "theorem" score up, and words that mark an auxiliary
statement (sharpness, witness, special case, corollary) score down. To change what the table shows,
edit the word lists and weights there and rerun `scripts/update.sh`.

What the scripts do, in order:

| Script | Reads | Writes |
|---|---|---|
| `scripts/extract.py` | every `.lean` file and its annotation sidecar | one JSON record per module |
| `scripts/build.py` | those records | the Markdown lists, the data exports, the page data, the README table |
| `scripts/headline.py` | the named theorems of each area | the few shown per area in the README table |
| `scripts/assemble.py` | `scripts/index.template.html` and the page metadata | `docs/index.html` |
| `scripts/check.py` | the repository and an upstream checkout | a pass or fail report |

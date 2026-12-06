# PaperLib Analysis Catalog

A catalog and list of the results in `PaperLib/Analysis`, the analysis part of
[PaperLib](https://github.com/google-deepmind/formal-papers), the shared Lean 4 library behind
Google DeepMind's formal-papers project.

This is an unofficial index. It describes the upstream repository as of commit
[`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886)
(5 December 2026) and contains no Lean source itself.

| | |
|---|---:|
| Lean modules | 18,940 |
| Areas (top-level directories and files) | 317 |
| Public theorems and lemmas | 576,404 |
| Theorems and lemmas including private helpers | 778,043 |
| Definitions, structures and classes | 102,812 |
| Lines of Lean | 18,245,413 |
| Distinct books and papers cited in the annotations | 12,470 |
| Megatheorems (stated, not proved) | 108 |
| Results tagged as depending on a megatheorem | 512 |

## What is here

| Path | Contents |
|---|---|
| [`INSTRUCTIONS.md`](INSTRUCTIONS.md) | How to find a result, judge how far to trust it, use it in Lean, query the data, publish the search page and rebuild. |
| [`RESULTS.md`](RESULTS.md) | The list of results: an index of all 317 areas, linking to one or more Markdown files per area. |
| [`results/`](results) | 457 Markdown files. Every module appears once, with its description, main declarations, literature notes and sources. |
| [`MEGATHEOREMS.md`](MEGATHEOREMS.md) | The 108 literature results that PaperLib takes as axioms, with their sources. |
| [`docs/`](docs) | A searchable catalog page (`index.html` plus its data files). |
| [`data/`](data) | The same information as CSV and gzipped JSON Lines. |
| [`scripts/`](scripts) | The scripts that produced everything above. `scripts/update.sh` reruns them against a newer PaperLib. |

The largest areas:

| Area | Modules | Public theorems | Definitions |
|---|---:|---:|---:|
| PDE | 1,823 | 47,457 | 9,470 |
| Special Functions | 925 | 24,980 | 2,699 |
| Complex | 910 | 28,757 | 4,356 |
| Fourier | 784 | 26,255 | 4,888 |
| ODE | 761 | 24,212 | 3,718 |
| Sobolev | 752 | 22,730 | 4,721 |
| Matrix | 658 | 22,658 | 2,550 |
| Harmonic Analysis | 608 | 19,297 | 4,473 |

## Read this before relying on a result

PaperLib's formalizations, documentation and annotations were generated autonomously by AI systems,
and the upstream README says its maintainers expect mistakes. Three consequences for anyone using
this catalog:

- **Proved does not mean faithful.** Lean checks each proof, but a definition or theorem statement
  can still differ from the mathematics it is named after. The titles, descriptions and literature
  notes reproduced here are the library's own claims about itself.
- **Megatheorems are not proved.** They are literature results backed by a private Lean axiom. A
  mis-stated megatheorem would not be caught by Lean, and anything tagged `megatheorem_corollary`
  inherits that risk. Entries that involve one are flagged.
- **Caveats are recorded upstream.** Where the annotation files note that a Lean definition departs
  from the textbook one (for example a function totalized to return 0 outside its domain), the
  module is flagged and the notes are in `data/modules.jsonl.gz` and on the catalog page.

Check the statement in the Lean source before citing or building on anything listed here.

## Browsing

**The list.** Start at [`RESULTS.md`](RESULTS.md). Each module entry looks like this:

> ### Gabor Analysis: The Balian–Low Theorem at Critical Sampling
> `PaperLib.Analysis.Gabor.BalianLow` · source · 11 public theorems · 0 definitions · 1,474 lines
>
> This module establishes the critical-sampling Balian–Low obstruction for Gabor frames …
>
> **Main declarations** — the declaration groups named in the module's header comment
>
> **Literature-linked results** — what the annotation files say each group of theorems formalizes
>
> **Sources** — the cited books and papers, with DOI links

**The searchable page.** `docs/` is a static site. Serve it locally:

```bash
git clone https://github.com/JosiahPark/paperlib-analysis-catalog
python3 -m http.server --directory paperlib-analysis-catalog/docs 8000
# then open http://localhost:8000
```

It can also be served by GitHub Pages from the `docs/` folder of the `main` branch. Search covers
titles, descriptions, declaration names, literature notes and cited authors, and ignores case,
accents and dash style, so `hormander` finds Hörmander and `balian-low` finds Balian–Low. The page
loads about 12 MB up front and a further 41 MB in the background for full-text search.

## Data files

| File | Rows | Contents |
|---|---:|---|
| `data/areas.csv` | 317 | Module, theorem and definition counts per area. |
| `data/modules.csv` | 18,940 | One row per module: name, title, counts, flags, source link. |
| `data/modules.jsonl.gz` | 18,940 | Full module records: description, main sections, counts, megatheorems, caveats, cited works, PaperLib imports. |
| `data/results.jsonl.gz` | 36,430 | Literature-linked records from the annotation files: kind (theorem, definition, conjecture), match relation, note, every declaration name, cited works. |
| `data/works.csv` | 12,470 | Cited books and papers with DOI links and the number of modules citing each. |
| `data/megatheorems.csv` | 108 | Megatheorem declarations, titles, modules and sources. |

Work ids in the JSON files are the DOI where one exists, and match the `id` column of
`data/works.csv`.

## Using a result in Lean

Each entry gives the module name, so the import line is, for example,
`import PaperLib.Analysis.Gabor.BalianLow`. Upstream's own template for downstream projects
(`scripts/new_work.py`) pins PaperLib like this:

```toml
[[require]]
name = "PaperLib"
git = "https://github.com/google-deepmind/formal-papers"
rev = "91adefe6461210c45db016e24d90cbff62062886"
```

That stanza is quoted from upstream and has not been built as part of this project. See the
upstream README for toolchain, cache and build instructions.

## How it was built

Nothing was compiled. The scripts read the repository as text:

1. `scripts/extract.py` reads each of the 18,940 `.lean` files and its annotation sidecar in
   `annotations/PaperLib/Analysis/`. From the Lean file it takes the header docstring (title,
   description, "Main declarations" sections), counts declarations by keyword after removing
   comments, and records `megatheorem` commands and `@[megatheorem_corollary]` tags. From the
   sidecar it takes the cited works, the per-record notes and the caveats.
2. `scripts/build.py` turns those records into the Markdown lists, the data exports and the page
   data.
3. `scripts/assemble.py` embeds the page metadata into `scripts/index.template.html`.

`scripts/update.sh` runs all three and puts the output in place:

```bash
git clone --depth 1 https://github.com/google-deepmind/formal-papers /tmp/formal-papers
scripts/update.sh /tmp/formal-papers
```

Run against the commit above, it reproduces the committed files exactly. See
[`INSTRUCTIONS.md`](INSTRUCTIONS.md) for what to update by hand afterwards.

Because the counts come from a text scan, they can differ slightly from what Lean itself would
report. "Public" means the declaration is not marked `private`. On a random sample of 400 modules
the counts agreed with an independent line-based count, and the 108 megatheorems and 512 corollary
tags match a direct search of the source.

Known gaps: 7 modules have no header docstring and 2 more have one without a title, so their titles
are derived from the file name; 2,177 modules have no "Main declarations" section, and for those
the list shows up to 40 public declaration names read from the source instead.

## License and attribution

The titles, descriptions, declaration names, notes and bibliographic records are derived from
[google-deepmind/formal-papers](https://github.com/google-deepmind/formal-papers), copyright 2026
Google LLC and the PaperLib contributors, licensed under the Apache License 2.0. This repository is
distributed under the same license; see [`LICENSE`](LICENSE) and [`NOTICE`](NOTICE) for the list of
changes. It is not affiliated with or endorsed by Google or Google DeepMind.

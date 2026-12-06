# SPDX-License-Identifier: MIT
"""Build the catalog datasets from raw/modules.jsonl.

Usage: python3 -I build.py <raw_jsonl> <out_dir> <commit_sha> <commit_date>

Writes:
  <out>/site/data/idx-NN.json, det-NN.json, works.json, meta.json   (searchable page data)
  <out>/repo/RESULTS.md, results/**, MEGATHEOREMS.md, data/**        (lists + exports)
  <out>/repo/README.table.md                                         (results table for the README)
"""
import contextlib
import csv
import gzip
import io
import json
import os
import re
import sys
import unicodedata
from collections import Counter, defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import headline  # noqa: E402  (scripts/headline.py)

RAW, OUT, SHA, SHA_DATE = sys.argv[1:5]
UPSTREAM = "https://github.com/google-deepmind/formal-papers"
SRC_URL = f"{UPSTREAM}/blob/{SHA}/PaperLib/Analysis/"
SITE = os.path.join(OUT, "site", "data")
REPO = os.path.join(OUT, "repo")
IDX_CHUNK = 1_400_000
DET_CHUNK = 1_500_000
MD_LIMIT = 280_000
SUMMARY_CAP = 700


@contextlib.contextmanager
def gz_text(path):
    """Text handle onto a gzip file with no timestamp in its header, so reruns give identical bytes."""
    with open(path, "wb") as raw, \
            gzip.GzipFile(filename="", fileobj=raw, mode="wb", compresslevel=9, mtime=0) as gz, \
            io.TextIOWrapper(gz, encoding="utf-8", newline="") as fh:
        yield fh


# Directory names that the mechanical CamelCase split renders badly.
HUMAN = {
    "AnalyticOMinimality": "Analytic O-Minimality", "CStarAlgebra": "C*-Algebra", "CStarCategory": "C*-Category",
    "CStarModelTheory": "C*-Model Theory", "GraphCStarAlgebra": "Graph C*-Algebra",
    "HilbertCStarModule": "Hilbert C*-Module", "FractionalPLaplacian": "Fractional p-Laplacian",
    "MIsometry": "m-Isometry", "MvPolynomial": "Multivariate Polynomial", "PainleveI": "Painlevé I",
    "QCalculus": "q-Calculus", "QDifference": "q-Difference", "SqrtRegularity": "Square-Root Regularity",
    "ZTransform": "Z-Transform",
}


def human(name):
    if name in HUMAN:
        return HUMAN[name]
    s = re.sub(r"(?<=[a-z0-9])(?=[A-Z])|(?<=[A-Z])(?=[A-Z][a-z])", " ", name)
    s = re.sub(r"\bC Star\b", "C*", s)
    return s


def clean(s):
    return re.sub(r"\s+", " ", s).strip()


def blocks_of(body):
    """Paragraphs and list items; list items carry a leading marker ("• " or "3. ")."""
    out = []
    cur = None
    for line in body.split("\n"):
        st = line.strip()
        if not st:
            if cur is not None:
                out.append(cur)
                cur = None
            continue
        m = re.match(r"^([*\-•]|\d+[.)])\s+(.*)$", st)
        if m:
            if cur is not None:
                out.append(cur)
            mark = m.group(1)
            cur = ("• " if mark in "*-•" else mark.rstrip(".)") + ". ") + m.group(2)
        elif cur is not None:
            cur += " " + st
        else:
            cur = st
    if cur is not None:
        out.append(cur)
    return [clean(b) for b in out if clean(b)]


def truncate(s, cap):
    if len(s) <= cap:
        return s, False
    cut = s[:cap]
    # prefer a sentence end in the last 40% of the window, else a word boundary
    k = max(cut.rfind(". "), cut.rfind("; "))
    if k > cap * 0.6:
        cut = cut[:k + 1]
    else:
        cut = cut[:cut.rfind(" ")]
    # do not cut inside an unclosed `code` or $math$ span
    for d in ("`", "$"):
        if cut.count(d) % 2 == 1:
            cut = cut[:cut.rfind(d)]
    return cut.rstrip(" ,;:(") + " …", True


def author_str(auth):
    fams = [a[0] for a in auth if a[0]]
    if not fams:
        return ""
    if len(fams) == 1:
        return fams[0]
    if len(fams) <= 4:
        return ", ".join(fams[:-1]) + " & " + fams[-1]
    return ", ".join(fams[:3]) + " et al."


def work_link(w):
    if w["doi"]:
        return "https://doi.org/" + w["doi"]
    if w["arxiv"]:
        return "https://arxiv.org/abs/" + w["arxiv"]
    u = w["uri"] or ""
    return u if u.startswith("http") else ""


REL_CODE = {"exactMatch": "e", "closeMatch": "c", "relatedMatch": "r", "narrowMatch": "n", "broadMatch": "b"}
ROLE_LETTER = {"proves": "p", "defines": "d", "exposition": "e", "states": "s", "conjectures": "c"}
KIND_LETTER = {"theorem": "t", "lemma": "t", "formalizes": "t", "conjecture": "c",
               "definition": "d", "structure": "d", "class": "d", "inductive": "d", "": "o"}


def _norm_title(t):
    t = unicodedata.normalize("NFD", t.lower())
    return re.sub(r"[^a-z0-9]+", "", "".join(ch for ch in t if not unicodedata.combining(ch)))


def merge_duplicate_works(recs):
    """Some annotation records cite a work without its DOI. Where exactly one DOI-bearing record has the same
    title, first author and year, treat them as one work. Editions with their own DOI or year stay separate."""
    seen = {}
    for r in recs:
        for w in r["ann"]["works"]:
            seen.setdefault(w["key"], w)

    def sig(w):
        fam = _norm_title(w["authors"][0][0]) if w["authors"] else ""
        return (_norm_title(w["title"]), fam, w["year"])

    by_sig = defaultdict(set)
    for k, w in seen.items():
        if w["doi"]:
            by_sig[sig(w)].add(k)
    alias = {}
    for k, w in seen.items():
        if not w["doi"] and not w["arxiv"] and w["title"] and w["year"] and w["authors"]:
            c = by_sig.get(sig(w))
            if c and len(c) == 1:
                alias[k] = next(iter(c))
    if not alias:
        return 0
    for r in recs:
        ann = r["ann"]
        merged, order = {}, []
        for w in ann["works"]:
            k = alias.get(w["key"], w["key"])
            if k in merged:
                tgt = merged[k]
                for fld in ("roles", "kinds", "rels"):
                    for a, b in w[fld].items():
                        tgt[fld][a] = tgt[fld].get(a, 0) + b
                tgt["n"] += w["n"]
            else:
                if k != w["key"]:
                    w = dict(seen[k], roles=dict(w["roles"]), kinds=dict(w["kinds"]), rels=dict(w["rels"]), n=w["n"])
                merged[k] = w
                order.append(k)
        ann["works"] = [merged[k] for k in order]
        for rec in ann["records"]:
            keys, roles = [], []
            for k, role in zip(rec["works"], rec["roles"]):
                k = alias.get(k, k)
                if k not in keys:
                    keys.append(k)
                    roles.append(role)
            rec["works"], rec["roles"] = keys, roles
    return len(alias)


def main():
    recs = [json.loads(l) for l in open(RAW, encoding="utf-8")]
    recs.sort(key=lambda r: r["path"])
    N = len(recs)
    n_merged = merge_duplicate_works(recs)
    print("duplicate cited works merged", n_merged)

    # ---------- works table (global, most-cited first) ----------
    works = {}
    wcount = Counter()
    for r in recs:
        for w in r["ann"]["works"]:
            works.setdefault(w["key"], w)
            wcount[w["key"]] += 1
    wkeys = sorted(works, key=lambda k: (-wcount[k], works[k]["title"]))
    wid = {k: i for i, k in enumerate(wkeys)}
    wrows = []
    for k in wkeys:
        w = works[k]
        wrows.append([author_str(w["authors"]), w["year"] or 0, w["title"], w["venue"], work_link(w), wcount[k]])

    def short_cite(k):
        w = works[k]
        a = author_str(w["authors"]) or (w["title"][:40] if w["title"] else "source")
        return f"{a} {w['year']}" if w["year"] else a

    # ---------- per-module derived fields ----------
    mods = []
    for i, r in enumerate(recs):
        c = r["counts"]
        p = r["private"]
        e = r["exported"]
        thm_tot = c.get("theorem", 0) + c.get("lemma", 0)
        thm_pub = e.get("theorem", 0) + e.get("lemma", 0)      # exported from the module (see extract.py)
        defs = sum(c.get(k, 0) for k in ("def", "abbrev", "structure", "class", "inductive"))
        blocks = blocks_of(r["body"])
        name = r["path"].split("/")[-1]
        title = (r["title"] or human(name)).rstrip()
        if title.endswith(".") and not title.endswith(("etc.", "al.")):
            title = title[:-1]
        first = blocks[0] if blocks else ""
        summary, cut = truncate(first, SUMMARY_CAP)
        ann = r["ann"]
        wids = [wid[w["key"]] for w in ann["works"]]
        roles = []
        for w in ann["works"]:
            letters = "".join(sorted({ROLE_LETTER.get(x, "o") for x in w["roles"]}))
            roles.append(letters)
        records = []
        for x in ann["records"]:
            records.append({
                "k": KIND_LETTER.get(x["kind"], "o"), "kind": x["kind"], "rel": x["rel"], "note": x["note"],
                "decls": x["decls"], "works": x["works"], "roles": x["roles"],
            })
        # megatheorem sources: works attached to the record naming the declaration
        mega = []
        for nm, mt in r["mega_info"]:
            srcs = []
            for x in ann["records"]:
                if any(d == nm or d.endswith("." + nm) for d in x["decls"]):
                    for wk in x["works"]:
                        if wk not in srcs:
                            srcs.append(wk)
                    break
            mega.append({"name": nm, "title": mt, "works": srcs})
        mods.append({
            "i": i, "path": r["path"], "area": r["path"].split("/")[0],
            "sub": r["path"].split("/")[1] if r["path"].count("/") >= 2 else "",
            "module": "PaperLib.Analysis." + r["path"].replace("/", "."),
            "title": title, "summary": summary, "first": first, "cut": cut, "rest": blocks[1:],
            "has_doc": r["has_doc"], "main": r["main"], "pub": r["pub"],
            "thm_pub": thm_pub, "thm_tot": thm_tot, "defs": defs, "lines": r["lines"],
            "counts": c, "private": p, "exported": e, "mega": mega, "megacor": r["megacor"],
            "caveats": ann["caveats"], "n_conj": ann["kinds"].get("conjecture", 0),
            "wids": wids, "wroles": roles, "wkeys": [w["key"] for w in ann["works"]],
            "records": records, "imports": r["imports"],
            "plib": [x[len("PaperLib."):] for x in r["paperlib_imports"]],
            "annotated_decls": ann["annotated_decls"],
            "named": r.get("named", []),
        })

    # ---------- areas ----------
    areas = []
    by_area = defaultdict(list)
    for m in mods:
        by_area[m["area"]].append(m)
    for a in sorted(by_area):
        ms = by_area[a]
        subs = Counter(m["sub"] for m in ms if m["sub"])
        areas.append({
            "name": a, "human": human(a), "n": len(ms), "start": ms[0]["i"],
            "thm_pub": sum(m["thm_pub"] for m in ms), "thm_tot": sum(m["thm_tot"] for m in ms),
            "defs": sum(m["defs"] for m in ms), "mega": sum(len(m["mega"]) for m in ms),
            "megacor": sum(len(m["megacor"]) for m in ms), "lines": sum(m["lines"] for m in ms),
            "subs": sorted(subs.items()),
        })

    totals = {
        "modules": N, "areas": len(areas),
        "thm_pub": sum(m["thm_pub"] for m in mods), "thm_tot": sum(m["thm_tot"] for m in mods),
        "defs": sum(m["defs"] for m in mods), "lines": sum(m["lines"] for m in mods),
        "instances": sum(m["counts"].get("instance", 0) for m in mods),
        "mega": sum(len(m["mega"]) for m in mods), "megacor": sum(len(m["megacor"]) for m in mods),
        "megacor_modules": sum(1 for m in mods if m["megacor"]),
        "caveats": sum(len(m["caveats"]) for m in mods),
        "caveat_modules": sum(1 for m in mods if m["caveats"]),
        "conj_modules": sum(1 for m in mods if m["n_conj"]),
        "works": len(wrows), "lit_records": sum(len(m["records"]) for m in mods),
        "tauceti_modules": sum(1 for m in mods if m["imports"].get("TauCeti")),
        "sha": SHA, "sha_date": SHA_DATE,
    }

    write_site(mods, areas, wrows, totals)
    write_repo(mods, areas, works, wkeys, wcount, totals, short_cite)
    write_named(mods)
    write_front_table(mods, areas, headline.Selector(recs))
    print(json.dumps(totals, indent=1))


# =====================================================================================
def write_chunks(prefix, rows, limit):
    """rows: list of JSON strings (one record each). Returns manifest [[file, start, count], ...]."""
    manifest = []
    buf, size, start = [], 0, 0
    def flush():
        nonlocal buf, size, start
        if not buf:
            return
        fn = f"{prefix}-{len(manifest):02d}.json"
        with open(os.path.join(SITE, fn), "w", encoding="utf-8") as fh:
            fh.write("[\n" + ",\n".join(buf) + "\n]\n")
        manifest.append([fn, start, len(buf)])
        start += len(buf)
        buf, size = [], 0
    for row in rows:
        if size + len(row.encode("utf-8")) > limit and buf:
            flush()
        buf.append(row)
        size += len(row.encode("utf-8")) + 2
    flush()
    return manifest


def dump(o):
    return json.dumps(o, ensure_ascii=False, separators=(",", ":"))


def write_site(mods, areas, wrows, totals):
    os.makedirs(SITE, exist_ok=True)
    for f in os.listdir(SITE):
        os.remove(os.path.join(SITE, f))
    idx_rows, det_rows = [], []
    for m in mods:
        idx_rows.append(dump([
            m["path"], m["title"], m["summary"], m["thm_pub"], m["thm_tot"], m["defs"], m["lines"],
            len(m["mega"]), len(m["megacor"]), len(m["caveats"]), m["n_conj"], m["wids"],
        ]))
        d = {}
        if m["cut"]:
            d["f"] = m["first"]
        if m["rest"]:
            d["b"] = m["rest"]
        if m["main"]:
            d["m"] = [[s["h"], s["items"]] for s in m["main"] if s["items"]]
        elif m["pub"]:
            d["p"] = m["pub"]
        if m["records"]:
            wk_index = {k: j for j, k in enumerate(m["wkeys"])}
            d["r"] = [[x["k"], REL_CODE.get(x["rel"], "r"), x["note"], len(x["decls"]),
                       [wk_index[k] for k in x["works"] if k in wk_index]] for x in m["records"]]
        if m["caveats"]:
            d["cv"] = [[c["d"] or "", c["t"]] for c in m["caveats"]]
        if m["mega"]:
            d["mg"] = [[g["name"], g["title"]] for g in m["mega"]]
        if m["megacor"]:
            d["mc"] = m["megacor"]
        if m["plib"]:
            d["im"] = m["plib"]
        d["ic"] = [m["imports"].get("Mathlib", 0), m["imports"].get("TauCeti", 0), m["imports"].get("PaperLib", 0)]
        d["wr"] = m["wroles"]
        c, p = m["counts"], m["private"]
        d["c"] = [c.get("theorem", 0), c.get("lemma", 0), c.get("def", 0) + c.get("abbrev", 0),
                  c.get("structure", 0) + c.get("class", 0) + c.get("inductive", 0), c.get("instance", 0),
                  m["thm_tot"] - m["thm_pub"]]
        det_rows.append(dump(d))
    idx_manifest = write_chunks("idx", idx_rows, IDX_CHUNK)
    det_manifest = write_chunks("det", det_rows, DET_CHUNK)
    with open(os.path.join(SITE, "works.json"), "w", encoding="utf-8") as fh:
        fh.write("[\n" + ",\n".join(dump(w) for w in wrows) + "\n]\n")
    megas = []
    for m in mods:
        for g in m["mega"]:
            megas.append([g["name"], g["title"], m["i"]])
    meta = {
        "totals": totals,
        "areas": [[a["name"], a["human"], a["n"], a["start"], a["thm_pub"], a["defs"], a["mega"], a["subs"]]
                  for a in areas],
        "idx": idx_manifest, "det": det_manifest, "megas": megas, "src": SRC_URL,
    }
    with open(os.path.join(OUT, "site", "meta.json"), "w", encoding="utf-8") as fh:
        fh.write(dump(meta))
    sizes = {f: os.path.getsize(os.path.join(SITE, f)) for f in sorted(os.listdir(SITE))}
    print("site files", len(sizes), "total MB", round(sum(sizes.values()) / 1e6, 1),
          "| idx MB", round(sum(v for k, v in sizes.items() if k.startswith("idx")) / 1e6, 1),
          "| det MB", round(sum(v for k, v in sizes.items() if k.startswith("det")) / 1e6, 1),
          "| works MB", round(sizes["works.json"] / 1e6, 1),
          "| meta KB", round(os.path.getsize(os.path.join(OUT, "site", "meta.json")) / 1e3, 1),
          "| largest MB", round(max(sizes.values()) / 1e6, 2))


# =====================================================================================
SPAN = re.compile(r"(`[^`]*`|\$[^$]*\$)")


def md_escape(s):
    """Escape '<' (HTML) outside code and math spans; neutralise stray table pipes."""
    parts = SPAN.split(s)
    for k in range(0, len(parts), 2):
        parts[k] = parts[k].replace("<", "&lt;")
    return "".join(parts)


REL_LABEL = {"exactMatch": "exact match", "closeMatch": "close match", "relatedMatch": "related",
             "narrowMatch": "narrower than source", "broadMatch": "broader than source"}


def module_md(m, short_cite, works):
    L = []
    L.append(f"### {md_escape(m['title'])}")
    L.append("")
    bits = [f"`{m['module']}`", f"[source]({SRC_URL}{m['path']}.lean)",
            f"{m['thm_pub']:,} public theorems", f"{m['defs']:,} definitions", f"{m['lines']:,} lines"]
    L.append(" · ".join(bits))
    flags = []
    if m["mega"]:
        flags.append(f"**{len(m['mega'])} megatheorem{'s' if len(m['mega']) != 1 else ''}** (stated, not proved)")
    if m["megacor"]:
        flags.append(f"{len(m['megacor'])} result{'s' if len(m['megacor']) != 1 else ''} depend on megatheorems")
    if m["caveats"]:
        flags.append(f"{len(m['caveats'])} formalization caveat{'s' if len(m['caveats']) != 1 else ''}")
    if m["n_conj"]:
        flags.append("states conjecture(s)")
    if flags:
        L.append("")
        L.append("Flags: " + " · ".join(flags))
    if m["first"]:
        L.append("")
        L.append(md_escape(m["first"]))
        if m["first"].rstrip().endswith(":"):
            items = []
            for b in m["rest"]:
                if b.startswith("• "):
                    items.append("- " + md_escape(b[2:]))
                elif re.match(r"^\d+\. ", b):
                    items.append(md_escape(b))
                else:
                    break
            if items:
                L.append("")
                L.extend(items)
    if m["mega"]:
        L.append("")
        L.append("**Megatheorems (literature results taken as axioms)**")
        L.append("")
        for g in m["mega"]:
            src = "; ".join(short_cite(k) for k in g["works"][:4])
            L.append(f"- `{g['name']}`" + (f" — {md_escape(g['title'])}" if g["title"] else "") + (f" [{src}]" if src else ""))
    if m["main"]:
        for s in m["main"]:
            if not s["items"]:
                continue
            L.append("")
            L.append(f"**{s['h'].strip()}**")
            L.append("")
            for it in s["items"]:
                L.append("- " + md_escape(it))
    elif m["pub"]:
        L.append("")
        L.append("**Public declarations** (extracted from source; the module docstring lists none)")
        L.append("")
        L.append(", ".join(f"`{n}`" for n in m["pub"]) + (" …" if len(m["pub"]) >= 40 else ""))
    res = [x for x in m["records"] if x["k"] in ("t", "c") and x["note"]]
    if res:
        L.append("")
        L.append("**Literature-linked results**")
        L.append("")
        for x in res[:8]:
            kind = "conjecture" if x["k"] == "c" else "theorem"
            src = "; ".join(short_cite(k) for k in x["works"][:4])
            n = len(x["decls"])
            L.append(f"- *{kind}, {REL_LABEL.get(x['rel'], x['rel'])}* — {md_escape(x['note'])}"
                     f" ({n} declaration{'s' if n != 1 else ''}" + (f"; {src}" if src else "") + ")")
        if len(res) > 8:
            L.append(f"- … {len(res) - 8} more in `data/results.jsonl.gz`")
    if m["wkeys"]:
        L.append("")
        cites = []
        for k in m["wkeys"][:10]:
            w = works[k]
            link = work_link(w)
            label = short_cite(k)
            t = md_escape(w["title"]) if w["title"] else ""
            cites.append((f"[{label}]({link})" if link else label) + (f", *{t}*" if t else ""))
        L.append("**Sources**: " + "; ".join(cites) + ("; …" if len(m["wkeys"]) > 10 else ""))
    L.append("")
    return "\n".join(L) + "\n"


def write_repo(mods, areas, works, wkeys, wcount, totals, short_cite):
    res_dir = os.path.join(REPO, "results")
    data_dir = os.path.join(REPO, "data")
    for d in (res_dir, data_dir):
        if os.path.isdir(d):
            for dp, dn, fn in os.walk(d, topdown=False):
                for f in fn:
                    os.remove(os.path.join(dp, f))
                for x in dn:
                    os.rmdir(os.path.join(dp, x))
        os.makedirs(d, exist_ok=True)

    by_area = defaultdict(list)
    for m in mods:
        by_area[m["area"]].append(m)

    index_rows = []
    n_files = 0
    for a in areas:
        ms = by_area[a["name"]]
        rendered = [(m, module_md(m, short_cite, works)) for m in ms]
        total = sum(len(t.encode("utf-8")) for _, t in rendered)
        files = []  # (relpath, label, [modules])
        if total <= MD_LIMIT:
            files.append((f"results/{a['name']}.md", None, rendered))
        else:
            # pack consecutive modules, breaking preferably at sub-area boundaries
            groups = []
            for m, t in rendered:
                key = m["sub"] or "(top level)"
                if groups and groups[-1][0] == key:
                    groups[-1][1].append((m, t))
                else:
                    groups.append((key, [(m, t)]))
            packs, cur, cur_size = [], [], 0
            for key, items in groups:
                gsize = sum(len(t.encode("utf-8")) for _, t in items)
                if gsize > MD_LIMIT:
                    if cur:
                        packs.append(cur)
                        cur, cur_size = [], 0
                    part, psize = [], 0
                    for it in items:
                        s = len(it[1].encode("utf-8"))
                        if part and psize + s > MD_LIMIT:
                            packs.append(part)
                            part, psize = [], 0
                        part.append(it)
                        psize += s
                    if part:
                        packs.append(part)
                    continue
                if cur and cur_size + gsize > MD_LIMIT:
                    packs.append(cur)
                    cur, cur_size = [], 0
                cur.extend(items)
                cur_size += gsize
            if cur:
                packs.append(cur)
            for k, pack in enumerate(packs, 1):
                first = pack[0][0]["sub"] or pack[0][0]["path"].split("/")[-1]
                last = pack[-1][0]["sub"] or pack[-1][0]["path"].split("/")[-1]
                label = first if first == last else f"{first} – {last}"
                slug = first if first == last else f"{first}--{last}"
                files.append((f"results/{a['name']}/{k:02d}-{slug}.md", label, pack))
        os.makedirs(os.path.join(REPO, "results", a["name"]), exist_ok=True) if len(files) > 1 or "/" in files[0][0][8:] else None
        for k, (rel, label, pack) in enumerate(files):
            head = [f"# {a['human']}" + (f" — {label}" if label else ""), ""]
            head.append(f"Area `PaperLib.Analysis.{a['name']}` of DeepMind's PaperLib: {a['n']:,} modules, "
                        f"{a['thm_pub']:,} public theorems, {a['defs']:,} definitions."
                        + (f" This file is part {k + 1} of {len(files)} ({len(pack):,} modules)." if len(files) > 1 else ""))
            head.append("")
            up = "../" * rel.count("/")
            head.append(f"[← All areas]({up}RESULTS.md) · snapshot of [`google-deepmind/formal-papers`]({UPSTREAM}) at "
                        f"[`{SHA[:7]}`]({UPSTREAM}/tree/{SHA}) · AI-generated formalizations — statements may diverge "
                        f"from the cited literature.")
            head.append("")
            # per-file contents
            head.append("| Module | Public theorems | Title |")
            head.append("|---|---:|---|")
            for m, _ in pack:
                anchor_name = m["path"][len(a["name"]) + 1:] if "/" in m["path"] else m["path"]
                head.append(f"| `{anchor_name}` | {m['thm_pub']:,} | {md_escape(m['title']).replace('|', '∣')} |")
            head.append("")
            path = os.path.join(REPO, rel)
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as fh:
                fh.write("\n".join(head) + "\n")
                for m, t in pack:
                    fh.write(t + "\n")
            n_files += 1
        index_rows.append((a, files))

    # ----- RESULTS.md -----
    with open(os.path.join(REPO, "RESULTS.md"), "w", encoding="utf-8") as fh:
        fh.write("# List of results — PaperLib/Analysis\n\n")
        fh.write(f"Every module of `PaperLib/Analysis` in [`google-deepmind/formal-papers`]({UPSTREAM}) "
                 f"at commit [`{SHA[:7]}`]({UPSTREAM}/tree/{SHA}) ({SHA_DATE}), grouped by area. Each linked file lists its "
                 f"modules with their main declarations, literature-linked results and sources.\n\n")
        fh.write(f"**{totals['modules']:,} modules · {totals['areas']} areas · {totals['thm_pub']:,} public theorems and lemmas "
                 f"({totals['thm_tot']:,} including private helpers) · {totals['defs']:,} definitions · "
                 f"{totals['works']:,} cited works · {totals['mega']} megatheorems** "
                 f"(see [MEGATHEOREMS.md](MEGATHEOREMS.md)).\n\n")
        fh.write("Counts come from a static scan of the Lean source text, not from a Lean build.\n\n")
        fh.write("| Area | Modules | Public theorems | Definitions | Megatheorems | Lists |\n|---|---:|---:|---:|---:|---|\n")
        for a, files in index_rows:
            if len(files) == 1:
                links = f"[{a['name']}]({files[0][0]})"
            else:
                links = " · ".join(f"[{k + 1}]({rel} \"{label}\")" for k, (rel, label, _) in enumerate(files))
            fh.write(f"| **{a['human']}**<br>`{a['name']}` | {a['n']:,} | {a['thm_pub']:,} | {a['defs']:,} | "
                     f"{a['mega'] or ''} | {links} |\n")

    # ----- MEGATHEOREMS.md -----
    with open(os.path.join(REPO, "MEGATHEOREMS.md"), "w", encoding="utf-8") as fh:
        fh.write("# Megatheorems in PaperLib/Analysis\n\n")
        fh.write("A *megatheorem* is a well-known result from the literature that PaperLib **states but does not prove**: "
                 "it is backed by a private Lean axiom, and anything tagged `@[megatheorem_corollary]` depends on one. "
                 f"There are **{totals['mega']}** in `PaperLib/Analysis`, with **{totals['megacor']}** tagged corollaries across "
                 f"{totals['megacor_modules']} modules. Because the statements are unproved, a misformulation would not be "
                 "caught by Lean.\n\n")
        cur = None
        for m in mods:
            if not m["mega"]:
                continue
            if m["area"] != cur:
                cur = m["area"]
                fh.write(f"\n## {human(cur)}\n\n")
            for g in m["mega"]:
                cites = []
                for k in g["works"][:5]:
                    w = works[k]
                    link = work_link(w)
                    cites.append(f"[{short_cite(k)}]({link})" if link else short_cite(k))
                fh.write(f"- **{md_escape(g['title']) or g['name']}** — `{g['name']}` in "
                         f"[`{m['module']}`]({SRC_URL}{m['path']}.lean)"
                         + (f". Sources: {'; '.join(cites)}" if cites else "") + "\n")

    # ----- data exports -----
    with open(os.path.join(data_dir, "areas.csv"), "w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["area", "name", "modules", "public_theorems", "all_theorems", "definitions", "megatheorems",
                    "megatheorem_corollaries", "lines"])
        for a in areas:
            w.writerow([a["name"], a["human"], a["n"], a["thm_pub"], a["thm_tot"], a["defs"], a["mega"], a["megacor"], a["lines"]])
    with open(os.path.join(data_dir, "modules.csv"), "w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["module", "area", "title", "public_theorems", "all_theorems", "definitions", "instances", "lines",
                    "megatheorems", "megatheorem_corollaries", "caveats", "conjecture_records", "cited_works",
                    "imports_tauceti", "source_url"])
        for m in mods:
            w.writerow([m["module"], m["area"], m["title"], m["thm_pub"], m["thm_tot"], m["defs"],
                        m["counts"].get("instance", 0), m["lines"], len(m["mega"]), len(m["megacor"]), len(m["caveats"]),
                        m["n_conj"], len(m["wkeys"]), m["imports"].get("TauCeti", 0), SRC_URL + m["path"] + ".lean"])
    with open(os.path.join(data_dir, "megatheorems.csv"), "w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["declaration", "title", "module", "sources", "source_url"])
        for m in mods:
            for g in m["mega"]:
                w.writerow([g["name"], g["title"], m["module"], "; ".join(short_cite(k) for k in g["works"]),
                            SRC_URL + m["path"] + ".lean"])
    with open(os.path.join(data_dir, "works.csv"), "w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["id", "authors", "year", "title", "venue", "type", "doi", "link", "modules_citing"])
        for k in wkeys:
            x = works[k]
            w.writerow([k, "; ".join((a[0] + (", " + a[1] if a[1] else "")) for a in x["authors"]), x["year"] or "",
                        x["title"], x["venue"], x["type"], x["doi"], work_link(x), wcount[k]])
    with gz_text(os.path.join(data_dir, "modules.jsonl.gz")) as fh:
        for m in mods:
            fh.write(json.dumps({
                "module": m["module"], "area": m["area"], "title": m["title"], "has_module_doc": m["has_doc"],
                "description": [m["first"]] + m["rest"] if m["first"] else [],
                "main_sections": [{"heading": s["h"], "items": s["items"]} for s in m["main"]],
                "public_declarations_sample": m["pub"] if not m["main"] else [],
                "counts": m["counts"], "exported_counts": m["exported"], "marked_private_counts": m["private"],
                "lines": m["lines"],
                "megatheorems": [{"declaration": g["name"], "title": g["title"], "works": g["works"]} for g in m["mega"]],
                "megatheorem_corollaries": m["megacor"],
                "caveats": [{"declaration": c["d"], "text": c["t"]} for c in m["caveats"]],
                "works": [{"id": k, "roles": r} for k, r in zip(m["wkeys"], m["wroles"])],
                "paperlib_imports": ["PaperLib." + x for x in m["plib"]],
                "import_counts": m["imports"], "source_url": SRC_URL + m["path"] + ".lean",
            }, ensure_ascii=False) + "\n")
    with gz_text(os.path.join(data_dir, "results.jsonl.gz")) as fh:
        for m in mods:
            for x in m["records"]:
                fh.write(json.dumps({
                    "module": m["module"], "kind": x["kind"] or None, "relation": x["rel"], "note": x["note"],
                    "declarations": x["decls"], "works": [{"id": k, "role": r} for k, r in zip(x["works"], x["roles"])],
                }, ensure_ascii=False) + "\n")
    sizes = {}
    for dp, dn, fn in os.walk(REPO):
        for f in fn:
            sizes[os.path.relpath(os.path.join(dp, f), REPO)] = os.path.getsize(os.path.join(dp, f))
    md = {k: v for k, v in sizes.items() if k.startswith("results/")}
    print("repo: result files", len(md), "MB", round(sum(md.values()) / 1e6, 1), "largest KB",
          round(max(md.values()) / 1e3), "| data:", {k: round(v / 1e6, 2) for k, v in sizes.items() if k.startswith("data/")})


# =====================================================================================
def md_cell(s):
    """Escape Markdown outside code and math spans so a title is safe as link text in a table cell."""
    parts = SPAN.split(s)
    for k in range(0, len(parts), 2):
        parts[k] = re.sub(r"([\\*_\[\]~])", r"\\\1", parts[k]).replace("<", "&lt;")
    return "".join(parts)


def plain_title(t):
    """Title for the README table: simple TeX as Unicode, because GitHub leaves TeX in link text untouched."""
    return headline.detex(t) or t


def write_named(mods):
    """Every public theorem whose docstring gives it a bold name, with a link to its source line."""
    n = 0
    with gz_text(os.path.join(REPO, "data", "named_results.csv.gz")) as fh:
        w = csv.writer(fh)
        w.writerow(["module", "declaration", "kind", "title", "line", "stated_not_proved", "depends_on_megatheorem",
                    "source_url"])
        for m in mods:
            megacor = set(m["megacor"])
            for kw, name, title, line, priv, mc, _rest in m["named"]:
                if priv or kw not in ("theorem", "lemma", "megatheorem"):
                    continue
                w.writerow([m["module"], name, kw, headline.tidy(title), line, int(kw == "megatheorem"),
                            int(bool(mc) or name in megacor), f"{SRC_URL}{m['path']}.lean#L{line}"])
                n += 1
    print("named results exported", n)
    return n


def write_stats(mods, areas, n_named):
    """The numbers table at the top of the README, so that update.sh keeps it in step with the data."""
    works = set(k for m in mods for k in m["wkeys"])
    rows = [
        ("Lean modules", len(mods)),
        ("Areas (top-level directories and files)", len(areas)),
        ("Public theorems and lemmas", sum(m["thm_pub"] for m in mods)),
        ("of which named in their docstring", n_named),
        ("Theorems and lemmas including private ones", sum(m["thm_tot"] for m in mods)),
        ("Definitions, structures and classes", sum(m["defs"] for m in mods)),
        ("Lines of Lean", sum(m["lines"] for m in mods)),
        ("Distinct books and papers cited in the annotations", len(works)),
        ("Megatheorems (stated, not proved)", sum(len(m["mega"]) for m in mods)),
        ("Results tagged as depending on a megatheorem", sum(len(m["megacor"]) for m in mods)),
    ]
    with open(os.path.join(REPO, "README.stats.md"), "w", encoding="utf-8") as fh:
        fh.write("| | |\n|---|---:|\n" + "".join(f"| {k} | {v:,} |\n" for k, v in rows))
    with open(os.path.join(REPO, "data", "stats.json"), "w", encoding="utf-8") as fh:
        json.dump({k: v for k, v in rows}, fh, ensure_ascii=False, indent=1)


def write_front_table(mods, areas, sel):
    by_area = defaultdict(list)
    for m in mods:
        by_area[m["area"]].append(m)
    n_named = sum(1 for m in mods for x in m["named"] if not x[4] and x[0] in ("theorem", "lemma"))
    write_stats(mods, areas, n_named)
    rows, n_picks, n_mega_rows, n_title_rows = [], 0, 0, 0
    for a in sorted(areas, key=lambda a: a["human"].lower()):
        ms = by_area[a["name"]]
        target = f"results/{a['name']}.md" if os.path.isfile(os.path.join(REPO, "results", a["name"] + ".md")) \
            else f"results/{a['name']}"
        picks = sel.pick(a["name"], a["n"])
        cells = []
        for c in picks:
            cells.append(f"[{md_cell(plain_title(c['title']))}]({SRC_URL}{c['path']}.lean#L{c['line']})")
        n_picks += len(picks)
        if not cells:
            megas = [(m, g) for m in ms for g in m["mega"]]
            if megas:
                for m, g in megas[:2]:
                    line = next((x[3] for x in m["named"] if x[0] == "megatheorem" and x[1] == g["name"]), None)
                    url = f"{SRC_URL}{m['path']}.lean" + (f"#L{line}" if line else "")
                    cells.append(f"[{md_cell(plain_title(headline.tidy(g['title'])) or g['name'])}]({url}) ‡")
                n_mega_rows += 1
            else:
                m = max(ms, key=lambda m: (m["thm_pub"], -m["i"]))
                cells.append(f"[{md_cell(plain_title(headline.tidy(m['title'])))}]({SRC_URL}{m['path']}.lean) *(module)*")
                n_title_rows += 1
        rows.append(f"| [**{a['human']}**]({target}) | {a['n']:,} | {a['thm_pub']:,} | " + "<br>".join(cells) + " |")
    L = []
    L.append(f"One row per area of `PaperLib.Analysis`, {len(areas)} in all. The area name links to its full list of "
             f"modules and results.")
    L.append("")
    L.append(f"**Named results** shows up to five theorems per area, {n_picks:,} in total, each linked to its Lean "
             f"statement at the indexed commit. They are drawn from the {n_named:,} public theorems that PaperLib's own "
             f"docstrings give a name to. All of those, with source links, are in "
             f"[`data/named_results.csv.gz`](data/named_results.csv.gz).")
    L.append("")
    L.append("How to read the selection:")
    L.append("")
    L.append("- **It is automatic.** A script ranks the docstring titles, preferring eponymous theorems to auxiliary "
             "statements such as sharpness witnesses and special cases, and spreads the picks across an area's modules "
             "([`scripts/headline.py`](scripts/headline.py)). It is a sample of what an area contains, not a ranking "
             "by importance.")
    L.append("- **The names are PaperLib's.** Whether a Lean statement matches the classical theorem of that name "
             "has not been checked. Follow the link and read the statement.")
    L.append("- **Listed theorems are proved in Lean** and are not tagged as depending on a megatheorem, with one "
             f"exception: {n_mega_rows} area{'s' if n_mega_rows != 1 else ''} with no qualifying named theorem "
             f"show{'' if n_mega_rows != 1 else 's'} a megatheorem instead, marked ‡, which is stated without proof. "
             f"{n_title_rows} area{'s' if n_title_rows != 1 else ''} with neither show{'' if n_title_rows != 1 else 's'} "
             "the title of a module instead, marked *(module)*.")
    L.append("")
    L.append("| Area | Modules | Public theorems | Named results |")
    L.append("|---|---:|---:|---|")
    L.extend(rows)
    with open(os.path.join(REPO, "README.table.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(L) + "\n")
    print("front table: rows", len(rows), "| picks", n_picks, "| megatheorem rows", n_mega_rows, "| title rows",
          n_title_rows, "| KB", round(os.path.getsize(os.path.join(REPO, "README.table.md")) / 1e3, 1))


if __name__ == "__main__":
    main()

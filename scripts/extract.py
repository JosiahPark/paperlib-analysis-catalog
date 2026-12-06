# SPDX-License-Identifier: MIT
"""Extract module-level metadata from PaperLib/Analysis (read-only over the cloned repo).

Usage: python3 -I extract.py <repo_root> <out_jsonl>
"""
import json
import os
import re
import sys
from multiprocessing import Pool

REPO = sys.argv[1]
OUT = sys.argv[2]
SRC = os.path.join(REPO, "PaperLib", "Analysis")
ANN = os.path.join(REPO, "annotations", "PaperLib", "Analysis")

TOK = re.compile(r"/-|-/")
MODS = r"(?:private|protected|noncomputable|public|nonrec|unsafe|partial|scoped|local)"
DECL = re.compile(
    r"^(?P<attrs>(?:@\[[^\]]*\]\s*)*)(?P<mods>(?:" + MODS + r"\s+)*)"
    r"(?P<kw>megatheorem|theorem|lemma|def|abbrev|structure|class|inductive|instance|axiom|opaque)\b[ \t]*(?P<name>[^\s:({\[]*)",
    re.M,
)
# Scope openers and closers. Every PaperLib file is a `module`, where declarations are private to the file
# unless marked `public` or placed inside a `public section` (and not marked `private` there).
SCOPE = re.compile(
    r"^(?:@\[[^\]]*\]\s*)*(?P<pub>public\s+)?(?:(?:noncomputable|meta)\s+)*(?P<open>section|namespace|mutual)\b"
    r"|^(?P<close>end)\b", re.M)


def exported_flags(code):
    """For each DECL match in comment-stripped code, in order: (match, exported?)."""
    events = [(m.start(), 0, m) for m in SCOPE.finditer(code)] + [(m.start(), 1, m) for m in DECL.finditer(code)]
    events.sort(key=lambda e: (e[0], e[1]))
    stack = []
    out = []
    for _pos, kind, m in events:
        if kind == 0:
            if m.group("close"):
                if stack:
                    stack.pop()
            else:
                inherited = stack[-1] if stack else False
                stack.append(inherited or (m.group("open") == "section" and bool(m.group("pub"))))
        else:
            mods = m.group("mods")
            in_public = stack[-1] if stack else False
            out.append((m, "public" in mods.split() or (in_public and "private" not in mods.split())))
    return out


HDR = re.compile(r"\s*(?P<attrs>(?:@\[[^\]]*\]\s*)*)(?P<mods>(?:" + MODS + r"\s+)*)"
                 r"(?P<kw>megatheorem|theorem|lemma|def|abbrev|structure|class|inductive|instance)\b[ \t]*(?P<name>[^\s:({\[]*)")
BOLD = re.compile(r"\s*\*\*(.+?)\*\*", re.S)


def named_decls(text):
    """Declarations whose docstring opens with a bold title: [kw, name, title, line, private, megacor, rest].

    The caller replaces the `private` flag with "not exported" once scopes are known.
    """
    out = []
    pos = 0
    line = 1
    last = 0
    while True:
        i = text.find("/--", pos)
        if i < 0:
            break
        j = text.find("-/", i + 3)
        if j < 0:
            break
        m = HDR.match(text, j + 2)
        if m:
            b = BOLD.match(text, i + 3, j)
            if b and len(b.group(1)) <= 220:
                k = m.start("kw")
                line += text.count("\n", last, k)
                last = k
                out.append([m.group("kw"), m.group("name").rstrip("."), clean(b.group(1)), line,
                            "private" in m.group("mods"), "megatheorem_corollary" in m.group("attrs"),
                            clean(text[b.end():j])[:300]])
        pos = j + 2
    return out


HEAD = re.compile(r"^[ \t]*(#{1,4})[ \t]+(.*?)[ \t]*$", re.M)
BTICK = re.compile(r"`([^`\n]+)`")


def strip_comments(text):
    """Remove (nested) block comments and line comments, keeping line structure."""
    out = []
    depth = 0
    pos = 0
    for m in TOK.finditer(text):
        if m.group() == "/-":
            if depth == 0:
                out.append(text[pos:m.start()])
            depth += 1
        else:
            if depth > 0:
                depth -= 1
                if depth == 0:
                    pos = m.end()
    if depth == 0:
        out.append(text[pos:])
    code = "".join(out)
    return re.sub(r"--[^\n]*", "", code)


def _doc_blocks(text):
    pos = 0
    while True:
        i = text.find("/-!", pos)
        if i < 0:
            return
        depth = 0
        end = len(text)
        close = len(text)
        for m in TOK.finditer(text, i):
            if m.group() == "/-":
                depth += 1
            else:
                depth -= 1
                if depth == 0:
                    end = m.start()
                    close = m.end()
                    break
        yield i, text[i + 3:end]
        pos = close


H1 = re.compile(r"^[ \t]*#[ \t]+\S", re.M)
DECL_START = re.compile(r"^(?:@\[|private |protected |noncomputable |public |theorem |lemma |def |abbrev |structure |class |inductive |instance |megatheorem )", re.M)


def module_doc(text):
    first_decl = DECL_START.search(text)
    limit = first_decl.start() if first_decl else len(text)
    first = None
    for k, (i, block) in enumerate(_doc_blocks(text)):
        if k == 0:
            first = (i, block)
        if H1.search(block):
            # a level-1 heading marks the module docstring (accept the first one)
            return block
        if k >= 3:
            break
    if first is None:
        return None
    i, block = first
    # a first block that is only a section header (e.g. "### Polar cone") is not a module doc
    if re.match(r"\s*#{2,4}[ \t]+[^\n]*\s*$", block):
        return None
    return block


def clean(s):
    return re.sub(r"\s+", " ", s).strip()


def split_items(block):
    """Split a docstring section into bullet / numbered items (joined continuation lines)."""
    items = []
    cur = None
    for line in block.split("\n"):
        st = line.strip()
        if not st:
            if cur is not None:
                items.append(cur)
                cur = None
            continue
        if re.match(r"^([*\-•]|\d+[.)])\s+", st):
            if cur is not None:
                items.append(cur)
            cur = re.sub(r"^([*\-•]|\d+[.)])\s+", "", st)
        elif cur is not None:
            cur += " " + st
        else:
            cur = st
    if cur is not None:
        items.append(cur)
    return [clean(x) for x in items if clean(x)]


def parse_doc(doc):
    res = {"title": None, "body": "", "main": [], "sections": []}
    if doc is None:
        return res
    heads = [(m.start(), m.end(), len(m.group(1)), m.group(2)) for m in HEAD.finditer(doc)]
    # title = first level-1 heading (else first heading)
    title_idx = None
    for k, h in enumerate(heads):
        if h[2] == 1:
            title_idx = k
            break
    if title_idx is None and heads:
        title_idx = 0
    if title_idx is None:
        res["body"] = doc.strip()
        return res
    res["title"] = clean(heads[title_idx][3])
    # body: from end of title to next heading of level <= 2
    nxt = len(doc)
    for h in heads[title_idx + 1:]:
        if h[2] <= 2:
            nxt = h[0]
            break
    res["body"] = doc[heads[title_idx][1]:nxt].strip()
    # sections (level 2)
    l2 = [h for h in heads[title_idx + 1:] if h[2] <= 2]
    for k, h in enumerate(l2):
        end = l2[k + 1][0] if k + 1 < len(l2) else len(doc)
        name = clean(h[3])
        block = doc[h[1]:end]
        res["sections"].append(name)
        if re.match(r"(?i)main\b", name):
            res["main"].append({"h": name, "items": split_items(block)})
    return res


def load_ann(path):
    works = {}
    order = []
    caveats = []
    kinds = {}
    n = 0
    decls = set()
    records = []
    if not os.path.exists(path):
        return None
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line:
                continue
            try:
                r = json.loads(line)
            except Exception:
                continue
            n += 1
            k = r.get("kind") or "unspecified"
            kinds[k] = kinds.get(k, 0) + 1
            objs = r.get("object", [])
            names = []
            for o in objs:
                loc = o.get("location") or {}
                d = loc.get("declaration")
                if d:
                    names.append(d)
                    decls.add(d)
                for j in o.get("junk") or []:
                    caveats.append({"d": d, "t": clean(str(j))})
            rec_keys = []
            rec_roles = []
            for s in r.get("subject", []):
                c = s.get("citation") or {}
                ids = s.get("identifiers") or {}
                doi = (ids.get("doi") or c.get("DOI") or "").lower().strip()
                arx = (ids.get("arxiv") or "").strip()
                title = clean(c.get("title") or "")
                yr = None
                try:
                    yr = c["issued"]["date-parts"][0][0]
                except Exception:
                    pass
                auth = []
                for a in c.get("author") or []:
                    fam = a.get("family") or a.get("literal") or ""
                    giv = a.get("given") or ""
                    auth.append([clean(fam), clean(giv)])
                key = doi or arx or (re.sub(r"[^a-z0-9]+", "", title.lower()) + str(yr or ""))
                if not key:
                    key = s.get("uri") or c.get("id") or ""
                if not key:
                    continue
                w = works.get(key)
                if w is None:
                    w = {
                        "key": key, "title": title, "authors": auth, "year": yr, "doi": doi, "arxiv": arx,
                        "uri": s.get("uri") or "", "type": c.get("type") or "",
                        "venue": clean(c.get("container-title") or c.get("publisher") or ""),
                        "roles": {}, "kinds": {}, "rels": {}, "n": 0,
                    }
                    works[key] = w
                    order.append(key)
                role = s.get("role") or "cited"
                if key not in rec_keys:
                    rec_keys.append(key)
                    rec_roles.append(role)
                w["roles"][role] = w["roles"].get(role, 0) + 1
                w["kinds"][k] = w["kinds"].get(k, 0) + 1
                rel = r.get("relation") or ""
                w["rels"][rel] = w["rels"].get(rel, 0) + 1
                w["n"] += 1
            if names:
                records.append({"kind": r.get("kind") or "", "rel": r.get("relation") or "",
                                "note": clean(r.get("note") or ""), "decls": names,
                                "works": rec_keys, "roles": rec_roles})
    return {"n": n, "kinds": kinds, "works": [works[k] for k in order], "caveats": caveats,
            "annotated_decls": len(decls), "records": records}


def process(rel):
    path = os.path.join(SRC, rel)
    with open(path, encoding="utf-8", errors="replace") as fh:
        text = fh.read()
    doc = module_doc(text)
    pd = parse_doc(doc)
    code = strip_comments(text)
    counts = {}
    private = {}
    mega = []
    megacor = []
    axioms = []
    pub = []
    exported = {}
    exported_names = set()
    for m, is_exported in exported_flags(code):
        kw = m.group("kw")
        name = m.group("name").rstrip(".")
        counts[kw] = counts.get(kw, 0) + 1
        is_private = "private" in m.group("mods")
        if is_private:
            private[kw] = private.get(kw, 0) + 1
        if is_exported:
            exported[kw] = exported.get(kw, 0) + 1
            exported_names.add((kw, name))
            if name and kw in ("theorem", "megatheorem", "def", "structure", "class", "inductive", "abbrev") and len(pub) < 40:
                pub.append(name)
        attrs = m.group("attrs")
        if "megatheorem_corollary" in attrs:
            megacor.append(name)
        if kw == "megatheorem":
            mega.append(name)
        if kw == "axiom":
            axioms.append(name)
    mega_info = []
    for m in re.finditer(r"^megatheorem[ \t]+([^\s:({\[]+)", text, re.M):
        j = text.rfind("-/", 0, m.start())
        title = ""
        if j >= 0 and text[j + 2:m.start()].strip() == "" or (j >= 0 and re.fullmatch(r"\s*(@\[[^\]]*\]\s*)*", text[j + 2:m.start()])):
            i0 = text.rfind("/--", 0, j)
            if i0 >= 0:
                ds = text[i0 + 3:j]
                b = re.search(r"\*\*(.+?)\*\*", ds, re.S)
                if b:
                    title = clean(b.group(1)).rstrip(".:")
                else:
                    title = clean(ds.split(". ")[0])[:160]
        nm = m.group(1).rstrip(".")
        if nm in mega and all(x[0] != nm for x in mega_info):
            mega_info.append([nm, title])
    imports = re.findall(r"^(?:public\s+)?(?:meta\s+)?import\s+(\S+)", code, re.M)
    imp = {"Mathlib": 0, "PaperLib": 0, "TauCeti": 0, "Cslib": 0, "other": 0}
    plib = []
    for i in imports:
        root = i.split(".")[0]
        if root in imp:
            imp[root] += 1
        else:
            imp["other"] += 1
        if root == "PaperLib":
            plib.append(i)
    names = []
    seen = set()
    for sec in pd["main"]:
        for it in sec["items"]:
            for nm in BTICK.findall(it):
                if nm not in seen:
                    seen.add(nm)
                    names.append(nm)
    ann = load_ann(os.path.join(ANN, rel[:-5] + ".jsonl"))
    return {
        "path": rel[:-5],
        "lines": text.count("\n") + 1,
        "bytes": len(text.encode("utf-8")),
        "has_doc": doc is not None,
        "title": pd["title"],
        "body": pd["body"],
        "main": pd["main"],
        "sections": pd["sections"],
        "names": names,
        "counts": counts,
        "private": private,
        "exported": exported,
        "mega": mega,
        "megacor": megacor,
        "pub": pub,
        "mega_info": mega_info,
        "axioms": axioms,
        "imports": imp,
        "paperlib_imports": plib,
        "sorry": len(re.findall(r"\bsorry\b", code)),
        "named": [x[:4] + [(x[0], x[1]) not in exported_names] + x[5:] for x in named_decls(text)],
        "ann": ann,
    }


def main():
    rels = []
    for dp, dn, fn in os.walk(SRC):
        for f in fn:
            if f.endswith(".lean"):
                rels.append(os.path.relpath(os.path.join(dp, f), SRC))
    rels.sort()
    with Pool(os.cpu_count() or 4) as pool, open(OUT, "w", encoding="utf-8") as out:
        for k, rec in enumerate(pool.imap(process, rels, chunksize=64)):
            out.write(json.dumps(rec, ensure_ascii=False) + "\n")
    print("modules", len(rels))


if __name__ == "__main__":
    main()

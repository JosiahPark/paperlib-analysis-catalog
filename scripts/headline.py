# SPDX-License-Identifier: MIT
"""Pick headline results per area from the library's own named theorems.

A "named theorem" is a public `theorem`/`lemma` whose docstring opens with a bold title, for example
`/-- **Toeplitz–Hausdorff convexity theorem**: ...`. This module scores those titles and selects a few
per area for the README table. The scoring is a heuristic that prefers eponymous results
("Rellich–Kondrachov", "Lidskii's trace theorem") over auxiliary statements (sharpness witnesses,
special cases, restatements). It never looks at the mathematics: it ranks titles, nothing more.

Input records (one per module):
  {"path": "Interpolation/BochnerRieszThorin", "title": <module title>, "megacor": [names],
   "named": [[kw, name, title, line, is_private, is_megacor, rest], ...],
   "ann": {"records": [{"kind","rel","roles","decls"}, ...]}}
"""
import collections
import math
import re

WORD = re.compile(r"[A-Za-zÀ-ÖØ-öø-ÿĀ-ž]+(?:['’][a-z]+)?")
COMP = re.compile(r"[A-ZÀ-ÖØ-Þ][a-zà-öø-ÿā-ž'’]+(?:\s?(?:–|--|-)\s?[A-ZÀ-ÖØ-Þ][a-zà-öø-ÿā-ž'’]+)+")
POSS = re.compile(r"\b([A-ZÀ-ÖØ-Þ][a-zà-öø-ÿā-ž]+)['’]s?\s")
# adjectival eponyms ("Laplacian", "Euclidean") name objects, not results; surnames ending the same way are kept
ADJ_SET = set(
    "Laplacian Hessian Jacobian Gaussian Hamiltonian Lagrangian Euclidean Abelian Hermitian Riemannian Wronskian "
    "Lorentzian Cartesian Eulerian Newtonian Boolean Archimedean Pythagorean Gramian Grassmannian Lipschitzian "
    "Markovian Bayesian Fuchsian Kleinian Noetherian Artinian Hölderian Casoratian Pfaffian Stokesian Maxwellian "
    "Hookean Galilean Minkowskian Finslerian Kählerian Tauberian Hadamardian Sobolevian Banachian Hilbertian "
    "Poissonian Dirichletian Lyapunovian Jordanian Kroneckerian Hankelian Toeplitzian".split())


class _Adj:
    @staticmethod
    def search(w):
        return w in ADJ_SET


ADJ = _Adj()
NOUN_T = re.compile(r"\btheorems?\b", re.I)
NOUN_O = re.compile(
    r"\b(inequalit(y|ies)|lemma|criterion|principle|formula|identit(y|ies)|bounds?|estimates?|decomposition|"
    r"characteri[sz]ation|classification|duality|dichotomy|alternative|rigidity|law|test|trichotomy|correspondence|"
    r"representation|factori[sz]ation|interpolation|embedding|compactness|uniqueness|existence|regularity|"
    r"well-posedness|isomorphism|equivalence|expansion|asymptotics)\b", re.I)
# words that mark a statement as auxiliary rather than the result itself
NEG = re.compile(
    r"\b(sharpness|witness(es)?|non-?vacuity|vacuity|vacuous|counterexamples?|failure|fails?|sanity|examples?|"
    r"auxiliary|helper|technical|base case|special case|cases?|unfolding|definitional|restatement|reformulat\w+|"
    r"wrapper|bridge|speciali[sz]\w+|corollar(y|ies)|consequences?|variant|version|toy|trivial|degenerate|step|"
    r"part|half|direction|necessity|sufficiency|necessary|sufficient|concrete|instance|negative|strictness|"
    r"non-?example|unconditional|standard[- ]axiom\w*|axioms?|lean|placeholder|stub|skeleton|interface|packag\w+|"
    r"bundled|alias|restated|recalled|transport\w*|lift(ed|ing)?|pullback|compatib\w+|measurab\w+|integrab\w+|"
    r"continuity of|well-defined\w*|totali[sz]\w+|junk|refutation|converse|forward|backward|one-sided|two-sided|"
    r"weak form|strong form|upgrade)\b", re.I)
# "Gilbarg–Trudinger Lemma 14.16", "Eq. (9.34.3)", "Stage 2": a pointer into a book, not a name
REFSTYLE = re.compile(r"\b(Theorem|Lemma|Proposition|Corollary|Eq\.?|Equation|Section|Stage|Step|Chapter)\s*\(?\d")
DANGLING = re.compile(r"\b(under|of|for|on|in|with|the|a|an|to|by|and|or|via|at|from|as|is|that|when|if)$", re.I)
TRANSPARENT = re.compile(r"^(the|classical|a|an)\s+", re.I)
COMMON_PARTS = set(
    "Space Spaces Valued Type Dimensional Order Form Norm Free Like Based Weighted Time Scale Point Wise Sided Step "
    "Stage Level Rank Parameter Variable Dependent Independent Invariant Equivariant Preserving Domain Operator "
    "Function Functional Value Values Boundary Interior Energy Mass Field Fields Phase State Mode Kernel Measure "
    "Class Set Group Algebra Module Limit Sum Product Integral Series Transform Method Scheme Problem Equation "
    "System Systems Finite Infinite Higher Lower Upper First Second Third One Two Three Four Almost Everywhere "
    "Non Semi Quasi Pseudo Sub Super Self Co Multi Uni Bi Tri Pre Post Anti Local Global Weak Strong Sharp Exact "
    "Matrix Vector Tensor Scalar Real Complex Linear Nonlinear Convex Concave Smooth Analytic Discrete Continuous "
    "Heat Gamma Beta Shifted Modified Orthogonal Slip Mean Trace Graph Wave Flow Shock Curl Div Grad Top Degree".split())
STOP_HARD = set(
    "The A An Of For On In And With Without Via Under Over From To By At As Is Are Its Their This That These Those "
    "If Then Type Prop Set Fin Nat Real Complex Lean Mathlib Theorem Lemma Corollary Proposition Section Chapter "
    "Eq Equation Remark Definition".split())
# eponyms that mostly name objects ("Sobolev space", "Fourier transform"): fine inside a compound
# ("Hilbert–Schmidt") or as a possessive ("Hilbert's"), but not a headline signal standing alone
SOFT = set(
    "Fourier Laplace Sobolev Hilbert Banach Lipschitz Borel Lebesgue Schwartz Hölder Holder Riemann Euclid "
    "Dirichlet Neumann Robin Taylor Gauss Cauchy Hermite Legendre Jacobi Laguerre Chebyshev Bessel Lagrange "
    "Hamilton Newton Stokes Poisson Besov Orlicz Lorentz Hardy Bergman Fock Dirac Schrödinger Volterra Fredholm "
    "Toeplitz Hankel Mellin Zak Gabor Wigner Weyl Radon Stieltjes Bochner Fréchet Frechet Gâteaux Gateaux "
    "Carathéodory Minkowski Hausdorff Kolmogorov Markov Wiener Itô Lie Clifford Grassmann Stiefel Kähler Kahler "
    "Finsler Darboux Frobenius Kronecker Schur Jordan Gram Vandermonde Wronski Bernoulli Euler Stirling Catalan "
    "Fibonacci Bell Pochhammer Heaviside Kummer Whittaker Airy Struve Lommel Meijer Mathieu Lamé Heun Painlevé "
    "Riccati Abel Liouville Sturm Floquet Lyapunov Hopf Morse Nash Navier Boltzmann Vlasov Maxwell Helmholtz "
    "Klein Gordon Korteweg Burgers Kuramoto Ginzburg Landau Allen Cahn Monge Ampère Ampere Stefan Darcy Brinkman "
    "Oseen Leray Hodge Rham Killing Ricci Bianchi Levi Civita Christoffel Cartan Chern Betti Hurwitz Riesz "
    "Calderón Zygmund Muckenhoupt Marcinkiewicz Morrey Campanato Triebel Lizorkin Nikolskii Carleson Blaschke "
    "Nevanlinna Schwarz Pick Koebe Bieberbach Loewner Löwner Teichmüller Beltrami Cayley Möbius Mobius".split())


GREEK = dict(alpha="α", beta="β", gamma="γ", delta="δ", epsilon="ε", varepsilon="ε", zeta="ζ", eta="η", theta="θ",
             vartheta="ϑ", iota="ι", kappa="κ", mu="μ", nu="ν", xi="ξ", pi="π", rho="ρ", sigma="σ", tau="τ",
             upsilon="υ", phi="φ", varphi="φ", chi="χ", psi="ψ", omega="ω", Gamma="Γ", Delta="Δ", Theta="Θ", Xi="Ξ",
             Pi="Π", Sigma="Σ", Phi="Φ", Psi="Ψ", Omega="Ω")
GREEK["lambda"] = "λ"
GREEK["Lambda"] = "Λ"
SYMBOL = {"ell": "ℓ", "infty": "∞", "le": "≤", "leq": "≤", "ge": "≥", "geq": "≥", "times": "×", "cdot": "·",
          "to": "→", "in": "∈", "subset": "⊂", "subseteq": "⊆", "cap": "∩", "cup": "∪", "partial": "∂",
          "nabla": "∇", "pm": "±", "neq": "≠", "ne": "≠", "sim": "∼", "approx": "≈", "otimes": "⊗", "oplus": "⊕",
          "wp": "℘", "hbar": "ℏ", "ldots": "…", "dots": "…", "cdots": "⋯", "circ": "∘", "ast": "*", "star": "⋆",
          "log": "log", "exp": "exp", "sin": "sin", "cos": "cos", "ln": "ln", "det": "det", "dim": "dim",
          "max": "max", "min": "min", "sup": "sup", "inf": "inf", "lim": "lim", "quad": " ", "colon": ":"}
BLACKBOARD = dict(R="ℝ", C="ℂ", N="ℕ", Z="ℤ", Q="ℚ", T="𝕋", K="𝕂", H="ℍ", S="𝕊", D="𝔻", F="𝔽", P="ℙ", E="𝔼")
SUP = dict(zip("0123456789+-=()nipkd", "⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻⁼⁽⁾ⁿⁱᵖᵏᵈ"))
SUP["*"] = "*"          # C^* reads best as C*
SUB = dict(zip("0123456789+-=()aeoxhklmnpstijruv", "₀₁₂₃₄₅₆₇₈₉₊₋₌₍₎ₐₑₒₓₕₖₗₘₙₚₛₜᵢⱼᵣᵤᵥ"))
WRAPPERS = r"\\(?:mathrm|mathcal|mathbf|mathfrak|mathscr|mathsf|operatorname|text|textrm|overline|widehat|widetilde|hat|tilde|bar|boldsymbol)\{([^{}]*)\}"


def _script(table, mark):
    def sub(m):
        body = m.group(1) if m.group(1) is not None else m.group(2)
        body = body.replace(" ", "")
        if body and all(ch in table for ch in body):
            return "".join(table[ch] for ch in body)
        return mark + (body if len(body) == 1 else "(" + body + ")")
    return sub


def _detex_span(m):
    t = m.group(1)
    t = re.sub(r"\\mathbb\{([A-Za-z])\}", lambda x: BLACKBOARD.get(x.group(1), x.group(1)), t)
    for _ in range(3):
        t = re.sub(WRAPPERS, r"\1", t)
    t = re.sub(r"\\[tdc]?frac\{([^{}]*)\}\{([^{}]*)\}", r"\1/\2", t)
    t = re.sub(r"\\([A-Za-z]+)", lambda x: GREEK.get(x.group(1)) or SYMBOL.get(x.group(1)) or x.group(0), t)
    t = re.sub(r"\\[,;:! ]", " ", t)
    t = re.sub(r"\^(?:\{([^{}]*)\}|(\S))", _script(SUP, "^"), t)
    t = re.sub(r"_(?:\{([^{}]*)\}|(\S))", _script(SUB, "_"), t)
    t = t.replace("{", "").replace("}", "")
    return re.sub(r"\s+", " ", t).strip()


def detex(title):
    """Plain-text form of a title with simple TeX ($\\ell_1$ becomes ℓ₁); None if something does not convert.

    GitHub does not typeset TeX inside link text, so the README table shows this form instead.
    """
    if "$" not in title:
        return title
    out = re.sub(r"\$([^$]*)\$", _detex_span, title)
    return None if ("\\" in strip_spans(out) or "$" in out) else out


def strip_spans(t):
    return re.sub(r"`[^`]*`|\$[^$]*\$", " ", t)


def tidy(t):
    t = re.sub(r"\s?--\s?", "–", t).strip()
    t = re.sub(r"[\s.:;,]+$", "", t)
    t = re.sub(r"^The\s+(?=[A-ZÀ-Þ])", "", t)
    return t


class Selector:
    def __init__(self, recs):
        self.recs = recs
        # name-likeness, learned from the corpus: a capitalised word that (almost) never occurs in lower case
        self.cap = collections.Counter()
        self.low = collections.Counter()
        for r in recs:
            texts = [r.get("title") or ""]
            for x in r["named"]:
                texts.append(x[2])
                texts.append(x[6])
            for txt in texts:
                for w in WORD.findall(strip_spans(txt)):
                    w0 = re.split(r"['’]", w)[0]
                    if w0[:1].isupper() and w0[1:].islower():
                        self.cap[w0] += 1
                    elif w0.islower():
                        self.low[w0] += 1
        self.cands = collections.defaultdict(list)
        self._collect()
        self._fame()

    def namelike(self, w, strict=True):
        if len(w) < 3 or not (w[0].isupper() and w[1:].islower()):
            return False
        if w in STOP_HARD or ADJ.search(w):
            return False
        c, l = self.cap[w], self.low[w.lower()]
        if strict:
            return c >= 2 and l <= 0.08 * (c + l)
        return l == 0 or l <= 0.05 * (c + l)

    def eponym(self, title):
        """(kind, key, at_front) for the strongest eponym in the title, or None."""
        t = strip_spans(title)
        front = TRANSPARENT.sub("", t.lstrip())
        offset = len(t) - len(front)
        best = None
        for m in COMP.finditer(t):
            parts = re.split(r"\s?(?:–|--|-)\s?", m.group())
            parts = [re.sub(r"['’]s?$", "", p) for p in parts]
            ok = [self.namelike(p, strict=False) for p in parts]
            # a surname that is also an English word ("Bell", "Young") is accepted beside a clear surname
            if sum(ok) * 2 >= len(parts) and not any(p in STOP_HARD or p in COMMON_PARTS or ADJ.search(p) for p in parts):
                cand = ("compound", "–".join(parts), m.start() - offset <= 2)
                if best is None or len(parts) > best[1].count("–") + 1:
                    best = cand
        if best:
            return best
        m = POSS.search(t + " ")
        if m and self.namelike(m.group(1), strict=False):
            return ("poss", m.group(1), m.start() - offset <= 2)
        toks = [(w.group(), w.start()) for w in WORD.finditer(t)]
        for k, (w, st) in enumerate(toks):
            if self.namelike(w) and w not in SOFT:
                nxt = " ".join(x for x, _ in toks[k + 1:k + 4])
                if NOUN_T.search(nxt) or NOUN_O.search(nxt):
                    return ("single", w, st - offset <= 2)
        return None

    def base_score(self, title, kw, rel, mod_title):
        if "|" in title or "<" in title or title.count("[") != title.count("]"):
            return None, None          # would break a Markdown table cell
        if "$" in title:
            if title.count("$") % 2 or detex(title) is None:
                return None, None      # TeX that has no plain-text form would show raw in the README table
            title = detex(title)
        if title.count("`") % 2 or DANGLING.search(tidy(title)):
            return None, None          # the bold title was cut off mid-phrase
        s = 0.0
        ep = self.eponym(title)
        if ep:
            s += {"compound": 6, "poss": 5, "single": 4}[ep[0]]
            if ep[2]:
                s += 1.5
            mt = strip_spans(mod_title)
            if all(p in mt for p in ep[1].split("–")):
                s += 5.0               # the module is devoted to this result
        if NOUN_T.search(title):
            s += 3
        elif NOUN_O.search(title):
            s += 1.5
        if NEG.search(title):
            s -= 8
        if REFSTYLE.search(title):
            s -= 6
        if "\\" in strip_spans(title):
            s -= 2
        s -= min(3, title.count("`") // 2) * 1.0
        if re.search(r"\((?!\d{4}\))", title):
            s -= 1.5                   # parenthetical qualifier, e.g. "(operator form)"
        n = len(title)
        if n > 70:
            s -= 1
        if n > 95:
            s -= 3
        if n < 12:
            s -= 2
        if re.search(r"\b\d+D\b|\bFin \d", title):
            s -= 1
        if rel == "exactMatch":
            s += 2
        elif rel == "closeMatch":
            s += 0.5
        if kw == "lemma":
            s -= 1
        return s, ep

    def _collect(self):
        for r in self.recs:
            rel = {}
            for rec in r["ann"]["records"]:
                if rec["kind"] in ("theorem", "lemma", "formalizes", "") and "proves" in rec["roles"]:
                    for d in rec["decls"]:
                        short = d.rsplit(".", 1)[-1]
                        if rec["rel"] == "exactMatch" or short not in rel:
                            rel[short] = rec["rel"]
            megacor = set(r["megacor"])
            area = r["path"].split("/")[0]
            for kw, name, title, line, priv, mc, _rest in r["named"]:
                if priv or kw not in ("theorem", "lemma") or mc or name in megacor:
                    continue
                short = name.rsplit(".", 1)[-1]
                s, ep = self.base_score(title, kw, rel.get(short), r.get("title") or "")
                if s is None:
                    continue
                self.cands[area].append({"s": s, "ep": ep, "title": tidy(title), "path": r["path"],
                                         "line": line, "name": name})

    def _fame(self):
        """Prefer eponyms that recur within the area and are specific to it (a tf-idf of sorts)."""
        mods = collections.defaultdict(lambda: collections.defaultdict(set))
        for a, cs in self.cands.items():
            for c in cs:
                if c["ep"]:
                    mods[c["ep"][1]][a].add(c["path"])
        n_areas = max(1, len(self.cands))
        for a, cs in self.cands.items():
            for c in cs:
                if not c["ep"]:
                    continue
                key = c["ep"][1]
                df = len(mods[key])
                m = len(mods[key][a])
                idf = math.log(n_areas / df) / math.log(n_areas) if n_areas > 1 else 1.0
                c["s"] += 3.0 * idf * min(1.0, math.log2(1 + m) / 3.0)
                if df >= 25:
                    c["s"] -= 2.0      # everyday tools: Cauchy–Schwarz, Arzelà–Ascoli, Hahn–Banach ...

    @staticmethod
    def quota(n_modules):
        return 5 if n_modules >= 300 else 4 if n_modules >= 100 else 3

    def pick(self, area, n_modules):
        cands = sorted(self.cands.get(area, []), key=lambda c: (-c["s"], len(c["title"]), c["path"], c["line"]))
        k = self.quota(n_modules)
        nm = len({c["path"] for c in cands})
        chosen = []
        for strict in (True, False):
            used_mod = {c["path"] for c in chosen}
            used_key = {self._key(c) for c in chosen}
            used_names = {p for c in chosen if c["ep"] for p in c["ep"][1].split("–")}
            used_sub = collections.Counter(self._sub(c) for c in chosen)
            for c in cands:
                if len(chosen) >= k:
                    break
                if c["s"] < 4:
                    break
                if c in chosen:
                    continue
                key = self._key(c)
                if key in used_key or self._prefix(c) in {self._prefix(x) for x in chosen}:
                    continue
                if c["path"] in used_mod and nm > 3:
                    continue
                names = set(c["ep"][1].split("–")) if c["ep"] else set()
                if strict:
                    if names & used_names:
                        continue
                    if used_sub[self._sub(c)] >= 1 and nm > 12:
                        continue
                chosen.append(c)
                used_mod.add(c["path"])
                used_key.add(key)
                used_names |= names
                used_sub[self._sub(c)] += 1
        if not chosen:
            # nothing clears the bar: take up to two of the best plainly named theorems
            for c in cands:
                if len(chosen) >= 2 or c["s"] < 3:
                    break
                if self._prefix(c) not in {self._prefix(x) for x in chosen}:
                    chosen.append(c)
        return chosen

    @staticmethod
    def _prefix(c):
        return re.sub(r"[^a-z]+", " ", c["title"].lower()).strip()[:24]

    @staticmethod
    def _key(c):
        return c["ep"][1] if c["ep"] else re.sub(r"[^a-z]+", " ", c["title"].lower())[:28]

    @staticmethod
    def _sub(c):
        return c["path"].split("/")[1] if c["path"].count("/") >= 2 else c["path"]

#!/usr/bin/env python3
"""Builds prediction/24CS31_LOCK_VeryHigh_Answers.pdf.

Only the topics the Prediction Sheet's frequency table (section 3) rates LOCK (set in all four
past papers) or Very high (three of the four), answered unit by unit, with every past-paper
version of each topic. The answers are the same checked blocks as the full Answer Book,
regrouped under the frequency-table topics.

Run:  python3 prediction/answer_book/build_lock.py
"""
import os, re, sys, subprocess, importlib
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import core
from core import T

# ------------------------------------------------------------------ harvest the Answer Book blocks
class _Start:
    def __init__(self, meta): self.meta = meta

_question = core.question
def _capture(H, **kw):
    H.append(_Start(kw))          # marks where each question block begins
    _question(H, **kw)
BANNER = {}
def _banner(H, cls, num, name, sub, box, index_rows):
    BANNER[cls] = sub             # keep the paper-pattern line; the rest is rewritten here
core.question, core.unit_banner = _capture, _banner   # patch before the unit modules import them
import front

slots = core.slots

def harvest(modname):
    H = []
    importlib.import_module(modname).build(H)
    out, cur = [], None
    for x in H:
        if isinstance(x, _Start): cur = [x.meta, []]; out.append(cur)
        elif cur is not None: cur[1].append(x)      # notes appended after a block stay with it
    return [dict(meta=mt, html="".join(parts), slots=slots(mt["appeared"])) for mt, parts in out]

# ------------------------------------------------------------------ the 26 topics, from the frequency table
# slots = (Apr 23, Jun 23 make-up, Aug/Sep 23 backlog, Mar 24), copied from section 3 of the sheet.
# blocks = (card, one paper slot it answers); each past-paper question is answered once, under the
# topic its main part belongs to; `see` lists this topic's slots answered under another topic.
UNITS = [
 dict(num="I", cls="u1", mod="unit1", name="Laplace Transforms",
  choose="""Find the question containing the <b>$t^n$ proof (I.1)</b> and answer it. It always also holds the
<b>$sin sqrt{t}$ problem (I.2)</b> (Law&nbsp;1, 4/4): 7&nbsp;+&nbsp;4 = 11 marks of recall in one question. The
<b>periodic-function problem (I.3)</b> is always in the <i>other</i> question (Law&nbsp;2), so prepare it too: if the
proof is missing, the periodic question is your answer.""",
  calc="""This is the calculus unit. Most answers here are red; each one shows the calculus step from zero.
The 2-mark periodic formula in I.3 needs none; the second version in I.2 and the Sep&nbsp;23 $sinh$ question in
I.5 need only the table.""",
  missing="""$(sqrt{t} pm 1/sqrt{t})^3$ (Apr&nbsp;23 Q1a, Mar&nbsp;24 Q2b; Medium) &middot; transform of an integral
on its own (Apr&nbsp;23 Q1a; Medium) &middot; &ldquo;Define the Laplace transform&rdquo; (Mar&nbsp;24 Q2a; 2-mark,
new format) &middot; the existence conditions and the $L{f'}$ proof (never asked).""",
  topics=[
  dict(id="I.1", v="LOCK", name="Proof: $L{t^n f(t)} = (-1)^n d^n F / ds^n$",
       slots=["Q2b (7)", "Q1b (7)", "Q2c (7)", "Q1c (7)"],
       law="Law 1 (4/4): always in the same question as I.2.",
       blocks=[("T1-04", "Apr 23 Q2b")]),
  dict(id="I.2", v="LOCK", name="$L{sin sqrt{t}}$ and $L{cos sqrt{t} / sqrt{t}}$",
       slots=["Q2a (6)", "Q1c (7)", "Q2a (6)", "Q1b (4)"],
       law="Law 1 (4/4): always in the same question as I.1.",
       blocks=[("T1-13", "Jun 23 Q1c"), ("T1-13 V", "Apr 23 Q2a")]),
  dict(id="I.3", v="LOCK", name="Laplace transform of a periodic function",
       slots=["Q1c (7)", "Q2c (7)", "Q1b (7)", "Q1a (2) + Q2d (7)"],
       law="Law 2 (4/4): always in the opposite question to I.1 and I.2.",
       blocks=[("T1-14", "Apr 23 Q1c"), ("T2-06", "Mar 24 Q2d"), ("T2-06 V", "Sep 23 Q1b"),
               ("T2-15", "Mar 24 Q1a")]),
  dict(id="I.4", v="LOCK", name="Division by $t$: evaluate $L{f(t)/t}$",
       slots=["Q1b (7)", "Q1a, Q2b", "Q1a (6)", "Q2c (7)"],
       note="""Mar&nbsp;24 Q2c and Sep&nbsp;23 Q1a also multiply by $t$, so they count for I.5 too. Jun&nbsp;23 Q2b is here
for its &ldquo;hence find $L{sin 4t / t}$&rdquo; part; its proof part is rated Low on its own.""",
       blocks=[("T2-10", "Mar 24 Q2c"), ("T2-10 V", "Sep 23 Q1a"), ("T2-10 V", "Jun 23 Q1a"),
               ("T2-10 V", "Apr 23 Q1b"), ("T3-07", "Jun 23 Q2b")]),
  dict(id="I.5", v="LOCK", name="Multiplication by $t^n$ and first shifting ($L{t e^{at} sin bt}$ type)",
       slots=["Q2c (7)", "Q2a (6)", "Q1a, Q2b", "Q1d, Q2c"],
       note="""Sep&nbsp;23 Q2b is here for its &ldquo;evaluate&rdquo; part, which is first shifting; its proof part is rated
Low on its own.""",
       blocks=[("T2-10 V", "Jun 23 Q2a"), ("T3-07 V", "Sep 23 Q2b")],
       see=["Sep 23 Q1a", "Mar 24 Q2c", "Apr 23 Q2c", "Mar 24 Q1d"]),
  dict(id="I.6", v="VH", name="Evaluate $int_0^inf dots dt$ using Laplace transforms",
       slots=["Q2c (7)", "&ndash;", "Q1c (7)", "Q1d (7)"],
       blocks=[("T2-09", "Mar 24 Q1d"), ("T2-09 V", "Apr 23 Q2c"), ("T2-09 V", "Sep 23 Q1c")]),
 ]),
 dict(num="II", cls="u2", mod="unit2", name="Application of Laplace Transforms",
  choose="""Find the question containing the <b>Heaviside piecewise function (II.1)</b> and answer it. An ODE problem
(II.3 or II.4) or the circuit problem always sits next to it (Law&nbsp;3, 4/4): 14 marks in one question, completed
by a 2-mark definition and a 4-mark inverse transform (II.5 / II.6). <b>Convolution (II.2)</b> sits in the opposite
question (Law&nbsp;4, 3/4).""",
  calc="""Mostly amber: the Laplace method turns differential equations into algebra, and the table does the
calculus. Red only for convolution (an integral) and the log / $tan^{-1}$ inverses (one derivative).""",
  missing="""the 2-mark definitions of the Dirac delta and the unit step (Mar&nbsp;24 Q3a, Q4a; new format) &middot;
the LR circuit (Mar&nbsp;24 Q3d; new). Both sit in the Heaviside question, so look them up in the full Answer Book
(T2-15, T3-05).""",
  topics=[
  dict(id="II.1", v="LOCK", name="Heaviside / unit step: piecewise function, then its transform",
       slots=["Q4b (7)", "Q4b (7)", "Q3b (7)", "Q3c (7)"],
       law="Law 3 (4/4): always in the same question as an ODE problem (II.3 or II.4) or the circuit.",
       blocks=[("T1-08", "Apr 23 Q4b"), ("T1-08 V", "Jun 23 Q4b"), ("T1-08 V", "Sep 23 Q3b")]),
  dict(id="II.2", v="LOCK", name="Convolution theorem (apply, verify, or state and prove)",
       slots=["Q3b (7)", "Q3b (7)", "Q3a, Q4c", "Q4c (7)"],
       law="Law 4 (3/4): in the opposite question to the Heaviside problem.",
       blocks=[("T1-11", "Apr 23 Q3b"), ("T1-11 V", "Sep 23 Q4c"), ("T1-11 V", "Mar 24 Q4c"),
               ("T1-11 V", "Sep 23 Q3a")]),
  dict(id="II.3", v="LOCK", name="Simultaneous ODEs by Laplace transforms (incl. the particle-on-a-curve wording)",
       slots=["Q3c (7)", "Q4c (7)", "Q3c (7)", "Q4d (7)"],
       law="Law 3 (4/4): sits next to the Heaviside problem.",
       blocks=[("T2-05 &#9733;", "Mar 24 Q4d"), ("T2-05 V", "Sep 23 Q3c")]),
  dict(id="II.4", v="VH", name="Solve a single ODE by Laplace transforms",
       slots=["Q4c (7)", "Q3c (7)", "Q4b (7)", "&ndash;"],
       law="Law 3 (4/4): sits next to the Heaviside problem.",
       blocks=[("T2-05 V", "Jun 23 Q3c"), ("T2-05 V", "Sep 23 Q4b"), ("T2-05 V", "Apr 23 Q4c")]),
  dict(id="II.5", v="VH", name="Inverse transform of a $log(dots)$",
       slots=["Q4a (6)", "&ndash;", "Q4a (6)", "Q3b (4)"],
       blocks=[("T1-09", "Apr 23 Q4a"), ("T1-09 V", "Sep 23 Q4a")]),
  dict(id="II.6", v="VH", name="Inverse transform: partial fractions / shifting / $tan^{-1}$",
       slots=["Q3a (6)", "Q3a, Q4a", "&ndash;", "Q4b (4)"],
       blocks=[("T2-08", "Mar 24 Q4b"), ("T2-08 V", "Apr 23 Q3a"), ("T2-08 V", "Jun 23 Q3a"),
               ("T2-08 V", "Jun 23 Q4a")]),
 ]),
 dict(num="III", cls="u3", mod="unit3", name="Vector Space and Linear Transformation",
  choose="""Find the question containing the <b>composition of transformations (III.1)</b>. In the two newest papers
it also carried the <b>transition matrix (III.2)</b> and <b>kernel &amp; range (III.3)</b>: 6&nbsp;+&nbsp;7&nbsp;+&nbsp;7 =
20 marks from three LOCK topics (Law&nbsp;6). If that question looks unfamiliar, fall back on Q5: span/basis (III.5) +
prove $T$ is linear (III.4) + the rotation proof (Law&nbsp;5).""",
  calc="""<b>No calculus anywhere in this unit.</b> Every answer is green: vectors and 2&times;2 / 3&times;3 matrices.""",
  missing="""the rotation-operator proof (Apr&nbsp;23 Q6b, Mar&nbsp;24 Q5c; Medium). It is the third part of the Q5
fallback, so if you plan on Q5, learn it from the full Answer Book (T1-10).""",
  topics=[
  dict(id="III.1", v="LOCK", name="Composition: reflection &rarr; rotation &rarr; dilation / contraction, and the image of a point",
       slots=["Q5a (6)", "Q6c (7)", "Q6a (6)", "Q6a (6)"],
       law="Law 6 (3/4): together with III.2; in the two newest papers III.3 joined them.",
       blocks=[("T2-02", "Mar 24 Q6a"), ("T2-02 V", "Sep 23 Q6a"), ("T2-02 V", "Jun 23 Q6c"),
               ("T2-02 V", "Apr 23 Q5a")]),
  dict(id="III.2", v="LOCK", name="Transition matrix (change of basis)",
       slots=["Q5c (7)", "Q5c (7)", "Q6c (7)", "Q6b (7)"],
       law="Law 6 (3/4): together with III.1.",
       blocks=[("T1-07", "Sep 23 Q6c"), ("T1-07 V", "Apr 23 Q5c"), ("T1-07 V", "Jun 23 Q5c")]),
  dict(id="III.3", v="LOCK", name="Kernel and range, then verify rank&ndash;nullity",
       slots=["Q6c (7)", "Q6b (7)", "Q5c (7)", "Q6c (7)"],
       law="Law 6: with III.1 and III.2 in the two newest papers.",
       blocks=[("T2-03", "Mar 24 Q6c"), ("T2-03 V", "Sep 23 Q5c"), ("T2-03 V", "Jun 23 Q6b"),
               ("T2-03 V", "Apr 23 Q6c")]),
  dict(id="III.4", v="LOCK", name="Prove $T$ is linear, and find images",
       slots=["Q5b (7)", "Q5b (7)", "Q5b (7)", "Q5b (7)"],
       law="Law 5 (3/4): together with III.5 in Q5.",
       blocks=[("T2-04", "Mar 24 Q5b"), ("T2-04 V", "Apr 23 Q5b"), ("T2-04 V", "Jun 23 Q5b")]),
  dict(id="III.5", v="LOCK", name="Linear combination / span / independence / basis",
       slots=["Q6a (6)", "Q5a, Q6a", "Q5a (6)", "Q5a (6)"],
       law="Law 5 (3/4): together with III.4 in Q5.",
       blocks=[("T2-12", "Mar 24 Q5a"), ("T2-12 V", "Sep 23 Q5a"), ("T2-12 V", "Jun 23 Q5a"),
               ("T2-12 V", "Jun 23 Q6a"), ("T2-12 V", "Apr 23 Q6a")]),
 ]),
 dict(num="IV", cls="u4", mod="unit4", name="Orthogonal Projections",
  choose="""Compare the two shapes: Q7 is 6&nbsp;+&nbsp;7&nbsp;+&nbsp;7, Q8 is 10&nbsp;+&nbsp;10. Take <b>Q8</b> if it is
<b>QR (IV.1) + least squares (IV.2)</b> (Law&nbsp;8, what Mar&nbsp;24 did). Take <b>Q7</b> for the <b>four subspaces
(IV.3)</b>, which are always in Q7 (Law&nbsp;7, 4/4). Q7 is three shorter problems, so it forgives one mistake; if
your algebra is shaky under time pressure, take Q7.""",
  calc="""<b>No calculus anywhere in this unit.</b> Every answer is green: row reduction and dot products.""",
  missing="""Gram&ndash;Schmidt on its own (Sep&nbsp;23 Q8a; 1 of 4, a live risk) &middot; orthogonal projection of
$bf{y}$ onto $bf{u}$ (Mar&nbsp;24 Q7b; new). Mar&nbsp;24 Q7b sits in Q7, so look it up in the full Answer Book (T3-04)
if you plan on Q7.""",
  topics=[
  dict(id="IV.1", v="LOCK", name="QR factorization",
       slots=["Q8b (10)", "Q8a (10)", "Q7a (10)", "Q8a (10)"],
       law="Law 8: with IV.2 in Q8 in both of the newest papers.",
       blocks=[("T2-01", "Mar 24 Q8a"), ("T2-01 V", "Apr 23 Q8b"), ("T2-01 V", "Jun 23 Q8a"),
               ("T2-01 V", "Sep 23 Q7a")]),
  dict(id="IV.2", v="LOCK", name="Least-squares solution of $A bf{x} = bf{b}$",
       slots=["Q7b (10)", "Q8b (10)", "Q8b (10)", "Q8b (10)"],
       law="Law 8: with IV.1 in Q8 in both of the newest papers.",
       blocks=[("T1-02", "Jun 23 Q8b"), ("T1-02 V", "Apr 23 Q7b"), ("T1-02 V", "Sep 23 Q8b")]),
  dict(id="IV.3", v="LOCK", name="The four fundamental subspaces (bases of $col(A)$ and $nul(A)$)",
       slots=["Q7a (10)", "Q7a (10)", "Q7b (10)", "Q7c (7)"],
       law="Law 7 (4/4): always in Q7, the first question of the unit.",
       blocks=[("T1-03", "Apr 23 Q7a"), ("T1-03 V", "Sep 23 Q7b")]),
  dict(id="IV.4", v="VH", name="Complete solution of $A bf{x} = bf{b}$",
       slots=["Q8a (10)", "Q7b (10)", "&ndash;", "Q7a (6)"],
       blocks=[("T2-07", "Mar 24 Q7a"), ("T2-07 V", "Apr 23 Q8a"), ("T2-07 V", "Jun 23 Q7b")]),
 ]),
 dict(num="V", cls="u5", mod="unit5", name="Applications of Eigenvalue Decomposition",
  choose="""Find the question containing <b>orthogonal diagonalization (V.1)</b> and answer it. The property checks
(<b>positive definite V.3</b>, <b>Hermitian V.4</b>, unitary) travel with it (Laws&nbsp;10 &amp; 11): 10&nbsp;+&nbsp;5&nbsp;+&nbsp;5
= 20, and the 5-markers take minutes. <b>SVD (V.2)</b> sits in the other question (Law&nbsp;9), but it is a LOCK too,
so prepare both.""",
  calc="""<b>No calculus anywhere in this unit.</b> Every answer is green: determinants and eigenvectors.""",
  missing="""the unitary check (Jun&nbsp;23 Q10a(ii), Mar&nbsp;24 Q10b; Medium) &middot; the quadratic form with no
cross-product term (Mar&nbsp;24 Q9a; Medium) &middot; the Markov steady state (Mar&nbsp;24 Q9b; new) &middot; PCA and
conics (never asked). <b>The unitary check sat in the same question as V.1 in Mar&nbsp;24</b>, so learn it from the
full Answer Book (T2-13): it is five minutes of work.""",
  topics=[
  dict(id="V.1", v="LOCK", name="Orthogonally diagonalize a symmetric matrix",
       slots=["Q10a (10)", "Q9a (10)", "Q10a (10)", "Q10c (10)"],
       law="Laws 9 &amp; 11 (3/4): travels with the property checks (V.3, V.4), opposite SVD.",
       blocks=[("T1-01", "Apr 23 Q10a"), ("T1-01 V", "Sep 23 Q10a")]),
  dict(id="V.2", v="LOCK", name="Singular value decomposition (SVD)",
       slots=["Q10b (10)", "Q10b (10)", "Q9b (10)", "Q9c (10)"],
       law="Laws 9 &amp; 12 (3/4): opposite V.1; travels with V.5 or the short Markov / quadratic-form questions.",
       blocks=[("T1-06", "Jun 23 Q10b"), ("T1-06 V", "Apr 23 Q10b"), ("T1-06 V", "Sep 23 Q9b")]),
  dict(id="V.3", v="LOCK", name="Positive-definite check",
       slots=["Q9b(ii)", "Q9b(ii)", "Q10b(ii)", "Q10a (5)"],
       law="Law 10 (4/4): the property checks always travel together.",
       blocks=[("T1-05", "Apr 23 Q9b(ii)"), ("T1-05 V", "Jun 23 Q9b(ii)"), ("T1-05 V", "Sep 23 Q10b(ii)")]),
  dict(id="V.4", v="VH", name="Hermitian matrix check",
       slots=["Q9b(i)", "Q9b(i)", "Q10b(i)", "&ndash;"],
       law="Law 10 (4/4): the property checks always travel together.",
       blocks=[("T1-12", "Apr 23 Q9b(i)"), ("T1-12 V", "Jun 23 Q9b(i)")]),
  dict(id="V.5", v="VH", name="Diagonalize, and hence find $A^n$",
       slots=["Q9a (10)", "Q10a(i)", "Q9a (10)", "&ndash;"],
       law="Law 12 (3/4): travels with SVD.",
       blocks=[("T2-11", "Apr 23 Q9a"), ("T2-11 V", "Sep 23 Q9a"), ("T2-11 V", "Jun 23 Q10a(i)")]),
 ]),
]

# ------------------------------------------------------------------ resolve every topic to its blocks
PAPERS = ["Apr 23", "Jun 23", "Sep 23", "Mar 24"]
CALC_ORDER = ["none", "lite", "heavy"]
for U in UNITS:
    pool = harvest(U["mod"])
    U["sub"] = BANNER[U["cls"]]
    used = set()
    for t in U["topics"]:
        t["entries"] = []
        for card, slot in t["blocks"]:
            hits = [b for b in pool if b["meta"]["card"] == card and slot in b["slots"]]
            assert len(hits) == 1, f"{t['id']}: {card} / {slot} matched {len(hits)} blocks"
            b = hits[0]
            assert id(b) not in used, f"{card} / {slot} is placed twice"
            used.add(id(b)); t["entries"].append(b)
        t["calcs"] = [c for c in CALC_ORDER if any(b["meta"]["calc"] == c for b in t["entries"])]
    # every slot named in a `see` list must be answered under some other topic of the same unit
    where = {s: (t["id"], b["meta"]["card"]) for t in U["topics"] for b in t["entries"] for s in b["slots"]}
    for t in U["topics"]:
        t["pointers"] = []
        for s in t.get("see", []):
            assert s in where and where[s][0] != t["id"], f"{t['id']}: {s} is not answered elsewhere"
            t["pointers"].append((s,) + where[s])

# ------------------------------------------------------------------ marks for every slot of every topic
CODE = re.compile(r"Q(\d+[a-d](?:\((?:i|ii)\))?)(?:\s*\((\d+)\))?")
def parse_cell(paper, cell):
    out = []
    for mo in CODE.finditer(cell):
        code = "Q" + mo.group(1)
        mk = core.slot_marks(f"{paper} {code}")
        assert not mo.group(2) or int(mo.group(2)) == mk, f"{paper} {cell}: sheet says {mo.group(2)}, pattern says {mk}"
        out.append((code, mk))
    return out
def is_part(code):
    return code.endswith(("(i)", "(ii)"))
def cell_short(items):
    return ", ".join(f"{c}{' ' if is_part(c) else '&nbsp;'}({mk})" for c, mk in items) or "&ndash;"
def cell_long(items):
    return "<br>".join(f'{c} &mdash; <b>{mk}&nbsp;marks</b>' + (' <span class="muted">(half of a 10)</span>' if is_part(c) else "")
                       for c, mk in items) or '<span class="muted">not set</span>'
def or_join(vals):
    return " or ".join(str(v) for v in vals)
for U in UNITS:
    for t in U["topics"]:
        t["parsed"] = [parse_cell(p, c) for p, c in zip(PAPERS, t["slots"])]
        cur = sorted({mk for c, mk in t["parsed"][3]})
        old = sorted({mk for cell in t["parsed"][:3] for c, mk in cell})
        if cur:
            t["comes"] = (or_join(cur), "in Mar 24, the current pattern",
                          "" if old == cur else f"2023 papers: {or_join(old)}")
        else:
            t["comes"] = (or_join(old), "in the 2023 papers", "not set in Mar 24")

N_TOPICS = sum(len(U["topics"]) for U in UNITS)
N_LOCK = sum(t["v"] == "LOCK" for U in UNITS for t in U["topics"])
N_VH = N_TOPICS - N_LOCK
N_Q = sum(len(t["entries"]) for U in UNITS for t in U["topics"])
assert (N_TOPICS, N_LOCK, N_VH) == (26, 19, 7), (N_TOPICS, N_LOCK, N_VH)

# ------------------------------------------------------------------ extra styles for this edition
CSS = core.CSS + r"""
.vd{display:inline-block;border-radius:11px;padding:1px 10px;font-size:8.1pt;font-weight:700;letter-spacing:.4px;
    font-family:"DejaVu Sans",sans-serif;white-space:nowrap;margin:0 4px 3px 0}
.vd.lock{background:#14161c;color:#f6cd4f;box-shadow:inset 0 0 0 1.4px #f6cd4f}
.vd.vhi{background:#d9480f;color:#fff}
.thead .vd.lock{box-shadow:inset 0 0 0 1.4px #f6cd4f,0 0 0 1.6px #fff}
.thead .vd.vhi{box-shadow:0 0 0 1.6px #fff}
.bdg.star{background:#f6cd4f;color:#3b2a00;border:1.3px solid #a87b00}
.thead{border:2.2px solid var(--ac);border-radius:8px;margin:0 0 14px;page-break-inside:avoid;overflow:hidden}
.thead .tt{background:var(--ac);color:#fff;padding:11px 16px 10px;overflow:hidden}
.thead .cf{float:right;background:#fff;color:var(--ac);border-radius:7px;padding:5px 12px 6px;margin:0 0 2px 14px;
           text-align:center;min-width:104px;font-family:"DejaVu Sans",sans-serif}
.cf .cfl{font-size:7.6pt;font-weight:700;letter-spacing:.9px}
.cf .cfn{font-size:22pt;font-weight:700;line-height:1.05}
.cf .cfs{font-size:7.1pt;color:#3a4252;line-height:1.25}
.cfdemo{display:inline-block;background:#1d2433;color:#fff;border-radius:6px;padding:2px 10px;font-weight:700;
        font-family:"DejaVu Sans",sans-serif;font-size:8.6pt}
.mkdemo{display:inline-block;background:#fff;color:#1d2433;border:1.6px solid #1d2433;border-radius:6px;padding:0 9px;
        font-weight:700;font-family:"DejaVu Sans",sans-serif;font-size:9.5pt}
table.al td.w{font-size:8.6pt;width:37%}
td.cfm{text-align:center;font-weight:700;color:var(--ac)}
.thead .tid{display:inline-block;background:#fff;color:var(--ac);border-radius:5px;padding:0 9px;margin-right:9px;
            font-weight:700;font-size:12.5pt;font-family:"DejaVu Sans",sans-serif}
.thead .tn{font-size:15pt;font-weight:700;line-height:1.3}
.thead .tv{margin-top:6px}
.thead .tb{background:var(--lt);padding:9px 16px 10px;font-size:9.4pt}
.thead .tb b.k{color:var(--ac)}
table.sl{border-collapse:collapse;width:100%;font-size:9.2pt;margin:3px 0 8px}
table.sl th{background:var(--md);padding:3px 8px;font-size:8.5pt;text-align:center;font-family:"DejaVu Sans",sans-serif}
table.sl td{border:1px solid var(--md);background:#fff;padding:3px 8px;text-align:center}
table.al{border-collapse:collapse;width:100%;font-size:9pt;margin:3px 0 2px}
table.al td{border-bottom:1px solid var(--md);padding:3px 7px;vertical-align:middle}
table.al td.c{white-space:nowrap;font-weight:700;color:var(--ac);font-family:"DejaVu Sans",sans-serif;font-size:8.6pt}
.ptr{background:#fff;border:1.6px dashed var(--ac);border-radius:6px;padding:8px 14px;margin:6px 0 2px}
.miss{background:#f6f6f8;border:1.5px solid #c5c9d3;border-radius:6px;padding:9px 15px;margin:10px 0 0;font-size:9.3pt}
table.qm{width:100%;border-collapse:collapse;font-size:8.5pt;margin:6px 0;table-layout:fixed}
.vd.sm,.bdg.sm{font-size:7.2pt;padding:0 6px;margin:1px 2px 1px 0}
table.qm th{background:#1d2433;color:#fff;padding:4px 6px;font-size:8.2pt;font-family:"DejaVu Sans",sans-serif;text-align:left}
table.qm td{border-bottom:1px solid #dfe3ea;padding:1px 4px;vertical-align:middle;line-height:1.15;font-size:8.2pt}
table.qm td.cb{white-space:nowrap}
table.qm td.s{text-align:center}
table.qm tr.uh td{color:#fff;font-weight:700;font-family:"DejaVu Sans",sans-serif;font-size:8.6pt;padding:3.5px 7px}
.stat{display:flex;gap:10px;margin:14px 0 4px}
.stat div{flex:1;border:2px solid #1d2433;border-radius:7px;padding:7px 10px;text-align:center}
.stat b{display:block;font-size:20pt;line-height:1.1}
.stat span{font-size:8.6pt;color:#3a4252}
"""

UCOL = {"u1": "#1b4ed8", "u2": "#0c7268", "u3": "#6b26c9", "u4": "#b0560a", "u5": "#b8123f"}
VERD = {"LOCK": '<span class="vd lock">LOCK &middot; ALL 4 PAPERS</span>',
        "VH": '<span class="vd vhi">VERY HIGH &middot; 3 OF 4 PAPERS</span>'}
VSHORT = {"LOCK": '<span class="vd lock">LOCK 4/4</span>', "VH": '<span class="vd vhi">VERY HIGH 3/4</span>'}
VTINY = {"LOCK": '<span class="vd lock sm">LOCK</span>', "VH": '<span class="vd vhi sm">VERY HIGH</span>'}
def calc_tiny(calcs):
    label = {"none": "NONE", "lite": "LITE", "heavy": "YES"}
    return "".join(f'<span class="bdg sm {core.CALC[c][0]}">{label[c]}</span>' for c in calcs)
def calc_badges(calcs):
    return "".join(f'<span class="bdg {core.CALC[c][0]}">{core.CALC[c][1]}</span>' for c in calcs)
def sl(slot):
    return slot.replace(" (", "&nbsp;(")
def nb(text):
    return text.replace(" ", "&nbsp;")

# ------------------------------------------------------------------ front matter
H = []
w = H.append
w('<div class="u0">')
w(T(f"""<div class="cover"><h1>24CS31 &mdash; LOCK &amp; Very-High Answers</h1>
<div class="sub">Laplace Transforms &amp; Vector Space &middot; III Semester B.E. &middot; only the topics the Prediction
Sheet rates LOCK or Very high, answered in full</div>
<div class="stat"><div><b>{N_TOPICS}</b><span>topics</span></div><div><b>{N_LOCK}</b><span>LOCK: set in all 4 papers</span></div>
<div><b>{N_VH}</b><span>Very high: set in 3 of 4</span></div><div><b>{N_Q}</b><span>past-paper questions answered</span></div></div>
<p style="margin-top:10px">Section 3 of the 22-page Prediction Sheet scores every topic by how many of the four past
papers set it. This book keeps <b>only the two top verdicts</b>: <span class="vd lock">LOCK 4/4</span> and
<span class="vd vhi">VERY HIGH 3/4</span>. For each of those topics it answers <b>every past-paper version</b>, with
its unit, section and marks, a marking scheme, and a full worked solution.</p>
<p>It runs <b>unit by unit</b> (I &rarr; V). Inside each unit the topics follow the Prediction Sheet&rsquo;s order:
the LOCK topics first, then Very high. Every answer is the same checked solution as in the full Answer Book.</p></div>"""))

w('<div class="sec">How to read this book</div>')
w(T("""<table class="key">
<tr><td style="width:30%"><b>Topic header</b></td><td>The topic number (for example <b>II.3</b>), its verdict, and a
strip showing the question slot it took in each of the four papers. Below that: the answers that follow, and which
other topic it travels with in the same exam question.</td></tr>
<tr><td><span class="cfdemo">COMES FOR 7 MARKS</span></td><td>In every topic header: how many marks the topic is
worth in <b>Mar 24, the current pattern</b>, with the 2023 marks underneath when they were different. Each paper&rsquo;s
slot in the strip shows its marks too.</td></tr>
<tr><td><span class="mkdemo">7&nbsp;MARKS</span></td><td>On the right of every question&rsquo;s header bar: what that
question carries. It is repeated as <b>[7 Marks]</b> under the question, as on the paper, and a <b>Marks</b> line gives
its marks in every paper it appeared in (some changed size: T1-13 was 7 marks in Jun 23 but 4 in Mar 24).</td></tr>
<tr><td><span class="bdg star">&#9733; LEARN THIS ONE FIRST</span></td><td>The most likely version: the one that has
repeated with the same numbers, or the newest paper&rsquo;s version. Solid header bar.</td></tr>
<tr><td><span class="bdg var">ALSO ASKED</span></td><td>The other papers&rsquo; versions of the
same topic. Same method, different numbers. Light header bar.</td></tr>
<tr><td><b>Card number</b></td><td>The prediction card from the Prediction Sheet (for example <b>T1-07</b>; <b>V</b>
means a past-paper variant of that card), so you can cross-check against the sheet.</td></tr>
<tr><td><b>Marking scheme</b></td><td>Exactly what earns each mark. Every solution step carries a matching
<b>+marks</b> chip.</td></tr>
<tr><td><b>Final answer</b></td><td>The green box: what the examiner checks first.</td></tr>
</table>"""))

w('<div class="sec">The colour key</div>')
w(T("""<table class="key">
<tr><td style="width:36%"><span class="vd lock">LOCK &middot; ALL 4 PAPERS</span></td><td>Set in <b>all four</b> past
papers (4/4). Expect it.</td></tr>
<tr><td><span class="vd vhi">VERY HIGH &middot; 3 OF 4 PAPERS</span></td><td>Set in three of the four (3/4).</td></tr>
<tr><td><span class="bdg t1">TIER 1 &middot; SAME VALUES REPEAT</span></td><td>This exact question, numbers included,
has been set more than once. Learn the answer itself.</td></tr>
<tr><td><span class="bdg tp">TIER 1 &middot; PROMOTED</span></td><td>Filed as Tier 2 on the sheet, but it repeats with
identical values (see the corrections).</td></tr>
<tr><td><span class="bdg t2">TIER 2 &middot; SAME TOPIC, NEW NUMBERS</span></td><td>The topic always comes, the numbers
change. Learn the <b>method</b>.</td></tr>
<tr><td><span class="bdg t3">TIER 3 &middot; PROBABLE / AMBUSH</span></td><td>That version was asked once.</td></tr>
<tr><td><span class="bdg cnone">NO CALCULUS</span></td><td>Arithmetic, algebra and matrices only. <b>Doable from square
one.</b></td></tr>
<tr><td><span class="bdg clite">CALCULUS-LITE</span></td><td>The Laplace <b>table</b> does the calculus; you only do
algebra.</td></tr>
<tr><td><span class="bdg cheavy">CALCULUS</span></td><td>Needs real differentiation or integration. Each one shows that
step from zero.</td></tr>
</table>
<p><b>Verdict vs tier:</b> the verdict says how often the <i>topic</i> comes up; the tier says whether the
<i>numbers</i> repeat. A LOCK topic with a Tier 2 card (for example QR) will certainly be asked, with new numbers.</p>
<p><b>Unit colours:</b>
<span class="bdg" style="background:#1b4ed8;color:#fff">UNIT I</span>
<span class="bdg" style="background:#0c7268;color:#fff">UNIT II</span>
<span class="bdg" style="background:#6b26c9;color:#fff">UNIT III</span>
<span class="bdg" style="background:#b0560a;color:#fff">UNIT IV</span>
<span class="bdg" style="background:#b8123f;color:#fff">UNIT V</span></p>"""))

# quick map: all 26 topics on one page
w('<div class="brk"></div><div class="sec">Quick map &mdash; all ' + str(N_TOPICS) + ' topics, unit-wise</div>')
w(T("""<p class="small">From the frequency table in section 3 of the Prediction Sheet. Each cell is the slot the topic took
in that paper, <b>marks in brackets</b>; an (i)/(ii) part is half of a 10-mark 2023 question. <b>Comes for</b> = its marks
in Mar 24, the current pattern (2023 marks, marked *, where Mar 24 did not set it). <b>Calculus?</b>
<span class="bdg sm cnone">NONE</span> none &middot; <span class="bdg sm clite">LITE</span> table + algebra &middot;
<span class="bdg sm cheavy">YES</span> real calculus. LOCK = all 4 papers &middot; VERY HIGH = 3 of 4.</p>"""))
rows = ['<table class="qm"><tr><th style="width:5%">#</th><th style="width:29.5%">Topic</th><th style="width:11%">Verdict</th>'
        + "".join(f'<th style="width:8.5%;text-align:center">{p.replace(" ", "&nbsp;")}</th>' for p in PAPERS)
        + '<th style="width:8%;text-align:center;font-size:7.8pt">Comes<br>for</th><th style="width:12.5%">Calculus?</th></tr>']
for U in UNITS:
    rows.append(f'<tr class="uh"><td colspan="9" style="background:{UCOL[U["cls"]]}">UNIT {U["num"]} &mdash; {U["name"]}</td></tr>')
    for t in U["topics"]:
        rows.append(f'<tr><td><b>{t["id"]}</b></td><td>{T(t["name"])}</td><td>{VTINY[t["v"]]}</td>'
                    + "".join(f'<td class="s">{cell_short(c)}</td>' for c in t["parsed"])
                    + f'<td class="s"><b>{t["comes"][0]}</b>{"*" if not t["parsed"][3] else ""}</td>'
                    + f'<td class="cb">{calc_tiny(t["calcs"])}</td></tr>')
w("".join(rows) + "</table>")

w('<div class="brk"></div><div class="sec">Three corrections to earlier material</div>')
w(T("""<div class="fix"><b class="k">1. The ODE system is a Tier-1 repeat (II.3).</b> The system
$x' - 2y = cos 2t$, $y' + 2x = sin 2t$, $x(0) = 1$, $y(0) = 0$ was set in <b>three of the four papers</b> with
identical values: Mar 24 Q4d, and Apr 23 Q3c and Jun 23 Q4c, where it is worded as a &ldquo;particle moving along a
plane curve&rdquo;. The Prediction Sheet filed it as a different-values question; here it is promoted to Tier 1.</div>
<div class="fix"><b class="k">2. Jun 23&rsquo;s positive-definite matrix is NOT positive definite (V.3).</b> Its
leading minors are $8$, $20$ and <b>$0$</b>, so $mat{8,-6,2;-6,7,-4;2,-4,3}$ is only <b>positive semi-definite</b>
(eigenvalues $0$, $3$, $15$). Earlier material said &ldquo;yes&rdquo;; that has been fixed.</div>
<div class="fix"><b class="k">3. Some answers are &ldquo;no&rdquo; or &ldquo;infinitely many&rdquo;.</b> Apr 23&rsquo;s
least-squares problem has <b>infinitely many</b> solutions (IV.2). The Mar 24 set of four matrices is <b>not</b> a
basis, and Jun 23&rsquo;s three vectors are <b>dependent</b> (III.5). Jun 23&rsquo;s matrix is <b>not</b> Hermitian (V.4).
Each is worked in full, so trust a &ldquo;no&rdquo; when you get one.</div>"""))

def count(unit_nums, calc=None):
    return sum(1 for U in UNITS if U["num"] in unit_nums for t in U["topics"] for b in t["entries"]
               if calc is None or b["meta"]["calc"] == calc)
n345 = count({"III", "IV", "V"}); n345_none = count({"III", "IV", "V"}, "none")
assert n345 == n345_none, "a Unit III-V answer is not flagged no-calculus"
w('<div class="sec">If you are starting from square one</div>')
w(T(f"""<table class="key">
<tr><td style="width:24%"><span class="bdg" style="background:#6b26c9;color:#fff">UNIT III</span>
<span class="bdg" style="background:#b0560a;color:#fff">UNIT IV</span>
<span class="bdg" style="background:#b8123f;color:#fff">UNIT V</span></td>
<td><span class="bdg cnone">NO CALCULUS</span> in all <b>{n345}</b> answers. These three units are 60 of the 100 marks.</td></tr>
<tr><td><span class="bdg" style="background:#0c7268;color:#fff">UNIT II</span></td>
<td>{count({"II"}, "lite")} of {count({"II"})} answers are <span class="bdg clite">CALCULUS-LITE</span>; the rest need
real calculus, shown step by step from zero.</td></tr>
<tr><td><span class="bdg" style="background:#1b4ed8;color:#fff">UNIT I</span></td>
<td>{count({"I"}, "heavy")} of {count({"I"})} answers are <span class="bdg cheavy">CALCULUS</span>. Do this unit last.</td></tr>
</table>
<p><b>Order:</b> read Part B (matrix toolkit), then do Units III, IV and V. Then read Part A (calculus from zero) and do
Unit II. Do Unit I last. The book is still printed I &rarr; V so you can find any question by its unit.</p>"""))

w('<div class="sec">About the marking schemes</div>')
w(T("""<p>MSRIT does not publish its marking schemes. The schemes here follow standard <b>step-marking</b>: marks for
the correct formula or method, for each key intermediate result, and for the final answer. A wrong final answer can
still earn most of the marks if the method is shown, so <b>always write the formula before you use it</b>.</p>"""))
w('</div>')
front.part_a(H)
front.part_b(H)

# ------------------------------------------------------------------ units
def restyle(b, first):
    """Turn an Answer Book block into this edition's form: no forced page break, and a
    LEARN-FIRST / ALSO-ASKED badge in place of the VARIANT badge."""
    h = b["html"]
    h = h.replace('<div class="brk"></div>', "", 1) if h.startswith('<div class="brk"></div>') else h
    h = h.replace('<span class="bdg var">VARIANT</span>', "")
    if first:
        h = h.replace('<div class="qhead vh">', '<div class="qhead">', 1)
        tag = '<span class="bdg star">&#9733; LEARN THIS ONE FIRST</span>'
    else:
        h = h.replace('<div class="qhead">', '<div class="qhead vh">', 1)
        tag = '<span class="bdg var">ALSO ASKED</span>'
    assert h.count('<div class="qmeta"><div>') == 1
    return h.replace('<div class="qmeta"><div>', '<div class="qmeta"><div>' + tag, 1)

for U in UNITS:
    w(f'<div class="brk"></div><div class="{U["cls"]}"><div class="banner"><div class="bt">UNIT {U["num"]} &mdash; '
      f'{U["name"]}</div><div class="bs">{U["sub"]}</div></div>')
    choose = T('<b class="k">Which question to answer.</b> ' + U["choose"])
    w(f'<div class="ubox">{choose}<br><b class="k">Calculus in this unit.</b> {T(U["calc"])}</div>')
    ix = ['<table class="ix"><tr><th style="width:7%">Topic</th><th>LOCK and Very-high topics in this unit</th>'
          '<th style="width:15%">Verdict</th>'
          + "".join(f'<th style="width:8%;text-align:center">{p.replace(" ", "&nbsp;")}</th>' for p in PAPERS)
          + '<th style="width:8%;text-align:center">Comes for</th><th style="width:5%;text-align:center">Ans.</th></tr>']
    for t in U["topics"]:
        ix.append(f'<tr><td><b>{t["id"]}</b></td><td>{T(t["name"])}<br>{calc_badges(t["calcs"])}</td>'
                  f'<td>{VSHORT[t["v"]]}</td>' + "".join(f'<td style="text-align:center">{cell_short(c)}</td>' for c in t["parsed"])
                  + f'<td class="cfm">{t["comes"][0]}{"*" if not t["parsed"][3] else ""} marks</td>'
                  + f'<td style="text-align:center"><b>{len(t["entries"])}</b></td></tr>')
    w("".join(ix) + "</table>")
    w(f'<div class="miss"><b>Not in this book</b> (rated Medium, Low or New in the Prediction Sheet; every one is answered '
      f'in the full Answer Book): {T(U["missing"])}</div>')

    for t in U["topics"]:
        head, src, extra = t["comes"]
        w('<div class="brk"></div><div class="thead"><div class="tt">'
          f'<div class="cf"><div class="cfl">COMES FOR</div><div class="cfn">{head}</div><div class="cfl">MARKS</div>'
          f'<div class="cfs">{src}</div>' + (f'<div class="cfs">{extra}</div>' if extra else '') + '</div>'
          f'<span class="tid">{t["id"]}</span><span class="tn">{T(t["name"])}</span>'
          f'<div class="tv">{VERD[t["v"]]}{calc_badges(t["calcs"])}</div></div><div class="tb">')
        w('<table class="sl"><tr>' + "".join(f"<th>{p}</th>" for p in PAPERS) + "</tr><tr>"
          + "".join(f"<td>{cell_long(c)}</td>" for c in t["parsed"]) + "</tr></table>")
        al = []
        for k, b in enumerate(t["entries"], 1):
            mt = b["meta"]
            al.append(f'<tr><td style="width:4%"><b>{k}</b></td><td class="c" style="width:13%">{mt["card"]}</td>'
                      f'<td>{mt["title"]}</td><td class="w">{core.worth(b["slots"], mt["marks"])}</td></tr>')
        w(f'<b class="k">Answered below ({len(t["entries"])}):</b><table class="al">' + "".join(al) + "</table>")
        if t.get("law"): w(f'<div style="margin-top:6px"><b class="k">Travels with:</b> {T(t["law"])}</div>')
        if t.get("note"): w(f'<div style="margin-top:4px"><b class="k">Note:</b> {T(t["note"])}</div>')
        if t["pointers"]:
            w('<div class="ptr"><b class="k">Also part of this topic, answered once under another topic:</b><ul>'
              + "".join(f"<li><b>{nb(s)}</b> ({core.slot_marks(s)} marks) &rarr; see <b>{tid}</b> ({card})</li>" for s, tid, card in t["pointers"])
              + "</ul></div>")
        w("</div></div>")
        for k, b in enumerate(t["entries"]):
            w(restyle(b, first=(k == 0)))
    w("</div>")

# ------------------------------------------------------------------ write and render
doc = ("<!doctype html><html><head><meta charset='utf-8'><title>24CS31 LOCK and Very-High Answers</title>"
       f"<style>{CSS}</style></head><body>" + "".join(H) + "</body></html>")
out_html = os.path.join(HERE, "..", "24CS31_LOCK_VeryHigh_Answers.html")
out_pdf = os.path.join(HERE, "..", "24CS31_LOCK_VeryHigh_Answers.pdf")
open(out_html, "w", encoding="utf-8").write(doc)
print(f"{N_TOPICS} topics ({N_LOCK} LOCK, {N_VH} Very high), {N_Q} answers")
chrome = next((p for p in ["/opt/pw-browsers/chromium-1243/chrome-linux64/chrome",
                           "/opt/pw-browsers/chromium-1194/chrome-linux/chrome"] if os.path.exists(p)), None)
if chrome:
    subprocess.run([chrome, "--headless", "--disable-gpu", "--no-sandbox", "--no-pdf-header-footer",
                    "--run-all-compositor-stages-before-draw", "--virtual-time-budget=20000",
                    f"--print-to-pdf={out_pdf}", "file://" + os.path.abspath(out_html)],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
    print("wrote", os.path.relpath(out_pdf))
else:
    print("wrote", os.path.relpath(out_html), "(no chromium found, PDF not rendered)")

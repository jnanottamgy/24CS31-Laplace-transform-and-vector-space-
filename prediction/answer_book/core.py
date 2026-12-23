"""Core of the 24CS31 Answer Book: a tiny math markup -> HTML converter, CSS, and the question renderer."""
import re

# ---------------------------------------------------------------- math markup
FUN = {'sin','cos','tan','sinh','cosh','tanh','log','ln','det','diag','rank','dim','nul','col','row',
       'cot','sec','csc','exp','max','min','proj','span','tr','Re','Im','adj','null'}
GREEK = {'pi':'&pi;','theta':'&theta;','lambda':'&lambda;','lam':'&lambda;','sigma':'&sigma;','Sigma':'&Sigma;',
         'omega':'&omega;','tau':'&tau;','phi':'&phi;','delta':'&delta;','eps':'&epsilon;','alpha':'&alpha;',
         'beta':'&beta;','mu':'&mu;','Gamma':'&Gamma;','Delta':'&Delta;','rho':'&rho;'}
SYM = {'inf':'&infin;','int':'&int;','sum':'&Sigma;','cdot':'&middot;','times':'&times;','approx':'&asymp;',
       'perp':'&perp;','pm':'&plusmn;','implies':'&rArr;','therefore':'&there4;','sqrt':'&radic;','deg':'&deg;',
       'qed':'&#8718;','dots':'&hellip;','neq':'&ne;'}
KEY = {'frac','mat','vec','cases','sqrt','bf','hat','bar','text','sub','sup'}

def _group(src, i):
    """read a {...} group starting at src[i]=='{'; return (inner, next_index)"""
    depth = 0
    for j in range(i, len(src)):
        if src[j] == '{': depth += 1
        elif src[j] == '}':
            depth -= 1
            if depth == 0: return src[i+1:j], j+1
    raise ValueError("unbalanced braces in: " + src)

def _split_top(s, sep):
    out, depth, cur = [], 0, ''
    for ch in s:
        if ch == '{': depth += 1
        elif ch == '}': depth -= 1
        if ch == sep and depth == 0: out.append(cur); cur = ''
        else: cur += ch
    out.append(cur); return out

def mat_html(rows, cls="mat"):
    body = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f'<span class="{cls}"><table>{body}</table></span>'

def frac_html(n, d):
    return f'<span class="f"><span class="n">{n}</span><span class="d">{d}</span></span>'

def m(src):
    """convert compact math markup to HTML"""
    out, i, n = [], 0, len(src)
    while i < n:
        c = src[i]
        if c in '^_':
            tag = 'sup' if c == '^' else 'sub'
            i += 1
            if i < n and src[i] == '{':
                inner, i = _group(src, i); out.append(f'<{tag}>{m(inner)}</{tag}>')
            elif i < n and src[i].isdigit():
                j = i
                while j < n and src[j].isdigit(): j += 1
                out.append(f'<{tag}>{src[i:j]}</{tag}>'); i = j
            elif i < n and src[i] in 'TH*':
                out.append(f'<{tag}>{src[i]}</{tag}>'); i += 1
            elif i < n and src[i].isalpha():
                j = i
                while j < n and src[j].isalpha(): j += 1
                w = src[i:j]
                if w in SYM or w in GREEK: out.append(f'<{tag}>{m(w)}</{tag}>'); i = j
                else: out.append(f'<{tag}>{m(src[i])}</{tag}>'); i += 1
            elif i < n:
                out.append(f'<{tag}>{m(src[i])}</{tag}>'); i += 1
            continue
        if c == '&':
            mt = re.match(r'&[#a-zA-Z0-9]+;', src[i:])
            if mt: out.append(mt.group(0)); i += len(mt.group(0)); continue
            out.append('&amp;'); i += 1; continue
        if c == '<':
            if i+1 < n and (src[i+1].isalpha() or src[i+1] == '/'):
                j = src.index('>', i); out.append(src[i:j+1]); i = j+1; continue
            if src[i:i+2] == '<=': out.append('&le;'); i += 2; continue
            out.append('&lt;'); i += 1; continue
        if c == '>':
            if src[i:i+2] == '>=': out.append('&ge;'); i += 2; continue
            out.append('&gt;'); i += 1; continue
        if src[i:i+2] == '->': out.append('&rarr;'); i += 2; continue
        if src[i:i+2] == '!=': out.append('&ne;'); i += 2; continue
        if c == '-': out.append('&minus;'); i += 1; continue
        if c == "'":
            j = i
            while j < n and src[j] == "'": j += 1
            out.append({1:'&prime;',2:'&Prime;',3:'&#8244;'}.get(j-i,'&#8244;')); i = j; continue
        if c.isalpha():
            j = i
            while j < n and src[j].isalpha(): j += 1
            w = src[i:j]
            if w in KEY and j < n and src[j] == '{':
                g1, k = _group(src, j)
                if w == 'frac':
                    g2, k = _group(src, k); out.append(frac_html(m(g1), m(g2)))
                elif w == 'mat':
                    out.append(mat_html([[m(x.strip()) for x in _split_top(r, ',')] for r in _split_top(g1, ';')]))
                elif w == 'vec':
                    out.append(mat_html([[m(x.strip())] for x in _split_top(g1, ',')]))
                elif w == 'cases':
                    out.append(mat_html([[m(x.strip()) for x in _split_top(r, ',')] for r in _split_top(g1, ';')], "mat pw"))
                elif w == 'sqrt':
                    inner = m(g1)
                    single = re.fullmatch(r'[A-Za-z]|\d+|' + '|'.join(GREEK), g1)
                    out.append('&radic;' + (inner if single else f'<span class="ov">{inner}</span>'))
                elif w == 'bf': out.append(f'<b>{m(g1)}</b>')
                elif w == 'hat':
                    out.append(f'<i>{g1}&#770;</i>' if re.fullmatch(r'[A-Za-z]', g1) else f'<span class="hat">{m(g1)}</span>')
                elif w == 'bar': out.append(f'<span class="ov">{m(g1)}</span>')
                elif w == 'text': out.append(f'<span class="up">{g1}</span>')
                elif w in ('sub','sup'): out.append(f'<{w}>{m(g1)}</{w}>')
                i = k; continue
            if w in GREEK: out.append(GREEK[w])
            elif w in SYM: out.append(SYM[w])
            elif w in FUN: out.append(f'<span class="up">{w}</span>')
            else: out.append("".join(f'<i>{ch}</i>' for ch in w))
            i = j; continue
        out.append(c); i += 1
    return "".join(out)

def T(text, *args):
    """prose with $math$ segments; @0 @1 ... are replaced by extra html args"""
    parts = re.split(r'(\$[^$]*\$)', text)
    html = "".join(m(p[1:-1]) if p.startswith('$') and p.endswith('$') and len(p) > 1 else p for p in parts)
    for k, a in enumerate(args): html = html.replace(f'@{k}', a)
    return html

def D(src):
    """a displayed equation line: pure math unless it contains $...$ prose segments"""
    return '<div class="eq">' + (T(src) if '$' in src else m(src)) + '</div>'

# ---------------------------------------------------------------- stylesheet
CSS = r"""
@page{size:A4;margin:13mm 12.5mm 14mm 12.5mm}
*{box-sizing:border-box}
body{font-family:"DejaVu Serif",Georgia,serif;font-size:10.2pt;line-height:1.52;color:#15171c;margin:0}
i{font-style:italic}
.up{font-style:normal}
.ov{text-decoration:overline}
.hat{position:relative}
h1{font-size:26pt;margin:0 0 4px;letter-spacing:-.5px}
h2{font-size:15pt;margin:0 0 8px}
p{margin:5px 0}
ul,ol{margin:5px 0 5px 20px;padding:0} li{margin:3px 0}
.eq{margin:7px 0 7px 10px}
.brk{page-break-before:always}
.avoid{page-break-inside:avoid}
.small{font-size:9pt}.muted{color:#5b6472}

/* unit themes */
.u0{--ac:#1d2433;--lt:#eef1f6;--md:#c9d2e4}
.u1{--ac:#1b4ed8;--lt:#eef2ff;--md:#c3d0fb}
.u2{--ac:#0c7268;--lt:#e9faf6;--md:#b3e6dc}
.u3{--ac:#6b26c9;--lt:#f4eefe;--md:#d9c6f7}
.u4{--ac:#b0560a;--lt:#fff3e6;--md:#f7d3ab}
.u5{--ac:#b8123f;--lt:#fdecf1;--md:#f7c0cf}

/* badges */
.bdg{display:inline-block;border-radius:11px;padding:1px 9px;font-size:7.9pt;font-weight:700;letter-spacing:.3px;
     margin:0 4px 3px 0;font-family:"DejaVu Sans",sans-serif;white-space:nowrap}
.t1{background:#0d7a45;color:#fff}.t2{background:#b8842a;color:#fff}.t3{background:#7a4fa3;color:#fff}
.tp{background:#0d7a45;color:#fff;box-shadow:0 0 0 2px #f2c94c}
.cnone{background:#e3f5ea;color:#0a5c33;border:1.3px solid #0d7a45}
.clite{background:#fff4d6;color:#7a5600;border:1.3px solid #c28a00}
.cheavy{background:#fde4e4;color:#9c1c22;border:1.3px solid #c0262d}
.mk{background:#15171c;color:#fff}
.var{background:#fff;color:var(--ac);border:1.3px solid var(--ac)}

/* unit banner */
.banner{background:var(--ac);color:#fff;border-radius:7px;padding:17px 21px 15px;margin:0 0 9px}
.banner .bt{font-size:22pt;font-weight:700;line-height:1.15}
.banner .bs{font-size:11.3pt;margin-top:5px;opacity:.96}
.ubox{background:var(--lt);border:1.5px solid var(--md);border-radius:6px;padding:11px 16px;margin:0 0 12px}
.ubox b.k{color:var(--ac)}
table.ix{width:100%;border-collapse:collapse;font-size:8.7pt;margin:6px 0 2px}
table.ix th{background:var(--ac);color:#fff;text-align:left;padding:4px 7px;font-size:8.6pt}
table.ix td{border-bottom:1px solid #d7dce4;padding:2.5px 7px;vertical-align:middle;line-height:1.3}
table.ix tr:nth-child(even) td{background:#fafbfd}

/* question block */
.qhead{background:var(--ac);color:#fff;border-radius:6px 6px 0 0;padding:10px 15px 8px;margin-top:4px}
.qhead.vh{background:var(--lt);color:var(--ac);border:1.6px solid var(--ac);border-bottom:none}
.qhead .card{display:inline-block;background:rgba(255,255,255,.22);border-radius:4px;padding:1px 9px;margin-right:9px;
             font-size:11pt;font-weight:700;font-family:"DejaVu Sans",sans-serif}
.qhead.vh .card{background:var(--ac);color:#fff}
.qhead .qt{font-size:13.3pt;font-weight:700}
.qhead .mkr{float:right;background:#fff;color:var(--ac);border-radius:6px;padding:2px 11px;margin:0 0 2px 12px;
            font-size:12.5pt;font-weight:700;font-family:"DejaVu Sans",sans-serif;white-space:nowrap}
.qhead.vh .mkr{background:var(--ac);color:#fff}
.qbox .qmk{text-align:right;font-weight:700;color:var(--ac);font-family:"DejaVu Sans",sans-serif;font-size:9.6pt;margin-top:5px}
.qmeta{background:var(--lt);border:1.6px solid var(--ac);border-top:none;border-radius:0 0 6px 6px;padding:7px 15px 6px;
       margin-bottom:13px;font-size:9.3pt}
.qmeta .row{margin-top:2px}
.qmeta b{color:var(--ac)}
.lbl{font-family:"DejaVu Sans",sans-serif;font-size:8.6pt;font-weight:700;letter-spacing:.9px;color:var(--ac);
     text-transform:uppercase;margin:15px 0 5px;page-break-after:avoid}
.qbox{border:2px solid var(--ac);background:#fff;border-radius:5px;padding:11px 15px;page-break-inside:avoid}
table.ms{width:100%;border-collapse:collapse;font-size:9.6pt;page-break-inside:avoid}
table.ms th{background:var(--ac);color:#fff;text-align:left;padding:5px 9px;font-size:8.8pt;font-family:"DejaVu Sans",sans-serif}
table.ms td{border-bottom:1px solid #d7dce4;padding:5px 9px;vertical-align:top}
table.ms td.n{width:6%;text-align:center;color:var(--ac);font-weight:700}
table.ms td.mm{width:11%;text-align:center;font-weight:700;background:var(--lt)}
table.ms tr.tot td{border-top:2px solid var(--ac);border-bottom:none;font-weight:700;background:var(--lt)}
.need{background:#fff8e8;border-left:5px solid #b8842a;border-radius:0 5px 5px 0;padding:10px 15px;page-break-inside:avoid}
.need ul{margin:4px 0 0 18px}
.calc{border-radius:5px;padding:10px 15px;page-break-inside:avoid}
.calc.none{background:#eefaf2;border:1.6px solid #0d7a45}
.calc.lite{background:#fffaeb;border:1.6px solid #c28a00}
.calc.heavy{background:#fff1f1;border:1.6px solid #c0262d}
.calc .ct{font-family:"DejaVu Sans",sans-serif;font-weight:700;font-size:9.4pt;margin-bottom:3px}
.calc.none .ct{color:#0a5c33}.calc.lite .ct{color:#7a5600}.calc.heavy .ct{color:#9c1c22}
ol.st{counter-reset:st;margin:0;padding:0;list-style:none}
ol.st>li{counter-increment:st;position:relative;padding:0 0 0 35px;margin:0 0 13px;page-break-inside:avoid}
ol.st>li::before{content:counter(st);position:absolute;left:0;top:1px;width:24px;height:24px;background:var(--ac);color:#fff;
   border-radius:50%;text-align:center;font-size:10pt;line-height:24px;font-weight:700;font-family:"DejaVu Sans",sans-serif}
ol.st>li .sh{font-weight:700;color:var(--ac)}
.plus{display:inline-block;background:var(--ac);color:#fff;border-radius:9px;padding:0 7px;font-size:8.2pt;margin-left:7px;
      font-family:"DejaVu Sans",sans-serif;font-weight:700;vertical-align:1px}
.ans{background:#ecf9f0;border:2.2px solid #0d7a45;border-radius:6px;padding:10px 15px;page-break-inside:avoid}
.ans .at{font-family:"DejaVu Sans",sans-serif;font-weight:700;color:#0a5c33;font-size:9.4pt;letter-spacing:.5px;margin-bottom:2px}
.warn{background:#fdf3f3;border-left:5px solid #b23b3b;border-radius:0 5px 5px 0;padding:9px 15px;page-break-inside:avoid}
.warn b{color:#8a2525}
.note{background:#f4f6fa;border-left:5px solid var(--ac);border-radius:0 5px 5px 0;padding:9px 15px;page-break-inside:avoid}
.fix{background:#fff6dd;border:2px solid #e0a800;border-radius:6px;padding:10px 15px;margin:0 0 12px;page-break-inside:avoid}
.fix b.k{color:#8a5a00}

/* math layout */
.mat{display:inline-block;vertical-align:middle;position:relative;padding:2px 7px;margin:0 2px}
.mat::before,.mat::after{content:"";position:absolute;top:0;bottom:0;width:4px;border:1.1px solid #15171c}
.mat::before{left:0;border-right:none}.mat::after{right:0;border-left:none}
.mat.pw::after{display:none}.mat.pw td{text-align:left;padding-right:10px!important}
.mat table{border-collapse:collapse}
.mat td{padding:0 4px!important;text-align:center;font-size:.92em;line-height:1.24;border:none!important;background:transparent!important}
.f{display:inline-block;vertical-align:-.46em;text-align:center;margin:0 2px}
.f .n{display:block;border-bottom:1.1px solid #15171c;padding:0 3px}
.f .d{display:block;padding:0 3px}

/* front matter */
.cover{border:3px solid #15171c;border-radius:8px;padding:22px 24px;margin-bottom:14px}
.cover .sub{font-size:12pt;color:#3a4252;margin-top:3px}
table.key{width:100%;border-collapse:collapse;font-size:9.6pt;margin:6px 0}
table.key td{border-bottom:1px solid #dfe3ea;padding:6px 8px;vertical-align:middle}
table.ft{width:100%;border-collapse:collapse;font-size:9.6pt;margin:6px 0;page-break-inside:avoid}
table.ft th{background:#1d2433;color:#fff;text-align:left;padding:5px 9px;font-size:8.8pt;font-family:"DejaVu Sans",sans-serif}
table.ft td{border-bottom:1px solid #dfe3ea;padding:5px 9px;vertical-align:middle}
table.ft tr:nth-child(even) td{background:#f7f8fb}
.pbox{border:1.6px solid #c9d2e4;background:#f7f9fc;border-radius:6px;padding:11px 16px;margin:8px 0;page-break-inside:avoid}
.pbox .pt{font-weight:700;color:#1d2433;font-size:10.5pt;margin-bottom:3px}
.ex{background:#fff;border:1px dashed #9aa6bb;border-radius:5px;padding:7px 12px;margin:6px 0}
.sec{background:#1d2433;color:#fff;border-radius:6px;padding:11px 17px;font-size:16pt;font-weight:700;margin:0 0 10px}
"""

# ---------------------------------------------------------------- renderer
TIER = {1:('t1','TIER 1 &middot; SAME VALUES REPEAT'), 2:('t2','TIER 2 &middot; SAME TOPIC, NEW NUMBERS'),
        3:('t3','TIER 3 &middot; PROBABLE / AMBUSH'), 'P':('tp','TIER 1 &middot; PROMOTED')}
CALC = {'none':('cnone','NO CALCULUS'), 'lite':('clite','CALCULUS-LITE'), 'heavy':('cheavy','CALCULUS')}
CALC_DEFAULT = {
 'none': "No calculus anywhere in this question. Everything below is arithmetic, algebra and matrix work.",
 'lite': "You never integrate or differentiate by hand here. The Laplace <b>table</b> does that work for you; "
         "everything you write is algebra.",
 'heavy': "This question needs real calculus. The box below shows exactly which step, and how to do it from zero."}

# ---------------------------------------------------------------- marks of every question slot
# From the four papers (Prediction Sheet section 11).
# 2023 papers: Q1-Q6 are a(6) + b(7) + c(7); Q7-Q10 are a(10) + b(10).
# Mar 24 (the current pattern): Q1-Q4 a(2) + b(4) + c(7) + d(7); Q5-Q7 a(6) + b(7) + c(7);
# Q8 a(10) + b(10); Q9-Q10 a(5) + b(5) + c(10).
_P23 = {f"Q{q}{p}": mk for q in range(1, 7) for p, mk in zip("abc", (6, 7, 7))}
_P23.update({f"Q{q}{p}": 10 for q in range(7, 11) for p in "ab"})
_P24 = {f"Q{q}{p}": mk for q in range(1, 5) for p, mk in zip("abcd", (2, 4, 7, 7))}
_P24.update({f"Q{q}{p}": mk for q in range(5, 8) for p, mk in zip("abc", (6, 7, 7))})
_P24.update({"Q8a": 10, "Q8b": 10})
_P24.update({f"Q{q}{p}": mk for q in (9, 10) for p, mk in zip("abc", (5, 5, 10))})
PATTERN = {"Apr 23": _P23, "Jun 23": _P23, "Sep 23": _P23, "Mar 24": _P24}

SLOT = re.compile(r"(Apr|Jun|Sep|Mar)(?:\s|&nbsp;)+(23|24)(?:\s|&nbsp;)+(Q\d+[a-d]?(?:\((?:i|ii)\))?)")
def slots(text):
    """every paper slot named in a text, e.g. ['Apr 23 Q2b', 'Mar 24 Q1c']"""
    out = []
    for mo in SLOT.finditer(text):
        s = f"{mo.group(1)} {mo.group(2)} {mo.group(3)}"
        if s not in out: out.append(s)
    return out

def slot_marks(slot):
    """'Mar 24 Q1b' -> 4.  A 2023 (i)/(ii) part is counted as half of its 10-mark question."""
    paper, q = slot[:6], slot[7:]
    mk = PATTERN[paper][q.split("(")[0]]
    return mk // 2 if q.endswith(("(i)", "(ii)")) else mk

def worth(slot_list, marks=None):
    """'7 marks: Apr 23 Q2b, Mar 24 Q1c', grouped by marks; with no slots, just the marks"""
    if not slot_list: return f"<b>{marks} marks</b>"
    groups = {}
    for s in slot_list: groups.setdefault(slot_marks(s), []).append(s.replace(" ", "&nbsp;"))
    out = " &nbsp;&middot;&nbsp; ".join(f"<b>{mk} marks</b> in {', '.join(v)}" for mk, v in groups.items())
    if any(s.endswith(("(i)", "(ii)")) for s in slot_list):
        out += ' <span class="muted">(an (i)/(ii) part is half of a 10-mark 2023 question)</span>'
    return out

def badges(tier, calc, marks, variant=False):
    tc, tt = TIER[tier]; cc, ct = CALC[calc]
    v = '<span class="bdg var">VARIANT</span>' if variant else ''
    return f'{v}<span class="bdg {tc}">{tt}</span><span class="bdg {cc}">{ct}</span>'

def question(H, *, card, tier, calc, marks, section, appeared, title, q, scheme, steps, answer,
             need=None, calcnote=None, watch=None, variant=False, newpage=True, intro=None):
    ms = sum(x[1] for x in scheme); ss = sum(x[1] for x in steps)
    assert abs(ms - marks) < 1e-9, f"{card} {title}: scheme sums to {ms}, not {marks}"
    assert abs(ss - marks) < 1e-9, f"{card} {title}: steps sum to {ss}, not {marks}"
    w = H.append
    if newpage and not variant: w('<div class="brk"></div>')
    w('<div class="avoid">')
    sl = slots(appeared)
    assert not sl or marks in {slot_marks(x) for x in sl}, f"{card} {title}: {marks} marks matches none of {sl}"
    w(f'<div class="qhead{" vh" if variant else ""}"><span class="mkr">{marks}&nbsp;MARKS</span>'
      f'<span class="card">{card}</span><span class="qt">{title}</span></div>')
    w(f'<div class="qmeta"><div>{badges(tier, calc, marks, variant)}</div>'
      f'<div class="row"><b>Section:</b> {section} &nbsp;&middot;&nbsp; <b>Appeared in:</b> {appeared}</div>'
      f'<div class="row"><b>Marks:</b> {worth(sl, marks)}</div></div></div>')
    if intro: w(f'<div class="note" style="margin-bottom:6px">{intro}</div>')
    w('<div class="lbl">The question</div>')
    w(f'<div class="qbox">{q}<div class="qmk">[{marks} Marks]</div></div>')
    w('<div class="lbl">Marking scheme &mdash; where the marks are</div>')
    rows = "".join(f'<tr><td class="n">{i}</td><td>{t}</td><td class="mm">{mk}</td></tr>' for i, (t, mk) in enumerate(scheme, 1))
    w(f'<table class="ms"><tr><th style="width:6%">#</th><th>What the examiner looks for</th><th style="width:11%;text-align:center">Marks</th></tr>'
      f'{rows}<tr class="tot"><td></td><td>Total</td><td class="mm">{marks}</td></tr></table>')
    cc = CALC[calc][1].title() if calc != 'lite' else 'Calculus-lite'
    w('<div class="lbl">Where is the calculus?</div>')
    w(f'<div class="calc {calc}"><div class="ct">{CALC[calc][1]}</div>{calcnote or CALC_DEFAULT[calc]}</div>')
    if need:
        w('<div class="lbl">What you need to know</div>'); w(f'<div class="need">{need}</div>')
    w('<div class="lbl">Full solution</div><ol class="st">')
    for t, mk, body in steps:
        chip = f'<span class="plus">+{mk} mark{"s" if mk != 1 else ""}</span>' if mk else ''
        w(f'<li><span class="sh">{T(t)}</span>{chip}<div>{body}</div></li>')
    w('</ol>')
    w(f'<div class="ans"><div class="at">FINAL ANSWER</div>{answer}</div>')
    if watch:
        w('<div class="lbl">Watch out</div>')
        w('<div class="warn"><ul>' + "".join(f'<li>{x}</li>' for x in watch) + '</ul></div>')

def unit_banner(H, cls, num, name, sub, box, index_rows):
    w = H.append
    w(f'<div class="brk"></div><div class="{cls}"><div class="banner"><div class="bt">UNIT {num} &mdash; {name}</div>'
      f'<div class="bs">{sub}</div></div><div class="ubox">{box}</div>')
    w('<table class="ix"><tr><th style="width:11%">Card</th><th>Question in this unit (importance order)</th>'
      '<th style="width:13%">Section</th><th style="width:7%">Marks</th><th style="width:15%">Calculus?</th></tr>')
    for card, title, sec, mk, calc in index_rows:
        cc, ct = CALC[calc]
        w(f'<tr><td style="white-space:nowrap"><b>{card.replace(" V","&nbsp;V")}</b></td><td>{title}</td><td>{sec}</td><td style="text-align:center">{mk}</td>'
          f'<td><span class="bdg {cc}">{ct}</span></td></tr>')
    w('</table>')

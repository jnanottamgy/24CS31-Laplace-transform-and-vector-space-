from core import T, D, m, question, unit_banner

STEP_SVG = """<svg width="250" height="100" viewBox="0 0 250 100" style="display:block;margin:6px 0">
<line x1="20" y1="80" x2="240" y2="80" stroke="#15171c" stroke-width="1.4"/><line x1="30" y1="92" x2="30" y2="8" stroke="#15171c" stroke-width="1.4"/>
<line x1="30" y1="80" x2="120" y2="80" stroke="#0c7268" stroke-width="3"/><line x1="120" y1="30" x2="232" y2="30" stroke="#0c7268" stroke-width="3"/>
<line x1="120" y1="80" x2="120" y2="30" stroke="#0c7268" stroke-width="1.2" stroke-dasharray="4 3"/>
<circle cx="120" cy="80" r="4" fill="#fff" stroke="#0c7268" stroke-width="2"/><circle cx="120" cy="30" r="4" fill="#0c7268"/>
<text x="116" y="96" font-size="12" font-style="italic">a</text><text x="18" y="34" font-size="12">1</text><text x="236" y="96" font-size="12" font-style="italic">t</text>
<text x="150" y="22" font-size="11" fill="#0c7268">u(t&#8722;a)</text></svg>"""

DELTA_SVG = """<svg width="250" height="100" viewBox="0 0 250 100" style="display:block;margin:6px 0">
<line x1="20" y1="80" x2="240" y2="80" stroke="#15171c" stroke-width="1.4"/><line x1="30" y1="92" x2="30" y2="8" stroke="#15171c" stroke-width="1.4"/>
<line x1="30" y1="80" x2="232" y2="80" stroke="#0c7268" stroke-width="3"/>
<line x1="120" y1="80" x2="120" y2="16" stroke="#0c7268" stroke-width="3"/><polygon points="113,20 127,20 120,6" fill="#0c7268"/>
<text x="116" y="96" font-size="12" font-style="italic">a</text><text x="236" y="96" font-size="12" font-style="italic">t</text>
<text x="128" y="22" font-size="11" fill="#0c7268">area = 1</text><text x="150" y="60" font-size="11" fill="#0c7268">&#948;(t&#8722;a)</text></svg>"""

def build(H):
    unit_banner(H, "u2", "II", "Application of Laplace Transforms",
      "Answer <b>Q3 or Q4</b> &middot; each is a(2) + b(4) + c(7) + d(7) = 20 marks",
      T("""<b class="k">Which question to answer:</b> the one containing the <b>piecewise (Heaviside) function</b> (T1-08). In
all four papers an <b>ODE-type problem</b> sits next to it, and that pair alone is 14 marks.<br>
<b class="k">Calculus check, and good news:</b> most of this unit is <b>calculus-lite</b>. The Laplace method exists
precisely to <b>turn calculus into algebra</b>: derivatives become multiplication by $s$ through a formula, and the
table converts back. The ODE questions (T2-05) look like calculus but are really <b>simultaneous equations and
partial fractions</b>. Only the log-inverse (T1-09) and convolution (T1-11) need actual calculus."""),
      [("T1-08","Piecewise function via Heaviside: <i>t</i><sup>2</sup>, 4<i>t</i>, 8","Q3c","7","lite"),
       ("T1-08 V","Heaviside: cos <i>t</i>, cos 2<i>t</i>, cos 3<i>t</i>","Q4b","7","lite"),
       ("T1-08 V","Heaviside: 1, <i>t</i>, <i>t</i><sup>2</sup>","Q3b","7","lite"),
       ("T1-09","<i>L</i><sup>&minus;1</sup> of log((<i>s</i><sup>2</sup>+1)/(<i>s</i>(<i>s</i>+1)))","Q3b","4","heavy"),
       ("T1-09 V","<i>L</i><sup>&minus;1</sup> of log((<i>s</i><sup>2</sup>+9)/(<i>s</i>(<i>s</i>+9)(<i>s</i>&minus;9)))","Q4a","6","heavy"),
       ("T1-11","Convolution: <i>L</i><sup>&minus;1</sup>{<i>s</i><sup>2</sup>/((<i>s</i><sup>2</sup>+<i>a</i><sup>2</sup>)(<i>s</i><sup>2</sup>+<i>b</i><sup>2</sup>))}","Q3b","7","heavy"),
       ("T1-11 V","Convolution with <i>a</i> = 1, <i>b</i> = 2","Q4c","7","heavy"),
       ("T1-11 V","Verify the convolution theorem, <i>t</i> and cos <i>t</i>","Q4c","7","heavy"),
       ("T1-11 V","State and prove the convolution theorem","Q3a","6","heavy"),
       ("T2-05 &#9733;","<b>Promoted.</b> The ODE system: <i>x</i>&prime; &minus; 2<i>y</i> = cos 2<i>t</i>, <i>y</i>&prime; + 2<i>x</i> = sin 2<i>t</i> (3 papers)","Q4d / Q3c / Q4c","7","lite"),
       ("T2-05 V","<i>y</i>&#8244; + 2<i>y</i>&Prime; &minus; <i>y</i>&prime; &minus; 2<i>y</i> = 0","Q4c","7","lite"),
       ("T2-05 V","<i>y</i>&Prime; + 4<i>y</i>&prime; + 3<i>y</i> = <i>e</i><sup>&minus;<i>t</i></sup>, <i>y</i>(0) = <i>y</i>&prime;(0) = 0","Q3c","7","lite"),
       ("T2-05 V","Same ODE, <i>y</i>(0) = <i>y</i>&prime;(0) = 1","Q4b","7","lite"),
       ("T2-05 V","System: <i>x</i>&prime; &minus; <i>y</i> = <i>e</i><sup>&minus;<i>t</i></sup>, <i>y</i>&prime; + <i>x</i> = sin <i>t</i>","Q3c","7","lite"),
       ("T2-08","<i>L</i><sup>&minus;1</sup>{(3<i>s</i>+2)/(<i>s</i><sup>2</sup>&minus;<i>s</i>&minus;2)}","Q4b","4","lite"),
       ("T2-08 V","Two short inverses (Apr 23)","Q3a","6","lite"),
       ("T2-08 V","<i>L</i><sup>&minus;1</sup> with a shift, and <i>L</i><sup>&minus;1</sup>{tan<sup>&minus;1</sup>(2/<i>s</i>)}","Q3a","6","heavy"),
       ("T2-08 V","<i>L</i><sup>&minus;1</sup>{(5<i>s</i>+3)/((<i>s</i>&minus;1)(<i>s</i><sup>2</sup>+2<i>s</i>+5))}","Q4a","6","lite"),
       ("T2-15","Define the Dirac-delta function and sketch it","Q3a","2","none"),
       ("T2-15 V","Define the unit step function and graph it","Q4a","2","none"),
       ("T3-05","The LR circuit","Q3d","7","lite")])

    # ================================================================ T1-08
    question(H, card="T1-08", tier=1, calc="lite", marks=7, section="Q3c",
      appeared="Apr 23 Q4b &middot; Mar 24 Q3c &mdash; <b>identical function both times</b> &middot; <span class='muted'>(Heaviside in all four papers)</span>",
      title="Piecewise function via the Heaviside function, then its transform",
      q=T("Express the function")+D("f(t) = cases{t^2, 0 < t < 2; 4t, 2 < t < 4; 8, t > 4}")+T("in terms of the Heaviside (unit step) function, and hence find its Laplace transform."),
      scheme=[(T("Write $f$ as a sum of switches: $t^2 + (4t - t^2)u(t-2) + (8 - 4t)u(t-4)$"),2),
              (T("Rewrite $4t - t^2$ in terms of $(t-2)$"),1),(T("Rewrite $8 - 4t$ in terms of $(t-4)$"),1),
              ("Apply the second shifting theorem to each term",2),("Final answer",1)],
      calcnote=T("""<b>No integrating, no differentiating.</b> You need three table entries, $L{1} = frac{1}{s}$, $L{t} = frac{1}{s^2}$,
$L{t^2} = frac{2}{s^3}$, plus the <b>second shifting theorem</b> $L{g(t-a)u(t-a)} = e^{-as}G(s)$. The rest is
expanding brackets such as $(tau + 2)^2$."""),
      need=T("""<ul><li><b>The unit step</b> $u(t-a)$ is a switch: $0$ before $t = a$, $1$ after.</li>
<li><b>Switch pattern:</b> $f = f_1 + (f_2 - f_1)u(t - a_1) + (f_3 - f_2)u(t - a_2)$. Each switch removes the old piece and installs the new one.</li>
<li><b>The trap:</b> second shifting only works when the bracket is written in terms of $(t - a)$. So you must rewrite it.</li></ul>"""),
      steps=[("Write f as a sum of switches.",2,
              D("f(t) = t^2 + (4t - t^2) u(t-2) + (8 - 4t) u(t-4)")+
              T("<b>Check it.</b> For $0 < t < 2$ both switches are off: $f = t^2$. For $2 < t < 4$: $t^2 + 4t - t^2 = 4t$. For $t > 4$: $4t + 8 - 4t = 8$. All correct.")),
             ("Rewrite the first bracket in terms of (t − 2).",1,
              T("Put $t = tau + 2$, so $tau = t - 2$:")+
              D("4t - t^2 = 4(tau+2) - (tau+2)^2 = 4tau + 8 - tau^2 - 4tau - 4 = 4 - tau^2")),
             ("Rewrite the second bracket in terms of (t − 4).",1,
              T("Put $t = tau + 4$:")+D("8 - 4t = 8 - 4(tau + 4) = -8 - 4tau")),
             ("Second shifting on each term.",2,
              D("L{t^2} = frac{2}{s^3}")+
              D("L{(4 - (t-2)^2)u(t-2)} = e^{-2s}(frac{4}{s} - frac{2}{s^3})")+
              D("L{(-8 - 4(t-4))u(t-4)} = e^{-4s}(-frac{8}{s} - frac{4}{s^2})")),
             ("Add.",1, D("L{f(t)} = frac{2}{s^3} + e^{-2s}(frac{4}{s} - frac{2}{s^3}) + e^{-4s}(-frac{8}{s} - frac{4}{s^2})"))],
      answer=D("L{f(t)} = frac{2}{s^3} + e^{-2s}(frac{4}{s} - frac{2}{s^3}) - e^{-4s}(frac{8}{s} + frac{4}{s^2})"),
      watch=[T("<b>The most common mistake in Unit II:</b> writing $e^{-2s} L{4t - t^2}$ without rewriting. That is wrong and loses most of the marks."),
             T("Use <b>differences</b> $(4t - t^2)$, not the new piece $4t$ on its own."),
             T("Each exponent must match its switch: the term switched on at $t = 2$ carries $e^{-2s}$.")])

    question(H, card="T1-08 V", tier=1, calc="lite", marks=7, section="Q4b", variant=True, appeared="Jun 23 Q4b",
      title="Heaviside: cos <i>t</i>, cos 2<i>t</i>, cos 3<i>t</i>",
      q=T("Express")+D("f(t) = cases{cos t, 0 < t < pi; cos 2t, pi < t < 2pi; cos 3t, t > 2pi}")+T("in terms of the Heaviside function, and hence find its Laplace transform."),
      scheme=[("Sum-of-switches form",2),(T("Rewrite with $t = tau + pi$"),1),(T("Rewrite with $t = tau + 2pi$"),1),("Second shifting",2),("Final answer",1)],
      calcnote=T("Same as above. The only extra facts are two trig ones: $cos(x + 2pi) = cos x$ (going round a full circle changes nothing) and $cos(x + pi) = -cos x$."),
      steps=[("Sum of switches.",2, D("f = cos t + (cos 2t - cos t)u(t - pi) + (cos 3t - cos 2t)u(t - 2pi)")),
             ("Rewrite with t = τ + π.",1, T("$cos 2t = cos(2tau + 2pi) = cos 2tau$ and $cos t = cos(tau + pi) = -cos tau$, so")+D("cos 2t - cos t = cos 2tau + cos tau")),
             ("Rewrite with t = τ + 2π.",1, T("$cos 3t = cos(3tau + 6pi) = cos 3tau$ and $cos 2t = cos(2tau + 4pi) = cos 2tau$, so")+D("cos 3t - cos 2t = cos 3tau - cos 2tau")),
             ("Second shifting.",2, D("L{(cos 2t - cos t)u(t - pi)} = e^{-pi s}(frac{s}{s^2+4} + frac{s}{s^2+1})")+
              D("L{(cos 3t - cos 2t)u(t - 2pi)} = e^{-2pi s}(frac{s}{s^2+9} - frac{s}{s^2+4})")),
             ("Add.",1, D("L{f} = frac{s}{s^2+1} + e^{-pi s}(frac{s}{s^2+4} + frac{s}{s^2+1}) + e^{-2pi s}(frac{s}{s^2+9} - frac{s}{s^2+4})"))],
      answer=D("L{f} = frac{s}{s^2+1} + e^{-pi s}(frac{s}{s^2+4} + frac{s}{s^2+1}) + e^{-2pi s}(frac{s}{s^2+9} - frac{s}{s^2+4})"),
      watch=[T("Watch the sign in step 2: $-cos t$ becomes $-(-cos tau) = +cos tau$.")])

    question(H, card="T1-08 V", tier=1, calc="lite", marks=7, section="Q3b", variant=True, appeared="Sep 23 Q3b",
      title="Heaviside: 1, <i>t</i>, <i>t</i><sup>2</sup>",
      q=T("Express")+D("f(t) = cases{1, 0 < t <= 1; t, 1 < t <= 2; t^2, t > 2}")+T("in terms of the Heaviside function, and hence find its Laplace transform."),
      scheme=[("Sum-of-switches form",2),(T("$t - 1 = tau$"),1),(T("$t^2 - t = tau^2 + 3tau + 2$ with $t = tau + 2$"),1),("Second shifting",2),("Final answer",1)],
      calcnote=T("Table entries and the second shifting theorem only. The one expansion is $(tau+2)^2 = tau^2 + 4tau + 4$."),
      steps=[("Sum of switches.",2, D("f = 1 + (t - 1)u(t-1) + (t^2 - t)u(t-2)")),
             ("First bracket, t = τ + 1.",1, D("t - 1 = tau")),
             ("Second bracket, t = τ + 2.",1, D("t^2 - t = (tau+2)^2 - (tau + 2) = tau^2 + 3tau + 2")),
             ("Second shifting.",2, D("L{(t-1)u(t-1)} = frac{e^{-s}}{s^2}, &nbsp;&nbsp; L{(t^2 - t)u(t-2)} = e^{-2s}(frac{2}{s^3} + frac{3}{s^2} + frac{2}{s})")),
             ("Add.",1, D("L{f} = frac{1}{s} + frac{e^{-s}}{s^2} + e^{-2s}(frac{2}{s^3} + frac{3}{s^2} + frac{2}{s})"))],
      answer=D("L{f} = frac{1}{s} + frac{e^{-s}}{s^2} + e^{-2s}(frac{2}{s^3} + frac{3}{s^2} + frac{2}{s})"))

    # ================================================================ T1-09
    question(H, card="T1-09", tier=1, calc="heavy", marks=4, section="Q3b",
      appeared="Apr 23 Q4a (6 marks) &middot; Mar 24 Q3b (4 marks) &mdash; <b>identical expression</b>",
      title="Inverse transform of a logarithm",
      q=T("Evaluate $L^{-1}{log(frac{s^2 + 1}{s(s+1)})}$."),
      intro="In Apr 23 this was worth 6 marks with the same working; the extra marks went to steps 2 and 3.",
      scheme=[(T("Split the log: $F = ln(s^2+1) - ln s - ln(s+1)$"),1),(T("Differentiate: $F'(s)$"),1),
              (T("Invert $F'$ term by term"),1),(T("Use $L^{-1}{F'} = -t f(t)$ to get $f$"),1)],
      calcnote=T("""<b>The trick:</b> there is no table entry for $L^{-1}$ of a log. But the <b>derivative</b> of a log is a simple
fraction, which <i>is</i> in the table. So you differentiate first, invert, then undo with the rule
$L^{-1}{F'(s)} = -t f(t)$.<br><b>The calculus:</b> $frac{d}{ds} ln(g) = frac{g'}{g}$. For example
$frac{d}{ds} ln(s^2+1) = frac{2s}{s^2+1}$, and $frac{d}{ds} ln(s+1) = frac{1}{s+1}$."""),
      steps=[("Split the log with the rules ln(a/b) = ln a − ln b and ln(ab) = ln a + ln b.",1, D("F(s) = ln(s^2+1) - ln s - ln(s+1)")),
             ("Differentiate.",1, D("F'(s) = frac{2s}{s^2+1} - frac{1}{s} - frac{1}{s+1}")),
             ("Invert each term from the table.",1, D("L^{-1}{F'(s)} = 2 cos t - 1 - e^{-t}")),
             ("Use $L^{-1}{F'} = -t f(t)$, and divide by $-t$.",1, D("-t f(t) = 2 cos t - 1 - e^{-t} &nbsp;&nbsp;implies&nbsp;&nbsp; f(t) = frac{1 + e^{-t} - 2 cos t}{t}"))],
      answer=D("L^{-1}{log frac{s^2+1}{s(s+1)}} = frac{1 + e^{-t} - 2 cos t}{t}"),
      watch=[T("Do not forget the minus: $L^{-1}{F'} = -t f$, so dividing flips every sign."),
             T("$L^{-1}{frac{1}{s}} = 1$, not $t$.")])

    question(H, card="T1-09 V", tier=1, calc="heavy", marks=6, section="Q4a", variant=True, appeared="Sep 23 Q4a",
      title="Inverse transform of log((<i>s</i><sup>2</sup>+9)/(<i>s</i>(<i>s</i>+9)(<i>s</i>&minus;9)))",
      q=T("Find the inverse Laplace transform of $log(frac{s^2+9}{s(s+9)(s-9)})$."),
      scheme=[("Split the log into four terms",1),("Differentiate",2),("Invert each term",2),(T("Divide by $-t$"),1)],
      calcnote=T("Identical method to the one above, with four log terms instead of three."),
      steps=[("Split.",1, D("F(s) = ln(s^2+9) - ln s - ln(s+9) - ln(s-9)")),
             ("Differentiate.",2, D("F'(s) = frac{2s}{s^2+9} - frac{1}{s} - frac{1}{s+9} - frac{1}{s-9}")),
             ("Invert.",2, D("L^{-1}{F'} = 2 cos 3t - 1 - e^{-9t} - e^{9t}")),
             ("Divide by −t.",1, D("f(t) = frac{1 + e^{9t} + e^{-9t} - 2 cos 3t}{t} = frac{1 + 2 cosh 9t - 2 cos 3t}{t}"))],
      answer=D("f(t) = frac{1 + 2 cosh 9t - 2 cos 3t}{t}"),
      watch=[T("$e^{9t} + e^{-9t} = 2 cosh 9t$. Either form is fine.")])

    # ================================================================ T1-11
    question(H, card="T1-11", tier=1, calc="heavy", marks=7, section="Q3b / Q4c",
      appeared="Apr 23 Q3b &middot; Jun 23 Q3b &mdash; <b>identical</b> &middot; <span class='muted'>(convolution in all four papers)</span>",
      title="Convolution theorem: the standard inverse",
      q=T("Find $L^{-1}{frac{s^2}{(s^2+a^2)(s^2+b^2)}}$ using the convolution theorem."),
      scheme=[(T("Write the fraction as a product $frac{s}{s^2+a^2} times frac{s}{s^2+b^2}$"),1),
              (T("Identify $f = cos at$ and $g = cos bt$"),1),(T("Write the convolution integral $int_0^t cos au cos b(t-u) du$"),1),
              ("Product-to-sum identity",1),("Integrate",2),(T("Simplify to $frac{a sin at - b sin bt}{a^2 - b^2}$"),1)],
      calcnote=T("""<b>One integral</b> of a cosine: $int cos(ku + c) du = frac{sin(ku + c)}{k}$. Before integrating, turn the
product of cosines into a sum with $cos A cos B = frac{1}{2}[cos(A+B) + cos(A-B)]$.<br>
<b>The convolution theorem</b> says: if $L^{-1}{F} = f$ and $L^{-1}{G} = g$, then $L^{-1}{F G} = int_0^t f(u) g(t-u) du$."""),
      steps=[("Write it as a product.",1, D("frac{s^2}{(s^2+a^2)(s^2+b^2)} = frac{s}{s^2+a^2} times frac{s}{s^2+b^2}")),
             ("Identify each inverse.",1, D("L^{-1}{frac{s}{s^2+a^2}} = cos at, &nbsp;&nbsp; L^{-1}{frac{s}{s^2+b^2}} = cos bt")),
             ("Write the convolution.",1, D("L^{-1}{...} = int_0^t cos(au) cos(b(t-u)) du")),
             ("Product to sum.",1, D("cos(au)cos(bt - bu) = frac{1}{2}[cos((a-b)u + bt) + cos((a+b)u - bt)]")),
             ("Integrate from 0 to t.",2,
              D("frac{1}{2}[frac{sin((a-b)u + bt)}{a-b} + frac{sin((a+b)u - bt)}{a+b}]_0^t = frac{1}{2}[frac{sin at - sin bt}{a - b} + frac{sin at + sin bt}{a + b}]")),
             ("Combine over $a^2 - b^2$.",1,
              T("The numerator is $(a+b)(sin at - sin bt) + (a-b)(sin at + sin bt) = 2a sin at - 2b sin bt$:")+
              D("= frac{a sin at - b sin bt}{a^2 - b^2}"))],
      answer=D("L^{-1}{frac{s^2}{(s^2+a^2)(s^2+b^2)}} = frac{a sin at - b sin bt}{a^2 - b^2} &nbsp;&nbsp; (a != b)"),
      watch=["Check the limits carefully: at <i>u</i> = <i>t</i> both sines become sin <i>at</i>; at <i>u</i> = 0 they are sin <i>bt</i> and &minus;sin <i>bt</i>."])

    question(H, card="T1-11 V", tier=1, calc="heavy", marks=7, section="Q4c", variant=True, appeared="Sep 23 Q4c",
      title=T("Convolution with $a = 1$, $b = 2$"),
      q=T("Using the convolution theorem, find the inverse Laplace transform of $frac{s^2}{(s^2+1)(s^2+4)}$."),
      scheme=[("Write as a product",1),(T("$f = cos t$, $g = cos 2t$"),1),("Convolution integral",1),("Product to sum",1),("Integrate",2),("Final answer",1)],
      calcnote=T("Exactly the general case above with $a = 1$, $b = 2$. You can quote the result and substitute, but showing the integral is safer for marks."),
      steps=[("Product.",1, D("frac{s}{s^2+1} times frac{s}{s^2+4}")),
             ("Inverses.",1, T("$cos t$ and $cos 2t$.")),
             ("Convolution.",1, D("int_0^t cos u cos 2(t - u) du")),
             ("Product to sum.",1, D("cos u cos(2t - 2u) = frac{1}{2}[cos(2t - u) + cos(3u - 2t)]")),
             ("Integrate.",2, D("frac{1}{2}[-sin(2t - u) + frac{sin(3u - 2t)}{3}]_0^t = frac{1}{2}[(sin 2t - sin t) + frac{sin t + sin 2t}{3}]")),
             ("Simplify.",1, D("= frac{1}{2} times frac{4 sin 2t - 2 sin t}{3} = frac{2 sin 2t - sin t}{3}"))],
      answer=D("L^{-1}{frac{s^2}{(s^2+1)(s^2+4)}} = frac{2 sin 2t - sin t}{3}"),
      watch=[T("Check with the general formula: $frac{1 times sin t - 2 sin 2t}{1 - 4} = frac{2 sin 2t - sin t}{3}$. It matches.")])

    question(H, card="T1-11 V", tier=1, calc="heavy", marks=7, section="Q4c", variant=True, appeared="Mar 24 Q4c",
      title=T("Verify the convolution theorem for $f_1 = t$, $f_2 = cos t$"),
      q=T("Verify the convolution theorem for the pair of functions $f_1(t) = t$ and $f_2(t) = cos t$."),
      scheme=[(T("State the theorem $L{f_1 * f_2} = F_1 F_2$"),1),(T("Right side: $frac{1}{s^2} times frac{s}{s^2+1} = frac{1}{s(s^2+1)}$"),1),
              (T("Write $t * cos t = int_0^t u cos(t-u) du$"),1),("Integrate by parts",2),(T("$= 1 - cos t$"),1),(T("Left side $L{1 - cos t} = frac{1}{s(s^2+1)}$: equal, so verified"),1)],
      calcnote=T("One <b>integration by parts</b>: $u$ (the variable) gets differentiated to $1$, and $cos(t-u)$ integrates to $-sin(t-u)$. Note that $frac{d}{du}sin(t-u) = -cos(t-u)$."),
      steps=[("State the theorem.",1, T("$L{f_1 * f_2} = L{f_1} times L{f_2}$, where $(f_1 * f_2)(t) = int_0^t f_1(u) f_2(t-u) du$.")),
             ("Right-hand side.",1, D("L{t} times L{cos t} = frac{1}{s^2} times frac{s}{s^2+1} = frac{1}{s(s^2+1)}")),
             ("Write the convolution.",1, D("t * cos t = int_0^t u cos(t - u) du")),
             ("Integrate by parts.",2, D("= [-u sin(t - u)]_0^t + int_0^t sin(t - u) du = 0 + [cos(t - u)]_0^t")),
             ("Evaluate.",1, D("= cos 0 - cos t = 1 - cos t")),
             ("Left-hand side, and compare.",1, D("L{1 - cos t} = frac{1}{s} - frac{s}{s^2+1} = frac{(s^2+1) - s^2}{s(s^2+1)} = frac{1}{s(s^2+1)}")+
              T("Both sides equal $frac{1}{s(s^2+1)}$, so <b>the theorem is verified</b>."))],
      answer=T("Both sides equal $frac{1}{s(s^2+1)}$; the convolution $t * cos t = 1 - cos t$."))

    question(H, card="T1-11 V", tier=1, calc="heavy", marks=6, section="Q3a", variant=True, appeared="Sep 23 Q3a",
      title="State and prove the convolution theorem",
      q="State and prove the convolution theorem.",
      scheme=[("Correct statement, with the definition of the convolution",1),(T("Write $L{f*g}$ as a double integral"),1),
              (T("Swap the order of integration, describing the region $0 <= u <= t$"),2),(T("Substitute $v = t - u$"),1),("Conclude",1)],
      calcnote=T("A double integral, with its order swapped. The region is the wedge $0 <= u <= t < inf$: described as &ldquo;$u$ from $0$ to $t$, then $t$ from $0$ to $inf$&rdquo;, or equally as &ldquo;$t$ from $u$ to $inf$, then $u$ from $0$ to $inf$&rdquo;."),
      steps=[("Statement.",1, T("If $L{f} = F(s)$ and $L{g} = G(s)$, then $L{f * g} = F(s) G(s)$, where $(f * g)(t) = int_0^t f(u) g(t - u) du$.")),
             ("Write it out.",1, D("L{f * g} = int_0^inf e^{-st} [int_0^t f(u) g(t-u) du] dt")),
             ("Swap the order (region 0 ≤ u ≤ t).",2, D("= int_0^inf f(u) [int_u^inf e^{-st} g(t-u) dt] du")),
             ("Substitute v = t − u in the inner integral.",1, D("int_u^inf e^{-st} g(t-u) dt = int_0^inf e^{-s(u+v)} g(v) dv = e^{-su} G(s)")),
             ("Conclude.",1, D("L{f * g} = G(s) int_0^inf e^{-su} f(u) du = F(s) G(s) &nbsp; qed"))],
      answer=T("$L{f * g} = F(s) G(s)$, i.e. $L^{-1}{F G} = int_0^t f(u) g(t-u) du$."))

    # ================================================================ T2-05 PROMOTED
    question(H, card="T2-05 &#9733;", tier='P', calc="lite", marks=7, section="Q4d &middot; or Q3c / Q4c in the &ldquo;particle&rdquo; wording",
      appeared="Mar 24 Q4d &middot; Apr 23 Q3c &middot; Jun 23 Q4c &mdash; <b>the same system, same values, three papers</b>",
      title="The ODE system that keeps coming back",
      intro=T("""<b>Why this is promoted to Tier 1.</b> The Prediction Sheet listed this under T2-05 as a different-values
topic. But the particle question in Apr 23 and Jun 23 is <b>exactly this system</b>, written as $y' + 2x = sin 2t$,
$x' - 2y = cos 2t$, $x(0) = 1$, $y(0) = 0$. With the Mar 24 question, that makes three papers with identical values.
Learn this one end to end."""),
      q=T("<b>Mar 24 wording:</b> Using Laplace transforms, solve")+D("frac{dx}{dt} - 2y = cos 2t, &nbsp;&nbsp; frac{dy}{dt} + 2x = sin 2t, &nbsp;&nbsp; x(0) = 1, y(0) = 0.")+
        T("<b>Apr 23 / Jun 23 wording:</b> The coordinates $(x, y)$ of a particle moving along a plane curve satisfy $y' + 2x = sin 2t$, "
          "$x' - 2y = cos 2t$, $t > 0$. Given $x(0) = 1$, $y(0) = 0$, show using Laplace transforms that the particle moves along "
          "the curve $4x^2 + 4xy + 5y^2 = 4$."),
      scheme=[(T("Transform both equations with $L{x'} = sX - x(0)$"),2),(T("Solve the pair for $X(s)$"),2),
              (T("Invert: $x = cos 2t + frac{1}{2} sin 2t$"),1),(T("Find $Y$ and invert: $y = -sin 2t$"),1),
              ("Verify; or, in the particle wording, show the curve equation",1)],
      calcnote=T("""<b>This is the Laplace method doing what it was invented for.</b> The derivative rule turns $x'$ into
$sX - 1$, which is just a formula. After that you have <b>two simultaneous equations</b> in $X$ and $Y$, which is
school algebra. The table then turns $X$ and $Y$ back into functions of $t$. You never integrate or differentiate by hand."""),
      need=T("""<ul><li>$L{x'} = sX - x(0)$, &nbsp; $L{y'} = sY - y(0)$.</li>
<li>$L{cos 2t} = frac{s}{s^2+4}$, &nbsp; $L{sin 2t} = frac{2}{s^2+4}$.</li>
<li>Eliminating a variable from two equations: multiply them so one variable has matching coefficients, then add or subtract.</li></ul>"""),
      steps=[("Transform both equations, using x(0) = 1 and y(0) = 0.",2,
              D("(sX - 1) - 2Y = frac{s}{s^2+4} &nbsp;&nbsp;implies&nbsp;&nbsp; sX - 2Y = 1 + frac{s}{s^2+4} &nbsp;&nbsp; ...(i)")+
              D("(sY - 0) + 2X = frac{2}{s^2+4} &nbsp;&nbsp;implies&nbsp;&nbsp; 2X + sY = frac{2}{s^2+4} &nbsp;&nbsp; ...(ii)")),
             ("Eliminate Y: multiply (i) by s and (ii) by 2, then add.",2,
              D("s^2 X - 2sY = s + frac{s^2}{s^2+4}, &nbsp;&nbsp; 4X + 2sY = frac{4}{s^2+4}")+
              T("Adding, the $Y$ terms cancel:")+
              D("(s^2 + 4) X = s + frac{s^2 + 4}{s^2 + 4} = s + 1 &nbsp;&nbsp;implies&nbsp;&nbsp; X = frac{s + 1}{s^2 + 4}")),
             ("Invert X.",1,
              T("Split the fraction, making the second piece match the sin entry:")+
              D("X = frac{s}{s^2+4} + frac{1}{2} times frac{2}{s^2+4} &nbsp;&nbsp;implies&nbsp;&nbsp; x(t) = cos 2t + frac{1}{2} sin 2t")),
             ("Find Y from (ii), and invert.",1,
              D("sY = frac{2}{s^2+4} - 2X = frac{2 - 2s - 2}{s^2+4} = frac{-2s}{s^2+4} &nbsp;&nbsp;implies&nbsp;&nbsp; Y = frac{-2}{s^2+4} &nbsp;&nbsp;implies&nbsp;&nbsp; y(t) = -sin 2t")),
             ("Check, and finish the particle wording.",1,
              T("<b>Check:</b> $x' - 2y = (-2 sin 2t + cos 2t) + 2 sin 2t = cos 2t$. Correct. And $x(0) = 1$, $y(0) = 0$. Correct.<br>"
                "<b>Particle wording:</b> substitute into $4x^2 + 4xy + 5y^2$:")+
              D("4x^2 = 4cos^2 2t + 4 sin 2t cos 2t + sin^2 2t")+
              D("4xy = -4 sin 2t cos 2t - 2 sin^2 2t, &nbsp;&nbsp; 5y^2 = 5 sin^2 2t")+
              T("Adding, the cross terms cancel and the $sin^2$ terms add to $4 sin^2 2t$, so the total is $4(cos^2 2t + sin^2 2t) = 4$. "
                "<b>The particle moves on $4x^2 + 4xy + 5y^2 = 4$.</b> $qed$"))],
      answer=T("$x(t) = cos 2t + frac{1}{2} sin 2t$, &nbsp;&nbsp; $y(t) = -sin 2t$ &nbsp;&nbsp; (and these satisfy $4x^2 + 4xy + 5y^2 = 4$)."),
      watch=[T("Put the initial conditions in <b>at the transform step</b>. That is the whole advantage of the method."),
             T("The right-hand side of the eliminated equation simplifies to just $s + 1$. If yours does not, recheck step 1."),
             "In the particle wording the last mark is for <b>showing</b> the curve equation, so do the substitution, not just the solution."])

    question(H, card="T2-05 V", tier=2, calc="lite", marks=7, section="Q4c", variant=True, appeared="Apr 23 Q4c",
      title="A third-order ODE",
      q=T("Solve $y''' + 2y'' - y' - 2y = 0$, given $y(0) = 0$, $y'(0) = 0$, $y''(0) = 6$, by applying Laplace transforms."),
      scheme=[("Transform every term with the initial conditions",2),(T("Factorise $s^3 + 2s^2 - s - 2 = (s-1)(s+1)(s+2)$"),1),
              (T("$Y = frac{6}{(s-1)(s+1)(s+2)}$"),1),("Partial fractions",2),("Invert",1)],
      calcnote=T("Formula for the third derivative: $L{y'''} = s^3 Y - s^2 y(0) - s y'(0) - y''(0)$. Here only $y''(0) = 6$ survives. Then it is algebra."),
      steps=[("Transform.",2, D("[s^3 Y - 6] + 2[s^2 Y] - [sY] - 2Y = 0 &nbsp;&nbsp;implies&nbsp;&nbsp; (s^3 + 2s^2 - s - 2) Y = 6")),
             ("Factorise by grouping.",1, D("s^3 + 2s^2 - s - 2 = s^2(s+2) - (s+2) = (s+2)(s^2 - 1) = (s-1)(s+1)(s+2)")),
             ("Solve for Y.",1, D("Y = frac{6}{(s-1)(s+1)(s+2)}")),
             ("Partial fractions by cover-up.",2,
              T("$frac{6}{(s-1)(s+1)(s+2)} = frac{A}{s-1} + frac{B}{s+1} + frac{C}{s+2}$. &nbsp;"
                "$s = 1$: $A = frac{6}{2 times 3} = 1$. &nbsp; $s = -1$: $B = frac{6}{(-2)(1)} = -3$. &nbsp; $s = -2$: $C = frac{6}{(-3)(-1)} = 2$.")),
             ("Invert.",1, D("y(t) = e^t - 3e^{-t} + 2e^{-2t}"))],
      answer=D("y(t) = e^t - 3e^{-t} + 2e^{-2t}"),
      watch=[T("Check: $y(0) = 1 - 3 + 2 = 0$; $y'(0) = 1 + 3 - 4 = 0$; $y''(0) = 1 - 3 + 8 = 6$. All three conditions hold.")])

    question(H, card="T2-05 V", tier=2, calc="lite", marks=7, section="Q3c", variant=True, appeared="Jun 23 Q3c",
      title=T("$y'' + 4y' + 3y = e^{-t}$ with $y(0) = y'(0) = 0$"),
      q=T("Solve $y'' + 4y' + 3y = e^{-t}$, given $y(0) = 0$, $y'(0) = 0$, by the method of Laplace transforms."),
      scheme=[("Transform with the initial conditions",2),(T("$Y = frac{1}{(s+1)^2 (s+3)}$"),1),
              (T("Partial fractions: $B = frac{1}{2}$"),1),(T("$C = frac{1}{4}$"),1),(T("$A = -frac{1}{4}$"),1),("Invert",1)],
      calcnote=T("Algebra only. One table entry you might not have met: $L^{-1}{frac{1}{(s+a)^2}} = t e^{-at}$ (first shifting applied to $L{t} = frac{1}{s^2}$)."),
      steps=[("Transform; both boundary terms are 0.",2, D("s^2 Y + 4sY + 3Y = frac{1}{s+1} &nbsp;&nbsp;implies&nbsp;&nbsp; (s+1)(s+3) Y = frac{1}{s+1}")),
             ("Solve. Note the repeated factor.",1, D("Y = frac{1}{(s+1)^2 (s+3)} = frac{A}{s+1} + frac{B}{(s+1)^2} + frac{C}{s+3}")),
             ("Find B: put s = −1.",1, T("$1 = A(s+1)(s+3) + B(s+3) + C(s+1)^2$. At $s = -1$: $1 = 2B$, so $B = frac{1}{2}$.")),
             ("Find C: put s = −3.",1, T("$1 = 4C$, so $C = frac{1}{4}$.")),
             ("Find A: put s = 0.",1, T("$1 = 3A + 3B + C = 3A + frac{3}{2} + frac{1}{4}$, so $3A = -frac{3}{4}$ and $A = -frac{1}{4}$.")),
             ("Invert.",1, D("y(t) = -frac{1}{4} e^{-t} + frac{1}{2} t e^{-t} + frac{1}{4} e^{-3t}"))],
      answer=D("y(t) = -frac{1}{4} e^{-t} + frac{1}{2} t e^{-t} + frac{1}{4} e^{-3t}"),
      watch=[T("When the forcing term $e^{-t}$ shares the factor $(s+1)$ with the left side, you get a <b>repeated</b> factor, and you need both $frac{A}{s+1}$ and $frac{B}{(s+1)^2}$.")])

    question(H, card="T2-05 V", tier=2, calc="lite", marks=7, section="Q4b", variant=True, appeared="Sep 23 Q4b",
      title=T("Same ODE, but $y(0) = y'(0) = 1$"),
      q=T("Solve, by using Laplace transforms, $y'' + 4y' + 3y = e^{-t}$ given that $y(0) = y'(0) = 1$."),
      scheme=[("Transform, now with non-zero boundary terms",2),(T("Solve for $Y$"),1),("Partial fractions for both pieces",3),("Combine and invert",1)],
      calcnote=T("Same as the previous question, except the initial conditions now add terms. Pure algebra plus the table."),
      steps=[("Transform. Here y(0) = y′(0) = 1, so the boundary terms appear.",2,
              D("[s^2 Y - s - 1] + 4[sY - 1] + 3Y = frac{1}{s+1} &nbsp;&nbsp;implies&nbsp;&nbsp; (s^2 + 4s + 3) Y = frac{1}{s+1} + s + 5")),
             ("Solve for Y.",1, D("Y = frac{1}{(s+1)^2 (s+3)} + frac{s+5}{(s+1)(s+3)}")),
             ("Partial fractions.",3,
              T("The first piece is the previous question&rsquo;s: $-frac{1/4}{s+1} + frac{1/2}{(s+1)^2} + frac{1/4}{s+3}$.<br>"
                "Second piece: $frac{s+5}{(s+1)(s+3)} = frac{2}{s+1} - frac{1}{s+3}$ (cover-up: at $s = -1$, $frac{4}{2} = 2$; at $s = -3$, $frac{2}{-2} = -1$).")),
             ("Combine and invert.",1, D("Y = frac{7/4}{s+1} + frac{1/2}{(s+1)^2} - frac{3/4}{s+3} &nbsp;&nbsp;implies&nbsp;&nbsp; y = frac{7}{4} e^{-t} + frac{1}{2} t e^{-t} - frac{3}{4} e^{-3t}"))],
      answer=D("y(t) = frac{7}{4} e^{-t} + frac{1}{2} t e^{-t} - frac{3}{4} e^{-3t}"),
      watch=[T("Check: $y(0) = frac{7}{4} - frac{3}{4} = 1$. Correct.")])

    question(H, card="T2-05 V", tier=2, calc="lite", marks=7, section="Q3c", variant=True, appeared="Sep 23 Q3c",
      title=T("System: $x' - y = e^{-t}$, $y' + x = sin t$"),
      q=T("Solve $frac{dx}{dt} - y = e^{-t}$, $frac{dy}{dt} + x = sin t$, given $x(0) = 1$, $y(0) = 0$, using Laplace transforms."),
      scheme=[("Transform both equations",2),(T("Solve for $X$"),2),("Partial fractions and the table",2),(T("Get $y$ from the first equation"),1)],
      calcnote=T("Algebra and the table, plus one table entry worth adding to your list: $L^{-1}{frac{1}{(s^2+1)^2}} = frac{1}{2}(sin t - t cos t)$."),
      steps=[("Transform.",2, D("sX - 1 - Y = frac{1}{s+1}, &nbsp;&nbsp; sY + X = frac{1}{s^2+1}")),
             ("Eliminate Y and solve for X.",2,
              T("From the first equation, $Y = sX - 1 - frac{1}{s+1}$. Substitute into the second:")+
              D("(s^2 + 1)X = frac{1}{s^2+1} + s + frac{s}{s+1} &nbsp;&nbsp;implies&nbsp;&nbsp; X = frac{1}{(s^2+1)^2} + frac{s}{s^2+1} + frac{s}{(s+1)(s^2+1)}")),
             ("Partial fractions, then the table.",2,
              T("$frac{s}{(s+1)(s^2+1)} = -frac{1/2}{s+1} + frac{1}{2} times frac{s + 1}{s^2+1}$. Collecting:")+
              D("X = frac{1}{(s^2+1)^2} + frac{3}{2} times frac{s}{s^2+1} + frac{1}{2} times frac{1}{s^2+1} - frac{1}{2} times frac{1}{s+1}")+
              D("x(t) = frac{3}{2} cos t + sin t - frac{1}{2} t cos t - frac{1}{2} e^{-t}")),
             ("Get $y$ from $y = x' - e^{-t}$.",1, D("y(t) = -frac{3}{2} sin t + frac{1}{2} cos t + frac{1}{2} t sin t - frac{1}{2} e^{-t}"))],
      answer=T("$x(t) = frac{3}{2} cos t + sin t - frac{1}{2} t cos t - frac{1}{2} e^{-t}$, &nbsp; $y(t) = -frac{3}{2} sin t + frac{1}{2} cos t + frac{1}{2} t sin t - frac{1}{2} e^{-t}$"),
      watch=[T("Check: $x(0) = frac{3}{2} - frac{1}{2} = 1$ and $y(0) = frac{1}{2} - frac{1}{2} = 0$. Correct."),
             "This is the hardest ODE in the set. If it turns up next to an easier question, take the easier one."])

    # ================================================================ T2-08
    question(H, card="T2-08", tier=2, calc="lite", marks=4, section="Q4b",
      appeared="Mar 24 Q4b &middot; <span class='muted'>(a short inverse is in both questions of every paper)</span>",
      title="A short inverse transform by partial fractions",
      q=T("Find the inverse Laplace transform of $frac{3s + 2}{s^2 - s - 2}$."),
      scheme=[("Factorise the denominator",1),(T("$A = frac{8}{3}$"),1),(T("$B = frac{1}{3}$"),1),("Invert",1)],
      calcnote=T("Pure algebra: factorise, partial fractions, then $L^{-1}{frac{1}{s-a}} = e^{at}$."),
      steps=[("Factorise.",1, D("s^2 - s - 2 = (s - 2)(s + 1) &nbsp;&nbsp;implies&nbsp;&nbsp; frac{3s+2}{(s-2)(s+1)} = frac{A}{s-2} + frac{B}{s+1}")),
             ("Cover-up at s = 2.",1, T("$3s + 2 = A(s+1) + B(s-2)$. At $s = 2$: $8 = 3A$, so $A = frac{8}{3}$.")),
             ("Cover-up at s = −1.",1, T("At $s = -1$: $-1 = -3B$, so $B = frac{1}{3}$.")),
             ("Invert.",1, D("L^{-1} = frac{8}{3} e^{2t} + frac{1}{3} e^{-t}"))],
      answer=D("L^{-1}{frac{3s+2}{s^2 - s - 2}} = frac{8}{3} e^{2t} + frac{1}{3} e^{-t}"))

    question(H, card="T2-08 V", tier=2, calc="lite", marks=6, section="Q3a", variant=True, appeared="Apr 23 Q3a",
      title="Two short inverses (Apr 23)",
      q=T("Find (i) $L^{-1}{frac{s^3 + 6s^2 + 12s + 8}{s^6}}$ &nbsp;&nbsp; (ii) $L^{-1}{frac{s e^{-s/2} + pi e^{-s}}{s^2 + pi^2}}$"),
      intro="Usual split: <b>3 + 3</b>.",
      scheme=[("(i) Split into four powers of 1/<i>s</i>",1),(T("(i) $L^{-1}{frac{1}{s^{n+1}}} = frac{t^n}{n!}$"),1),("(i) Final answer",1),
              ("(ii) Split into two terms",1),("(ii) Second shifting",1),("(ii) Simplify the trig",1)],
      calcnote=T("None. (i) is the table entry for powers. (ii) is second shifting in reverse: $L^{-1}{e^{-as}G(s)} = g(t-a)u(t-a)$."),
      steps=[("(i) Split.",1, D("frac{1}{s^3} + frac{6}{s^4} + frac{12}{s^5} + frac{8}{s^6}")),
             ("(i) Use $frac{1}{s^{n+1}} -> frac{t^n}{n!}$.",1, D("frac{t^2}{2!} + 6frac{t^3}{3!} + 12frac{t^4}{4!} + 8frac{t^5}{5!}")),
             ("(i) Simplify.",1, D("= frac{t^2}{2} + t^3 + frac{t^4}{2} + frac{t^5}{15}")),
             ("(ii) Split.",1, D("e^{-s/2} frac{s}{s^2+pi^2} + e^{-s} frac{pi}{s^2+pi^2}")),
             ("(ii) Second shifting.",1, D("cos(pi(t - frac{1}{2})) u(t - frac{1}{2}) + sin(pi(t - 1)) u(t - 1)")),
             ("(ii) Simplify.",1, T("$cos(pi t - frac{pi}{2}) = sin pi t$ and $sin(pi t - pi) = -sin pi t$:")+D("= sin(pi t)[u(t - frac{1}{2}) - u(t - 1)]"))],
      answer=T("(i) $frac{t^2}{2} + t^3 + frac{t^4}{2} + frac{t^5}{15}$ &nbsp;&nbsp;&nbsp; (ii) $sin pi t$ for $frac{1}{2} < t < 1$, and $0$ otherwise"))

    question(H, card="T2-08 V", tier=2, calc="heavy", marks=6, section="Q3a", variant=True, appeared="Jun 23 Q3a",
      title=T("$L^{-1}{frac{e^{-s}(s+2)}{(s+1)^2}}$ and $L^{-1}{tan^{-1} frac{2}{s}}$"),
      q=T("Find (i) $L^{-1}{frac{e^{-s}(s+2)}{(s+1)^2}}$ &nbsp;&nbsp; (ii) $L^{-1}{tan^{-1}(frac{2}{s})}$"),
      intro="Usual split: <b>3 + 3</b>. Part (i) is calculus-free.",
      scheme=[(T("(i) $frac{s+2}{(s+1)^2} = frac{1}{s+1} + frac{1}{(s+1)^2}$"),1),(T("(i) Inverse $(1 + t)e^{-t}$"),1),("(i) Shift by 1",1),
              (T("(ii) Differentiate: $F' = frac{-2}{s^2+4}$"),1),(T("(ii) $L^{-1}{F'} = -sin 2t$"),1),(T("(ii) Divide by $-t$"),1)],
      calcnote=T("(ii) needs one derivative: $frac{d}{ds} tan^{-1}(g) = frac{g'}{1 + g^2}$ with $g = frac{2}{s}$ and $g' = -frac{2}{s^2}$. Same trick as the log questions."),
      steps=[("(i) Split.",1, T("Write $s + 2 = (s+1) + 1$, so $frac{s+2}{(s+1)^2} = frac{1}{s+1} + frac{1}{(s+1)^2}$.")),
             ("(i) Invert.",1, D("L^{-1} = e^{-t} + t e^{-t} = (1 + t) e^{-t}")),
             ("(i) The $e^{-s}$ shifts by 1.",1, D("L^{-1}{frac{e^{-s}(s+2)}{(s+1)^2}} = (1 + (t-1)) e^{-(t-1)} u(t-1) = t e^{-(t-1)} u(t-1)")),
             ("(ii) Differentiate.",1, D("F' = frac{-2/s^2}{1 + 4/s^2} = frac{-2}{s^2 + 4}")),
             ("(ii) Invert.",1, D("L^{-1}{F'} = -sin 2t")),
             ("(ii) Divide by −t.",1, D("-t f(t) = -sin 2t &nbsp;&nbsp;implies&nbsp;&nbsp; f(t) = frac{sin 2t}{t}"))],
      answer=T("(i) $t e^{-(t-1)} u(t-1)$ &nbsp;&nbsp;&nbsp; (ii) $frac{sin 2t}{t}$"))

    question(H, card="T2-08 V", tier=2, calc="lite", marks=6, section="Q4a", variant=True, appeared="Jun 23 Q4a",
      title=T("$L^{-1}{frac{5s+3}{(s-1)(s^2+2s+5)}}$"),
      q=T("Find the inverse Laplace transform of $frac{5s + 3}{(s - 1)(s^2 + 2s + 5)}$."),
      scheme=[(T("Set up $frac{A}{s-1} + frac{Bs+C}{s^2+2s+5}$"),1),(T("$A = 1$"),1),(T("$B = -1$, $C = 2$"),1),
              (T("Complete the square: $s^2 + 2s + 5 = (s+1)^2 + 4$"),1),(T("Split the numerator $-s + 2 = -(s+1) + 3$"),1),("Invert",1)],
      calcnote=T("Algebra. The new idea is <b>completing the square</b>, so that first shifting applies: $frac{s+1}{(s+1)^2 + 4} -> e^{-t} cos 2t$."),
      steps=[("Set up.",1, D("5s + 3 = A(s^2 + 2s + 5) + (Bs + C)(s - 1)")),
             ("s = 1.",1, T("$8 = 8A$, so $A = 1$.")),
             ("Compare coefficients.",1, T("$s^2$: $0 = A + B$, so $B = -1$. &nbsp; Constant: $3 = 5A - C$, so $C = 2$.")),
             ("Complete the square.",1, D("s^2 + 2s + 5 = (s+1)^2 + 4")),
             ("Split the numerator to match.",1, D("frac{-s + 2}{(s+1)^2 + 4} = -frac{s+1}{(s+1)^2+4} + frac{3}{2} times frac{2}{(s+1)^2+4}")),
             ("Invert, with first shifting.",1, D("f(t) = e^t - e^{-t} cos 2t + frac{3}{2} e^{-t} sin 2t"))],
      answer=D("L^{-1}{...} = e^t - e^{-t} cos 2t + frac{3}{2} e^{-t} sin 2t"))

    # ================================================================ T2-15 (Unit II)
    question(H, card="T2-15", tier=2, calc="none", marks=2, section="Q3a", appeared="Mar 24 Q3a",
      title="Define the Dirac-delta function and sketch its graph",
      q="Define the Dirac-delta function and sketch its graph.",
      scheme=[("Definition, with zero width and area 1",1),("A correct sketch",1)],
      steps=[("Definition.",1, T("The Dirac-delta (unit impulse) function $delta(t - a)$ is the limit, as $eps -> 0$, of a rectangular "
               "pulse of width $eps$ and height $frac{1}{eps}$ at $t = a$. It satisfies $delta(t - a) = 0$ for $t != a$, and "
               "$int_{-inf}^inf delta(t - a) dt = 1$. Its transform is $L{delta(t-a)} = e^{-as}$.")),
             ("Sketch.",1, "A single upward arrow at <i>t</i> = <i>a</i>, labelled with area 1:" + DELTA_SVG)],
      answer=T("$delta(t-a) = 0$ for $t != a$, with total area $int delta = 1$. Drawn as an arrow at $t = a$."),
      watch=["<b>Draw the graph.</b> A definition without the sketch usually scores 1 out of 2.",
             "Say <b>area = 1</b>. That is what separates the delta function from &ldquo;a very tall spike&rdquo;."])

    question(H, card="T2-15 V", tier=2, calc="none", marks=2, section="Q4a", variant=True, appeared="Mar 24 Q4a",
      title="Define the unit step function and represent it graphically",
      q="Define the unit step function and represent it graphically.",
      scheme=[("Definition",1),("A correct graph",1)],
      steps=[("Definition.",1, D("u(t - a) = cases{0, t < a; 1, t >= a}")+T("Its transform is $L{u(t-a)} = frac{e^{-as}}{s}$.")),
             ("Graph.",1, "Zero up to <i>t</i> = <i>a</i>, then a jump to 1:" + STEP_SVG)],
      answer=T("$u(t-a) = 0$ for $t < a$ and $1$ for $t >= a$: a step of height 1 at $t = a$."))

    # ================================================================ T3-05
    question(H, card="T3-05", tier=3, calc="lite", marks=7, section="Q3d",
      appeared="Mar 24 Q3d &middot; <span class='muted'>(new in the current format; the syllabus names &ldquo;engineering applications&rdquo;)</span>",
      title="The LR circuit",
      q=T("A voltage $E e^{-at}$ is applied at $t = 0$ to a circuit of inductance $L$ and resistance $R$. Show, using Laplace "
          "transforms, that the current at time $t$ is $frac{E}{R - aL}(e^{-at} - e^{-Rt/L})$."),
      scheme=[(T("Write the circuit equation $L frac{di}{dt} + Ri = E e^{-at}$, $i(0) = 0$"),1),("Transform",1),(T("Solve for $I(s)$"),1),
              ("Partial fractions",2),("Invert",1),(T("Simplify the constant to $frac{E}{R - aL}$"),1)],
      calcnote=T("""Calculus-lite: it is the ODE method again. The only physics is the circuit law: the voltage across the inductor,
$L frac{di}{dt}$, plus the voltage across the resistor, $Ri$, equals the applied voltage. The current starts at zero."""),
      steps=[("The circuit equation.",1, D("L frac{di}{dt} + R i = E e^{-at}, &nbsp;&nbsp; i(0) = 0")),
             ("Transform.",1, D("L(sI - 0) + R I = frac{E}{s + a}")),
             ("Solve for I.",1, D("I = frac{E}{(s+a)(Ls + R)} = frac{E/L}{(s+a)(s + R/L)}")),
             ("Partial fractions.",2, D("frac{1}{(s+a)(s + R/L)} = frac{1}{R/L - a}(frac{1}{s+a} - frac{1}{s + R/L})")),
             ("Invert.",1, D("i(t) = frac{E}{L} times frac{1}{R/L - a}(e^{-at} - e^{-Rt/L})")),
             ("Simplify the constant.",1, T("$frac{E}{L} times frac{L}{R - aL} = frac{E}{R - aL}$, so")+D("i(t) = frac{E}{R - aL}(e^{-at} - e^{-Rt/L}) &nbsp; qed"))],
      answer=D("i(t) = frac{E}{R - aL}(e^{-at} - e^{-Rt/L})"),
      watch=["The current starts at 0 (<i>i</i>(0) = 0): an inductor resists sudden change. State it.",
             T("Do not confuse the inductance $L$ with the Laplace $L$. Write $I(s)$ for the transform of the current.")])

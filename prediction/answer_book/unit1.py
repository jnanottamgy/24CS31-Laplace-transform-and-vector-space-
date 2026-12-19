from core import T, D, m, question, unit_banner

def build(H):
    unit_banner(H, "u1", "I", "Laplace Transforms",
      "Answer <b>Q1 or Q2</b> &middot; each is a(2) + b(4) + c(7) + d(7) = 20 marks",
      T("""<b class="k">Which question to answer:</b> the one containing the <b>$t^n$ proof</b> (T1-04). In all four past
papers the $sin sqrt{t}$ question (T1-13) sits in the same question, and the periodic-function problem (T1-14 / T2-06) sits in
the other one.<br>
<b class="k">Honest calculus check:</b> this is the most calculus-heavy unit. If you are starting from zero, your
realistic marks here are <b>the 2-mark definition (T2-15, no calculus)</b>, <b>the $t^n$ proof (T1-04, learn it as a
script)</b>, and the <b>calculus-lite</b> parts (first shifting, the $sqrt{t}$ expansions, the $sinh$ proof). Read
Part A first."""),
      [("T1-04","Prove the $t^n$-multiplication rule".replace("$t^n$","<i>t<sup>n</sup></i>"),"Q1c / Q2b","7","heavy"),
       ("T1-13","Given $L{sin sqrt t}$, show the $cos sqrt t$ result".replace("$L{sin sqrt t}$","<i>L</i>{sin &radic;<i>t</i>}").replace("$cos sqrt t$","cos &radic;<i>t</i>"),"Q1b","4","heavy"),
       ("T1-13 V","Find / show <i>L</i>{sin &radic;<i>t</i>} from scratch","Q2a","6","lite"),
       ("T1-14","Triangular wave of period 2<i>a</i>","Q1c / Q2c","7","heavy"),
       ("T2-06","Half-wave rectifier (periodic function)","Q2d","7","heavy"),
       ("T2-06 V","Sawtooth: <i>t</i>, then &pi; &minus; <i>t</i>","Q1b","7","heavy"),
       ("T2-09","&int;<sub>0</sub><sup>&infin;</sup> <i>e</i><sup>&minus;<i>t</i></sup> sin <i>t</i>/<i>t</i> &nbsp;+&nbsp; <i>L</i>{<i>t</i> sin 3<i>t</i> cos 2<i>t</i>}","Q1d","7","heavy"),
       ("T2-09 V","&int;(<i>e</i><sup>&minus;3<i>t</i></sup>&minus;<i>e</i><sup>&minus;2<i>t</i></sup>)/<i>t</i> &nbsp;+&nbsp; <i>L</i>{<i>e</i><sup>&minus;3<i>t</i></sup><i>t</i><sup>8</sup>}","Q2c","7","heavy"),
       ("T2-09 V","&int;<sub>0</sub><sup>&infin;</sup> <i>t e</i><sup>&minus;2<i>t</i></sup> cos 3<i>t</i> <i>dt</i>","Q1c","7","heavy"),
       ("T2-10","<i>L</i>{<i>t e</i><sup>&minus;4<i>t</i></sup> sin 3<i>t</i>} &nbsp;+&nbsp; <i>L</i>{(<i>t</i> &minus; sinh <i>at</i>)/<i>t</i>}","Q2c","7","heavy"),
       ("T2-10 V","<i>L</i>{<i>te</i><sup>&minus;<i>t</i></sup> sin 3<i>t</i>} &nbsp;+&nbsp; <i>L</i>{(1&minus;<i>e<sup>t</sup></i>)/<i>t</i>}","Q1a","6","heavy"),
       ("T2-10 V","Define periodic &nbsp;+&nbsp; <i>L</i>{(cos 4<i>t</i>&minus;cos 2<i>t</i>)/<i>t</i>}","Q1a","6","heavy"),
       ("T2-10 V","<i>L</i>{<i>e</i><sup>&minus;2<i>t</i></sup>2 cos 5<i>t</i> sin 3<i>t</i>} &nbsp;+&nbsp; <i>L</i>{&int;<sub>0</sub><sup><i>t</i></sup> <i>te</i><sup>&minus;<i>t</i></sup> cos <i>t</i>}","Q2a","6","heavy"),
       ("T2-10 V","<i>L</i>{2<sup><i>t</i></sup> + (cos 2<i>t</i>&minus;cos 3<i>t</i>)/<i>t</i> + <i>t</i> sin <i>t</i>}","Q1b","7","heavy"),
       ("T2-10 V","<i>L</i>{(&radic;<i>t</i> &minus; 1/&radic;<i>t</i>)<sup>3</sup>} &nbsp;+&nbsp; <i>L</i>{&int;<sub>0</sub><sup><i>t</i></sup> <i>e</i><sup>&minus;<i>t</i></sup> cos <i>t</i>}","Q1a","6","lite"),
       ("T2-10 V","<i>L</i>{(&radic;<i>t</i> + 1/&radic;<i>t</i>)<sup>3</sup>}","Q2b","4","lite"),
       ("T2-15","Write the Laplace transform of a periodic function","Q1a","2","none"),
       ("T2-15 V","Define the Laplace transform","Q2a","2","none"),
       ("T2-15 V","Existence conditions (overdue, never asked)","Q1a / Q2a","2","none"),
       ("T3-07","Prove <i>L</i>{<i>f</i>/<i>t</i>} = &int;<sub><i>s</i></sub><sup>&infin;</sup><i>F</i>, hence <i>L</i>{sin 4<i>t</i>/<i>t</i>}","Q2b","7","heavy"),
       ("T3-07 V","Prove the sinh-shifting rule, evaluate <i>L</i>{<i>t</i><sup>8</sup> sinh 2<i>t</i>}","Q2b","7","lite"),
       ("T3-07 V","Prove <i>L</i>{<i>f</i>&prime;} = <i>sF</i> &minus; <i>f</i>(0) (overdue)","Q1c / Q2c","6","heavy")])

    # ================================================================ T1-04
    question(H, card="T1-04", tier=1, calc="heavy", marks=7, section="Q1c or Q2b",
      appeared="Apr 23 Q2b &middot; Jun 23 Q1b &middot; Sep 23 Q2c &middot; Mar 24 Q1c &mdash; <b>all four papers, word for word</b>",
      title=T("Prove the $t^n$-multiplication rule"),
      q=T("If $L{f(t)} = F(s)$, then prove that") + D("L{t^n f(t)} = (-1)^n frac{d^n}{ds^n}{F(s)}") + T("where $n$ is a positive integer."),
      scheme=[(T("Start from the definition $F(s) = int_0^inf e^{-st} f(t) dt$"),1),
              (T("Differentiate under the integral sign (Leibniz&rsquo;s rule); $frac{&part;}{&part;s} e^{-st} = -t e^{-st}$"),2),
              (T("Recognise the result as $-L{t f(t)}$: the case $n = 1$"),1),
              ("State the induction hypothesis for <i>n</i>",1),
              (T("Differentiate once more, get the $n+1$ case, and conclude by induction"),2)],
      calcnote=T("""Exactly <b>two</b> pieces of calculus, both small.<br>
<b>(1) Differentiating $e^{-st}$ with respect to $s$.</b> Here $t$ is just a constant number. The rule
$frac{d}{ds} e^{as} = a e^{as}$ with $a = -t$ gives $frac{&part;}{&part;s} e^{-st} = -t e^{-st}$. The symbol
$&part;$ just means &ldquo;differentiate with respect to $s$, holding $t$ fixed&rdquo;.<br>
<b>(2) Leibniz&rsquo;s rule.</b> You may move $frac{d}{ds}$ inside $int ... dt$, because the integral is over $t$,
not $s$. You never evaluate an integral in this proof.<br>
<b>If calculus feels impossible:</b> this proof is identical in every paper. Memorising it as a script is a perfectly
good strategy, and it is worth 7 marks."""),
      need=T("""<ul><li>The definition $L{f(t)} = int_0^inf e^{-st} f(t) dt$.</li>
<li>$frac{&part;}{&part;s}(e^{-st}) = -t e^{-st}$.</li>
<li><b>Proof by induction:</b> show it is true for $n = 1$; assume it is true for $n$; show it is then true for $n+1$.</li></ul>"""),
      steps=[("Write down the definition.",1, D("F(s) = int_0^inf e^{-st} f(t) dt")),
             ("Differentiate both sides with respect to s.",2,
              T("Move the derivative inside the integral (<b>Leibniz&rsquo;s rule</b>, so name it):")+
              D("frac{dF}{ds} = int_0^inf frac{&part;}{&part;s}[e^{-st}] f(t) dt = int_0^inf (-t) e^{-st} f(t) dt = -int_0^inf e^{-st}[t f(t)] dt")),
             ("Recognise a Laplace transform. This is the case n = 1.",1,
              T("The last integral is exactly the definition of $L{t f(t)}$, so")+
              D("frac{dF}{ds} = -L{t f(t)} &nbsp;&nbsp;implies&nbsp;&nbsp; L{t f(t)} = (-1)^1 frac{d}{ds}F(s)")+
              T("The result holds for $n = 1$.")),
             ("State the induction hypothesis.",1,
              T("Assume that for some positive integer $n$:")+
              D("L{t^n f(t)} = int_0^inf e^{-st} t^n f(t) dt = (-1)^n frac{d^n F}{ds^n}")),
             ("Differentiate once more and conclude.",2,
              T("<b>Left side:</b> exactly as in step 2, another factor of $-t$ comes down:")+
              D("frac{d}{ds} int_0^inf e^{-st} t^n f(t) dt = -int_0^inf e^{-st} t^{n+1} f(t) dt = -L{t^{n+1} f(t)}")+
              T("<b>Right side:</b> $frac{d}{ds}[(-1)^n frac{d^n F}{ds^n}] = (-1)^n frac{d^{n+1} F}{ds^{n+1}}$. Equate and multiply by $-1$:")+
              D("L{t^{n+1} f(t)} = (-1)^{n+1} frac{d^{n+1} F}{ds^{n+1}}")+
              T("This is the statement for $n+1$. Since it holds for $n = 1$, and holding for $n$ makes it hold for $n+1$, "
                "<b>by mathematical induction it holds for every positive integer $n$</b>. $qed$"))],
      answer=T("$L{t^n f(t)} = (-1)^n frac{d^n}{ds^n} F(s)$, proved by induction on $n$. &nbsp;"
               "<b>Quick check:</b> with $f = 1$, $F = frac{1}{s}$, and $n = 2$, the formula gives $frac{d^2}{ds^2} frac{1}{s} = frac{2}{s^3}$, "
               "which matches $L{t^2}$ from the table."),
      watch=[T("Do <b>not</b> prove only $n = 1$ and write &ldquo;similarly&rdquo;. The 7 marks are for the induction."),
             "Name Leibniz&rsquo;s rule when you move the derivative inside the integral.",
             T("The sign is $(-1)^n$, one factor of $-1$ for each differentiation.")])

    # ================================================================ T1-13
    question(H, card="T1-13", tier=1, calc="heavy", marks=4, section="Q1b",
      appeared="Jun 23 Q1c (7 marks) &middot; Mar 24 Q1b (4 marks)",
      title=T("Given $L{sin sqrt{t}}$, show the $cos sqrt{t}$ result"),
      q=T("Given $L{sin sqrt{t}} = frac{sqrt{pi}}{2s^{3/2}} e^{-1/(4s)}$, show that")+
        D("L{frac{cos sqrt{t}}{sqrt{t}}} = frac{sqrt{pi}}{s^{1/2}} e^{-1/(4s)}")+
        T("<span class='small muted'>The Jun 23 paper printed &ldquo;$L{2 sin sqrt{t}}$&rdquo;, a misprint. The standard result, "
          "and the one Mar 24 printed, is $L{sin sqrt{t}}$ as above.</span>"),
      scheme=[(T("Differentiate $sin sqrt{t}$ by the chain rule to get $frac{cos sqrt{t}}{2sqrt{t}}$"),1),
              (T("Write $frac{cos sqrt{t}}{sqrt{t}} = 2f'(t)$ with $f(t) = sin sqrt{t}$, and note $f(0) = 0$"),1),
              (T("Apply $L{f'} = sF(s) - f(0)$"),1),
              (T("Simplify $s / s^{3/2} = s^{-1/2}$ to reach the result"),1)],
      calcnote=T("""<b>One derivative</b>, using the <b>chain rule</b> (Part A3): differentiate the outside function, keep the
inside, then multiply by the derivative of the inside.<br>
Outside: $frac{d}{dx} sin x = cos x$, so you get $cos sqrt{t}$. Inside: $sqrt{t} = t^{1/2}$, so
$frac{d}{dt} t^{1/2} = frac{1}{2}t^{-1/2} = frac{1}{2sqrt{t}}$. Multiply them:
$frac{d}{dt} sin sqrt{t} = frac{cos sqrt{t}}{2 sqrt{t}}$. That is the only calculus here."""),
      need=T("""<ul><li><b>The derivative rule:</b> $L{f'(t)} = s F(s) - f(0)$.</li>
<li>Index law: $frac{s}{s^{3/2}} = s^{1 - 3/2} = s^{-1/2} = frac{1}{s^{1/2}}$.</li></ul>"""),
      steps=[("Differentiate sin √t.",1,
              T("Let $f(t) = sin sqrt{t}$. By the chain rule:")+D("f'(t) = cos sqrt{t} times frac{1}{2 sqrt{t}} = frac{cos sqrt{t}}{2 sqrt{t}}")),
             ("Spot the connection to the target.",1,
              T("The function we want is exactly <b>twice</b> this derivative:")+D("frac{cos sqrt{t}}{sqrt{t}} = 2 f'(t)")+
              T("Also note $f(0) = sin 0 = 0$.")),
             ("Apply the derivative rule.",1,
              D("L{frac{cos sqrt{t}}{sqrt{t}}} = 2 L{f'(t)} = 2[s F(s) - f(0)] = 2 s F(s) - 0")),
             ("Substitute the given transform and simplify.",1,
              D("= 2s times frac{sqrt{pi}}{2s^{3/2}} e^{-1/(4s)} = frac{sqrt{pi}}{s^{1/2}} e^{-1/(4s)} &nbsp;&nbsp; qed")+
              T("The 2s cancel, and $s / s^{3/2} = s^{-1/2}$."))],
      answer=D("L{frac{cos sqrt{t}}{sqrt{t}}} = frac{sqrt{pi}}{s^{1/2}} e^{-1/(4s)}"),
      watch=[T("Do <b>not</b> try to derive $L{sin sqrt{t}}$ yourself. It is <i>given</i>. Deriving it takes a whole series expansion (the next question)."),
             T("You must write $f(0) = 0$. Leaving the $-f(0)$ dangling costs a mark."),
             T("The factor is <b>2</b>, not $frac{1}{2}$. The derivative has a 2 underneath, so you multiply by 2 to clear it."),
             T("The exponential $e^{-1/(4s)}$ never changes. If it moved in your working, something went wrong.")])

    question(H, card="T1-13 V", tier=1, calc="lite", marks=6, section="Q2a", variant=True,
      appeared="Apr 23 Q2a (&ldquo;Find $L{sin sqrt{t}}$&rdquo;) &middot; Sep 23 Q2a (&ldquo;Show that $L{sin sqrt{t}} = ...$&rdquo;)".replace("$L{sin sqrt{t}}$","<i>L</i>{sin &radic;<i>t</i>}").replace("$L{sin sqrt{t}} = ...$","<i>L</i>{sin &radic;<i>t</i>} = &hellip;"),
      title=T("Derive $L{sin sqrt{t}}$ from scratch"),
      q=T("Show that $L{sin sqrt{t}} = frac{sqrt{pi}}{2s^{3/2}} e^{-1/(4s)}$. &nbsp;(Apr 23 asks &ldquo;Find $L{sin sqrt{t}}$&rdquo;: identical working.)"),
      scheme=[(T("Power series of $sin sqrt{t}$, written as powers of $t$"),2),
              (T("Transform each term with $L{t^a} = frac{Gamma(a+1)}{s^{a+1}}$"),1),
              (T("Evaluate $Gamma(frac{3}{2}), Gamma(frac{5}{2}), Gamma(frac{7}{2})$"),1),
              (T("Factor out $frac{sqrt{pi}}{2s^{3/2}}$"),1),
              (T("Recognise the series for $e^{-1/(4s)}$"),1)],
      calcnote=T("""You never integrate or differentiate. Instead you need <b>two infinite series</b> from memory:
$sin x = x - frac{x^3}{3!} + frac{x^5}{5!} - ...$ &nbsp; and &nbsp; $e^x = 1 + x + frac{x^2}{2!} + ...$
<br>Plus the Gamma values from Part A8. It is long, but every step is substitution and tidying up."""),
      steps=[("Expand sin √t as a series.",2,
              T("Take $sin x = x - frac{x^3}{3!} + frac{x^5}{5!} - ...$ and put $x = sqrt{t} = t^{1/2}$, so $x^3 = t^{3/2}$, $x^5 = t^{5/2}$:")+
              D("sin sqrt{t} = t^{1/2} - frac{t^{3/2}}{3!} + frac{t^{5/2}}{5!} - ...")),
             ("Transform term by term.",1,
              D("L{sin sqrt{t}} = frac{Gamma(3/2)}{s^{3/2}} - frac{Gamma(5/2)}{3! s^{5/2}} + frac{Gamma(7/2)}{5! s^{7/2}} - ...")),
             ("Put in the Gamma values.",1,
              T("$Gamma(frac{3}{2}) = frac{sqrt{pi}}{2}$, $Gamma(frac{5}{2}) = frac{3sqrt{pi}}{4}$, $Gamma(frac{7}{2}) = frac{15 sqrt{pi}}{8}$, so")+
              D("= frac{sqrt{pi}}{2 s^{3/2}} - frac{sqrt{pi}}{8 s^{5/2}} + frac{sqrt{pi}}{64 s^{7/2}} - ...")),
             ("Factor out the first term.",1,
              D("= frac{sqrt{pi}}{2 s^{3/2}} [1 - frac{1}{4s} + frac{1}{32 s^2} - ...]")),
             ("Recognise the exponential series.",1,
              T("With $x = -frac{1}{4s}$: $e^x = 1 - frac{1}{4s} + frac{1}{2!}(frac{1}{4s})^2 - ... = 1 - frac{1}{4s} + frac{1}{32s^2} - ...$, which is exactly the bracket:")+
              D("L{sin sqrt{t}} = frac{sqrt{pi}}{2s^{3/2}} e^{-1/(4s)} &nbsp;&nbsp; qed"))],
      answer=D("L{sin sqrt{t}} = frac{sqrt{pi}}{2 s^{3/2}} e^{-1/(4s)}"),
      watch=["This version is long. If it appears and the other question in the unit looks easier, take the other one.",
             T("Check the bracket: $frac{sqrt{pi}/8}{sqrt{pi}/2} = frac{1}{4}$ and $frac{sqrt{pi}/64}{sqrt{pi}/2} = frac{1}{32}$.")])

    # ================================================================ T1-14
    question(H, card="T1-14", tier=1, calc="heavy", marks=7, section="Q1c / Q2c (the question without the tⁿ proof)",
      appeared="Apr 23 Q1c &middot; Jun 23 Q2c &mdash; identical both times",
      title="Triangular wave of period 2<i>a</i>",
      q=T("Find the Laplace transform of the triangular wave function of period $2a$, given by")+
        D("f(t) = cases{t, text{for } 0 <= t <= a; 2a - t, text{for } a <= t <= 2a}"),
      scheme=[(T("Write the periodic formula with $T = 2a$"),1),
              (T("Split the integral at $t = a$ into the two pieces"),1),
              (T("Evaluate $int_0^a t e^{-st} dt$ by parts"),2),
              (T("Evaluate $int_a^{2a}(2a - t)e^{-st} dt$ by parts"),2),
              (T("Simplify to $frac{1}{s^2} tanh frac{as}{2}$"),1)],
      calcnote=T("""<b>Integration by parts, twice</b> (Part A4). The rule is $int u dv = uv - int v du$.<br>
For $int t e^{-st} dt$: take $u = t$, which becomes $1$ when differentiated, and $dv = e^{-st} dt$, which integrates to
$v = -frac{e^{-st}}{s}$. That turns a hard integral into an easy one, $int e^{-st} dt = -frac{e^{-st}}{s}$.
<br>Everything else is algebra with exponentials."""),
      need=T("""<ul><li><b>Periodic formula:</b> $L{f} = frac{1}{1 - e^{-sT}} int_0^T e^{-st} f(t) dt$.</li>
<li>$int e^{-st} dt = -frac{e^{-st}}{s}$.</li>
<li>Factorising: $1 - e^{-2as} = (1 - e^{-as})(1 + e^{-as})$.</li>
<li>$frac{1 - e^{-x}}{1 + e^{-x}} = tanh frac{x}{2}$.</li></ul>"""),
      steps=[("Write the periodic formula, T = 2a.",1, D("L{f} = frac{1}{1 - e^{-2as}} int_0^{2a} e^{-st} f(t) dt")),
             ("Split at t = a.",1, D("int_0^{2a} e^{-st} f dt = underbrace int_0^a t e^{-st} dt + int_a^{2a} (2a - t) e^{-st} dt = I_1 + I_2".replace("underbrace ",""))),
             ("First piece, by parts.",2,
              T("$u = t$, $dv = e^{-st} dt$, so $du = dt$ and $v = -frac{e^{-st}}{s}$:")+
              D("I_1 = [-frac{t e^{-st}}{s}]_0^a + frac{1}{s} int_0^a e^{-st} dt = -frac{a e^{-as}}{s} + frac{1}{s^2}(1 - e^{-as})")),
             ("Second piece, by parts.",2,
              T("$u = 2a - t$, $du = -dt$, $v = -frac{e^{-st}}{s}$:")+
              D("I_2 = [-frac{(2a - t) e^{-st}}{s}]_a^{2a} - frac{1}{s} int_a^{2a} e^{-st} dt = frac{a e^{-as}}{s} - frac{1}{s^2}(e^{-as} - e^{-2as})")+
              T("(At $t = 2a$ the bracket is $0$; at $t = a$ it is $-frac{a e^{-as}}{s}$.)")),
             ("Add, cancel, and simplify.",1,
              T("The $frac{a e^{-as}}{s}$ terms cancel:")+
              D("I_1 + I_2 = frac{1}{s^2}(1 - 2e^{-as} + e^{-2as}) = frac{(1 - e^{-as})^2}{s^2}")+
              D("L{f} = frac{(1 - e^{-as})^2}{s^2 (1 - e^{-as})(1 + e^{-as})} = frac{1}{s^2} frac{1 - e^{-as}}{1 + e^{-as}} = frac{1}{s^2} tanh frac{as}{2}"))],
      answer=D("L{f(t)} = frac{1}{s^2} tanh(frac{as}{2})"),
      watch=[T("Use $T = 2a$, not $a$. The period is the full up-and-down."),
             T("If the $frac{a e^{-as}}{s}$ terms do not cancel, recheck the signs in $I_2$."),
             T("Writing $frac{1}{s^2} frac{1 - e^{-as}}{1 + e^{-as}}$ as your final line is also fully correct.")])

    # ================================================================ T2-06
    question(H, card="T2-06", tier=2, calc="heavy", marks=7, section="Q2d",
      appeared="Mar 24 Q2d &middot; <span class='muted'>(the periodic-function topic is in all four papers; the triangular wave is T1-14)</span>",
      title="Periodic function: the half-wave rectifier",
      q=T("A periodic function of period $frac{2pi}{omega}$ is defined by")+
        D("f(t) = cases{E sin(omega t), text{for } 0 < t < frac{pi}{omega}; 0, text{for } frac{pi}{omega} < t < frac{2pi}{omega}}")+
        T("where $E$ and $omega$ are positive constants. Show that $L{f(t)} = frac{E omega}{(s^2 + omega^2)(1 - e^{-pi s / omega})}$."),
      scheme=[(T("Periodic formula with $T = frac{2pi}{omega}$"),1),
              ("The second piece is zero, so only one integral remains",1),
              (T("Evaluate $int_0^{pi/omega} e^{-st} sin omega t dt$ with the standard formula"),2),
              (T("Substitute the limits to get $frac{omega(1 + e^{-pi s/omega})}{s^2 + omega^2}$"),1),
              (T("Factor $1 - e^{-2pi s/omega}$ and cancel"),2)],
      calcnote=T("""<b>One integral</b>, of an exponential times a sine. Do not integrate by parts from scratch; use the
standard result, which you may quote in the exam:""" + D("int e^{at} sin bt dt = frac{e^{at}(a sin bt - b cos bt)}{a^2 + b^2}") +
"""Here $a = -s$ and $b = omega$. After that it is substitution and factorising."""),
      need=T("""<ul><li>$sin pi = 0$, $cos pi = -1$, $sin 0 = 0$, $cos 0 = 1$.</li>
<li>Difference of squares: $1 - x^2 = (1 - x)(1 + x)$ with $x = e^{-pi s/omega}$.</li></ul>"""),
      steps=[("Periodic formula.",1, D("L{f} = frac{1}{1 - e^{-2pi s/omega}} int_0^{2pi/omega} e^{-st} f(t) dt")),
             ("Drop the zero piece.",1, T("On $frac{pi}{omega} < t < frac{2pi}{omega}$ the function is $0$, so:")+
              D("L{f} = frac{E}{1 - e^{-2pi s/omega}} int_0^{pi/omega} e^{-st} sin omega t dt")),
             ("Integrate with the standard formula (a = −s, b = ω).",2,
              D("int_0^{pi/omega} e^{-st} sin omega t dt = [frac{e^{-st}(-s sin omega t - omega cos omega t)}{s^2 + omega^2}]_0^{pi/omega}")),
             ("Substitute the limits.",1,
              T("At $t = frac{pi}{omega}$: $sin pi = 0$, $cos pi = -1$, giving $frac{omega e^{-pi s/omega}}{s^2+omega^2}$. "
                "At $t = 0$: $frac{-omega}{s^2+omega^2}$. Subtract:")+
              D("= frac{omega(1 + e^{-pi s/omega})}{s^2 + omega^2}")),
             ("Factor and cancel.",2,
              T("Write $1 - e^{-2pi s/omega} = (1 - e^{-pi s/omega})(1 + e^{-pi s/omega})$. The $(1 + e^{-pi s/omega})$ cancels:")+
              D("L{f} = frac{E omega (1 + e^{-pi s/omega})}{(s^2 + omega^2)(1 - e^{-pi s/omega})(1 + e^{-pi s/omega})} = frac{E omega}{(s^2+omega^2)(1 - e^{-pi s/omega})} &nbsp; qed"))],
      answer=D("L{f(t)} = frac{E omega}{(s^2 + omega^2)(1 - e^{-pi s/omega})}"),
      watch=[T("The period is $frac{2pi}{omega}$, so the denominator starts as $1 - e^{-2pi s/omega}$. The factorising step is what earns the last 2 marks."),
             T("Signs at $t = pi/omega$: $-omega cos pi = -omega(-1) = +omega$.")])

    question(H, card="T2-06 V", tier=2, calc="heavy", marks=7, section="Q1b", variant=True, appeared="Sep 23 Q1b",
      title="Periodic function: <i>t</i>, then &pi; &minus; <i>t</i>, period 2&pi;",
      q=T("Find the Laplace transform of the periodic function of period $2pi$ defined by")+
        D("f(t) = cases{t, 0 < t < pi; pi - t, pi < t < 2pi}"),
      scheme=[(T("Periodic formula with $T = 2pi$"),1),("Split the integral at <i>t</i> = &pi;",1),
              (T("$I_1 = int_0^pi t e^{-st} dt$ by parts"),2),(T("$I_2 = int_pi^{2pi} (pi - t) e^{-st} dt$ by parts"),2),
              ("Combine and simplify",1)],
      calcnote=T("Integration by parts twice, exactly as in the triangular wave (T1-14): take $u =$ the linear part, $dv = e^{-st} dt$, $v = -frac{e^{-st}}{s}$."),
      steps=[("Periodic formula.",1, D("L{f} = frac{1}{1 - e^{-2pi s}}(I_1 + I_2)")),
             ("Split.",1, D("I_1 = int_0^pi t e^{-st} dt, &nbsp;&nbsp; I_2 = int_pi^{2pi} (pi - t) e^{-st} dt")),
             ("First piece.",2, D("I_1 = [-frac{t e^{-st}}{s} - frac{e^{-st}}{s^2}]_0^pi = frac{1}{s^2} - frac{e^{-pi s}}{s^2} - frac{pi e^{-pi s}}{s}")),
             ("Second piece.",2, T("$u = pi - t$, $du = -dt$:")+
              D("I_2 = [-frac{(pi - t)e^{-st}}{s}]_pi^{2pi} - frac{1}{s}int_pi^{2pi} e^{-st} dt = frac{pi e^{-2pi s}}{s} - frac{e^{-pi s} - e^{-2pi s}}{s^2}")),
             ("Combine and simplify.",1,
              D("I_1 + I_2 = frac{(1 - e^{-pi s})^2}{s^2} - frac{pi e^{-pi s}(1 - e^{-pi s})}{s}")+
              T("Divide by $1 - e^{-2pi s} = (1 - e^{-pi s})(1 + e^{-pi s})$; one factor of $(1 - e^{-pi s})$ cancels:")+
              D("L{f} = frac{1 - (1 + pi s)e^{-pi s}}{s^2 (1 + e^{-pi s})}"))],
      answer=D("L{f(t)} = frac{1 - (1 + pi s) e^{-pi s}}{s^2(1 + e^{-pi s})} = frac{1}{s^2} tanh frac{pi s}{2} - frac{pi e^{-pi s}}{s(1 + e^{-pi s})}"),
      watch=[T("Unlike the triangular wave, this function <b>jumps</b> at $t = pi$ (from $pi$ down to $0$), so the answer has the extra $-frac{pi e^{-pi s}}{s(1+e^{-pi s})}$ term. Do not force it into a pure $tanh$.")])

    # ================================================================ T2-09
    question(H, card="T2-09", tier=2, calc="heavy", marks=7, section="Q1d",
      appeared="Mar 24 Q1d &middot; <span class='muted'>(improper integrals by Laplace in 3 of 4 papers)</span>",
      title="Evaluate an integral by Laplace, and multiply by <i>t</i>",
      q=T("Evaluate (i) $int_0^inf frac{e^{-t} sin t}{t} dt$ &nbsp;&nbsp; (ii) $L{t sin 3t cos 2t}$"),
      intro="Parts (i) and (ii) share 7 marks. The usual split is <b>3 + 4</b>, as below.",
      scheme=[(T("(i) Recognise the integral as $L{frac{sin t}{t}}$ at $s = 1$"),1),
              (T("(i) $L{frac{sin t}{t}} = int_s^inf frac{du}{u^2+1} = frac{pi}{2} - tan^{-1} s$"),1),
              (T("(i) Put $s = 1$: $frac{pi}{4}$"),1),
              (T("(ii) Product to sum: $sin 3t cos 2t = frac{1}{2}(sin 5t + sin t)$"),1),
              (T("(ii) Transform: $frac{1}{2}[frac{5}{s^2+25} + frac{1}{s^2+1}]$"),1),
              (T("(ii) Multiply by $t$: apply $-frac{d}{ds}$"),1),
              (T("(ii) Final answer"),1)],
      calcnote=T("""<b>(i)</b> uses the <b>divide-by-$t$</b> rule, which means one integral: $int frac{du}{u^2+1} = tan^{-1} u$.<br>
<b>(ii)</b> uses the <b>multiply-by-$t$</b> rule, which means one derivative of each fraction:
$frac{d}{ds} frac{5}{s^2+25} = 5(-1)(s^2+25)^{-2}(2s) = frac{-10s}{(s^2+25)^2}$ (Part A3, &ldquo;the one you will use most&rdquo;)."""),
      need=T("""<ul><li><b>Key idea for (i):</b> $int_0^inf e^{-st} f(t) dt$ <i>is</i> $L{f}$. So $int_0^inf e^{-t}(...)dt$ is $L{...}$ evaluated at $s = 1$.</li>
<li>$L{frac{f}{t}} = int_s^inf F(u) du$, &nbsp; $L{t f} = -frac{dF}{ds}$.</li>
<li>$tan^{-1}(inf) = frac{pi}{2}$, $tan^{-1}(1) = frac{pi}{4}$.</li></ul>"""),
      steps=[("(i) Spot the hidden Laplace transform.",1,
              T("Compare $int_0^inf e^{-t} frac{sin t}{t} dt$ with $int_0^inf e^{-st} f(t) dt$: it is $L{frac{sin t}{t}}$ with $s = 1$.")),
             ("(i) Divide by t.",1, D("L{frac{sin t}{t}} = int_s^inf frac{1}{u^2 + 1} du = [tan^{-1} u]_s^inf = frac{pi}{2} - tan^{-1} s")),
             ("(i) Put s = 1.",1, D("int_0^inf frac{e^{-t} sin t}{t} dt = frac{pi}{2} - frac{pi}{4} = frac{pi}{4}")),
             ("(ii) Turn the product into a sum.",1, T("Using $2 sin A cos B = sin(A+B) + sin(A-B)$:")+D("sin 3t cos 2t = frac{1}{2}(sin 5t + sin t)")),
             ("(ii) Transform.",1, D("L{sin 3t cos 2t} = frac{1}{2}[frac{5}{s^2+25} + frac{1}{s^2+1}]")),
             ("(ii) Multiply by t, which means minus the derivative.",1,
              D("-frac{d}{ds} frac{5}{s^2+25} = frac{10s}{(s^2+25)^2}, &nbsp;&nbsp; -frac{d}{ds} frac{1}{s^2+1} = frac{2s}{(s^2+1)^2}")),
             ("(ii) Assemble.",1, D("L{t sin 3t cos 2t} = frac{1}{2}[frac{10s}{(s^2+25)^2} + frac{2s}{(s^2+1)^2}] = frac{5s}{(s^2+25)^2} + frac{s}{(s^2+1)^2}"))],
      answer=T("(i) $frac{pi}{4}$ &nbsp;&nbsp;&nbsp; (ii) $frac{5s}{(s^2+25)^2} + frac{s}{(s^2+1)^2}$"),
      watch=[T("In (i) you substitute $s = 1$ because of the $e^{-t}$. With no exponential at all you would put $s = 0$."),
             T("In (ii) always split the product <b>before</b> transforming. There is no rule for $L{sin 3t cos 2t}$ directly.")])

    question(H, card="T2-09 V", tier=2, calc="heavy", marks=7, section="Q2c", variant=True, appeared="Apr 23 Q2c",
      title=T("$int_0^inf frac{e^{-3t} - e^{-2t}}{t} dt$ and $L{e^{-3t} t^8}$"),
      q=T("Evaluate (i) $int_0^inf frac{e^{-3t} - e^{-2t}}{t} dt$ &nbsp;&nbsp; (ii) Find $L{e^{-3t} t^8}$."),
      intro="Usual split: <b>(i) 4 marks, (ii) 3 marks</b>. Part (ii) is calculus-free: table plus first shifting.",
      scheme=[(T("(i) $L{e^{-3t} - e^{-2t}} = frac{1}{s+3} - frac{1}{s+2}$"),1),
              (T("(i) Divide by $t$: $int_s^inf (frac{1}{u+3} - frac{1}{u+2}) du = ln frac{s+2}{s+3}$"),2),
              (T("(i) No exponential is left, so put $s = 0$: $ln frac{2}{3}$"),1),
              (T("(ii) $L{t^8} = frac{8!}{s^9}$"),1),(T("(ii) First shifting $s -> s+3$"),1),(T("(ii) $frac{40320}{(s+3)^9}$"),1)],
      calcnote=T("(i) needs one integral: $int frac{du}{u+a} = ln(u+a)$. Then use $ln frac{u+3}{u+2} -> ln 1 = 0$ as $u -> inf$. "
                 "<b>(ii) has no calculus at all.</b>"),
      steps=[("(i) Transform the top.",1, D("L{e^{-3t} - e^{-2t}} = frac{1}{s+3} - frac{1}{s+2}")),
             ("(i) Divide by t (integrate from s to ∞).",2,
              D("int_s^inf (frac{1}{u+3} - frac{1}{u+2}) du = [ln frac{u+3}{u+2}]_s^inf = 0 - ln frac{s+3}{s+2} = ln frac{s+2}{s+3}")),
             ("(i) The integral has no $e^{-st}$, so put $s = 0$.",1, D("int_0^inf frac{e^{-3t} - e^{-2t}}{t} dt = ln frac{2}{3} approx -0.405")),
             ("(ii) Table.",1, D("L{t^8} = frac{8!}{s^9} = frac{40320}{s^9}")),
             ("(ii) First shifting: $e^{-3t}$ means replace $s$ by $s + 3$.",1, D("L{e^{-3t} t^8} = frac{40320}{(s+3)^9}")),
             ("(ii) State it.",1, T("$8! = 40320$, so the answer is $frac{40320}{(s+3)^9}$."))],
      answer=T("(i) $ln frac{2}{3}$ &nbsp;($= -ln frac{3}{2}$) &nbsp;&nbsp;&nbsp; (ii) $frac{40320}{(s+3)^9}$"))

    question(H, card="T2-09 V", tier=2, calc="heavy", marks=7, section="Q1c", variant=True, appeared="Sep 23 Q1c",
      title=T("$int_0^inf t e^{-2t} cos 3t dt$"),
      q=T("Evaluate $int_0^inf t e^{-2t} cos 3t dt$ using Laplace transforms."),
      scheme=[(T("Recognise it as $L{t cos 3t}$ at $s = 2$"),1),(T("$L{cos 3t} = frac{s}{s^2+9}$"),1),
              (T("Multiply by $t$: $-frac{d}{ds}$"),1),("Quotient rule correctly applied",2),
              (T("$L{t cos 3t} = frac{s^2 - 9}{(s^2+9)^2}$"),1),(T("Put $s = 2$: $-frac{5}{169}$"),1)],
      calcnote=T("""One derivative of a fraction, using the <b>quotient rule</b> $(frac{u}{v})' = frac{u'v - uv'}{v^2}$ with
$u = s$, $v = s^2 + 9$: so $u' = 1$ and $v' = 2s$."""),
      steps=[("Spot the Laplace transform.",1, T("$int_0^inf e^{-2t}[t cos 3t] dt = L{t cos 3t}$ at $s = 2$.")),
             ("Table.",1, D("L{cos 3t} = frac{s}{s^2 + 9}")),
             ("Multiply by t.",1, D("L{t cos 3t} = -frac{d}{ds} frac{s}{s^2+9}")),
             ("Quotient rule.",2, D("frac{d}{ds} frac{s}{s^2+9} = frac{1 times (s^2+9) - s times 2s}{(s^2+9)^2} = frac{9 - s^2}{(s^2+9)^2}")),
             ("Apply the minus sign.",1, D("L{t cos 3t} = frac{s^2 - 9}{(s^2+9)^2}")),
             ("Put s = 2.",1, D("frac{4 - 9}{(4 + 9)^2} = frac{-5}{169}"))],
      answer=D("int_0^inf t e^{-2t} cos 3t dt = -frac{5}{169}"),
      watch=["A negative answer is correct here. The integrand changes sign, so the area can be negative."])

    # ================================================================ T2-10
    question(H, card="T2-10", tier=2, calc="heavy", marks=7, section="Q2c",
      appeared="Mar 24 Q2c &middot; <span class='muted'>(multiply-by-t / divide-by-t questions are in all four papers; six variants follow)</span>",
      title=T("$L{t e^{-4t} sin 3t}$ and $L{frac{t - sinh at}{t}}$"),
      q=T("Evaluate (i) $L{t e^{-4t} sin 3t}$ &nbsp;&nbsp; (ii) $L{frac{t - sinh at}{t}}$"),
      intro="Usual split: <b>(i) 3 marks, (ii) 4 marks</b>.",
      scheme=[(T("(i) $L{t sin 3t} = -frac{d}{ds} frac{3}{s^2+9} = frac{6s}{(s^2+9)^2}$"),2),
              (T("(i) First shifting $s -> s+4$"),1),
              (T("(ii) Split: $frac{t - sinh at}{t} = 1 - frac{sinh at}{t}$"),1),
              (T("(ii) $L{frac{sinh at}{t}} = int_s^inf frac{a}{u^2 - a^2} du$"),1),
              ("(ii) Partial fractions and integrate",1),("(ii) Final answer",1)],
      calcnote=T("""<b>(i)</b> One derivative: $frac{d}{ds} 3(s^2+9)^{-1} = -frac{6s}{(s^2+9)^2}$. Then first shifting, which is not calculus.<br>
<b>(ii)</b> One integral. Split $frac{a}{u^2 - a^2} = frac{1}{2}(frac{1}{u-a} - frac{1}{u+a})$ (partial fractions), then
$int frac{du}{u - a} = ln(u - a)$."""),
      need=T("""<ul><li>$L{t f} = -frac{dF}{ds}$; &nbsp; $L{frac{f}{t}} = int_s^inf F(u) du$; &nbsp; $L{e^{at} f} = F(s - a)$.</li>
<li>$L{sinh at} = frac{a}{s^2 - a^2}$.</li></ul>"""),
      steps=[("(i) Multiply sin 3t by t.",2, D("L{t sin 3t} = -frac{d}{ds} frac{3}{s^2+9} = -3 times (-1)(s^2+9)^{-2} times 2s = frac{6s}{(s^2+9)^2}")),
             ("(i) First shifting: $e^{-4t}$ means $s -> s + 4$.",1,
              D("L{t e^{-4t} sin 3t} = frac{6(s+4)}{((s+4)^2 + 9)^2} = frac{6(s+4)}{(s^2 + 8s + 25)^2}")),
             ("(ii) Split the fraction first. It makes everything easier.",1,
              D("frac{t - sinh at}{t} = 1 - frac{sinh at}{t} &nbsp;&nbsp;implies&nbsp;&nbsp; L = frac{1}{s} - L{frac{sinh at}{t}}")),
             ("(ii) Divide sinh at by t.",1, D("L{frac{sinh at}{t}} = int_s^inf frac{a}{u^2 - a^2} du")),
             ("(ii) Partial fractions, then integrate.",1,
              D("frac{a}{u^2 - a^2} = frac{1}{2}(frac{1}{u-a} - frac{1}{u+a}) implies int_s^inf = [frac{1}{2} ln frac{u - a}{u + a}]_s^inf = 0 - frac{1}{2} ln frac{s-a}{s+a} = frac{1}{2} ln frac{s+a}{s-a}")),
             ("(ii) Assemble.",1, D("L{frac{t - sinh at}{t}} = frac{1}{s} - frac{1}{2} ln frac{s + a}{s - a}"))],
      answer=T("(i) $frac{6(s+4)}{(s^2+8s+25)^2}$ &nbsp;&nbsp;&nbsp; (ii) $frac{1}{s} - frac{1}{2} ln frac{s+a}{s-a}$ &nbsp;(equivalently $frac{1}{s} + frac{1}{2} ln frac{s-a}{s+a}$)"),
      watch=[T("Order in (i): do the $t$ part first, then shift. Shifting first and then differentiating also works, but it is messier."),
             T("$(s+4)^2 + 9 = s^2 + 8s + 25$. Expand carefully.")])

    question(H, card="T2-10 V", tier=2, calc="heavy", marks=6, section="Q1a", variant=True, appeared="Sep 23 Q1a",
      title=T("$L{t e^{-t} sin 3t}$ and $L{frac{1 - e^t}{t}}$"),
      q=T("Find (i) $L{t e^{-t} sin 3t}$ &nbsp;&nbsp; (ii) $L{frac{1 - e^t}{t}}$"), intro="Usual split: <b>3 + 3</b>.",
      scheme=[(T("(i) $L{t sin 3t} = frac{6s}{(s^2+9)^2}$"),2),(T("(i) Shift $s -> s+1$"),1),
              (T("(ii) $L{1 - e^t} = frac{1}{s} - frac{1}{s-1}$"),1),(T("(ii) $int_s^inf (frac{1}{u} - frac{1}{u-1}) du$"),1),(T("(ii) $ln frac{s-1}{s}$"),1)],
      calcnote=T("Same two tools as the Mar 24 question above: one derivative for (i), one $ln$-integral for (ii)."),
      steps=[("(i) Multiply by t.",2, D("L{t sin 3t} = -frac{d}{ds} frac{3}{s^2+9} = frac{6s}{(s^2+9)^2}")),
             ("(i) Shift s → s + 1.",1, D("L{t e^{-t} sin 3t} = frac{6(s+1)}{((s+1)^2+9)^2} = frac{6(s+1)}{(s^2 + 2s + 10)^2}")),
             ("(ii) Transform the top.",1, D("L{1 - e^t} = frac{1}{s} - frac{1}{s-1}")),
             ("(ii) Divide by t.",1, D("int_s^inf (frac{1}{u} - frac{1}{u-1}) du = [ln frac{u}{u-1}]_s^inf")),
             ("(ii) Evaluate.",1, D("= 0 - ln frac{s}{s-1} = ln frac{s-1}{s}"))],
      answer=T("(i) $frac{6(s+1)}{(s^2+2s+10)^2}$ &nbsp;&nbsp;&nbsp; (ii) $ln frac{s-1}{s}$"))

    question(H, card="T2-10 V", tier=2, calc="heavy", marks=6, section="Q1a", variant=True, appeared="Jun 23 Q1a",
      title=T("Define a periodic function; $L{frac{cos 4t - cos 2t}{t}}$"),
      q=T("(i) Define a periodic function with an example. &nbsp;&nbsp; (ii) Evaluate $L{frac{cos 4t - cos 2t}{t}}$."),
      intro="Usual split: <b>(i) 2 marks, (ii) 4 marks</b>.",
      scheme=[("(i) Definition",1),("(i) Example with its period",1),
              (T("(ii) $L{cos 4t - cos 2t} = frac{s}{s^2+16} - frac{s}{s^2+4}$"),1),(T("(ii) Set up $int_s^inf$"),1),
              (T("(ii) Integrate: $frac{1}{2} ln frac{u^2+16}{u^2+4}$"),1),("(ii) Evaluate the limits",1)],
      calcnote=T("(i) has none. (ii) uses one integral: $int frac{u}{u^2 + a^2} du = frac{1}{2} ln(u^2 + a^2)$."),
      steps=[("(i) Definition.",1, T("A function $f$ is <b>periodic with period $T$</b> if $f(t + T) = f(t)$ for every $t$.")),
             ("(i) Example.",1, T("$sin t$ is periodic with period $2pi$, because $sin(t + 2pi) = sin t$.")),
             ("(ii) Transform the top.",1, D("L{cos 4t - cos 2t} = frac{s}{s^2+16} - frac{s}{s^2+4}")),
             ("(ii) Divide by t.",1, D("L{frac{cos 4t - cos 2t}{t}} = int_s^inf (frac{u}{u^2+16} - frac{u}{u^2+4}) du")),
             ("(ii) Integrate.",1, D("= [frac{1}{2} ln(u^2+16) - frac{1}{2} ln(u^2+4)]_s^inf = [frac{1}{2} ln frac{u^2+16}{u^2+4}]_s^inf")),
             ("(ii) Limits.",1, T("As $u -> inf$, $frac{u^2+16}{u^2+4} -> 1$ and $ln 1 = 0$. So:")+D("= 0 - frac{1}{2} ln frac{s^2+16}{s^2+4} = frac{1}{2} ln frac{s^2+4}{s^2+16}"))],
      answer=T("(i) $f(t+T) = f(t)$; e.g. $sin t$, period $2pi$. &nbsp;&nbsp; (ii) $frac{1}{2} ln frac{s^2+4}{s^2+16}$"))

    question(H, card="T2-10 V", tier=2, calc="heavy", marks=6, section="Q2a", variant=True, appeared="Jun 23 Q2a",
      title=T("$L{e^{-2t}(2 cos 5t sin 3t)}$ and $L{int_0^t t e^{-t} cos t dt}$"),
      q=T("(i) Find the Laplace transform of $e^{-2t}(2 cos 5t sin 3t)$. &nbsp;&nbsp; (ii) Evaluate $L{int_0^t t e^{-t} cos t dt}$."),
      intro="Usual split: <b>3 + 3</b>. Part (i) is <b>calculus-free</b>: an identity, the table, and a shift.",
      scheme=[(T("(i) $2 cos 5t sin 3t = sin 8t - sin 2t$"),1),(T("(i) Transform: $frac{8}{s^2+64} - frac{2}{s^2+4}$"),1),(T("(i) Shift $s -> s+2$"),1),
              (T("(ii) $L{t e^{-t} cos t} = frac{s^2 + 2s}{(s^2+2s+2)^2}$"),2),(T("(ii) Integral rule: divide by $s$"),1)],
      calcnote=T("(i) none. (ii) needs one derivative, by the quotient rule, for $L{t cos t} = -frac{d}{ds} frac{s}{s^2+1}$; then a shift and a division by $s$, neither of which is calculus."),
      steps=[("(i) Product to sum.",1, T("$2 cos A sin B = sin(A+B) - sin(A-B)$ with $A = 5t$, $B = 3t$:")+D("2 cos 5t sin 3t = sin 8t - sin 2t")),
             ("(i) Table.",1, D("L{sin 8t - sin 2t} = frac{8}{s^2+64} - frac{2}{s^2+4}")),
             ("(i) Shift s → s + 2.",1, D("L{e^{-2t}(2 cos 5t sin 3t)} = frac{8}{(s+2)^2+64} - frac{2}{(s+2)^2+4}")),
             ("(ii) The $t e^{-t} cos t$ part.",2,
              D("L{t cos t} = -frac{d}{ds} frac{s}{s^2+1} = -frac{(s^2+1) - 2s^2}{(s^2+1)^2} = frac{s^2 - 1}{(s^2+1)^2}")+
              T("Shift $s -> s+1$: $frac{(s+1)^2 - 1}{((s+1)^2+1)^2} = frac{s^2 + 2s}{(s^2 + 2s + 2)^2}$.")),
             ("(ii) Integral rule: divide by s.",1, D("L{int_0^t t e^{-t} cos t dt} = frac{1}{s} times frac{s^2+2s}{(s^2+2s+2)^2} = frac{s+2}{(s^2+2s+2)^2}"))],
      answer=T("(i) $frac{8}{(s+2)^2+64} - frac{2}{(s+2)^2+4}$ &nbsp;&nbsp;&nbsp; (ii) $frac{s+2}{(s^2+2s+2)^2}$"))

    question(H, card="T2-10 V", tier=2, calc="heavy", marks=7, section="Q1b", variant=True, appeared="Apr 23 Q1b",
      title=T("$L{2^t + frac{cos 2t - cos 3t}{t} + t sin t}$"),
      q=T("Find $L{2^t + frac{cos 2t - cos 3t}{t} + t sin t}$."),
      scheme=[(T("$2^t = e^{t ln 2}$, so $L{2^t} = frac{1}{s - ln 2}$"),2),
              (T("$L{frac{cos 2t - cos 3t}{t}} = frac{1}{2} ln frac{s^2+9}{s^2+4}$"),3),
              (T("$L{t sin t} = frac{2s}{(s^2+1)^2}$"),2)],
      calcnote=T("Three separate pieces. The $2^t$ piece has no calculus: rewrite it as an exponential. The middle piece is one $ln$-integral, and the last is one derivative."),
      steps=[("Rewrite $2^t$ as an exponential.",2, T("Since $2 = e^{ln 2}$, we get $2^t = e^{t ln 2}$, which is $e^{at}$ with $a = ln 2$:")+D("L{2^t} = frac{1}{s - ln 2}")),
             ("The divide-by-t piece.",3, D("int_s^inf (frac{u}{u^2+4} - frac{u}{u^2+9}) du = [frac{1}{2} ln frac{u^2+4}{u^2+9}]_s^inf = 0 - frac{1}{2} ln frac{s^2+4}{s^2+9} = frac{1}{2} ln frac{s^2+9}{s^2+4}")),
             ("The multiply-by-t piece.",2, D("L{t sin t} = -frac{d}{ds} frac{1}{s^2+1} = frac{2s}{(s^2+1)^2}"))],
      answer=D("L{...} = frac{1}{s - ln 2} + frac{1}{2} ln frac{s^2+9}{s^2+4} + frac{2s}{(s^2+1)^2}"))

    note_gamma = T("""<b>A note on the $t^{-3/2}$ term.</b> Strictly, $t^{-3/2}$ has no Laplace transform, because its
integral blows up at $t = 0$. The standard textbook answer, and the one the examiner expects, applies
$L{t^a} = frac{Gamma(a+1)}{s^{a+1}}$ formally with $Gamma(-frac{1}{2}) = -2sqrt{pi}$. Write it that way.""")

    question(H, card="T2-10 V", tier=2, calc="lite", marks=6, section="Q1a", variant=True, appeared="Apr 23 Q1a",
      title=T("$L{(sqrt{t} - frac{1}{sqrt{t}})^3}$ and $L{int_0^t e^{-t} cos t dt}$"),
      q=T("Find (i) $L{(sqrt{t} - frac{1}{sqrt{t}})^3}$ &nbsp;&nbsp; (ii) $L{int_0^t e^{-t} cos t dt}$"),
      intro="Usual split: <b>3 + 3</b>. <b>No differentiating or integrating</b>: expansion, the Gamma table, a shift and a division by <i>s</i>.",
      scheme=[(T("(i) Expand the cube into four powers of $t$"),1),("(i) Transform each with the Gamma formula",1),("(i) Final answer",1),
              (T("(ii) $L{e^{-t} cos t} = frac{s+1}{(s+1)^2+1}$"),1),(T("(ii) Integral rule: divide by $s$"),1),("(ii) Final answer",1)],
      calcnote=T("You only use the table entry $L{t^a} = frac{Gamma(a+1)}{s^{a+1}}$, the Gamma values (A8), first shifting, and the integral rule $L{int_0^t f} = frac{F}{s}$. None of them is calculus you do yourself.<br>") + note_gamma,
      steps=[("(i) Expand $(a - b)^3 = a^3 - 3a^2 b + 3a b^2 - b^3$ with $a = sqrt{t}$, $b = 1/sqrt{t}$.",1,
              D("(sqrt{t} - frac{1}{sqrt{t}})^3 = t^{3/2} - 3t^{1/2} + 3t^{-1/2} - t^{-3/2}")),
             ("(i) Transform each power with the Gamma values.",1,
              D("= frac{Gamma(5/2)}{s^{5/2}} - 3frac{Gamma(3/2)}{s^{3/2}} + 3frac{Gamma(1/2)}{s^{1/2}} - frac{Gamma(-1/2)}{s^{-1/2}}")),
             ("(i) Substitute Γ(5/2) = 3√π/4, Γ(3/2) = √π/2, Γ(1/2) = √π, Γ(−1/2) = −2√π.",1,
              D("= sqrt{pi}[frac{3}{4 s^{5/2}} - frac{3}{2 s^{3/2}} + frac{3}{s^{1/2}} + 2 s^{1/2}]")),
             ("(ii) First shifting.",1, D("L{e^{-t} cos t} = frac{s+1}{(s+1)^2 + 1}")),
             ("(ii) The integral rule divides by s.",1, D("L{int_0^t e^{-t} cos t dt} = frac{s+1}{s((s+1)^2+1)}")),
             ("(ii) Tidy up.",1, D("= frac{s+1}{s(s^2 + 2s + 2)}"))],
      answer=T("(i) $sqrt{pi}[frac{3}{4 s^{5/2}} - frac{3}{2 s^{3/2}} + frac{3}{sqrt{s}} + 2sqrt{s}]$ &nbsp;&nbsp;&nbsp; (ii) $frac{s+1}{s(s^2+2s+2)}$"))

    question(H, card="T2-10 V", tier=2, calc="lite", marks=4, section="Q2b", variant=True, appeared="Mar 24 Q2b",
      title=T("$L{(sqrt{t} + frac{1}{sqrt{t}})^3}$"),
      q=T("Obtain the Laplace transform of $(sqrt{t} + frac{1}{sqrt{t}})^3$."),
      scheme=[("Expand the cube",1),("Gamma values",1),("Transform term by term",1),("Final answer",1)],
      calcnote=T("Same as the Apr 23 version above, but with every sign $+$ in the expansion. Table plus Gamma only.<br>") + note_gamma,
      steps=[("Expand $(a + b)^3 = a^3 + 3a^2 b + 3a b^2 + b^3$.",1, D("(sqrt{t} + frac{1}{sqrt{t}})^3 = t^{3/2} + 3t^{1/2} + 3t^{-1/2} + t^{-3/2}")),
             ("Gamma values.",1, T("$Gamma(frac{5}{2}) = frac{3sqrt{pi}}{4}$, $Gamma(frac{3}{2}) = frac{sqrt{pi}}{2}$, $Gamma(frac{1}{2}) = sqrt{pi}$, $Gamma(-frac{1}{2}) = -2sqrt{pi}$.")),
             ("Transform term by term.",1, D("= frac{3sqrt{pi}}{4 s^{5/2}} + frac{3sqrt{pi}}{2 s^{3/2}} + frac{3sqrt{pi}}{s^{1/2}} - 2sqrt{pi} s^{1/2}")),
             ("Factor.",1, D("= sqrt{pi}[frac{3}{4 s^{5/2}} + frac{3}{2 s^{3/2}} + frac{3}{sqrt{s}} - 2sqrt{s}]"))],
      answer=D("L{(sqrt{t} + frac{1}{sqrt{t}})^3} = sqrt{pi}[frac{3}{4 s^{5/2}} + frac{3}{2 s^{3/2}} + frac{3}{sqrt{s}} - 2sqrt{s}]"))

    # ================================================================ T2-15 (Unit I)
    question(H, card="T2-15", tier=2, calc="none", marks=2, section="Q1a",
      appeared="Mar 24 Q1a &middot; <span class='muted'>(the 2-mark slot is new in the current format; one opens every question)</span>",
      title="Write the Laplace transform of a periodic function",
      q="Write the Laplace transform of a periodic function.",
      scheme=[("The formula, with the integral over one period",1),(T("State that $T$ is the period, i.e. $f(t + T) = f(t)$"),1)],
      steps=[("Write the formula.",1, D("L{f(t)} = frac{1}{1 - e^{-sT}} int_0^T e^{-st} f(t) dt")),
             ("Say what T is.",1, T("Here $f$ is periodic with period $T$, meaning $f(t + T) = f(t)$ for all $t$."))],
      answer=T("$L{f(t)} = frac{1}{1 - e^{-sT}} int_0^T e^{-st} f(t) dt$, where $T$ is the period of $f$."),
      watch=["Two marks for two lines. Learn it exactly: it is also the first step of every periodic-function question."])

    question(H, card="T2-15 V", tier=2, calc="none", marks=2, section="Q2a", variant=True, appeared="Mar 24 Q2a",
      title="Define the Laplace transform", q="Define the Laplace transform of a function.",
      scheme=[("The integral definition",1),(T("The conditions: $t >= 0$, and the integral must converge"),1)],
      steps=[("The definition.",1, D("L{f(t)} = F(s) = int_0^inf e^{-st} f(t) dt")),
             ("The conditions.",1, T("Here $f(t)$ is defined for $t >= 0$, and the transform exists for those $s$ for which the integral converges."))],
      answer=T("$L{f(t)} = int_0^inf e^{-st} f(t) dt$, for $f$ defined on $t >= 0$, provided the integral converges."))

    question(H, card="T2-15 V", tier=3, calc="none", marks=2, section="Q1a / Q2a (predicted)", variant=True,
      appeared="<b>never asked yet</b>, but it is on the syllabus (&ldquo;existence conditions&rdquo;) and fits the 2-mark slot exactly",
      title="State the conditions for the Laplace transform to exist",
      q="State sufficient conditions for the existence of the Laplace transform of <i>f</i>(<i>t</i>).",
      scheme=[("Piecewise continuous on every finite interval",1),("Of exponential order",1)],
      steps=[("Condition 1.",1, T("$f(t)$ is <b>piecewise continuous</b> on every finite interval $0 <= t <= N$.")),
             ("Condition 2.",1, T("$f(t)$ is of <b>exponential order</b>: there are constants $M$, $a$ with $|f(t)| <= M e^{at}$ for all large $t$. Then $L{f}$ exists for $s > a$."))],
      answer=T("<i>f</i> is piecewise continuous on every finite interval, and of exponential order ($|f(t)| <= M e^{at}$)."))

    # ================================================================ T3-07 (Unit I proofs)
    question(H, card="T3-07", tier=3, calc="heavy", marks=7, section="Q2b", appeared="Jun 23 Q2b",
      title=T("Prove $L{frac{f(t)}{t}} = int_s^inf F(s) ds$, hence $L{frac{sin 4t}{t}}$"),
      q=T("If $L{f(t)} = F(s)$, prove that $L{frac{f(t)}{t}} = int_s^inf F(s) ds$, and hence find $L{frac{sin 4t}{t}}$."),
      scheme=[("Write the right-hand side as a double integral",1),("Swap the order of integration",2),
              (T("Inner integral: $int_s^inf e^{-ut} du = frac{e^{-st}}{t}$"),1),(T("Recognise $L{frac{f}{t}}$"),1),
              (T("Hence: $L{sin 4t} = frac{4}{s^2+16}$"),1),(T("$int_s^inf frac{4}{u^2+16} du = tan^{-1} frac{4}{s}$"),1)],
      calcnote=T("""A double integral, and swapping its order. The idea: $int_s^inf [int_0^inf (...) dt] du$ adds up the same
things as $int_0^inf [int_s^inf (...) du] dt$, just in a different order. After swapping, the inner integral is easy:
$int e^{-ut} du = -frac{e^{-ut}}{t}$, treating $t$ as a constant."""),
      steps=[("Write F as its definition inside the integral.",1, D("int_s^inf F(u) du = int_s^inf [int_0^inf e^{-ut} f(t) dt] du")),
             ("Swap the order of integration.",2, D("= int_0^inf f(t) [int_s^inf e^{-ut} du] dt")),
             ("Do the inner integral; t is a constant here.",1, D("int_s^inf e^{-ut} du = [-frac{e^{-ut}}{t}]_s^inf = 0 + frac{e^{-st}}{t}")),
             ("Recognise the result.",1, D("int_s^inf F(u) du = int_0^inf e^{-st} frac{f(t)}{t} dt = L{frac{f(t)}{t}} &nbsp; qed")),
             ("Hence: transform sin 4t.",1, D("L{sin 4t} = frac{4}{s^2 + 16}")),
             ("Apply the result just proved.",1, D("L{frac{sin 4t}{t}} = int_s^inf frac{4}{u^2+16} du = [tan^{-1} frac{u}{4}]_s^inf = frac{pi}{2} - tan^{-1} frac{s}{4} = tan^{-1} frac{4}{s}"))],
      answer=T("Proved; and $L{frac{sin 4t}{t}} = tan^{-1} frac{4}{s}$ &nbsp;$(= frac{pi}{2} - tan^{-1} frac{s}{4} = cot^{-1} frac{s}{4})$"))

    question(H, card="T3-07 V", tier=3, calc="lite", marks=7, section="Q2b", variant=True, appeared="Sep 23 Q2b",
      title=T("Prove $L{(sinh at) f(t)} = frac{1}{2}[F(s-a) - F(s+a)]$; evaluate $L{t^8 sinh 2t}$"),
      q=T("If $L{f(t)} = F(s)$, prove that $L{(sinh at) f(t)} = frac{1}{2}[F(s-a) - F(s+a)]$, and also evaluate $L[t^8 sinh 2t]$."),
      scheme=[(T("Write $sinh at = frac{e^{at} - e^{-at}}{2}$"),1),("Split into two transforms",1),("First shifting on each",2),
              ("State the result",1),(T("$L{t^8} = frac{8!}{s^9}$"),1),(T("Apply with $a = 2$"),1)],
      calcnote=T("<b>No integration or differentiation at all.</b> The whole proof is the definition of $sinh$ plus the first shifting theorem, used twice."),
      steps=[("Write sinh in exponentials.",1, D("(sinh at) f(t) = frac{1}{2}[e^{at} f(t) - e^{-at} f(t)]")),
             ("Transform both pieces.",1, D("L{(sinh at) f(t)} = frac{1}{2}[L{e^{at} f(t)} - L{e^{-at} f(t)}]")),
             ("First shifting, twice.",2, T("$L{e^{at} f} = F(s - a)$ and $L{e^{-at} f} = F(s + a)$:")),
             ("Conclude.",1, D("L{(sinh at) f(t)} = frac{1}{2}[F(s-a) - F(s+a)] &nbsp; qed")),
             ("Evaluate: start from $L{t^8}$.",1, D("F(s) = L{t^8} = frac{8!}{s^9} = frac{40320}{s^9}")),
             ("Apply with a = 2.",1, D("L{t^8 sinh 2t} = frac{1}{2}[frac{40320}{(s-2)^9} - frac{40320}{(s+2)^9}] = 20160[frac{1}{(s-2)^9} - frac{1}{(s+2)^9}]"))],
      answer=T("Proved; and $L{t^8 sinh 2t} = 20160[frac{1}{(s-2)^9} - frac{1}{(s+2)^9}]$"))

    question(H, card="T3-07 V", tier=3, calc="heavy", marks=6, section="Q1c / Q2c (predicted)", variant=True,
      appeared="<b>never asked yet</b>; the syllabus lists &ldquo;transform of derivatives&rdquo;, and it is the alternate proof in the examiner&rsquo;s stock",
      title=T("Prove $L{f'(t)} = sF(s) - f(0)$"),
      q=T("If $L{f(t)} = F(s)$, prove that $L{f'(t)} = sF(s) - f(0)$."),
      scheme=[("Start from the definition",1),("Set up integration by parts",2),("Evaluate the boundary term",2),("Conclude",1)],
      calcnote=T("<b>Integration by parts</b>, once: $int u dv = uv - int v du$, with $u = e^{-st}$ and $dv = f'(t) dt$, so $v = f(t)$."),
      steps=[("Definition.",1, D("L{f'(t)} = int_0^inf e^{-st} f'(t) dt")),
             ("Integrate by parts with $u = e^{-st}$, $dv = f'(t) dt$.",2, D("= [e^{-st} f(t)]_0^inf - int_0^inf (-s e^{-st}) f(t) dt")),
             ("The boundary term.",2, T("At $t -> inf$, $e^{-st} f(t) -> 0$ (exponential order). At $t = 0$ it equals $f(0)$. So the bracket is $0 - f(0) = -f(0)$.")),
             ("Conclude.",1, D("L{f'(t)} = -f(0) + s int_0^inf e^{-st} f(t) dt = s F(s) - f(0) &nbsp; qed"))],
      answer=D("L{f'(t)} = s F(s) - f(0)"))

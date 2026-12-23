from core import T, D, m, mat_html, frac_html

def build(H):
    intro(H); part_a(H); part_b(H)

def intro(H):
    w = H.append
    # ------------------------------------------------------------------ cover
    w('<div class="u0">')
    w(T("""<div class="cover"><h1>24CS31 &mdash; The Answer Book</h1>
<div class="sub">Laplace Transforms &amp; Vector Space &middot; III Semester B.E. &middot; every question in the Prediction Sheet, answered</div>
<p style="margin-top:12px">This book takes <b>every question listed in the 22-page Prediction Sheet</b>, the 36 prediction cards
(T1-01 to T3-07) plus every past-paper question in its appendix, and solves each one in full. It is arranged
<b>unit by unit</b>, and inside each unit <b>by importance</b>, in the same tier order as the Prediction Sheet.</p>
<p>Every answer was checked with a computer algebra system before it was written down.</p></div>"""))

    w('<div class="sec">How to read a question page</div>')
    w(T("""<p>Every question has the same layout, so after two pages you will know where everything is:</p>
<table class="key">
<tr><td style="width:30%"><b>Header bar</b></td><td>The card number from the Prediction Sheet (for example <b>T1-07</b>), the topic, and on the right <b>how many marks the question carries</b>. Badges below it show the tier and the calculus level.</td></tr>
<tr><td><b>Section &amp; Appeared in</b></td><td>Which slot on the paper it takes (for example <b>Q6b</b>), and every past paper it came from.</td></tr>
<tr><td><b>Marks</b></td><td>The marks again, as <b>[7 Marks]</b> under the question the way the paper prints it, and a <b>Marks</b> line with its marks in every paper it appeared in. Some questions changed size between papers: T1-13 was 7 marks in Jun 23 but 4 in Mar 24.</td></tr>
<tr><td><b>Marking scheme</b></td><td>A table of exactly what earns each mark. Every solution step carries a <b>+marks</b> chip matching this table, so you can see which lines on your answer sheet score.</td></tr>
<tr><td><b>Where is the calculus?</b></td><td>A colour-coded box saying whether the question needs calculus, and if so, which step and how to do it from zero.</td></tr>
<tr><td><b>Full solution</b></td><td>Numbered steps with nothing skipped.</td></tr>
<tr><td><b>Final answer</b></td><td>The green box. This is what the examiner checks first.</td></tr>
</table>"""))

    w('<div class="sec">The colour key</div>')
    w(T("""<table class="key">
<tr><td style="width:36%"><span class="bdg t1">TIER 1 &middot; SAME VALUES REPEAT</span></td><td>Set more than once <b>with identical numbers</b>. Learn the exact answer.</td></tr>
<tr><td><span class="bdg tp">TIER 1 &middot; PROMOTED</span></td><td>The sheet had this in Tier 2, but checking showed it repeats with identical values. See the correction below.</td></tr>
<tr><td><span class="bdg t2">TIER 2 &middot; SAME TOPIC, NEW NUMBERS</span></td><td>The topic always comes up, but the numbers change. Learn the <b>method</b>.</td></tr>
<tr><td><span class="bdg t3">TIER 3 &middot; PROBABLE / AMBUSH</span></td><td>Asked once, or on the syllabus but never asked yet.</td></tr>
<tr><td><span class="bdg cnone">NO CALCULUS</span></td><td>Pure arithmetic, algebra and matrices. <b>You can do every one of these from square one.</b></td></tr>
<tr><td><span class="bdg clite">CALCULUS-LITE</span></td><td>Uses the Laplace <b>table</b> instead of calculus. You look formulas up and do algebra; you never integrate or differentiate yourself.</td></tr>
<tr><td><span class="bdg cheavy">CALCULUS</span></td><td>Needs real differentiation or integration. Each one explains the calculus step from zero.</td></tr>
</table>
<p><b>Unit colours:</b>
<span class="bdg" style="background:#1b4ed8;color:#fff">UNIT I</span>
<span class="bdg" style="background:#0c7268;color:#fff">UNIT II</span>
<span class="bdg" style="background:#6b26c9;color:#fff">UNIT III</span>
<span class="bdg" style="background:#b0560a;color:#fff">UNIT IV</span>
<span class="bdg" style="background:#b8123f;color:#fff">UNIT V</span></p>"""))

    w('<div class="sec">Three corrections to earlier material</div>')
    w(T("""<div class="fix"><b class="k">1. The ODE system is a Tier-1 repeat, not Tier 2.</b> The system
$x' - 2y = cos 2t$, $y' + 2x = sin 2t$, $x(0) = 1$, $y(0) = 0$ was set in <b>three of the four papers</b> with
identical values: Mar 24 Q4d, and Apr 23 Q3c and Jun 23 Q4c, where it is worded as a &ldquo;particle moving along a
plane curve&rdquo;. The Prediction Sheet filed it under T2-05 as a different-values question. Here it is promoted
to Tier 1 and answered in full.</div>
<div class="fix"><b class="k">2. Jun 23&rsquo;s positive-definite matrix is NOT positive definite.</b> The earlier
Worked Solutions said $mat{8,-6,2;-6,7,-4;2,-4,3}$ was positive definite. Its leading minors are $8$, $20$ and
<b>$0$</b>, so it is only <b>positive semi-definite</b> (its eigenvalues are $0$, $3$, $15$). The correct working is in Unit V.</div>
<div class="fix"><b class="k">3. Some answers are &ldquo;no&rdquo; or &ldquo;infinitely many&rdquo;.</b>
The Apr 23 least-squares question has <b>infinitely many</b> least-squares solutions, because a variable is free.
The Mar 24 set of four matrices is <b>not</b> a basis. Jun 23&rsquo;s three vectors are <b>dependent</b>. Every
one is worked out in full, so you can trust a &ldquo;no&rdquo; when you get one.</div>"""))

    w('<div class="sec">If you are starting from square one</div>')
    w(T("""<p>Calculus decides where you should begin. Here is how the five units split:</p>
<table class="key">
<tr><td style="width:24%"><span class="bdg" style="background:#6b26c9;color:#fff">UNIT III</span></td><td><span class="bdg cnone">NO CALCULUS</span> every question. Vectors and 2&times;2 / 3&times;3 matrices.</td></tr>
<tr><td><span class="bdg" style="background:#b0560a;color:#fff">UNIT IV</span></td><td><span class="bdg cnone">NO CALCULUS</span> every question. Row reduction and dot products.</td></tr>
<tr><td><span class="bdg" style="background:#b8123f;color:#fff">UNIT V</span></td><td><span class="bdg cnone">NO CALCULUS</span> every question. Determinants and eigenvectors.</td></tr>
<tr><td><span class="bdg" style="background:#0c7268;color:#fff">UNIT II</span></td><td>Mostly <span class="bdg clite">CALCULUS-LITE</span>. The Laplace method <b>turns differential equations into algebra</b>; the table does the calculus for you.</td></tr>
<tr><td><span class="bdg" style="background:#1b4ed8;color:#fff">UNIT I</span></td><td>Mostly <span class="bdg cheavy">CALCULUS</span>. The hardest unit if you are new to calculus.</td></tr>
</table>
<p><b>Units III, IV and V are 60 of the 100 marks, and none of them needs calculus.</b> Read Part B (the matrix
toolkit) and start there. Then read Part A (calculus from zero) and do Unit II. Do Unit I last.</p>
<p>This book is still printed in unit order I &rarr; V, as you asked, so you can find any question by its unit.</p>"""))

    w('<div class="sec">About the marking schemes</div>')
    w(T("""<p>MSRIT does not publish its marking schemes. The schemes here follow standard <b>step-marking</b>:
marks for writing the correct formula or method, for each key intermediate result, and for the final answer. Where
a 2023 question has parts (i) and (ii) under one mark, the split shown is the usual even or effort-weighted one,
and it is stated each time.</p>
<p><b>What step-marking means for you:</b> a wrong final answer can still earn most of the marks if your method is
right and shown. <b>Always write the formula you are using before you use it.</b> That line alone is often worth
a mark.</p>"""))
    w('</div>')

def part_a(H):
    w = H.append
    # ================================================================== PART A: CALCULUS FROM ZERO
    w('<div class="brk"></div><div class="u0"><div class="sec">Part A &mdash; Calculus from zero (only what this exam needs)</div>')
    w(T("""<p>You do not need a calculus course. You need about <b>a dozen facts</b>, and this part gives you exactly
those. Each one comes with a tiny example.</p>"""))

    w(T("""<div class="pbox"><div class="pt">A1. The functions you will meet</div>
<ul>
<li><b>Powers.</b> $t$, $t^2$, $t^n$. Roots are powers too: $sqrt{t} = t^{1/2}$ and $frac{1}{sqrt{t}} = t^{-1/2}$. Rules:
$t^a t^b = t^{a+b}$ and $frac{1}{t^a} = t^{-a}$.</li>
<li><b>The exponential $e^{at}$.</b> $e approx 2.718$. Three facts you will use constantly:
$e^0 = 1$, &nbsp; $e^a e^b = e^{a+b}$, &nbsp; and <b>$e^{-st} -> 0$ as $t -> inf$</b> (for $s > 0$). That last
one is why every Laplace integral works.</li>
<li><b>Sine and cosine.</b> $sin 0 = 0$, $cos 0 = 1$, $sin^2 x + cos^2 x = 1$.
Special angles: $sin frac{pi}{2} = 1$, $cos frac{pi}{2} = 0$, $sin frac{pi}{6} = frac{1}{2}$, $cos frac{pi}{6} = frac{sqrt{3}}{2}$.</li>
<li><b>Hyperbolic functions</b> are just combinations of exponentials:
$sinh at = frac{e^{at} - e^{-at}}{2}$, &nbsp; $cosh at = frac{e^{at} + e^{-at}}{2}$.</li>
<li><b>The logarithm $ln$</b> undoes the exponential: $ln(e^x) = x$. Rules:
$ln(ab) = ln a + ln b$, &nbsp; $ln frac{a}{b} = ln a - ln b$, &nbsp; $ln 1 = 0$.</li>
<li><b>$tan^{-1}$</b> (inverse tangent): $tan^{-1} 0 = 0$, $tan^{-1} 1 = frac{pi}{4}$, and $tan^{-1}(inf) = frac{pi}{2}$.</li>
</ul></div>"""))

    w(T("""<div class="pbox"><div class="pt">A2. Two trig identities that turn products into sums</div>
<p>Several Unit I questions multiply two trig functions together. Always split the product into a sum first:</p>
""" + D("2 sin A cos B = sin(A+B) + sin(A-B)") + D("2 cos A cos B = cos(A+B) + cos(A-B)") +
"""<div class="ex">Example: $sin 3t cos 2t = frac{1}{2}[sin 5t + sin t]$.</div>
<p>The <b>compound-angle</b> formulae (used in the rotation proof):</p>""" +
D("cos(A+B) = cos A cos B - sin A sin B, &nbsp;&nbsp; sin(A+B) = sin A cos B + cos A sin B") + "</div>"))

    w(T("""<div class="pbox"><div class="pt">A3. Differentiation = &ldquo;how fast is it changing?&rdquo;</div>
<p>The <b>derivative</b> $frac{d}{dt} f$, also written $f'$, measures how steeply $f$ rises or falls. You will only
ever need these rules:</p>
<table class="ft"><tr><th style="width:38%">Function</th><th style="width:30%">Its derivative</th><th>Example</th></tr>
<tr><td>a constant $c$</td><td>$0$</td><td>$frac{d}{dt}(7) = 0$</td></tr>
<tr><td>$t^n$</td><td>$n t^{n-1}$</td><td>$frac{d}{dt}(t^3) = 3t^2$</td></tr>
<tr><td>$e^{at}$</td><td>$a e^{at}$</td><td>$frac{d}{dt}(e^{-2t}) = -2e^{-2t}$</td></tr>
<tr><td>$sin at$</td><td>$a cos at$</td><td>$frac{d}{dt}(sin 2t) = 2 cos 2t$</td></tr>
<tr><td>$cos at$</td><td>$-a sin at$</td><td>$frac{d}{dt}(cos 3t) = -3 sin 3t$</td></tr>
<tr><td>$ln(g(s))$</td><td>$frac{g'(s)}{g(s)}$</td><td>$frac{d}{ds} ln(s^2+1) = frac{2s}{s^2+1}$</td></tr>
<tr><td>$tan^{-1}(g(s))$</td><td>$frac{g'(s)}{1 + g(s)^2}$</td><td>see Unit II</td></tr>
</table>
<p><b>Chain rule</b> (a function inside a function): differentiate the outside, keep the inside, then multiply by the
derivative of the inside.</p>
<div class="ex">$frac{d}{dt} sin sqrt{t} = cos sqrt{t} times frac{d}{dt} sqrt{t} = cos sqrt{t} times frac{1}{2 sqrt{t}}$</div>
<p><b>The one you will use most.</b> To differentiate a fraction like $frac{3}{s^2+9}$, rewrite it as a power:</p>
""" + D("frac{d}{ds} frac{3}{s^2+9} = frac{d}{ds} 3(s^2+9)^{-1} = 3 times (-1)(s^2+9)^{-2} times 2s = frac{-6s}{(s^2+9)^2}") +
"""<p><b>Product rule</b> (two things multiplied): $(uv)' = u'v + uv'$.</p>
<p><b>Quotient rule</b> (one thing divided by another): $(frac{u}{v})' = frac{u'v - uv'}{v^2}$.</p></div>"""))

    w(T("""<div class="pbox"><div class="pt">A4. Integration = the reverse of differentiation (&ldquo;area under the curve&rdquo;)</div>
<table class="ft"><tr><th style="width:42%">Integral</th><th>Answer</th></tr>
<tr><td>$int t^n dt$</td><td>$frac{t^{n+1}}{n+1}$</td></tr>
<tr><td>$int e^{at} dt$</td><td>$frac{e^{at}}{a}$</td></tr>
<tr><td>$int frac{1}{u+a} du$</td><td>$ln(u+a)$</td></tr>
<tr><td>$int frac{u}{u^2+a^2} du$</td><td>$frac{1}{2} ln(u^2+a^2)$</td></tr>
<tr><td>$int frac{1}{u^2+a^2} du$</td><td>$frac{1}{a} tan^{-1} frac{u}{a}$</td></tr>
</table>
<p><b>Definite integrals</b>: work out the antiderivative, then subtract: $int_a^b f = [F]_a^b = F(b) - F(a)$.</p>
<p><b>Going up to infinity</b>: substitute the limit using the facts from A1: $e^{-inf} = 0$, $tan^{-1}(inf) = frac{pi}{2}$,
and $ln frac{u+a}{u+b} -> ln 1 = 0$ as $u -> inf$.</p>
<div class="ex">$int_s^inf frac{1}{u^2+1} du = [tan^{-1} u]_s^inf = frac{pi}{2} - tan^{-1} s$</div>
<p><b>Integration by parts</b> (used in the periodic-function and proof questions):
$int u dv = uv - int v du$. Choose $u$ to be the part that gets simpler when you differentiate it, such as $t$.</p></div>"""))

    w(T("""<div class="pbox"><div class="pt">A5. What the Laplace transform actually is</div>
<p>It is a <b>machine</b>: you feed in a function of time $f(t)$ and it gives back a function of $s$:</p>""" +
D("L{f(t)} = F(s) = int_0^inf e^{-st} f(t) dt") +
"""<p><b>Why engineers use it:</b> it turns <b>differentiation into multiplication by $s$</b>. A differential
equation, which is calculus, becomes an ordinary algebra equation. Solve the algebra, then transform back.</p>
<p><b>The good news:</b> in the exam you almost never compute that integral yourself. You use the
<b>table</b> and the <b>rules</b> in A6 and A7, like a dictionary.</p></div>"""))

    w(T("""<div class="pbox"><div class="pt">A6. The Laplace table &mdash; learn this by heart</div>
<table class="ft"><tr><th style="width:30%">$f(t)$</th><th style="width:30%">$F(s) = L{f(t)}$</th><th>Note</th></tr>
<tr><td>$1$</td><td>$frac{1}{s}$</td><td></td></tr>
<tr><td>$t^n$</td><td>$frac{n!}{s^{n+1}}$</td><td>$t -> frac{1}{s^2}$, &nbsp; $t^2 -> frac{2}{s^3}$, &nbsp; $t^3 -> frac{6}{s^4}$</td></tr>
<tr><td>$e^{at}$</td><td>$frac{1}{s-a}$</td><td>$e^{-2t} -> frac{1}{s+2}$</td></tr>
<tr><td>$sin at$</td><td>$frac{a}{s^2+a^2}$</td><td>number on <b>top</b></td></tr>
<tr><td>$cos at$</td><td>$frac{s}{s^2+a^2}$</td><td>$s$ on <b>top</b></td></tr>
<tr><td>$sinh at$</td><td>$frac{a}{s^2-a^2}$</td><td>minus in the denominator</td></tr>
<tr><td>$cosh at$</td><td>$frac{s}{s^2-a^2}$</td><td></td></tr>
<tr><td>$t^a$ ($a$ not a whole number)</td><td>$frac{Gamma(a+1)}{s^{a+1}}$</td><td>uses the Gamma function, see A8</td></tr>
<tr><td>$u(t-a)$, the unit step</td><td>$frac{e^{-as}}{s}$</td><td></td></tr>
<tr><td>$delta(t-a)$, the impulse</td><td>$e^{-as}$</td><td></td></tr>
</table></div>"""))

    w(T("""<div class="pbox"><div class="pt">A7. The rules &mdash; what each question is really testing</div>
<table class="ft"><tr><th style="width:24%">Rule</th><th style="width:40%">Formula</th><th>Is it calculus?</th></tr>
<tr><td><b>First shifting</b></td><td>$L{e^{at} f(t)} = F(s-a)$</td><td><span class="bdg cnone">NO</span> just replace $s$ by $s - a$</td></tr>
<tr><td><b>Second shifting</b></td><td>$L{g(t-a) u(t-a)} = e^{-as} G(s)$</td><td><span class="bdg cnone">NO</span> multiply by $e^{-as}$</td></tr>
<tr><td><b>Multiply by $t$</b></td><td>$L{t f(t)} = -frac{d}{ds} F(s)$</td><td><span class="bdg cheavy">YES</span> differentiate $F$</td></tr>
<tr><td><b>Multiply by $t^n$</b></td><td>$L{t^n f(t)} = (-1)^n frac{d^n}{ds^n} F(s)$</td><td><span class="bdg cheavy">YES</span></td></tr>
<tr><td><b>Divide by $t$</b></td><td>$L{frac{f(t)}{t}} = int_s^inf F(u) du$</td><td><span class="bdg cheavy">YES</span> integrate $F$</td></tr>
<tr><td><b>Derivative</b></td><td>$L{y'} = sY - y(0)$<br>$L{y''} = s^2 Y - s y(0) - y'(0)$</td><td><span class="bdg cnone">NO</span> just a formula</td></tr>
<tr><td><b>Integral</b></td><td>$L{int_0^t f(u) du} = frac{F(s)}{s}$</td><td><span class="bdg cnone">NO</span> divide by $s$</td></tr>
<tr><td><b>Periodic, period $T$</b></td><td>$L{f} = frac{1}{1 - e^{-sT}} int_0^T e^{-st} f(t) dt$</td><td><span class="bdg cheavy">YES</span> one integral</td></tr>
<tr><td><b>Inverse of $F'$</b></td><td>$L^{-1}{F'(s)} = -t f(t)$</td><td><span class="bdg cheavy">YES</span> differentiate first</td></tr>
<tr><td><b>Convolution</b></td><td>$L^{-1}{F G} = int_0^t f(u) g(t-u) du$</td><td><span class="bdg cheavy">YES</span> one integral</td></tr>
</table>
<p>The <span class="bdg cnone">NO</span> rows are your friends: a question built only from those is calculus-free in practice.</p></div>"""))

    w(T("""<div class="pbox"><div class="pt">A8. The Gamma function (for $sqrt{t}$ questions)</div>
<p>$Gamma$ extends the factorial to fractions. The four facts you need:</p>""" +
D("Gamma(n+1) = n! &nbsp;&nbsp;&nbsp; Gamma(frac{1}{2}) = sqrt{pi} &nbsp;&nbsp;&nbsp; Gamma(x+1) = x Gamma(x)") +
"""<p>From those: $Gamma(frac{3}{2}) = frac{1}{2}sqrt{pi}$, &nbsp; $Gamma(frac{5}{2}) = frac{3}{4}sqrt{pi}$, &nbsp;
$Gamma(frac{7}{2}) = frac{15}{8}sqrt{pi}$, &nbsp; and $Gamma(-frac{1}{2}) = -2sqrt{pi}$.</p></div>"""))

    w(T("""<div class="pbox"><div class="pt">A9. Partial fractions &mdash; pure algebra, and the key to every inverse transform</div>
<p>To find $L^{-1}$ of a fraction, split it into simple pieces that are in the table. Three cases:</p>
<table class="ft"><tr><th style="width:38%">Denominator has&hellip;</th><th>Write it as</th></tr>
<tr><td>different linear factors</td><td>$frac{A}{s-a} + frac{B}{s-b}$</td></tr>
<tr><td>a repeated factor</td><td>$frac{A}{s-a} + frac{B}{(s-a)^2}$</td></tr>
<tr><td>a quadratic that will not factor</td><td>$frac{A}{s-a} + frac{Bs + C}{s^2 + ps + q}$</td></tr>
</table>
<p><b>The cover-up trick</b> finds each constant in one line. Multiply both sides by the whole denominator, then
substitute the value of $s$ that makes one factor zero.</p>
<div class="ex">$frac{3s+2}{(s-2)(s+1)} = frac{A}{s-2} + frac{B}{s+1}$ &nbsp;&rarr;&nbsp; $3s + 2 = A(s+1) + B(s-2)$.<br>
Put $s = 2$: $8 = 3A$, so $A = frac{8}{3}$. &nbsp; Put $s = -1$: $-1 = -3B$, so $B = frac{1}{3}$.</div>
<p>Then each piece inverts from the table: $L^{-1}{frac{1}{s-a}} = e^{at}$.</p></div>"""))
    w('</div>')

def part_b(H):
    w = H.append
    # ================================================================== PART B: MATRIX TOOLKIT
    w('<div class="brk"></div><div class="u0"><div class="sec">Part B &mdash; The matrix toolkit from zero</div>')
    w(T("""<p>Units III, IV and V use only these eight skills. Get them solid and those 60 marks are within reach.</p>"""))
    w(T("""<div class="pbox"><div class="pt">B1. Multiplying a matrix by a vector, and two matrices together</div>
<p>Each entry of the answer is <b>a row times a column</b>: multiply matching entries and add them up.</p>""" +
D("mat{1,2;3,4} vec{5,6} = vec{1 times 5 + 2 times 6, 3 times 5 + 4 times 6} = vec{17, 39}") +
"""<p>For two matrices $AB$: the entry in row $i$, column $j$ of $AB$ is (row $i$ of $A$) times (column $j$ of $B$).
<b>Order matters</b>: $AB$ is usually not equal to $BA$.</p>
<p>The <b>identity</b> $I = mat{1,0;0,1}$ does nothing: $I bf{x} = bf{x}$.</p></div>"""))
    w(T("""<div class="pbox"><div class="pt">B2. Transpose and symmetric</div>
<p>The <b>transpose</b> $A^T$ turns rows into columns: $mat{1,2;3,4}^T = mat{1,3;2,4}$. A matrix is
<b>symmetric</b> if $A^T = A$, meaning it is a mirror image across the diagonal.</p></div>"""))
    w(T("""<div class="pbox"><div class="pt">B3. The determinant</div>""" +
D("det mat{a,b;c,d} = ad - bc") +
"""<p><b>For a 3&times;3</b>, expand along the first row. The signs alternate $+ - +$, and each entry is multiplied
by the 2&times;2 determinant left when you cross out its row and column:</p>""" +
D("det mat{a,b,c;d,e,f;g,h,i} = a(ei - fh) - b(di - fg) + c(dh - eg)") +
"""<p><b>Two shortcuts worth knowing:</b> if two rows are equal, $det = 0$. And $det = 0$ means the rows are
<b>dependent</b> and the matrix has <b>no inverse</b>.</p></div>"""))
    w(T("""<div class="pbox"><div class="pt">B4. Inverse of a 2&times;2</div>""" +
D("mat{a,b;c,d}^{-1} = frac{1}{ad-bc} mat{d,-b;-c,a}") +
"""<p>Swap the diagonal, flip the signs of the other two, divide by the determinant.</p></div>"""))
    w(T("""<div class="pbox"><div class="pt">B5. Row reduction &mdash; the single most used skill in Units III and IV</div>
<p>Three moves are allowed, and none of them changes the solutions:</p>
<ul><li>swap two rows; &nbsp; multiply a row by a non-zero number; &nbsp; add a multiple of one row to another.</li></ul>
<p>Use them to get zeros below each leading number. The first non-zero number in each row is a <b>pivot</b>.</p>
<ul><li><b>Rank</b> = the number of pivots.</li>
<li>A variable whose column has <b>no pivot</b> is <b>free</b>: you may give it any value.</li>
<li>A row reading $[0 0 0 | k]$ with $k != 0$ means <b>no solution</b>.</li></ul>
<div class="ex">$mat{1,2;2,4} -> mat{1,2;0,0}$ (row 2 minus 2 &times; row 1). One pivot, so the rank is 1, and $x_2$ is free.</div></div>"""))
    w(T("""<div class="pbox"><div class="pt">B6. Dot product, length, unit vectors, orthogonal</div>
<ul><li><b>Dot product:</b> $bf{u} cdot bf{v} = u_1 v_1 + u_2 v_2 + ...$ &nbsp; e.g. $(1,2) cdot (3,4) = 3 + 8 = 11$.</li>
<li><b>Length:</b> $||bf{v}|| = sqrt{bf{v} cdot bf{v}}$ &nbsp; e.g. $||(3,4)|| = sqrt{9+16} = 5$.</li>
<li><b>Unit vector</b> (normalise): divide by the length, $frac{bf{v}}{||bf{v}||}$.</li>
<li><b>Orthogonal</b> (perpendicular) means $bf{u} cdot bf{v} = 0$.</li></ul></div>"""))
    w(T("""<div class="pbox"><div class="pt">B7. Eigenvalues and eigenvectors</div>
<p>An <b>eigenvector</b> $bf{v}$ is a direction that the matrix only stretches: $A bf{v} = lambda bf{v}$. The
stretch factor $lambda$ is the <b>eigenvalue</b>.</p>
<ul><li><b>Find the eigenvalues:</b> solve $det(A - lambda I) = 0$.</li>
<li><b>Find each eigenvector:</b> put that $lambda$ back and solve $(A - lambda I)bf{v} = bf{0}$ by row reduction.</li></ul>
<p><b>Two free checks:</b> the eigenvalues add up to the <b>trace</b> (the sum of the diagonal), and they multiply
to the <b>determinant</b>.</p></div>"""))
    w(T("""<div class="pbox"><div class="pt">B8. Complex numbers (for the Hermitian and unitary questions)</div>
<ul><li>$i^2 = -1$. So $-i^2 = +1$, and $i times (-i) = 1$.</li>
<li>The <b>conjugate</b> flips the sign of the $i$ part: $bar{3 + 2i} = 3 - 2i$.</li>
<li>$(a + bi)(a - bi) = a^2 + b^2$, &nbsp; e.g. $(1+i)(1-i) = 2$.</li>
<li>$A^*$ (the &ldquo;conjugate transpose&rdquo;) = transpose, then conjugate every entry.</li></ul></div>"""))
    w('</div>')

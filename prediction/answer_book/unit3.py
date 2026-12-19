from core import T, D, m, question, unit_banner

NOCALC_MAT = "No calculus anywhere. You need 2&times;2 matrix multiplication and a 2&times;2 inverse (Part B1, B4)."

def build(H):
    unit_banner(H, "u3", "III", "Vector Space and Linear Transformation",
      "Answer <b>Q5 or Q6</b> &middot; each is a(6) + b(7) + c(7) = 20 marks",
      T("""<b class="k">Your strongest unit if you are starting from zero.</b> There is <b>no calculus anywhere</b> in this
unit. Every question uses vectors, 2&times;2 or 3&times;3 matrices, determinants, and row reduction (Part B).<br>
<b class="k">Which question to answer:</b> Q5 usually holds <b>span/basis</b> (T2-12), <b>prove $T$ is linear</b>
(T2-04) and the <b>rotation proof</b> (T1-10), which is the bookwork question. Q6 usually holds <b>composition</b>
(T2-02), the <b>transition matrix</b> (T1-07) and <b>kernel and range</b> (T2-03). Learn both sets and you can take
either question."""),
      [("T1-07","Transition matrix, <i>B</i> &rarr; <i>B</i>&prime; (same bases twice)","Q6b","7","none"),
       ("T1-07 V","Transition matrix to the standard basis (Apr 23)","Q5c","7","none"),
       ("T1-07 V","Transition matrix to the standard basis (Jun 23)","Q5c","7","none"),
       ("T1-10","The rotation-operator proof","Q5c","7","none"),
       ("T2-02","Composition: reflect in <i>x</i>, rotate &pi;/2, contract 1/3","Q6a","6","none"),
       ("T2-02 V","Composition: reflect in <i>x</i>, rotate &pi;/2, dilate 3","Q6a","6","none"),
       ("T2-02 V","Composition: reflect in <i>x</i>, rotate &pi;/2, contract 1/2","Q6c","7","none"),
       ("T2-02 V","Composition: reflect in <i>y</i>, rotate &pi;/6, dilate 3/2","Q5a","6","none"),
       ("T2-03","Kernel and range of a 3&times;3, verify rank&ndash;nullity","Q6c","7","none"),
       ("T2-03 V","Define kernel/range; dimensions for a 3&times;4","Q5c","7","none"),
       ("T2-03 V","Define kernel/range; rank&ndash;nullity for a 2&times;2","Q6b","7","none"),
       ("T2-03 V","Rank&ndash;nullity for <i>T</i>(<i>x</i>,<i>y</i>) = (3<i>x</i>, <i>x</i>&minus;<i>y</i>, <i>y</i>)","Q6c / Q6b","7","none"),
       ("T2-04","Prove <i>T</i> is linear: the polynomial version","Q5b","7","none"),
       ("T2-04 V","Prove <i>T</i> is linear: (3<i>x</i>+<i>y</i>, 2<i>y</i>, <i>x</i>&minus;<i>y</i>)","Q5b","7","none"),
       ("T2-04 V","Prove <i>T</i> is linear: (2<i>x</i>, <i>x</i>+<i>y</i>)","Q5b","7","none"),
       ("T2-12","Is this set of four 2&times;2 matrices a basis of <i>M</i><sub>22</sub>?","Q5a","6","none"),
       ("T2-12 V","Do three vectors span <i>R</i><sup>3</sup>? Express a vector","Q5a","6","none"),
       ("T2-12 V","Is (1, &minus;2) a linear combination of (2,4), (3,6)?","Q5a","6","none"),
       ("T2-12 V","Define dependence; test three vectors","Q6a","6","none"),
       ("T2-12 V","Is (4, &minus;4, 6) a linear combination of three vectors?","Q6a","6","none")])

    # ================================================================ T1-07
    question(H, card="T1-07", tier=1, calc="none", marks=7, section="Q6b",
      appeared="Sep 23 Q6c &middot; Mar 24 Q6b &mdash; <b>identical bases and vector, two papers running</b>",
      title="Transition matrix (change of basis)",
      q=T("Consider the bases $B = {(1, 2), (3, -1)}$ and $B' = {(3, 1), (5, 2)}$ of $R^2$. Find the transition matrix from $B$ to $B'$. "
          "If $bf{u}$ is a vector such that $[bf{u}]_B = vec{2,1}$, find $[bf{u}]_{B'}$."),
      scheme=[(T("Write $P$ (the $B$ vectors as columns) and $Q$ (the $B'$ vectors as columns)"),1),(T("Find $Q^{-1}$"),2),
              (T("Transition matrix $Q^{-1}P$"),2),(T("$[bf{u}]_{B'} = (Q^{-1}P)[bf{u}]_B$"),1),("Verify that both give the same actual vector",1)],
      calcnote=NOCALC_MAT,
      need=T("""<ul><li><b>Coordinates.</b> $[bf{u}]_B = vec{2,1}$ means $bf{u} = 2 times (1,2) + 1 times (3,-1)$.</li>
<li><b>Why $Q^{-1}P$:</b> the actual vector is $P[bf{u}]_B$ and also $Q[bf{u}]_{B'}$. Setting them equal gives $[bf{u}]_{B'} = Q^{-1} P [bf{u}]_B$.</li>
<li>$mat{a,b;c,d}^{-1} = frac{1}{ad - bc} mat{d,-b;-c,a}$.</li></ul>"""),
      steps=[("Put each basis into a matrix, as columns.",1, D("P = mat{1,3;2,-1} &nbsp;(from B), &nbsp;&nbsp; Q = mat{3,5;1,2} &nbsp;(from B')")),
             ("Invert Q.",2, T("$det Q = 3 times 2 - 5 times 1 = 1$, so")+D("Q^{-1} = frac{1}{1} mat{2,-5;-1,3} = mat{2,-5;-1,3}")),
             ("Multiply $Q^{-1}P$. This is the transition matrix.",2,
              D("Q^{-1}P = mat{2,-5;-1,3} mat{1,3;2,-1} = mat{2 - 10, 6 + 5; -1 + 6, -3 - 3} = mat{-8,11;5,-6}")),
             ("Apply it to [u]_B.",1, D("[bf{u}]_{B'} = mat{-8,11;5,-6} vec{2,1} = vec{-16 + 11, 10 - 6} = vec{-5,4}")),
             ("Verify.",1, T("In $B$: $bf{u} = 2(1,2) + 1(3,-1) = (5, 3)$. In $B'$: $-5(3,1) + 4(5,2) = (-15 + 20, -5 + 8) = (5, 3)$. "
                             "<b>Same vector, so the answer is correct.</b>"))],
      answer=T("Transition matrix $= mat{-8,11;5,-6}$, &nbsp;&nbsp; $[bf{u}]_{B'} = vec{-5,4}$."),
      watch=[T("It is $Q^{-1}P$, not $P^{-1}Q$. Remember: <b>new-basis inverse, times old basis</b>."),
             "Always write the verification. It is a free mark and it catches arithmetic slips."])

    question(H, card="T1-07 V", tier=1, calc="none", marks=7, section="Q5c", variant=True, appeared="Apr 23 Q5c",
      title="Transition matrix to the standard basis (Apr 23)",
      q=T("Find the transition matrix $P$ from the basis $B = {(2,3), (1,2)}$ to the standard basis $B' = {(1,0), (0,1)}$ of $R^2$. "
          "Use this matrix to find the coordinate vector $bf{u}$ relative to $B'$, where $[bf{u}]_B = vec{1,2}$."),
      scheme=[(T("Explain that $Q = I$ for the standard basis, so the transition matrix is $P$ itself"),2),
              (T("$P = mat{2,1;3,2}$, the $B$ vectors as columns"),2),(T("$[bf{u}]_{B'} = P[bf{u}]_B$"),2),("Verify",1)],
      calcnote=NOCALC_MAT, steps=[
        ("The standard basis makes Q the identity.",2, T("$Q = I$, so $Q^{-1}P = P$. For the standard basis the transition matrix is just $P$.")),
        ("Write P.",2, D("P = mat{2,1;3,2}")),
        ("Apply it.",2, D("[bf{u}]_{B'} = mat{2,1;3,2} vec{1,2} = vec{2 + 2, 3 + 4} = vec{4,7}")),
        ("Verify.",1, T("$1 times (2,3) + 2 times (1,2) = (4, 7)$. Correct."))],
      answer=T("$P = mat{2,1;3,2}$, &nbsp; $[bf{u}]_{B'} = vec{4,7}$"))

    question(H, card="T1-07 V", tier=1, calc="none", marks=7, section="Q5c", variant=True, appeared="Jun 23 Q5c",
      title="Transition matrix to the standard basis (Jun 23)",
      q=T("Consider the bases $B = {(1,2), (3,-1)}$ and $B' = {(1,0), (0,1)}$ of $R^2$. Find the transition matrix from $B$ to $B'$. "
          "If $[bf{u}]_B = vec{3,4}$, find $[bf{u}]_{B'}$."),
      scheme=[(T("$Q = I$, so the transition matrix is $P$"),2),(T("$P = mat{1,3;2,-1}$"),2),(T("$P[bf{u}]_B$"),2),("Verify",1)],
      calcnote=NOCALC_MAT, steps=[
        ("Q = I.",2, T("The target is the standard basis, so the transition matrix is $P$.")),
        ("Write P.",2, D("P = mat{1,3;2,-1}")),
        ("Apply it.",2, D("[bf{u}]_{B'} = mat{1,3;2,-1} vec{3,4} = vec{3 + 12, 6 - 4} = vec{15,2}")),
        ("Verify.",1, T("$3(1,2) + 4(3,-1) = (15, 2)$. Correct."))],
      answer=T("$P = mat{1,3;2,-1}$, &nbsp; $[bf{u}]_{B'} = vec{15,2}$"))

    # ================================================================ T1-10
    question(H, card="T1-10", tier=1, calc="none", marks=7, section="Q5c",
      appeared="Apr 23 Q6b &middot; Mar 24 Q5c &mdash; <b>word for word</b>",
      title="The rotation-operator proof",
      q=T("Show that the linear operator $T: R^2 -> R^2$ defined by $T(bf{x}) = A bf{x}$ rotates a vector $bf{x}$ through an angle $theta$ about the origin if")+
        D("A = mat{cos theta, -sin theta; sin theta, cos theta}"),
      scheme=[(T("State that $T$ is linear, since it is matrix multiplication"),1),(T("Write $bf{x}$ in polar form"),1),
              (T("Compute $A bf{x}$"),2),("Apply the compound-angle formulae",2),("Conclude: length kept, angle increased by &theta;",1)],
      calcnote=T("<b>No calculus.</b> This is <b>trigonometry</b>: the two compound-angle formulae from Part A2. Learn it as a script; it is the same every time."),
      need=T("""<ul><li><b>Polar form:</b> any vector is $bf{x} = (r cos phi, r sin phi)$, where $r$ is its length and $phi$ its angle.</li>
<li>$cos(A+B) = cos A cos B - sin A sin B$; &nbsp; $sin(A+B) = sin A cos B + cos A sin B$.</li>
<li>A <b>rotation</b> keeps every length the same and adds the same angle to every vector.</li></ul>"""),
      steps=[("T is linear.",1, T("$T(bf{x}) = A bf{x}$ is matrix multiplication, and $A(bf{u} + bf{v}) = A bf{u} + A bf{v}$ and $A(k bf{u}) = k A bf{u}$. So $T$ is linear.")),
             ("Polar form.",1, D("bf{x} = vec{r cos phi, r sin phi}")),
             ("Multiply.",2, D("A bf{x} = mat{cos theta, -sin theta; sin theta, cos theta} vec{r cos phi, r sin phi} = vec{r(cos theta cos phi - sin theta sin phi), r(sin theta cos phi + cos theta sin phi)}")),
             ("Recognise the compound-angle formulae.",2, D("A bf{x} = vec{r cos(theta + phi), r sin(theta + phi)}")),
             ("Conclude.",1, T("The image has the <b>same length $r$</b>, and its angle is $theta + phi$, which is <b>the old angle plus $theta$</b>. "
                               "So $T$ rotates every vector through $theta$ about the origin. $qed$"))],
      answer=T("$A bf{x} = (r cos(theta + phi), r sin(theta + phi))$: the length is unchanged and the angle increases by $theta$, so it is a rotation through $theta$."),
      watch=["Do <b>not</b> prove it with one specific vector such as (1, 0). Use the general polar form.",
             "You must mention <b>both</b> that the length is kept and that the angle shifts by &theta;."])

    # ================================================================ T2-02
    def comp(card, variant, marks, section, appeared, title, qtext, mats, product, M, pt, img, track, extra_scheme=None):
        sch = [("Reflection matrix",1),("Rotation matrix",1),("Dilation / contraction matrix",1),
               ("Multiply in the correct order, right to left",2),("Image of the point",1)]
        st = mats + [("Multiply, right to left: last transformation on the left.",2, product),
                     ("Apply M to the point.",1, img)]
        if marks == 7:
            sch.append(("Check by tracking the point by hand",1))
            st.append(("Check by tracking the point by hand.",1, track))
        question(H, card=card, tier=2, calc="none", marks=marks, section=section, appeared=appeared, variant=variant,
          title=title, q=qtext, scheme=sch, calcnote=T("No calculus. Three 2&times;2 matrices and one multiplication."),
          need=None if variant else T("""<ul><li>Reflection in the <b>$x$-axis</b>: $mat{1,0;0,-1}$ (flips $y$). In the <b>$y$-axis</b>: $mat{-1,0;0,1}$ (flips $x$).</li>
<li>Rotation through $theta$: $mat{cos theta, -sin theta; sin theta, cos theta}$. For $frac{pi}{2}$: $mat{0,-1;1,0}$.</li>
<li>Dilation or contraction by $k$: multiply by $k$ (the matrix $kI$).</li>
<li><b>Order:</b> &ldquo;do $S$ first, then $T$&rdquo; is the matrix $TS$. The first transformation goes on the <b>right</b>.</li></ul>"""),
          steps=st, answer=T(f"$M = {M}$, &nbsp; image $= {pt}$"),
          watch=None if variant else ["Building the product left to right gives a different matrix, and loses those marks.",
                 T("$x$-axis reflection is $diag(1, -1)$, not $diag(-1, 1)$."),
                 "Always track the point by hand as a check (see the box below). It takes twenty seconds."])

    comp("T2-02", False, 6, "Q6a", "Mar 24 Q6a &middot; <span class='muted'>(composition in all four papers; the numbers change every time)</span>",
         "Composition of transformations: reflect, rotate, contract",
         T("Determine the matrix that describes a reflection in the $x$-axis, followed by a rotation through $frac{pi}{2}$, followed by a "
           "contraction of factor $frac{1}{3}$. Find the image of the point $vec{4,1}$ under this sequence of mappings."),
         [("Reflection in the x-axis.",1, D("R_f = mat{1,0;0,-1}")),("Rotation through π/2.",1, D("R = mat{cos frac{pi}{2}, -sin frac{pi}{2}; sin frac{pi}{2}, cos frac{pi}{2}} = mat{0,-1;1,0}")),
          ("Contraction by 1/3.",1, D("C = frac{1}{3} I"))],
         D("M = C R R_f = frac{1}{3} mat{0,-1;1,0} mat{1,0;0,-1} = frac{1}{3} mat{0,1;1,0}"),
         "frac{1}{3} mat{0,1;1,0}", "vec{1/3, 4/3}",
         D("M vec{4,1} = frac{1}{3} vec{1,4} = vec{1/3, 4/3}"),
         T("$(4,1) -> (4,-1) -> (1,4) -> (frac{1}{3}, frac{4}{3})$."))
    # add the by-hand check as a note for the 6-mark primary
    H.append('<div class="note" style="margin-top:8px">'+T("<b>By-hand check:</b> $(4,1)$ reflected in the $x$-axis gives $(4,-1)$. Rotating by $frac{pi}{2}$ sends $(x,y)$ to $(-y,x)$, giving $(1,4)$. Contracting by $frac{1}{3}$ gives $(frac{1}{3}, frac{4}{3})$. This matches the matrix answer.")+'</div>')

    comp("T2-02 V", True, 6, "Q6a", "Sep 23 Q6a", "Composition: reflect in <i>x</i>, rotate &pi;/2, dilate 3",
         T("Determine the matrix that defines a reflection in the $x$-axis followed by a rotation through $frac{pi}{2}$ and then a dilation of factor 3. Find the image of $vec{2,1}$."),
         [("Reflection.",1, D("mat{1,0;0,-1}")),("Rotation by π/2.",1, D("mat{0,-1;1,0}")),("Dilation by 3.",1, D("3I"))],
         D("M = 3 mat{0,-1;1,0} mat{1,0;0,-1} = 3 mat{0,1;1,0} = mat{0,3;3,0}"),
         "mat{0,3;3,0}", "vec{3,6}", D("M vec{2,1} = vec{3,6}"), "")

    comp("T2-02 V", True, 7, "Q6c", "Jun 23 Q6c", "Composition: reflect in <i>x</i>, rotate &pi;/2, contract 1/2",
         T("Determine the matrix that describes a reflection in the $x$-axis, followed by a rotation through $frac{pi}{2}$, followed by contraction of factor $frac{1}{2}$. Find the image of $vec{4,-1}$."),
         [("Reflection.",1, D("mat{1,0;0,-1}")),("Rotation by π/2.",1, D("mat{0,-1;1,0}")),("Contraction by 1/2.",1, D("frac{1}{2}I"))],
         D("M = frac{1}{2} mat{0,1;1,0}"), "frac{1}{2} mat{0,1;1,0}", "vec{-1/2, 2}",
         D("M vec{4,-1} = frac{1}{2} vec{-1,4} = vec{-1/2, 2}"),
         T("$(4,-1) -> (4,1) -> (-1,4) -> (-frac{1}{2}, 2)$. This matches."))

    comp("T2-02 V", True, 6, "Q5a", "Apr 23 Q5a", "Composition: reflect in <i>y</i>, rotate &pi;/6, dilate 3/2",
         T("Determine the matrix that defines a reflection in the $y$-axis followed by rotation through $frac{pi}{6}$ and then dilation of factor $frac{3}{2}$. Find the image of $vec{2,1}$."),
         [("Reflection in the y-axis.",1, D("mat{-1,0;0,1}")),("Rotation by π/6, using cos = √3/2 and sin = 1/2.",1, D("mat{sqrt{3}/2, -1/2; 1/2, sqrt{3}/2}")),("Dilation by 3/2.",1, D("frac{3}{2}I"))],
         D("M = frac{3}{2} mat{sqrt{3}/2, -1/2; 1/2, sqrt{3}/2} mat{-1,0;0,1} = frac{3}{2} mat{-sqrt{3}/2, -1/2; -1/2, sqrt{3}/2} = mat{-3sqrt{3}/4, -3/4; -3/4, 3sqrt{3}/4}"),
         "mat{-3sqrt{3}/4, -3/4; -3/4, 3sqrt{3}/4}", "vec{-frac{3sqrt{3}}{2} - frac{3}{4}, -frac{3}{2} + frac{3sqrt{3}}{4}}",
         D("M vec{2,1} = vec{-frac{3sqrt{3}}{2} - frac{3}{4}, -frac{3}{2} + frac{3sqrt{3}}{4}} approx vec{-3.348, -0.201}"), "")

    # ================================================================ T2-03
    RREF_NOTE = T("No calculus. One row reduction (Part B5), then read the answers off it.")
    question(H, card="T2-03", tier=2, calc="none", marks=7, section="Q6c",
      appeared="Mar 24 Q6c &middot; <span class='muted'>(kernel/range in all four papers, a new matrix each time)</span>",
      title="Kernel and range, then verify rank&ndash;nullity",
      q=T("Determine the kernel and range of the transformation defined by the matrix $A = mat{1,2,3;0,-1,1;1,1,4}$. Hence verify the rank&ndash;nullity theorem."),
      scheme=[("Row-reduce <i>A</i>",2),(T("Kernel: solve $A bf{x} = bf{0}$; basis and nullity"),2),
              ("Range: pivot columns of the <b>original</b> <i>A</i>; basis and rank",2),(T("Verify rank + nullity $= 3$"),1)],
      calcnote=RREF_NOTE,
      need=T("""<ul><li><b>Kernel</b> (null space) $=$ all $bf{x}$ with $A bf{x} = bf{0}$. Its dimension is the <b>nullity</b>.</li>
<li><b>Range</b> (column space) $=$ all outputs $A bf{x}$. Its dimension is the <b>rank</b>, the number of pivots.</li>
<li><b>Rank&ndash;nullity theorem:</b> rank + nullity $=$ number of <b>columns</b>.</li></ul>"""),
      steps=[("Row-reduce.",2, T("$R_3 - R_1$ gives $(0, -1, 1)$, the same as $R_2$, so $R_3 - R_2$ gives a zero row. Then tidy up:")+
              D("mat{1,2,3;0,-1,1;1,1,4} -> mat{1,2,3;0,-1,1;0,0,0} -> mat{1,0,5;0,1,-1;0,0,0}")),
             ("Kernel.",2, T("The reduced rows say $x + 5z = 0$ and $y - z = 0$. $z$ is free. Put $z = 1$: $x = -5$, $y = 1$.")+
              D("ker = span{vec{-5,1,1}}, &nbsp;&nbsp; nullity = 1")),
             ("Range: pivot columns 1 and 2 of the original A.",2, D("range = span{vec{1,0,1}, vec{2,-1,1}}, &nbsp;&nbsp; rank = 2")),
             ("Verify.",1, T("rank + nullity $= 2 + 1 = 3 =$ number of columns. <b>Verified.</b> Check: $A(-5,1,1) = (-5+2+3, -1+1, -5+1+4) = (0,0,0)$."))],
      answer=T("Kernel $= span{(-5,1,1)}$, nullity 1; &nbsp; range $= span{(1,0,1), (2,-1,1)}$, rank 2; &nbsp; $2 + 1 = 3$."),
      watch=["Take the range basis from the <b>original</b> matrix, not the reduced one.",
             "Rank + nullity equals the number of <b>columns</b>, not rows."])

    question(H, card="T2-03 V", tier=2, calc="none", marks=7, section="Q5c", variant=True, appeared="Sep 23 Q5c",
      title="Define kernel and range; their dimensions for a 3&times;4 matrix",
      q=T("Define kernel and range of a linear transformation, and use them to find the dimensions of the kernel and range of the transformation defined by $mat{1,-2,3,5;1,-1,8,7;2,-4,6,10}$."),
      scheme=[("Definitions of kernel and range",2),("Row reduction",2),("Dimensions, with bases",2),("Check rank + nullity = 4",1)],
      calcnote=RREF_NOTE,
      steps=[("Definitions.",2, T("For $T: V -> W$: the <b>kernel</b> is ${bf{v} : T(bf{v}) = bf{0}}$ and the <b>range</b> is ${T(bf{v}) : bf{v} in V}$.".replace(" in V"," &isin; V"))),
             ("Row-reduce.",2, T("$R_2 - R_1 = (0,1,5,2)$; $R_3 - 2R_1 = (0,0,0,0)$. Then $R_1 + 2R_2$:")+D("-> mat{1,0,13,9;0,1,5,2;0,0,0,0}")),
             ("Read off the dimensions.",2, T("Two pivots, so <b>rank $=$ 2</b>; range basis $(1,1,2)$, $(-2,-1,-4)$. "
                "The free variables $x_3, x_4$ give <b>nullity $=$ 2</b>; kernel basis $(-13,-5,1,0)$, $(-9,-2,0,1)$.")),
             ("Check.",1, T("$2 + 2 = 4 =$ number of columns."))],
      answer=T("dim(range) $=$ 2, dim(kernel) $=$ 2."))

    question(H, card="T2-03 V", tier=2, calc="none", marks=7, section="Q6b", variant=True, appeared="Jun 23 Q6b",
      title="Define kernel and range; rank&ndash;nullity for a 2&times;2",
      q=T("Define kernel and range of a linear transformation. Verify the rank&ndash;nullity theorem for the matrix $mat{1,2;3,0}$."),
      scheme=[("Definitions",2),(T("$det = -6 != 0$, so rank $= 2$"),2),(T("Kernel $= {bf{0}}$, nullity $= 0$"),2),(T("$2 + 0 = 2$"),1)],
      calcnote=T("No calculus. One 2&times;2 determinant."),
      steps=[("Definitions.",2, T("Kernel $= {bf{x} : A bf{x} = bf{0}}$; range $= {A bf{x}}$, the span of the columns.")),
             ("Rank.",2, T("$det = 1 times 0 - 2 times 3 = -6 != 0$. Both columns are independent, so <b>rank $=$ 2</b> and the range is all of $R^2$.")),
             ("Kernel.",2, T("An invertible matrix only sends $bf{0}$ to $bf{0}$, so kernel $= {bf{0}}$ and <b>nullity $=$ 0</b>.")),
             ("Verify.",1, T("$2 + 0 = 2 =$ number of columns."))],
      answer=T("rank 2, nullity 0, and $2 + 0 = 2$. Verified."))

    question(H, card="T2-03 V", tier=2, calc="none", marks=7, section="Q6c / Q6b", variant=True,
      appeared="Apr 23 Q6c &middot; Sep 23 Q6b (&ldquo;State the rank&ndash;nullity theorem and verify it for&hellip;&rdquo;)",
      title="Rank&ndash;nullity for <i>T</i>(<i>x</i>,<i>y</i>) = (3<i>x</i>, <i>x</i>&minus;<i>y</i>, <i>y</i>)",
      q=T("Find the range and kernel of $T: R^2 -> R^3$, $T(x, y) = (3x, x - y, y)$, and hence verify the rank&ndash;nullity theorem."),
      scheme=[("State the theorem",1),(T("Write the matrix of $T$"),1),(T("Kernel $= {bf{0}}$"),2),("Range: two independent columns, rank 2",2),("Verify",1)],
      calcnote=T("No calculus. Write the matrix first; after that it is the same work as any kernel/range question."),
      steps=[("Theorem.",1, T("For $T: V -> W$: $dim(range) + dim(ker) = dim V$.")),
             ("Matrix of T.",1, D("A = mat{3,0;1,-1;0,1}")),
             ("Kernel.",2, T("$3x = 0$, $x - y = 0$, $y = 0$ force $x = y = 0$. Kernel $= {bf{0}}$, nullity 0.")),
             ("Range.",2, T("Spanned by the columns $(3,1,0)$ and $(0,-1,1)$, which are not multiples of each other: <b>rank 2</b>.")),
             ("Verify.",1, T("$2 + 0 = 2 = dim R^2$."))],
      answer=T("kernel $= {bf{0}}$; range $= span{(3,1,0), (0,-1,1)}$; $2 + 0 = 2$."))

    # ================================================================ T2-04
    LIN_NEED = T("""<ul><li>$T$ is <b>linear</b> if and only if: <b>(a)</b> $T(bf{u} + bf{v}) = T(bf{u}) + T(bf{v})$, and <b>(b)</b> $T(k bf{u}) = k T(bf{u})$.</li>
<li>Use <b>general</b> vectors with subscripts. Checking with specific numbers proves nothing.</li>
<li>Quick test: a linear map always sends $bf{0}$ to $bf{0}$.</li></ul>""")
    LIN_CALC = T("No calculus. Just expanding brackets.")
    question(H, card="T2-04", tier=2, calc="none", marks=7, section="Q5b",
      appeared="Mar 24 Q5b &middot; <span class='muted'>(always Q5b, in all four papers)</span>",
      title="Prove a transformation is linear: the polynomial version",
      q=T("Show that the transformation $T: P_2 -> P_2$ defined by $T(ax^2 + bx + c) = (a+b)x^2 + c$ is linear. Find the image of $5x^2 + 6x + 1$."),
      scheme=[("Take two general polynomials and a scalar",1),("Prove additivity",2),("Prove homogeneity",2),("Conclude",1),("Find the image",1)],
      calcnote=LIN_CALC, need=LIN_NEED,
      steps=[("Set up.",1, T("Let $p = a_1 x^2 + b_1 x + c_1$, $q = a_2 x^2 + b_2 x + c_2$, and let $k$ be a scalar.")),
             ("Additivity.",2, T("$p + q$ has coefficients $a_1 + a_2$, $b_1 + b_2$, $c_1 + c_2$, so")+
              D("T(p + q) = (a_1 + a_2 + b_1 + b_2)x^2 + (c_1 + c_2) = [(a_1 + b_1)x^2 + c_1] + [(a_2 + b_2)x^2 + c_2] = T(p) + T(q)")),
             ("Homogeneity.",2, D("T(kp) = (k a_1 + k b_1)x^2 + k c_1 = k[(a_1 + b_1)x^2 + c_1] = k T(p)")),
             ("Conclude.",1, T("Both conditions hold, so <b>$T$ is linear</b>.")),
             ("Image.",1, T("$a = 5$, $b = 6$, $c = 1$: $T(5x^2 + 6x + 1) = (5 + 6)x^2 + 1 = 11x^2 + 1$."))],
      answer=T("$T$ is linear; &nbsp; $T(5x^2 + 6x + 1) = 11x^2 + 1$."),
      watch=["Prove <b>both</b> conditions. Each is worth 2 marks.","Write the final line: &ldquo;Since both conditions hold, <i>T</i> is linear.&rdquo;"])

    question(H, card="T2-04 V", tier=2, calc="none", marks=7, section="Q5b", variant=True,
      appeared="Apr 23 Q5b &middot; Sep 23 Q5b &mdash; <b>identical</b>",
      title="Prove linear: <i>T</i>(<i>x</i>,<i>y</i>) = (3<i>x</i>+<i>y</i>, 2<i>y</i>, <i>x</i>&minus;<i>y</i>)",
      q=T("Prove that $T: R^2 -> R^3$ given by $T(x, y) = (3x + y, 2y, x - y)$ is linear. Find the images of $(1, 2)$ and $(2, -5)$."),
      scheme=[("General vectors",1),("Additivity",2),("Homogeneity",2),("Conclude",1),("Both images",1)],
      calcnote=LIN_CALC,
      steps=[("Set up.",1, T("$bf{u} = (x_1, y_1)$, $bf{v} = (x_2, y_2)$, scalar $k$.")),
             ("Additivity.",2, D("T(bf{u} + bf{v}) = (3(x_1+x_2) + (y_1+y_2), 2(y_1+y_2), (x_1+x_2) - (y_1+y_2)) = T(bf{u}) + T(bf{v})")),
             ("Homogeneity.",2, D("T(k bf{u}) = (3k x_1 + k y_1, 2k y_1, k x_1 - k y_1) = k(3x_1 + y_1, 2y_1, x_1 - y_1) = k T(bf{u})")),
             ("Conclude.",1, T("Both hold, so $T$ is linear.")),
             ("Images.",1, T("$T(1, 2) = (3 + 2, 4, 1 - 2) = (5, 4, -1)$; &nbsp; $T(2, -5) = (6 - 5, -10, 2 + 5) = (1, -10, 7)$."))],
      answer=T("Linear; $T(1,2) = (5, 4, -1)$, $T(2,-5) = (1, -10, 7)$."),
      watch=[T("$2 - (-5) = 7$, not $-3$.")])

    question(H, card="T2-04 V", tier=2, calc="none", marks=7, section="Q5b", variant=True, appeared="Jun 23 Q5b",
      title="Prove linear: <i>T</i>(<i>x</i>,<i>y</i>) = (2<i>x</i>, <i>x</i>+<i>y</i>)",
      q=T("Prove that $T: R^2 -> R^2$ given by $T(x, y) = (2x, x + y)$ is linear. Find the images of $(1, 2)$ and $(-1, -4)$."),
      scheme=[("General vectors",1),("Additivity",2),("Homogeneity",2),("Conclude",1),("Both images",1)],
      calcnote=LIN_CALC,
      steps=[("Set up.",1, T("$bf{u} = (x_1, y_1)$, $bf{v} = (x_2, y_2)$, scalar $k$.")),
             ("Additivity.",2, D("T(bf{u}+bf{v}) = (2x_1 + 2x_2, x_1 + x_2 + y_1 + y_2) = (2x_1, x_1+y_1) + (2x_2, x_2+y_2)")),
             ("Homogeneity.",2, D("T(k bf{u}) = (2k x_1, k x_1 + k y_1) = k(2x_1, x_1 + y_1)")),
             ("Conclude.",1, T("$T$ is linear.")),
             ("Images.",1, T("$T(1,2) = (2, 3)$; &nbsp; $T(-1,-4) = (-2, -5)$."))],
      answer=T("Linear; $T(1,2) = (2,3)$, $T(-1,-4) = (-2,-5)$."))

    # ================================================================ T2-12
    question(H, card="T2-12", tier=2, calc="none", marks=6, section="Q5a",
      appeared="Mar 24 Q5a &middot; <span class='muted'>(span/basis/independence in all four papers)</span>",
      title="Is this set of four matrices a basis of <i>M</i><sub>22</sub>?",
      q=T("Determine whether the set $mat{1,2;0,1}, mat{3,4;1,1}, mat{1,2;1,1}, mat{0,2;1,2}$ is a basis of the vector space $M_{22}$ of all 2&times;2 matrices."),
      scheme=[(T("Flatten each matrix into a vector in $R^4$"),1),("Set up the 4&times;4 determinant",1),("Row-reduce or expand",2),
              (T("$det = 0$"),1),("Conclusion: dependent, so <b>not</b> a basis",1)],
      calcnote=T("No calculus. A 2&times;2 matrix has 4 entries, so it behaves exactly like a vector with 4 numbers in it."),
      need=T("""<ul><li>$dim M_{22} = 4$, so four <b>independent</b> matrices form a basis, and four <b>dependent</b> ones do not.</li>
<li>Four vectors in $R^4$ are independent exactly when their determinant is $!= 0$.</li></ul>"""),
      steps=[("Flatten, reading across the rows.",1, T("$A_1 -> (1,2,0,1)$, $A_2 -> (3,4,1,1)$, $A_3 -> (1,2,1,1)$, $A_4 -> (0,2,1,2)$.")),
             ("Set up.",1, D("det mat{1,2,0,1;3,4,1,1;1,2,1,1;0,2,1,2}")),
             ("Row-reduce, which does not change the determinant.",2, T("$R_2 - 3R_1 = (0,-2,1,-2)$, $R_3 - R_1 = (0,0,1,0)$. Expanding down column 1 leaves")+
              D("det mat{-2,1,-2;0,1,0;2,1,2} = 1 times det mat{-2,-2;2,2} = (-2)(2) - (-2)(2) = 0")),
             ("So det = 0.",1, T("The four matrices are <b>linearly dependent</b>. In fact $-A_1 + A_2 - 2A_3 + A_4 = 0$ (check it entry by entry).")),
             ("Conclude.",1, T("<b>They do NOT form a basis of $M_{22}$.</b>"))],
      answer=T("$det = 0$, so the set is dependent ($-A_1 + A_2 - 2A_3 + A_4 = 0$). It is <b>not</b> a basis of $M_{22}$."),
      watch=["Do not be thrown by a &ldquo;no&rdquo;. The determinant really is 0, and the explicit relation proves it."])

    question(H, card="T2-12 V", tier=2, calc="none", marks=6, section="Q5a", variant=True, appeared="Sep 23 Q5a",
      title="Do three vectors span <i>R</i><sup>3</sup>? Express (1, 3, &minus;2)",
      q=T("Show that $(1,2,3)$, $(-1,-1,0)$, $(2,5,4)$ span $R^3$. Express $(1,3,-2)$ in terms of them."),
      scheme=[(T("$det != 0$ (it is $-5$)"),2),(T("Conclude that they span $R^3$"),1),("Solve for the coefficients",2),("State the combination",1)],
      calcnote=T("No calculus. One 3&times;3 determinant and one 3&times;3 system."),
      steps=[("Determinant, with the vectors as columns.",2, D("det mat{1,-1,2;2,-1,5;3,0,4} = 1(-4-0) - (-1)(8-15) + 2(0+3) = -4 - 7 + 6 = -5")),
             ("Conclude.",1, T("$-5 != 0$, so the vectors are independent. Three independent vectors in $R^3$ <b>span $R^3$</b>.")),
             ("Solve $c_1(1,2,3) + c_2(-1,-1,0) + c_3(2,5,4) = (1,3,-2)$.",2,
              T("Equation 2 minus equation 1: $c_1 + 3c_3 = 2$. Equation 3: $3c_1 + 4c_3 = -2$. Solving: $c_3 = frac{8}{5}$, $c_1 = -frac{14}{5}$, then $c_2 = -frac{3}{5}$.")),
             ("State it.",1, D("(1,3,-2) = -frac{14}{5}(1,2,3) - frac{3}{5}(-1,-1,0) + frac{8}{5}(2,5,4)"))],
      answer=T("They span $R^3$ ($det = -5$); &nbsp; $(1,3,-2) = -frac{14}{5}bf{v}_1 - frac{3}{5}bf{v}_2 + frac{8}{5}bf{v}_3$."))

    question(H, card="T2-12 V", tier=2, calc="none", marks=6, section="Q5a", variant=True, appeared="Jun 23 Q5a",
      title="Is (1, &minus;2) a linear combination of (2, 4) and (3, 6)?",
      q=T("Determine whether the vector $(1, -2)$ is a linear combination of the vectors $(2, 4)$ and $(3, 6)$."),
      scheme=[(T("Set up $c_1(2,4) + c_2(3,6) = (1,-2)$"),2),("Write the two equations",1),("Find the contradiction",2),("Conclude",1)],
      calcnote=T("No calculus. Two equations in two unknowns."),
      steps=[("Set up.",2, D("c_1 (2,4) + c_2 (3,6) = (1,-2)")),
             ("Equations.",1, D("2c_1 + 3c_2 = 1, &nbsp;&nbsp; 4c_1 + 6c_2 = -2")),
             ("Contradiction.",2, T("The left side of the second equation is exactly twice the first, so it would need $-2 = 2 times 1 = 2$. That is impossible.")),
             ("Conclude.",1, T("<b>No.</b> $(1,-2)$ is not a linear combination. Geometrically, $(2,4)$ and $(3,6)$ lie on the same line, and $(1,-2)$ is not on it."))],
      answer="<b>No</b>, (1, &minus;2) is not a linear combination of (2, 4) and (3, 6).")

    question(H, card="T2-12 V", tier=2, calc="none", marks=6, section="Q6a", variant=True, appeared="Jun 23 Q6a",
      title="Define dependence and independence; test three vectors",
      q=T("Define linear dependence and independence of vectors. Check the linear independence of $(1,0,1)$, $(2,1,3)$, $(-1,3,2)$."),
      scheme=[("Both definitions",2),(T("$det = 0$"),2),("Conclusion, with an explicit relation",2)],
      calcnote=T("No calculus. One 3&times;3 determinant."),
      steps=[("Definitions.",2, T("Vectors are <b>linearly independent</b> if $c_1 bf{v}_1 + ... + c_k bf{v}_k = bf{0}$ forces every $c_i = 0$. "
                                  "Otherwise, if some non-zero combination gives $bf{0}$, they are <b>dependent</b>.")),
             ("Determinant.",2, D("det mat{1,0,1;2,1,3;-1,3,2} = 1(2-9) - 0 + 1(6+1) = -7 + 7 = 0")),
             ("Conclude.",2, T("$det = 0$, so they are <b>linearly dependent</b>. Indeed $7(1,0,1) - 3(2,1,3) + (-1,3,2) = (0,0,0)$."))],
      answer=T("Linearly <b>dependent</b>: $7bf{v}_1 - 3bf{v}_2 + bf{v}_3 = bf{0}$."))

    question(H, card="T2-12 V", tier=2, calc="none", marks=6, section="Q6a", variant=True, appeared="Apr 23 Q6a",
      title="Is (4, &minus;4, 6) a linear combination of three vectors?",
      q=T("Verify that the vector $(4, -4, 6)$ is a linear combination of $(1, 2, -3)$, $(2, -4, 6)$ and $(-1, 2, -3)$."),
      scheme=[("Set up the equation",1),("Write the three equations",1),("Notice two equations are the same, and reduce",2),("Find one solution",1),("Verify",1)],
      calcnote=T("No calculus. A small linear system."),
      steps=[("Set up.",1, D("c_1 (1,2,-3) + c_2 (2,-4,6) + c_3 (-1,2,-3) = (4,-4,6)")),
             ("Equations.",1, D("c_1 + 2c_2 - c_3 = 4, &nbsp; 2c_1 - 4c_2 + 2c_3 = -4, &nbsp; -3c_1 + 6c_2 - 3c_3 = 6")),
             ("Reduce.",2, T("Equations 2 and 3 both simplify to $c_1 - 2c_2 + c_3 = -2$, so they are the same equation. Adding it to equation 1 gives $2c_1 = 2$, so $c_1 = 1$, and then $c_3 = 2c_2 - 3$. "
                             "There are <b>infinitely many</b> solutions.")),
             ("Pick the simplest: $c_2 = 0$.",1, T("Then $c_3 = -3$, and $c_1 = 1$.")),
             ("Verify.",1, T("$(1,2,-3) - 3(-1,2,-3) = (1+3, 2-6, -3+9) = (4, -4, 6)$. Correct."))],
      answer=T("<b>Yes.</b> For example $(4,-4,6) = (1,2,-3) - 3(-1,2,-3)$; there are infinitely many ways, because the three vectors are dependent."))

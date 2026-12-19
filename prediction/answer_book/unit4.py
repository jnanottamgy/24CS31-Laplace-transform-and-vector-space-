from core import T, D, m, question, unit_banner

NC = T("No calculus. Matrix multiplication, dot products and solving a small linear system (Part B).")
GS_NEED = T("""<ul><li><b>Gram&ndash;Schmidt:</b> $bf{v}_1 = bf{x}_1$; &nbsp; $bf{v}_2 = bf{x}_2 - frac{bf{x}_2 cdot bf{v}_1}{bf{v}_1 cdot bf{v}_1} bf{v}_1$; &nbsp;
$bf{v}_3 = bf{x}_3 - frac{bf{x}_3 cdot bf{v}_1}{bf{v}_1 cdot bf{v}_1} bf{v}_1 - frac{bf{x}_3 cdot bf{v}_2}{bf{v}_2 cdot bf{v}_2} bf{v}_2$.
In words: subtract from each new vector its shadow on the earlier ones.</li>
<li><b>Q</b> = the $bf{v}$&rsquo;s divided by their lengths. &nbsp; <b>R</b> = $Q^T A$, which always comes out upper-triangular.</li>
<li>You may multiply a $bf{v}$ by any number (e.g. clear fractions) before normalising; its direction does not change.</li></ul>""")

def build(H):
    unit_banner(H, "u4", "IV", "Orthogonal Projections",
      "Answer <b>Q7 or Q8</b> &middot; Q7 is a(6) + b(7) + c(7); &nbsp; Q8 is a(10) + b(10)",
      T("""<b class="k">No calculus anywhere in this unit.</b> It is row reduction (Part B5) and dot products (Part B6).<br>
<b class="k">Which question to answer:</b> <b>Q8</b> has been QR plus least-squares, two 10-mark computations.
<b>Q7</b> holds the four-subspaces question (T1-03), which is in Q7 in every paper, plus the complete solution
(T2-07) and the projection (T3-04). If long arithmetic worries you, <b>Q7&rsquo;s three shorter parts are more forgiving</b>."""),
      [("T1-02","Least-squares solution (same <i>A</i> and <b>b</b> twice)","Q8b","10","none"),
       ("T1-02 V","Least-squares with a 6&times;4 matrix (infinitely many solutions)","Q7b","10","none"),
       ("T1-02 V","Least-squares with a 3&times;2 matrix","Q8b","10","none"),
       ("T1-03","The four fundamental subspaces (same matrix 3 times)","Q7c / Q7a","7","none"),
       ("T1-03 V","Null space and column space of a 3&times;4","Q7b","10","none"),
       ("T2-01","QR factorization (Mar 24)","Q8a","10","none"),
       ("T2-01 V","QR factorization (Apr 23)","Q8b","10","none"),
       ("T2-01 V","QR factorization (Jun 23)","Q8a","10","none"),
       ("T2-01 V","QR factorization (Sep 23)","Q7a","10","none"),
       ("T2-07","Complete solution of <i>A</i><b>x</b> = <b>b</b>","Q7a","6","none"),
       ("T2-07 V","Complete solution, <i>A</i> and <i>B</i> given as matrices","Q8a","10","none"),
       ("T2-07 V","Complete solution &ldquo;by choosing an appropriate <i>B</i>&rdquo;","Q7b","10","none"),
       ("T3-03","Gram&ndash;Schmidt orthonormal basis","Q8a","10","none"),
       ("T3-04","Orthogonal projection of <b>y</b> onto <b>u</b>","Q7b","7","none")])

    # ================================================================ T1-02
    question(H, card="T1-02", tier=1, calc="none", marks=10, section="Q8b",
      appeared="Jun 23 Q8b &middot; Mar 24 Q8b &mdash; <b>identical A and b</b> &middot; <span class='muted'>(least-squares in all four papers)</span>",
      title="Least-squares solution of <i>A</i><b>x</b> = <b>b</b>",
      q=T("Find the least-squares solution of $A X = bf{b}$ for $A = mat{1,3,5;1,1,0;1,1,2;1,3,3}$ and $bf{b} = vec{3,5,7,-3}$."),
      scheme=[(T("State the normal equations $A^T A hat{x} = A^T bf{b}$"),1),(T("Compute $A^T A$"),3),(T("Compute $A^T bf{b}$"),2),
              ("Solve the 3&times;3 system",3),(T("Final answer $hat{x}$"),1)],
      calcnote=NC,
      need=T("""<ul><li><b>Why least squares:</b> 4 equations and 3 unknowns, so there is usually <b>no exact solution</b>. We find the
$hat{x}$ that makes $A hat{x}$ as close as possible to $bf{b}$.</li>
<li><b>The normal equations</b> $A^T A hat{x} = A^T bf{b}$ give it. They come from requiring the error $bf{b} - A hat{x}$ to be perpendicular to every column of $A$.</li>
<li>Each entry of $A^T A$ is a <b>column of A dotted with a column of A</b>; each entry of $A^T bf{b}$ is a <b>column of A dotted with b</b>.</li></ul>"""),
      steps=[("Normal equations.",1, D("A^T A hat{x} = A^T bf{b}")),
             ("Compute $A^T A$. Columns: $bf{c}_1 = (1,1,1,1)$, $bf{c}_2 = (3,1,1,3)$, $bf{c}_3 = (5,0,2,3)$.",3,
              T("$bf{c}_1 cdot bf{c}_1 = 4$, $bf{c}_1 cdot bf{c}_2 = 8$, $bf{c}_1 cdot bf{c}_3 = 10$, $bf{c}_2 cdot bf{c}_2 = 20$, $bf{c}_2 cdot bf{c}_3 = 26$, $bf{c}_3 cdot bf{c}_3 = 38$:")+
              D("A^T A = mat{4,8,10;8,20,26;10,26,38}")+T("It comes out symmetric, which is a free check on the arithmetic.")),
             ("Compute $A^T bf{b}$.",2, T("$bf{c}_1 cdot bf{b} = 3+5+7-3 = 12$; &nbsp; $bf{c}_2 cdot bf{b} = 9+5+7-9 = 12$; &nbsp; $bf{c}_3 cdot bf{b} = 15+0+14-9 = 20$.")+D("A^T bf{b} = vec{12,12,20}")),
             ("Solve.",3, T("Equation 2 minus 2 &times; equation 1: $4y + 6z = -12$, i.e. $2y + 3z = -6$. &nbsp; Equation 3 minus 2.5 &times; equation 1: $6y + 13z = -10$.<br>"
                            "Subtracting 3 &times; the first of these: $4z = 8$, so $z = 2$. Then $y = -6$, and $4x - 48 + 20 = 12$ gives $x = 10$.")),
             ("Answer, with the check.",1, D("hat{x} = vec{10,-6,2}")+
              T("<b>Check:</b> the error $bf{b} - A hat{x} = (1, 1, -1, -1)$ is perpendicular to every column: $bf{c}_1$: $1+1-1-1 = 0$; $bf{c}_2$: $3+1-1-3 = 0$; $bf{c}_3$: $5+0-2-3 = 0$. Correct."))],
      answer=D("hat{x} = vec{10,-6,2}"),
      watch=[T("Do not try to solve $A bf{x} = bf{b}$ directly. It has no solution, and you will get a contradiction."),
             T("If $A^T A$ is not symmetric, there is an arithmetic slip. Fix it before going on."),
             "Write the perpendicularity check. It proves the answer and usually earns a mark."])

    question(H, card="T1-02 V", tier=1, calc="none", marks=10, section="Q7b", variant=True, appeared="Apr 23 Q7b",
      title="Least-squares with a 6&times;4 matrix: infinitely many solutions",
      q=T("Find the least-squares solution of $A bf{x} = bf{b}$, where $A = mat{1,1,0,0;1,1,0,0;1,0,1,0;1,0,1,0;1,0,0,1;1,0,0,1}$ and $bf{b} = vec{-3,-1,0,2,5,1}$."),
      scheme=[("Normal equations",1),(T("$A^T A$"),3),(T("$A^T bf{b}$"),2),("Row-reduce and find the free variable",3),("General least-squares solution",1)],
      calcnote=NC,
      intro=T("<b>The twist:</b> here $A^T A$ has no inverse, because column 1 equals columns 2 + 3 + 4. So there are <b>infinitely many</b> least-squares solutions, and the answer contains a free variable."),
      steps=[("Normal equations.",1, D("A^T A hat{x} = A^T bf{b}")),
             ("$A^T A$. Most dot products are quick because of the zeros.",3, D("A^T A = mat{6,2,2,2;2,2,0,0;2,0,2,0;2,0,0,2}")),
             ("$A^T bf{b}$.",2, D("A^T bf{b} = vec{-3-1+0+2+5+1, -3-1, 0+2, 5+1} = vec{4,-4,2,6}")),
             ("Row-reduce $[A^T A | A^T bf{b}]$.",3, D("-> mat{1,0,0,1,|,3;0,1,0,-1,|,-5;0,0,1,-1,|,-2;0,0,0,0,|,0}")+T("$x_4$ is free.")),
             ("General solution.",1, D("hat{x} = vec{3,-5,-2,0} + x_4 vec{-1,1,1,1}"))],
      answer=T("$hat{x} = (3, -5, -2, 0) + x_4(-1, 1, 1, 1)$, where $x_4$ is any real number."),
      watch=["A free variable is <b>not</b> an error here. The question has infinitely many least-squares solutions, and saying so is the answer."])

    question(H, card="T1-02 V", tier=1, calc="none", marks=10, section="Q8b", variant=True, appeared="Sep 23 Q8b",
      title="Least-squares with a 3&times;2 matrix",
      q=T("Find the least-squares solution of $A bf{x} = bf{b}$, where $A = mat{4,0;0,2;1,1}$ and $bf{b} = vec{2,0,11}$."),
      scheme=[("Normal equations",1),(T("$A^T A$"),3),(T("$A^T bf{b}$"),2),("Solve the 2&times;2 system",3),("Answer",1)],
      calcnote=NC,
      steps=[("Normal equations.",1, D("A^T A hat{x} = A^T bf{b}")),
             ("$A^T A$.",3, D("A^T A = mat{16+0+1, 0+0+1; 1, 0+4+1} = mat{17,1;1,5}")),
             ("$A^T bf{b}$.",2, D("A^T bf{b} = vec{8 + 0 + 11, 0 + 0 + 11} = vec{19,11}")),
             ("Solve.",3, T("$17x + y = 19$ and $x + 5y = 11$. From the second, $x = 11 - 5y$. Substituting: $187 - 85y + y = 19$, so $y = 2$ and $x = 1$.")),
             ("Answer.",1, D("hat{x} = vec{1,2}"))],
      answer=D("hat{x} = vec{1,2}"))

    # ================================================================ T1-03
    question(H, card="T1-03", tier=1, calc="none", marks=7, section="Q7c (always in Q7)",
      appeared="Apr 23 Q7a (10 marks) &middot; Jun 23 Q7a (10 marks, col and nul only) &middot; Mar 24 Q7c (7 marks) &mdash; <b>the same matrix three times</b>",
      title="The four fundamental subspaces",
      q=T("Find the dimension and a basis for the four fundamental subspaces of $A = mat{1,2,0,1;0,1,1,0;1,2,0,1}$."),
      intro="In the 2023 papers this carried 10 marks with the same working, spread more generously over the four subspaces.",
      scheme=[("Row-reduce; rank = 2",2),("Column space: basis and dimension",1),("Row space: basis and dimension",1),
              ("Null space: basis and dimension",2),("Left null space: basis and dimension",1)],
      calcnote=T("No calculus. One row reduction, then read all four subspaces off it."),
      need=T("""<ul><li>For an $m times n$ matrix of rank $r$ (here $m = 3$, $n = 4$):</li>
<li><b>Column space</b> $C(A)$, in $R^m$, dim $r$: the <b>pivot columns of the original A</b>.</li>
<li><b>Row space</b> $C(A^T)$, in $R^n$, dim $r$: the non-zero rows of the reduced form.</li>
<li><b>Null space</b> $N(A)$, in $R^n$, dim $n - r$: solve $A bf{x} = bf{0}$.</li>
<li><b>Left null space</b> $N(A^T)$, in $R^m$, dim $m - r$: the combinations of rows that give zero.</li></ul>"""),
      steps=[("Row-reduce. Row 3 is the same as row 1.",2, D("mat{1,2,0,1;0,1,1,0;1,2,0,1} -> mat{1,2,0,1;0,1,1,0;0,0,0,0} -> mat{1,0,-2,1;0,1,1,0;0,0,0,0}")+
              T("Pivots in columns 1 and 2: <b>rank $r = 2$</b>.")),
             ("Column space: pivot columns of the original A.",1, T("Basis ${(1,0,1), (2,1,2)}$, dimension 2.")),
             ("Row space.",1, T("Basis ${(1,0,-2,1), (0,1,1,0)}$, dimension 2.")),
             ("Null space: $x_3$ and $x_4$ are free.",2, T("$x_1 = 2x_3 - x_4$ and $x_2 = -x_3$. Basis ${(2,-1,1,0), (-1,0,0,1)}$, dimension $4 - 2 = 2$.")),
             ("Left null space.",1, T("Row 1 minus row 3 is zero, so $bf{y} = (1, 0, -1)$. Basis ${(1,0,-1)}$, dimension $3 - 2 = 1$."))],
      answer=T("""<table class="ft" style="margin:0"><tr><th>Subspace</th><th>Lives in</th><th>Dim</th><th>Basis</th></tr>
<tr><td>Column space</td><td>$R^3$</td><td>2</td><td>$(1,0,1), (2,1,2)$</td></tr>
<tr><td>Row space</td><td>$R^4$</td><td>2</td><td>$(1,0,-2,1), (0,1,1,0)$</td></tr>
<tr><td>Null space</td><td>$R^4$</td><td>2</td><td>$(2,-1,1,0), (-1,0,0,1)$</td></tr>
<tr><td>Left null space</td><td>$R^3$</td><td>1</td><td>$(1,0,-1)$</td></tr></table>
<b>Checks:</b> $2 + 2 = 4$ columns; $2 + 1 = 3$ rows."""),
      watch=["Take the column-space basis from the <b>original</b> <i>A</i>, not the reduced one. This is the most common mistake here.",
             "Jun 23 asked only for col(<i>A</i>) and nul(<i>A</i>). Answer only what is asked."])

    question(H, card="T1-03 V", tier=1, calc="none", marks=10, section="Q7b", variant=True, appeared="Sep 23 Q7b",
      title="Null space and column space of a 3&times;4",
      q=T("Find a basis for the null space and the column space, and hence their dimensions, for $A = mat{-3,9,-2,-7;2,-6,4,8;3,-9,-2,2}$."),
      scheme=[("Row reduction",3),("Null space basis",3),("Column space basis",2),("Dimensions, with the rank&ndash;nullity check",2)],
      calcnote=T("No calculus. Row reduction with a few fractions."),
      steps=[("Row-reduce.",3, T("$R_1 div (-3)$; then $R_2 - 2R_1$, $R_3 - 3R_1$; then scale and clear:")+D("-> mat{1,-3,0,3/2;0,0,1,5/4;0,0,0,0}")+T("Pivots in columns 1 and 3.")),
             ("Null space: $x_2$ and $x_4$ are free.",3, T("$x_1 = 3x_2 - frac{3}{2}x_4$ and $x_3 = -frac{5}{4}x_4$. Basis $(3,1,0,0)$ and $(-frac{3}{2}, 0, -frac{5}{4}, 1)$; scaling the second by 4 gives $(-6,0,-5,4)$.")),
             ("Column space: columns 1 and 3 of A.",2, T("Basis $(-3,2,3)$ and $(-2,4,-2)$.")),
             ("Dimensions.",2, T("dim Nul $=$ 2, dim Col $=$ 2, and $2 + 2 = 4$ columns."))],
      answer=T("Nul $A = span{(3,1,0,0), (-6,0,-5,4)}$, dim 2; &nbsp; Col $A = span{(-3,2,3), (-2,4,-2)}$, dim 2."))

    # ================================================================ T2-01 QR
    question(H, card="T2-01", tier=2, calc="none", marks=10, section="Q8a",
      appeared="Mar 24 Q8a &middot; <span class='muted'>(QR in all four papers, a different matrix every time)</span>",
      title="QR factorization",
      q=T("Find the QR factorization of $A = mat{3,-5,1;1,1,1;-1,5,-2;3,-7,8}$."),
      scheme=[(T("$bf{v}_1$"),1),(T("$bf{v}_2$ by Gram&ndash;Schmidt"),2),(T("$bf{v}_3$ by Gram&ndash;Schmidt"),2),
              (T("Normalise to get $Q$"),2),(T("$R = Q^T A$"),2),(T("State $A = QR$"),1)],
      calcnote=NC, need=GS_NEED,
      steps=[("$bf{v}_1$ is the first column.",1, T("$bf{v}_1 = (3, 1, -1, 3)$, $||bf{v}_1||^2 = 20$.")),
             ("$bf{v}_2$.",2, T("$bf{x}_2 = (-5,1,5,-7)$, $bf{x}_2 cdot bf{v}_1 = -15+1-5-21 = -40$:")+D("bf{v}_2 = bf{x}_2 - frac{-40}{20}bf{v}_1 = bf{x}_2 + 2bf{v}_1 = (1, 3, 3, -1), &nbsp; ||bf{v}_2||^2 = 20")),
             ("$bf{v}_3$.",2, T("$bf{x}_3 = (1,1,-2,8)$: $bf{x}_3 cdot bf{v}_1 = 30$ and $bf{x}_3 cdot bf{v}_2 = -10$:")+D("bf{v}_3 = bf{x}_3 - frac{30}{20}bf{v}_1 + frac{10}{20}bf{v}_2 = (-3, 1, 1, 3), &nbsp; ||bf{v}_3||^2 = 20")),
             ("Normalise. All three have length √20 = 2√5.",2, D("Q = frac{1}{2sqrt{5}} mat{3,1,-3;1,3,1;-1,3,1;3,-1,3}")),
             ("$R = Q^T A$. Each entry is (column of $Q$) · (column of $A$).",2, D("R = mat{2sqrt{5}, -4sqrt{5}, 3sqrt{5};0, 2sqrt{5}, -sqrt{5};0, 0, 2sqrt{5}}")),
             ("State it.",1, T("$A = QR$, with $Q$ having orthonormal columns and $R$ upper-triangular."))],
      answer=T("$Q = frac{1}{2sqrt{5}} mat{3,1,-3;1,3,1;-1,3,1;3,-1,3}$, &nbsp; $R = sqrt{5} mat{2,-4,3;0,2,-1;0,0,2}$"),
      watch=["<i>R</i> must come out upper-triangular. A non-zero entry below the diagonal means an error.",
             T("Check: the columns of $Q$ are perpendicular: $(3,1,-1,3) cdot (1,3,3,-1) = 3+3-3-3 = 0$.")])

    question(H, card="T2-01 V", tier=2, calc="none", marks=10, section="Q8b", variant=True, appeared="Apr 23 Q8b",
      title="QR factorization (Apr 23)", q=T("Obtain the QR factorization of $A = mat{1,3,5;1,1,0;1,1,2;1,3,3}$."),
      scheme=[(T("$bf{v}_1$"),1),(T("$bf{v}_2$"),2),(T("$bf{v}_3$"),2),(T("$Q$"),2),(T("$R$"),2),(T("$A = QR$"),1)],
      calcnote=NC,
      steps=[("$bf{v}_1$.",1, T("$bf{v}_1 = (1,1,1,1)$, $||bf{v}_1||^2 = 4$.")),
             ("$bf{v}_2$.",2, T("$bf{x}_2 cdot bf{v}_1 = 8$, so $bf{v}_2 = (3,1,1,3) - 2(1,1,1,1) = (1,-1,-1,1)$.")),
             ("$bf{v}_3$.",2, T("$bf{x}_3 cdot bf{v}_1 = 10$ and $bf{x}_3 cdot bf{v}_2 = 6$, so $bf{v}_3 = (5,0,2,3) - frac{10}{4}(1,1,1,1) - frac{6}{4}(1,-1,-1,1) = (1,-1,1,-1)$.")),
             ("Every vector has length 2.",2, D("Q = frac{1}{2} mat{1,1,1;1,-1,-1;1,-1,1;1,1,-1}")),
             ("$R = Q^T A$.",2, D("R = mat{2,4,5;0,2,3;0,0,2}")),
             ("State it.",1, T("$A = QR$."))],
      answer=T("$Q = frac{1}{2} mat{1,1,1;1,-1,-1;1,-1,1;1,1,-1}$, &nbsp; $R = mat{2,4,5;0,2,3;0,0,2}$"))

    question(H, card="T2-01 V", tier=2, calc="none", marks=10, section="Q8a", variant=True, appeared="Jun 23 Q8a",
      title="QR factorization (Jun 23)", q=T("Find the QR factorization of $A = mat{1,0,0;1,1,0;1,1,1;1,1,1}$."),
      scheme=[(T("$bf{v}_1$"),1),(T("$bf{v}_2$"),2),(T("$bf{v}_3$"),2),(T("$Q$"),2),(T("$R$"),2),(T("$A = QR$"),1)],
      calcnote=NC,
      steps=[("$bf{v}_1$.",1, T("$bf{v}_1 = (1,1,1,1)$, $||bf{v}_1||^2 = 4$.")),
             ("$bf{v}_2$, then clear fractions.",2, T("$bf{v}_2 = (0,1,1,1) - frac{3}{4}(1,1,1,1) = (-frac{3}{4}, frac{1}{4}, frac{1}{4}, frac{1}{4})$; times 4 gives $(-3,1,1,1)$, length$^2 = 12$.")),
             ("$bf{v}_3$.",2, T("$bf{v}_3 = (0,0,1,1) - frac{2}{4}(1,1,1,1) - frac{2}{12}(-3,1,1,1) = (0, -frac{2}{3}, frac{1}{3}, frac{1}{3})$; times 3 gives $(0,-2,1,1)$, length$^2 = 6$.")),
             ("Normalise.",2, D("Q = mat{1/2, -3/sqrt{12}, 0; 1/2, 1/sqrt{12}, -2/sqrt{6}; 1/2, 1/sqrt{12}, 1/sqrt{6}; 1/2, 1/sqrt{12}, 1/sqrt{6}}")),
             ("$R = Q^T A$.",2, D("R = mat{2, 3/2, 1; 0, 3/sqrt{12}, 2/sqrt{12}; 0, 0, 2/sqrt{6}}")),
             ("State it.",1, T("$A = QR$. (Note $frac{3}{sqrt{12}} = frac{sqrt{3}}{2}$ and $frac{2}{sqrt{6}} = frac{sqrt{6}}{3}$.)"))],
      answer=T("$Q$ has columns $frac{1}{2}(1,1,1,1)$, $frac{1}{sqrt{12}}(-3,1,1,1)$, $frac{1}{sqrt{6}}(0,-2,1,1)$; &nbsp; $R = mat{2, 3/2, 1; 0, sqrt{3}/2, 1/sqrt{3}; 0, 0, sqrt{6}/3}$"))

    question(H, card="T2-01 V", tier=2, calc="none", marks=10, section="Q7a", variant=True, appeared="Sep 23 Q7a",
      title="QR factorization (Sep 23)", q=T("Find the QR factorization of $A = mat{1,0,0;1,1,0;1,1,1}$."),
      scheme=[(T("$bf{v}_1$"),1),(T("$bf{v}_2$"),2),(T("$bf{v}_3$"),2),(T("$Q$"),2),(T("$R$"),2),(T("$A = QR$"),1)],
      calcnote=NC,
      steps=[("$bf{v}_1$.",1, T("$bf{v}_1 = (1,1,1)$, $||bf{v}_1||^2 = 3$.")),
             ("$bf{v}_2$.",2, T("$bf{v}_2 = (0,1,1) - frac{2}{3}(1,1,1) = (-frac{2}{3}, frac{1}{3}, frac{1}{3})$; times 3 gives $(-2,1,1)$, length$^2 = 6$.")),
             ("$bf{v}_3$.",2, T("$bf{v}_3 = (0,0,1) - frac{1}{3}(1,1,1) - frac{1}{6}(-2,1,1) = (0, -frac{1}{2}, frac{1}{2})$; times 2 gives $(0,-1,1)$, length$^2 = 2$.")),
             ("Normalise.",2, D("Q = mat{1/sqrt{3}, -2/sqrt{6}, 0; 1/sqrt{3}, 1/sqrt{6}, -1/sqrt{2}; 1/sqrt{3}, 1/sqrt{6}, 1/sqrt{2}}")),
             ("$R = Q^T A$.",2, D("R = mat{sqrt{3}, 2/sqrt{3}, 1/sqrt{3}; 0, 2/sqrt{6}, 1/sqrt{6}; 0, 0, 1/sqrt{2}}")),
             ("State it.",1, T("$A = QR$."))],
      answer=T("$Q$ has columns $frac{(1,1,1)}{sqrt{3}}$, $frac{(-2,1,1)}{sqrt{6}}$, $frac{(0,-1,1)}{sqrt{2}}$; &nbsp; $R = mat{sqrt{3}, 2/sqrt{3}, 1/sqrt{3}; 0, 2/sqrt{6}, 1/sqrt{6}; 0, 0, 1/sqrt{2}}$"))

    # ================================================================ T2-07
    question(H, card="T2-07", tier=2, calc="none", marks=6, section="Q7a",
      appeared="Mar 24 Q7a &middot; <span class='muted'>(complete solution in 3 of 4 papers)</span>",
      title="Complete solution of <i>A</i><b>x</b> = <b>b</b>",
      q=T("Find the complete solution of $x + 3y + 3z = 1$, &nbsp; $2x + 6y + 9z = 5$, &nbsp; $-x - 3y + 3z = 5$."),
      scheme=[("Augmented matrix and row reduction",2),("Identify the free variable",1),(T("Particular solution $bf{x}_p$"),1),("Null-space vector",1),
              (T("Complete solution $bf{x}_p + c bf{n}$"),1)],
      calcnote=T("No calculus. Row reduction (Part B5)."),
      need=T("<b>Complete solution $=$ one particular solution $+$ the whole null space:</b> $bf{x} = bf{x}_p + c_1 bf{n}_1 + ...$. Get $bf{x}_p$ by setting the free variables to 0, and get each $bf{n}$ by solving with the right-hand side set to 0."),
      steps=[("Row-reduce the augmented matrix.",2, D("mat{1,3,3,|,1;2,6,9,|,5;-1,-3,3,|,5} -> mat{1,3,3,|,1;0,0,3,|,3;0,0,6,|,6} -> mat{1,3,3,|,1;0,0,1,|,1;0,0,0,|,0}")),
             ("Pivots are x and z, so y is free.",1, T("The last row reads $0 = 0$, so the system is <b>consistent</b>.")),
             ("Particular solution: put y = 0.",1, T("$z = 1$, and $x + 0 + 3 = 1$ gives $x = -2$. So $bf{x}_p = (-2, 0, 1)$.")),
             ("Null space: right-hand side 0, y = 1.",1, T("$z = 0$ and $x = -3$. So $bf{n} = (-3, 1, 0)$.")),
             ("Complete solution.",1, D("bf{x} = vec{-2,0,1} + c vec{-3,1,0}"))],
      answer=T("$bf{x} = (-2, 0, 1) + c(-3, 1, 0)$ for any real $c$: a line of solutions."),
      watch=["The free variable is the one with <b>no pivot</b> in its column (here <i>y</i>). Read it from the reduced matrix; do not assume it is the last one."])

    question(H, card="T2-07 V", tier=2, calc="none", marks=10, section="Q8a", variant=True, appeared="Apr 23 Q8a",
      title="Complete solution with <i>A</i> and <i>B</i> given as matrices",
      q=T("Find the complete solution of $A bf{x} = B$, where $A = mat{1,0,2,3;1,3,2,0;2,0,4,9}$ and $B = vec{2,5,10}$."),
      scheme=[("Augmented matrix",1),("Row reduction",3),("Identify pivots and the free variable",1),("Particular solution",2),("Null-space vector",2),("Complete solution",1)],
      calcnote=T("No calculus. Row reduction."),
      steps=[("Augmented matrix.",1, D("mat{1,0,2,3,|,2;1,3,2,0,|,5;2,0,4,9,|,10}")),
             ("Row-reduce.",3, T("$R_2 - R_1 = (0,3,0,-3 | 3)$ and $R_3 - 2R_1 = (0,0,0,3 | 6)$. Scale and clear:")+D("-> mat{1,0,2,0,|,-4;0,1,0,0,|,3;0,0,0,1,|,2}")),
             ("Pivots are $x_1, x_2, x_4$, so $x_3$ is free.",1, ""),
             ("Particular solution ($x_3 = 0$).",2, T("$bf{x}_p = (-4, 3, 0, 2)$. Check: $A bf{x}_p = (-4+6, -4+9, -8+18) = (2, 5, 10)$. Correct.")),
             ("Null space ($x_3 = 1$, right-hand side 0).",2, T("$bf{n} = (-2, 0, 1, 0)$.")),
             ("Complete solution.",1, D("bf{x} = vec{-4,3,0,2} + c vec{-2,0,1,0}"))],
      answer=T("$bf{x} = (-4, 3, 0, 2) + c(-2, 0, 1, 0)$"))

    question(H, card="T2-07 V", tier=2, calc="none", marks=10, section="Q7b", variant=True, appeared="Jun 23 Q7b",
      title="Complete solution &ldquo;by choosing an appropriate <i>B</i>&rdquo;",
      q=T("Find the complete solution of $x_1 + 2x_2 + 3x_3 + 5x_4 = b_1$, &nbsp; $2x_1 + 4x_2 + 8x_3 + 12x_4 = b_2$, &nbsp; $3x_1 + 6x_2 + 7x_3 + 13x_4 = b_3$, by choosing an appropriate $B$."),
      scheme=[("Augmented matrix with symbols on the right",1),("Row reduction",3),("Consistency condition",2),(T("Choose a valid $B$"),1),
              ("Particular solution",1),("Null space (two vectors)",1),("Complete solution",1)],
      calcnote=T("No calculus. Row reduction with letters on the right-hand side."),
      steps=[("Augmented matrix.",1, D("mat{1,2,3,5,|,b_1;2,4,8,12,|,b_2;3,6,7,13,|,b_3}")),
             ("Row-reduce.",3, T("$R_2 - 2R_1 = (0,0,2,2 | b_2 - 2b_1)$; $R_3 - 3R_1 = (0,0,-2,-2 | b_3 - 3b_1)$; $R_3 + R_2 = (0,0,0,0 | b_3 + b_2 - 5b_1)$.")),
             ("Consistency condition.",2, T("The last row needs $b_3 + b_2 - 5b_1 = 0$, i.e. <b>$b_3 = 5b_1 - b_2$</b>.")),
             ("Choose B.",1, T("Take $b_1 = 0$, $b_2 = 6$, so $b_3 = -6$: <b>$B = (0, 6, -6)$</b>. Any $B$ meeting the condition is fine; this is the textbook choice.")),
             ("Particular solution (free $x_2 = x_4 = 0$).",1, T("$2x_3 = 6$ gives $x_3 = 3$, and then $x_1 = -9$. So $bf{x}_p = (-9, 0, 3, 0)$.")),
             ("Null space.",1, T("$x_3 = -x_4$ and $x_1 = -2x_2 - 2x_4$. This gives $(-2,1,0,0)$ and $(-2,0,-1,1)$.")),
             ("Complete solution.",1, D("bf{x} = vec{-9,0,3,0} + c_1 vec{-2,1,0,0} + c_2 vec{-2,0,-1,1}"))],
      answer=T("Solvable exactly when $b_3 = 5b_1 - b_2$. With $B = (0, 6, -6)$: $bf{x} = (-9,0,3,0) + c_1(-2,1,0,0) + c_2(-2,0,-1,1)$."))

    # ================================================================ T3-03
    question(H, card="T3-03", tier=3, calc="none", marks=10, section="Q8a (QR&rsquo;s substitute)",
      appeared="Sep 23 Q8a &middot; <span class='muted'>(the vectors are the same as the Jun 23 QR matrix&rsquo;s columns)</span>",
      title="Gram&ndash;Schmidt orthonormal basis",
      q=T("Construct an orthonormal basis for $W = span{bf{x}_1, bf{x}_2, bf{x}_3}$ in $R^4$, where $bf{x}_1 = (1,1,1,1)$, $bf{x}_2 = (0,1,1,1)$, $bf{x}_3 = (0,0,1,1)$, using the Gram&ndash;Schmidt process."),
      scheme=[(T("$bf{v}_1$"),1),(T("$bf{v}_2$"),3),(T("$bf{v}_3$"),3),("Normalise",2),("State the orthonormal basis",1)],
      calcnote=NC, need=GS_NEED,
      steps=[("$bf{v}_1$.",1, T("$bf{v}_1 = (1,1,1,1)$.")),
             ("$bf{v}_2$.",3, D("bf{v}_2 = (0,1,1,1) - frac{3}{4}(1,1,1,1) = (-frac{3}{4}, frac{1}{4}, frac{1}{4}, frac{1}{4}) &nbsp; ->times 4-> &nbsp; (-3,1,1,1)".replace("->times 4->","&rarr;&times;4&rarr;"))),
             ("$bf{v}_3$.",3, D("bf{v}_3 = (0,0,1,1) - frac{2}{4}(1,1,1,1) - frac{2}{12}(-3,1,1,1) = (0, -frac{2}{3}, frac{1}{3}, frac{1}{3}) &nbsp; &rarr;&times;3&rarr; &nbsp; (0,-2,1,1)")),
             ("Normalise: lengths 2, √12, √6.",2, ""),
             ("State the basis.",1, D("frac{1}{2}(1,1,1,1), &nbsp; frac{1}{sqrt{12}}(-3,1,1,1), &nbsp; frac{1}{sqrt{6}}(0,-2,1,1)"))],
      answer=T("${frac{1}{2}(1,1,1,1), frac{1}{sqrt{12}}(-3,1,1,1), frac{1}{sqrt{6}}(0,-2,1,1)}$"),
      watch=["If you can do QR (T2-01), you can already do this: it is QR without the <i>R</i>."])

    # ================================================================ T3-04
    question(H, card="T3-04", tier=3, calc="none", marks=7, section="Q7b",
      appeared="Mar 24 Q7b &middot; <span class='muted'>(new in the current format; the unit is literally called &ldquo;Orthogonal Projections&rdquo;)</span>",
      title="Orthogonal projection of <b>y</b> onto <b>u</b>",
      q=T("Let $bf{y} = vec{2,3}$ and $bf{u} = vec{4,-7}$. Find the orthogonal projection of $bf{y}$ onto $bf{u}$. Write $bf{y}$ as the sum of two orthogonal vectors, one in $span{bf{u}}$ and one orthogonal to $bf{u}$."),
      scheme=[("Projection formula",1),(T("$bf{y} cdot bf{u} = -13$"),1),(T("$bf{u} cdot bf{u} = 65$"),1),(T("$hat{y} = (-frac{4}{5}, frac{7}{5})$"),2),
              (T("$bf{z} = bf{y} - hat{y} = (frac{14}{5}, frac{8}{5})$"),1),(T("Check $bf{z} cdot bf{u} = 0$, and write the sum"),1)],
      calcnote=T("No calculus. Two dot products and a subtraction."),
      need=T("$hat{y} = proj_{bf{u}} bf{y} = frac{bf{y} cdot bf{u}}{bf{u} cdot bf{u}} bf{u}$ is the &ldquo;shadow&rdquo; of $bf{y}$ on $bf{u}$; what is left over, $bf{y} - hat{y}$, is perpendicular to $bf{u}$."),
      steps=[("Formula.",1, D("hat{y} = frac{bf{y} cdot bf{u}}{bf{u} cdot bf{u}} bf{u}")),
             ("y · u.",1, T("$2 times 4 + 3 times (-7) = 8 - 21 = -13$.")),
             ("u · u.",1, T("$16 + 49 = 65$.")),
             ("Projection.",2, D("hat{y} = frac{-13}{65}(4, -7) = -frac{1}{5}(4,-7) = (-frac{4}{5}, frac{7}{5})")),
             ("The perpendicular part.",1, D("bf{z} = bf{y} - hat{y} = (2 + frac{4}{5}, 3 - frac{7}{5}) = (frac{14}{5}, frac{8}{5})")),
             ("Check and write the sum.",1, T("$bf{z} cdot bf{u} = frac{56}{5} - frac{56}{5} = 0$. Correct. So $bf{y} = (-frac{4}{5}, frac{7}{5}) + (frac{14}{5}, frac{8}{5})$."))],
      answer=T("$proj_{bf{u}} bf{y} = (-frac{4}{5}, frac{7}{5})$, &nbsp; and &nbsp; $bf{y} = (-frac{4}{5}, frac{7}{5}) + (frac{14}{5}, frac{8}{5})$"))

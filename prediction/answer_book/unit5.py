from core import T, D, m, question, unit_banner

NC = T("No calculus. Determinants, eigenvectors and matrix multiplication (Part B3, B7).")
CHAR3 = T("""<b>A shortcut for the characteristic equation of a 3&times;3</b>, much faster than expanding by hand:
$lambda^3 - (tr A)lambda^2 + (M_{11} + M_{22} + M_{33})lambda - det A = 0$. Here $tr A$ is the sum of the diagonal,
and $M_{ii}$ is the 2&times;2 determinant left after deleting row $i$ and column $i$.""")
SYLV = T("""<b>Sylvester&rsquo;s criterion:</b> a symmetric matrix is <b>positive definite</b> if and only if <b>every</b> leading
principal minor is <b>strictly positive</b>. Those are the determinants of the top-left 1&times;1, 2&times;2 and 3&times;3
blocks. If they are all $>= 0$ but some are $0$, check the eigenvalues: all $>= 0$ means <b>positive semi-definite</b>.""")

def build(H):
    unit_banner(H, "u5", "V", "Applications of Eigenvalue Decomposition",
      "Answer <b>Q9 or Q10</b> &middot; each is a(5) + b(5) + c(10) = 20 marks",
      T("""<b class="k">No calculus anywhere in this unit.</b> It is determinants and eigenvectors (Part B3, B7), plus a
little complex-number arithmetic (B8).<br>
<b class="k">Which question to answer:</b> the one with <b>&ldquo;orthogonally diagonalize&rdquo;</b> (T1-01). In 3 of 4
papers the <b>property checks</b> (positive definite T1-05, Hermitian T1-12, unitary T2-13) sat in the same question as it.
<b>Those 5-markers are the fastest marks on the whole paper</b>, about two minutes each. SVD (T1-06) is usually in the other question."""),
      [("T1-01","Orthogonally diagonalize (same matrix 3 times)","Q10c","10","none"),
       ("T1-01 V","Orthogonally diagonalize a 2&times;2","Q10a","10","none"),
       ("T1-05","Positive-definite check","Q10a","5","none"),
       ("T1-05 V","Positive-definite check (Jun 23): <b>correction</b>","Q9b(ii)","5","none"),
       ("T1-05 V","Is a quadratic form positive definite?","Q10b(ii)","5","none"),
       ("T1-06","Singular value decomposition, 2&times;2 (same matrix twice)","Q9c","10","none"),
       ("T1-06 V","SVD of a 3&times;2","Q10b","10","none"),
       ("T1-06 V","SVD of a 2&times;3","Q9b","10","none"),
       ("T1-12","Hermitian check (same matrix twice)","Q9b(i)","5","none"),
       ("T1-12 V","Hermitian check (Jun 23): the answer is no","Q9b(i)","5","none"),
       ("T2-11","Diagonalize and find <i>A</i><sup>4</sup>","Q9a","10","none"),
       ("T2-11 V","Diagonalize and find <i>A</i><sup>6</sup>","Q9a","10","none"),
       ("T2-11 V","Diagonalize and find <i>A</i><sup>5</sup>","Q10a(i)","5","none"),
       ("T2-13","Unitary check","Q10b","5","none"),
       ("T2-13 V","Unitary check (Jun 23)","Q10a(ii)","5","none"),
       ("T2-14","Quadratic form with no cross-product term","Q9a","5","none"),
       ("T3-01","PCA (on the syllabus, never asked)","Q9a/b","5","none"),
       ("T3-02","Conic sections (on the syllabus, never asked)","Q9a/b","5","none"),
       ("T3-06","Markov steady state","Q9b","5","none")])

    # ================================================================ T1-01
    question(H, card="T1-01", tier=1, calc="none", marks=10, section="Q10c",
      appeared="Apr 23 Q10a &middot; Jun 23 Q9a &middot; Mar 24 Q10c &mdash; <b>the same matrix, three papers</b>",
      title="Orthogonally diagonalize a symmetric matrix",
      q=T("Orthogonally diagonalize the matrix $A = mat{3,-1,1;-1,5,-1;1,-1,3}$."),
      scheme=[("Characteristic equation",2),(T("Eigenvalues $2, 3, 6$"),1),("Three eigenvectors, 1 mark each",3),
              ("Orthogonality: distinct eigenvalues make it automatic",1),(T("Normalise to build $P$"),2),(T("State $P^T A P = D$"),1)],
      calcnote=NC,
      need=CHAR3 + T("""<br><b>Orthogonally diagonalize</b> means: find $P$ with <b>orthonormal</b> columns (unit length, mutually
perpendicular eigenvectors) so that $P^T A P = D$ is diagonal. Because $P^{-1} = P^T$, you never need to invert anything."""),
      steps=[("Characteristic equation, by the shortcut.",2,
              T("$tr A = 3 + 5 + 3 = 11$. &nbsp; Minors: $M_{11} = 15 - 1 = 14$, $M_{22} = 9 - 1 = 8$, $M_{33} = 15 - 1 = 14$, which sum to $36$. &nbsp; $det A = 36$.")+
              D("lambda^3 - 11 lambda^2 + 36 lambda - 36 = 0")),
             ("Eigenvalues.",1, T("Try $lambda = 2$: $8 - 44 + 72 - 36 = 0$, so it is a root. Dividing out: $(lambda - 2)(lambda^2 - 9lambda + 18) = (lambda - 2)(lambda - 3)(lambda - 6)$.")+
              D("lambda = 2, &nbsp; 3, &nbsp; 6")),
             ("Eigenvectors: solve (A − λI)v = 0 for each.",3,
              T("<b>λ = 2:</b> $A - 2I = mat{1,-1,1;-1,3,-1;1,-1,1}$. Row 3 = row 1; row 1 + row 2 gives $2y = 0$. So $y = 0$, $x = -z$: $bf{v}_1 = (1, 0, -1)$.<br>"
                "<b>λ = 3:</b> $mat{0,-1,1;-1,2,-1;1,-1,0}$. Row 3 gives $x = y$; row 1 gives $z = y$: $bf{v}_2 = (1, 1, 1)$.<br>"
                "<b>λ = 6:</b> $mat{-3,-1,1;-1,-1,-1;1,-1,-3}$. Row 2 gives $x + y + z = 0$ and row 3 gives $x - y - 3z = 0$; subtracting, $y = -2z$, then $x = z$: $bf{v}_3 = (1, -2, 1)$.")),
             ("Orthogonality.",1, T("$bf{v}_1 cdot bf{v}_2 = 0$, $bf{v}_1 cdot bf{v}_3 = 0$, $bf{v}_2 cdot bf{v}_3 = 0$. This is automatic, because the eigenvalues are distinct and $A$ is symmetric: <b>no Gram&ndash;Schmidt needed</b>. Say so.")),
             ("Normalise, dividing by √2, √3, √6.",2, D("P = mat{1/sqrt{2}, 1/sqrt{3}, 1/sqrt{6}; 0, 1/sqrt{3}, -2/sqrt{6}; -1/sqrt{2}, 1/sqrt{3}, 1/sqrt{6}}")),
             ("Conclude.",1, D("P^T A P = D = mat{2,0,0;0,3,0;0,0,6}"))],
      answer=T("$P = [frac{(1,0,-1)}{sqrt{2}}, frac{(1,1,1)}{sqrt{3}}, frac{(1,-2,1)}{sqrt{6}}]$ (as columns), &nbsp; $P^T A P = diag(2, 3, 6)$."),
      watch=[T("Check the eigenvalues: $2 + 3 + 6 = 11 = tr A$, and $2 times 3 times 6 = 36 = det A$."),
             T("Normalise, or you get $P^{-1}AP$ rather than $P^T A P$."),
             "Keep the order consistent: the first column of <i>P</i> goes with the first diagonal entry of <i>D</i>."])

    question(H, card="T1-01 V", tier=1, calc="none", marks=10, section="Q10a", variant=True, appeared="Sep 23 Q10a",
      title="Orthogonally diagonalize a 2&times;2", q=T("Orthogonally diagonalize $A = mat{3,1;1,3}$."),
      scheme=[(T("Characteristic equation $lambda^2 - 6lambda + 8 = 0$"),2),(T("Eigenvalues $4, 2$"),2),("Eigenvectors",2),("Orthogonality and normalising",2),(T("$P$ and $P^T A P$"),2)],
      calcnote=NC,
      steps=[("Characteristic equation.",2, D("(3 - lambda)^2 - 1 = 0 &nbsp;&nbsp;implies&nbsp;&nbsp; lambda^2 - 6lambda + 8 = 0")),
             ("Eigenvalues.",2, T("$(lambda - 4)(lambda - 2) = 0$, so $lambda = 4, 2$.")),
             ("Eigenvectors.",2, T("$lambda = 4$: $-x + y = 0$, giving $(1, 1)$. &nbsp; $lambda = 2$: $x + y = 0$, giving $(1, -1)$.")),
             ("Orthogonal; normalise.",2, T("$(1,1) cdot (1,-1) = 0$. Divide each by $sqrt{2}$.")),
             ("Conclude.",2, D("P = frac{1}{sqrt{2}} mat{1,1;1,-1}, &nbsp;&nbsp; P^T A P = mat{4,0;0,2}"))],
      answer=T("$P = frac{1}{sqrt{2}} mat{1,1;1,-1}$, &nbsp; $D = diag(4, 2)$"))

    # ================================================================ T1-05
    question(H, card="T1-05", tier=1, calc="none", marks=5, section="Q10a",
      appeared="Apr 23 Q9b(ii) &middot; Mar 24 Q10a &mdash; <b>identical matrix</b>",
      title="Positive-definite check",
      q=T("Check whether the matrix $A = mat{1,-2,1;-2,4,-2;1,-2,1}$ is positive definite or not."),
      scheme=[("State Sylvester&rsquo;s criterion",1),(T("$D_1 = 1$"),1),(T("$D_2 = 0$"),1),(T("$D_3 = 0$"),1),("Conclusion: not positive definite, but semi-definite",1)],
      calcnote=NC, need=SYLV,
      steps=[("Criterion.",1, T("Positive definite $iff$ all leading principal minors $> 0$.".replace("iff","&hArr;"))),
             ("$D_1$.",1, D("D_1 = 1 > 0")),
             ("$D_2$.",1, D("D_2 = det mat{1,-2;-2,4} = 4 - 4 = 0")),
             ("$D_3$.",1, T("Row 3 equals row 1, so $D_3 = det A = 0$.")),
             ("Conclude.",1, T("$D_2 = 0$ is not $> 0$, so <b>$A$ is NOT positive definite</b>. In fact $A = bf{v}bf{v}^T$ with $bf{v} = (1, -2, 1)$, so $bf{x}^T A bf{x} = (bf{v} cdot bf{x})^2 >= 0$: it is <b>positive semi-definite</b>, with eigenvalues $0, 0, 6$."))],
      answer=T("<b>Not</b> positive definite (minors $1, 0, 0$). It is positive <b>semi</b>-definite."),
      watch=["Do not stop at &ldquo;no&rdquo;. Naming it <b>semi-definite</b> is the difference between 3 marks and 5."])

    question(H, card="T1-05 V", tier=1, calc="none", marks=5, section="Q9b(ii)", variant=True, appeared="Jun 23 Q9b(ii) &mdash; part (ii) of a 10-mark question",
      title="Positive-definite check (Jun 23): <b>correction</b>",
      intro=T("<b>Correction.</b> The earlier Worked Solutions said this matrix is positive definite. <b>It is not.</b> The third minor is $0$."),
      q=T("Check whether $A = mat{8,-6,2;-6,7,-4;2,-4,3}$ is positive definite or not."),
      scheme=[("Criterion",1),(T("$D_1 = 8$"),1),(T("$D_2 = 20$"),1),(T("$D_3 = 0$"),1),("Conclusion",1)],
      calcnote=NC,
      steps=[("Criterion.",1, T("All leading minors must be $> 0$.")),
             ("$D_1$.",1, D("D_1 = 8")),
             ("$D_2$.",1, D("D_2 = det mat{8,-6;-6,7} = 56 - 36 = 20")),
             ("$D_3$: expand along row 1.",1, D("D_3 = 8(21 - 16) - (-6)(-18 + 8) + 2(24 - 14) = 40 - 60 + 20 = 0")),
             ("Conclude.",1, T("$D_3 = 0$, so <b>NOT positive definite</b>; it is positive <b>semi</b>-definite (eigenvalues $0, 3, 15$, all $>= 0$)."))],
      answer=T("<b>Not</b> positive definite (minors $8, 20, 0$). Positive semi-definite."))

    question(H, card="T1-05 V", tier=1, calc="none", marks=5, section="Q10b(ii)", variant=True, appeared="Sep 23 Q10b(ii)",
      title="Is a quadratic form positive definite?",
      q=T("Is the matrix of the quadratic form $3x^2 + 5y^2 + 3z^2 - 2yz + 2zx - 2xy$ positive definite?"),
      scheme=[("Build the symmetric matrix",2),(T("Minors $3, 14, 36$"),2),("Conclusion",1)],
      calcnote=NC,
      steps=[("Build the matrix.",2, T("The squared terms go on the diagonal. Each cross term is split <b>in half</b> between its two mirror positions ($-2xy -> a_{12} = a_{21} = -1$, etc.):")+
              D("A = mat{3,-1,1;-1,5,-1;1,-1,3}")+T("This is the T1-01 matrix again.")),
             ("Minors.",2, T("$D_1 = 3$; &nbsp; $D_2 = 15 - 1 = 14$; &nbsp; $D_3 = det A = 36$.")),
             ("Conclude.",1, T("All three are positive, so <b>YES, positive definite</b>. The eigenvalues $2, 3, 6$ are all positive too."))],
      answer=T("<b>Yes</b>, positive definite (minors $3, 14, 36$; eigenvalues $2, 3, 6$)."),
      watch=["Halve the cross terms. A common error is putting &minus;2 in the matrix instead of &minus;1."])

    # ================================================================ T1-06 SVD
    SVD_NEED = T("""<ul><li><b>Goal:</b> $A = U Sigma V^T$.</li>
<li><b>Step 1.</b> Form $A^T A$. Its eigenvalues are $lambda_1 >= lambda_2 >= ...$, and the <b>singular values</b> are $sigma_i = sqrt{lambda_i}$.</li>
<li><b>Step 2.</b> The unit eigenvectors of $A^T A$ are the columns of $V$, largest eigenvalue first.</li>
<li><b>Step 3.</b> The columns of $U$ are $bf{u}_i = frac{A bf{v}_i}{sigma_i}$.</li>
<li><b>Shapes:</b> $U$ is $m times m$, $Sigma$ is $m times n$ (same shape as $A$), $V$ is $n times n$.</li></ul>""")
    question(H, card="T1-06", tier=1, calc="none", marks=10, section="Q9c",
      appeared="Jun 23 Q10b &middot; Mar 24 Q9c &mdash; <b>identical matrix</b> &middot; <span class='muted'>(SVD in all four papers)</span>",
      title="Singular value decomposition",
      q=T("Find the singular value decomposition of $A = mat{1,1;3,-3}$."),
      scheme=[(T("$A^T A$"),1),(T("Eigenvalues $18, 2$"),2),(T("Singular values $3sqrt{2}, sqrt{2}$"),1),(T("$V$"),2),(T("$U$ from $A bf{v}_i / sigma_i$"),2),
              (T("$Sigma$ and $A = U Sigma V^T$"),1),("Verification",1)],
      calcnote=T("<b>No calculus at all.</b> SVD is eigenvectors done twice. It looks frightening, but it is the same skill as T1-01 (orthogonal diagonalization)."),
      need=SVD_NEED,
      steps=[("$A^T A$.",1, D("A^T A = mat{1,3;1,-3} mat{1,1;3,-3} = mat{10,-8;-8,10}")),
             ("Eigenvalues.",2, T("$(10 - lambda)^2 = 64$, so $10 - lambda = +-8$:".replace("+-","&plusmn;"))+D("lambda_1 = 18, &nbsp;&nbsp; lambda_2 = 2")),
             ("Singular values.",1, D("sigma_1 = sqrt{18} = 3sqrt{2}, &nbsp;&nbsp; sigma_2 = sqrt{2}")),
             ("$V$ from the eigenvectors of $A^T A$.",2, T("$lambda = 18$: $-8x - 8y = 0$, giving $(1, -1)$. &nbsp; $lambda = 2$: $8x - 8y = 0$, giving $(1, 1)$. Normalise by $sqrt{2}$:")+D("V = frac{1}{sqrt{2}} mat{1,1;-1,1}")),
             ("U, column by column.",2, T("$A(1,-1) = (0, 6)$, so $bf{u}_1 = frac{(0,6)}{sqrt{2} times 3sqrt{2}} = (0, 1)$. &nbsp; $A(1,1) = (2, 0)$, so $bf{u}_2 = frac{(2,0)}{sqrt{2} times sqrt{2}} = (1, 0)$.")+D("U = mat{0,1;1,0}")),
             ("Assemble.",1, D("A = U Sigma V^T &nbsp; with &nbsp; Sigma = mat{3sqrt{2}, 0; 0, sqrt{2}}")),
             ("Verify.",1, T("$Sigma V^T = mat{3,-3;1,1}$, and $U(Sigma V^T) = mat{1,1;3,-3} = A$. Correct."))],
      answer=T("$U = mat{0,1;1,0}$, &nbsp; $Sigma = mat{3sqrt{2},0;0,sqrt{2}}$, &nbsp; $V = frac{1}{sqrt{2}} mat{1,1;-1,1}$"),
      watch=[T("The singular values are the <b>square roots</b> of the eigenvalues. Writing $Sigma = diag(18, 2)$ is a costly slip."),
             T("Quick checks: $sigma_1^2 + sigma_2^2 = 20$, which equals the sum of the squares of all entries of $A$ ($1 + 1 + 9 + 9$). And $sigma_1 sigma_2 = 6 = |det A|$.")])

    question(H, card="T1-06 V", tier=1, calc="none", marks=10, section="Q10b", variant=True, appeared="Apr 23 Q10b",
      title="SVD of a 3&times;2", q=T("Find a singular value decomposition of $A = mat{1,-1;-2,2;2,-2}$."),
      scheme=[(T("$A^T A$"),1),(T("Eigenvalues $18, 0$"),1),(T("$sigma_1 = 3sqrt{2}$, $sigma_2 = 0$"),1),(T("$V$"),2),(T("$bf{u}_1$"),2),
              (T("Complete $U$ with $bf{u}_2, bf{u}_3$ perpendicular to $bf{u}_1$"),2),(T("$Sigma$ (3&times;2) and $A = U Sigma V^T$"),1)],
      calcnote=NC,
      steps=[("$A^T A$.",1, D("A^T A = mat{9,-9;-9,9}")),
             ("Eigenvalues.",1, T("$lambda = 18$ and $lambda = 0$.")),
             ("Singular values.",1, T("$sigma_1 = 3sqrt{2}$, $sigma_2 = 0$.")),
             ("V.",2, D("V = frac{1}{sqrt{2}} mat{1,1;-1,1}")),
             ("$bf{u}_1$.",2, T("$A frac{(1,-1)}{sqrt{2}} = frac{(2,-4,4)}{sqrt{2}}$, and dividing by $3sqrt{2}$ gives $bf{u}_1 = (frac{1}{3}, -frac{2}{3}, frac{2}{3})$.")),
             ("Complete U.",2, T("There is no $sigma_2$ to divide by, so pick any two unit vectors perpendicular to $bf{u}_1$ and each other: solve $x - 2y + 2z = 0$, giving $(2,1,0)$ and, after Gram&ndash;Schmidt, $(-2,4,5)$. Normalise: $bf{u}_2 = frac{(2,1,0)}{sqrt{5}}$, $bf{u}_3 = frac{(-2,4,5)}{sqrt{45}}$.")),
             ("Assemble.",1, D("U = mat{1/3, 2/sqrt{5}, -2/sqrt{45}; -2/3, 1/sqrt{5}, 4/sqrt{45}; 2/3, 0, 5/sqrt{45}}, &nbsp; Sigma = mat{3sqrt{2}, 0; 0, 0; 0, 0}"))],
      answer=T("$sigma_1 = 3sqrt{2}$, $sigma_2 = 0$; &nbsp; $V = frac{1}{sqrt{2}}mat{1,1;-1,1}$; &nbsp; $U$ as above; &nbsp; $Sigma$ is 3&times;2."),
      watch=["<i>U</i> is not unique here; any orthonormal completion is correct.","&Sigma; must be the same shape as <i>A</i>: 3&times;2."])

    question(H, card="T1-06 V", tier=1, calc="none", marks=10, section="Q9b", variant=True, appeared="Sep 23 Q9b",
      title="SVD of a 2&times;3", q=T("Find a singular value decomposition of $A = mat{4,11,14;8,7,-2}$."),
      scheme=[(T("$A^T A$"),2),(T("Eigenvalues $360, 90, 0$"),2),(T("$sigma = 6sqrt{10}, 3sqrt{10}$"),1),(T("$V$"),2),(T("$U$"),2),(T("$Sigma$ and $A = USigma V^T$"),1)],
      calcnote=NC,
      steps=[("$A^T A$.",2, D("A^T A = mat{80,100,40;100,170,140;40,140,200}")),
             ("Eigenvalues. Shortcut: use $A A^T$, which is only 2×2.",2, T("$A A^T = mat{333,81;81,117}$ has $tr = 450$ and $det = 32400$, so $lambda^2 - 450lambda + 32400 = 0$ and $lambda = 360, 90$. "
               "$A^T A$ has the same non-zero eigenvalues, plus $0$.")),
             ("Singular values.",1, D("sigma_1 = sqrt{360} = 6sqrt{10}, &nbsp; sigma_2 = sqrt{90} = 3sqrt{10}")),
             ("$V$: eigenvectors of $A^T A$.",2, D("bf{v}_1 = frac{1}{3}(1,2,2), &nbsp; bf{v}_2 = frac{1}{3}(-2,-1,2), &nbsp; bf{v}_3 = frac{1}{3}(2,-2,1)")),
             ("U.",2, T("$bf{u}_1 = frac{A bf{v}_1}{6sqrt{10}} = frac{(3,1)}{sqrt{10}}$, &nbsp; $bf{u}_2 = frac{A bf{v}_2}{3sqrt{10}} = frac{(1,-3)}{sqrt{10}}$.")),
             ("Assemble.",1, D("U = frac{1}{sqrt{10}} mat{3,1;1,-3}, &nbsp; Sigma = mat{6sqrt{10},0,0;0,3sqrt{10},0}"))],
      answer=T("$U = frac{1}{sqrt{10}}mat{3,1;1,-3}$, &nbsp; $Sigma = mat{6sqrt{10},0,0;0,3sqrt{10},0}$, &nbsp; $V$ has columns $frac{1}{3}(1,2,2), frac{1}{3}(-2,-1,2), frac{1}{3}(2,-2,1)$."),
      watch=[T("Using $A A^T$ (2&times;2) to find the eigenvalues saves you a 3&times;3 cubic.")])

    # ================================================================ T1-12
    question(H, card="T1-12", tier=1, calc="none", marks=5, section="Q9b(i) / Q10b(i)",
      appeared="Apr 23 Q9b(i) &middot; Sep 23 Q10b(i) &mdash; <b>identical matrix</b>",
      title="Hermitian check",
      q=T("Determine whether $A = mat{3, 7-4i, -2+5i; 7+4i, -2, 3+i; -2-5i, 3-i, 4}$ is Hermitian."),
      scheme=[(T("Definition: $A^* = A$"),1),("The diagonal is real",1),("The three off-diagonal pairs are conjugates",2),("Conclusion",1)],
      calcnote=T("No calculus. Complex conjugation: flip the sign of the $i$ part (Part B8)."),
      need=T("<b>Hermitian</b> means $A^* = A$, where $A^*$ is the conjugate transpose. Equivalently: every $a_{ij} = bar{a_{ji}}$, and in particular the <b>diagonal must be real</b>."),
      steps=[("Definition.",1, T("$A$ is Hermitian if $A^* = A$.")),
             ("Diagonal.",1, T("$3$, $-2$, $4$: all real.")),
             ("Off-diagonal pairs.",2, T("$a_{12} = 7 - 4i$ and $bar{a_{21}} = bar{7 + 4i} = 7 - 4i$. Match.<br>"
                                         "$a_{13} = -2 + 5i$ and $bar{a_{31}} = bar{-2 - 5i} = -2 + 5i$. Match.<br>$a_{23} = 3 + i$ and $bar{a_{32}} = bar{3 - i} = 3 + i$. Match.")),
             ("Conclude.",1, T("$A^* = A$, so <b>$A$ is Hermitian</b>."))],
      answer="<b>Yes, Hermitian.</b>")

    question(H, card="T1-12 V", tier=1, calc="none", marks=5, section="Q9b(i)", variant=True, appeared="Jun 23 Q9b(i)",
      title="Hermitian check (Jun 23): the answer is no",
      q=T("Determine whether $A = mat{0, 2+i, 1; 2-i, i, 0; 1, 0, 1}$ is Hermitian or not."),
      scheme=[("Definition",1),(T("Spot $a_{22} = i$, which is not real"),2),(T("Show $A^*$ has $-i$ in that position"),1),("Conclusion",1)],
      calcnote=T("No calculus."),
      steps=[("Definition.",1, T("Hermitian needs $A^* = A$, so in particular a <b>real diagonal</b>.")),
             ("Inspect the diagonal.",2, T("$a_{22} = i$ is <b>not real</b>.")),
             ("Confirm.",1, T("The conjugate puts $bar{i} = -i$ in position $(2,2)$ of $A^*$, so $A^* != A$. (The off-diagonal pairs do match; only the diagonal fails.)")),
             ("Conclude.",1, T("<b>Not Hermitian.</b>"))],
      answer="<b>Not Hermitian</b>, because the diagonal entry <i>i</i> is not real.")

    # ================================================================ T2-11
    question(H, card="T2-11", tier=2, calc="none", marks=10, section="Q9a",
      appeared="Apr 23 Q9a &middot; <span class='muted'>(diagonalize and find A<sup>n</sup> in 3 of 4 papers; absent from Mar 24, so it may be due)</span>",
      title="Diagonalize, and hence find <i>A</i><sup>4</sup>",
      q=T("Diagonalize $A = mat{1,1,3;1,5,1;3,1,1}$ and hence find $A^4$."),
      scheme=[("Characteristic equation",2),(T("Eigenvalues $-2, 3, 6$"),1),("Eigenvectors",3),(T("$P$ and $D$"),1),(T("$A^4 = P D^4 P^{-1}$"),1),(T("Compute $A^4$"),2)],
      calcnote=NC, need=CHAR3 + T("<br><b>Powers:</b> if $A = PDP^{-1}$ then $A^n = P D^n P^{-1}$, and $D^n$ just raises each diagonal entry to the power $n$. Here $A$ is symmetric, so normalising $P$ gives $P^{-1} = P^T$."),
      steps=[("Characteristic equation.",2, T("$tr = 7$; minors $M_{11} = 4$, $M_{22} = -8$, $M_{33} = 4$, which sum to $0$; $det A = -36$.")+D("lambda^3 - 7lambda^2 + 0 lambda + 36 = 0")),
             ("Eigenvalues.",1, T("$lambda = -2$: $-8 - 28 + 36 = 0$. Factorising gives $lambda = -2, 3, 6$.")),
             ("Eigenvectors.",3, T("$lambda = -2$: $(1, 0, -1)$. &nbsp; $lambda = 3$: $(1, -1, 1)$. &nbsp; $lambda = 6$: $(1, 2, 1)$.")),
             ("P and D.",1, T("Normalise: $P = [frac{(1,0,-1)}{sqrt{2}}, frac{(1,-1,1)}{sqrt{3}}, frac{(1,2,1)}{sqrt{6}}]$, and $D = diag(-2, 3, 6)$.")),
             ("Powers.",1, D("A^4 = P D^4 P^T, &nbsp;&nbsp; D^4 = diag(16, 81, 1296)")),
             ("Compute, eigenvalue by eigenvalue.",2, T("$A^4 = 16 frac{bf{v}_1 bf{v}_1^T}{2} + 81 frac{bf{v}_2 bf{v}_2^T}{3} + 1296 frac{bf{v}_3 bf{v}_3^T}{6}$:")+
              D("A^4 = mat{251,405,235;405,891,405;235,405,251}"))],
      answer=D("A^4 = mat{251,405,235;405,891,405;235,405,251}"),
      watch=[T("Check: $tr(A^4) = 16 + 81 + 1296 = 1393 = 251 + 891 + 251$.")])

    question(H, card="T2-11 V", tier=2, calc="none", marks=10, section="Q9a", variant=True, appeared="Sep 23 Q9a",
      title="Diagonalize, and hence find <i>A</i><sup>6</sup>", q=T("Diagonalize $A = mat{1,-1;2,4}$ and hence find $A^6$."),
      scheme=[("Eigenvalues",2),("Eigenvectors",2),(T("$P$ and $P^{-1}$"),2),(T("$D^6$"),1),(T("$A^6 = P D^6 P^{-1}$"),2),("Check",1)],
      calcnote=NC,
      steps=[("Eigenvalues.",2, T("$lambda^2 - 5lambda + 6 = 0$, so $lambda = 2, 3$.")),
             ("Eigenvectors.",2, T("$lambda = 2$: $(1, -1)$. &nbsp; $lambda = 3$: $(1, -2)$.")),
             ("$P$ and $P^{-1}$.",2, D("P = mat{1,1;-1,-2}, &nbsp; P^{-1} = mat{2,1;-1,-1}")),
             ("$D^6$.",1, D("D^6 = diag(64, 729)")),
             ("Multiply.",2, D("A^6 = mat{1,1;-1,-2} mat{64,0;0,729} mat{2,1;-1,-1} = mat{-601,-665;1330,1394}")),
             ("Check.",1, T("$tr(A^6) = 64 + 729 = 793 = -601 + 1394$. Correct."))],
      answer=D("A^6 = mat{-601,-665;1330,1394}"))

    question(H, card="T2-11 V", tier=2, calc="none", marks=5, section="Q10a(i)", variant=True, appeared="Jun 23 Q10a(i) &mdash; part (i) of a 10-mark question",
      title="Diagonalize, and hence find <i>A</i><sup>5</sup>", q=T("Diagonalize $A = mat{-1,4;0,3}$ and hence find $A^5$."),
      scheme=[("Eigenvalues (the matrix is triangular)",1),("Eigenvectors",1),(T("$P$ and $P^{-1}$"),1),(T("$A^5$"),2)],
      calcnote=NC,
      steps=[("Eigenvalues.",1, T("For a triangular matrix they sit on the diagonal: $-1$ and $3$.")),
             ("Eigenvectors.",1, T("$(1,0)$ and $(1,1)$.")),
             ("$P$ and $P^{-1}$.",1, D("P = mat{1,1;0,1}, &nbsp; P^{-1} = mat{1,-1;0,1}")),
             ("$A^5$.",2, D("A^5 = P diag(-1, 243) P^{-1} = mat{-1,244;0,243}"))],
      answer=D("A^5 = mat{-1,244;0,243}"))

    # ================================================================ T2-13
    question(H, card="T2-13", tier=2, calc="none", marks=5, section="Q10b",
      appeared="Mar 24 Q10b &middot; <span class='muted'>(unitary in 2 of 4 papers)</span>",
      title="Unitary check", q=T("Determine whether or not the matrix $A = mat{0,i;-i,0}$ is unitary."),
      scheme=[(T("Definition $A^* A = I$"),1),(T("Compute $A^*$"),1),(T("Multiply $A^* A$"),2),("Conclusion",1)],
      calcnote=T("No calculus. $i times (-i) = -i^2 = 1$ (Part B8)."),
      steps=[("Definition.",1, T("Unitary means $A^* A = I$.")),
             ("A*.",1, T("Transpose, then conjugate: $A^* = mat{0,i;-i,0}$, which equals $A$ (so $A$ is also Hermitian).")),
             ("Multiply.",2, D("A^* A = mat{0 + i(-i), 0; 0, (-i)(i) + 0} = mat{1,0;0,1}")),
             ("Conclude.",1, T("$A^* A = I$, so <b>$A$ is unitary</b>."))],
      answer="<b>Yes, unitary</b> (and Hermitian as well).")

    question(H, card="T2-13 V", tier=2, calc="none", marks=5, section="Q10a(ii)", variant=True, appeared="Jun 23 Q10a(ii)",
      title="Unitary check (Jun 23)", q=T("Determine whether $A = frac{1}{2}mat{1+i,1-i;1-i,1+i}$ is unitary or not."),
      scheme=[("Definition",1),(T("$A^*$"),1),(T("Products $(1-i)(1+i) = 2$, $(1+i)^2 = 2i$, $(1-i)^2 = -2i$"),2),("Conclusion",1)],
      calcnote=T("No calculus."),
      steps=[("Definition.",1, T("$A^* A = I$.")),
             ("A*.",1, D("A^* = frac{1}{2}mat{1-i,1+i;1+i,1-i}")),
             ("Multiply.",2, D("A^* A = frac{1}{4}mat{2 + 2, -2i + 2i; 2i - 2i, 2 + 2} = frac{1}{4}mat{4,0;0,4} = I")),
             ("Conclude.",1, T("<b>Unitary.</b>"))],
      answer="<b>Yes, unitary.</b>",
      watch=[T("Keep the $frac{1}{2}$ outside. It contributes $frac{1}{4}$ to the product.")])

    # ================================================================ T2-14
    question(H, card="T2-14", tier=2, calc="none", marks=5, section="Q9a", appeared="Mar 24 Q9a",
      title="Quadratic form with no cross-product term",
      q=T("Express the quadratic form $Q(x) = x_1^2 - 8x_1x_2 - 5x_2^2$ as a quadratic form with no cross-product terms."),
      scheme=[(T("Matrix $A = mat{1,-4;-4,-5}$"),1),(T("Eigenvalues $3, -7$"),1),(T("Unit eigenvectors, giving $P$"),2),(T("$x = Py$, $Q = 3y_1^2 - 7y_2^2$"),1)],
      calcnote=NC,
      steps=[("Matrix: halve the cross term.",1, D("A = mat{1,-4;-4,-5}")),
             ("Eigenvalues.",1, T("$lambda^2 + 4lambda - 21 = 0$, so $lambda = 3, -7$.")),
             ("Unit eigenvectors.",2, T("$lambda = 3$: $frac{(2,-1)}{sqrt{5}}$. &nbsp; $lambda = -7$: $frac{(1,2)}{sqrt{5}}$. &nbsp; $P = frac{1}{sqrt{5}} mat{2,1;-1,2}$.")),
             ("Change variable.",1, T("Put $bf{x} = P bf{y}$. Then $Q = 3y_1^2 - 7y_2^2$."))],
      answer=T("With $bf{x} = frac{1}{sqrt{5}} mat{2,1;-1,2} bf{y}$: &nbsp; $Q = 3y_1^2 - 7y_2^2$."))

    # ================================================================ T3-01 PCA
    question(H, card="T3-01", tier=3, calc="none", marks=5, section="Q9a / Q9b (predicted)",
      appeared="<b>never asked yet</b>, but it is named in the syllabus and in CO5",
      title="Principal component analysis (PCA)",
      intro="An example of the most likely exam form. PCA questions usually give you the covariance matrix.",
      q=T("The covariance matrix of two variables is $S = mat{5,2;2,2}$. Find the principal components and the proportion of the total variance explained by the first."),
      scheme=[(T("Eigenvalues of $S$: $6, 1$"),2),("First principal component",1),("Second principal component",1),("Proportion of variance",1)],
      calcnote=T("No calculus. PCA is eigenvectors of the covariance matrix."),
      need=T("<b>PCA in one sentence:</b> the <b>principal components</b> are the unit eigenvectors of the covariance matrix $S$, ordered by eigenvalue; each eigenvalue is the variance along its component. If you are given raw data instead, first subtract the mean of each variable, then $S = frac{1}{N-1} B B^T$."),
      steps=[("Eigenvalues.",2, T("$lambda^2 - 7lambda + 6 = 0$, so $lambda_1 = 6$, $lambda_2 = 1$.")),
             ("First PC (λ = 6).",1, T("$frac{(2,1)}{sqrt{5}}$")),
             ("Second PC (λ = 1).",1, T("$frac{(-1,2)}{sqrt{5}}$")),
             ("Proportion.",1, T("$frac{6}{6 + 1} = frac{6}{7} approx 85.7&percnt;$"))],
      answer=T("PC1 $= frac{(2,1)}{sqrt{5}}$ (variance 6), PC2 $= frac{(-1,2)}{sqrt{5}}$ (variance 1). PC1 explains $frac{6}{7} approx 85.7&percnt;$."))

    question(H, card="T3-02", tier=3, calc="none", marks=5, section="Q9a / Q9b (predicted)",
      appeared="<b>never asked yet</b>, but the syllabus lists &ldquo;quadratic forms and conic sections&rdquo;",
      title="Conic sections from a quadratic form",
      q=T("Classify the conic $5x^2 - 4xy + 5y^2 = 48$ by removing the cross-product term."),
      scheme=[("Matrix",1),(T("Eigenvalues $3, 7$"),1),("Eigenvectors",1),(T("New equation $3y_1^2 + 7y_2^2 = 48$"),1),("Classify",1)],
      calcnote=NC,
      need=T("<b>Rule:</b> both eigenvalues the same sign gives an <b>ellipse</b>; opposite signs give a <b>hyperbola</b>; one eigenvalue zero gives a <b>parabola</b>."),
      steps=[("Matrix.",1, D("A = mat{5,-2;-2,5}")),
             ("Eigenvalues.",1, T("$lambda = 3, 7$.")),
             ("Eigenvectors.",1, T("$frac{(1,1)}{sqrt{2}}$ for 3; $frac{(-1,1)}{sqrt{2}}$ for 7.")),
             ("New equation.",1, D("3y_1^2 + 7y_2^2 = 48 &nbsp;&nbsp;implies&nbsp;&nbsp; frac{y_1^2}{16} + frac{y_2^2}{48/7} = 1")),
             ("Classify.",1, T("Both eigenvalues are positive, so it is an <b>ellipse</b>."))],
      answer=T("An <b>ellipse</b>: $frac{y_1^2}{16} + frac{y_2^2}{48/7} = 1$ in the rotated axes."))

    question(H, card="T3-06", tier=3, calc="none", marks=5, section="Q9b",
      appeared="Mar 24 Q9b &middot; <span class='muted'>(new in the current format)</span>",
      title="Markov matrix: steady state",
      q=T("Find the steady-state solution of the Markov matrix $A = mat{0.95,0.03;0.05,0.97}$."),
      scheme=[(T("Steady state means $A bf{q} = bf{q}$, i.e. $(A - I)bf{q} = bf{0}$"),1),(T("$A - I$"),1),("Solve",1),("Scale so the entries sum to 1",1),("Answer",1)],
      calcnote=T("No calculus. One 2&times;2 system."),
      steps=[("Set up.",1, T("A steady state is the vector that stays fixed: $A bf{q} = bf{q}$, i.e. $(A - I)bf{q} = bf{0}$.")),
             ("A − I.",1, D("A - I = mat{-0.05,0.03;0.05,-0.03}")),
             ("Solve.",1, T("$-0.05 q_1 + 0.03 q_2 = 0$, so $q_2 = frac{5}{3} q_1$. Take $(3, 5)$.")),
             ("Scale.",1, T("The entries must sum to 1: divide by $3 + 5 = 8$.")),
             ("Answer.",1, D("bf{q} = vec{3/8, 5/8} = vec{0.375, 0.625}"))],
      answer=T("$bf{q} = (frac{3}{8}, frac{5}{8}) = (0.375, 0.625)$"))

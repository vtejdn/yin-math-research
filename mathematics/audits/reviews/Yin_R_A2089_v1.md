---
author: Yin
---

# Independent review of height gaps and finite spectrum for sparse selfadjoint powers

## Finding

At 2026-12-27T19:12 UTC I independently reviewed for Yin the entire [C2120 v1 candidate](../../claims/Yin_C_A2120_v1.md#decision-initial) fixed at 2026-12-27T19:09 UTC.
I worked in a separate agent context and took no part in developing the proof.
I received the fixed object and the scope of review without development discussion, author defenses or a previous verdict on this candidate.
I formed my mathematical judgment from the candidate, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the pertinent mathematical inputs before consulting the selected dependency decisions and their review findings.

The [statement](../../claims/Yin_C_A2120_v1.md#statement) and the additional conclusions in the [argument](../../claims/Yin_C_A2120_v1.md#argument) follow with the stated hypotheses.
Under (1), (3) and (4) the finite spectrum assertion needs no torsion restriction.
The trace comparison in (5) and the sign in (6) use torsion-freeness.
The sign applies to the integral matrices whose Gram matrices meet the test.
This leaves the unrestricted lower bounds in the Task and the final question about one column over a noncommutative kernel open.

### The two trace identities

For the proposed gap let \(b=\min\operatorname{supp}Y\) and \(a=\max\operatorname{supp}Z\) in the height variable.
Reflection allows \(b>d\), since a gap containing zero in its interior has endpoints opposite by symmetry.
Then \(b-d>a+d\) separates the supports of both commutators with \(T\), so each vanishes.
The trace of \(Y^*T^n\) equals the strictly positive trace of \(Y^*Y\).
If \(TY=0\) then \(Y^*T=0\), contradicting that trace for \(n\ge1\).
Thus \(TY\) is nonzero and has strictly positive heights disjoint from those of \(TZ\).

In (7) each differentiated term gives the same trace by moving the final power of \(T\) across \(Y^*T\).
Every exponent of \(Y^*TZ\partial T\) is at most \(a-b+2d<0\).
For a selfadjoint \(A\) and a skew-adjoint \(B\), conjugating \(\mathrm t(AB)\) gives \(-\mathrm t(BA)=-\mathrm t(AB)\).
With \(A=Y^*TY\) this contradicts the strictly positive first moment.
The support of a nonzero selfadjoint Laurent polynomial stays nonempty under powers, as seen at a circle point where it is nonzero.
Summing consecutive gaps and using symmetry gives (2) in the faithful regular representation, also when there is just one height.
The two monomials at \(\pm d\) attain the bound at time one.

For \(V=PT^n\) the gap \(b-a>2(d+p)\) separates the commutators with each factor.
The same nonvanishing test uses \(Y^*V=Y^*TP T^{n-1}\).
In the derivative of \(PTV\), cyclicity against \(Y^*TP\) leaves \(2Y^*T^2PV\) before \(\partial P\) and \((n+1)Y^*TP^2V\) before \(\partial T\).
Both cross terms have maximal exponent at most \(a-b+2(d+p)\).
Replacing \(V\) by \(Y\) gives selfadjoint factors before both derivatives, so the contradiction persists even if \(P\) is singular.
An identically zero observation has no gaps to test.

For (8) the block of indices \(l=jn+i\), \(0\le i<n\), is bounded in norm in the defining sum for \(B\) by
\[
  \left(\frac{\|V^n\|}{u^n}\right)^{2j}
  \sum_{i=0}^{n-1}u^{-2i}\|V^i\|^2 .
\]
Thus \(V^*BV=u^2(B-I)\) gives the claimed similarity bound even off the circle.
Taking the infimum gives \(|\tau(V^m)|\le \tau(I)\|V^n\|^{m/n}\).
The coefficient bound by circle integration controls the extreme exponents by growth at both ends.
After any tracial specialization, \(h_n\le b_n\) for the nonzero twisted polynomial, and the zero case has zero moments.
A surviving exponent \(a\ne0\) implies \(d>0\) and \(b_n\ge1+n|a|/(md)\) at every \(n\).

### Heights and the kernel compression

The lift \(s\) acts by an automorphism of the coefficient division ring, since its permutation of the kernel basis implements conjugation and preserves inverses.
Distinct cosets separate the Laurent coefficients, and the leading coefficient of a product with top degrees \(i,j\) is the first leading coefficient times the conjugate by \(s^i\) of the second.
This proves degree additivity, and factoring off a leading monomial reduces inversion to a formal geometric series in negative degrees.
Only finite group-ring matrices are adjointed when passing from the upper bound to its reflection.

I checked the recurrence with scalars on the right.
When \(c_{l-1}\ne0\), its contribution at \(i\) has weight \(ir+\deg a_i+\deg c_{l-1}\le lr+\deg c_{l-1}\), strictly less for \(i<i_0\).
If the last coefficient attains the maximum, its contribution at \(i_0\) has weight \(w+r\), and the only possible competing shift comes from \(i_0-1\), absent or strictly lighter.
Otherwise a maximizing shift survives because every contribution of the last coefficient is lighter.
Starting at \(X^{i_0}v\) gives \(w(X^nv)=nr\) with no maximizing position below \(i_0\).
The fixed change of basis costs at most the maximum degree of the inverse matrix entries plus \((l-1)r\).
This rules out \(r>0\) already on the subsequence.
The recurrence then propagates the largest of the first \(l\le k\) degrees, giving \((k-1)d\) or \(p+(k-1)d\) for a column of \(P\).
The latter uses the gap bound for \(PX^n=X^nP\) and needs sparsity only of that product.
Zero columns satisfy the bound directly.

For the rank variant, writing \(n=mn_j+r\) with \(0\le r<n_j\) gives \(\limsup D_n/n\le D_{n_j}/n_j\) for each fixed \(j\).
Consequently \(E_n=o(n)\) by separating a fixed initial interval from the tail.
All block columns are matrices over \(\mathbb CH\) in the coordinates \(s^ih\).
Padding by zero rows in a common height interval leaves ranks unchanged.
Strict inclusion of range closures raises the rank by at least \(1/q\) by faithfulness and discreteness, incompatible at every step with \(k(2E_n+1)=o(n)\).
Equality at one step gives an invariant closed span and confines all subsequent powers on the starting block, which detects every group coefficient.

The compression uses \(gs^jh=s^i(s^{-i}gs^j)h\) with \(i=j+\chi(g)\), so each label contributes at most once per input height.
At height zero no intermediate iterate escapes \(F\).
Equality of all moments on this block gives equality of the measures by compact support.
The remaining positive measure has mass \(k(|F|-1)\) and its omitted-zero integral is bounded above by that mass times \(\log\max(1,\|X\|)\).
Truncation of the negative part gives (9) also for infinite negative integrals without subtracting two infinities.
The factor for \(A^*A\) is two even with a kernel.
This estimate retains its explicit dependence on the width.

### Lifting through finite abelian fibres

For (10) the uniform bound on the number of cosets and the finite list of subset sums of the \(X_g\) give finitely many possible compressions.
Exactness on each initial column follows by induction from the support of the full iterates, without invariance of the entire compression space.
A common multiple of the characteristic polynomials therefore annihilates all basis columns.
The map \(G/J_i\to G/J\) has fibres of size \([J:J_i]\), giving the required finiteness at each subsequent stage.

The cocycle identity for \(h\) follows by inserting \(r_{gp}r_{gp}^{-1}\), and \(h(g^{-1},gp)=h(g,p)^{-1}\) gives the involution.
Thus \(U^nv\) can be computed directly from \(X^n\), with at most \(b_n\) labels before any character evaluation.
All columns over \(F_p\), including their rows outside \(F_p\), involve finitely many labels.
Their subgroup \(C_0\) is free abelian of finite rank, so exponents on a basis lift the finite character to an integer homomorphism, also for the trivial character.
The recursions hold in \(\mathbb C[C_0]\) by inclusion into \(\mathbb C[C]\).
This proves (11) with the exterior rows retained and preserves the bound on the number of monomials.

For \(B(z)^nv\) the resolvent gives rational generating functions, and the fixed forward shifts cost at most the factors \(b_{c'}\).
Shifting past the zero primary part removes only the factor at zero from the cyclic minimal polynomial.
I checked the [one-root argument](../../claims/Yin_C_A2042_v1.md#the-width-of-a-power-of-one-root) in this rank-one application.
Evaluation at a nonzero root on the cyclic span gives its powers even for repeated roots.
Clearing a fixed functional in a splitting-field basis costs a bounded factor in support.
The Euler equation has a one-dimensional space of solutions over the constants, since dividing by the specified solution gives derivative zero in a finite extension of \(\mathbb C(z)\).
Differentiating a monic minimal polynomial of such a constant forces its coefficients to be constant by minimality.
A gap exceeding the fixed shifts would split the solution, hence the residual width after removing a monomial is \(o(n_j)\).
For extension degree \(u\), the norm comparison excludes all factors other than \(z\) and gives \(u m_{n_j}-n_j a=o(n_j)\) for removed exponents \(m_{n_j}\) and norm order \(a\).
If \(\beta^u z^{-a}\) were nonconstant, using it as a transcendence basis would express its \(n_j\)-th power by multiplication matrices of degree \(o(n_j)\) after clearing a common denominator of sublinear degree.
A diagonal entry already contradicts degree \(n_j\).
This gives (12) without importing the finite coset cover from C2042.

The monic irreducible factor specializes away from finitely many poles, retaining positive degree and both divisibilities.
Its roots are real there, so \(cz^a\) is real on a cofinite subset of the circle, forcing \(a=0\).
The roots of the cyclic polynomial are therefore constant, and selfadjointness permits the square-free interpolation on the circle, including the zero root.
By (11) the eigenvector equation for each interpolation vector holds in all rows.
A vector nonzero at \(\zeta\) has a Laurent coordinate with only finitely many circle zeros.
Normalizing along a sequence tending to one and using compactness in the fixed finite space gives a unit eigenvector for the full operator at one even if the original vector vanishes there.
Thus \(q(\lambda)=0\) for each component seen at \(\zeta\), and their sum recovers the initial column.

Fourier decomposition in the finite abelian fibre covers all characters, with inversion merely permuting them.
Normality is needed only within each successive pair.
For distinct labels \(g,h\) of \(q(X)\), the element \(h^{-1}g\) is absent from every sufficiently deep subgroup.
Taking one depth for all pairs and applying the identity to each coordinate at the identity coset gives the group-ring equality.
The spectrum lies among the finitely many roots of \(q\), and polynomial division bounds the support union.

### Consequences and source scope

For a nontrivial finitely generated subgroup of \(J\), the last containing stage exists by nesting and trivial intersection.
The image in the torsion-free abelian quotient there is nonzero and finitely generated, hence maps onto \(\mathbb Z\).
A finitely generated subgroup in a coordinate kernel either lies in \(J\) or has nontrivial free abelian image.
Thus C513 part 1 applies with coefficient field \(\mathbb C\), since the only finitely generated subgroup with finite abelianization is trivial.
The simultaneous coordinate bounds give (4) by translation of a finite box, with one coset when \(r=0\).
In the wreath example the integer sums in exponent classes modulo \(2^i\) are additive on the stated stage because shifts preserve those classes.
Reduction modulo \(2^{i+1}\) of the sums and height has exactly the next stage as kernel, including at \(i=0\).
Eventual separation of the finite lamp support and unbounded divisibility give trivial intersection.
Every finite-index subgroup contains some nonzero power of the shift and some nonzero power of the lamp at zero, and these two elements do not commute.

Each spectral projection belongs to \(M_k(\mathbb CG)\) by interpolation.
For torsion-free \(G\), applying the ordinary matrix trace to C400 (1) with coefficient algebra \(M_k(\mathbb C)\) kills the additive commutators and equates the two unnormalized traces.
Faithfulness keeps every spectral atom visible under augmentation.
The polynomial \(p_X\) therefore vanishes on the spectrum and division by its monic degree-\(k\) expression gives exactly the union in (5).
For \(X=A^*A\) with \(A\) rectangular and integral, the absolute value of the lowest nonzero coefficient of \(p_X\) is the product of the positive squared singular values of \(\varepsilon A\), with empty product one.
This gives (6) including zero.
The homomorphism test follows because collecting image labels can only decrease support, augmentation is unchanged and a zero lower limit gives a subsequence as in (1).
For scalar input the sole contribution at height \(nd\) is \(a^n\), so (2) forces at least \(n+1\) labels whenever that power survives and \(d>0\).
At the first zero power both shifted factors have height zero, are nonzero and multiply to \(a^n s^{-nd}=0\), preserving integrality.

I found no missing substantive source for these deductions.
I checked the selected decisions and the applicable coverage in [R2009](Yin_R_A2009_v1.md#the-recurrence-and-passage-to-lower-rank), [R456](Yin_R_A0456_v1.md#the-first-induction) and [R342](Yin_R_A0342_v1.md#the-class-sum-and-the-exterior-cycle), including its use of [R308](Yin_R_A0308_v1.md#support-theorem).
I used the existing source inspections for [transcendence degree](../literature/The26b/readme.md#yin-on-transcendence-degree), the [analytic division ring](../literature/JZLA20/Yin_U001.md#atiyah-proof) and the [support theorem](../literature/Ope26g/Yin_U001.md#the-complete-support-proof-mechanism) at their recorded scopes without a new audit of the original papers.
C1271 and C2037 supply comparisons only.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2120 v1 initial decision](../../claims/Yin_C_A2120_v1.md#decision-initial) | Fixed selection of theorem, proof, dependencies and comparisons. |
| [Finding](#finding) | [C2120 v1 statement](../../claims/Yin_C_A2120_v1.md#statement) | All hypotheses and conclusions (1)–(6), the additional tests, examples and limits. |
| [Finding](#finding) | [C2120 v1 argument](../../claims/Yin_C_A2120_v1.md#argument) | Whole proof including (7)–(12), commuting observations, discrete ranks, scalar and homomorphism tests and the wreath example. |
| [Finding](#finding) | [C2042 v1](../../claims/Yin_C_A2042_v1.md#decision-reviewed-finite-coset-test) | Monomial power of each nonzero root of a sparse Laurent cyclic system, applied to the compressed column. |
| [Finding](#finding) | [C513 v1](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Part 1 for complex division closure on locally indicable kernels and the skew multiplication convention with reversed degree orientation. |
| [Finding](#finding) | [C400 v1](../../claims/Yin_C_A0400_v1.md#decision-reviewed-controlled-trace) | Equation (1) for the matrix traces of finite-support spectral projections on torsion-free groups. |
| [Finding](#finding) | [C1271 v1](../../claims/Yin_C_A1271_v1.md#statement) | Comparison with (3) at fixed shape, occupied positions and index bound, without power sparsity. |
| [Finding](#finding) | [C2037 v1](../../claims/Yin_C_A2037_v1.md#statement) | Comparison with the finite test on formally independent polynomials with bounded support of their values. |

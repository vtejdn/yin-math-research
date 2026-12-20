---
author: Yin
---

# Rank and logarithms of a semicircular sum between equal trace corners

## Finding

At 2026-12-20T07:23 UTC an isolated Codex reviewer for Yin checked the full statement and argument of [C893 v1](../../claims/Yin_C_A0893_v1.md#decision-initial) registered at 2026-12-20T07:19 UTC.
The reviewer had no part in development or repair and received the claim, its mathematical inputs, the applicable rules and the [A0009 contract](../../tasks/Yin_T_A0009_v1.md#contract) for scope.
No proposer discussion, defense or earlier finding on C893 entered this initial review.
The reviewer formed the mathematical findings from the claim and supporting arguments before consulting the independent reviews of the supporting claims cited below.

The proof establishes the equivalence in (1), the determinant recursion for every admissible choice and both conditional group consequences.
As in [C891, (2)](../../claims/Yin_C_A0891_v1.md#two-corners-and-the-scaling), the test and every choice at equality require **both** \(p\ne0\) and \(q\ne0\).
This matters for termination since allowing \((0,Q_s)\) would leave the input unchanged at every step.
The finding asserts neither an effective search for equality nor completion of A0009.

### Necessity and inheritance

Scalar projections commute with the tracial letters, so \(qXp=0\).
The projection \(Q\wedge q\) kills \(QXp\), giving the asserted output dimension bound.
On \(P\wedge p\), injectivity gives the same dimension for the closed image by polar decomposition.
Throughout the induction a full input support forces full output because the range projection lies under the specified output and has its entire trace.
Faithfulness also gives the minimal scalar supports by testing the matrices of traces against scalar complements.
All meets and range projections of initial operators stay in the initial algebra by spectral calculus.

For \(0<b<a\), \(Q_2XP_1=0\) gives the triangular form, and equality gives diagonal sizes \(b,a-b\).
For a test on the first child, the inclusion \(p'\le p\) makes \(q\vee q'\) annihilate every \(A_i p'\).
The parent output meet contains the orthogonal sum \(Q_2+(Q_1\wedge q')\), leaving the bound \(b\) after subtraction.
For a test on the second child, \(q'\le q\) makes \(q'A_i\) vanish on \(p\vee p'\).
The parent input meet contains \(P_1+(P_2\wedge p')\) orthogonally, leaving \(a-b\).
The scalar joins need no commutativity.
Each child has one scalar support in a proper subprojection since both original meet traces are strictly between zero and \(a\).

At \(b=0\), equality and minimality give \(q=Q_s\).
On \(P\) the map \(E=(P_s-p)P\) has zero kernel and range dense in \(P'\), so \(\mathrm t(P')=a\).
For \(p'\le P'_s\le P_s-p\), the kernel on \(P\) of \((I-p')E\) is \(P\wedge(p+p')\).
Its closed image is that of \(I-p'\) on \(P'\) by continuity and density, hence its kernel trace on \(P\) equals \(\mathrm t(P'\wedge p')\).
The parent test with \(p+p'\) is valid since \(q'\le Q_s=q\), and \(QXp=0\) gives the stated factorization.
At \(b=a\), \(p=P_s\) and \(Q\wedge q=0\).
Now \(E=(Q_s-q)Q\) is injective on \(Q\) and has dense range in \(Q'\).
The same closed image comparison for \((I-q')E\) gives the trace of \(Q\wedge(q+q')\) as \(\mathrm t(Q'\wedge q')\).
Here \(p'\le P_s=p\) validates the lifted test, and \(E^*Q'XP=Q(Q_s-q)XP=QXP\).
Both endpoints remove a nonzero scalar projection, so the positive integer sum of the two scalar dimensions decreases along every edge.
Finite branching and this bound give a finite tree.

### Strict leaves

I checked [C891's argument](../../claims/Yin_C_A0891_v1.md#argument) for the full supports and (5) with the recomputed common trace \(a\).
The initial algebra and fresh free family are unchanged.
Testing with either whole scalar support forces spanning of the opposite support, giving the lower bounds for the two covariance maps on positive invertible inputs.

If the mixed trace \(m\) tends to zero on a normalized minimizing sequence, both limiting flags are nonzero since each eigenvalue sum stays \(a\).
With \(L=-\log m\), a squared coefficient between exponents with \(x_i+y_j<1\) is bounded by \(m/(u_i v'_j)\to0\).
Thus the flags annihilate every coefficient.
Off the finitely many exceptional thresholds, the large spectral projection of \(V\) has asymptotically zero trace pairing with the complement of \(p_t\).
Every weak-star cluster point lies between zero and \(P\wedge p_t\) by normality and faithfulness.
The complementary trace integrated over \(0<t<1\) gives the trace of \(\min(1,(\log V)_-/L)\) in \(P\).
The positive logarithmic part contributes at most \(a/L\) after division.
Fatou's lemma and the corresponding bound for \(U\) at \(1-t\) give the lower limit of the log ratio divided by \(L\) at least
\[
  a^{-1}\int_0^1\bigl(a-\mathrm t(P\wedge p_t)-\mathrm t(Q\wedge q_t)\bigr)\,dt>0.
\]
This contradicts minimization.
The lower bound on the numerator and the upper bound on the ratio together with Jensen bound both determinants away from zero.
A new scalar kernel on either support would force arbitrarily small spectrum on a fixed positive trace by tracing against a nonzero spectral projection of the compressed kernel projection, contradicting that bound.
Along a subsequence the trace matrices converge to strictly positive limits on their supports, so the two inverse replacements converge in norm.
Each replacement minimizes the ratio in one variable by Jensen and bounded multiplicativity.
The second equation fixes the numerator at \(a\), so equality in the first Jensen inequality gives the first scaling equation with scalar one.

In alternating words each pair has opposite parities and matching indices.
The intervening trace removes conjugation by \(v_i\) in one direction, and the exterior unitaries cancel around a scalar matrix in the other.
The scaled maps preserve the respective corner units, giving Catalan moments and hence the absolute semicircular singular law in the normalized input corner.
There is no atom at zero.
The identity coefficient in [C874 v2, (5)](../../claims/Yin_C_A0874_v2.md#determinants) gives logarithmic integral \(-1/2\), since the determinant ratio is one.
Removing the bounded units subtracts half the two summed trace logarithms, yielding \(a(\log\mathcal C-1)/2\).
The separate linear tail estimate of C891 is unnecessary here.

### Products and the value at zero determinant

A product of full factors is injective on its initial corner.
For the triangular operator the second diagonal block first forces the second kernel coordinate to vanish and then the first diagonal block forces the first coordinate to vanish.
Only after fullness is established does the omitted logarithm equal the ordinary log determinant in the input corner multiplied by its trace.
The polar isometries of the factors, or the direct sum of those of the diagonal blocks, identify the required corners and preserve the restricted traces.
This uses actual isometries between supports and requires no classification of projections by scalar trace.
For the triangular formula the weights \(b/a,(a-b)/a\) give exactly the two summed logarithms after multiplication by \(a\).
Adjoints have the same nonzero singular measure.
The bounded formulas allow zero determinant and all logarithms are bounded above, so no difference of infinite quantities occurs.
Finite induction therefore gives exactly \(\mathcal P(D)\) for every choice, with value \(-\infty\) precisely when some endpoint factor has that value.

### Group hypotheses and source coverage

In [C837](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) orthogonal column remainders give \(XB=XX^\dagger\) over the regular subring, and the support of \(X^*\) gives \(X^\dagger=P_XB\).
Consequently products, closed range projections and kernels of sums of complementary projections stay over the specified actual regular closure.
The argument uses the relative inverses in [JZ19, Propositions 3.2 and 3.4](../literature/JZ19/Yin_U001.md#regular-closure-definitions).
For [C516](../../claims/Yin_C_A0516_v1.md#regular-closure-and-scalar-extension), finite omitted logarithm on bounded group matrices is exactly finiteness of the negative tail.
Its first condition implies the second for \(K=\mathbb C\).
In the other case clearing denominators gives the rational hypothesis, and the algebraic extension argument gives determinant class over \(\overline{\mathbb Q}\).
To apply the implication from the first to the second condition to the endpoint factors over this field one needs the stated algebraicity of the scalar projections used in the recursion, including those in the differences.
This proves finiteness for the endpoint factors without any assumption that arbitrary equality spaces are algebraic.

I found no unresolved source use.
I checked [AP18, Theorem 9.1.2](../../literature/pdf/AP18.pdf#page=146) for the tracial inclusion and used [NS06, (14.5)](../literature/NS06/Yin_U004.md#inspected-mathematical-input) at the retained mixed-moment scope.
The [FK52 proof](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) covers finite tracial corners including zero determinant, and [HS07, Proposition 2.24](../literature/HS07/Yin_U001.md#bounded-triangular-factorization) applies to the bounded operator with invariant first input block after the polar identification.
I accept these inputs at the indicated scopes without a new full audit of original proofs.
The applicable earlier checks are [R848](Yin_R_A0848_v1.md#finding) for scaling, [R831](Yin_R_A0831_v1.md#finding) for the identity specialization, [R791](Yin_R_A0791_v1.md#finding) for matrix regularity and [R459](Yin_R_A0459_v1.md#finding) for the logarithmic tails and scalar extension.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C893 v1 statement](../../claims/Yin_C_A0893_v1.md#statement) | Both projections nonzero as in C891, equivalence, all equality choices, determinant and conditional group conclusions. |
| [Finding](#finding) | [C893 v1 argument](../../claims/Yin_C_A0893_v1.md#argument) | Whole proof including both lifts, both endpoint identities, finite descent, strict leaves and extended logarithms. |
| [Finding](#finding) | [C891 v1](../../claims/Yin_C_A0891_v1.md#statement) | Strict test, full supports and finite value (5) on each strict leaf. |
| [Finding](#finding) | [C891 v1 proof](../../claims/Yin_C_A0891_v1.md#argument) | Limiting flags, attainment, alternating moments and summed trace normalization. |
| [Finding](#finding) | [C837 v1](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Inverses between supports and matrix closure under the projection operations. |
| [Finding](#finding) | [FK52 U001](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Products in normalized finite corners including zero determinant. |
| [Finding](#finding) | [HS07 U001](../literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Invariance and weights for the two diagonal blocks. |
| [Finding](#finding) | [C516 v1](../../claims/Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Both tails for matrices in actual regular closures and passage from integral to algebraic coefficients. |

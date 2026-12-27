---
author: Yin
---

# Independent review of the two gap criteria for one column

## Finding

At 2026-12-27T21:01 UTC I independently checked the full statement and argument of [C2139 v1 as submitted](../../claims/Yin_C_A2139_v1.md#decision-initial), dated 2026-12-27T20:58 UTC, for Yin.
I was an isolated reviewing agent with no role in the development of this proof.
I formed my mathematical findings from the fixed text, the task contract and the relevant mathematical inputs before checking the selected decisions and review coverage of the dependencies.
I received no prior mathematical verdict on C2139, development discussion or author defense.

**The argument proves the statement at its stated scope.**
Both gap criteria work, including the assertion about every sufficiently large positive cut and its reversal.
The estimates without invertibility retain their stated restrictions on the cut.
The example separates the leading coefficient criterion from algebraicity on the lattice quotient.

### Separation and the first criterion

The first right dependence makes the span of the preceding columns invariant under \(T\), so it is exactly \(E\) of C2127.
The Gram matrix is invertible by independence and positivity in the affiliated algebra, and selfadjointness gives invariance of the orthogonal complement.
Thus \(LV=I_l\), \(L\pi=L\) and \([T,\pi]=0\).
These facts and the two skew series realizations are independent of any sparsity hypothesis in C2127.
A common right denominator \(q\) puts \((qI)R^k\) in the domain of a rational matrix with \(k\) columns, and the two endpoint divisions give finite codimension.
Intersecting domains for a sum and pulling the first domain back through the second map for a product give the asserted losses.
The relation in the quotient used in (2) gives a nonzero polynomial of width at most \(e(B)\) on the right of a nonzero column, which stays nonzero over \(K\).

For (4) the loss is at most \(2e(L)+2e(C)\), whereas the sum of the two degree bounds is at most
\[
 a-b+w(L)+u(L)+w(C)+u(C).
\]
The two bounds use opposite pieces because \([T^n\pi,C]=0\).
For \(a\ge0\), \(u(Z-X^*)\le a+\max(u(L),w(L))\), and selfadjointness gives the same bound on \(w\).
The selfadjoint commutator \([X,P]=-[X,X^*]\) therefore has both degrees bounded by \(a-b+O(1)\) with loss at most \(4e(L)+2e(L^*)\).
This proves normality without an assumption on the extreme coefficients.
The argument needs only the indicated support inequalities when the cut starts at an unoccupied zero.

Under (1), \(A s^d\) commutes with \(F\), so translation of the homogeneous solutions by this monomial is invertible and \(F\)-linear.
For scalar \(T\) the left ratio of two nonzero solutions is fixed since the right factors \(\sigma^j(A)\) cancel.
At both ends the term of largest polynomial degree in \(p(T)\) is decisive, with invertible coefficient.
Taking inverses gives the same exact degree shift for rational scalars.
The nonzero Laurent product with \(qI_k\) limits the upper degrees in (5) to the indicated interval, with at most \(m\) dimensions per degree.
The \(r(h+1)\) translates of an independent list consequently give \(r\le 2md\).
Applying (4) to a basis and uniformly to \(F\) places both pieces in the center, with the same right denominator as \(L\).

The center is closed under adjoints, and a normal nilpotent has zero spectral support away from zero.
Splitting square-free minimal polynomials therefore gives finite separable field factors.
In each residue class the dimensions of the successive filtered quotients increase weakly under the shift by \(d\).
An unbounded tail in even one class contradicts the linear bound on cumulative dimension.
Eventual surjectivity and vanishing at the lower end of the filtration give finite generation.

### The derivation and the gap bound

The Euler derivation extends uniquely by separability and kills all idempotents.
At each end the kernel after scalar extension to \(F((t^{-1}))\) is a sum of field factors, hence invariant under this derivation.
The argument requires no identification of the two kernels.
For a basis of either image, the span of the earlier vectors is complete by the inductive degree comparison.
Its closedness bounds the degree of the last vector minus any element of that span from below.
Scaling by the last coefficient shifts degree exactly, giving the required upper bound on its degree in terms of the sum.
Subtraction and induction give the bound for all coefficients.
Termwise differentiation and the fixed derivatives of the basis vectors now give (6).
A single denominator for the module generators and their derivatives suffices by the product rule.

With the constants in (6) nonnegative, the Laurent matrix \(((\delta-n)X)(q'I_k)\) has degree sum at most
\[
 a-b+u(L)+w(L)+c_1+c_2+u(q')+w(q').
\]
Here the upper estimate uses \(-(\delta-n)Z\) since \(\delta\pi=0\).
For large gaps this forces \(X=T^n C\) with \(C\ne0\) constant, as \(XV=Y\ne0\).
Differentiating a shortest normalized relation works because the constants of \(F(t)\) are exactly \(F\) in characteristic zero.
Thus the constants in the algebra have finite \(F\)-dimension, and the descending degree filtration with zero intersection gives \(w(C)\ge-c_3\).
Combining \(w(X)=nd+w(C)\) with (3) and \(a\ge-nd-w(V)\) yields \(b-a\le c_3+w(L)+w(V)\).
The extra columns can shorten a gap by at most \(2(l-1)d\), and the width of the first column grows by \(2nd\).
A uniform positive gap bound \(g\) for that column gives lower limit at least \(2d/g\) for its height count divided by \(n\), also a lower bound for group labels.

### The second criterion

Starting with the \(2d\) layers from \(0\) through \(2d-1\), the two invertible endpoint maps generate all layers.
In a putative dependence of top degree \(N>0\), the earlier terms lie between \(-(N-1)d\) and \(2d-1+(N-1)d\).
The last summand escapes below this interval if its input starts below \(d\), and above it otherwise.
This verifies freeness of rank \(2kd\).
For a commuting rational matrix its domain is a \(D[t]\)-module of finite \(D\)-codimension.
Right polynomial clearing extends its action uniquely, and the common domains for compositions still have finite codimension.
Faithfulness follows by testing right multiples of each standard column.

For a finite extension \(E/\mathbb C(t)\), including inverses of two chosen nonzero coefficients in the specialization ring keeps both tensors nonzero after specialization.
Monic division ensures that all required identities survive.
This excludes zero divisors in \(D\otimes_{\mathbb C}E\).
Independence over \(\mathbb C\) persists over \(\mathbb C(t)\) by clearing central denominators.
Clearing on the outside of a proposed zero product then proves the same assertion for \(D(t)\otimes_{\mathbb C(t)}E\), a division ring by finite right dimension.
Each nonzero factor range is a right space over that ring by the displayed action, so the sum of field degrees is at most \(2kd\).
Every finite independent list lies in such a finitely generated reduced algebra.

The \(D[t]\)-span of \((qI_k)R^k\) has finite \(D\)-codimension even if this set itself is not \(T\)-invariant.
The original set therefore spans after localization, so one may choose the localized basis in \((qI_k)R^k\) itself.
On these test vectors the extended action agrees with ordinary evaluation for matrices with denominator \(qI_k\).
After clearing the basis lists on the right, polynomial values have polynomial scalar coordinates by complex linear independence of the chosen coefficients.
This embeds the fixed-denominator module in a finite free \(\mathbb C[t]\)-module.

From arbitrarily large algebraic cuts one could recursively select gaps satisfying (4) for all previous pieces and adjoints.
Normality then gives a commutative adjoint-closed reduced algebra of algebraic elements, including \(\pi\).
The dimension bound and finite generation just verified apply to this one algebra along the whole sequence.
The same derivation estimate contradicts the growing gaps.
Cutting a crossing gap at zero and reversing height when necessary covers the two orientations.

### Example, sources and limits

The leading term is \(-b_1s^2\).
In the iterated conjugation the suffix using shifted indices has bounded length for a fixed word.
The remaining prefix has length tending to infinity and uses letters absent from the nontrivial conjugated middle word.
Thus square summability forces fixed bounded operators to be scalar, and the equivariant bounded transform recovers the same conclusion for affiliated operators.
Infinite conjugacy classes give \(Z(D)=\mathbb C\) by the same reasoning.
Since \(Th\in hR\) and \(E=K\), one has \(M=hR\subset R\subset M^\sharp\).
The induced action on \(R/hR\) is left multiplication by \(a+a^{-1}\) in constant representatives.
The highest power of \(a\) rules out any complex polynomial relation, hence also one on \(M^\sharp/M\).

I verified the applicable inputs against the selected decisions and the coverage of [R2096](Yin_R_A2096_v1.md#finding), [R304 v4](Yin_R_A0304_v4.md#finite-graph-finding) and [R456](Yin_R_A0456_v1.md#finding).
In particular [DW13 v3, Corollary 3.20, p. 31](../../literature/pdf/DW13--arxiv-v3.pdf#page=31) explicitly includes subgroups of free groups without a finite-index restriction.
I checked the statement and its application here, relying on the accepted tree argument and division result without re-auditing their full source proofs.
Every nontrivial finitely generated subgroup of this \(H\) therefore maps onto \(\mathbb Z\), as required by C513 with complex coefficients.
I found no missing substantive source input.
C2120 supplies the question only.
Neither criterion settles that question under the division hypothesis alone or resolves the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2139_v1.md#statement) | Both gap criteria, the lower limit, separation, normality, transcendence, commuting subsequences and the quotient example. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2139_v1.md#argument) | Whole proof including (1)–(6), both filtrations and series orientations, the representation, scalar extension, fixed denominators and the free group example. |
| [Finding](#finding) | [C2127 v1](../../claims/Yin_C_A2127_v1.md#decision-reviewed-observed-columns) | Skew fractions, both series realizations, projection, finite denominator codimensions and the cyclic lattice and its dual. |
| [Finding](#finding) | [C377 v4](../../claims/Yin_C_A0377_v4.md#decision-reviewed-compatible-finite-graphs) | Free action on a tree without inversions for subgroups of the free kernel in the example. |
| [Finding](#finding) | [C513 v1](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Division closure for the locally indicable kernel over the complex numbers. |
| [Finding](#finding) | [C2120 v1](../../claims/Yin_C_A2120_v1.md#other-consequences-and-the-remaining-obstruction) | Context for the single-column question after compression, with no proof step assumed. |

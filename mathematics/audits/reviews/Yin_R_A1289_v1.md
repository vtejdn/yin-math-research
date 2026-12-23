---
author: Yin
---

# Singular values in the dyadic representation of the Weyl division ring

## Finding

At 2026-12-23T00:36 UTC I independently reviewed the full statement and argument of [C1336 v1](../../claims/Yin_C_A1336_v1.md#statement) for Yin, in the revision registered at 2026-12-23T00:32 UTC.
I worked in a separate agent context and took no part in developing the proof.
I read the claim, then its mathematical inputs and the [A0006 contract](../../tasks/Yin_T_A0006_v2.md#contract) for scope, without prior findings on C1336, development dialogue or author defenses.
I checked the corrected C714 links against the same argument.

### Mathematical finding

The proof establishes (1) for every nonzero element of the indicated complex division ring and (2) for the sum of the two truncated logarithms.
The constants in (1) are individual to the element.
The proof gives neither a separate lower bound for each generator nor a group-ring realization.
This review makes no Task completion assessment.

### Representation and errors

The right action has a cyclic trace vector and commutes with the weakly closed left algebra, so that vector is separating for the latter.
Its normal state is tracial by separate weak continuity, and its restriction gives ordinary rank divided by matrix size on support projections.
In the coordinates of Thom and Wang both remainders are expressed in \(t\).
The inverse uses the truncated series for \((1+s)^{-n}\), since \(f-g=t^nq\) and \(t=1+s\) at the second point.
Translation in either direction and convolution with that series have coefficient sum bounds exponential in \(n\), including the polynomial cost of changing norms.
The preceding dyadic sizes sum to \(n-1\), giving (4) for the change of basis and its inverse.
In the derivative error the two remainder components each use one scalar.
The multiplication error uses only the top coefficients of the input and the second remainder.
After conjugation each error thus has normalized rank at most \(2/(2n)\), with tail sum \(2/n\).

The graph proof in C714 applies in this finite tracial algebra.
By [the graph identity](../../claims/Yin_C_A0714_v1.md#graph-transport-in-rank-distance), the successive graph distances are summable because the common graph inputs form the kernel of the difference on affiliated columns.
The tail joins and meets have trace gap tending to zero.
Their common limit has trace one and zero vertical intersection, hence projects injectively onto an input module of full trace.
The [support and relative inverse identities](../../claims/Yin_C_A0398_v1.md#factoring-a-matrix-across-a-cut) give surjectivity on affiliated columns.
Rank continuity of products now transports the commutator with its one-dimensional defect to \(AB-BA=I\).

### Uniformity on the interior columns

At fixed shift the falling factorials have distinct degrees.
Choosing the largest shift among those of maximal degree suppresses all other leading ratios by negative powers of \(L\).
The finitely many lower-degree ratios vanish at infinity for this fixed \(L\), even for larger shifts.
Thus a fixed \(J\) works in (5), also when the maximal degree is zero or only one shift occurs.
All relevant output indices then lie in range.
With \(H=\operatorname{diag}(L^j)\) and \(d=\inf_{j\ge J}|L^{r_0}q_{r_0}(j)|>0\), the perturbed isometry estimate gives
\[
  \|H P_n v\|\ge (d/2)\|Hv\|
\]
for every interior vector \(v\), since \(H\) and the column scalings preserve that input space.
The resulting lower bound for the conjugated polynomial loses at most the factor \(L^{n-1}\|C_n\|\|C_n^{-1}\|\) on its inverse image under \(C_n\).
Its codimension is at most \(2J\), vacuously also for \(n\le2J\).
The polynomial norm bound before conjugation controls the other end.

For a fixed polynomial, telescoping the products bounds the rank of the difference from the limit by \(O_P(1/n)\).
[C1192 (5)](../../claims/Yin_C_A1192_v1.md#expansion-in-a-positive-direction) compares strict upper masses even for affiliated inputs by cutting the higher spectral space at a finite level and then exhausting it.
Taking complements at thresholds increasing to \(a>0\) gives the same comparison for \([0,a)\), counting the kernel and excluding any atom at \(a\).
The finite matrix has at most \(2J\) singular values below the lower threshold by subspace intersection.
With \(C_P'>0\) the chosen dyadic size exceeds \(R/(2C_P')\) for large \(R\).
This gives both tails and forces zero kernel.
The polar part is then unitary by finiteness, so every nonzero normal form acts invertibly.

### Fractions and growth

The commutation rule spans the algebra by normal forms, and invertibility of each nonzero formal sum ensures independence.
Twice the dimension in degree \(k\) exceeds the dimension in degree \(k+O(1)\) eventually.
Injective left multiplications therefore supply nonzero common right multiples.
For \(BE=CF\ne0\) the equality \(B^{-1}C=EF^{-1}\) has the required order, so the common denominator and inversion operations give all fractions without adjoining adjoints.
Polar decomposition reflects their logarithmic laws under inversion.
Capping both moduli at \(e^{R/2}\) changes the product by rank at most the sum of the discarded masses and leaves norm at most \(e^R\).
Using this comparison also on the reversed inverse product proves (1).

Integration against \(pR^{p-1}\) converges at infinity for \(0<p<1\) and at zero by bounded mass.
Ordinary integration of the upper tails to the cutoff gives \(O(\log R)\).
For the lower bound I checked the [tracial argument of C1335](../../claims/Yin_C_A1335_v1.md#two-logarithmic-costs) with the original normalized state.
Its bounded determinant steps use [FK52 for invertibles](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) and [trace monotonicity](../../claims/Yin_C_A1332_v1.md#subadditivity-and-rectangles), with summed traces on the auxiliary blocks.
The triangular row calculation leaves only one regularizing factor \(\epsilon^2\) and the ratio \(d_{N-1}/d_0\ge 2^{-7N}\).
In [C1335 (8)](../../claims/Yin_C_A1335_v1.md#affiliated-inputs) the truncation loss \(2NRp\) cancels against the discarded part of the bounded cost.
The two disjoint shift lists in [C1335 (9)](../../claims/Yin_C_A1335_v1.md#the-two-orders) then give \(4R-2\log 2\le 2N(c(A)+c(B))+10N\log 2+2R\) at \(R=n\log n,\ N=2n\).
The comparison with twice the truncated logarithm and monotonicity give C1335 (3) for general large cutoffs by taking \(n=\lfloor R/\log R\rfloor\) at the new cutoff.
Since \(\log(R/\log R)\sim\log R\), this proves (2) and forces at least one divergent positive logarithmic integral.

### Source finding

I verified the construction and representation against the [Thom–Wang v3 source](../../literature/pdf/TW26--arxiv-v3.pdf#page=4), arXiv:2609.23510v3, including the dyadic inclusion, recursion, sign, \(x\mapsto B,\ y\mapsto A\) and [trace normalization](../../literature/pdf/TW26--arxiv-v3.pdf#page=10).
Lemma 5.1 controls rank only.
The estimate on positive singular values is supplied by C1336 itself.
The cited inputs suffice at their stated uses.
I used the retained FK52 source inspection for the bounded formula and did not re-audit the original article or the general continuous-ring results of Thom and Wang.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1336 statement](../../claims/Yin_C_A1336_v1.md#statement) | Dyadic pair, Weyl division ring, both tails in (1), joint growth in (2) and moments. |
| [Finding](#finding) | [C1336 argument](../../claims/Yin_C_A1336_v1.md#argument) | Whole argument including (3)–(5), rank limits, interior lower bound, fractions and sharpness. |
| [Finding](#finding) | [TW26 construction](../../literature/pdf/TW26--arxiv-v3.pdf#page=4) | v3, pp. 4–5, Lemma 3.1 and Theorem 3.2, and the tracial inclusion on p. 10. |
| [Finding](#finding) | [TW26 representation](../../literature/pdf/TW26--arxiv-v3.pdf#page=9) | v3, p. 9, Lemma 5.1 and Theorem 5.2 over the complex numbers. |
| [Finding](#finding) | [C714](../../claims/Yin_C_A0714_v1.md#convergence-and-independence-of-the-equations) | Rank completeness by graph projections in the scalar affiliated algebra. |
| [Finding](#finding) | [C1192](../../claims/Yin_C_A1192_v1.md#expansion-in-a-positive-direction) | Equation (5) for both singular tails including the low endpoint convention. |
| [Finding](#finding) | [C1329](../../claims/Yin_C_A1329_v1.md#a-common-division-ring) | Fraction operations from common right multiples only. |
| [Finding](#finding) | [C1335](../../claims/Yin_C_A1335_v1.md#tracial-algebras) | Equation (3) for the affiliated pair with the tower state. |

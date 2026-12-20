---
author: Yin
---

# Independent review of the projective limits of one pencil at a division rank

## Finding

At 2026-12-20T03:46 UTC I found all three parts of the [statement](../../claims/Yin_C_A0855_v1.md#statement) proved by the [argument](../../claims/Yin_C_A0855_v1.md#argument) in the [revision registered at 2026-12-20T03:42 UTC](../../claims/Yin_C_A0855_v1.md#decision-initial).
I was the separate reviewing agent for Yin and took no part in proof development.
For this initial review I received the fixed claim, its mathematical inputs, the applicable rules and the [A0009 benchmark](../../tasks/Yin_T_A0009_v1.md#flexible-milestones) for scope.
I saw no earlier verdict on this claim, development discussion or author defense.
I formed my findings from the argument and its dependencies before consulting the corresponding parts of [R790](Yin_R_A0790_v1.md#finding), [R798](Yin_R_A0798_v1.md#finding) and [R808](Yin_R_A0808_v1.md#finding) on those inputs.

### The tracial representations

The image and kernel of the height map are torsion free, and conjugation by the shift generates all lamps from the lamp at zero.
For products of periodic functions with cylinder functions, large lags separate the cylinder coordinates, while averaging through one common period gives the product of periodic means.
The correlation limit extends by the isometry of translation in \(L^2\), giving ergodicity and convergence in \(L^2\) of the time averages by expanding the squared norm.
All extra independent coordinates used at the end fit the same product action.

The four quadrants have equal weights and identical conditional log-coordinate laws, since the absolute tangent ranges over a quadrant with density \(2/(\pi(1+t^2))\) for \(t>0\).
The change \(t=e^x\) gives the stated density and finite second moment.
Almost surely all countably many translates of \(L\) are finite.
For each fixed finite list of sites, conditioning on the dyadic coordinate gives a product of strictly positive translated densities.
Averaging preserves equivalence, and for bounded \(L\) the density ratio is at most \(\exp(k\|L\|_\infty)\) for \(k\) sites.

For each group polynomial \(P\), the zero coefficient of \((P^*P)^l\) is the same lamp polynomial in both representations and has the same norm by full support.
Faithfulness of each crossed product trace squeezes the \(l\)-th root of this norm to \(\|P^*P\|\).
Independent Haar lamps kill every nontrivial degree-zero group word and the grading kills all remaining nonidentity words.
This gives the reduced norm and a faithful trace on its completion.
Commuting with the lamp kills each nonzero Fourier coefficient of a central element, since the equality of two distinct angle coordinates is null.
The same is true of equality of their real parts.
Since \(b\) has full support, the polar part \(V\) of \(Ub\) is unitary and \(Ub=V\sqrt{1-a^2}\).
Conjugation by \(V\) acts on all coefficient functions as the shift, so in either center a remaining degree-zero term is invariant and scalar.

### Ranks, jets and determinant class

For each finite lamp matrix a nonzero minor of maximal size gives generic rank off a Haar null set, hence off a null set for every law in question.
The zero matrix has rank zero directly.
These are equalities of integrated ranks for each matrix, requiring no common exceptional set over complex coefficients.
The coefficient shift preserves trace and the Laurent grading has zero trace off degree zero.
Thus [C836, (1)–(2)](../../claims/Yin_C_A0836_v1.md#opposite-bounds-from-the-two-windows) gives equal tracial ranks from equal window ranks.
Its two rank increments are integers and differ by less than one for \(n>d\min(p,q)\), so they coincide with the rank upstairs.
In [C844, (4)](../../claims/Yin_C_A0844_v1.md#ranks-and-rational-charts) full square pivots are affiliated units and a fraction has the rank of its border minus the pivot size.
Consequently nonzero scalars in the faithful quotient have rank one and are units by the same border, giving the division rank.

For \(st\ne0\) the triangular window has injective diagonal entries \(-t a_j\), giving rank \(n\).
The two endpoint coefficients have full support separately.
Each truncated Taylor operator therefore has injective diagonal in either chart, so every jet kernel vanishes by successive substitution.
The input Gram sum is \(a^2+b^2=I\).

For the bounded-density laws the maximal minor bounds the product of the positive singular values from below.
The one-angle logarithmic mean dominates the logarithm of the leading coefficient, whose negative part is integrable by induction.
The common upper bound permits iterated integration even before finiteness is known.
Together with the finite-dimensional density bound this gives a finite omitted logarithm for each coefficient matrix.
With the ranks stabilized, [C836, (7)](../../claims/Yin_C_A0836_v1.md#exact-rank-increments) uses two such finite triangular logarithms to bound the omitted logarithm below for every complex group-ring matrix.
No uniform bound in the matrix or the law is needed.

### The comparison circle and positive scales

For \(A(1,z)\) the degree-one coefficient on the left is \(b_1\).
In column \(j\) of \(W_n\) the two entries are \(b_{j+1}\) and \(-za_{j+1}\).
Deleting row \(l\) forces the first \(l\) columns to use the former entries and the others the latter.
The Gram determinant therefore gives the stated maximum up to \(\tfrac12\log(n+1)\) in the logarithm of the product.
For \(z\ne0\) the expected maximum of the partial sums divided by \(n\) differs from \((m-\log|z|)_+\) by at most \(\mathbb E\max_{l\le n}|S_l|/n\).
The block bound gives an upper limit at most \(\mathbb E|S_h|/h\) for every fixed \(h\), since the remaining term is at most \(h\|X_0-m\|_2/\sqrt n\).
Letting \(h\) grow makes this zero.
The base sum contributes \(\mathbb E\log|a_0|+\log|z|\).
Injectivity permits \(N=1\) in C836 (6), so the window limit gives exactly (2).
At zero and infinity the logarithms reduce to those of the separate coefficients.

Here \(D=r=1\) and \(\beta=0\) in [C853](../../claims/Yin_C_A0853_v1.md#two-measures-on-the-projective-line).
Its curvature formula and chart transition give positive measures of mass one.
Finiteness at any point gives local \(L^1\) convergence via [C852](../../claims/Yin_C_A0852_v1.md#subharmonic-functions-and-circle-means), first in its chart and then across the overlap.
For (2) the derivative in log radius jumps from zero to one at \(e^m\), giving the whole mass there with no atom at either pole.
Multiplication of \(U\) by a phase preserves the trace of every word and rotates the parameter up to a scalar phase of the pencil.
The projective scale is unchanged, so rotation invariance holds at every positive scale for all the laws.

### One limiting process

After transferring the Laplacian to each cutoff test, a uniform error in its chart potential costs at most that error times the \(L^1\) norm of the differentiated test divided by \(2\pi\).
On each compact support the positive Gram shift bounds the spectrum away from zero at fixed scale and both coefficients are contractions.
A polynomial approximation thus works uniformly over the processes, and the degree-zero trace of each power uses finitely many sites.
Total variation on that window controls the finitely many bounded expectations, including for mixtures since the correction \(\beta\) is zero throughout.

Each comparison mean is exactly \(\log r_l\) by the single change of weight \(1/Q\).
The comparison laws are fixed before choosing the common scale and then the observation radius \(N\).
For \(q\) blocks the chance of crossing a boundary in a period \(P\) is at most \(q(2N+1)/P\).
The length divisibilities make the joint law of center residue and label exactly the required product, and \(P\) can be increased without changing any comparison law.
All later changes together affect a set of measure at most \(2^{-i}\eta_i<\eta_i\) after stage \(i\).
Summability also gives eventual constancy almost everywhere.
The union bound over the observed translates therefore preserves the three errors totaling at most \(3/i\) for each of the first \(i\) tests.

Orbit averaging extends continuously to radii zero and infinity.
Dyadic finite mixtures on a dense set of positive radii thus approximate every invariant probability, and repeated enumeration allows increasing indices for each approximation sequence.
Density of the tests and unit mass transfer each of these subsequences to the same final law.
Rotation invariance excludes additional limits.
The distinct limits rule out any finite full logarithm by C853, since every point has maximum rank.
The pole logarithms differ from \(-X_0^+\) and \(-X_0^-\) by bounded terms, so both tails have infinite first moment.
In particular the law differs from the canonical one, whose pole logarithms are finite.

### Approximating laws and scope

For each fixed cutoff both tails have positive probability, and the provisional variable has finite second moment.
The extra shift is finite and changes the mean by \(c-m_H\) since it acts with half the selected tail probability.
No shift is needed at equality.
Conditioning on the dyadic coordinate retains site independence and uniform quadrant signs.
The unchanged middle has density ratio at most \(\cosh H\).
An untranslated exponential component remains on each tail, while translation by any fixed distance \(d\) farther from zero gives density at most \(e^{H+d-|x|}\) there.
These bounds are uniform in the dyadic coordinate for each fixed cutoff and prescribed mean.
Thus every member has the claimed determinant class and rank, and its limit measure is the circle prescribed by \(c\).

The same shift and independent data realize the entire approximation in the common tracial algebra.
The difference of the lamps is supported on the discarded tails and its norm is at most \(2e^{-H}\) by the two angular deviations from the same pole.
Telescoping preserves convergence for each fixed matrix in both distances.
Two distinct means give distinct constant sequences of limiting measures with the same limiting marked tuple.
This excludes any continuous choice with the required agreement.
The obstruction concerns these faithful traces and a two-coefficient pencil on a finitely generated group.
It does not settle the canonical-trace problem for finitely presented groups or complete A0009.

### Source check

I found no unresolved source use.
[Deninger, Theorem 6](../../literature/pdf/Den11--arxiv-v2.pdf#page=10) assumes a bounded single weight, nonnegative or nonzero almost everywhere, over an ergodic automorphism.
His [Proposition 5, (27)](../../literature/pdf/Den11--arxiv-v2.pdf#page=8) treats two continuous nonvanishing weights in a uniquely ergodic topological model.
Neither supplies the unbounded quotient step here.
I checked the statements on pp. 8–11 and used them only for comparison.
In the localization argument I checked [Li, Theorem 2.4](../../literature/pdf/Li21--arxiv-v2.pdf#page=4) and [Theorem 8.4](../../literature/pdf/Li21--arxiv-v2.pdf#page=28) at statement and applicability depth, since both free identity ranks equal the full pivot size.
I checked the project proofs of the relevant trace derivatives, logarithmic compression and local convergence and used the earlier findings only for the unchanged inputs cited above.
I did not re-audit the original external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0855_v1.md#statement) | All three parts for one fixed law and pencil, every invariant probability, and a sequence for every real prescribed mean. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0855_v1.md#argument) | Whole construction and proof including both factors, ranks, determinant class, projective limits and simultaneous approximation in both distances. |
| [Finding](#finding) | [C836](../../claims/Yin_C_A0836_v1.md#decision-reviewed-two-windows) | Canonical cyclic trace, (1)–(2), rank grid, full-output logarithms (6) and determinant-class transfer (7). |
| [Finding](#finding) | [C844](../../claims/Yin_C_A0844_v1.md#decision-reviewed-spectral-model) | Division rank via (4) at a faithful integral tracial point and the singular logarithm convention. |
| [Finding](#finding) | [C853](../../claims/Yin_C_A0853_v1.md#decision-reviewed-projective-count) | Projective regularization, both charts, unit mass and convergence from one finite logarithm. |
| [Finding](#finding) | [Den11](../literature/Den11/readme.md#unaudited-discovery-overview) | Comparison with Theorem 6 on pp. 10–11 of arXiv v2 and the narrower two-weight formula (27) on pp. 8–9. |
| [Finding](#finding) | [C814](../../claims/Yin_C_A0814_v1.md#realizing-full-matrices-by-units) | Localization, bordered rank and reflection of full pivots. |
| [Finding](#finding) | [C837](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Inversion between the support summands in the affiliated algebra. |
| [Finding](#finding) | [C852](../../claims/Yin_C_A0852_v1.md#subharmonic-functions-and-circle-means) | Subharmonicity and local convergence from a point of finite logarithm. |
| [Finding](#finding) | [C832](../../claims/Yin_C_A0832_v1.md#relative-logarithms) | Cyclic differentiation of the trace of the logarithm on compact positive spectral intervals. |

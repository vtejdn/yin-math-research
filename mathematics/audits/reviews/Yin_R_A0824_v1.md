---
author: Yin
---
# Common compressions and affiliated unitarization

## Finding

At 2026-12-20T05:15 UTC I independently reviewed the full [statement](../../claims/Yin_C_A0868_v1.md#statement) and [argument](../../claims/Yin_C_A0868_v1.md#argument) in the working revision registered at 2026-12-20T05:12 UTC.
I was the isolated reviewing agent for Yin and took no part in developing the proof.
I read the claim and the [integration milestone of A0009](../../tasks/Yin_T_A0009_v1.md#flexible-milestones) for scope, then checked the named inputs and primary passages.
After forming my findings I compared the relevant checks of earlier supporting claims.
I received no development discussion, author defense or prior verdict on this claim.

Both equivalences hold, including the location of the invariant positive unit in the closed convex hull and the unitary equivalence of the resulting star representations.
I found no missing mathematical step or unresolved source dependency at this scope.
This review covers the similarity criteria in measure and makes no completion finding for A0009.

### Measure bounds and compressions

For \(T=T_0+R\) with \(\|T_0\|\le M\), the spectral space of \(|T|\) on \((M,L]\) meets \(\ker R\) trivially by the norm comparison on their common domain.
Its trace is at most the rank of \(R\), and normality allows \(L\) to increase to infinity.
This checks the restriction argument of [C698](../../claims/Yin_C_A0698_v1.md#cost-of-a-single-approximation-in-rank) and [C766](../../claims/Yin_C_A0766_v1.md#families-of-affiliated-matrices) in the fixed algebra.
In a product, \(R_XY+X_0R_Y\) costs at most the sum of the discarded ranks.
With this tolerance fixed, the norm of the retained part of a factor converging to zero can be made arbitrarily small against the fixed norm bound for the other factor.
The same reasoning applies on either side, with adjoints controlled by equality of the two support traces.

The polar factor of an affiliated unit is unitary.
After passing to the positive part, the same spectral projection bounds both outside factors by \(m\), giving the common compression bound \(m^2\).
Normalization gives the \(L^2\) bound.
For the converse construction the tail meets \(p_n\) increase to \(I\) by the summable complement traces.
Both \(p_n,p_m\) lie under \(e_{\max(n,m)}\), so the mixed compression has the claimed bound even when the original projections fail to commute.
The positive coefficients give a contraction with kernel \(\bigcap_n\ker p_n=0\).
The weighted norms sum to at most \(\sum_{n,m\ge1}2^{-n-m}=1\), and the square partial sums converge in measure to the affiliated product by continuity.
For a finite convex combination \(X\) the corresponding \(bXb\) is the same combination of \((agb)^*(agb)\).
Its trace bound gives a uniform tail estimate, which passes to boundedness in measure of \(X\) by the two fixed factors \(b^{-1}\).

### Closed convex hull and fixed point

Adjoint continuity and weak spectral convergence preserve positivity, and the mass of each open upper tail in a limit is at most the lower limit of its masses.
Thus the uniform bounds persist on \(\mathcal K\).
Every congruence by a group element permutes the orbit and extends to a homeomorphism of \(\mathcal K\).
Taking square roots of the orbit elements controls \(|A^{1/2}g|\) in measure.
Multiplication by \(A^{-1/2}\) and closure of the group under inversion give the two varying factors needed for the inverse orbit bound.

In (1) the congruences \(I\pm D\) are positive units, so \(D\) is a self-adjoint contraction with zero spectral mass at either endpoint.
Its spectrum may approach the endpoints.
The affiliated identity
\[
 \tfrac12\big((I+D)^{-1}+(I-D)^{-1}\big)-I
       =D^2(I-D^2)^{-1}\ge D^2
\]
still holds.
Congruence by \(B^{-1/2}\) gives a positive difference bounded above by the average of the two shifted resolvents, hence by \(\delta^{-1}I\).
The lower bound after taking the scaled trace is exactly \(\delta\|D B^{-1/2}\|_2^2\).
Thus the calculation related to [C863](../../claims/Yin_C_A0863_v1.md#two-means-and-the-stability-estimate) requires no trace of either unshifted inverse.
Continuity of \(F_\delta\) follows from the bounded continuous scalar function on the positive half-line.
Its orbit supremum is bounded by \(m\delta\) plus the uniform inverse tail above \(m\).
Convexity and continuity extend this estimate to the closed hull, so faithfulness excludes every nonzero kernel there.

At the midpoint of two minimizing terms the chosen translate has value at least \(\inf r-1/n\), while the two endpoint values are bounded above by their respective suprema.
Consequently (1) forces \(D_n B_n^{-1/2}\to0\) in \(L^2\), hence in measure.
The exact expression \(2B_n^{1/2}(D_n B_n^{-1/2})B_n\) for the translated difference has outside factors bounded in measure.
Undoing the congruence uses the same product estimate with \(g_n^{-1}\) and its adjoint.
This works for any pair of subsequences and proves the Cauchy assertion.
Completeness, closedness and lower semicontinuity of the supremum give a minimizer.
Constant sequences prove uniqueness, so invariance fixes the minimizer \(H\).
The affiliated unit \(H^{1/2}gH^{-1/2}\) has adjoint times itself equal to \(I\), which makes it a bounded unitary.

### Algebra images

Contractivity of a star representation gives necessity by the same cutoffs.
In the reverse direction, removing the two weights from the uniformly \(L^2\)-bounded image makes the unit ball image bounded in measure.
Scaling by numbers tending to zero gives continuity at zero and linearity gives uniform continuity.
The complete target and continuous operations give the unique continuous unital homomorphism on the completion.
Rescaling approximants into the unit ball preserves their norm limit.
For the weighted images, weak convergence of the laws of their moduli and testing against \(\min(t^2,R)\) before increasing \(R\) prove the lower semicontinuity used in [C864 (5)](../../claims/Yin_C_A0864_v1.md#reduction-to-a-positive-variable-in-the-commutant).
Thus a single pair of weights works on the full unitary image.

For each self-adjoint contraction the displayed unitary and its inverse average to that contraction.
The unitarized homomorphism therefore has bounded self-adjoint values on all self-adjoint elements by scaling, which gives the star property by linearity.
For two realizations \(\pi_1,\pi_2\), continuity after pulling back gives the same extension and \(T=S_2S_1^{-1}\) intertwines them.
For every unitary \(u\), \(\pi_1(u)^*T^*T\pi_1(u)=T^*T\).
The bounded resolvent then commutes with \(\pi_1(u)\), as do its spectral projections and the truncations of \(|T|\).
Cancellation of the affiliated unit \(|T|\) leaves the same polar unitary intertwining every \(u\), hence the entire algebra.

### Sources and limits

I checked [FK86, §§1.2 and 1.4–1.5, pp. 271–272](../../literature/pdf/FK86.pdf#page=4) for all affiliated operators at finite trace, the closed algebra operations and completeness.
The projection neighborhoods admit a countable base at zero by taking both tolerances equal to \(1/n\).
I checked [BHL21 v2, §3](../../literature/pdf/BHL21--arxiv-v2.pdf#page=24) and [Proposition 5.7(1),(5)](../../literature/pdf/BHL21--arxiv-v2.pdf#page=37).
For each sequence and its limit the polar factors and bounded spectral truncations generate a tracial subalgebra with separable \(L^2\) by density of the span of the star words.
[AP18, Proposition 2.6.7, p. 48](../../literature/pdf/AP18.pdf#page=54) supplies the separable representation.
The restricted trace preserves the spectral tails of differences and the scalar laws, which suffices for each application irrespective of the size of the group.
I accept these source statements at their indicated uses without a full review of their proofs.

I compared the rank, congruence and lower semicontinuity checks with [R649](Yin_R_A0649_v1.md#finding), [R718](Yin_R_A0718_v1.md#finding), [R819](Yin_R_A0819_v1.md#finding) and [R820](Yin_R_A0820_v1.md#finding) at those steps only.
[Mig14 v1, Theorem 3.4, pp. 3–4](../../literature/pdf/Mig14--arxiv-v1.pdf#page=3) concerns a uniform operator norm bound and serves as a comparison.
Its action \(a\mapsto hah^*\) gives the similarity by \(a^{-1/2}\), consistent with the correction in the source note.
Here the fixed point equation uses \(g^*H g=H\) and gives \(H^{1/2}\).

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0868_v1.md#statement) | All group and algebra criteria, equal weights, invariant positive unit, continuous extension and unitary uniqueness. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0868_v1.md#argument) | Whole proof, including arbitrary affiliated images, closure in measure, the midpoint estimate and the Cauchy argument. |
| [Finding](#finding) | [C766](../../claims/Yin_C_A0766_v1.md#families-of-affiliated-matrices) | Rank cuts and two-sided products in one finite tracial algebra. |
| [Finding](#finding) | [C864](../../claims/Yin_C_A0864_v1.md#reduction-to-a-positive-variable-in-the-commutant) | Lower semicontinuity at (5) for arbitrary sequences converging in measure. |
| [Finding](#finding) | [FK86](../literature/FK86/Yin_U001.md#measure-topology-interface) | Completeness and continuous algebra operations at finite trace. |
| [Finding](#finding) | [BHL21](../literature/BHL21/Yin_U001.md#separability-in-the-applications) | Sequential use of Proposition 5.7 for spectral probabilities and moduli. |
| [Finding](#finding) | [C863](../../claims/Yin_C_A0863_v1.md#two-means-and-the-stability-estimate) | Inversion of the two congruences at the shifted operators. |
| [Finding](#finding) | [Mig14](../literature/Mig14/readme.md#yin) | Bounded group comparison and convention for the power of the fixed point. |

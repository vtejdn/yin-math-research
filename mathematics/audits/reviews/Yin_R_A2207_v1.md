---
author: Yin
---

# Three columns, compression and conjugation in the descending subgroups

## Finding

At 2026-12-29T04:02 UTC I independently reviewed the whole statement and argument of [C2242 v1](../../claims/Yin_C_A2242_v1.md#statement) through its initial decision of 2026-12-29T04:00 UTC, Git blob `685e489ac116d095400e0b5131e45f7b8f5d6a9b`.
I was an isolated reviewing agent for Yin and took no part in developing the proof.
I read the proposal first, then the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the fixed inputs below at their stated uses, without proposer dialogue, defenses or prior review findings.
**The conditional obstruction holds as stated.**
I found no mathematical gap or missing substantive source at these interfaces.
I used the cited results at their selected scopes without a new audit of their full dependency chains.
The result concerns three classes in the second array and leaves existence of the infinite string and the full determinant questions open.

### The common small space and the coefficients

For each fixed level the Gram inequality halves the decay exponent at each step, up to fixed factors absorbed by decreasing the exponent.
The comparison for the stacked matrix transfers this bound, injectivity and divergence of the logarithm.
In a finite intersection the total trace loss is \(o(1/t)\), whereas the initial trace is of order \(1/t\).
For (6), the positive singular tail of \(V\) is decreasing and integrable, so its value at \(\delta t/2\) is \(o(1/t)\).
Killing the projection onto that tail after \(U\) costs at most this trace and leaves the kernel of \(V\) unrestricted.
On its orthogonal complement the remaining singular values exceed \(e^{-\delta t/2}\).
This permits cancellation of distinct labels since their difference reduces to \(1-g\) with \(g\) of infinite order and integrable logarithm on the circle.

The fixed numerical positions distinguish odd top labels from the even exterior ratios.
Every fixed right factor lies in \(H_\infty\), hence is even at every selected level.
With only one odd class, subtracting the two top blocks and cancelling the label difference would put the identity in \(\mathcal I\).
Thus the two moving classes are odd, and the exterior matrix is fixed.
The retained Gram labels generate \(H_j\) by its defining intersection, giving \(H_j=\langle K,g_j,h_j\rangle\) and normality under the stated normalization.

For the first hypothesis the coset compressions agree in each fixed Gram moment outside a vanishing fraction of positions.
The common norm bound and upper semicontinuity of the logarithm assigned zero at zero give the required lower bound on the limit integral.
This covers abelian groups by restricting to finitely generated supports and starting over the trivial group.
For the second hypothesis clearing denominators supplies C513 over \(\mathbb Q\) for the extension by a finite-index free abelian subgroup, followed by finite-index transfer.
Square Grams allow rectangular matrices under either hypothesis.
Consequently \(H_j/K\) cannot be virtually abelian, and (6) applied to \(C\) gives \(I-P\in\mathcal I\) and \(P\notin\mathcal I\).

### The positive tail after compression and lifting

The exterior blocks vanish on \(P\), so \(TP=XP\) and \(E_{H_j}(TXP)=E_{H_j}(T)XP\) gives (7).
Subgroup compression preserves strict positivity of the next Gram form on nonzero vectors.
Thus \(PX^2P\) is selfadjoint and \(P(I-X^2)P\) is injective on \(P\).
Multiplying on either side by \(P\) preserves the individual quotient cosets, justifying deletion of precisely the absent parts of \(X^2\).
For \(Y=I-X^2\) the identity \(PYP=PY-PY(I-P)\) uses only closure under bounded left multiplication and addition.
Projecting the common good space by \(P\) preserves dimension and enlarges the norm bound by at most two for large \(t\).
This gives mass at least \(c/t\) in the positive spectrum of \(PZP\) through \(2e^{-\delta t}\).

The lower equation for \(W\) places its first kernel coordinate in \(P\), where the compressed upper equation forces it to vanish.
For \(Q_M=\mathbf1_{(M,\infty)}(|(C^*)^\dagger|)\), intersect the low spectral space with \(\ker(Q_M(I-P)Z)\).
The dimension cost is at most \(\mathrm t(Q_M)\), arbitrarily small for each fixed \(t\).
Taking \(M\) sufficiently large retains at least half the dimension.
The lift is bounded below by its first coordinate and has image perpendicular to \(0\oplus\ker C^*\).
Applying \(W\) to the lift gives exactly \((PZP x,0)\), also when \(C=0\).
For a positive denominator \(D\) the new depth is \(s=\delta t-\log(2D)\), so (4) has lower limit at least \(c\delta/2\).
Right cosets preserve the trace on passing to the preimage of \(\langle S\rangle\).
The divergent logarithm there excludes a virtually abelian \(\langle S\rangle\).

### Inversion and the action on the coefficients

Equal or mutually inverse squares give a central cyclic subgroup with virtually cyclic quotient and hence a virtually abelian group.
All other product coincidences force commutation.
The inverse-closed support needs at least three products, so it contains a square and a mixed product.
A square inverse equal to a mixed product forces cyclicity, and inverse mixed products force mutually inverse squares.
Thus the retained square and mixed product square to one.
If both generators have fourth power one, the relations on \(x_i\) give \(x_2=x_0^{-1}\), \(x_3=x_1^{-1}\) and \([x_0,x_1]=1\), again giving virtual abelianness.
This leaves exactly (3), with no identity since two involutions generate a virtually cyclic group.

The missing square at one index gives \(F_{a,j}^2(P)P=0\) by multiplying its vanishing term on the left by \(s_{a,j}^{-2}\).
The double iterate therefore belongs to \(\mathcal I\).
If the ordered lists (9) agreed, (8) and cancellation would first put the common \(F_a(P)\) and then \(P\) in \(\mathcal I\).
Conjugating kernel projections uses just the indicated images of the labels and their ordered compositions.
This test keeps the original order even when (2) requires a swap.

For ordinary conjugation, equal right cosets give ratios \(g_jg_i^{-1},h_jh_i^{-1}\) with images in the proposed locally indicable subgroup.
C2239 applies on any three of these rows, forcing that finitely generated image to be trivial by finite abelianization.
This contradicts the test, in particular for central \(K\).
For abelian \(K\) of rational rank at most two the action embeds in the rational representation and factors through the quotient.
The matrix representing \(u\) squares to \(I\) or \(-I\) since the factor \(z^2+1\) of \(z^4-1\) is irreducible over \(\mathbb Q\).
Modulo scalar signs the two generators \(u,uv\) thus have order at most two.
The finite kernel preserves virtual cyclicity, giving the same contradiction.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2242_v1.md#statement) | All hypotheses and conclusions (1)–(4), the finite label test and the exclusions on each eligible infinite selection. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2242_v1.md#argument) | Whole proof including (5)–(9), both determinant hypotheses, the kernel and lifting estimates, inversion and conjugation. |
| [Finding](#finding) | [C2074](../../claims/Yin_C_A2074_v1.md#decision-reviewed-repeated-gram) | Signed identities, Gram constants, injectivity and initial spectral mass. |
| [Finding](#finding) | [C2075](../../claims/Yin_C_A2075_v1.md#decision-reviewed-subgroup-descent) | Descent, generation by retained labels, parity and uniform comparison of the Gram forms. |
| [Finding](#finding) | [C2236](../../claims/Yin_C_A2236_v1.md#decision-reviewed-common-band) | Second array, left coset choices, constant right factors and distinct ratios. |
| [Finding](#finding) | [C2239](../../claims/Yin_C_A2239_v1.md#decision-reviewed-ratio-subgroups) | Finite abelianization for the normalized subgroup of any three selected rows. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Rational determinant class for the locally indicable extension and finite-index transfer. |
| [Finding](#finding) | [C451](../../claims/Yin_C_A0451_v1.md#decision-reviewed-determinants-and-center) | Integral omitted-zero logarithmic bound for sofic groups. |
| [Finding](#finding) | [C695](../../claims/Yin_C_A0695_v1.md#decision-reviewed-amenable-edges) | Coset comparison for the locally proved virtually abelian quotient case. |

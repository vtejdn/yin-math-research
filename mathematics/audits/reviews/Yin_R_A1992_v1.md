---
author: Yin
---

# Independent review of three common coefficients under a dilation

## Finding

At 2026-12-27T05:12 UTC I found the full statement and argument of [C2025 v1 submitted at 2026-12-27T05:10 UTC](../../claims/Yin_C_A2025_v1.md#decision-initial) correct under the stated hypotheses.
I reviewed the submission for Yin in an isolated agent context and took no part in its development.
I formed my judgment from the fixed mathematics, the relevant Task contract and the mathematical inputs without drafts, development discussions, author defenses or prior findings on C2025.
I then checked the decisions and review coverage of the cited Claims at the uses below.

### Dilation, units and weights

After removal of the left factor, the exponent vectors are \(0,(1,0),(0,1)\).
The commutation exponent of two monomials with vectors \(u,v\) is \(u_1v_2-u_2v_1\), also for negative powers by inversion.
Taking the two differences from any vertex gives exponent \(1\) or \(-1\).
In particular \(SV=\theta VS,\ SW=\theta WS,\ WSW^{-1}=\theta^{-1}S\) for \(S=VW^{-1}\).
The nonzero eigenvalue exclusion of C1988 applies to \(S\), using the inverse conjugator whenever the dilation is less than one.
It then applies to \((1+S)W=V+W\), now known to be a unit, and to each single ratio.
Factoring out an occupied term thus proves invertibility in \(U\) for every nonzero list, including lists with just one entry.

If an element of \(\mathcal L\) is similar in \(U\) to a nontrivial positive multiple of itself, C1504 and the change of variable in its Brown potential give invariance of its Brown probability under that dilation.
The disjoint annuli between consecutive powers of the dilation greater than one have equal mass, hence zero mass.
This reasoning includes operators with kernel.
When \(t_i=0\) and \(\ell(F(t))\) is finite, \(F(t)^{-1}A_i\in\mathcal L\) is the inverse of the scaled single term or sum.
Its Brown probability is therefore \(\delta_0\), so \(1+sF(t)^{-1}A_i\) has logarithm zero for every \(s\).
This fills all missing positions without assuming a logarithmic inverse for any \(A_i\).

At a full list of finite logarithm, \(T_i=R_{-1}(V+W)\) belongs to \(\mathcal L\) by its expression through \(F(b)^{-1}\).
C1988 therefore supplies (5) with the weight at one.
The factor \(1+(z-1)T_i\) has logarithm \(p_i(b)\log|z|\) for \(z\ne0\), so successive changes reach all full lists.
Following any change in position \(i\) by one of modulus two and comparing with their product proves invariance of \(p_i\) under the first change, even for a phase.
For changes in distinct positions the absolute value of the right side of the displayed comparison in C2025 is at most \(\lvert\log|w|\rvert\), independent of \(z\).
Thus the other changes preserve \(p_i\) too.
Scaling the entire list by two gives total weight one since \(\tau(1)=1\).
The value at the all-ones vector and the separate changes by two uniquely recover \(c\) and all the weights.

### The three image modules

The commutation assertion in C1988 applies to \(S\) and then to every operator commuting with the sum.
Recovering \(W=(1+S)^{-1}(V+W)\) and \(V=SW\) shows that the idempotent commutes with both ratios.
Writing \(B_r=A_i^{-1}A_r\), we have \(P=B_0^{-1}B_1,\ Q=B_0^{-1}B_2\).
Hence each idempotent commutes with every other sum and therefore with every other idempotent, including those from different lists.

On the image of \(E_i(b)\), compression preserves products because the right factor preserves that image.
The inverses of commuting units also preserve it.
C1988 puts \(1+V+W=T_i^{-1}\) in the corner logarithmic ring, and the compressed \(T_j,T_k\) are there by closure under projection cuts.
Multiplication on the left by this restricted inverse recovers \(V,W\).
On the image of a further commuting product, one can again cut by the smaller range projection, and both conjugations by the ratios still act by units.
Thus each ratio has Brown probability \(\delta_0\) on every such nonzero corner.
For \(i\ne j\) a nonzero product \(E_i(b)E_j(b')\) would give both \(A_i^{-1}A_j\) and its inverse in that logarithmic ring.
The resulting finite logarithm contradicts the potential of \(\delta_0\) at zero.

For one list, applying the idempotents to a zero sum of image vectors proves directness.
The addition map from the external sum of their image modules has full initial support there, so polar decomposition gives final rank \(\sum p_i=1\).
The affiliated inverse of the modulus on its initial support makes the addition map onto \(U\), so the sum of the idempotents fixes the whole module.
Multiplication of the two identity decompositions for different lists now leaves \(E_i(b)E_i(b')\) equal to either factor.
This includes rank zero and rank one by faithfulness.

### Matrix evaluations

On a nonzero \(i\)-th range, \(V+W\) has Brown probability \(\delta_0\) and \(D_0\) has logarithm zero.
With normalized corner trace and summed matrix trace the first matrix factor contributes \(n\ell(D_0)=0\).
For invertible \(L_i\), the next constant factor contributes \(\log|\det L_i|\).
The remaining perturbation of the identity is
\[
 (L_i^{-1}L_j)\otimes V+(L_i^{-1}L_k)\otimes W .
\]
It lies in the matrix logarithmic ring and conjugation by \(I_n\otimes S\) scales it by \(\theta\).
The preceding dilation argument gives logarithm zero for the identity plus this perturbation, including when the perturbation has kernel.
Applying the calculation to \(L-zI_n\) gives equality of the two locally integrable potentials off the finite spectrum of \(L_i\).
Their distributional Laplacians agree, and the full potential formula then gives equality everywhere, including value \(-\infty\) at a singular evaluation.

For a word \(X_{a_1}\cdots X_{a_d}\) on input \(x\), the auxiliary equations \(y_0=x,\ y_r=X_{a_{d+1-r}}y_{r-1}\) recover the word in the correct order.
Using \(x\) directly for \(y_0\), the block on the new variables is unit lower triangular with polynomial inverse.
Block elimination uses unit triangular factors in the logarithmic ring, all of logarithm zero by the invariant-corner formula.
The Schur complement thus preserves the full logarithm even at a singular polynomial value.
Shifting only the original output by \(-zI_n\) gives the same conclusion for each shifted polynomial.
This yields the corner Brown measure with algebraic multiplicities by factoring the scalar characteristic determinant.
The argument uses no adjoints of the variables.

The addition map repeated on \(n\) coordinates intertwines the restricted polynomials with the global polynomial by invariance of the images.
Its inverse sends a column to the three columns obtained by applying the idempotents.
C1504 applies to both full supports with no logarithmic assumption on this inverse.
Thus the corner measures of mass \(n\) in normalized corner traces enter with factors \(p_i\), giving total mass \(n\).
Omitting zero corners avoids any product of zero with an infinite logarithm.
Finally \(F(t)=F(b)\sum_i(t_i/b_i)T_i\), and \(\ell(F(b))\) is finite.
This proves (2) also at zero entries, including \(t=0\), and identifies exactly which entries must occur.

### Bounded operators and integral coefficients

For \(T=T_i\) bounded take \(|z|>\max(1,\|T\|)\) and put \(H_t=1-tT/z,\ C_t=H_t^*H_t\).
The bound \(C_t\ge(1-\|T\|/|z|)^2 I\) on \([0,1]\) gives the integrable resolvent derivative bound of C1681 for this path.
Cyclicity gives
\[
 \tfrac12\tau(C_t^{-1}\dot C_t)
    =\operatorname{Re}\tau(H_t^{-1}\dot H_t)
    =-\operatorname{Re}\tau(H_t^{-1}T/z).
\]
The geometric series converges uniformly in norm on this interval.
Integrating and comparing Fourier coefficients with (5) gives \(\tau T=\tau(T^2)=p_i\).
Expanding the squared norm of \(T-T^*\) gives \(2(\|T\|_2^2-p_i)\).
Equality in the sum would make each \(T_i\) selfadjoint with spectral law supported on \(\{0,1\}\), hence a projection by faithfulness.
Injectivity would make each the identity, contradicting their sum.
Both operator sums in (4) consequently have trace greater than one.

The symmetry changes the full-list logarithm by permuting the variables and introducing fixed scalar multipliers, which affect only the constant term in the comparison of slopes.
Transitivity forces all weights to be \(1/3\).
With the canonical group trace, an inverse over \(\mathbb Z[1/m]G\) would be bounded, forcing finite logarithm and giving bounded \(T_i\) with identity coefficients in \(\mathbb Z[1/m]\).
These coefficients cannot equal \(1/3\) for \(3\nmid m\).

### Input coverage and limits

I checked the applied portions of C1988, C1504 and C1681 against [R1955](Yin_R_A1955_v1.md#finding), [R1463](Yin_R_A1463_v1.md#finding) and [R1641](Yin_R_A1641_v1.md#finding), respectively.
For C1681 only the bounded resolvent differentiation argument is needed.
I used the HS07 author-edition inspections in U001 and U002 for Lemmas 2.3–2.4, Propositions 2.5–2.6, Theorem 2.7 and Proposition 2.24 at statement and applicability depth without a fresh audit of the source proofs.
The difference test in C1983 (8), covered by [R1950](Yin_R_A1950_v1.md#finding), supplies the introductory comparison only.
Indeed the three difference lists each omit a different coordinate, so at least one omits a positive weight in the finite case.
This review establishes no integral realization of (1) and makes no completion judgment on [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract), whose omitted-zero logarithm agrees with the full one for the injective combinations here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2025 v1 submission](../../claims/Yin_C_A2025_v1.md#decision-initial) | Fixed proposal dated 2026-12-27T05:10 UTC and the uses of its five dependencies and one comparison. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2025_v1.md#statement) | All lists, the logarithmic dichotomy, weights and complementary ranges, polynomial matrices without adjoints, the strict norm bound and both operator comparisons in (4), and the group-ring obstruction. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2025_v1.md#argument) | Whole proof including the dilation, coefficient changes, commuting idempotents, corner restrictions, linearization, recombination, bounded moments and arithmetic. |
| [Finding](#finding) | [C1988 v1](../../claims/Yin_C_A1988_v1.md#decision-reviewed-dilation-resolvents) | Nonzero eigenvalue exclusion, the resolvent at minus one, its Brown weights and the commuting idempotent with logarithmic restriction on its image. |
| [Finding](#finding) | [C1504 v1](../../claims/Yin_C_A1504_v1.md#decision-reviewed-affiliated-similarity) | Arbitrary affiliated dilation similarities including noninjective matrix perturbations and the rectangular isomorphism adding image columns. |
| [Finding](#finding) | [C1681 v1](../../claims/Yin_C_A1681_v1.md#decision-reviewed-relative-logarithm) | Resolvent differentiation of the bounded positive logarithm under a uniform spectral lower bound and cyclicity in the trace. |
| [Finding](#finding) | [HS07 U001](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Ring and matrix operations, finite logarithm criterion, multiplicativity including zero determinant and summed traces. |
| [Finding](#finding) | [HS07 U002](../literature/HS07/Yin_U002.md#hs07-u002) | Full Brown potential, uniqueness from the distributional Laplacian and the triangular and direct sum formulas with corner weights. |
| [Finding](#finding) | [C1983 v1](../../claims/Yin_C_A1983_v1.md#three-entries-with-a-common-denominator) | Comparison only with the earlier exclusion of three simultaneous finite differences in (8). |

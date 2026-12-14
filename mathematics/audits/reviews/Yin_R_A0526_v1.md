---
author: Yin
---

# Independent review of affiliated sums on cosets and modular one-sided inverses

## Finding

At 2026-12-14T08:17 UTC I independently reviewed for Yin the entire [C581 v1 candidate](../../claims/Yin_C_A0581_v1.md#decision-initial) dated 2026-12-14T08:12 UTC.
Its unfiltered Git blob hash was `20631ba2a19eff15a2f7dd548f2d2d1d2de7d0a7`.
I worked in a separate agent context and took no part in developing the argument.
I received the fixed locator, hash and scope without development dialogue, author defenses or prior findings on the proof.
I formed my findings from the candidate, the two Task contracts and the necessary mathematical inputs before consulting the earlier project reviews and a format example.

The proof establishes (1)–(6) for the stated finite sums, including both alternatives for (5) at every modulus \(m\ge2\) and the obstruction at every positive error power.
I found no unresolved mathematical dependency.
I verified the missing reference for both applications of the structure theorem for finitely generated abelian groups.

### The two spectral cutoffs

On each right coset of a subgroup the left subgroup action is a copy of its regular action.
This preserves spectral projections, affiliated operations and the trace at the identity.
The polar decomposition of the affiliated column in the subgroup matrix algebra gives a contractive column with initial projection \(s(w_i)\).
The row of \(m_i\) unitaries has norm \(\sqrt{m_i}\), and the Fourier supports of \(g_{ia}c_{ia}P\) lie on disjoint cosets for fixed \(i\).
Thus (7) holds for the indicated subgroup projections, without an isometry assertion on arbitrary ambient projections.

For (8), \(\tau(P_iP_j)=\tau(P_iP_jP_i)\ge0\), and the Fourier inner product contains at most \(K\) terms, each bounded by \(\tau(P_i)\tau(P_j)\) by compression of the group unitaries.
For projections \(e,f\), the initial and final supports of \((I-e)f\) are \(f-(e\wedge f)\) and \((e\vee f)-e\), with equal traces.
This bounds the trace added by each join.
Since \(S_iJ_i=S_i\), the trace of \((S_i-J_i)^2\) is at most the sum of the ordered cross terms in \(\tau(S_i^2)\).
Compressing \(J_i\le 2S_i+(S_i-J_i)^2\) by \(P_i\) and adding the cost of joining \(P_B\) gives (9) without commutation.

For either \(E=P_i\) or \(E=Q_i\), the affiliated product \(F_i(I-E)\) has norm at most \(At\).
For \(Q_i\), right multiplication first restricts every other summand and \(B\) to its bounded part.
The bounded multiplier \(R_i|F_i|^\dagger V_i^*\) gives \(R_i(I-E)\) with norm at most \(1/4\).
Taking adjoints and summing the two error bounds on the right support \(R_i\) yields \(\|Q_iP_iR_i\|_2\ge\sqrt{\tau(R_i)}/2\), proving (10).

For the reverse comparison the two terms in \(U_iP_i'\) land in the orthogonal ranges of \(V_i(s(|F_i|)-R_i)V_i^*\) and \(V_iR_iV_i^*\).
The first has squared \(L^2\) norm at most \(\tau(P_i')/4\) by the two thresholds.
The second is the product of a projection of trace \(\tau(R_i)\) on the left with \(U_iP_i'\) on the right, so its squared \(L^2\) norm is at most \(m_i\tau(R_i)\).
Consequently (7), (10) and (9) give
\[
 \tau(P_i')\le \frac{16m_i}{3}\bigl(3KT(t)^2+n_B(t)\bigr).
\]
Summation gives (11) since \(K\ge1\), also for a single subgroup or a zero column.

### Tails and cosets

Normality of the finite trace gives \(T(t)\to0\).
With \(a=8A\), the change of variables contributes \(a^p\), so the chosen cutoff absorbs half the unknown integral on every finite interval before passing to the limit.
For \(p=0\) the weight is \(dt/t\) above one and measures exactly the positive logarithm.
For \(p>0\) the part below one is finite.
The contraction \(c_{ia}\) gives \(n_{f_{ia}}(t)\le n_{w_i}(t)\) by restriction to \(I-P_i\).
Conversely the sum has norm at most \(d\cdot t\) on the intersection of the low spectral subspaces of the \(d\) terms.
The projection dimension formula bounds its complementary trace by the sum of the tails, giving the converse even for \(p<1\).

Bounded \(B\) now gives square-integrable coefficients.
Compression of \(g_{ia}^{-1}B\) to \(\ell^2(H_i)\) selects the subgroup coefficients and is bounded.
The discrepancy with \(f_{ia}\) is supported on a finite set, since cosets meeting at \(x\) intersect in \(x(H_i\cap H_j)\).
This proves boundedness and the sharper support statement (2), including \(B=0\).

For (12) the nonzero block of a translation \(h\) from \(sK\) to \(s'K\) is left multiplication by \((s')^{-1}hs\).
The identity column of \(\sum_s s x_s\) has entries \(x_s\) because the identity summand reduces each \(x_s\in U_K\).
For a difference \(y\) with zero column, the bounded transform \((1+yy^*)^{-1/2}y\) still has zero column and kills every right translate of \(\delta_e\).
The multiplier is an affiliated unit.
This proves uniqueness and reconstruction for arbitrary finite index, extending the column argument of C382 v8 beyond its normal subgroup setting.

Intersecting finitely many commensurate subgroups gives finite index in each, and refinement puts every new coset inside its original coset.
Only the merged coefficients are constrained when cancellation occurs on equal cosets.
Keeping \(J\) separate gives (3) after conjugation by the right labels, with coincident finite subgroups absorbable into the finite term.
Every infinite subgroup of a virtually cyclic group has finite index, by intersection with a cyclic subgroup of finite index.
For (4) unimodular conjugation preserves the gcd of the entries of \(E_{21}\).
Thus the nonzero exponents have equal absolute values before cancellation over the integers, and reduction modulo three would give \(E_{21}=\pm E_{12}\).
Two elements of \(H\cap vTw\) have quotient in \(H\cap w^{-1}Tw\) in the order \(x^{-1}y\), giving the asserted count without a common subgroup condition on the outer labels.

### Reduction of Laurent fractions

A finite-index subgroup of a finitely generated group is finitely generated by the corrections obtained by following the finitely many cosets under the generators and their inverses.
For an abelian subgroup of finite index the free summands then give a free abelian subgroup of finite index.
The coset matrix over this subgroup respects multiplication and reduction even without normality.
Invertibility modulo \(m\) makes its determinant a unit after reduction, so the integral Laurent determinant is nonzero.
On the torus, outside the null set of a nonzero coefficient polynomial, the remaining variable gives only finitely many zeros.
Induction and integration give almost everywhere invertibility, also valid for rank zero by the constant determinant.
The inverse in the affiliated algebra therefore exists and its coset entries come from the adjugate divided by this determinant.
Reading the first column in each block commutes with the indicated reduction of these fractions.

For each class of right conjugates use \(cL_0c^{-1}\) in \(H_i\).
The resulting term \(bsc(c^{-1}q_s c)\) has its coefficient on the right over \(L_0\).
Changing representatives multiplies by a monomial and using a common denominator preserves invertibility modulo \(m\).
By (2) the combined fractions are Laurent polynomials over \(\mathbb C\).
Their finite coefficient systems have full column rank over \(\mathbb Q\) by injectivity of multiplication by the nonzero denominator.
If any coefficient had a denominator divisible by a prime \(p\mid m\), multiplication by the smallest positive power of \(p\) clearing those factors would leave a nonzero residue annihilated by a unit.
Hence every coefficient reduces modulo the full \(m\), and the finite equality reduces to (5).
Taking adjoints reverses the order and inverts the labels, giving the corresponding left-label test.

### Periodic subsets and the second reduction

The normal core of the free abelian subgroup has finite index and remains free abelian.
Inside each translate of this core \(L\), a nonzero difference in \(L/(U+V)\) survives modulo some \(n\), by a nonzero free coordinate or by choosing a multiple of the order of the finite summand.
Taking a common multiple preserves separation for every pair, and \(nL\) is normal in \(K\).
In the extension step, intersecting old fibres with the next coset gives finite unions of subgroup cosets, and the original finite prescriptions are included at each step.
The two disjoint level sets can thus be separated without a finite quotient of \(G\).

Absolute summability makes the pushforward to each finite quotient multiplicative and allows the complex equality to be summed against the chosen function.
The finite regular matrix has determinant prime to \(m\) because it has a modular inverse.
Its inverse columns at the identity give rational fibre sums with denominators prime to \(m\) and with the required reductions.
The maps \(x\mapsto bxc\) pull periodic sets back to periodic sets.
Thus each weighted sum reduces, even though no reduction of individual infinite series coefficients is needed.
Separating one nonzero modular coefficient from all others contradicts the zero complex sum.

### Forward errors and scope

For \(A=XY\), \(X(YA^{-1})=I\) forces full final support for \(X\).
The finite faithful sum trace and polar decomposition give full initial support and hence \(YA^{-1}X=I\).
For \(Z=I-XY\), multiplication in the stated order gives \(XY_j=(I-Z)\sum_{l=0}^{j-1}Z^l=I-Z^j\) and \(\bar Y_j=\bar Y\).
The right labels in (5) are still those of \(X\).
If \(\bar Y\bar X\ne I\), both tests fail separately for every \(j\ge1\) and every finitely generated virtually abelian subgroup containing \(\operatorname{supp}(Z^j)\).
This excludes even an empty or virtually cyclic error support and proves (6).

The comparison with [C382 v4](../../claims/Yin_C_A0382_v4.md#remaining-interface-and-stopping-boundary) concerns the cyclic expression with arbitrary outer supports, already covered by (3) of C382 v8.
The [powers in C465](../../claims/Yin_C_A0465_v1.md#prime-powers-on-the-original-group) and the one-sided inverse in C434 motivate the question.
The proof assumes no existence theorem for a modular counterexample.
It gives no general growth rate for the supports, unrestricted division-closure descent, complex rank integrality or determinant-class bound.

### Sources

I checked the cited project interfaces directly and compared them with the earlier findings listed below.
I reused the recorded finite tracial and subgroup foundations without reauditing the original proofs.
I visually checked the retained Springer printing of [Hungerford, Algebra](../../literature/pdf/Hun74.pdf#page=102), Chapter II, §2, Theorem 2.1, printed p. 76, PDF p. 102.
I accept its decomposition of finitely generated abelian groups into finitely many cyclic summands for both the free subgroup of finite index and separation in the abelian quotient.
This verifies the statement and its applicability without auditing the book's proof.
The candidate names the theorem without the locator, which should accompany the accepted decision.
I found no other outstanding source issue for these uses.
I did not assess novelty or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0581_v1.md#decision-initial) | Open decision of 2026-12-14T08:12 UTC and all selected interfaces. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0581_v1.md#statement) | All integrability, boundedness, support, cyclic and modular assertions including every error power. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0581_v1.md#argument) | Whole argument for (1)–(12), including the cutoff constants, both reductions and scope of the applications. |
| [Finding](#finding) | [C373 v3](../../claims/Yin_C_A0373_v3.md#decision-reviewed-subgroup-division-criterion) | Actual subgroup inclusion and supports as in [R275](Yin_R_A0275_v1.md#exact-one-sided-criterion-over-the-actual-subgroup-division-ring). |
| [Finding](#finding) | [C382 v2](../../claims/Yin_C_A0382_v2.md#decision-reviewed-tower-boundaries) | Arbitrary finite-index matrix representation as in [R322](Yin_R_A0322_v1.md#whole-finding), without division closure. |
| [Finding](#finding) | [C382 v8](../../claims/Yin_C_A0382_v8.md#decision-reviewed-quotient-components) | First-column proof and prior cyclic conclusion in [R333](Yin_R_A0333_v1.md#whole-finding), with the nonnormal extension checked above. |
| [Finding](#finding) | [C382 v3](../../claims/Yin_C_A0382_v3.md#decision-reviewed-opposite-root-descent) | Primitive matrices and opposite-root intersections as in [R326](Yin_R_A0326_v1.md#whole-opposite-root-finding). |
| [Finding](#finding) | [C434](../../claims/Yin_C_A0434_v1.md#decision-reviewed-rational-determinants) | The order of the modular one-sided inverse from [R376](Yin_R_A0376_v1.md#rational-determinants), for motivation only. |
| [Finding](#finding) | [Hun74, II.2.1](../../literature/pdf/Hun74.pdf#page=102) | Finitely generated abelian structure theorem at both uses. |
| [Finding](#finding) | [AP18](../literature/Miy26/Yin_U004.md#miy26-u004) | Theorems 7.2.8 and 7.3.2 of the inspected draft for affiliated operations and square-integrable vectors. |
| [Finding](#finding) | [MSY23](../literature/MSY23/Yin_U004.md#msy23-u004) | Section 5.1 foundations, matrix amplification, polar supports and affiliated invertibility. |
| [Finding](#finding) | [Lin93](../literature/Lin93/Yin_U001.md#routine-lemmas-and-induction) | Section 2 subgroup embeddings only. |
| [Finding](#finding) | [A0001](../../tasks/Yin_T_A0001_v1.md#contract) | Complex coefficients and the scope of the cyclic application. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Difference between a modular support restriction and the determinant lower bounds. |

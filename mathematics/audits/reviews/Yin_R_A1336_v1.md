---
author: Yin
---
# Simultaneous integral sign equations and the half-rank norm bound

## Finding

At 2026-12-23T08:39 UTC I completed an initial independent mathematical review for Yin of [C1380 v1 through its initial decision](../../claims/Yin_C_A1380_v1.md#decision-initial) dated 2026-12-23T08:33 UTC.
I worked in an isolated agent context and took no part in developing the proof.
I read the submission, checked the full argument against its conclusions and inspected the inputs at the uses below.
I received no proposer discussion, author defenses or prior findings on this submission.
I find all the stated conclusions and the discussion of their limits mathematically valid.

### Divisibility and simultaneous equations

Taking \(b=W\) in the definition of \(M\) gives \(W^\chi W=0\).
If only the identity attained the minimum valuation of a nonzero \(W\), scaling and reduction would give a nonzero scalar with square zero.
At a prime above two I checked the adaptation of [C1377](../../claims/Yin_C_A1377_v1.md#the-two-determinant-series) to the local ring itself.
Each primitive return order is odd and hence a unit, so the coefficient recursion for its root works in this ring without completeness.
After scaling to minimum valuation zero, the identity \(D_W(t)^2=D_{W_+}(2t)\) holds in the formal power series ring over the fraction field.
For \(D_W-1\ne0\) the minimum coefficient valuation \(\delta\) is attained and the square has minimum \(2\delta\) by reduction.
Cancellation of the linear terms gives \(2\delta\ge\min(2e,e+\delta)\), hence \(\delta\ge e=v(2)\).
The linear coefficient therefore gives the entire factor two, including ramification, and vanishes if \(D_W=1\).
At all other primes two is a unit, so the local inequalities give (11) by ideal membership, also for \(W=0\).

The right ideal property gives \(x_i r y_j\in U\), and its twist kills \(U\) through the last factor \(y_j^\chi\).
With \(r=g^{-1}\), cyclic permutation in the identity coefficient yields exactly the coefficient at \(g\) of (2).
The finite factors leave only finitely many summands even for arbitrary \(f\).
The common integral solution makes each indicated matrix for \(c\) the identity modulo every prime above two, proving nonsingularity.
When all \(y_j\) vanish, testing against \(1\in U\) gives \(M=0\) and there is no further restriction.

### Extension and prescribed values

The separate denominator clearings give a map to a product of copies of \(\mathcal O\) for any number of rows.
The countability of \(H\) permits an enumeration of generators of the image \(N\).
On each finite-dimensional span the coordinate functionals span its dual, so finite coordinate restriction embeds \(N_j\) into a finite free module.
Noetherianity gives finite generation, and intersecting the preceding span with \(N_j\) gives exactly \(N_{j-1}\).
Thus each nonzero quotient embeds as a finitely generated submodule of \(K\), a fractional ideal.
Localization of its inverse uses only the finite generating set and each local ideal is principal, giving \(JJ^{-1}=\mathcal O\).
The displayed lift is linear over \(\mathcal O\) since \(w b_l\in\mathcal O\), and its image in the quotient is \(w\sum_l a_l b_l=w\).
Under \(S\) the lifted quotient maps isomorphically to a complement of \(N_{j-1}\), so the sections agree on all earlier stages, including zero increments.
Every element uses finitely many generators, and the union of sections gives the claimed retraction.

For finite \(E\) the projection onto \(T(K[E])\) depends on finitely many coordinates, so the equations for \(P\) still have finite rows.
Applying (4) to all scalar multiples on the intersection forces (5), which makes the value of \(\varphi\) independent of the decomposition.
For an integral sum \(W+b\), adding its prescribed integral coordinate contribution to (4) gives exactly \(\varphi(W+b)\).
The extended functional recovers \(f_{g^{-1}}\) after division by \(d\), and clearing denominators of each finite input gives (1) and (3), including \(f_1=0\).
Summing on the complement of \(E\) proves necessity, and (11) supplies the case \(E=\{1\}\), \(d=1\).
For finite \(E\), the annihilator of the restricted kernel is spanned by the restricted rows.
Subtracting a finite combination of these rows from the functional in (5) leaves a finitely supported functional vanishing on \(K[E]\) with unchanged values on \(M\), so a single denominator suffices.

### Disjoint translates

Since \(D\ne\varnothing\), disjointness of the output sets \(DBh\) also separates the input sets \(Bh\).
The translated left inverses recover each block on \(K[E]\) and give zero on \(M\).
For finite \(W\) only finitely many output blocks meet the support of \(zW\), and each row of \(Q\) uses only finitely many inputs.
Thus \(\ker(T\circ(\mathrm{id}-Q))=M+K[E]\), so the extension applies.
For \(W\in M\) integral off \(E\), all contributions on \(DBh\) in \(qzW=0\) from outside \(Bh\) are integral.
The same minor works on every translate, giving \(dW\in\mathcal O[H]\) by the adjugate and then (4) by (11) for \(dW\).
An injective normalized reduction allows a unit minor separately at each prime and block, yielding integrality everywhere.
On an infinite cyclic subgroup the nonzero coset components act by nonzero Laurent polynomials in separate left cosets, also after normalized reduction.
The singleton case needs only one nonzero coefficient.

Maximality forces \(DBg\cap DBh\ne\varnothing\) for some selected \(h\) at each \(g\), giving (7) after inversion since \(\Gamma\subseteq E\).
For variable blocks each finite stage excludes finitely many translates, and the family of eligible finite subsets is countable.
After this construction the second enumeration makes every \(Dg\) meet \(DE\), giving the stated cover on inversion.
The block argument still uses only finitely many coordinates per row with no uniform bound required on the block sizes.
Taking the inverse of the finite subset before adjoining \(1\) gives the claimed left translates of zeros.

### Finite vectors and square-summable solutions

The hypotheses match the least-support case of [C1092](../../claims/Yin_C_A1092_v1.md#the-least-support-argument), where orthogonality and the full rank of the smaller parity parts give complementary range projections of trace \(1/2\).
The normalized rectangle on the inverse support and support is minimal for all coefficient choices, since shrinking either side gives a smaller left factor directly or after adjunction.
This verifies the [C103](../../claims/Yin_C_A0103_v1.md#statement) hypothesis used in C1377 to obtain the number field, which remains finite after adjoining conjugates.
The kernel of \((x^\chi)^*\) is \(A\), and right invariance turns membership of a finite vector into \(\pi b=b\) as operators.
Testing \(W^\chi\) on \(x\) gives \(W x^\chi=0\) after twisting and thus \(W=W\pi\).
Conversely this right support implies \(W^\chi\pi=0\), giving precisely (8) together with the left support.
The products \(a'rb^*\) have both supports, and cyclicity gives (9) first over \(K\).
Elimination on each finite support commutes with extension to \(\mathbb C\), so sesquilinearity covers all finite vectors.
The minimum support bound of [C1357](../../claims/Yin_C_A1357_v1.md#finite-vectors-and-restrictions) excludes a kernel vector on fewer than \(m\) columns.
Since \(m\ge2\) and \(H\) is torsion-free, it contains an infinite cyclic subgroup.

For \(v=f-1/2\), the kernel of \(x^*\) and commutation of left and right actions give \((\pi v)x=0\).
Applying the adjoint involution gives \(x^*(\pi v)^*=0\), so \(\pi(\pi v)^*=0\) and hence \((\pi v)\pi=0\).
Both projection actions are bounded on \(\ell^2(H)\), so the trace identity for finite approximants passes to the identity coefficient of the limit.
Thus \(\tau(\pi f)=1/4\), and oddness of \(u\) and \(f_1=0\) give \(\tau(u f_-)=1/2\).
This is the inner product against the unit vector \(u\delta_1\) by selfadjointness, and its positive real value fixes the equality multiple to \(1/2\).
The indicated example works since \(ux=x\) and \(\tau(u)=0\).
For nonzero \(d f_g\) the integral norm has absolute value at least one, so one of the finitely many embeddings attains the claimed bound infinitely often on infinite support.
The argument neither controls all remaining coefficients nor implies positivity or a contradiction to the sign case.

### Source completeness

I found no unresolved mathematical source dependency.
I checked the statements of the Stacks Project [Lemma 10.161.8](https://stacks.math.columbia.edu/tag/032L) and [Lemma 10.120.17](https://stacks.math.columbia.edu/tag/034X).
The extension of \(\mathbb Q\) is finite separable and \(\mathbb Z\) is normal and Noetherian.
The resulting finite integral closure is normal and Noetherian, and the minimal polynomial argument shows that the quotient by any nonzero prime is a finite domain.
This verifies the dimension condition for the discrete valuation rings and agrees with [C472](../../claims/Yin_C_A0472_v1.md#the-affine-chart-and-the-denominator-ideal).
I accepted these two external lemmas at the statement level without re-auditing their proofs.
I checked the relevant arguments and the applicable coverage in [R1333](Yin_R_A1333_v1.md#finding), [R413](Yin_R_A0413_v1.md#finding), [R1049](Yin_R_A1049_v1.md#finding), [R1312](Yin_R_A1312_v1.md#finding) and [R139](Yin_R_A0139_v1.md#whole-finding).
I did not re-audit the entire dependency trees of those results.

For attribution, the integer case of the image argument has a classical precedent absent from the submitted text.
The [BI01 source note](../literature/BI01/readme.md#yin) verifies that Blass and Irwin, *Free subgroups of the Baer–Specker group*, author manuscript, page 1, attribute freeness of countable subgroups of \(\mathbb Z^{\mathbb N}\) to Baer.
A countable subgroup of a larger product is separated by countably many coordinates, choosing one for each nonzero element.
This comparison covers the integer case, while the submission proves the required splitting over \(\mathcal O\) directly.
I used the recorded source inspection for this attribution only.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Initial decision](../../claims/Yin_C_A1380_v1.md#decision-initial) | Fixed submission and its selected inputs at 2026-12-23T08:33 UTC. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1380_v1.md#statement) | All hypotheses and conclusions (1)–(10), including both interpolation settings and the sharp norm bound. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1380_v1.md#argument) | Whole proof including (11), the countable splitting, finite and infinite prescriptions, corner identities and square-summable compression. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_A1380_v1.md#scope-for-the-zero-divisor-question) | Support, positivity and the outstanding sign and zero-divisor questions. |
| [Finding](#finding) | [C1377 initial](../../claims/Yin_C_A1377_v1.md#decision-initial) | Formal determinant calculation over local rings and the algebraic field argument. |
| [Finding](#finding) | [C1377 reviewed](../../claims/Yin_C_A1377_v1.md#decision-reviewed-sign-divisibility) | Accepted divisibility at two and half-rank coefficient field at the unchanged arguments. |
| [Finding](#finding) | [Ring of integers](../../claims/Yin_C_A1380_v1.md#divisibility-for-the-whole-space) | Stacks Project Tags 032L and 034X, exact hypotheses and local application. |
| [Finding](#finding) | [C472](../../claims/Yin_C_A0472_v1.md#decision-reviewed-summed-proximity) | Local inversion and ring of integers facts only. |
| [Finding](#finding) | [C1092](../../claims/Yin_C_A1092_v1.md#decision-reviewed-exact-products) | Least support, finite kernel criterion, complementary projections and their traces. |
| [Finding](#finding) | [C1357](../../claims/Yin_C_A1357_v1.md#decision-reviewed-exterior-ranks) | Minimum support in the range space, applied to injectivity on small sets. |
| [Finding](#finding) | [C103](../../claims/Yin_C_A0103_v1.md#decision-minimal-support-degree) | Geometric minimality and algebraicity of normalized factors used through C1377. |
| [Finding](#finding) | [BI01](../literature/BI01/readme.md#yin) | Recorded page 1 attribution for the integer special case only. |

---
author: Yin
---

# Independent review of additive cancellation on two families of subgroup cosets

## Finding

At 2026-12-26T09:49 UTC I independently reviewed the full statement and argument of [C1934 v1](../../claims/Yin_C_A1934_v1.md#decision-initial), dated 2026-12-26T09:47 UTC.
I was the isolated reviewing agent for Yin and took no part in developing the proof.
I formed my mathematical judgment from the fixed text, the relevant Task contracts and the mathematical inputs before checking the selected dependency decisions and their review coverage.
I used no development discussion, drafts, strategy records or previous verdict on this claim.
I find the statement correct and the proof complete at its stated scope, including the auxiliary cover, the mixed kernels, the retractions and the ordered exact relations.

### Translation and fixed points

All the group inclusions preserve the regular trace and spectral laws by decomposition into right cosets, including in the auxiliary groups with torsion.
Thus completeness in measure makes each embedded affiliated algebra closed.
If \(Q\) is a positive affiliated unit and \(p\) a diagonal block projection, a kernel projection \(e\le p\) of \(pQp\) would satisfy \(eQe=0\), hence \(Q^{1/2}e=0\).
This proves invertibility in the affiliated corner for both compressions used in the proof.
For (1), \(A(Y)\operatorname{diag}(u,v)A(X)=A(Y+uXv^*)\operatorname{diag}(u,v)\).
The right diagonal unitary disappears in the positive product.
After conditional normalization, right division of the new upper right entry by \(vD_{22}v^*\) gives exactly \(Y+uD_{12}D_{22}^{-1}v^*\).
C1926 applies to the normalized matrix trace and to unbounded invertible congruences.
Its intersection property gives (2) since the matrix expectation acts entrywise.

For \(T X=uXv^*\), the right cutoff of \(TX\) at \(m\) equals \(uX\mathbf1_{[0,m]}(|X|)v^*\) because \(|TX|=v|X|v^*\).
Thus both eigenvalue signs pass to bounded cutoffs.
When the position used by \(T\) is absent from the smaller group, a label projecting to \(s\) stays in that group exactly when the left lamp agrees with the translate by \(s\) of the right lamp.
For products on distinct positions all these equalities must hold.
A fixed cutoff therefore vanishes off the required coset by the permutation of Fourier coefficients.
Translation to the subgroup followed by Fourier restriction and the measure limit gives the affiliated assertion.
The converse follows from commutation with the base lamp.
For (3) this puts \(Y=g_1^{-1}\delta_2 X\) over \(L_2\rtimes H_1\).
Both multiplying lamps of the translated equation belong there, and expectation restricts the copy of \(G\) to \(H_1\).
Equations (1) and (2) therefore give \(B\in g_1U_{H_1}\) with \(\delta_2 B=\delta_2X\).
The remainder is fixed by \(T_2\), and the reverse inclusion follows from commutation.
Continuity of the differences gives closedness.

### Auxiliary cover and exceptional points

The idempotent expansion of C1928 kills the product over all tuples on the simultaneous measure closures.
Each empty tuple can be removed since a fixed cutoff without its lamps then has empty support.
Neither argument requires the other tuples to be finite.
For a covered tuple, the product \(W\) omitting its factor has eigenvalue \(-1\) at every auxiliary involution since \(T(1-T)=-(1-T)\).
Its cutoffs are supported above the tuple by the fixed point test.
At each such label an auxiliary involution fixes the label, forcing that Fourier coefficient to equal its negative.
This proves removal even when different labels use different members of the cover.

Inside an infinite tuple translated to a subgroup \(H_0\), the nonempty intersections with the cover are cosets of subgroups of \(H_0\).
Intersect the finite-index subgroups to obtain \(P\), taking \(P=H_0\) for an empty family.
If the finite-index members missed a left \(P\)-coset, restricting the remaining cover to it and translating would cover \(P\) by finitely many cosets of infinite-index subgroups and singletons.
Indeed finite index in \(P\) of any restricted subgroup would imply finite index of the original subgroup in \(H_0\).
Since \(P\) is infinite this contradicts the coset covering lemma proved in C1129.
This also verifies the two-coset case, where a coset missing the identity misses its entire stabilizer subgroup.

For \(q\) auxiliary positions, expansion of their differences places \(Y\) on the first list of at most \(2^q\) translates.
If any tuples remain, the expansion of their product expresses \(Y\) on the second list using only nonempty subsets of these tuples.
The first list has no tuple lamps, so any common label must project into at least one of the remaining finite tuples.
This makes the common set finite, and C1928 (2) gives an actual finite Fourier sum.
Above the auxiliary union a fixed label has zero coefficient by the negative sign.
Elsewhere each auxiliary position changes a separate nonzero coordinate, giving \(2^q\) distinct lifts with coefficients \((-1)^{|S|}c_g\).
Thus subtracting the finite sum on the uncovered points removes the entire product of differences.
If there were no remaining tuples the product already vanished.
This proves the passage from the kernel to (4) and (7), and inclusion of the covering cosets among the tuples gives the equality in (5).

### Retraction and the two lists

In (8) the top block is the product of the row diagonal \(h_i^*\), the matrix \((w_i^k)_{i,k}\) and the column diagonal \(w^{-k}\), in that order.
The quotient of two distinct lamps has only infinite translation orbits, so the corresponding difference is invertible in the abelian affiliated algebra.
The Vandermonde determinant is a unit, also for the single column with \(k=0\).
Appending the last coordinate column now gives an invertible block triangular matrix whose positive product is \(P(X)\).
The identity \(u h_i=h_i u_i\) gives \(\iota_k(h_i)^*\iota_k(u)^*=u_i^*\iota_k(h_i)^*\).
It cancels the top diagonal action in the proposed transformation, leaving the bottom entry \(\sum_i y_i^*\iota_k(h_i)^*+v\iota_k(X)^*\iota_k(u)^*\).
The last matrix unit is fixed under congruence since \(v\) is unitary.
The normalized blocks give
\[
 (UDU^*)^{-1}(UDU^*y+Ubv^*)=y+UD^{-1}bv^*.
\]
The sign change at zero kills the off-diagonal block, so (8) fixes the target pointwise.
For (9), \(B\cap(L\rtimes\Gamma_0)=B\cap\Gamma_0\) inside the extension, and the subgroup expectation restricts accordingly.
This proves the required range property without taking any expectation of an unbounded entry.

For (10), \(\Gamma/B=G/H\) equivariantly, with the extra lamps acting trivially.
C1931 (13) with \(D=B\) and index one therefore gives zero distance at one scale, and closedness from its (8) puts \(W\) in the exact sum.
Equation (8) of C1934 applies because the right lamp and all conjugated left lamps belong to \(B\).
By (9) the retracted term has coefficients in \(U_H\), and its complement is fixed at the extra position.

For several \(K\)-cosets, at each replacement the product omitting that position still uses none of its old lamps.
Its invariance puts it over the preimage of \(k_jK\), even in the presence of the previously introduced cyclic lamps.
The new base lamp commutes with the preimage of \(K\), and \(k_j v k_j^{-1}=u_j\).
This proves invariance for the new map without assuming independence of the new maps.
The remaining \(H\)-positions still give (10) with \(B=L\rtimes H\).
Normality of \(L\) gives both module actions on \(\mathcal A\), since left multiplication by \(z\in U_L\) replaces the coefficient at \(h_i\) by its product on the left with \(h_i^{-1}zh_i\in U_L\).
Right multiplication by \(v\) commutes with all left coefficients.
The invertible differences of the \(u_j\) therefore permit polynomial interpolation at \(R_v\), giving \(\sum_jX_j=X\) and \((1-T_j)X_j=d_j^{-1}Wv^{-1}\in\mathcal A\).
Translation covariance gives \((1-T_j)(X_j-R(X_j))=0\) separately for each \(j\).
Above \(s\notin k_jK\), iteration adds successive multiples of the nonzero lamp difference at \(k_jK\) and \(sK\).
A constant square-summable coefficient on that orbit is zero.
The cutoff argument gives membership in \(k_jU_{L\rtimes K}\) even with the new lamps present.

### Descent, refinement and exact cancellation

In the extension by two copies, all nonempty cross intersections are cosets of \(p^{-1}(H\cap K)\).
Hence C1931 (2) gives \(A_1-A_2\in\mathcal C\), with C1928 (2) giving zero in the empty case.
The swap fixes the representatives and permutes the auxiliary lamps while fixing the base one, so uniqueness of the conditional normalization gives the asserted equivariance.
Applying (8) with translation \(A_1-A_2\) gives \(R_{\mathcal C}(A_1)-R_{\mathcal C}(A_2)=A_1-A_2\).
By (9) the two equal remainders lie in the respective single-copy algebras.
Their bounded right cutoffs have support in both groups, hence in \(G\), proving descent in measure.
Subtracting the common correction on one side and adding it on the other preserves both sums.
The extra singleton list \(G\) cuts their cosets down to exactly \(h_iH\) and \(k_jK\), respectively, so C1931 (2) gives the claimed coefficients in \(G\).
The individual fixed point tests give the converse kernel inclusion.

Within each infinite commensurability class the intersection of its finite family of stabilizers has finite index in every member.
C581 (12) expands each space over that subgroup without normality.
With just one class the second auxiliary list may repeat one coset of the first.
When all tuples are finite C1928 applies directly.
Each uncovered point belongs to an actual tuple, and every tuple space lies in every list sum.
These inclusions prove (11), including measure closedness for a single list.
Adjoints interchange the two stabilizer conventions and preserve convergence in measure.
Finite matrix entries are obtained by continuous corner maps, and reassembly uses a finite sum.

In (12), adding \(z_{1t}\) to \(x_t\) leaves a zero sum on the remaining positions and keeps each input on its own coset.
The reverse sign \(z_{t1}=-z_{1t}\) restores the original \(x_t\).
The last term vanishes, and the adjoint choice can be made anew at each stage.
Three positions have at most two later intersections, and for four one may start at an endpoint of the finite or empty pair.
Summation over the first representation cancels its internal pairs, leaving just the cross intersections.

### Inputs and limits

I checked the selected proofs at the uses below and their independent coverage in [R1892](Yin_R_A1892_v1.md#finding), [R275](Yin_R_A0275_v1.md#exact-one-sided-criterion-over-the-actual-subgroup-division-ring), [R1894](Yin_R_A1894_v1.md#finding), [R1897](Yin_R_A1897_v1.md#finding), [R1081](Yin_R_A1081_v1.md#finding) and [R526](Yin_R_A0526_v1.md#finding).
I accept FK86 §§1.2 and 1.4–1.5 at the recorded finite trace scope without reauditing the foundational proofs.
The coset covering argument is proved locally in C1129, with the attribution to B. H. Neumann checked in R1081 through Lettl and Sun, Theorem 1.1.
I found no missing source at the substantive uses reviewed.

For C1930 the terms \(g_i a_i R a_{i'}^*g_{i'}^{-1}\) lie on \(g_i Lg_{i'}^{-1}\), and likewise on the other side.
For C763 each output coset \(Hg\) can be tested against the others, with \((Hg\cap Lh)g^{-1}=(H\cap L)ug^{-1}\) for \(u\) in the intersection.
These are applications of the splitting under the stated hypotheses.
The argument leaves the logarithmic estimates of [A0006](../../tasks/Yin_T_A0006_v2.md#contract) and the rationality criterion of [A0003](../../tasks/Yin_T_A0003_v3.md#contract) unresolved.
For three unrestricted directions the same translation step would require a retraction onto a sum with two different right stabilizers, beyond (8)–(9).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1934 v1 proposal](../../claims/Yin_C_A1934_v1.md#decision-initial) | Fixed selection of 2026-12-26T09:47 UTC and the roles of the inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1934_v1.md#statement) | All class, list and closure quantifiers, either stabilizer convention, auxiliary cover, mixed kernels, translation, retraction and exact relations. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1934_v1.md#argument) | Whole proof (1)–(12), including cutoff covariance, removal, interpolation, two copies, descent, ordered elimination, applications and limits. |
| [Finding](#finding) | [C1926](../../claims/Yin_C_A1926_v1.md#decision-reviewed-conditional-product) | Existence and uniqueness for positive affiliated units, congruence covariance, matrix intersections and subgroup expectations. |
| [Finding](#finding) | [C373 v3](../../claims/Yin_C_A0373_v3.md#decision-reviewed-subgroup-division-criterion) | Actual subgroup inclusions and preservation of spectral laws without a division assumption. |
| [Finding](#finding) | [C1928](../../claims/Yin_C_A1928_v1.md#decision-reviewed-finite-common-support) | Independent tuple lamps, removal of empty tuples, finite or empty common support and Fourier restriction. |
| [Finding](#finding) | [C1931](../../claims/Yin_C_A1931_v1.md#decision-reviewed-common-direction) | Vandermonde separation, closedness, the zero case of (13) and the exact intersections in (2) with one common subgroup. |
| [Finding](#finding) | [C1129](../../claims/Yin_C_A1129_v1.md#decision-reviewed-triangular-tests) | The coset covering lemma applied inside a finite-index subgroup of an infinite tuple stabilizer. |
| [Finding](#finding) | [C581](../../claims/Yin_C_A0581_v1.md#decision-reviewed-coset-sums) | Expansion (12) for arbitrary finite index and refinement of each class. |
| [Finding](#finding) | [FK86](../literature/FK86/Yin_U001.md#measure-topology-interface) | Finite trace affiliated operations, completeness, continuity and passage from cutoffs to measure limits. |
| [Finding](#finding) | [C1930](../../claims/Yin_C_A1930_v1.md#one-class-or-one-pair-suffices) | Motivating positive congruence and identification of its two coset lists only. |
| [Finding](#finding) | [C763](../../claims/Yin_C_A0763_v1.md#eliminating-the-coefficients-on-one-subgroup) | Comparison with square-summable output splitting at (5) and the right coset convention only. |

---
author: Yin
---

# The integral column test for omitted-zero logarithmic determinants

## Finding

At 2026-12-23T01:37 UTC I independently reviewed the whole [statement](../../claims/Yin_C_A1343_v1.md#statement) and [argument](../../claims/Yin_C_A1343_v1.md#argument) of C1343 v1 for Yin at the [initial decision](../../claims/Yin_C_A1343_v1.md#decision-initial) of 2026-12-23T01:33 UTC.
I was a separate agent outside proof development.
For this initial review I received the fixed claim, its named inputs, the applicable rules and the [A0006 contract](../../tasks/Yin_T_A0006_v2.md#contract) for scope.
I examined the proof and its inputs without proposer deliberations, defenses or prior findings on C1343.
I also checked the earlier independent coverage of C1342 at the uses below.

The proof establishes (1)–(5) for every stated family, including singletons and rectangular matrices with arbitrary kernels.
The test gives an equivalence for each family and leaves open whether the bound holds for every family in A0006.
This finding addresses the claim alone.

### The unitary and its free translates

In a reduced word in the chosen conjugates, successive distinct indices leave nonzero intervening powers of \(s\) between nonzero powers of \(t\).
This gives a free family, and the free product with \(G\) separates it from the old group algebra.
For \(V=DF\), every diagonal entry of \(V^*ZV\) has group trace \(\ell^{-1}\sum_i\tau_G(Z_{ii})\).
Indeed the mixed entries of \(D^*ZD\) have vanishing trace, and every squared entry of \(F\) equals \(1/\ell\).
Thus for centered \(Z\) each nonzero scalar part of an entry of \(V^*ZV\) changes the coordinate.

In a cyclic alternating trace, each such change separates distinct generators of the second list.
A string of nonzero powers joined by scalar parts gives a nonempty reduced word even when some exponents are negative.
With only scalar parts the trace therefore vanishes.
Otherwise these words alternate with centered entries from the algebra of the first list and \(G\), giving zero again.
Joining like end factors and splitting their product into scalar and centered parts reduces the other alternating moments by induction.
The powers span the Laurent polynomials, and normality in each factor extends the centered identities to the generated von Neumann algebra.
Conjugation by \(V\) preserves the trace, so \(U\) is Haar and free from \(M_\ell(\mathcal N(G))\).
Between centered factors from consecutive distinct translates of this algebra the intervening power of \(U\) has nonzero exponent.
This proves the required freeness for the spectral projections of the translates of \(A^{-1}\), including when it is unbounded.

The case \(\ell=1\) uses \(F=1\) and has no off-diagonal scalar parts.
In every size the entries of \(\ell U\) are integral because the two occurrences of \(F\) together have denominator \(\ell\).
Hence \(\ell^2\) clears the squared norms in (1), uniformly in the trial and the group.
A cyclically reduced word of length at least two in the free product has powers of unbounded length, which gives the torsion-free assertion when both factors are torsion-free.

### The affiliated inverses and the infimum

The right-coset decomposition in C373 v3 preserves the spectral data and trace of each old matrix in the enlargement.
Only the subgroup inclusion is used, independently of the division-ring assumption in its later arguments.
In the matrix algebra over the \(*\)-regular closure of \(\mathbb Q[\widehat G]\), the kernel projection is \(I-(C^*C)^{[-1]}C^*C\).
Matrix regularity and properness give the same relative inverse as in the affiliated algebra by uniqueness.
The correction replaces zero by one in \(C^*C\), so \(A\) is injective with norm at most \(\max(1,\|C\|^2)\).
The coefficient sum bounds \(\|C\|\) by the triangle inequality.
The sums in (4) dominate \(M^{-1}I\) by their first term.
Their actual inverses are bounded by \(M\), injective and still in that matrix ring.

After division by \(h2^m\) the two outputs are \(CZ_j\) and \(Z_j-C^*Q_j/(h2^m)\).
Their squared coefficient norms give exactly the sum of the squared Hilbert space norms of the columns, with no division by the number of columns.
The data are real, so taking real parts preserves the boundary and cannot increase either squared norm.
For fixed \(N\) one can first approximate all free columns by finitely supported real vectors and then use the two grids \(2^{-m}\) and \(h^{-1}2^{-m}\) with a single \(m\).
Continuity of the bounded maps proves equality of the infima over all \(m\) and over Hilbert space columns.

The distance to \(\operatorname{ran}C^*\) equals the norm of the projection onto its orthogonal complement \(\ker C\).
This uses an infimum even when the range is not closed.
Solving backward gives \(R_i=\sum_{j=i}^{N-1}h^{i-j}U^{j-i}Z_j\), so (6) is necessary and sufficient.
For \(A_\epsilon\) the displayed minimizing columns satisfy (6) by the definition of \(H_{N,\epsilon}\).
Against a variation \(w_j\) the cross term pairs \(H_{N,\epsilon}\xi\) with \(\sum_jh^{-j}U^jw_j=0\).
The same pairing with the minimizing list gives the claimed minimum, since the sum then equals \(\xi\).

The regularized infima dominate the unregularized one, while each fixed admissible list gives the reverse limiting inequality as its added cost \(\epsilon\sum_j\|z_j\|^2\) tends to zero.
Spectral calculus gives convergence of \(A_\epsilon^{-1}\) in measure by cutting away \(0<A<r\), whose trace tends to zero with \(r\).
Finite addition and unitary conjugation preserve this convergence.
The inverse difference has outer factors bounded by \(M+1\) for \(0<\epsilon\le1\), so it tends to zero in measure and hence in trace square norm by the common bound.
The identity columns therefore give \(\mathrm t(H_N)=\ell\tau(H_N)\) in the limit.
For \(N=1\) this is \(\mathrm t(A)\), and for \(B=0\) the corrected \(A\) is \(I\) in every padded size.
No attainment is required for the unregularized problem or for an individual grid.

### The two constants and the mass formula

Write \(T=A^{1/2}ZA^{1/2}=\sum_{j=1}^{N-1}T_j\) with \(Z\) as in C1343.
The inverse identity gives \(\tau(A-H_N)\le M\tau\min(1,T)\) by cyclicity and \(T(I+T)^{-1}\le\min(1,T)\).
Discarding the part above one of each \(T_j\) costs at most the sum of its discarded ranks in every upper tail by C1192 (5).
Integrating thresholds from zero to one and bounding the retained contribution by its trace gives \(\tau\min(1,T)\le\sum_j\tau\min(1,T_j)\).
For a threshold \(r>0\), cutting \(h^{-2j}U^jA^{-1}U^{-j}\) at \(r/M\) leaves norm at most \(r\) after congruence, and the change has rank at most the removed rank.
This yields the stated comparison after integration, including for unbounded inverses.

For \(x>0\) the grid sum starting at \(j=1\) is at most
\[
  \frac{1}{2\log h}\int_0^\infty \min(1,Mxe^{-u})\,du
   =\frac{\log^+(Mx)+\min(1,Mx)}{2\log h}.
\]
Taking \(x\) in the law of \(A^{-1}\) gives the bound \(M(1+\log M+K)/(2\log h)\) on the trace loss.
A nonzero \(C\) has coefficient square sum at least one, and zero \(C\) gives \(\mathrm t(A)=\ell\).
Thus the first hypothesis in (3) leaves \(\tau(H_N)\ge1/(2\ell)\).

Conversely this last trace bound and \(H_N\le MI\) imply that the mass strictly above \(1/(4\ell)\) is at least \(1/(4\ell M)\).
The hypotheses of C1342 hold for the normalized trace, with spacing \(a=2\log h\).
At \(s=\log(4\ell)\) and \(t=2\log(24\ell M)\ge\log9\), its lower bound (1) gives
\[
  \min(1,g(s+t)/a)\le 1-\frac{1}{4\ell M}+3e^{-t/2}
                      =1-\frac{1}{8\ell M}<1 .
\]
Hence \(K=g(0)\le s+t+g(s+t)\le s+t+a\).
If \(K=\infty\), the same excess inequality forces \(g(u)=\infty\) for every finite \(u\ge0\), and C1342 (3) gives zero infimum of the traces at every spacing.

The positive logarithmic integral for \(|B|\) is bounded by the fixed input width times the positive logarithm of a common norm bound chosen at least one.
The padded and corrected eigenvalues one contribute zero, so
\[
 g(u)=\frac{2}{\ell}\sup_B\mathrm t\!\left[
   \mathbf1_{(0,\infty)}(|B|)(\log^-|B|-u/2)_+\right]
\]
with zero contribution at the kernel.
At \(u=0\) this gives the equivalence of (2) with finite \(K\), for which a sufficiently large power of two exists.
Taking the limit and dividing by \(2\log h\) gives exactly (5) by C1342 (2), including attainment along varying inputs with \(N\to\infty\).
A fixed template has common size and coefficient bound even when group labels coincide.

### Sources and limits

I checked [JZ19, journal pp. 476–479](../../literature/pdf/JZ19.pdf#page=13) against the cited source record, in particular Proposition 3.2, the matrix observation in Section 3.4 and Proposition 3.4.
The involution is positive definite in the ambient affiliated ring and hence on the regular closure.
For arbitrary groups the convention following Corollary 3.5 on p. 479 uses the directed union over finitely generated subgroups.
The support of \(B\) together with \(s,t\) lies in one such subgroup, and the right-coset argument preserves the relative inverses there.

I checked the family bounds and attainment in [C1342](../../claims/Yin_C_A1342_v1.md#counting-the-spectral-mass) with [R1295](Yin_R_A1295_v1.md#finding) at its unchanged scope.
Its free projection estimate uses the [orthogonal reduced words](../../claims/Yin_C_A1330_v1.md#ranks-under-free-products-and-inversion), [tracial free extension](../../claims/Yin_C_A1299_v1.md#free-amalgamation-and-subalgebras) and C1192 rank comparison.
I checked the extension for a two-point probability space over the scalars against [GY19, arXiv v1, Definition A.1](../../literature/pdf/GY19--arxiv-v1.pdf#page=30) and [the conclusion after Proposition A.2 and Proposition A.3](../../literature/pdf/GY19--arxiv-v1.pdf#page=32).
The given traces supply faithful normal expectations and the factor expectations preserve the product state.
The [congruence in C1335](../../claims/Yin_C_A1335_v1.md#two-logarithmic-costs) reverses order for the positive affiliated units used in passing to increasing lengths.
I accept the external inputs at the stated uses without a new full audit of their proofs.
C239 and C1203 supply comparisons for the matrix centering and the kernel term, both justified directly here.
I found no unresolved mathematical or source obligation for this claim.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1343 v1 statement](../../claims/Yin_C_A1343_v1.md#statement) | All quantifiers and conclusions (1)–(5), including singular matrices, both constants and the largest limiting mass. |
| [Finding](#finding) | [C1343 v1 argument](../../claims/Yin_C_A1343_v1.md#argument) | Whole proof, including freeness, the regular closure, all column infima, trace estimates and family limits. |
| [Finding](#finding) | [C1342 v1](../../claims/Yin_C_A1342_v1.md#family-and-weights) | Equations (1)–(3) for the normalized trace with spacing twice the logarithm of the scale. |
| [Finding](#finding) | [C1192 v1](../../claims/Yin_C_A1192_v1.md#expansion-in-a-positive-direction) | Equation (5) for discarded ranks of affiliated sums and congruences at positive thresholds. |
| [Finding](#finding) | [C373 v3](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Preservation of trace, supports and actual inverses under subgroup inclusion. |
| [Finding](#finding) | [JZ19 U1](../literature/JZ19/Yin_U001.md#regular-closure-definitions) | Regular closure over the rationals, matrix relative inverses and their identification in the affiliated ring. |
| [Finding](#finding) | [C239 v1](../../claims/Yin_C_A0239_v1.md#the-finite-frame-in-the-free-product) | Comparison with the centered entries and reduced words for two projections. |
| [Finding](#finding) | [C1203 v1](../../claims/Yin_C_A1203_v1.md#statement) | Comparison with the extra output and omitted-zero convention for rectangular matrices. |

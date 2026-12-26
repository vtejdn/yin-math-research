---
author: Yin
---

# Independent review of the two-column kernel under scalar commutation

## Finding

At 2026-12-26T14:12 UTC I independently reviewed for Yin the entire statement and argument of [C1963 v1](../../claims/Yin_C_A1963_v1.md#decision-initial) dated 2026-12-26T14:10 UTC.
I worked in an isolated agent context and took no part in developing or repairing the proof.
I formed my judgment from the fixed mathematics, the relevant Task contracts and the cited mathematical inputs before consulting the selected decisions and review findings for the four dependencies.
I received no prior verdict on C1963, development discussion, draft or author defense.

**The proof establishes the stated rank bound, graph description and consequences.**
The two invariant right ideals have equal dimension.
The same-corner conclusion uses the additional equality of their projections.
The implications for the two Tasks are conditional on the given scalar commutation relation.

### Spectral cuts and the graph column

Injectivity of each bounded scalar gives an affiliated unit by finiteness.
In C1961 (2), \(W_{(n,0)}=P^n\) and every singleton lies in a closed interval of length \(n\).
The supremum of the atom masses thus tends to zero, with the same law over \(H\) and \(G\).
The lower \(t\)-quantile of the logarithm is finite for \(0<t<1\).
Exponentiating it gives a nested choice of cutoffs as \(t\) varies, with overshoot bounded by that supremum.

Writing \(P^n=u_n|P^n|\) gives
\[
 (1-p_n)P^{-n}=(1-p_n)|P^n|^{-1}u_n^*,
 \qquad Q=e^{-dn}P^{-n}QP^n .
\]
The outer cut factors have norms at most \(c_n^{-1}\) and \(c_n\), so keeping \(|Q|\le e^{dn/2}\) in (6) costs at most \(e^{-dn/2}\) in norm.
The discarded product has rank at most \(\tau\mathbf1_{(e^{dn/2},\infty)}(|Q|)\), which tends to zero.
Such a norm and rank decomposition implies convergence in measure by intersecting the strict high space with the kernel of the error, first bounding the high space by a finite upper spectral cutoff and then removing it.
The decomposition survives uniformly bounded multipliers on either side.

The second component of \(Z_n\) and \(Z_n=Z_np_n\) give initial projection \(p_n\) and \(\|Z_n^\dagger\|\le1\).
Both output components lie under \(p_n\), so \(B_n\le E_n\) and \(\mathrm t(B_n)=t_n\).
Since \(aQ=b\), the identity \(JAB_n=-a(1-p_n)Qp_n Z_n^\dagger\) proves convergence in measure.
The uniform norm bound \(\|JA\|\) gives convergence in trace square norm by splitting at any positive threshold and then decreasing the threshold.

### The second moment and the trace defect

The entrywise expectation of \(J^*J-I\) vanishes by distinctness of the left cosets.
Consequently \(F(J^*J-I)F\) is orthogonal to \(F\) and the first moment is \(s\).
For \(X_{ij}=F e_i s_{ij} e_j^* F\), cyclicity and \(F^2=F\) give
\[
 \mathrm t(X_{ij}^*X_{ij})
 =\tau(s_{ij}^{-1}F_{ii}s_{ij}F_{jj})
 =\tau(F_{ii})\tau(F_{jj}).
\]
Indeed a frequency \(h\in H\) can survive the conjugation and projection onto \(H\) only if \(h\in H\cap s_{ij}Hs_{ij}^{-1}\).
The entries of \(X_{ij}\) lie in the closed Fourier subspace on \(Hs_{ij}H\) by successive square norm approximation with the opposite multiplier fixed and bounded.
Orthogonality between these subspaces and Cauchy–Schwarz on each list of ordered pairs bound the excess second moment by
\[
 L\left(s^2-\sum_i\tau(F_{ii})^2\right)\le L(1-1/k)s^2.
\]

On \(E_n-R_n\) the norm bound \(\epsilon\) excludes a nonzero intersection with the strict high space of \(|A|\), even if there is mass at \(\epsilon\).
The summed trace inequality for the meet gives (9).
In the larger algebra it gives \(\mathrm t(D_n)\ge s_n+t_n-2t_n\).
Since \(D_n\le R_n\), the modulus of \(AD_n\) on \(D_n\) is bounded below by \(\epsilon\).
Thus \(B'_n\le F_n\), \(\mathrm t(B'_n)=\mathrm t(D_n)\), and \(JB'_n=JAB_nD_n(AD_n)^\dagger\) tends to zero in trace square norm for fixed \(\epsilon\).
Only \(F_n\) needs to be over \(H\) in the moment estimate.
The trace removed from \(T_n\) is \(\|JB'_n\|_2^2\), and \(\mathrm t(F_n-B'_n)\le t_n\).
Hence each subsequential limit satisfies \(s^2\le t(s+Cs^2)\).
For \(Ct<1\) this gives \(s\le t/(1-Ct)\), including \(s=0\).
Thus (9) gives \(2t-\mathrm t\mathbf1_{[0,\epsilon]}(|A|)\le\limsup_n s_n\le t/(1-Ct)\) for fixed \(\epsilon\).
Decreasing \(\epsilon\) now gives the claimed nullity bound by normality.
At \(t=(1-1/\sqrt2)/C\) the bound is \((3-2\sqrt2)/C\), with \(0<t<1\) since \(C\ge1/2\).
Injectivity of \(Ja_\circ\) forces rank one for the first column and settles \(k=1\) by the ambient row dimension.
With (1) and (2) retained, bounded subgroup coefficients suffice throughout this argument.

### Descent and the consequences

The equation \(a_\circ y=b_\circ x\) forces \(ex=x\) by projection off the range of \(a_\circ\), then \(y=Vx\) by its left inverse.
Conversely \(a_\circ V=b_\circ e\), and applying \(J\) gives \(V=Qe\).
The column \((V,e)^{\mathrm t}\) therefore has initial projection \(e\) and its affiliated module image contains every column of the kernel projection of \(A\).
The reverse inclusion follows by multiplication by \(A\).
Since \(Q\) is a unit, \(V\) also has initial projection \(e\), giving \(\tau(f)=\tau(e)=2-\operatorname{rk}_H A\).

For \(x,y=Qx\) both over \(H\), the meets of the low projections of \(|x|,|y|\) at increasing integer thresholds increase to one by the trace inequality.
Right multiplication by these meets permits separation of \(ay=bx\) on the left cosets, and the discarded right supports tend to zero in trace.
This proves the domain test, with converse from \(V=Qe\) and range \(fU_H\) by the relative inverse of \(V\).
The identities \(QP^{\pm1}e=e^{\pm d}P^{\pm1}V\) put \(P^{\pm1}e\) in this domain.
They give invariance onto \(eU_H\) and then onto \(fU_H\) by applying \(Q\).
If \(e=f\), the inverses of the restricted units are \(P^{-1}e\) and \(V^\dagger\), and restriction preserves the scalar factor.

The test at \(x=1\) is equivalent to \(e=1\), hence to rank one.
Otherwise the nullity lies strictly between zero and one, giving the asserted torsion-free matrix implication for group-ring entries.
On descent, each nonzero \(a_i\) under scalar injectivity gives \(b_i=a_iQ\ne0\).
Integral matrix ranks ensure scalar injectivity by faithfulness.
For each recovered integral pair, C1328 gives \(I_T(Q)\le I_T(a_i)+I_T(b_i)\) and \(I_T(Q)\to\infty\).
The two bounded entries have finite positive logarithmic parts and zero kernel, so at least one has infinite integral of the negative part of the logarithm on \((0,1)\).

For an affiliated unit the subgroup generated by the Fourier support of its bounded transform is minimal by Fourier restriction and inversion of the transform.
Subgroup affiliation is equivalent for a unit and its inverse.
Applying the rank test to \((P,Q)\) and to \((Q^{-1},P)\), using \(Q^{-1}P=e^{-d}PQ^{-1}\), thus gives opposite inclusions of the two supporting subgroups under the stated malnormality and integrality assumptions.

### Dependency scope

I checked the selected decisions against [R1928](Yin_R_A1928_v1.md#finding), [R275](Yin_R_A0275_v1.md#exact-one-sided-criterion-over-the-actual-subgroup-division-ring), [R1281](Yin_R_A1281_v1.md#finding) and [R1904](Yin_R_A1904_v1.md#finding) at the uses below.
They cover the respective inputs without a growth condition on the powers, a division-ring hypothesis on the subgroup, a rational-closure hypothesis on the two units or a periodicity hypothesis on the bounded transform.
The review concerns these uses and the entire local argument.
It gives no existence result for such a pair and no Task completion finding.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1963 v1 statement](../../claims/Yin_C_A1963_v1.md#statement) | All hypotheses and conclusions, including bounded coefficients, the corner condition, integral recovery and the example. |
| [Finding](#finding) | [C1963 v1 argument](../../claims/Yin_C_A1963_v1.md#argument) | Whole proof, including (5)–(9), the order of limits, the two graph projections and both applications. |
| [Finding](#finding) | [C1961 v1](../../claims/Yin_C_A1961_v1.md#decision-reviewed-log-intervals) | Uniform interval estimate (2) for the powers of the first unit and control of atoms. |
| [Finding](#finding) | [C373 v3](../../claims/Yin_C_A0373_v3.md#decision-reviewed-subgroup-division-criterion) | Trace, spectral supports and inverses under subgroup inclusion and the common right cutoff for separation on left cosets. |
| [Finding](#finding) | [C1328 v1](../../claims/Yin_C_A1328_v1.md#decision-reviewed-complementary-losses) | Inversion and subadditivity in (1), the rectangle bound (3) and divergence of both absolute logarithmic integrals. |
| [Finding](#finding) | [C1937 v1](../../claims/Yin_C_A1937_v1.md#decision-reviewed-support-coset) | Smallest supporting subgroup from the bounded transform and preservation of affiliation by inversion. |
| [Finding](#finding) | [C1938 v1](../../claims/Yin_C_A1938_v1.md#statement) | Comparison only with the three-factor identity and the two adjacent intersections. No factorization theorem is invoked. |
| [Finding](#finding) | [A0001 v1](../../tasks/Yin_T_A0001_v1.md#contract) | Torsion-free subgroup and summed kernel dimension of a two-column complex group-ring matrix. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Conditional divergence for an injective integral scalar with the omitted-zero convention. |

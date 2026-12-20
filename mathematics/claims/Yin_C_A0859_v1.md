---
author: Yin
---

# The least cost of making a family of spectral idempotents orthogonal

The [spectral integration test](../tasks/Yin_T_A0009_v1.md#flexible-milestones) uses the trace norm to measure a nonorthogonal resolution.
This gives a sharp similarity formula and a canonical metric, including cases with unbounded idempotents.

## Statement

### Idempotents of finite variation

Let \((\mathcal M,\tau)\) be a finite von Neumann algebra with a faithful normal tracial state.
Use the tracial \(L^p\) spaces and the affiliated algebra \(\mathcal U=L^0(\mathcal M)\).
On a measurable space \((K,\Sigma)\) take an idempotent-valued measure \(E\) with \(E(K)=I\),
\[
                 E(A\cap B)=E(A)E(B)
\]
in \(\mathcal U\), and countable additivity in measure on disjoint families.
Here convergence in measure means that for each positive tolerance the trace of the spectral projection of the absolute error above that tolerance tends to zero.
Use \(+\infty\) for the trace norm of a nonintegrable operator.
Define
\[
 v_\pi(E)=\sum_{A\in\pi}\|E(A)\|_1,\qquad
 v(E)=\sup_{\pi} v_\pi(E),
\]
using all finite measurable partitions of \(K\).

The following are equivalent.

1. \(v(E)<\infty\).
2. There is an invertible \(S\in\mathcal U\) with \(S,S^{-1}\in L^2(\mathcal M)\) such that \(S E(\cdot) S^{-1}\) is an orthogonal projection-valued measure in \(\mathcal M\).

Under these conditions \(E\) is countably additive in trace norm and
\[
           v(E)=\min_S \|S\|_2\|S^{-1}\|_2,                          \tag{1}
\]
over the similarities of condition 2.
In particular \(v(E)\ge1\), with equality exactly for an orthogonal resolution.

### The unique positive metric

The net over partitions ordered by refinement has limits in trace norm
\[
     G=\lim_\pi\sum_{A\in\pi}|E(A)|,\qquad
     G^{-1}=\lim_\pi\sum_{A\in\pi}|E(A)^*| .
\]
They are positive mutual inverses in \(\mathcal U\), satisfy \(\tau(G)=\tau(G^{-1})=v(E)\) and
\[
           G E(A)=E(A)^*G,\qquad
           \left\|G-\sum_{A\in\pi}|E(A)|\right\|_1
                 \le \sqrt{2v(E)(v(E)-v_\pi(E))}.                  \tag{2}
\]
The analogous estimate holds for \(G^{-1}\) using the adjoints.
The minimum in (1) is attained at \(S=G^{1/2}\).
Every minimizer has the form \(c V G^{1/2}\) with \(c>0\) scalar and \(V\) unitary in \(\mathcal M\).

For every bounded measurable \(f\), using \(P=S E S^{-1}\),
\[
           E(f):=\int_K f\,dE=S^{-1}\left(\int_K f\,dP\right) S
                      \ \in L^1(\mathcal M).                         \tag{3}
\]
The integral on the left converges in trace norm under uniform approximation by simple functions.
It is multiplicative in \(\mathcal U\), and its trace equals \(\int f\,d\mu\) for the probability \(\mu(A)=\tau(P(A))=\tau(E(A))\).
The calculus extends by measurable truncation to all finite \(\mu\)-almost everywhere complex measurable functions, with values in \(\mathcal U\) modulo null sets.
For every rectangular matrix \(F\) of such functions,
\[
            \operatorname{rk}_\tau E(F)
                 =\int_K\operatorname{rank}_{\mathbb C}F(z)\,d\mu(z) . \tag{4}
\]
Matrix trace is summed in this identity.

## Argument

### Conventions and scope

Compare [Schultz, Definition 3.1 and Theorem 3.2](../literature/pdf/Sch06--arxiv-v1.pdf#page=9) for countable additivity in measure and an affiliated example from invariant subspaces in a factor.
The [bounded convention of Dykema and Krishnaswamy-Usha](../literature/pdf/DKU21--arxiv-v2.pdf#page=7) assumes a uniform operator-norm bound, and their Proposition 3.2 gives a bounded change of metric.
Here neither the individual idempotents nor the change of metric need be bounded in operator norm.
No invariant subspace theorem is used.

We use the [finite tracial measure topology](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) in which sums, products and adjoints in \(\mathcal U\) are continuous.
For trace integration use [AP18, Lemma 7.4.3 through Theorem 7.4.5](../literature/pdf/AP18.pdf#page=119).
We accept the tracial pairing, products of two \(L^2\) elements, positive cone and completeness of \(L^1\) at that finite trace scope.
We checked the statements and dual pairing, without a new full source proof inspection.
In particular \(\|AB\|_1\le\|A\|_2\|B\|_2\) by testing against contractions and using Cauchy–Schwarz.
Cyclicity for these two factors follows by bounded truncation and the same bound.
Convergence in \(L^1\) implies convergence in measure by the spectral tail estimate.
The support projections of an affiliated operator belong to \(\mathcal M\) and its inverse between its supports belongs to \(\mathcal U\), as in [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns).

When \(v(E)<\infty\), the sum of trace norms over any countable disjoint collection is bounded by \(v(E)\) by testing finite subcollections.
The series converges in trace norm to its prescribed sum by uniqueness in measure.
Write \(v=v(E)\) in this case.
The numbers \(v_\pi(E)\) increase to \(v\) under refinement.

### A finite family

Take disjoint idempotents \(e_i=E(A_i)\) from a partition with sum \(I\) and use polar decompositions \(e_i=V_i|e_i|\).
All algebra identities in the following calculation hold in \(\mathcal U\).
Since \(e_i e_j=\delta_{ij}e_i\), multiplying by \(V_i^*\) gives
\[
         |e_i|e_j=\delta_{ij}|e_i|,\qquad
         |e_i|\,|e_j^*|=\delta_{ij}e_i^* .
\]
The latter equality follows by right multiplication by \(V_j^*\).
The same formulas apply to the adjoint family.
Consequently
\[
 G_\pi=\sum_i |e_i|,\qquad H_\pi=\sum_i |e_i^*|,\qquad
 G_\pi H_\pi=H_\pi G_\pi=I,\qquad
 G_\pi e_i=e_i^*G_\pi=|e_i|.
\]
Also \(\tau(G_\pi)=\tau(H_\pi)=v_\pi(E)\) by polar decomposition.
Thus \(G_\pi^{1/2} e_i G_\pi^{-1/2}\) are self-adjoint idempotents, hence bounded projections by spectral calculus.
They are mutually orthogonal and sum to the identity.
This same metric orthogonalizes every sum of the \(e_i\).

### An estimate comparing two metrics

Suppose \(S\) orthogonalizes the finite family, with \(S,S^{-1}\in L^2\).
Use \(p_i=S e_i S^{-1}\) and put
\[
           A_i=S^{-1}p_i,\qquad B_i=p_i S,\qquad G'=S^*S .
\]
Then
\[
    e_i=A_iB_i,\qquad \sum_i B_i^* B_i=G',\qquad
                   \sum_i A_i A_i^*=(G')^{-1}.
\]
In particular, without assuming total variation finite,
\[
           \sum_i\|e_i\|_1
             \le\sum_i\|A_i\|_2\|B_i\|_2
             \le \|S^{-1}\|_2\|S\|_2.                               \tag{5}
\]
This proves the implication from 2 to 1 and one direction in (1).

The distance to the finite metric admits a stronger bound.
Since \(V_i\) is a contraction and \(V_i^* A_i B_i=|e_i|\),
\[
 \sum_i\|B_i-A_i^* V_i\|_2^2
       \le \tau(G')+\tau((G')^{-1})-2v_\pi(E).
\]
Also \(B_i^* A_i^* V_i=e_i^* V_i=|e_i|\).
Thus trace Hölder term by term and scalar Cauchy–Schwarz give
\[
 \begin{split}
 \|G'-G_\pi\|_1
   &\le\sum_i\|B_i\|_2\,\|B_i-A_i^* V_i\|_2\\
   &\le\sqrt{\tau(G')\big(\tau(G')+\tau((G')^{-1})-2v_\pi(E)\big)} .
 \end{split}                                                          \tag{6}
\]
This controls the full metric by a deficit in the sum of scalar norms.

### Refining the partition

Assume \(v<\infty\).
For a refinement \(\pi'\) apply (6) to the coarser family with \(S=G_{\pi'}^{1/2}\).
Both traces on the right are \(v_{\pi'}(E)\).
This gives the bound in (2) with \(G_{\pi'}\) in place of \(G\).
It gives a Cauchy net because all refinements of a partition with \(v_\pi(E)\) near \(v\) lie close to that partition's metric.
Apply the same argument to the adjoints.
Completeness gives \(L^1\) limits \(G,H\) with both traces \(v\).
Positivity passes to the limit by the trace pairing with positive elements of \(\mathcal M\).
Continuity of multiplication in measure gives \(GH=HG=I\).
For a fixed measurable set \(A\), all partitions refining \(\{A,K\setminus A\}\) intertwine \(E(A)\) and its adjoint in the metric identity.
Passing to the limit in measure proves \(GE(A)=E(A)^*G\).

The conjugates by \(S=G^{1/2}\) are projections as before.
Partial sums of the projections of a countable disjoint family converge strongly to their join and in \(L^2\) by normality of the trace.
Since conjugation by \(S\) preserves convergence in measure, this join is the conjugate of the original sum.
Thus \(P=S E S^{-1}\) is an orthogonal projection-valued measure.
The trace values of \(G,G^{-1}\) give \(\|S\|_2\|S^{-1}\|_2=v\).
This proves attainment and the two estimates.

For any other minimizer rescale it by a positive constant so that the two \(L^2\) norms are equal.
Then the traces of \(G'\) and \((G')^{-1}\) in (6) are both \(v\).
Taking the partition limit forces \(G'=G\).
Polar decomposition gives precisely the listed minimizers, and the converse is immediate.
If \(v=1\), then
\[
               \|G^{1/2}-G^{-1/2}\|_2^2=2v-2=0 ,
\]
so \(G=I\).
An orthogonal measure conversely gives \(v_\pi=1\) at every partition.

### Integration and rank

The orthogonal measure has the ordinary bounded measurable calculus in \(\mathcal M\), by approximation by simple functions in sup norm.
For an indicator, (3) is the similarity identity.
It extends by linearity and the bound \(\|S^{-1} D S\|_1\le\|S^{-1}\|_2\|D\|\|S\|_2\).
Cyclicity of the two \(L^2\) factors gives \(\tau(E(f))=\tau(P(f))\), proving the probability assertion.
Multiplication follows in \(\mathcal U\) by conjugation.

For a measurable function finite almost everywhere, truncate on increasing sets of bounded size.
In the orthogonal calculus the regions where the truncations differ have projections of trace tending to zero.
Thus the truncations are Cauchy in measure and yield a unique affiliated value, independent of changes on a null set.
The same is true after conjugation.
Continuity in measure proves the algebra identities.
For a bounded matrix function the rank of the orthogonal evaluation is the integral of the pointwise rank.
Indeed approximate the support of \(F^*F\) by the continuous multipliers \(x/(x+\delta)\) and first use the trace identities on powers.
For a finite almost everywhere matrix truncate all entries on the same set of large measure.
The rank discrepancy is at most the input width times the exceptional probability since the difference vanishes on the complementary projection.
The scalar ranks satisfy the same estimate under integration.
Finally the two matrix amplifications of the invertible \(S\) preserve affiliated rank by their bijections on columns.
This proves (4).

## Current assessment

[Selected decision](#decision-reviewed-minimal-metric)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T04:12 |
| status | open |
| reason | Check the finite identities, the sharp variational equality, uniqueness of the positive balanced metric and the range of the resulting calculus. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Arbitrary measurable space, finite variation in trace norm, optimal affiliated similarities, integral formulas and matrix ranks. |
| argument | [Argument](#argument) | Polar products, finite metric estimates, the two nets in trace norm, conjugation in measure and orthogonal calculus. |
| dependency | [FK86](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) | Completeness of the affiliated algebra and continuity of multiplication and adjoint in measure for a finite trace. |
| dependency | [AP18](../literature/pdf/AP18.pdf#page=119) | Sections 7.3–7.4, tracial pairing and completeness of the predual in Theorem 7.4.5. |
| dependency | [C837](Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Affiliated inverses between supports and rank as dimension of the module image. |
| support | [Sch06](../audits/literature/Sch06/readme.md#unaudited-discovery-overview) | Additivity in measure and affiliated idempotent resolutions in Section 3. |
| support | [DKU21](../audits/literature/DKU21/readme.md#unaudited-discovery-overview) | Bounded convention and bounded simultaneous orthogonalization in Definition 3.1 and Proposition 3.2. |

### Decision reviewed-minimal-metric

| Field | Value |
| --- | --- |
| date | 2026-12-20T04:15 |
| status | proved |
| reason | The finite polar identities produce mutual inverses with a common deficit estimate. Taking the two refinement limits proves the exact minimum and singles out the positive optimizer with equal traces. Matrix ranks use the resulting orthogonal calculus. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Arbitrary measurable space, finite variation in trace norm, optimal affiliated similarities, integral formulas and matrix ranks. |
| argument | [Argument](#argument) | Polar products, finite metric estimates, the two nets in trace norm, conjugation in measure and orthogonal calculus. |
| dependency | [FK86](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) | Completeness of the affiliated algebra and continuity of multiplication and adjoint in measure for a finite trace. |
| dependency | [AP18](../literature/pdf/AP18.pdf#page=119) | Sections 7.3–7.4, tracial pairing and completeness of the predual in Theorem 7.4.5. |
| dependency | [C837](Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Affiliated inverses between supports and rank as dimension of the module image. |
| support | [Sch06](../audits/literature/Sch06/readme.md#unaudited-discovery-overview) | Additivity in measure and affiliated idempotent resolutions in Section 3. |
| support | [DKU21](../audits/literature/DKU21/readme.md#unaudited-discovery-overview) | Bounded convention and bounded simultaneous orthogonalization in Definition 3.1 and Proposition 3.2. |
| review | [R815](../audits/reviews/Yin_R_A0815_v1.md#finding) | Independent check of the full statement and proof, including unbounded products, arbitrary partitions, both inverse limits and normalization. |

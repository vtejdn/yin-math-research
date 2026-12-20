---
author: Yin
---

# Comparing the greatest and reduced graph ranks by conditional second moments

## Finding

At 2026-12-20T16:36 UTC I independently reviewed for Yin the entire [initial submission of C987 v1](../../claims/Yin_C_A0987_v1.md#decision-initial) registered at 2026-12-20T16:34 UTC.
I worked in an isolated agent context and took no part in development or repair.
I received the statement, argument, named inputs, applicable rules and human requirements, with the [A0009 contract](../../tasks/Yin_T_A0009_v1.md#contract) for scope.
I checked the claim and the relevant input arguments, then compared the corresponding findings on those inputs.
I received no prior verdict on C987, development dialogue or author defense.

**The argument proves (2)–(4) and the group consequence as stated.**
The estimate holds at any one analytic optimum.
The equivalence (4) concerns each extreme separately.
This review makes no general integrality or Task completion finding.

### The two domains

Normal trace-preserving embeddings transport the polar decomposition and spectral cuts of affiliated operators.
This preserves supports, inverses between supports and ranks at every finite matrix size.
The two vertex ranks therefore agree on the edge ring and the reduced evaluation is a competing rank on the abstract presentation, even if the evaluation has a kernel.
Iteration of the inverse operation gives the asserted inclusions of regular closures.
For the rank closures the isometry has closed image by completeness.
In [C977](../../claims/Yin_C_A0977_v1.md#equality-in-the-original-factor) the completeness step uses only finite trace.
A rank-Cauchy sequence is Cauchy in measure by cutting to the kernels of differences.
The [lower semicontinuity argument](../../claims/Yin_C_A0973_v1.md#the-rank-closure-as-a-borel-set) passes each eventual pairwise rank bound to the measure limit with one index fixed.

The two matrices in C981 and C983 use the same terminal input and initial multiplier \(u_e\).
C981 computes the nullity with unrestricted edge projections and supplies both order extrema.
In C983 the two flags retain a single edge test, but their vertex images use independent variables even on a loop.
For \(Bx+Cy=0\) with \(b_e\) retained coordinates and \(j\) witnesses, the coordinate map on the full kernel has kernel \(0\oplus\ker C\).
Thus its image dimension is
\[
 b_e+j-\operatorname{rk}[B\ C]-(j-\operatorname{rk} C)=d_{\rho_e}(V).
\]
The left module in C982 permits precisely this evaluation, with right affiliated submodules for the kernels and images.

The kernel projection and the range projection of its retained coordinates use only matrix operations and relative inverses.
Conversely the equations \(y=X^*w,\ X^*(Xy-v)=0\) put \(y\) on the initial support and force \(Xy=XX^\dagger v\).
Every vector of the initial summand lies in the image of \(X^*\) on affiliated columns, so a witness exists.
The graph induction of C837 applies to each finite collection of affiliated letters by C973.
Retaining just the output of a projection gives its full range.
The projection calculation commutes with the incidence embeddings, so evaluating at the vertex gives the entire transported summand over its affiliated ring.
Independent witnesses and addition give exactly the join in (1).

The [rank estimates of C417](../../claims/Yin_C_A0417_v1.md#operations-and-limits) use the relative inverse identities and finite trace here, without any group hypothesis.
They give continuity of supports and joins and allow projection approximation by taking the ranges of matrix approximants.
Finite joins increase to arbitrary joins in rank by normality, and complements give meets.
At each vertex the image of a join is the join of the images, while the image of a meet lies in their meet.
Modularity gives submodularity of its dimension, hence supermodularity of \(f\).
On the finite product the loss of a tail join of trials of losses at most \(2^{-j}\) is bounded by the corresponding geometric tail.
The decreasing limit attains the supremum over \(E_e\), with no attainment requirement over \(R_e\).

The \(k\) crossing equations of C983 have triangular unit pivots and leave the original matrix after elimination, adding \(k\) to both ranks.
The identity leaf identifies its entire vertex with the root in both presentations.
Enlarging its trial \(V\) to the full input increases the root image dimension by at most \(n-\dim V\), by projecting the additional image off the old one.
This is the input gain and there is no leaf output.
Thus one can fix the full leaf in both optimizations even when the root coefficient ring is smaller than its affiliated ring.
Full affiliated rings on the original edges then give equality on all matrices.
This also covers a graph consisting of one vertex.

### The loss at one optimum

For every \(0<t<1\) the embedding identifies the edge trials with all projections over \(\iota_c(E_e)\).
It preserves the meet with \(p_e\), its dimension and the trial order.
Largest choice therefore gives \(U_{c,t}=\iota_c(z_e(t))\) at both ends, including ties.
In C932 (5) take the identity inclusion on \(E_v\) and \(Y=C=C_c\).
Both image and kernel conditions hold since the coefficient belongs to the vertex ring.
The input \(\iota_c(p_e)\) maps into \(R_v(p)\), so (6) gives \(C_c V_{c,t}\subseteq Z_v(t)\).

On the summand \(U_{c,t}\) the map \((I-Z_v(t))C_c\) kills \(U_{c,t}\wedge V_{c,t}\).
The dimension contributed outside \(Z_v(t)\) is therefore at most the corresponding summand in (5).
Summing these bounds counts both incidences on a loop.
All the input, image and intersection dimensions are decreasing in the common parameter, giving measurability.
For \(U=U_{c,t},V=V_{c,t}\) the common range and common kernel span \(\ker(U-V)\), so
\[
  2(\dim U-\dim(U\wedge V))
       =\operatorname{rk}(U-V)+\dim U-\dim V .
\]
The last two dimensions integrate to the same \(\dim p_e\) by C984 (2).
It follows that
\[
 f(p)-\tfrac12\sum_c\int_0^1\operatorname{rk}(U_{c,t}-V_{c,t})\,dt
 \le \int_0^1 f(z(t))\,dt\le b-\rho_{\max}(T)\le f(p).
\]
The conditional operators for a projection are positive contractions.
Their cuts vanish above one and C984 (5) applies with total trace \(b_e\), giving the second bound of (3).

Zero gains force equality throughout this chain, so \(z(t)\) is analytically optimal almost everywhere.
For the least optimizer the differences \(z_e(t)-p^-_e\) are then positive with zero integrated trace.
For the greatest optimizer use \(p^+_e-z_e(t)\).
Faithfulness gives equality almost everywhere in either case, proving membership in \(E_e\).
Conversely an edge projection over \(E_e\) belongs after transport to both lattices, where C932 recovers it at every interior level.
Rank equality alone supplies no such comparison with the conditioned trials.

### The group case

The tree identifies the complex scalars, and conjugation fixes them on every other edge.
The resulting ring presentation and the complex group ring of the fundamental group give inverse maps on these scalars, the vertex groups and the stable letters.
Injective edge maps give trace-preserving von Neumann embeddings by decomposing the regular representations over cosets.
In C839 expectation on a group element keeps precisely the subgroup elements.
Reduction thus ends in a vertex element or a positive-length reduced path of trace zero, giving the group trace.

The lattice in C983 with denominator one applies to the greatest extension.
Vertex integrality passes to the incident edges by restriction and to the regular closures by the kernel difference above applied to graph outputs.
Rank continuity gives integrality in the rank closures.
At width one faithfulness leaves just \(0,I\) in each trial lattice.
For \(d=\dim p_e\) the two trial values are \(0,d-t\), so both conditional operators equal \(dI\), including \(d=0,1\).
Width zero contributes nothing.
Consequently only the two incidences of each wider edge need the stated zero-gain test on the same optimizer.
No reduction of arbitrary group matrices to width one is claimed.

### Source coverage

I found no unresolved source use.
I checked the relevant arguments with [R939](Yin_R_A0939_v1.md#finding), [R940](Yin_R_A0940_v1.md#finding) and [R941](Yin_R_A0941_v1.md#finding) for the rank formulas, [R791](Yin_R_A0791_v1.md#finding), [R931](Yin_R_A0931_v1.md#finding), [R935](Yin_R_A0935_v1.md#finding) and [R359](Yin_R_A0359_v1.md#rank-filtrations) for affiliated columns and rank limits, and [R890](Yin_R_A0890_v1.md#finding) and [R942](Yin_R_A0942_v1.md#finding) for descent and the integrated estimate.
I used [R793](Yin_R_A0793_v1.md#finding) for the graph construction and the checks of Fima and Freslon, Section 6, and [Ueda, Proposition 2.1](../literature/Ued08/Yin_U001.md#ued08-u001).
I accepted the recorded inspections of [JZ19, Propositions 3.2 and 3.4](../literature/JZ19/Yin_U001.md#regular-closure-definitions), [FK86, Sections 1.2 and 1.4–1.5](../literature/FK86/Yin_U001.md#measure-topology-interface) and [JZLA20, Section 2.4](../literature/JZLA20/Yin_U001.md#rank-and-closures) for proper regular rings, completeness in measure at finite trace and the normalized matrix rank conventions respectively.
I did not re-audit the external proofs.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0987_v1.md#statement) | Entire comparison, both trial domains, all matrix and optimizer quantifiers, (2)–(4) and group specializations. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0987_v1.md#argument) | Whole proof including transport, attainment, identity leaf, common levels, (5), integration, both extremes and the width test. |
| [Finding](#finding) | [C981](../../claims/Yin_C_A0981_v1.md#decision-reviewed-incidence) | Analytic maximum, vertex images and both order extrema. |
| [Finding](#finding) | [C982](../../claims/Yin_C_A0982_v1.md#decision-reviewed-arbitrary-base) | Projected equation dimensions and transport on left modules. |
| [Finding](#finding) | [C983](../../claims/Yin_C_A0983_v1.md#decision-reviewed-graph-maximum) | Greatest rank, separate flag variables, common lattice, linearization and full leaf. |
| [Finding](#finding) | [C837](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Regular expressions, projections of systems and rank by graph outputs. |
| [Finding](#finding) | [C973](../../claims/Yin_C_A0973_v1.md#projections-of-polynomial-systems) | Extension of the graph and support calculations to affiliated inputs. |
| [Finding](#finding) | [C977](../../claims/Yin_C_A0977_v1.md#equality-in-the-original-factor) | Rank completeness via measure convergence and rank lower semicontinuity. |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#operations-and-limits) | Rank continuity, projection approximation and complete sublattices. |
| [Finding](#finding) | [C417 maximization](../../claims/Yin_C_A0417_v1.md#maximization-on-a-complete-projection-lattice) | Tail joins on the finite product of edge lattices. |
| [Finding](#finding) | [C932](../../claims/Yin_C_A0932_v1.md#decision-reviewed-conditional-projection) | Largest cuts, (5)–(6), exact conditioning and rank of projection differences. |
| [Finding](#finding) | [C984](../../claims/Yin_C_A0984_v1.md#decision-reviewed-conditional-refinement) | Conditional event traces, closed cuts and the integrated squared estimate with summed trace. |
| [Finding](#finding) | [C839](../../claims/Yin_C_A0839_v1.md#a-loop-and-a-graph) | Reduced graph and canonical group trace with the stated orientation. |

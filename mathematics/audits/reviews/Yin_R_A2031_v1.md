---
author: Yin
---

# Uniform correction of mixed character differences

## Finding

At 2026-12-27T10:18 UTC I independently reviewed the full [C2064 v1 proposal](../../claims/Yin_C_A2064_v1.md#decision-initial) of 2026-12-27T10:15 UTC for Yin.
I was the isolated reviewing agent and took no part in developing the proof.
I formed my findings from the fixed statement, argument, relevant Task contracts and mathematical inputs before checking the dependency decisions and the coverage of their reviews.
I received no development discussion, author defenses or prior verdict on C2064.
I find (1)–(4), the kernel and closedness assertions and all the integral consequences correct.
The choice in each of (1)–(3) works simultaneously for the specified heights and integrals.
There is no uniqueness assertion, and the explicit constant in (4) concerns one prescribed height.
This is an estimate on abelian cosets, with no conclusion on completion of [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) or [A0003 v3](../../tasks/Yin_T_A0003_v3.md#contract).

### Cubes and the estimate at one height

Each vertex has Haar marginal, so changing a representative on a null set has no effect on the product calculation.
Conditionally on the base point, the sum of the increments indexed by \(I\) has Haar distribution on \(W_I\) by surjectivity of addition and translation invariance.
This also gives \(M_I M_J=M_{I\cup J}\), even with coincident subgroups.
Conjugating translation by multiplication by \(e_{h_j}\) gives exactly \(T_{j,w}\).
The quotient averages are thus orthogonal projections after conjugation, and commutation follows from commutation of the twisted translations.
Consequently \(P\) is the stated signed average and \(1-P\) takes square integrable functions into the sum of the square integrable eigenspaces.

The event \(|\Delta f|>t\) costs its entire probability in \(d\), including at zero.
Markov's inequality and the extra tail cut give \(\mu(B)\le(2N+1)d\) for \(d>0\).
At a surviving base point, \(I\subseteq J\) keeps the vertex outside \(B_J\) by \(W_J\)-invariance.
Otherwise the ratio of thresholds for \(I\cup J\) and \(J\) is at most \(\eta\).
The union bound over the \(N^2\) pairs therefore gives conditional failure probability at most \(1/(4N^2)\).
The subdivision identity uses \(T_{j,w_j}T_{j,v_j-w_j}=T_{j,v_j}\).
In each expanded term the random increments have product Haar law, and the base is the corresponding surviving vertex.
A union bound costs at most \(N/(2N)\) even though the terms use the same random choices.
This proves (7) for almost every good cube, also for repeated vertices and at \(t=0\).

On good cubes \(\Delta r_l=\Delta f\) since the accumulated correction lies in \(S\).
For \(t>0\) the squared modulus there is bounded by \(N^2t^2\min(1,|\Delta f|^2/t^2)\).
At zero the good part vanishes.
The bad part of the average restricted to \(A\) has norm at most \(\|\Delta r_l\|_2/(2N)\le\|r_l\|_2/2\) by conditional Cauchy–Schwarz and the Haar marginals.
All these averages operate on the bounded initial cut or on square integrable iterates.
In (8), for \(td>0\) the limiting upper bound on the clipped cost is
\[
  \big[N(2N+1)\eta^{-m}+4N^2\big]d .
\]
The extra \(N\eta^{-m}d\) in (4) allows a finite iterate.
When \(td=0\), geometric decay gives convergence of the correction series in \(\ker P\), with residual zero on \(A\).
This gives the required rank bound if \(d>0\).
For \(d=0\) the tail cut can have arbitrarily small measure, so closedness below suffices.

### Restriction and transfers

The induction starts with the identity product and the zero sum space.
For each fixed tuple of earlier increments the product on \(f_m\) equals that on the total sum, since each earlier summand is killed.
There are \(2^{m-1}\) phases and translates, giving a cost factor at most \(4^{m-1}\) at every single height by clipping the square bound, or by the union bound at zero.

For a missed coset, the nonzero class of \(h_j-h_m\) modulo \(E_j+E_m\) admits a value \(-1\) if its order is infinite, or a root of unity nearest \(-1\) among roots of its order otherwise.
Its distance from \(1\) is at least one.
Extending by successive roots yields an increment acting by a scalar difference of at least that modulus.
For a meeting coset, division by \(e_{h_m}\) leaves the multiplier \(w(h_j-h_m)=w(r_j)\) and the shift \(w|_{E_m}\).
Extension from \((E_m+E_j)/E_j\) realizes every required shift.
The \(D_t\) bound for each fixed tuple therefore passes to the quotient before integration in the increments, without choosing measurable lifts.
Removing the monomial from a single eigenspace and averaging bounded radial truncations identifies the invariant functions with pullbacks from the quotient.
This proves the claimed intersection formula and also gives closedness of each \(V_j\) by the fixed translation equations.

Applying shorter (1) moves the intersection terms of \(f_m\) to earlier positions, leaving a controlled last summand.
Shorter (2) applies to the remaining sum by the two-term clipped inequality.
This establishes single-height (2) without using closedness at length \(m\).
Summable square roots of \(D_1\) for successive differences along a convergent subsequence then give summable probability distances for each component, hence limits in its closed eigenspace.
This closes the induction for \(d=0\) and proves the kernel equality.
For zero total the last residual has zero cost and vanishes.
Splitting \(f_m\) in the shorter intersection list and adding \(a_{mj}\) to \(f_j\) leaves a zero sum of length \(m-1\).
The sign \(a_{jm}=-a_{mj}\) recovers the original entries, and the two-term inequality controls the modified costs.
The empty intersection list forces \(f_m=0\) in this case.

### A common choice

I checked [C1931 (5) and its proof](../../claims/Yin_C_A1931_v1.md#combining-the-scales) for functions on finite measure spaces, including finite direct sums and an error measured on a separate space.
The two comparisons in its (4) follow here by clipping and by restricting off the added support.
For nonzero \(W\), successive crossings satisfy \(d_{i+1}\le d_i/2\) and \(v_{i+1}\ge 2v_i\) for \(v=t^2d\), with equality in at least one comparison by continuity.
At \(s^2=v_{i+1}/d_i\) both approximation costs are at most \(2K d_i\).
Splitting \(B_{i+1}-B_i=L_i+R_i\) gives \(\|L_i\|_2^2\le16K^2v_{i+1}\) and \(D_0(R_i)\le16K^2d_i\).
The small parts preceding index \(i\) have summed norms bounded by \(4K\sqrt{v_i}/(1-2^{-1/2})\).
The large parts from \(i\) onward have union of supports of measure at most \(32K^2d_i\), giving convergence in measure and a correction in the closed space.
The crossing equality controls the intermediate heights by monotonicity of the cost or its product with \(t^2\).
The actual initial rank estimate covers the lower end.
If crossings stop, \(v_\infty\le2v_{\rm last}\).
For the endpoint approximation, convex combinations approaching the infimum of the square norm of the low parts in successive tail convex hulls are Cauchy by the parallelogram identity applied to their midpoints.
The corresponding high parts vanish in measure by summability of their support measures.
Closedness supplies the endpoint approximant, so the final square estimate covers all higher levels.
For \(W=0\) closedness alone suffices.
The [selected C1931 decision](../../claims/Yin_C_A1931_v1.md#decision-reviewed-common-direction) and [R1897](Yin_R_A1897_v1.md#finding) cover this argument including both endpoints.

For \(S\), cutting a controlled representation at \(u\) preserves the eigenspaces and costs at most \(m u^2\sum_j D_u(b_j)\) in squared norm and \(\sum_j D_u(b_j)\) in rank.
For the closed zero-sum subspace in the direct sum, the paired cuts of (3) preserve antisymmetry and membership at each end.
Their costs are at most \(2(m-1)u^2\sum_{i<j}D_u(a_{ij})\) and \(2\sum_{i<j}D_u(a_{ij})\), respectively.
These verify (5) with constants depending only on \(m\) in both applications.
Taking \(t\downarrow0\) preserves the choices by monotone convergence.
Using the simultaneous decomposition at each shorter transfer step proves simultaneous (3).
Finally \(r\min(1,y/r)=\min(r,y)\), so Tonelli gives the claimed integral formula by integrating \(F'\) from zero to \(y\).
The quadratic endpoint follows from \(\min(t^2,y)\uparrow y\), also for infinite integrals.

### Source scope

The restriction calculation agrees with [C2062](../../claims/Yin_C_A2062_v1.md#removing-a-factor-and-intersecting-with-its-eigenspace) and is established locally without its cohomological argument.
The [Aus13 source unit](../literature/Aus13/Yin_U001.md#approximate-solutions) identifies the circle-valued comparison in Theorem C, pages 15–16 of arXiv v5, and the averaging issue on page 70.
I checked the attribution against that unit only.
The comparison supplies no estimate used here.
I found no missing substantive source input.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2064 v1 proposal](../../claims/Yin_C_A2064_v1.md#decision-initial) | Fixed proposal of 2026-12-27T10:15 UTC and actual roles of all selected inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2064_v1.md#statement) | All hypotheses, (1)–(4), kernel, closedness, intersections, common choices, rank, powers and logarithms. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2064_v1.md#argument) | Whole proof including (5)–(8), null sets, constants, degenerate cases, induction, both scale applications and integration. |
| [Finding](#finding) | [C1931 selection](../../claims/Yin_C_A1931_v1.md#decision-reviewed-common-direction) | Dependency limited to the argument following (5) for one correction at all heights. |
| [Finding](#finding) | [C1931 scales](../../claims/Yin_C_A1931_v1.md#combining-the-scales) | Proof, endpoints and applicability to the two closed subspaces with separate error measures. |
| [Finding](#finding) | [C2062 restriction](../../claims/Yin_C_A2062_v1.md#removing-a-factor-and-intersecting-with-its-eigenspace) | Support for comparison and the locally repeated restriction calculation only. |
| [Finding](#finding) | [Aus13 U001](../literature/Aus13/Yin_U001.md#approximate-solutions) | Source-unit comparison on the circle target and integrability of Euclidean averaging only. |

---
author: Yin
---

# Independent review of the two retention probabilities in C1911

## Finding

At 2026-12-26T05:26 UTC I independently checked the full statement and argument of [C1911 v1](../../claims/Yin_C_A1911_v1.md#decision-initial) for Yin.
I worked in a separate agent context and took no part in developing the proof.
I formed my findings from the fixed mathematics, the three contracts and the arguments of C1909 and C1910 before checking the selected dependency decisions and their review coverage.
I received no development discussion, author defense or prior verdict on C1911.

The proof establishes (1), including the moving cutoff, the arithmetic bounds, the first two orders and the three tests at order three.
Here \(m\) is the positive integer order of the finite expansion in [C1909](../../claims/Yin_C_A1909_v1.md#statement).
This convention matters.
For example, with the single row \(Y=(1,1)/\sqrt2\) on the trivial group and \(K\) its kernel projection, \(F(p)=p^2K\).
A real exponent parameter \(m=3/2\) would give \(R_m(p)=K/2\) and \(P_m=0\).

### The two bounds and the limit

Put \(A=A_m\) and \(P=P_m\).
In C1909 a disconnected minimal dependence would have diagonal Gram blocks bounded below by \(\gamma^2\) and off-block norm at most \(\gamma^2/2\).
Eliminating a coordinate with a minimal relation therefore splits each short kernel over the connected components.
The rooted tree count gives a multiplicity bound \(M=\sum_{j=1}^m(16m^2/\gamma^4)^{j-1}\).
Thus \(\sum K_S\le\sum E_S\le MI\) over the indicated connected sets, where \(E_S\) denotes coordinate projection.
The common nullspace of the summands is the orthogonal complement of the stated span.
Equivariance and the finite rooted sets give the group-ring assertion.

For every sample, restricting the sum to \(S\subset D_p\) preserves the bound \(M\) and puts its range in the sampled kernel.
Taking expectations gives \(F(p)\ge p^m A/M\).
For the upper bound each alternating sum on a connected \(S\) is bounded above by \(2^{|S|}K_S\), since every subset kernel is contained in the whole kernel.
The uniform norm remainder in C1909 gives the error \(O_{m,\gamma}(p^{m+1})I\) in (2).
Its proof uses the continuous majorant with the same coefficients on at most \(m\) sites and passes that majorant to the countable limit by strong convergence.
The lower estimate uses kernel inclusion, avoiding a continuity assumption at the zero eigenvalue.
This covers the whole interval of cutoffs in the claim.
The common uniform variables and Borel spectral calculus yield measurable matrix entries, hence measurable squared \(L^2(\mathrm t)\) norms by summing squared entries over the finitely many root columns and countably many sites.

Write \(Q=I-R_m(p)\) and \(H=\mathbf1_{(0,p^{m-1/2}]}(A)\).
Scaling (2) by \(p^{-m-1/2}\), adding the identity and reversing the order on inversion gives (3).
In particular \(HQH\ge cH\), so
\[
 HQ^2H\ge (HQH)^2\ge c^2H .
\]
Taking the trace and using \(H\le P\) proves the lower estimate in (4) without squaring an inequality between noncommuting operators.
For the upper estimate the two input spaces \(P\) and \(I-P\) contribute separately by traciality.
Use \(Q^2\le Q\) on the first and \(R_m(p)^2\le R_m(p)\le p^{-m-1/2}F(p)\) on the second, where compression kills the term in \(A\).
The scalar upper bound on the positive spectrum tends to zero and is dominated by one.
The remaining term is \(O_{m,\gamma}(n\sqrt p)\), proving the limit even when \(A=0\).

### Both integrals

For \(a=m-1/2\), the lower distribution integral up to \(p_0\) is
\[
 a^{-1}\int_0^{p_0^a}b_A(v)\,\frac{dv}{v}.
\]
Extending the upper endpoint to one inside this formula costs at most \(n\log(1/p_0)\).
Integration in the opposite order counts each positive spectral value \(v\) with weight \((-\log v)_+\).
The zero atom contributes nothing.
For the upper estimate the substitution \(s=\sqrt p\) gives the weight \(2\log(1+M\sqrt{p_0}/v)\), at most \(2(-\log v)_++2\log(1+M\sqrt{p_0})\).
The error in (4) is integrable and the difference of two positive contractions has norm at most one on the remaining interval.
These nonnegative integrations justify (5) with extended values.

With \(p=e^{-t}\), write \(h(t)=R_m(e^{-t})-P\) and \(g(t)=h(t)-h(2t)\).
If \(h\) is square integrable the dilation has norm \(2^{-1/2}\) and both inequalities in (6) follow.
Conversely, if \(g\) is square integrable, the first \(l\) dilates \(g(2^jt)\), starting at \(j=0\), sum to \(h(t)-h(2^lt)\).
Their norms sum to at most \(\|g\|_{L^2(dt)}/(1-2^{-1/2})\).
The established limit applies at every \(t>0\), so Fatou gives the missing bound on \(h\).
This excludes a finite comparison integral with infinite logarithmic loss.

### Arithmetic and the first two orders

On \(j\le m\) columns, the positive eigenvalues of the integral Gram matrix have product between one and \(R^{2j}\).
The least positive singular value after division by \(R\) is at least \(R^{-j}\).
Compression of the kernel complement projection increases the normalized Gram form and preserves its kernel.
For both choices the polynomial \(q_S\) annihilates the positive spectrum, and its nonzero integral constant term divides \(\lfloor R^{2m}\rfloor!\).
The zero matrix gives \(q_S=1\).
Before scaling, the sum of absolute coefficients is at most \(nmM\) by counting the root rows.

Zero columns are isolated and contribute their singleton projections.
Each nonzero parallel class has \(\sum_i|a_i|^2\le1\) and \(|a_i|\ge\gamma\), so it is finite and every pair in it meets the graph threshold.
The pair vectors have squared lengths at most \(\|a\|^2\) and the off-diagonal entries of the sum of their outer products are \(-\overline a_i a_j\).
Dividing the sum by \(\|a\|^2\) thus gives the projection onto \(\ker a^{\mathsf T}\), dominated by the sum of the normalized line projections.
This also covers singleton nonzero classes.
The projection is supported on finite classes with finitely many orbits, and each orbit with trivial stabilizer contributes its ordinary kernel dimension to the trace.
On a torsion-free group the finite stabilizers are trivial.
In both orders the positive spectrum starts at or above one, giving zero logarithmic loss.

### The graph tests and their scope

The incidence norm before scaling is at most \(\sqrt{2\cdot24}\).
The graph is simple, so up to three edges give a forest or one triangle.
Transport along a tree removes all edge phases by diagonal unitaries, and the product condition gives consistency on the closing edge.
The resulting integral restriction admits \(\gamma=8^{-3}\) after scaling.
There are no smaller dependencies, and the triangle chain has three entries of modulus one and spans its kernel.
Thus each contributing projection is one third of the outer product of its triangle column, giving \(A_3=B_3=BB^*/3\).

The edge adjacency degree is at most \(46\).
For \(|z|\le1/(32\cdot46)\) the absolute weight through one root at size \(j\) is bounded by
\[
 (4\cdot46)^{j-1}\bigl(|z|e^{1/32}\bigr)^j .
\]
This is summable uniformly, and \(K_S\le E_S\) with Cauchy–Schwarz bounds the operator norm of each size sum by the same quantity.
Each size has finitely many boundary sizes.
For real retention in this interval the rooted count also excludes an infinite component almost surely, and distinct components have disjoint vertex images.
The norm-convergent polynomial series therefore represents the exact mean near zero.
Its trace coefficients agree order by order with C1909 (3), since a gap exists for every fixed order on the fixed invariant operator.
No common gap over all orders is required.

The limit is the range projection of \(B\), and its trace is the limit of the traces by the finite trace inequality with factor \(\sqrt n\).
In [C1910](../../claims/Yin_C_A1910_v1.md#allowing-three-triangles-per-edge) tree differences inside each disk leave one walk column and identity pivots.
The listed triangles exhaust the graph because consecutive ring vertices have just one common old neighbor, even at repeated visits.
The walk phases cancel on the paths and give the prescribed coefficients on the cycles.
The two-sided changes therefore give the integral rank shift and preserve the projection test by affiliated Gram inversion in both directions.
This checks the [rank test](../../tasks/Yin_T_A0001_v1.md#contract) on each fixed torsion-free group and the [complete deletion test](../../tasks/Yin_T_A0003_v3.md#contract) in the actual division closure on each fixed finitely generated torsion-free group, with all finite matrix sizes allowed.

For ordinary graphs with \(n\) edge orbits there are at most \(n\) triangle orbits by counting the free incidence orbits.
In particular \(BB^*\) has total absolute coefficient sum at most \(9n\).
Its positive logarithmic contribution is bounded at fixed \(n\), and dividing by three changes its negative contribution by at most \(n\log3\).
Conversely C1910 constructs ordinary graphs with bounded orbit counts and bounded singular threshold factors at bounded integral input complexity.
The threshold factors cost bounded logarithmic intervals, and passing from \(B\) to \(BB^*\) doubles the omitted logarithm.
These comparisons give both directions for [individual finiteness and uniform bounds](../../tasks/Yin_T_A0006_v2.md#contract), with the same groups under test.
The lower tail in C1910 on the finitely presented group with torsion has divergent integral in logarithmic coordinates.
The bound \(n\log(1/c_0)\) away from zero applies to the two deterministic means and requires no joint sampling rule.

The selected decisions of C1909 and C1910 and the bindings of [R1874](Yin_R_A1874_v1.md#review-bindings) and [R1875](Yin_R_A1875_v1.md#review-bindings) cover the inputs used here.
I found no missing substantive source for C1911.
I used the established deletion criterion and torsion example through C1910 at their stated scopes, without a new audit of all earlier proofs or external sources.
The three equivalences do not decide the remaining torsion-free questions or certify Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Initial decision](../../claims/Yin_C_A1911_v1.md#decision-initial) | Fixed proposal dated 2026-12-26T05:24 UTC and its two selected dependencies. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1911_v1.md#statement) | All of (1) at each positive integer order, Borel cutoffs, arithmetic bounds, low orders and the three graph tests. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1911_v1.md#argument) | Complete proof including (2)–(6), convergence with infinite logarithmic loss, finite kernels, analyticity and both directions of the transfers. |
| [Finding](#finding) | [C1909](../../claims/Yin_C_A1909_v1.md#decision-reviewed-small-retention) | Gaps, connected sets, uniform norm remainder at varying thresholds, component sums and trace coefficients. |
| [Finding](#finding) | [C1910](../../claims/Yin_C_A1910_v1.md#decision-reviewed-all-triangles) | All triangle columns, fixed-group rank and projection transfer, uniform singular comparison, complexity and divergence with torsion. |

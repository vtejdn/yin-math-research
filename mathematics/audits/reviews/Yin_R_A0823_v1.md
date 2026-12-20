---
author: Yin
---

# The sharp second moment bound for affiliated groups and its spectral counterexamples

## Finding

At 2026-12-20T05:07 UTC I completed an independent initial review for Yin of [C867 v1 as registered at 2026-12-20T05:02 UTC](../../claims/Yin_C_A0867_v1.md#decision-initial).
I was a separate agent with no role in proof development.
I read the statement and argument, consulted [A0009](../../tasks/Yin_T_A0009_v1.md#flexible-milestones) for scope and checked the named inputs at their uses.
I formed my findings before consulting the independent reviews of the supporting claims listed below.
I received no proposer discussion, defense or earlier review of C867.

The argument proves the full statement.
In particular the bound is sharp as a supremum over matrix sizes, and the same pair of commuting contractions works for the entire prescribed countable family and every exponent in (3).
The example may depend on that family.
This finding concerns the spectral integration test and makes no completion judgment on A0009.

### The group and the commutant

The inclusion of the abstract group into the affiliated units extends linearly to a unital algebra homomorphism.
The left regular representation separates the group algebra on the identity vector, and the sum of the absolute coefficients bounds the norm in every unitary representation.
Consequently the full group completion has exactly the representation property required by C863, even for an uncountable group.
After conjugation, unitarity on the group makes involution agree with inversion there and gives precisely a star representation of the completion.
Thus C863 gives the unique positive balanced minimizer at every finite cost, even if \(M_2=\infty\).
For each spectral involution, unitarity after conjugation is equivalent to the corresponding conjugated idempotent being an orthogonal projection.
C860 identifies the pullback of each normal resolution by uniqueness, and the simple integral argument in C864 recovers the normal operators in the opposite direction.
Passing from the free product of order-two groups in C864 to its image leaves all admissible similarities unchanged.

For \(M_2=M<\infty\) the inverse belongs to the group, so the two terms in the logarithm bound have \(L^2\) norms at most \(M\).
The displacement is at most \(4M\).
In the [BHL21 scope check](../literature/BHL21/Yin_U001.md#separability-in-the-applications), countably many polar parts and truncations generate a tracial algebra with separable \(L^2\) and unchanged spectral laws.
This gives completeness on each Cauchy sequence.
A midpoint for a pair remains a midpoint after adjoining any third point because all the distances are preserved.
The midpoint inequality therefore holds against the entire orbit.
The radius estimate of C862 forces a unique center fixed by the group, with no countability assumption on that orbit.
The identity \(gAg^*=A\) gives \(U_gU_g^*=I\) for \(U_g=A^{-1/2}gA^{1/2}\).
Affiliated invertibility gives the reverse identity and hence a bounded unitary.

For \(P=A^{-1/2}\), \(D=SP^{-1}\) and \(V_g=SgS^{-1}\) unitary, \(DU_g=V_gD\) gives \(U_g^*D^*DU_g=D^*D\).
The bounded resolvent of \(H=D^*D\) therefore lies in the common commutant and recovers all spectral projections of \(H\).
Conversely \(H^{1/2}P\) unitarizes every element for each positive affiliated unit \(H\) of this commutant.
The omitted left polar unitary preserves both norms.
The adjoint of the inverse gives the second factor in the order \(H^{-1/2}P^{-1}\).

These are precisely the two terms of [C864 (4)](../../claims/Yin_C_A0864_v1.md#reduction-to-a-positive-variable-in-the-commutant).
Scaling \(H\) balances them when finite, and either infinite term gives infinite objective.
The truncation pairing there uses contractions on opposite sides and lower semicontinuity under convergence in measure.
The expectation preserves the pairing against each bounded truncation of \(H,H^{-1}\).
In the compact interval argument the two expected weights have full support by faithfulness, excluding endpoint eigenprojections at finite objective.
The increasing lower semicontinuous functions on that interval have intersecting closed sublevels at the supremum of their minima whenever it is finite.
An infinite supremum forces every limiting value to be infinite.
Thus (4) of C867 requires no prior integrability of \(P^{\pm1}\).

### Averaging and the sharp constant

The truncated product is \(f_m(P^{-2})g f_m(P^2)\), where \(f_m(x)=\min(1,\sqrt{m/x})\) for \(x>0\).
Its squared norm equals the stated trace by cyclicity and is bounded by \(M^2\).
Conjugation permutes the orbit of \(D_m\) and preserves the Hilbert norm.
The unique element of smallest norm in its closed convex hull is therefore fixed.
An ultraweak cluster point of approximating convex combinations has operator norm at most \(m\) and agrees with the minimum by pairing with bounded elements, dense in \(L^2\).
Pairing with the commutant identifies this element with \(\Phi(D_m)\).
Passing the uniform trace bound to this limit by pairing with \(F_m\) gives
\[
  \|\Phi(D_m)^{1/2}\Phi(F_m)^{1/2}\|_2^2
       =\tau(F_m\Phi(D_m))\le M^2 .
\]
The trace norm is bounded by this \(L^2\) norm because \(\tau(I)=1\).
This gives (1) without averaging unbounded operators.
For \(M_2=\infty\) the extended inequality holds automatically, and for \(M_2=1\) the lower bound \(1=|\tau(SS^{-1})|\le\|S\|_2\|S^{-1}\|_2\) forces equality.

The function \(t+t^{-1}-2\) increases from zero to infinity on \(t>1\).
In the sign example the cross coefficient is \(-(t+t^{-1}-2)\) and \(\tau(pDpD^*)\ge0\).
Each rank-one idempotent has ordinary trace norm \(\|P^{-1}e_i\|\|Pe_i\|\) for the corresponding coordinate vector.
Summing the \(k\) equal values and dividing by \(k\) gives exactly their common value as the cost by C859.
Its square is \(1+(1-1/k)(M^2-1)\), which tends to \(M^2\) for fixed \(M\).
In C861 the spectral idempotent at zero has squared \(L^2\) norm \(\frac12\sum_n w_n(1+n^2)=\infty\) while the whole variation is \(\sum_n w_n\sqrt{1+n^2}<\infty\).
Its reflection cannot be in \(L^2\), yet the finite variation supplies a similarity for the group it generates.

### The two partitions

The common conjugation preserves commutation and the divisor \(L^2=\|P\|\|P^{-1}\|\) makes both coordinates contractions.
With \(f=I-p_0\), the two terms of degree one for the first partition are \(f e_{ii}p_0\otimes f\) and \(f e_{ii}p_0\otimes p_0\).
The first tensor factor has sole nonzero singular value \(\sqrt{m-1}/m\), so the sum has normalized trace norm \(\sqrt{m-1}/m^2\).
The degree two terms vanish and the positive diagonal part has trace \(1/m\).
This verifies both marginal bounds by symmetry.
Since \(\sum_n w_n\sqrt{h_n}<\infty\), the row bounds give countable additivity in trace norm by cutting off a tail of rows.
The compactly supported integrals give the two coordinates row by row and C860 recovers exactly these measures.

For a joint basis vector the squared column lengths of \(P,P^{-1}\) are \(\tau_n(P^2),\tau_n(P^{-2})\) by constant diagonals.
The \(m^2\) equal ordinary trace norms cancel the normalization in their sum.
The contributions of \(p,q\) alone give the lower bound \(L^2(m-1)/m^2\ge h_n/2\).
A common similarity would orthogonalize both marginals, hence all products on a finite grid of their cells.
By C859 (5) its cost bounds the sum of their trace norms.
Isolating the distinct coordinate values in any finite initial segment separates all joint atoms within each of its rows, even if some values coincide across rows.
The trace norms add across rows, so this lower bound diverges with \(\sum_n w_n h_n\).
This proves infinite joint cost and hence infinite group cost.

### Uniform tails and the factor

The intervening similarities cancel in each word, leaving one conjugated diagonal sign.
For any contraction in its place the degree two term has rank at most one.
On its kernel the norm is at most \(2L+6\le8L\).
The degree one terms have ranks at most \(2m-2\) and one, so the common kernel of all three terms has codimension at most \(2m\) and the remaining norm is at most six.
These subspaces give the claimed singular counts with strict upper tails, also at the thresholds.

For fixed \(n\), the two summands in (5) are \(128h_n\) and \(h_n^2\) times the ratios \(\psi_i(t)/t^2\) at their respective growing thresholds.
Both tend to zero along powers of two.
Only finitely many inequalities are imposed at each stage and \(L_n^2/(8L_n)\) also tends to infinity, so all doubling requirements can be imposed simultaneously.
Each monotone function is Borel and bounded on compact intervals.
For fixed \(i\) the rows \(n\ge i\) have a summable weighted bound \(w_n(\psi_i(6)+1)\), uniform over words.
After discarding a tail of arbitrarily small total bound, all remaining rows have zero contribution for sufficiently large \(R\).
This verifies (2) separately for every \(i\) on the same pair.

The common decreasing majorant is finite near zero.
Multiplying by \(t^2\) gives the coefficients \(36,128c_0/(n\log n),c_0/n\) with the latter two repeated by row.
They are bounded and belong to every \(\ell^a\) for \(a>1\).
The geometric weights have sum at most \(4/3\), and each integrates to \(1/2\) against \(dt/t\).
Convexity and nonnegative summation thus give (3), and boundedness of \(t^2D(t)\) gives the uniform moment bounds by integrating \(p t^{p-1}D(t)\) for \(0<p<2\).

In the even factors the binary digits have the fair product law, so intervals of lengths \(w_n\) partition the diagonal probability space modulo null endpoints.
The odd factors contain the required dyadic matrix algebras with normalized traces.
Multiplying each row by its even projection and summing gives a unital trace-preserving normal inclusion by orthogonality and the product trace.
The inclusion extends by truncation to the affiliated operators, preserving the singular laws.
C860 fixes the same marginal resolutions, and the inclusion assertion of C864 preserves the costs, including infinity.

### Inputs and source scope

I checked the cited arguments at these uses and relied on the unchanged independent coverage of [R815](Yin_R_A0815_v1.md#finding), [R816](Yin_R_A0816_v1.md#finding), [R817](Yin_R_A0817_v1.md#finding), [R818](Yin_R_A0818_v1.md#finding), [R819](Yin_R_A0819_v1.md#finding) and [R820](Yin_R_A0820_v1.md#finding) for C859 through C864 respectively.
I checked the [BHL21 source unit](../literature/BHL21/Yin_U001.md#bhl21-u001) against the convention on p. 24, Theorem 4.1, Proposition 4.3, the bounded geometry on p. 34, Proposition 5.7, Theorem 5.10 and Corollaries 5.15–5.16 of v2.
The corrected squared distance integral and positive thresholds for the inverse product in that unit give integrable majorants for simultaneous truncations.
[Bar06, Proposition 3.8](../../literature/pdf/Bar06--journal.pdf#page=10) covers the bounded orbit argument proved in C862.
I checked [FJR16 v2, Proposition I.2](../../literature/pdf/FJR16--arxiv-v2.pdf#page=3) and its [verification](../literature/FJR16/Yin_U001.md#fjr16-u001).
Only formula (2) enters, with the two bounded positive weights and one variable, including the approximation by strictly positive weights.

I accept the tracial product and predual facts of [AP18, Lemma 7.4.3 through Theorem 7.4.5](../../literature/pdf/AP18.pdf#page=119), the separability test in [Proposition 2.6.7](../../literature/pdf/AP18.pdf#page=54), the expectation in [Theorem 9.1.2 and Remark 9.1.3](../../literature/pdf/AP18.pdf#page=146), and the measure topology of [FK86, §§1.2, 1.4–1.5](../../literature/pdf/FK86.pdf#page=4) at the stated finite trace scope.
[AP18, §1.6](../../literature/pdf/AP18.pdf#page=28) supplies the indicated hyperfinite factor.
In the local AP18 draft the [statement of Lemma 14.3.3](../../literature/pdf/AP18.pdf#page=253) prints \(uhu^*=u\), whereas its [proof](../../literature/pdf/AP18.pdf#page=254) correctly gives \(uhu^*=h\).
C867 cites the proof and verifies the finite trace argument directly.
[Mig14 v1, Theorem 3.4](../../literature/pdf/Mig14--arxiv-v1.pdf#page=3) is a bounded comparison only.
Its last proof sentence on p. 4 writes \(s=a^{1/2}\), although the preceding calculation gives \(s=a^{-1/2}\) in the theorem's convention \(shs^{-1}\).
Both powers satisfy the stated order bounds.
I verified these two source discrepancies on the page images.
Neither affects the argument or leaves an unresolved citation at the inspected uses.
I did not re-audit the complete external proofs.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0867_v1.md#statement) | All group, sharpness, marginal and joint cost, simultaneous tail, moment and factor assertions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0867_v1.md#argument) | Whole proof through (1)–(5), including both infinite cases, normalizations, rank estimates, simultaneous choices and transfer. |
| [Finding](#finding) | [C863](../../claims/Yin_C_A0863_v1.md#decision-reviewed-trace-duality) | Group algebra representation and unique balanced optimizer for finite cost. |
| [Finding](#finding) | [C864](../../claims/Yin_C_A0864_v1.md#decision-reviewed-family-integration) | Spectral involutions, equality of feasible sets, commutant reduction, fidelity limit and inclusion. |
| [Finding](#finding) | [C862](../../claims/Yin_C_A0862_v1.md#decision-reviewed-common-direction) | Radius minimization and finite partitions on a product of rows. |
| [Finding](#finding) | [C861](../../claims/Yin_C_A0861_v1.md#decision-reviewed-integrated-metric) | Block idempotent with finite variation and divergent second moment. |
| [Finding](#finding) | [C860](../../claims/Yin_C_A0860_v1.md#decision-reviewed-resolvent-variation) | Unique representing resolutions, individual tests and preservation in the larger algebra. |
| [Finding](#finding) | [C859](../../claims/Yin_C_A0859_v1.md#decision-reviewed-minimal-metric) | Finite partition norm bounds, minimum cost and spectral integral. |
| [Finding](#finding) | [BHL21](../literature/BHL21/Yin_U001.md#separability-in-the-applications) | Logarithm group, geometry, spectral continuity and extension to an arbitrary ambient algebra. |
| [Finding](#finding) | [AP18](../../literature/pdf/AP18.pdf#page=28) | Hyperfinite factor and the tracial results at the locators above. |
| [Finding](#finding) | [AP18 averaging](../../literature/pdf/AP18.pdf#page=254) | Proof of Lemma 14.3.3 on printed p. 248 for attribution. |
| [Finding](#finding) | [Mig14](../literature/Mig14/readme.md#yin) | Bounded group comparison in Theorem 3.4 of v1, with the direction qualified above. |
| [Finding](#finding) | [FJR16](../literature/FJR16/Yin_U001.md#fjr16-u001) | Single fidelity infimum in Proposition I.2 (2) used through C864. |
| [Finding](#finding) | [FK86](../literature/FK86/Yin_U001.md#measure-topology-interface) | Algebra operations in measure for a finite trace. |

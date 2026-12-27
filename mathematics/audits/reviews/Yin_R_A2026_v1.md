---
author: Yin
---

# Character differences and exact transfers on abelian cosets

## Finding

At 2026-12-27T09:42 UTC I completed an independent mathematical review for Yin of the full statement and argument selected in [C2059 v1, initial decision](../../claims/Yin_C_A2059_v1.md#decision-initial).
I was a separate review agent with no role in the proof's development.
I formed my findings from the fixed mathematics, the relevant [A0003 v3 contract](../../tasks/Yin_T_A0003_v3.md#contract) and the necessary inputs before checking the selected dependency decisions and their review coverage.
I received no development discussion, proposed resolution or earlier verdict on C2059.

The proof establishes (1), including its uniform bound, and the full criterion (3) and transfer assertion under (2).
For the latter conclusions the proof uses the stated family of coefficient spaces and an individual clearing polynomial for each coefficient.
There is no such requirement in (1).
These statements leave the universal finite-rank criterion and the deletion question of A0003 undecided.

### The Hilbert space identity

For any subgroup the left regular action on its right cosets is a direct sum of copies of its own regular action.
This gives the faithful trace-preserving inclusion, also for spectral projections and affiliated operations, used from [C373 v3](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients).
The division-ring assumption of its later tensor argument is unnecessary here.
Truncation by spectral projections therefore detects the same squared norm in either group and places the Fourier vector of a square integrable subgroup operator in the subgroup.

For \(x_j=g_i^{-1}g_j\), conjugating \(v_{j,H_j}\) by \(x_j\) gives \(v_{j,p_j}\).
The right lamp centralizes the whole affiliated algebra of \(H_j\) by spectral calculus, so its difference kills \(x_j f_j\).
The left and right multiplications commute across families.
The product of the differences is bounded on \(L^2\) and takes the same value on \(g_i^{-1}u\) and \(f_i\) in the affiliated algebra.
At acting label \(h\) the right lamps move to \(hH_j\), giving the asserted multiplier of \(\widehat u(g_i h)\).
Only the smaller group with acting subgroup \(H\) remains.
For a missed coset the two sites have disjoint \(H\)-orbits, so averaging the sign change on the first orbit removes just the left term.
Undoing the surviving right multiplication by \(-v_{j,H_j}\) deletes this factor on both sides.
This gives (1) directly when \(J\) is empty.
For each remaining family the translations of \(H/E_j\) commute with the \(H\)-action, which justifies (4) by multilinearity.

For \(A=A_{j,N}\) the squared eigenvector error is \(|hA\mathbin{\triangle} A|/|A|\), since the coefficient at the translated index acquires the factor \(\chi_j(h)\).
The given boxes work also for a finite quotient by taking the whole quotient.
Matching the lamp indices gives fourth moment \(2-|A|^{-1}\).
Independence gives the product bounds, and telescoping gives convergence in each acting coordinate in (5).
The two coordinate norms are each at most \(2^{|J|}|\widehat u(g_i h)|\).
Their squared majorants are summable, proving (5) and the asserted bound on \(a\).

For (6) the polynomial approximation is applied to the product of maps on \(f_i\).
Each error is a finite sum of terms with a middle factor tending to zero in measure, possibly after a trace-preserving rotation, and outer factors uniformly bounded in \(L^2\).
Indeed each outer product uses at most one translate per family.
For \(d_X(s)=\tau(1_{(s,\infty)}(|X|))\), intersecting the range of \(1_{[0,t]}(|Y|)\) with the kernel of \(1_{(s,\infty)}(|X|)Y\) costs at most \(d_X(s)\) in trace by polar decomposition.
The product there has norm at most \(st\), giving \(d_{XY}(st)\le d_X(s)+d_Y(t)\).
Two applications with fixed large outer thresholds give uniform control in \(N\).
The polynomial case follows on each monomial, so the measure limit holds for \(f_i\).

If \(b-a\ne0\), right multiplication by its inverse on the support gives \(V_N P\to0\) in measure for a fixed nonzero projection \(P\) in the acting algebra.
Factoring the trace at the identity gives \(\|V_N P\|_2^2=\tau(P)\), while compression of \(V_N^*V_N\) gives \(\|V_N P\|_4^4\le 2^{|J|}\).
Consequently
\[
  \tau(P)\le \varepsilon^2+2^{|J|/2}d_{V_NP}(\varepsilon)^{1/2}.
\]
Taking \(N\to\infty\) and then \(\varepsilon\downarrow0\) contradicts faithfulness.
This proves (1) without assigning Fourier coefficients to the individual unbounded summands.

### Localization and the character equation

A nonzero Laurent polynomial vanishes on a Haar-null set by induction on the number of variables and the one-variable root bound.
Translations make \(\mathcal B(H)\) a Laurent module, so clearing denominators proves (2).
Restriction, translation and extension by zero split a sequence supported on finitely many cosets by successively subtracting its restriction to each coset.
This proves the support test in both directions, including empty support for \(W_{-1}\).

For injectivity in (7) multiply a finite kernel relation by a common denominator for the scalar fractions, the representatives in each subgroup and the lower rank expression for their image.
This acts invertibly on the tensor sum.
Absorbing monomials from \(A\) into the second factor leaves one term \(z^s\otimes b_s\) per occupied coset of \(A\).
Different primitive rank \(d\) groups have different rational spans, so the intersection of two such cosets from different groups has rank less than \(d\) if nonempty.
Parallel distinct cosets are disjoint.
Thus each \(b_s\) has support in a finite union of lower rank cosets inside \(A\), even after including the cleared lower rank expression.
Each tensor vanishes by the test.
For \(d=0\) this forces \(b_s=0\).
Surjectivity follows from the definition, and the character actions preserve the summands because they respect scalar balancing and the filtration.

For (8), \(U_\chi=q(R_\chi q)(R_\chi f-\chi(h_0)f)\) lies in \(W_{d-1}(H)\).
For a fixed finite set of distinct candidate exponents of \(p\) and a fixed lower rank cover, the outside coefficients of \(pU_\chi\) give rows with Laurent entries in the parameter.
There are countably many choices of these data.
If every choice had a nonzero maximal minor using every column, the possible parameters would be contained in a countable union of null sets on the torus dual to \(H/E\).
Primitivity ensures this is a torus.
Thus some choice has deficient column rank over the rational function field, even with infinitely many rows, since full rank would have a finite witness.
Clearing a nonzero kernel vector gives the required joint polynomial.

The parameter coefficient chosen from \(p\chi(h_0)R_\chi q\) can be taken nonzero since the joint Laurent ring is a domain.
For the same coefficient of \(pq R_\chi g\), each monomial of \(pq\) fixes one class of the index of \(g\) modulo \(E\).
Its intersection with a supporting coset of \(A\) has direction \(A\cap E\), of rank less than \(d\) because \(E\) is primitive and \(A\not\subseteq E\).
The fixed cover controls the difference of the two coefficients.
Hence \(a g=a q f\) has lower rank support for a nonzero \(a q\), proving (8) excludes every nonzero such component.
All parameter comparisons are finite at each Fourier index.

Independence of the character choices now permits removing each transverse factor with all others fixed.
For the remaining factors the second tensor space is fixed pointwise.
An independent list over \(K_A\) stays independent after extension to \(K\), so each scalar coefficient satisfies the rational product equation.
The factor equals \(-R_\chi(1-\chi(h_j)R_{\chi^{-1}})\).
Thus [C2041 (6)–(7)](../../claims/Yin_C_A2041_v1.md#passing-to-actual-intersections) applies inside \(H\) alone.
In the ordered expansion the characters separate every index outside the union, and the [compatible retractions](../../claims/Yin_C_A1419_v1.md#passing-from-a-formal-relation-to-a-finite-identity) recover fractions from the partitioned series.
Their compatibility follows by restricting a finite relation to each membership class and translating to the common intersection, where all prescribed maps coincide.
Clearing denominators then extends the prescription to the fraction span.
The lifted terms lie both in \(W_d(H)\) and in the required translated spaces since \(A\subseteq E_j\).
Each solves the original equation, so subtraction lowers the rank until the remainder vanishes.
The reverse implication follows from the corresponding annihilating factor.

Take \(N\ge1\) divisible by all \([\operatorname{sat}E_j:E_j]\) and set \(H'=NH\).
If \(Nx\in E_j\), then \(x\in\operatorname{sat}E_j\), and conversely this membership implies \(Nx\in E_j\) by the choice of \(N\).
Thus \(H'\cap E_j=N\operatorname{sat}E_j\) is primitive in \(H'\).
The product of all finite-dual rotations of a denominator is invariant, nonzero and includes the original factor.
It commutes with the finite character projections, so after clearing it each projected component translates to an element of \(\mathcal B(H')\).
Missed cosets yield nonzero scalar factors by separation on \(H/(H'+E_j)\).
For meeting cosets a character on \(H'\) killing \(H'\cap E_j\) extends trivially across \(E_j\) and then by taking roots across the finite quotient.
The remaining phases \(\chi_j(a)\) are nonzero and the choices stay independent.
Translating the primitive decomposition back places each piece in the indicated original coset space.
Finally (1) with zero total and (3) split any chosen position.
Each transfer preserves (2) by extension and translation, so induction works also for coinciding cosets and point intersections.

### Sources and limits

I checked the subgroup and lamp interfaces against the scopes of [R275](Yin_R_A0275_v1.md#exact-one-sided-criterion-over-the-actual-subgroup-division-ring) and [R2008](Yin_R_A2008_v1.md#finding), and the ordered retractions against [R1375](Yin_R_A1375_v1.md#finding).
Only the lamp construction and the rational implication are needed from C2041.
Its specialization argument for rational inverses is never applied to general affiliated operators.
I accept the finite-trace topology in Fack–Kosaki §§1.2, 1.4–1.5 as recorded in FK86 U001 and the [series-field foundation](../literature/DR97/Yin_U005.md#malcev-neumann-foundation-and-optional-free-field-identification) recorded from Cohn, §4, Theorem 4.1.
All group traces here are finite and the order used for series is two-sided on the free abelian group.
I found no missing source for the mathematical inputs used here.
I did not re-audit the original source proofs or assess novelty.
C1934 and C1936 serve as comparisons only.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2059 v1 statement](../../claims/Yin_C_A2059_v1.md#statement) | Formula (1), its uniform norm bound, the family (2), equivalence (3) and the full exact transfer assertion. |
| [Finding](#finding) | [C2059 v1 argument](../../claims/Yin_C_A2059_v1.md#argument) | Whole proof, including both limits, (7), removal by (8), rational recovery, finite-index reduction and induction. |
| [Finding](#finding) | [C2041 v1](../../claims/Yin_C_A2041_v1.md#decision-reviewed-abelian-denominators) | Independent cyclic lamps and the rational character implication (6)–(7) within one free abelian group. |
| [Finding](#finding) | [C373 v3](../../claims/Yin_C_A0373_v3.md#decision-reviewed-subgroup-division-criterion) | Faithful subgroup embeddings for affiliated operations and the regular trace. |
| [Finding](#finding) | [FK86 U001](../literature/FK86/Yin_U001.md#measure-topology-interface) | Finite-tracial measure topology, closed operations and uniqueness of limits at the recorded source scope. |
| [Finding](#finding) | [C1934 v1](../../claims/Yin_C_A1934_v1.md#statement) | Comparison only with the two-direction hypotheses for arbitrary affiliated coefficients. |
| [Finding](#finding) | [C1936 v1](../../claims/Yin_C_A1936_v1.md#statement) | Comparison only with the ordering and finite-index hypotheses for arbitrary affiliated coefficients. |

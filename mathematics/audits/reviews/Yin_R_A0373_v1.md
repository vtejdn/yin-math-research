---
author: Yin
---

# Independent review of central cyclic extensions and truncation lengths

## Finding

At 2026-12-13T03:55 UTC I independently reviewed for Yin the [working-tree candidate of 2026-12-13T03:50](../../claims/Yin_C_A0431_v1.md#decision-central-cyclic-towers).
I received the fixed candidate, assignment and human objective in a separate context and took no part in development or repair.
I read the statement, proof, Task contracts and relevant mathematical inputs, without drafts, development dialogue or author defenses.
I reconstructed the argument and reported my first findings before consulting the earlier project reviews of the inputs.

The [whole argument](../../claims/Yin_C_A0431_v1.md#argument) establishes the [statement](../../claims/Yin_C_A0431_v1.md#statement).
I found no unresolved mathematical dependency.
With a central infinite cyclic kernel and arbitrarily deep sofic quotients at one prime, (1) and (5) hold for every finite rectangular matrix over \(\mathbb CG\), even with torsion in the quotient.
For integrality the proof also uses a torsion-free quotient with complex strong Atiyah and the indicated first Tor or idempotent-ideal condition.

### The simultaneous models and the coefficient field

If a finitely generated subgroup contains \(t\), it contains the whole fiber of each of its projected elements and has precisely the prescribed kernels at every depth.
On the right cosets of a subgroup, left convolution by a supported matrix is a direct sum of copies of the subgroup operator.
Its kernel trace uses the identity coset, also for uncountable groups.
This verifies the [C373 v3 interface](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) covered by [R275](Yin_R_A0275_v1.md#exact-one-sided-criterion-over-the-actual-subgroup-division-ring).
Every finite support and every finitely generated subgroup can be included in such a subgroup by adjoining \(t\).

At fixed \(a\), put \(P=p^a\).
The stabilizer tests for \(t^P\) and its shorter positive powers leave a proportion tending to one on \(P\)-cycles.
For each other generator the failure set for commutation, enlarged to whole retained cycles, costs at most \(P\) times its size.
An equivariant image of a good cycle has exactly \(P\) distinct points by injectivity, and different good cycles have disjoint images.
Thus there are equal numbers of unmatched cycles on both sides.
Completing the bijection changes a negligible fraction of points, also for inverse letters by bijectivity and for any fixed word by pulling back the exceptional sets at each step of its action.

After this modification a word with projection one agrees with the prescribed shift on almost all cycles, by testing that word times the inverse shift.
For nontrivial projection a fixed base site would make one of the \(P\) shifted words fix the whole cycle.
The finite union of these exceptional sets is negligible at fixed \(a\).
This proves the tests after every reduction, including \(j=0\).
Each fixed nonidentity element survives eventually in the tower, so the ball tests give the marked limit and a sofic approximation to \(G\).
In the finite-index example the product action works because the subgroup's intersection with \(\langle t\rangle\) is exactly \(\langle t^P\rangle\).
The finite factor detects the nontrivial central residues, while the other factor tests nonidentity projections.

For [JZ19](../literature/JZ19/Yin_U001.md#rank-and-approximation-definitions) use \(x\cdot w=w^{-1}x\), transpose the matrix indices and invert the words without conjugating coefficients.
On the regular spaces inversion of the basis fixes the trace vector.
The finite divisor is the number of sites \(Np^j\), with no matrix-size divisor.
Theorem 1.3 permits a simultaneous choice for the finitely many depths, words and rank tests at each \(a\).
Corollary 1.4 gives \(R_j\rightarrow R\) since all \(G_j\) are now sofic.
Both uses keep the original representative words fixed.

Restriction of scalars multiplies every finite image dimension by \(e\), and approximation gives the same factor on regular ranks.
The nonzero clearing polynomial is evaluated at algebraically independent parameters.
Extending their transcendence basis adds variables algebraically independent over the original finite extension.
Clearing rational denominators in a hypothetical basis relation and comparing monomials proves independence over the enlarged rational function field.
Taking products of bases therefore repeats the original coefficient blocks, preserving the original row bound.

After restriction and clearing, Fourier decomposition gives
\[
 eNp^j S_{a,j}=\sum_{i=0}^j \varphi(p^i)r_{a,i},
\]
where \(\varphi\) is Euler's totient.
The translate of \(\Phi_{p^i}\) for \(i>0\) reduces to \(z^{p^i-p^{i-1}}\) with constant term \(p\) before reduction.
Hence ranks agree at all primitive roots of that order over the rational function field, including for \(p=2\).
No assertion of agreement before coefficient replacement is needed.
Subtracting adjacent sums gives (3), with error at most \((p+1)/((p-1)a)\) from \(u_j\) for every \(1\le j\le a\).
Since \(u_j\rightarrow R\), the average converges to \(R\) even along sparse available depths.

### Both bounds on lengths

In \(V\) and \(V[w]_{(p)}\) every nonzero element is a power of \(p\) times a unit.
The minimum valuation pivot divides all entries, and the operations preserve the ideals of minors in both directions.
The sum of the first \(s\) diagonal valuations is therefore \(\delta_s\), and maximizing means including precisely the positive contributions \(b-v_i\) in (6).
Zero rank gives zero length.

For the upper bound the degree-\(d\) graded piece is the coefficient image of outputs vanishing below \(d\) modulo \(p^b\).
For polynomial lifts of its generators, subtracting lower coefficients and dividing by \(w^d\) gives polynomial columns in the localized image modulo \(p^b\), since \(w\) is a unit there.
It is these polynomial columns that specialize at zero.
Every minor's valuation can only increase, so (6) bounds this layer by \(l\) without evaluating a localized denominator at zero.
The substitution on the original output loses at most \(meN\sum_{d<k}\min(d,b)\) in length, giving (7).
For each \(s\)-minor, rank at a primitive root implies at least \((s-r_{a,j})_+\) vanishing rows after constant invertible operations at that root.
The distinct linear factors combine with their multiplicities, and monic division gives the integral product divisor.
After \(z=pw\) each cyclotomic factor contributes at least one power of \(p\).
Writing \(\bar r=a^{-1}\sum_{j=1}^a r_{a,j}\), one has \(bs-a(s-\bar r)_+\le b\bar r\) on both sides of \(\bar r\).
Thus (7) gives \(J_{a,k}\le\bar r/(eN)+m(k-1)/(2b)\).

For the reverse estimates the determinant of the selected nonzero minor at \(\lambda\), computed on the integral power basis of \(W\), is a nonzero polynomial in \(\mathbb Z[T]\).
It is the product over the \(f\) embeddings fixing \(K\).
At each output site a term receives input from just one site and the root factors have modulus one, so the fixed coefficient blocks bound the row sums.
The product of row sums bounds the sum of absolute coefficients of a determinant, so the polynomial has valuation at most \(fr\log_p C\).
The cokernel over \(W\) has this upper bound on its \(V\)-length.
On the truncation, restricting inputs and projecting outputs cannot increase length, and tensoring over \(V\) with \(W\) gives \(f\) copies.
The resulting cokernel thus has length at least \(f(rbk-L_{a,k})\).
As \(\lambda^q\in pW\), each term in \((z-\lambda)^{k+qb}\) contains \(z^k\) or \(\lambda^{qb}\).
The layer of index \(d\) is generated by constant columns times \((z-\lambda)^d\), annihilating the relations from \(U(\lambda)\) because \(U(z)-U(\lambda)\) is divisible by \(z-\lambda\).
Hence \(f(rbk-L_{a,k})\le(k+qb)fr\log_p C\), proving (8) after cancellation.
For \(r=0\) the bound is immediate and for \(j=0\) precisely the first \(k\) layers suffice.
These calculations check the adaptations of [C427](../../claims/Yin_C_A0427_v1.md#decision-reviewed-taylor-ranks) beyond the scalar replacement and fixed-root method covered by [R369](Yin_R_A0369_v1.md#taylor-ranks).

First take the upper and lower limits in \(a\) at fixed \(k\) and fixed test depth \(j\).
The \(j=0\) bound gives (1) immediately.
Letting \(k\) grow and then \(j\) grow gives \(R\) for both iterated bounds.
This part requires neither a fixed-order limit in \(a\) nor estimates uniform for growing \(p^j/k\).

### The ring of sequences

For the first bound of (9), enlarging the intermediate input lattice by the image of \(Z\) adds a quotient of length \(c(Z)\) before applying \(Y\).
For the second, first quotient the output by \(Y(p^d\Lambda_{\rm mid})+p^d\Lambda'\).
The surviving image is a quotient of the module defining \(l_d(Z)\) and the extra discarded module has length \(c(Y)\).
Addition gives subadditivity by taking sums of images.
Since \(c\le l_b\), these facts give a subring, a two-sided negligible ideal and the claimed blockwise invariance, using (9) in reverse with the inverse transformations.
For a square matrix of size \(s\) the deficit \(sbeN-l_b\) equals the sum of the capped nonnegative exponents minus \(c\).
Full limiting length makes the capped sum \(o(beN)\), so only \(o(eN)\) exponents are at least \(b\).
Inverting the remaining entries costs at most this capped sum in negative valuations and leaves negligible errors on both products.
Over the integral quotient \(\mathrm{Id}-pY\) is always invertible by a finite series and has full length.

For each fixed degree \(d>0\), \(a-v_p(d)\ge b\) eventually.
The binomial congruence thus removes wraparound of shifts at every fixed order.
The top-depth tests confine the integral errors for word relations to a vanishing fraction of input sites, and (9) controls fixed coefficient multipliers.
This proves (10) in the formal power series ring.
A fixed field scalar has cost \(O(N)\), and a nonzero scalar has its inverse there as well.
At degree zero a maximal nonzero minor of the cleared matrix has valuation \(O(eN)\) by the same row estimate, now for that fixed matrix.
Consequently the normalized length differs by \(O(1/b)\) from the normalized ordinary rank, which converges by the base approximation.
This works separately for every fixed matrix over the projected group ring, including those outside the initial finite list.
Full square constant terms therefore give genuine two-sided inverses, and the higher coefficients lift by the formal geometric series.

### Localization and finite witnesses

The matrix presentation preserves centrality of \(y\).
The actual rational closure equals \(D\) since the division closure is a division ring, and lifting the base matrices gives surjectivity onto \(D\).
Killing \(y\) recovers \(S'\) by the two universal properties, so \(I/yB=K_0\).
In a balanced tensor product the row-column identity for a matrix \(M\) over \(S\) gives the identity for \(M^{-1}\) by substituting \(vM^{-1}\) and \(M^{-1}w\) for the row and column.
Taking single-coordinate rows and columns verifies balancing for each new generator.
The long exact sequence with right module \(D\) therefore gives under (2) an injection \(K_0/K_0^2\rightarrow D\) induced by inclusion followed by reduction, hence zero.
This proves idempotence, which also suffices directly since the image of \(I^k\) modulo \(yB\) is \(K_0^k\).
No equality \(I=yB\) in \(B\) is required.

In \(B/I^k\) the central generator is nilpotent and the quotient by its ideal is \(D\).
Nonzero residue gives left and right inverses by finite series.
A maximal factorization of a nonzero entry by powers of \(y\) thus leaves a unit.
The least exponent pivot divides every entry on both sides, allowing successive invertible eliminations even if \(y\) is a zero divisor.
This includes \(k=1\) and an empty diagonal.

For any finite set of orders, the defining relations used in the equalities, the inverse witnesses and the sums of products in \(I^k\) involve only finitely many coefficients and group elements.
All residue tests stay in the original \(D\).
Elimination over this actual division ring computes regular rank because the eliminating matrices remain invertible in the affiliated ring and the identity blocks have their stated traces.
Subgroup invariance thus supplies full quotient ranks for the needed inverses without descending (2).
The upper triangular inverse with off-diagonal entry \(V_1^{-1}W_1U_2V_2^{-1}\) gives the claimed product representation.
For a zero residue the Schur complement of \(V_0\) in the bordered matrix vanishes in \(D\).
The same bordered matrix in \(H\) has limiting length equal to the size of \(V_0\), already contributed by that invertible block.
The remaining entry therefore belongs to the defining negligible ideal.
This proves vanishing of the constant terms without assuming injectivity of \(S'\rightarrow D\).

Each error product consequently vanishes modulo \(z^k\).
On coefficient columns \(z^{d_i}\) contributes \((h-d_i)_+\) identity blocks at order \(h\le k\).
The clearing scalar and the two transformations are invertible, giving (13) and its reductions by (9).
Comparing witnesses in a common finite choice gives the same \(\lambda_h\) even if they first used different fields, groups or models.
Each finite prefix of differences counts \(d_i<h\) in one diagonalization, so the differences are globally nondecreasing integers bounded by \(\min(m,n)\).
Their eventual value is \(\lim_k\lambda_k/k\).
The original row bound works across all enlargements, so (5) identifies this integer with \(R\).
The kernel trace is \(n-R\), as required by [A0001](../../tasks/Yin_T_A0001_v1.md#contract).

### Sources and scope

I checked [JZ19, journal pp. 466–470](../../literature/pdf/JZ19.pdf#page=3), including Theorem 1.3 and Corollary 1.4, and accept the two approximation results with the hypotheses verified above.
I checked the recorded [constant-function cases](../literature/JZ19/Yin_U001.md#constant-function-defect) and [cutoff correction](../literature/JZ19/Yin_U001.md#lemma-910-2-completion), reusing [R3](Yin_R_A0003_v1.md#whole-argument-finding) for distinct spectral parameters and the full Hilbert space tensor product as codomain.
For the elementary calculations I verified [Hungerford, Theorem III.6.15, pp. 164–165](../../literature/pdf/Hun74.pdf#page=190) for Eisenstein's criterion over \(V\) and [Proposition VII.2.11, p. 339](../../literature/pdf/Hun74.pdf#page=365) for diagonal equivalence over either principal ideal domain in (6).
The length bounds and the noncommutative elimination in (12) are justified separately above.

I checked [Lin06, arXiv v2, Section 3, pp. 4–5](../../literature/pdf/Lin06--arxiv-v2.pdf#page=4) for universal inversion and the surjection onto the actual rational closure.
I accept [NR01, arXiv v1, Corollary 3.27, p. 25](../literature/NR01/Yin_U001.md#first-tor-vanishing) through its recorded primary inspection only when \(S\rightarrow D\) is itself the stated universal localization.
The square matrices give maps of finite free modules and the first Tor argument is on the right.
I checked [LL18, arXiv v3, Definition 2.2 and Theorem 2.3(3), p. 10](../../literature/pdf/LL18--arxiv-v3.pdf#page=10) with \(F=\mathbb C\).
The algebraic kernel is given by the kernel projection on the free module, so its dimension is the same unnormalized trace.
I accept the equivalence for torsion-free groups, first for \(Q\), then for \(G\) and its subgroups since torsion would map trivially into \(Q\) and hence lie in the infinite cyclic kernel.
I found the source coverage adequate at these scopes and did not re-audit the external proofs.

The actual division ring contains \(\mathbb CG\), proving [A0002](../../tasks/Yin_T_A0002_v1.md#contract) on this class.
Every finitely generated subgroup inherits integral ranks and its division closure has only the zero and identity kernel projections for its elements.
I checked [C131 v1](../../claims/Yin_C_A0131_v1.md#decision-group-algebra-criterion) in both directions and reused the [independent verification](Yin_R_A0172_v2.md#free-factors-sources-and-limits) of the equivalence beyond its original self-review.
Thus [A0003](../../tasks/Yin_T_A0003_v3.md#contract) holds here on every finite generating marking for every affiliated input, including unbounded ones, with existential bounded fractions and finite-rank witnesses for that same input.

For the comparisons I checked the indicated conclusions with [R341 v3](Yin_R_A0341_v3.md#whole-finding), [R340](Yin_R_A0340_v1.md#whole-finding) and [R341 v4](Yin_R_A0341_v4.md#regular-graph-filtrations).
The infinite cyclic kernel qualifies for C399 v3 when \(Q\in\mathcal Q^+\).
C398 gives the group-algebra localization under its stated edge and vertex hypotheses, whereas the Tor statement of C399 v4 has the graph of regular coefficient rings as base.
The [C428 comparison](../../claims/Yin_C_A0428_v1.md#the-kernel-detected-by-unipotent-representations) distinguishes the earlier split and representation hypotheses from the present tower test.
The review establishes no general source of the quotient models or of (2), makes no priority finding and leaves all three unrestricted questions open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0431_v1.md#statement) | All quantifiers, tower and rank conclusions, sufficient alternatives, integrality, domain and complete deletion on finitely generated subgroups. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0431_v1.md#argument) | Whole proof through (1)–(13), enlargements, order of limits, finite witnesses, finite-index example and scope comparisons. |
| [Finding](#finding) | [Sofic approximation](../literature/JZ19/Yin_U001.md#rank-and-approximation-definitions) | Theorem 1.3 and Corollary 1.4 on fixed complex matrices, normalizations, action conventions and marked limits. |
| [Finding](#finding) | [Subgroup representation](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Preservation of supported ranks by the coset representation. |
| [Finding](#finding) | [Taylor argument](../../claims/Yin_C_A0427_v1.md#decision-reviewed-taylor-ranks) | Restriction of scalars and the fixed-root method for filtering cokernels. |
| [Finding](#finding) | [Division criterion](../../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) | LL18 Theorem 2.3(3) with the actual affiliated closure over complex group algebras of torsion-free groups. |
| [Finding](#finding) | [Matrix localization](../literature/Lin06/Yin_U001.md#matrix-localization-and-fixed-ambient-closures) | Formal inverses, universal property and actual rational closure. |
| [Finding](#finding) | [First Tor](../literature/NR01/Yin_U001.md#first-tor-vanishing) | Corollary 3.27 only in the universal localization case. |
| [Finding](#finding) | [Unrestricted equation](../../claims/Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Both directions for all affiliated inputs under the division-ring conclusion on each finite marking. |
| [Finding](#finding) | [Prior extensions](../../claims/Yin_C_A0399_v3.md#conclusions) | Comparison for quotients in the indicated class. |
| [Finding](#finding) | [Graph localization](../../claims/Yin_C_A0398_v1.md#applications) | Vertex localization and edge support hypotheses for the group-algebra conclusion. |
| [Finding](#finding) | [Graph coefficient rings](../../claims/Yin_C_A0399_v4.md#the-two-operations) | Base ring of the existing Tor vanishing result. |

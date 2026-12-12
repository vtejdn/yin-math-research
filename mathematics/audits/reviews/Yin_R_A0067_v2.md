---
author: Yin
---

# Independent review of central roots and conjugation in torsion-free finite extensions

## Whole finding

At 2026-12-12T21:58 UTC I independently reviewed for Yin the [working-tree candidate of 2026-12-12T21:51](../../claims/Yin_C_A0036_v2.md#decision-central-roots-and-intersections).
I received the fixed candidate, review assignment and human research objective.
I had no part in development or repair and read no drafts, development discussion or author defenses.
I reconstructed the argument and reported my first findings before consulting the earlier project reviews cited below.
I reuse their independent findings only for the specified unchanged inputs.

The [argument](../../claims/Yin_C_A0036_v2.md#argument) establishes the entire [statement](../../claims/Yin_C_A0036_v2.md#statement) with the stated restrictions.
I found no unresolved mathematical dependency.
The universal equivalence concerns ascent of complex strong Atiyah through finite extensions.
It leaves both that ascent and the unrestricted conjecture undecided.

### Rank conventions and the central root equivalence

I checked [Lück and Linnell, journal edition, printed pp. 41–42](../../literature/pdf/LL18--journal.pdf#page=10), Definition 2.2 and Theorem 2.3(3)–(4), with \(F=\mathbb C\).
For a bounded matrix the algebraic kernel is cut out by the Hilbert kernel projection, since the product of a matrix and a column vanishes precisely when the column lies in the module of that projection.
Taking adjoints of the components changes left multiplication on columns to right multiplication by the adjoint matrix on rows.
The antiunitary fixes the identity vector, preserving each diagonal trace and exchanging the two conventions over all rectangular sizes.
The [subgroup inclusion](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) acts by copies on right cosets, preserving supports and traces and reflecting actual inverses.
This verifies the division criterion and subgroup inheritance in the required representation.
Even for uncountable groups, finite group-ring matrices and each finite expression in the division closure use only finitely many labels.
Arbitrary affiliated operators below remain in the full affiliated algebras.

I checked [v1](../../claims/Yin_C_A0036_v1.md#statement) and [its independent finding](Yin_R_A0067_v1.md#whole-argument-finding) for the prime reduction, ordered norm, witness and trace computations.
Restriction to the normal core gives a denominator dividing its index.
For any prime \(p\) dividing the reduced denominator, restriction to the preimage of a Sylow \(p\)-subgroup multiplies the rank by an integer coprime to \(p\).
The first failure along a lifted composition series therefore has a normal predecessor of index \(p\) satisfying the rank hypothesis.
The witness comes from this new step.
For \(b\in D_K^\times\), multiplying \((b^{-1}t)^p\) gives the inverse of \(\alpha^{p-1}(b)\cdots\alpha(b)b\) followed by \(t^p\), with \(\alpha=\operatorname{Ad}_t\).
Thus the norm for a central lift is the ordinary \(p\)-th power.

In the lift of (2) projection to \(\mathbb Z\) has kernel \(K\) and section \(n\mapsto(tz)^n\).
The infinite cyclic quotient belongs to both initial classes in [C399 v3](../../claims/Yin_C_A0399_v3.md#conclusions).
With the [independently reviewed extension theorem](Yin_R_A0341_v3.md#whole-finding), conclusion 1 supplies the ambient rank hypothesis on \(H\) before conclusion 2 transfers \(P\) in both directions.
For [the property in v2](../../claims/Yin_C_A0399_v2.md#ranks-and-filtrations), the [reviewed comparison in v1](Yin_R_A0341_v1.md#whole-finding) gives (1) by recovering each affiliated element from the first column of its graph projection.
Local indicability passes by projecting a finitely generated subgroup to the infinite cyclic quotient and using the kernel when the image is trivial.

Projection to \(L\) gives \(H/\langle h\rangle=L\), with \(h=z^p\) central of infinite order.
The kernel \(H\) of \((\ell,n)\mapsto n-\varphi(\ell)\bmod p\) has index \(p\) in \(L\times\mathbb Z\), with central lift \(z\).
The latter group satisfies the rank assertion exactly when \(L\) does by restriction and conclusion 1 applied with kernel \(L\) in the positive direction.
Thus v1 gives the first equivalence in (2).
Given failure over \(L\), the homogeneous witness \(v\) gives \(vz\) in the required coset with power \(h\).
This proves existence there without imposing homogeneity on every root.

Conversely, for arbitrary data of assertion 2 the defining central subgroup of \(H\times\langle s\rangle\) intersects each factor trivially by the infinite orders.
The two quotients of \(J\) are \(J/H\cong C_p\) and \(J/\langle s\rangle\cong H/\langle h\rangle\).
The second forces every torsion element into the embedded infinite cyclic subgroup, so assertion 1 applies to \(J\).
The first permits v1 with central lift \(s\) and \(s^p=h\).
This proves both universal implications, including nonnormal finite-index subgroups in assertion 1 and every prime in assertion 2.

### Two copies and the conclusion for subgroups

I checked the coset and incidence description in [Diekert and Weiß, arXiv v3, §3.3, pp. 25–26](../../literature/pdf/DW13--arxiv-v3.pdf#page=26).
The single edge is in the spanning tree, so the two endpoints have the same representative and different types.
The action by left multiplication has no inversions.
I also checked [C158 v3, (3)](../../claims/Yin_C_A0158_v3.md#subgroup-and-cyclic-coordinates) directly.
The bounded transform lies in both subgroup von Neumann algebras, so the support of its Fourier vector is in the intersection, and the inverse transform uses \(1-w^*w=(1+y^*y)^{-1}\) of full support.

For (3) the two conjugates agree, giving \(a_1 y=y a_2\) for \(y=u_1^{-1}u_2\).
Unitary conjugation by \(a_2\) fixes \(y^*y\), so the bounded transform retains the intertwining equation and is nonzero.
A nonzero Fourier coefficient must have finite orbit under \(\gamma\mapsto a_1\gamma a_2^{-1}\) by square summability, with no countability assumption.
The first copy of the stabilizer \(A_0\) fixes \(G_1\) and \(\gamma G_2\) and hence the first edge of the path, giving \(rA_0r^{-1}\le B\).
For finite \(A\) this permits a trivial \(A_0\).

For (4) the image of \(C=rA_0r^{-1}\) modulo \(Z\) is infinite and stays infinite on every finite-index subgroup.
After replacing \(u\) by \(ur^{-1}\), each supported coefficient at \(\gamma\) gives a finite-index subgroup of \(C\) fixing \(B\) and \(\gamma B\) as edges.
If distinct, their path contains two adjacent fixed edges.
Conjugating their common vertex to the corresponding copy gives stabilizers \(B\) and \(s_iBs_i^{-1}\) with \(s\notin B\).
Almost malnormality of \(B/Z\) makes the image of this intersection finite modulo \(Z\).
Centrality of \(Z\) in both copies preserves the same quotient under every such conjugation.
This contradicts the preceding infinite image.
Thus the transform and the recovered ratio belong to the subgroup algebras.
Multiplying back and intersecting the two copies gives \(ur^{-1}\in U_B^\times\), hence \(rAr^{-1}\le B\) for all of \(A\).
Under the extra intersection hypothesis both \(ur^{-1}\) and its inverse are in \(D_B\).
No division hypothesis on the double enters this argument.

### Finite-index coefficients, center and nullities

I checked [L73](../../ledger/Yin_L_A0073_v1.md#the-finite-index-coefficient-matrices) including the case in which \(D_K\) is not a division ring.
The finitely many labels of a rational expression for an element of \(D_L\) generate a subgroup to which the [pencil construction](../../claims/Yin_C_A0131_v2.md#linear-pencils-for-scalar-rational-operations) applies.
Each inverse gate is defined in that subgroup by reflection.
In the coset representation the leading Gram blocks of the resulting injective square matrix are injective, hence affiliated units.
Their successive scalar Schur complements invert inside \(D_K\), placing every inverse entry there.
For arbitrary affiliated coefficients, a zero first column implies that the kernel projection contains the first summand by multiplication by the relative inverse.
Right translations of that summand span the space.
Representatives for \(I/(I\cap K)\) extend to representatives for \(L/K\), so uniqueness puts every coefficient of \(y\in D_L\cap U_I\) in \(D_K\cap U_{I\cap K}\).
This proves transfer of (1) without normality or a rank assumption.

I checked [Lück and Linnell, printed pp. 45–46](../../literature/pdf/LL18--journal.pdf#page=14), Lemmas 2.8–2.9, against [the recorded finite-index inspection](../literature/LL18/Yin_U001.md#finite-index-closure).
For the normal core \(N\) the coefficients form a division ring by subgroup inheritance, and the quotient is finite.
The transversal summands in Lemma 2.8 are \(D_N t\) as in its statement and the source unit.
The proof on p. 46 prints an extra ambient group factor in these summands, which taken literally would repeat the full crossed product.
The independent coset decomposition above gives the required directness, and normality gives multiplication by conjugation and the group cocycle.
I accept the semisimple Artinian conclusion of Lemma 2.9 at these hypotheses.
The localization conclusion is unused.

For a finitely generated \(V\le\Delta(L)\), intersecting the centralizers of its generators gives \(n=[V:Z(V)]<\infty\).
In [the determinant argument](../../ledger/Yin_L_A0071_v1.md#central-fourier-coefficients-and-finite-index) the determinant of left multiplication by \(a^n\) for \(a\in[V,V]\) equals both \(1\) and \(a^{n^2}\).
Torsion-freeness makes \(a=1\).
Thus the finite conjugacy subgroup is abelian even if infinitely generated.
The bounded transform of a central element has Fourier support there, and (1) for \(L\) gives membership in \(D_{\Delta(L)}\).
Conversely invariance extends commutation to all scalar inverses.
Each nonzero group-ring element of a torsion-free abelian group is invertible in its affiliated algebra by the finite Laurent polynomial argument.
Thus the invariant subring in (5) is a field, excluding multiple simple blocks.

The right \(D_K\)-space \(D_L\) has dimension \(d\) for the original subgroup.
The matrix units give \(s\) isomorphic summands of dimension \(d/s\), proving divisibility by \(s\).
For \(q=\dim_E\ker X_E\) the matrix kernel over \(D_L\) is the space of \(s\) columns in this right \(E\)-space, hence \(q\) row modules over \(M_s(E)\).
Its right \(D_K\)-dimension is \(qd/s\).
The coset matrix represents this same map, and elimination by units gives the same affiliated nullity over \(K\).
The unnormalized trace sums \(d\) equal diagonal traces for each input by right translation, giving \(d\nu_L(X)=qd/s\).
This reasoning does not require the matrix units to respect adjoints.
For \(1-e_{11}\) the kernel over \(E\) has dimension one, including \(s=1\).
The [Schur construction](../../claims/Yin_C_A0012_v1.md#rational-expressions-and-explicit-polynomial-schur-realizations) uses only constant group-ring coefficients here and an invertible complementary block, so elimination adds zero nullity.
Direct sums and the identity realize exactly the claimed set.
At a prime-index failure \(s=1\) is impossible.

### Descent of witnesses

Periodicity changes the inclusion of the conjugate subring into equality.
The first conjugation by \(c\in D_K^\times\) preserves the grade, so (4) applies inside \(K\) with source \(tAt^{-1}\), target \(A\) and trivial \(Z\).
In \(v=dg\) after conjugation, the factor \(d\) normalizes \(D_A\) and \(g\) normalizes \(K\).
Intersecting the equality of subrings with \(K\) gives \(gAg^{-1}=A\).
In \((dg)^p\) all conjugates of \(d\) belong to \(D_A^\times\), so \(g^p\in K\cap D_A=A\).
The grade gives index exactly \(p\) and the inherited rank assertion on \(A\) permits v1.

Conversely the smaller failure gives \(w\) in the same grade as any prescribed witness \(v\).
The grades cancel in \(T(b)=vbw^{-1}\), and \(T^p=I\) on the complex vector space \(D_K\).
The Fourier components of \(1\) sum to \(1\), so a nonzero component is invertible in \(D_K\) and yields \(v=\zeta^j cwc^{-1}\).
This works separately for each \(v\), with no common \(c\) required.
For infinite cyclic \(A\), the smaller extension has a free normal subgroup with finite quotient and is torsion-free, exactly within Theorem 2.3(4).

In (7) the source and target are both \(B\).
Almost malnormality in the quotient forces the group factor \(r\) into \(B\) since \(rBr^{-1}\le B\) has infinite image modulo \(Z\).
No abelianness of \(B\) is needed here.
For any abelian subgroup containing \(h\), a fraction representing a root would use finitely many labels.
Least exponents in each variable give additive valuations on that Laurent fraction field, forcing the exponent vector of \(h\) to be divisible by \(p\).
A group root would be trivial modulo \(\langle h\rangle\) by torsion-freeness there, and no power of \(h\) can be its root.
Under \(P(H)\), (5) for index one applies with \(h\in\Delta(H)\), excluding central roots.

### Intersections of conjugates

For (8) both \(f\) and its conjugate agree in the two copies, hence \(fy=yf\).
The graph formula gives a selfadjoint affiliated idempotent and therefore a bounded projection.
Its image in the affiliated module is the whole graph since it fixes \(\binom{1}{y}\).
In the corner cut out by \(e=e_n\), one has \((ef)(eye)=efye=eyfe=(eye)(ef)\) using \(ef=fe\).
There is no need to commute \(e\) with \(y\).
For a nonzero corner the finite trace on the diagonal amplification forces the off-diagonal entry in the upper triangular form of the bounded normal diagonal to vanish.
The zero corner is automatic.
Applying the adjoint to the compressed graph gives \(e(f^*y-yf^*)e=0\).
For the difference \(D\) the identity \(D=(1-e)D+eD(1-e)\) bounds its rank by \(2\tau_\Omega(1-e)\), tending to zero.
Faithfulness gives \(D=0\), so the entire graph projection commutes with the diagonal and each bounded entry commutes with \(f\).

For \(\gamma\notin B\) the adjacent-edge calculation gives finite image of \(B\cap\gamma B\gamma^{-1}\) modulo \(Z\).
Torsion-freeness of \(B/Z\) makes that image trivial and centrality gives the reverse inclusion in (10).
The labels for the Laurent coordinates lie in a finitely generated subgroup because \(Z\) is trivial or cyclic and the fraction uses finite supports.
More precisely, \(B_0\) generated by these labels and \(Z\) splits as \(Z\times\mathbb Z^r\) by lifting a basis of \(B_0/Z\) in the abelian group \(B\).
If \(r=0\), the fraction belongs to \(D_Z\), so \(r>0\).

On \(B_0\gamma B_0\) equality of two proposed coordinate expressions forces the difference of the right exponents to represent an element of \(Z\) by (10), so the difference is zero.
The remaining coordinates are unique by the splitting.
Left and right multiplication by central labels translate the same coordinate, while the two free sets of variables are independent.
For a bounded graph entry \(w\), clearing the two denominators in the affiliated ring gives the bounded identity \(PwQ=QwP\).
The right action on the Fourier vector uses right translation of its labels, giving the stated multiplier.
If it vanished identically, an \(\eta\)-coefficient \(Q_\beta(\lambda)\ne0\) would give \(P(\lambda,\xi)Q_\beta(\lambda)=Q(\lambda,\xi)P_\beta(\lambda)\), contrary to \(f\notin D_Z\).
The zero set is null by finite-dimensional Fubini and one-variable root counts.
Each exterior component thus vanishes separately, even for an uncountable set of double cosets.
The first column of the graph projection now recovers \(y\in U_B\), so intersecting the two copies recovers \(u\in U_B^\times\).
Centrality gives the reverse containment of \(D_Z\) in (8).

In (9), \(k=i-j\) is prime to \(p\), including for negative differences.
Membership of \(a^k\) in \(U_B\) would put it in the field \(D_B\) by the assumed intersection.
In the central case Bézout's identity and \(h\in B\) recover \(a\in D_B\), excluded above.
At the original step the same identity would make \(a\) scalar since every root of unity of order dividing \(p\) in this field is scalar.
Only \(v\) needs its original grade to exclude scalars, as arbitrary conjugation by a unit preserves nonscalarity.
Conjugation by \(a^{-j}\) now reduces the intersection to (8), and both versions contain the central \(D_Z\).
The hypotheses distinguish (7) from the abelian calculation and exclude equal residues in (9).

### Transport, comparisons and scope

I checked [C248 v2, part 2](../../claims/Yin_C_A0248_v2.md#statement) with [its independent finding](Yin_R_A0201_v2.md#all-real-nullities).
The conditional construction supplies unital matrix units of every size in the same rational-coefficient division closure.
By the [coset representation](../../claims/Yin_C_A0382_v2.md#finite-index-descent-does-not-require-normality), a unital map as in the statement would split a nonzero right \(D_K\)-space of dimension \(md\) into \(md+1\) isomorphic summands.
The common dimension would be \(md/(md+1)\), impossible over a division ring.
This contradiction requires neither injectivity of the map nor (1).
Subgroup inclusion would give such a map for \(m=1\).
An irrational scalar nullity would separately survive Schur realization and violate the bound from restriction to \(K\).

I checked the [free adjunction in C377 v9](../../claims/Yin_C_A0377_v9.md#statement) for the distinction between identifying powers and imposing all commutations with \(H\).
In the stated semidirect product, \(b^p\) is central while \(b\) permutes a nontrivial orbit of length \(p\).
Factoring \(2b_0\) leaves a perturbation of the identity of norm \(1/2\), so the inverse belongs to the bounded algebra of the abelian kernel.
The conjugated root is nonzero with support in the exponent-one coset.
The image of \(b\) modulo \(\langle b^p\rangle\) has order \(p\), excluding this example from assertion 2.

I checked [Ber, Chilin, Sukochev and Zanin, arXiv v1, pp. 2–3](../../literature/pdf/BCSZ18--arxiv-v1.pdf#page=2) for the attribution to Theorem 3 and Corollary 4.
The printed requirement \(z_n(H)\subseteq D(a)\) in the local measurability definition would force a closed operator in a factor to be bounded, since some central \(z_n\) would be the identity.
That clause conflicts with the stated equality of the measurable and locally measurable algebras for finite factors admitting unbounded affiliated operators.
The direct graph argument above establishes the required finite tracial implication without relying on this identification.
I checked [Fang, Gao and Smith, arXiv v1, (5.1) and Theorem 5.1, p. 13](../../literature/pdf/FGS11--arxiv-v1.pdf#page=13) for the bounded one-sided quasi-normalizer of a single inclusion and [Linnell and Schick, arXiv v5, Theorem 4.60, p. 34](../../literature/pdf/LS07--arxiv-v5.pdf#page=34) for the additional classifying space, quotient and cohomological assumptions.
These are comparisons only.
I accept the external inputs at the statements and applications checked here, with the indicated inspection of the finite-index proof.
I did not re-audit entire source papers or determine priority.

The result gives no reduction of arbitrary failure in [A0001](../../tasks/Yin_T_A0001_v1.md#contract) to the finite extensions under consideration.
It neither forces a larger intersection in (9) nor excludes \(s=p\).
The finite matrix witness gives no pair of nonzero group-ring elements with zero product for [A0002](../../tasks/Yin_T_A0002_v1.md#contract), as required also by [the scalar test](../../claims/Yin_C_A0248_v3.md#statement).
For finitely generated \(L\) in this class, [L73](../../ledger/Yin_L_A0073_v1.md#scope-of-the-transfer) gives regularity since \(D_K\) is a division ring.
The normal core also gives semisimplicity before the single-block argument.
The [kernel projection criterion](../../claims/Yin_C_A0131_v1.md#which-rationality-is-detected) therefore applies to every affiliated input on every finite marking, with the existential witnesses of [A0003](../../tasks/Yin_T_A0003_v3.md#contract).
This review concerns the stated partial results only.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Whole finding](#whole-finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Whole finding](#whole-finding) | [Statement](../../claims/Yin_C_A0036_v2.md#statement) | Both universal assertions, (1)–(9), subgroup and conjugator quantifiers, descent and conditional obstruction to transport. |
| [Whole finding](#whole-finding) | [Argument](../../claims/Yin_C_A0036_v2.md#argument) | Whole proof including both lifts, the double, finite-index coefficients, center and denominator, witness conjugacy, graph compression, (10), Laurent coordinates and matrix units. |
| [Whole finding](#whole-finding) | [Comparison and limits](../../claims/Yin_C_A0036_v2.md#comparison-and-limits) | Central quotient, semidirect product, source comparisons and exact scope for the three Tasks. |
| [Whole finding](#whole-finding) | [Prime-index criterion](../../claims/Yin_C_A0036_v1.md#decision-prime-index-witness) | Trace multiplier, first failing step, ordered norm, witness in the chosen grade and finite matrix. |
| [Whole finding](#whole-finding) | [Subgroup inclusions](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Affiliated embeddings, ranks, scalar rational operations and reflection of units. |
| [Whole finding](#whole-finding) | [Subgroup intersection](../../claims/Yin_C_A0158_v3.md#subgroup-and-cyclic-coordinates) | Formula (3) for the two copies in the double without rank assumptions. |
| [Whole finding](#whole-finding) | [Filtration comparison](../../claims/Yin_C_A0399_v1.md#decision-reviewed-graph-filtrations) | Agreement implies intersection for each subgroup and recovery from the graph projection. |
| [Whole finding](#whole-finding) | [Relative filtration theorem](../../claims/Yin_C_A0399_v3.md#decision-reviewed-relative-graph-quotients) | Conclusions 1 and 2 for the lift and conclusion 1 for the direct product with the infinite cyclic group. |
| [Whole finding](#whole-finding) | [Tree of the amalgam](../../literature/pdf/DW13--arxiv-v3.pdf#page=26) | Section 3.3, pp. 25–26, cosets, incidences, left action and stabilizers. |
| [Whole finding](#whole-finding) | [Division criterion and free kernel](../../literature/pdf/LL18--journal.pdf#page=11) | Definition 2.2 and Theorem 2.3(3)–(4) over the complex numbers, with right and left conventions matched. |
| [Whole finding](#whole-finding) | [Finite-index closure](../literature/LL18/Yin_U001.md#finite-index-closure) | Lemma 2.9 for the normal core with torsion-free kernel and division ring of coefficients. |
| [Whole finding](#whole-finding) | [Coset coefficients](../../ledger/Yin_L_A0073_v1.md#the-finite-index-coefficient-matrices) | Unique affiliated expansion and scalar Gram elimination for arbitrary finite index. |
| [Whole finding](#whole-finding) | [Finite conjugacy subgroup](../../ledger/Yin_L_A0071_v1.md#central-fourier-coefficients-and-finite-index) | Central Fourier support and determinant calculation in the torsion-free case. |
| [Whole finding](#whole-finding) | [Schur realization](../../claims/Yin_C_A0012_v1.md#rational-expressions-and-explicit-polynomial-schur-realizations) | Constant expressions with defined inverse gates and square group-ring matrix. |
| [Whole finding](#whole-finding) | [Conditional construction](../../claims/Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) | Part 2 for one countable set in the unit interval and unital matrix units of all sizes in one ring. |
| [Whole finding](#whole-finding) | [Matrix representation](../../claims/Yin_C_A0382_v2.md#finite-index-descent-does-not-require-normality) | Unital embedding over the subgroup division ring and its amplification. |
| [Whole finding](#whole-finding) | [Regularity transfer](../../ledger/Yin_L_A0073_v1.md#scope-of-the-transfer) | Finite-index ascent and the unrestricted equation for finitely generated groups in the indicated class. |
| [Whole finding](#whole-finding) | [Normal commutation](../../literature/pdf/BCSZ18--arxiv-v1.pdf#page=2) | Theorem 3 and Corollary 4 for attribution, with the finite tracial implication verified directly. |
| [Whole finding](#whole-finding) | [One-sided quasi-normalizers](../../literature/pdf/FGS11--arxiv-v1.pdf#page=13) | Statement comparison for (5.1) and Theorem 5.1. |
| [Whole finding](#whole-finding) | [Finite extensions](../../literature/pdf/LS07--arxiv-v5.pdf#page=34) | Statement comparison with the extra conditions of Theorem 4.60. |

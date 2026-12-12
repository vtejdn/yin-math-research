---
author: Yin
---

# Independent review of the fixed nilpotent kernel and the direct power tests

## Fixed nilpotent kernel

At 2026-12-12T22:10 UTC I independently reviewed for Yin the [working-tree candidate dated 2026-12-12T22:04](../../claims/Yin_C_A0248_v4.md#decision-fixed-nilpotent-kernel).
I received the fixed claim, the review assignment and the human research objective.
I had no part in development or repair and read no drafts, development dialogue or author defenses.
I reconstructed the argument and reported my initial findings before consulting the earlier independent reviews cited below.
I used these reviews only for the unchanged inputs at the specified scopes.

The [argument](../../claims/Yin_C_A0248_v4.md#argument) establishes the entire [statement](../../claims/Yin_C_A0248_v4.md#statement).
For each given \(H\) the test concerns all its finite direct powers.
The conclusion with zero offset in the division closure allows a new choice of \(H\).
I found no unresolved mathematical dependency in either case.

### Prescribing even positions while fixing the group

In the first coordinate model the commutator exponent is \(a\cdot b'-a'\cdot b\).
The relations allow collection of every finite word, and zero coordinate vectors leave only a power of the central unit, detected by the last coordinate.
Pairing against each coordinate vector detects any element outside the center.
The central unit has infinite order, and projection to the two free abelian arrays rules out torsion outside the center.

For (6), the parity of the candidate column \(j\) makes \(i_0-j\) odd.
One can separate the successive columns by more than the diameter of \(I\) and take all differences larger than the finitely many assigned positive odd indices, including 1.
The prescribed even differences on \(I\) then give only finitely many patterns, even for an arbitrary infinite prescription.
Two columns with equal such patterns cancel on those rows.
Their odd differences are disjoint, so assigning a single one in the first column and zeros elsewhere on the two odd lists gives the required coordinate vector.
All earlier witnesses survive every later assignment.
This produces surjectivity for every finite \(I\), including the vacuous empty case.

The projection onto a pair \(a,b\) with \(B(a,b)=1\) fixes each member of the pair and leaves an orthogonal remainder.
Dividing a nonzero remainder by its coordinate gcd preserves orthogonality because the pairing is integer valued.
For the resulting primitive \(a\), a Bézout combination of its coordinates is one.
Equation (6) realizes the coefficients of that combination as \(B(e_i,b')\), so subtracting the earlier pair projections from \(b'\) gives a partner with pairing one.
Each enlargement captures the chosen original basis vector, and every original basis vector is captured after finitely many steps by the enumeration.
The pairs are independent by testing against their partners.
This uses only finite coordinate surjectivity, with no assertion about the full algebraic dual.

The antisymmetrization of the bilinear summand in (7) gives \(B\) with the required sign.
Lifting the pairs recovers all of the quotient and the central unit generates the kernel.
Injectivity follows by first projecting a collected word to the quotient and then checking its central power.
The shift preserves the summand, fixes the central coordinate and sends the chosen lift of \(e_0\) to that of \(e_1\).
Thus the transported map sends \(b_0\) exactly to \(a_0\).

For every allowed action the orbit generates modulo the center, and \([y_1,y_0]=d\) recovers the center.
In the quotient a central element has height zero since no nontrivial shift acts trivially on the array.
It then vanishes because a shift-invariant finitely supported array is zero.
The quotient is the restricted wreath product and the center upstairs is precisely \(\langle d\rangle\).
A nontrivial finitely generated subgroup maps onto an infinite cyclic group by using its nonzero height image, a nonzero array coordinate of its image in \(N/\langle d\rangle\), or its inclusion in the cyclic center, in that order.
The class-two kernel and the cyclic quotient give torsion-freeness and derived length at most three.

### Integrality, descent and countability

The [subgroup inclusion](Yin_R_A0275_v1.md#exact-one-sided-criterion-over-the-actual-subgroup-division-ring) acts by identical copies on right cosets, preserving supports, inverses and the trace at the identity.
Each finite power embeds in \(W\), and each matrix on the restricted base uses only finitely many sites.
This proves \(2\Rightarrow1\) and gives integrality on the base under 1.
The quotient by that base is cyclic.
The quotient of \(J_\theta\) by \(W\) is locally indicable by the preceding argument.
Both kernels are torsion-free and normal, so two applications of Proposition 6.5 give integrality on \(W\) and \(J_\theta\) successively.
It passes to \(K\) and all the subgroups in (1).
The stated amenability follows from finite products, directed unions of the finite lamp products, the cyclic extensions and solvability of the additional factors.

The division criterion makes the actual complex division closures division rings.
They are closed under adjoints by reversing products and taking adjoints of inverses.
Hence relative inversion stays inside them, giving equality with the corresponding regular closures.
The same reasoning applies to rational coefficients by restriction.
Scalar projections consequently have trace zero or one, and a square matrix of size \(h\) has nullity in \(\{0,\ldots,h\}\).
The [normal subgroup result](Yin_R_A0172_v3.md#locally-indicable-quotients) applies with ambient group \(J_\theta\) and normal subgroup first \(W\), then \(K\).
Both have the established kernel hypotheses, with quotients \(L_\theta\) and \(\mathbb Z\), respectively.
This gives (2) and also (5) since \(D_{\mathbb Q}(J_\theta)\subseteq R(J_\theta)\).

Conversely, either equality in (2) for every action gives 4 by \(U_W\subseteq U_K\), \(R(W)\subseteq R(K)\) and uniqueness of relative inverses under scalar extension.
For the fixed countable \(K\), the [fixed-group argument](Yin_R_A0201_v2.md#all-real-nullities) covers complex coefficients.
At fixed sizes and supports a strictly decreasing sequence of ranks would give strictly decreasing Zariski closed sublevels.
Noetherianity excludes this, and disjoint intervals from each nonmaximal rank to its successor give countability.
There are countably many choices of sizes and supports.
By the [coordinate dimension formula](Yin_R_A0341_v4.md#regular-graph-filtrations) with the identity as restricting projection, every projection trace over \(R(K)\) is a difference of two such nullities.
The same countable set works for all actions, giving \(4\Rightarrow5\).

### From a failing power to a sequence of projections

If assertion 1 fails at \(m\), apply the contrapositive of [alternation, part 2](Yin_R_A0132_v1.md#whole-finding) to \(G=H^m\).
The number of columns minus nullity is rank, so some \(B=H^{mj}\) admits a rational matrix of noninteger rank.
If every nonzero scalar of \(D_{\mathbb Q}(B)\) were an affiliated unit, inverse closure would give a division ring and elimination would force integral rank.
For the resulting nonzero nonunit \(x\), equal traces of the initial and final supports and faithfulness give \(0<\tau(1-x^{[-1]}x)<1\).
This gives (8) even for an irrational rank.

The blocks of size \(b=mj\) in \(W\) are disjoint under distinct powers of the block shift.
Their trace law is a product and any nonzero shift degree has zero trace against the base.
This gives the [binary representation and stopped motion](Yin_R_A0176_v2.md#decorated-lamps) for the seed, which is bounded as a projection.
When \(\beta<1/2\), the complement convention resets both bits and the start \(e\) before the lengths are measured.
In either case \(e'_j\) specifies one preceding zero, \(j\) ones and the following zero.
It lies in \(R_{\mathbb Q}(W)\) and has trace \((1-\lambda)^2\lambda^j\).
These disjoint cylinders exhaust \(e\) up to a null set.
Their sum has trace \(\lambda(1-\lambda)\), and a subseries differs from its partial sum by a projection of trace tending to zero, proving rank convergence.
The tail divided by the current term is \(\lambda/(1-\lambda)\ge1\).
The greedy rule keeps each remainder between zero and the remaining tail, including at the tie and both target endpoints.

The positions in (10) have exact 2-adic valuation \(k+1\) and are distinct within each \(k\).
One completion of the even entries therefore realizes the entire sequence.
Almost surely there are infinitely many starts in each direction by independence on disjoint adjacent pairs.
The stopped advance is nilpotent on each finite cell, giving zero kernel for the operator inverted in \(Z(v)\) and hence an affiliated inverse by finiteness.
On starts of cells of bounded length the geometric expansion terminates uniformly.
The final unstopped step advances to the next start, giving the weight \(v^{2j}\) from all the one-edges.
The resulting partial isometry has both supports \(e\), since each start has one successor and one predecessor.
The length cutoffs increase to \(e\), so the affiliated formula agrees with this bounded operator everywhere on \(e\) and vanishes on \(1-e\).
Unweighted return now gives \(V(v)\) at the initial position.

With \(v=v_k\), conjugating \(v y v^{-1}\) by this weight gives \(y_{2^{k+1}(2j+1)}\).
The numerator in (11) is therefore \(d-1\) on selected starts and zero elsewhere.
Translation by \(d\) has no fixed square-summable vector on any cyclic coset, so \(d-1\) is an affiliated unit.
Cancellation gives exactly the desired subseries in \(U_W\), and every inverse after evaluation of the seed is an actual unit inverse.
A trace outside the fixed countable set for \(R(K)\) forces the same projection to violate both equalities in (2).
Already \(k=0\) gives the full nondegenerate interval as the action varies, disproving 5 under failure of 1.

### The fixed matrix and its auxiliary kernel

In the right affiliated module the range of \(x^*\) is the complementary support module to \(\ker x\).
Thus the seed equations uniquely determine \(\eta=p\xi\) and leave a translate of \(\ker x^*\) for \(h\), of dimension \(\beta\).
A unit inverse uses the equation \(La=b\) with unique \(a\).
Recursing through \(x,x^*\) consequently adds no further dimension for fixed seed coordinates.

For a general seed the [relative inverse equations](Yin_R_A0172_v2.md#whole-finding) require the output to lie in the initial support module and its image to agree with the input on the final support.
They give a unique output for every input and use only rational group-ring operations here.
In the [one-matrix illustration](Yin_R_A0172_v1.md#subgroup-supports), \(L=QQ^*\) gives \(Q^*L^{[-1]}=Q^{[-1]}\) and \(\ker L^2=\ker Q^*\).
This verifies the ambiguity in that representation without assuming its complex constants are rational.

Each occurrence has private auxiliary coordinates, and the rest of the system sees only the prescribed output of that occurrence.
At zero external input, all inputs and outputs connecting the occurrences vanish, including through the unit inverse equations.
The hidden kernel is therefore the direct sum of the individual zero-input kernels, whose dimensions are unchanged by subgroup inclusion.
For general input the first-coordinate image is exactly \(P_kU_{J_\theta}\).
The left and right supports of the coordinate map on the solution module have equal unnormalized trace, giving (12) with the hidden dimension added once per occurrence.
A seed already in the division closure can use only unit inversions, giving \(\gamma=0\).

All equations and the rational denominator clearing are fixed before the choice of sequence.
The two adjoint squares successively preserve the kernel.
At \(k=0\), substituting \(v=u^2\) gives one square integral template over \(W\times F(u,y)\) whose nullities in (3) contain \([\gamma,\gamma+\mu]\).
This disproves 6 under failure of 1 and completes all six equivalences.
For the free-row comparison, [v2, (8)](../../claims/Yin_C_A0248_v2.md#removing-one-dimension-and-passing-to-a-scalar) applies at each step to a bounded matrix with a fresh free generator.
The loss \(\lceil M\gamma\rceil-M\gamma\) lies in \([0,1)\), so \(M\mu\ge2\) suffices to cover \([0,1]\) after truncation at zero.
This enlargement need not preserve amenability.
Without it, the consecutive intervals for block multiples overlap as soon as \(m\mu\ge\gamma\), with the action allowed to vary.

### Arbitrarily small targets and the division test

For (13), spectral calculus gives the positive contraction with kernel \(\ker x\).
The \(q\) disjoint copies give kernel trace \(\delta=\alpha^q\) for the sum by positivity and product trace.
The \(bq\)-step shift supplies independent copies of the full spectral weight inside the original \(W\).
In the [interval system of v2](../../claims/Yin_C_A0248_v2.md#a-finite-system-with-two-endpoint-conditions), the right endpoint now sees \(Y_l=y_{a_i'+b_i'l}\).
The remaining condition on \(A_1\) is
\[
           (Y_l y-yY_l)A_1=(d^{w(a_i'+b_i'l)}-1)yY_l A_1=0.
\]
It leaves one free coordinate precisely for exponent zero.
The two free coordinates at each endpoint remain independent even when \(l=0\).
All other auxiliary entries only require division by nonzero scalar weights on the finite interval.
The [interval and Schur calculations](Yin_R_A0201_v2.md#all-real-nullities) apply unchanged.
Summing the origin diagonals over its possible positions gives the whole interval trace \(4+\mathbf1_{\{w=0\}}\) with starting probability \(\delta^2\rho^l\).
In particular the four free coordinates contribute exactly \(4\delta\), with no extra factor \(l+1\).
The true inverse equations for the rational positive weights add no kernel dimension in the integral realization.

Since \(\rho\ge1/2\), the same tail argument gives \([4\delta,5\delta]\).
For \(s=r/(5\delta)\ge4\), \(s\le\lceil s\rceil\le5s/4\) gives the required number of copies, and the identity realizes zero.
The progressions \(2^{i+1}(2l+1)\), \(l\ge0\), are disjoint for different \(i\).
The choices of \(q\), block size and matrix size for distinct targets impose no joint independence requirement.
Thus one action realizes the entire prescribed countable set.
It may differ from the action in (4).

Finally any failure in the [original contract](../../tasks/Yin_T_A0001_v1.md#contract) restricts to the finitely generated subgroup of matrix supports.
The unrestricted alternative of [v2, assertion 2](../../claims/Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) with the singleton \(\{1/2\}\) supplies a finitely generated torsion-free \(H\) with that projection trace in \(D_{\mathbb Q}(H)\).
Hence \(B=H\), \(\mu=1/4\) and \(\gamma=0\) work simultaneously.
Four block copies with inputs \(r_k/4\) give the prescribed matrix nullities in \([0,1]\).
One scalar projection of trace outside the countable set for this \(K\) violates (5).
This proves the universal equivalence without requiring a division-closure seed in every initially failing power.

### Source checks and limits

I checked [Jaikin-Zapirain and López-Álvarez, arXiv v4, Proposition 6.5, pp. 31–32](../../literature/pdf/JZLA20--arxiv-v4.pdf#page=31) and [Lück and Linnell, arXiv v3, Definition 2.2 and Theorem 2.3(3), pp. 9–10](../../literature/pdf/LL18--arxiv-v3.pdf#page=9) in the originals.
The extension theorem allows the complex field and requires local indicability only of the quotient.
Inversion of the group basis and transposition of matrix indices convert row right convolution to column left convolution while preserving the trace at the identity.
The algebraic kernel is given by the same kernel projection, so the criterion concerns the actual division closure with the stated trace.
Equality with the star-regular closure follows here from the division ring argument above, independently of the source's notation for rational closure.
I accept these results at statement and applicability depth, using the [recorded source inspection](../literature/JZLA20/Yin_U001.md#atiyah-proof) and [regularity and support conventions](../literature/JZ19/Yin_U001.md#regular-closure-definitions) without a new full audit of their proofs.

I checked the tail inequality in [Kakeya, p. 251](../../literature/pdf/Kak14.pdf#page=2), cited in [the subsum calculation of v2](../../claims/Yin_C_A0248_v2.md#integer-matrices-and-countable-simultaneous-choices).
Only the positive geometric sufficiency argument is used and is proved directly.
I checked [Erschler and Zheng, p. 1377](../../literature/pdf/EZ20.pdf#page=16) and [their reference 27](../../literature/pdf/EZ20.pdf#page=40).
Their involutory construction and Example 3.1 support the stated comparison and attribution to P. Hall.
I did not inspect Hall's proof.
The integral realization with a fixed kernel is established within the candidate.
The [matrix range comparisons](Yin_R_A0201_v2.md#all-real-nullities) and [height test](Yin_R_A0337_v1.md#powers) supply context only.
I found no missing source input at these scopes and draw no priority conclusion.

The equivalences leave open whether any power fails the original integrality condition.
They supply no finitely supported zero product for [A0002](../../tasks/Yin_T_A0002_v1.md#contract).
Membership in \(D_{\mathbb Q}(J_\theta)\) coupled with failure of membership in \(R(K)\) compares different groups and leaves the [same-group question of A0003](../../tasks/Yin_T_A0003_v3.md#contract) open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Fixed nilpotent kernel](#fixed-nilpotent-kernel) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Fixed nilpotent kernel](#fixed-nilpotent-kernel) | [Statement](../../claims/Yin_C_A0248_v4.md#statement) | Action family, six equivalences for every lamp group, offsets, simultaneous choices, amenability and the universal division test. |
| [Fixed nilpotent kernel](#fixed-nilpotent-kernel) | [Argument](../../claims/Yin_C_A0248_v4.md#argument) | Whole argument (1)–(13), integral pairs, both descent tests, all finite systems, free rows, separate quantifiers and comparisons. |
| [Fixed nilpotent kernel](#fixed-nilpotent-kernel) | [Range theorem](../../claims/Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) | Fixed-group countability, positive weights, interval dimensions, Schur realization, free rows and a projection of trace one half. |
| [Fixed nilpotent kernel](#fixed-nilpotent-kernel) | [Length selections](../../claims/Yin_C_A0177_v2.md#decision-reviewed-decorated-lamps) | Binary representation, stopped advance, return, one run and subsums with the new commutator checked here. |
| [Fixed nilpotent kernel](#fixed-nilpotent-kernel) | [Alternation](../../claims/Yin_C_A0096_v1.md#decision-alternating-coefficients) | Contrapositive of part 2 applied to a failing direct power. |
| [Fixed nilpotent kernel](#fixed-nilpotent-kernel) | [Affiliated subgroups](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Actual traces, supports and inversions in the indicated subgroup inclusions. |
| [Fixed nilpotent kernel](#fixed-nilpotent-kernel) | [Locally indicable quotient](../literature/JZLA20/Yin_U001.md#atiyah-proof) | Proposition 6.5 for the shift and the locally indicable direct factor. |
| [Fixed nilpotent kernel](#fixed-nilpotent-kernel) | [Division criterion](../../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) | Torsion-free division closure criterion in the regular representations. |
| [Fixed nilpotent kernel](#fixed-nilpotent-kernel) | [Normal subgroup intersection](../../claims/Yin_C_A0158_v3.md#decision-reviewed-locally-indicable-quotients) | Normal case with kernels \(W\) and \(K\) under integrality. |
| [Fixed nilpotent kernel](#fixed-nilpotent-kernel) | [Coordinate dimensions](../../claims/Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Formula (8) for projection traces and the dimension in (12). |
| [Fixed nilpotent kernel](#fixed-nilpotent-kernel) | [Relative inverse equations](../../claims/Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems) | Graph of the general seed over rational coefficients and its hidden kernel. |
| [Fixed nilpotent kernel](#fixed-nilpotent-kernel) | [One matrix](../../claims/Yin_C_A0158_v1.md#group-ring-equations-for-a-regular-closure-matrix) | Single relative inverse as an illustration over its stated coefficient ring. |
| [Fixed nilpotent kernel](#fixed-nilpotent-kernel) | [Erschler and Zheng](../../literature/pdf/EZ20.pdf#page=16) | Example 3.1, the preceding construction and the attribution to Hall. |
| [Fixed nilpotent kernel](#fixed-nilpotent-kernel) | [Earlier height test](../../claims/Yin_C_A0395_v1.md#decision-reviewed-powers) | Comparison only with the conjugation and sequence tests. |

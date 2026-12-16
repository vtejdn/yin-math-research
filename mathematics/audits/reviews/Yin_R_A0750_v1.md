---
author: Yin
---

# From a binary matrix displacement to logarithmic loss and commutator bounds

## Finding

At 2026-12-16T15:13 UTC I independently reviewed for Yin the full [initial proposal of C798 v1](../../claims/Yin_C_A0798_v1.md#decision-initial) at Git blob `426ab6d2991998d30075b52671d52843f52d852b`.
I worked in an isolated agent context outside proof development and received no development dialogue or author defense.
I first inspected the proposal, the applicable [Task contract](../../tasks/Yin_T_A0006_v2.md#contract), the necessary mathematical inputs and the cited sources.
I reported my own first findings before consulting the assessment history and prior project reviews of the inputs.

**The proof establishes (3)–(7), including (5a), with the stated quantifiers.**
It gives a sufficient condition for a divergent omitted-zero logarithm in the unrestricted class.
The proof of (7) supplies generating sets but leaves the construction of the required fixed expression unresolved.
Whether (2) holds along a sequence with fixed \(P,b\) and unbounded \(\delta\sqrt{k}\) remains open here, as does the torsion-free question.

### Recovering a translation on a projection

Equation (1) gives \(c(g)=c(w)\) exactly when \(c(w^{-1}g)=0\).
The dual action preserves the shift and modulation pairing and takes \(e_x\) to \(e_{A_gx}\).
Orthogonality of the \(e_x\) then gives the product and conjugation rules for the \(U_M\), hence both representations in (8).
Each has identity \(e\) of trace \(1/2\), and every nonidentity group value has zero trace by the first coordinate.
The trace Hilbert space identifications therefore preserve support and relative inversion, with ambient ranks scaled by \(1/2\).
Formula (9) selects the two values of \(f_j(x)\) on each \(e_x\), so \(b\) factors suffice even when the rank is less than \(b\).

The two maps agree on the entire affiliated algebra of \(J_0\) by normality and spectral truncation.
Thus the product in (10) equals \(U_T eE=U_T E\), with \(E\) the **uncut** left support of trace \(\delta\).
Centered alternating sums from the uncut copy and the cyclic factor have vanishing identity coefficient by the free product normal form.
For \(0<\delta<1\) the projections \(p,1-E\) are free with traces \(\gamma,1-\delta\) strictly between zero and one.
I checked [Collins and Kemp, arXiv v3, (1.6)–(1.7), pp. 3–4](../../literature/pdf/CK14--arxiv-v3.pdf#page=3) against the cited source unit.
The free law depends only on the two traces since freeness fixes every mixed moment, so the atom calculation applies also in this finite tracial algebra.
The meet has trace \((\gamma-\delta)_+=0\), and the kernel of \(pEp\) inside \(p\) is precisely this meet.
For \(\delta=1\) both \(p\) and \(E\) are the identity.
As \(p\) commutes with \(U_T\), the left side of (11) reduces to \(U_T(pEp)(pEp)^\dagger\) even when \(E\) fails to commute with \(U_T\).

By [the rank calculation in R359](Yin_R_A0359_v1.md#rank-filtrations), replacing \(P_*\) by \(P(s)\) costs at most \(4\eta\) in \(E\) and at most \(4\eta\) in the second identity of (10).
In (11) the compression and relative inverse cost at most \(12\eta\) in addition to \(4\eta\) for the first product.
Conjugating the lamp costs at most \(32\eta\), the two quadratic terms together at most \(128\eta\), and the support at most \(512\eta=2^{-21}\delta\le\gamma/65536\).
The chosen bit is constant on each fiber of \(T\).
Twisting each lamp by a central involution preserves the relations of the specified subgroup and squares to the identity.
Applying that automorphism separately on each regular orbit in \(F_0\) realizes it in \(F\), with no need to preserve the translation group.
The product with the untwisted adjoint cancels the lamps and leaves the selected \(e_xp\) in the half-difference.

### Loss, individual divergence and the sign

Summing over the last coordinates leaves the binary projection on \(K_k\).
The coordinate exchange also acts by a permutation in \(F\) and fixes the cyclic factor.
The [binary estimate reviewed in R633](Yin_R_A0633_v1.md#finding) uses only this action on the product subgroup for the exact projection.
The mass below or at \(\exp(-\sqrt{k}/32)\) off zero exceeds \(\gamma/8192\) by the regular trace on the central summand and the cyclic trace.
Two changed factors and subtraction of the kernel mass cost at most \(4\gamma/65536\).
The remaining mass gives \(2^{-19}\gamma\sqrt{k}\ge 2^{-20}\delta\sqrt{k}\).

The [graph comparison reviewed in R459](Yin_R_A0459_v1.md#finding) clears denominators in the equations before adjoining the output selector.
It preserves the comparison off zero because the stacked kernel is contained in the equation kernel.
All choices of coordinates, the cyclic order and both permutations enter by group substitutions, so the graph has fixed integral coefficients and a uniform upper bound on the positive logarithmic integral.
Padding adds only zeros.
If losses are unbounded, restrict to the finitely generated marked subgroups.
Unless one loss is already infinite, choose losses at least \(4^j\) in the [interval estimate reviewed in R390](Yin_R_A0390_v1.md#injective-determinants).
The weights \(2^{-j-2}\) give divergence after the fixed finite scale cost.
The [unrestricted argument reviewed in R403](Yin_R_A0403_v1.md#uniform-nullities) supplies the order-two averaging projection for that application and matches the actual nullity in the final supplement.
The added rows remove the kernel while preserving the lower bound on positive singular counts after taking the Gram matrix.
This requires neither failure of strong Atiyah nor a nullity jump in the unrestricted class.

The \(a\) conjugates of \(J\) generate the retraction kernel and embed freely using the same exponents in \(J*\mathbb Z\), by reduced words.
Right cosets preserve the sign on passing to a subgroup.
In the reverse finite-index step the coset matrix is integral and its spectral projections have summed trace multiplied by \(a|F|\), since right translations identify the diagonal tests as in [R736](Yin_R_A0736_v1.md#finding).
This also applies to the projection at zero.
For \(a=1\) the kernel is \(J\) itself.

### Commutators and orbit growth

For (13) I checked the extension of the [three blocks reviewed in R483](Yin_R_A0483_v1.md#finding) to an arbitrary affiliated \(R\).
The two off-support expressions reduce to \((1-D_0)RY\) and \(-YR(1-L)\) using \(X^*(X^*)^\dagger=D_0\) and \((X^*)^\dagger X^*=L\).
The supported block is \(-Y[R,X]Y\).
Controlling adjoint expressions at the same time works because \([R,u^{-1}]=-u^{-1}[R,u]u^{-1}\) for a unitary letter.

Spectral cutoffs of \(X\) still commute with the stabilizer image.
Multiplying back with the two relative inverses shows that the commutator with \(\iota(wD)\) has the rank of \(A=(1\otimes Q_1)\iota(E_1)\).
By cyclicity and the first group coordinate, \(\|A\|_2^2=\delta\tau_N(Q_1)\).
As a product of projections \(A\) is contractive, so this is a lower bound on its rank.
The difference from the commutator with \(\iota(P(s))\) costs at most \(2\eta\), proving (5).

The inverse in \(h^{-1}0\) ensures invariance under left multiplication by the stabilizer.
When \(2r<k\), the two balls for \(w\) are disjoint and have independent fair selection events.
For each letter the expected disagreement is bounded by the marking probability times twice the excess volume \(N_{r+b}-N_r\).
For \(m\ge1\) letters one can therefore take \(\alpha_P=(1/2-2^{-29})/(2m C_P\log 2)\) with \(C_P\ge1\).
For a constant expression the commutator vanishes, contradicting the expected lower bound \(\delta/2-2\eta>0\).
The radii \(0,b,\ldots,(\lceil k/(2b)\rceil-1)b\) all satisfy the strict inequality.
Only invariance and the metric inequalities are used.

For (6) the old and new minimizing rows each have uniform index.
Avoiding the two exceptional blocks preserves the minimum among the unchanged rows, and the diagonal translation contributes at most \(q/d\) more to the exceptional proportion.
After changing coordinates to \(B=g^{-1}Mg\), each stabilizer element acts identically on all fibers, and \(w\) sends every fiber to \(B+I_d\) with the same linear action.
Thus the same operator \(D_1\) of rank \(\delta\) occurs on every fiber even for affiliated \(D\).
Since \(R_{B+I_d}=-R_B\), the commutator involves a sum on each fiber.
Writing \(S_B=D_1+R_BD_1R_B\) gives \(2D_1=S_{B+B'}+S_B-R_BS_{B'}R_B\).
Averaging its rank bound gives \(\delta/3\), which exceeds the error \(2^{-29}\delta\) by a fixed positive multiple of \(\delta\).

### The uniform gap and finite images

I checked [Ershov and Jaikin-Zapirain, arXiv v2, Theorem 1.1, p. 1](../../literature/pdf/EJZ10--arxiv-v2.pdf#page=1).
The free associative ring on two generators is unital and finitely generated, and the elementary group has degree three.
I accept this theorem and the free projection law above at the level of their statements and applicability, without rechecking their original proofs.
The binary protocol and rational rank distances in [Li, Li and Liu, arXiv v4, §3.2](../../literature/pdf/LLL26--arxiv-v4.pdf#page=6) and [§4.2](../../literature/pdf/LLL26--arxiv-v4.pdf#page=8) supply motivation only.

The cycle and the matrix unit generate all matrix units by multiplication on both sides, including for \(n=1\).
Commuting transvections through another block supplies every missing row addition.
The conjugates of \(E_{11}\) include \(e_i e_i^*\) and \(e_i(e_i^*+e_j^*)\) for \(i\ne j\), so they span the translation group.
Almost invariant vectors approach their averages over the linear subgroup by the fixed Kazhdan pair.
For a nonzero \(B\), a uniform nonzero \(v\) avoids its kernel with probability at least \(1/2\), and then \(\ell(Bv)=1\) with conditional probability at least \(1/2\).
Since a sign flip gives squared displacement four on a unit vector, averaging squared displacements controls the entire component orthogonal to translation invariants.
Projection onto those invariants preserves linear invariance, giving the contradiction.
The resulting Kazhdan pair controls the fourfold conjugation representation, so the maximum estimate [reviewed in R749](Yin_R_A0749_v1.md#finding) applies to \(Y=\rho(g)\) and every affiliated \(X\).

For finite \(J\), the two factor actions can complete their partial regular orbits independently on one finite set of sufficiently large common multiple size.
Following suffixes separates the whole ball from the identity except at the identity itself.
Moment convergence for each Gram matrix follows because each fixed power has finite support, and the coefficient bound gives a common compact spectral interval.
The finite sign follows from the nonzero coefficient of lowest degree in the Gram characteristic polynomial, including the empty product.
The continuous majorants decrease to the logarithm with value zero at zero, since \((\log\epsilon)/\epsilon\) increases on \((0,1)\).
This yields the sign in (3) for finite \(J\) and explains why (7) alone cannot produce a divergent example.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Proposal](../../claims/Yin_C_A0798_v1.md#decision-initial) | Whole fixed proposal, declared inputs and limits at the stated blob. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0798_v1.md#statement) | Hypotheses (1)–(2), all conclusions (3)–(7) including (5a), varying groups, constants and limits. |
| [Finding](#finding) | [Coset](../../claims/Yin_C_A0798_v1.md#from-a-coset-to-a-character-projection) | Entire proof of (3)–(4), including (8)–(12), the individual witness and both sign restrictions. |
| [Finding](#finding) | [Complex ranks](../../claims/Yin_C_A0798_v1.md#tests-by-rank-of-commutators) | Entire proof of (5), (5a), (6) and (13), arbitrary affiliated coefficients, invariant distances and fiber averaging. |
| [Finding](#finding) | [Gap](../../claims/Yin_C_A0798_v1.md#linear-transformations-with-a-uniform-gap) | Generators, uniform gap, (7), finite-image approximation, sign and scope of the obstruction. |
| [Finding](#finding) | [C682](../../claims/Yin_C_A0682_v1.md#decision-reviewed-character-loss) | Binary positive singular count and (3)–(4) with a product projection and an existing implementing permutation. |
| [Finding](#finding) | [CK14](../literature/CK14/Yin_U001.md#ck14-u001) | Free meet formula and trace endpoints in (11). |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#operations-and-limits) | Rank inequalities, support continuity and factor three for relative inversion. |
| [Finding](#finding) | [C516](../../claims/Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | Fixed rational syntax, integral equations, output selector and comparison off zero. |
| [Finding](#finding) | [C448](../../claims/Yin_C_A0448_v1.md#individual-finiteness-forces-uniform-bounds) | Interval estimate (7) and fixed scale cost with the unrestricted substitution from C461. |
| [Finding](#finding) | [C461](../../claims/Yin_C_A0461_v1.md#any-jump-and-an-injective-matrix-of-determinant-zero) | Order-two projection, unrestricted interval construction and exact nullity matching for the injective Gram witness. |
| [Finding](#finding) | [C784](../../claims/Yin_C_A0784_v1.md#statement) | Coset restriction and trace multiplier applied to each spectral projection. |
| [Finding](#finding) | [C540](../../claims/Yin_C_A0540_v1.md#crossing-an-event-boundary) | Relative inverse blocks and the extension in (13) to arbitrary affiliated commutators. |
| [Finding](#finding) | [EJZ10](../../literature/pdf/EJZ10--arxiv-v2.pdf#page=1) | Theorem 1.1 for degree three over the specified unital associative ring. |
| [Finding](#finding) | [C797](../../claims/Yin_C_A0797_v1.md#decision-reviewed-rank-gap) | Maximum form of (2) from a Kazhdan pair for the group, with affiliated inputs. |
| [Finding](#finding) | [LLL26](../../literature/pdf/LLL26--arxiv-v4.pdf#page=8) | Binary coding and rational matrix rank distances in §§3.2 and 4.2 as motivation only. |

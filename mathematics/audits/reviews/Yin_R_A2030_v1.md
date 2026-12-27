---
author: Yin
---

# Independent review of the four-label sign and the overlap criterion

## Finding

At 2026-12-27T10:02 UTC I independently checked the full statement and argument of [C2063 v1, initial decision of 2026-12-27T09:58 UTC](../../claims/Yin_C_A2063_v1.md#decision-initial) for Yin.
I worked in a separate agent context and took no part in the proof development.
I formed my mathematical judgment from this fixed text, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the mathematical inputs below, without proposer discussion, drafts or prior findings on this claim.
I then checked the selected decisions and the recorded scopes of their review bindings.

**Mathematical finding.**
The argument establishes (1), the strict scalar estimate, the restrictions on a four-label counterexample and the general criteria and obstructions through (13).
Both injectivity assumptions matter in the reduction to (2).
The result gives a uniform lower bound of zero on the specified families and leaves the unrestricted lower-bound questions in the contract open.

### The reduction and the arithmetic of the ranks

In C2057 the eventual kernel is zero here, so the stack \(D\) has rank \(k\) and the Brown integral in its (3) is the omitted-zero logarithm with the contract's summed trace.
Powering multiplies this integral by \(d\).
The changes of row bases preserve the rank and the original rational structure is available before the Jordan changes.
The final powering ensures that two labels within one block determine the same right direction exactly when they lie in the same \(H_i\)-coset.
Different left blocks cannot share a right direction by the nonconjugacy in C2057.
Splitting of the range projection both identifies the horizontal ranks and fixes the individual coset parts, as required later in (6).
Equal weights within each orbit suffice since the product of the moduli is the absolute norm of a nonzero algebraic integer.

After normalizing the singleton blocks, the restriction of \(X^d\) to their common kernel is over \(\mathbb QG\).
In rational coordinates one can apply a numerical left inverse of \(R\) to \(X^dR\) because each coefficient maps into that kernel.
If \(D\xi_j\) approaches a vector on the sole remaining block, the part of \(\xi_j\) orthogonal to the common kernel tends to zero by the least positive singular value of the numerical stack, with the zero stack immediate.
Thus \(E=D_iR\) is injective with dense range in that block of the split range, including the zero-dimensional case.
Commuting the direction through \(E\) gives \(E(Wu^{-1})=Q_iE\).
Consequently the characteristic polynomial of \(Q_i\) annihilates \(Wu^{-1}\), and the primary idempotents transport through \(E\) to the required dense ranges.
This also explains why no commutation of \(X\) with the multiplier is needed.
If no block uses more than one extra label beyond its coset count, every relative subgroup is cyclic.
Otherwise one block uses at least three labels, leaving only the single-coset case just checked or exactly four labels on two cosets.

For a finite group-ring idempotent \(e\) over a number field, its range projection \(P\) satisfies \(Pe=e\) and \(eP=P\), so its trace is its rank.
In \(\mathrm t_G(e^p)\) all nonconstant cyclic lists cancel modulo \(p\), since a rotation preserves the condition that the product is the identity.
Among constant lists only the identity label contributes for all sufficiently large \(p\), by finiteness of the support.
Clearing a fixed denominator for reduction, this gives \(\mathrm t_G(e)\equiv\mathrm t_G(e)^p\) for the idempotent and every coefficient conjugate.
Hence the minimal polynomial of an integral multiple of its trace splits completely modulo all sufficiently large primes.
The ideal count in C2057 after (11) forces degree one.
This argument applies to the primary idempotents above and to the finite idempotents recovered below.

### Scalar and horizontal ranks

For three nonzero terms the scalar result of C9 v2 applies exactly to infinite-order pairwise differences.
Equality of rank with \(2/3\) forces the smallest triangle angle to be \(\pi/3\), hence all moduli coincide.
In the torsion-free case normalization and coset restriction give the connected infinite graph of C1773.
A cycle shorter than eight forces infinite metabelianization, so C1495 gives injectivity for the actual complex coefficients.
At girth at least eight the six input vertices at distance two and the twelve outputs at distance three are distinct within their respective layers.
For \(p=\|\pi\delta_e\|^2=(\pi\delta_e)(e)\), the distance-two mass \(M_2\) is at least \(3p^2/2\).
The two forward outputs at each such vertex together require at least its squared modulus in distance-four mass counted with multiplicity.
Thus \(M_4\ge M_2/3\) and \(p\ge p^2+M_2+M_4\ge3p^2\).
Equality for \(p>0\) forces both children in each two-term estimate to have equal nonzero modulus, starting at the root.
A path to distance five gives a nonzero distance-four value counted at most twice, contradicting equality.
The cyclic computation covers shorter supports.

For a non-virtually-cyclic relative subgroup, a repeated difference through three labels would place the labels in a cyclic translate.
Two distinct reversed pairs with coinciding differences would yield generators of order two after changing the base label, also impossible.
The only possible extra fourth-moment term is therefore bounded by \(2x_sx_t\le x_s^2+x_t^2\).
With second moment one this gives rank at least \(1/2\) by trace Cauchy–Schwarz.
In the virtually cyclic case restriction multiplies the summed trace by the finite index.
The infinite cyclic rank is the generic matrix rank, and in the finite cyclic case coefficient conjugation permutes the character evaluations after extending to include their roots of unity.

For \(3+1\), invariance under the nilpotent logarithm puts the amplified orbit span \(V_\lambda\) inside the split range.
Projection to \(V_\lambda^\perp\) leaves precisely the closure of the projected triple range.
An algebraic quotient with that kernel differs by an invertible numerical map on the target.
This verifies the rank addition in (3) and its compatibility with conjugation.
The singleton removes at least one unit of the integral budget.
At \(k'\le1\) a nontrivial orbit with positive ranks exhausts the budget in two halves.
At \(k'\le2\) under the relative-order hypothesis, three positive ranks would all equal \(2/3\).
For an unequal pair alone, the smaller rank is below one.
A row annihilating the first coefficient of any column then annihilates that entire column, since the surviving binomial or monomial would have rank one.
Two independent column lines would give separate scalar ranges of total rank at least \(4/3\).
Hence all coefficient columns share one line, a property preserved at the conjugate root.
Both ranks are at most one and their integral sum is at least \(4/3\), forcing equality.

For \(2+2\), with both parts present, an independent pair of coefficients in one column gives a monomial compression.
Two distinct numerical lines give rank at least one by the two binomial bounds.
On a common line an orthogonal vector would have constant modulus along infinite subgroup orbits, hence vanish.
These cases suffice at \(k\le2\), with a single nonzero part covered by cyclic restriction.
For infinite-order \(h,j\), two chosen columns with different spans and combined dimension at least two give rank two by projecting away one span while retaining the other column nontrivially.
For a common plane, elimination leaves \(S-hR\).
On its kernel the compression of \(S^*S-R^*R\) vanishes.
A nonzero Laurent polynomial here is injective and sends that kernel into its orthogonal complement with equal range dimension.
In the zero-polynomial case \(ad-bc\ne0\) excludes a common zero, so equality of moduli makes \(R\) invertible on the circle.
Then \(S-hR=h(U-I)R\), and \(\tau_G(U)=0\) since \(h\notin\langle j\rangle\).
The real part of this mean bounds the atom at one by \(1/2\).
Thus the pair of columns gives at least \(3/2\) at each conjugate, unless the total numerical span is one and both ranks are one.
At \(k=4\) an unequal pair in the former case would sum to more than three and leave less than one for any other nonzero block.
Its sum must therefore be four.
The smaller rank is below two, so each cyclic part has integral rank one and keeps that rank at the larger root, contradicting this sum.

### Interpolation, boundedness and finite support

The coset identities and the Jordan exponential give (6) by multiplication by \(D^\dagger\) on the left.
The maximal block lengths yield \(r\le kb\), and nonzero roots allow backward recurrence.
The other-root shift factors act invertibly on each remaining polynomial space, proving independence on every \(r\) consecutive indices.
The determinant lower bound for each such basis survives averaging since the weights \(p_t\) sum to one.
At the regularized minimum, \(\eta\|x\|^2\le f(0)-\inf f\) makes the gradient error \(O(\sqrt\eta)\).
The finite positive minimum of \(p_t\) on its support converts this to the relative bound in (7).
Repeated times retain their separate indices, and conjugation by \(M(x)^{-1/2}\) gives the exact identity in (7).

Right multiplication moves a coefficient at \(y\) to \(yu^{t+i}\), so using \(F_u u^i\) in (4) and summing over \(i\) costs exactly the factor \(r\) in (9).
Integrating finite positive level sets of the squared masses counts the smaller endpoint mass on each edge with multiplicity.
All terms are nonnegative, and (7) bounds each squared scalar by its endpoint mass times the edge weight.
In each row, pairing a largest scalar with every other one covers the sum of the remaining squares.
The two norm bounds in (11) follow by (7) and Cauchy–Schwarz, and their difference is positive exactly for \(Q<1/m\).
If \(c\) denotes this difference, applying the row inequalities to a spectral projection \(P\) of \(BB^*\) below \(c^2\) gives
\[
  \mathrm t_G(PBB^*P)\ge c^2\mathrm t_G(P),
\]
which forces \(P=0\).
Thus \(B^*(BB^*)^{-1}\) is a bounded right inverse, and the affiliated solution equals \(YB^*(BB^*)^{-1}\) before any square summability of the unknowns is assumed.

For the finite set maximization, the negative linear bound \(-(Q'-Q)|F|\) bounds the relevant cardinalities, and bounded degree with a finite weight list then gives only finitely many objective values.
Adjoining an outside set counts its internal and crossing edges exactly once.
On integrating, a crossing edge charges the full outside mass times its weight.
All rows meeting the complement have zero output by the choice of \(F_0\).
A completely outside row has largest squared modulus at most \(m-1\) times the remaining squares, while in a mixed row every outside scalar has a crossing edge.
The resulting bound on the outside mass by \(mQ'\) times itself forces finite support.
Undoing the finite numerical change gives a uniform label count in (6), and the \(d\) residue classes extend this to all powers.
For \(m=1\) the first \(r\) equations after right translation already recover all coefficients directly.

### Descent, columns and obstructions

Since the range projection fixes the pieces, \(De_{i,\lambda}=\pi_{i,\lambda}D\).
The affiliated left inverse implies idempotence, uniqueness and equality of rank with the projected stack.
For a finite solution, comparing coefficients on its support gives a consistent full-column-rank linear system over a number field.
Conjugating this system and changing the numerical rows identifies the conjugate solutions without applying field automorphisms to arbitrary affiliated entries.
The trace calculation above proves the claimed rationality and equality.

In (12), multiplying by \(R_u u^{-n}\) erases the other directions, so the first \(r\) rows recover every \(A_{u,\lambda,j}R_u\) and generate every later translated column over the group ring.
Translation back preserves the right module.
The equality for \(De_{i,\lambda}\) and commutation of \(\pi_{i,\lambda}\) with the block operator show that \(e_{i,\lambda}\) commutes with \(X^d\).
It therefore maps the indicated module to finite columns.
At \(b=k=4\) in the torsion-free case, (3) and the two-pair result force any negative example to have partition \(3+1\) and a singleton orbit span of dimension one.
The original integral coefficient has rational image line invariant under \(Q_i\), with nonzero rational algebraic-integer eigenvalue.
The kernel of \(c\) over the group ring is generated by the numerical kernel basis, already present at \(n=0\).
Surjectivity of \(c\) on the module would thus imply equality with the full module, proving the proper right ideal condition.

For two directions the finite induced edge count in a forest gives \(q(p)\le1/L\) for uniform weights.
In the free case each interior exponent after collection is a nonzero difference of successive times, including the middle power for a two-edge walk.
Zero end times cannot empty the reduced word.
Hence a negative four-label example requires a cycle at every choice of \(2r+1\) times.
For general \(m\ge2\), Cauchy–Schwarz on the translated indicator functions and \(2\sqrt{ab}\le a+b\) give the factor \((m-1)/2\).
Convolution contracts each pair norm relative to either factor, so finitely many strict improvements for separate pairs would combine to contradict failure of (5)'s conclusions.
This verifies the fixed-pair quantifier and constant in (13).
Averaging near-norming coefficients of the regular representation gives defect at most \(2/N\) and preserves the asserted real lower bound in the limit.
The generated subgroup is countable and the uniform norm bound extends the diagonal limit to its reduced algebra.
For commuting directions the cyclic spectral maximum at the trivial character is indeed one.

### Source scope

The direct proof inputs match their selected versions and the applicable independent coverage in [R2024](Yin_R_A2024_v1.md#finding), [R1733](Yin_R_A1733_v1.md#finding), [R1454](Yin_R_A1454_v1.md#finding) and [R28](Yin_R_A0028_v1.md#whole-artifact-finding).
I checked the cited mathematical interfaces and the declared review scopes, without repeating the transitive source audits or the longer cycle enumerations.
The signed comparison in C9 v9 concerns mass on the entire interval \([0,1/100]\) and is used only for context.
I found no missing mathematical premise in the direct sources.
The numerical weighting in (7) is justified by the local determinant argument, independently of any general theorem on radial isotropic position.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2063 v1 statement](../../claims/Yin_C_A2063_v1.md#statement) | Both injectivity hypotheses, full sign ranges, partitions, strict scalar estimate, support, column, free-pair and norm conclusions. |
| [Finding](#finding) | [C2063 v1 argument](../../claims/Yin_C_A2063_v1.md#argument) | Whole proof through (13), including the arithmetic, endpoint, finite support and right-module arguments. |
| [Finding](#finding) | [C2057 v1](../../claims/Yin_C_A2057_v1.md#decision-reviewed-centralizer-weights) | Integral powered intertwiner, support counts, separation, horizontal ranks and range splitting, conjugation, trace reduction and idempotent calculation. |
| [Finding](#finding) | [C1773 v1](../../claims/Yin_C_A1773_v1.md#decision-reviewed-short-relations) | Girth below eight forces infinite metabelianization for the normalized torsion-free subgroup. |
| [Finding](#finding) | [C1495 v1](../../claims/Yin_C_A1495_v1.md#decision-reviewed-metabelian-quotient) | Injectivity of the normalized trinomial with nonzero complex coefficients on that branch. |
| [Finding](#finding) | [C9 v2](../../claims/Yin_C_A0009_v2.md#decision-reviewed-cyclic-inertia) | Scalar angular inequality for three infinite-order differences and its equality and degenerate cases. |
| [Finding](#finding) | [C9 v9](../../claims/Yin_C_A0009_v9.md#statement) | Comparison only with the one-fifth estimate for signed coefficients in a torsion-free group. |

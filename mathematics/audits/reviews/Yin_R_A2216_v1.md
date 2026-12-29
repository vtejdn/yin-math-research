---
author: Yin
---

# Random orders, extreme matrices and the two-letter pencil

## Finding

At 2026-12-29T05:07 UTC I independently reviewed for Yin the entire statement and argument selected by [C2250 v1's initial decision](../../claims/Yin_C_A2250_v1.md#decision-initial).
I was an isolated agent outside proof development and received the fixed proposal, its required project inputs and the governing instructions without development discussion, author defenses or prior findings on the proposal.
I found no gap in the stated comparisons or the four examples.
I checked the cited project results at their uses, without a new audit of their full proofs, external sources or Task completion.

### Orders and determinants

The closed span of the cocycle values is invariant since \(\pi(s)b(t)=b(st)-b(s)\).
The centered Gaussian evaluations of the countably many differences have their joint law determined by the Gram matrices, which are unchanged by translating the sites on the right.
The increments on \(h^j u\) are the same Gaussian for every \(j\), with variance \(\|b(h)\|^2>0\), while differences within \(Lu\) vanish.
Countability makes strict monotonicity simultaneous on all lines.
Pullback preserves the required comparisons, and mixing with reversal gives equal orientation probabilities.

The stack with identity is injective and becomes a contraction after scalar rescaling, with the same additive normalization in the log Gram trace and the sum of log squared distances in C1414.
For a fixed column site, projection to its matched row and its identity output kills every earlier site by strict priority.
The preceding coordinates at this same site project to the preceding columns of the finite stack, as required for the Gram determinant.
The coefficient here is the whole block at the chosen displacement.
In (2) no extreme power can belong to \(L\) or coincide with another exponent, and in (3) the first differing exponent separates any two tuples.
Thus no duplicate contribution changes that block, including when a listed coefficient is zero.
Bijectivity makes the events that row \(a\) chooses displacement \(a\) a partition for the identity column.
Right invariance identifies each probability with its counterpart at the identity row, giving (6).
For \(t\ge2\) the rank limit uses a uniform bound on \(\log(1+t\lambda)/\log t\) on the bounded Gram spectra.
After subtracting \(d\log t\), \(\log(\lambda+1/t)\) decreases to \(\log\lambda\), including value \(-\infty\) at zero, giving twice the claimed full logarithm on both sides.

For (2) the endpoints straddle the tied \(L\)-level, so increasing lines select \(r\) and decreasing lines select \(-s\).
In (3) a change of coset representatives acts by right translation on the independent copies of each preorder.
At step \(j\) all later inverse factors are in \(H_{j+1}\) and preserve its tied level.
Each step translates each line by one fixed power, so the successive site maps compose to a bijection even for noncommuting letters.
Conditioning on earlier preorders fixes the current site and leaves probability \(p_j\) for the upper endpoint.
This yields the product law, with zero-probability corners omitted.
Full ordinary rank at every used integral corner gives injectivity by faithfulness, and the nonzero integer determinants have modulus at least one.
The trinomial uses the box \(\{0,1\}^2\) with probabilities \(1/2,0\).

### Marker and circuit

The two extreme coefficients for the \(h\) comparison are both \(-v\), and interchanging the letters gives the \(u\) comparison.
The infinite orders suffice in C2214 (4) for the contraction, its potential identity and both endpoint values \(-d_0\).
The combined pencil bound is finite at every potential argument and precludes atoms.
The endpoint values give \(d_0\ge\log 2\) by integrating \(\log(s(1-s))\le-\log4\).
Hence the C2233 boundary bound with zero loss dominates the limit at infinity, and the farther endpoint attains the supremum in the vertical limit.
The single bounds with \(|z|\) and \(|1-z|\) give the asserted costs at zero and one respectively.
For the retained circuit assumptions C2232 (1) charges the mean of this cost, and its triangular Gram calculation contributes \(d_0\) per call at each positive regularization.
Their difference gives the stated gain.
At one the two interval outputs reduce to copies of \(w-v\) with logarithm zero by the infinite order of \(w^{-1}v\), so the lower bound persists as the regularization tends to zero.

### Examples

The consecutive triples generate by the stated induction, and \(uvu^{-1}v^{-1}=(1\,4\,2)\) normally generates the alternating group.
An action on fewer than \(p\) points kills \(u\) and hence the whole group.
In the extension I read \(\chi\) as the injective homomorphism in C1622.
Perfection kills the coordinate sum modulo the integers.
For an element \(k\) of prime order \(q\), the nonintegral entry at the fixed coset \(\langle k\rangle\) makes the \(q\)-th power of any lift a nonzero translation.
The added permutation lattices provide the two cocycles and leave a finite-rank free abelian kernel over \(P\), giving the finite presentation by the lift table.
The translate sum in each zero-sum space vanishes, so the kernel of any subgroup surjecting to \(P\) has finite image in its abelianization.
This applies successively to the derived subgroups by perfection and to every subgroup of index below \(p\).
On the stabilizer preimage the orbit sum evaluated at \(h\) is the size of \(P/\langle v\rangle\) minus the size of the proper orbit, proving the claimed first index.

For the C2214 affine group the displayed involution conjugates \(a\) to \(b\).
Projection to the plane retains the interchange and the fixed translation direction for \(a\), while the consecutive conjugates generate the original group of finite abelianization.
For the infinite-dimensional example the group of C561 contains the infinite cyclic input.
Part 1 excludes torsion and nontrivial finite-dimensional linear images, and part 3 supplies finite presentation.
Both free factors have trivial linear images in finite dimension, so the same holds for their free product.
The second factor's translation vanishes on \(b_2\), and the linear parts cancel on \(a_2a_1^{-1}\) while its translation is nonzero since \(a\notin B\).
Finally in the increasing affine group right translation acts on the levels by a common increasing map, but \(ghg^{-1}=h^2\) would force a positive cocycle norm to equal its double.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2250_v1.md#statement) | All hypotheses and conclusions, including the weighted and one-sided cases and four examples. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2250_v1.md#argument) | Whole proof, from Gaussian levels and column comparisons to the marker and group constructions. |
| [Finding](#finding) | [C1414](../../claims/Yin_C_A1414_v1.md#decision-reviewed-random-past) | Distance formula (1) for the normalized identity stack. |
| [Finding](#finding) | [C1418](../../claims/Yin_C_A1418_v1.md#keeping-only-terms-at-equal-levels) | Order of projection and comparison of distances. |
| [Finding](#finding) | [C2214](../../claims/Yin_C_A2214_v1.md#decision-reviewed-marker-cost) | Potential identity and endpoints, interval outputs and affine group. |
| [Finding](#finding) | [C2232](../../claims/Yin_C_A2232_v1.md#decision-reviewed-correlated-cost) | Correlated substitution and positive-regularization Gram estimate. |
| [Finding](#finding) | [C2233](../../claims/Yin_C_A2233_v1.md#decision-reviewed-unequal-heights) | Zero-loss potential comparison and the consecutive interval hypothesis. |
| [Finding](#finding) | [C1622](../../claims/Yin_C_A1622_v1.md#an-explicit-torsion-free-extension-of-a-finite-perfect-group) | Residue cocycle, torsion obstruction and presentation by lifts. |
| [Finding](#finding) | [C561](../../claims/Yin_C_A0561_v1.md#decision-reviewed-linear-representations) | Two-generator embedding of the infinite cyclic group, finite subgroups, linear representations and finite presentation. |

---
author: Yin
---

# Uniform comparison for free rows with varying scalar embeddings

## Finding

At 2026-12-22T16:52 UTC I independently reviewed the full [C1283 v1](../../claims/Yin_C_A1283_v1.md#decision-initial) registered at 2026-12-22T16:49 UTC for Yin.
I was the isolated reviewing agent and took no part in developing the proof.
For this initial review I read the statement and argument, consulted the Task for scope and checked the cited mathematical inputs at their uses.
I received no development discussion, author defenses or previous findings on this Claim.
The argument establishes the constant rank and the uniform estimate (1), including the algebraic and regular expression variants.
This finding concerns the comparison itself and makes no completion judgment on A0006.

### Ranks and the common flag

In the completion example, expanding each entry in a field basis bounds the change of any putative extended rank by the sum of the coefficient rank errors.
This also kills the rank-zero ideal if the initial rank is unfaithful.
Each finite product involves finitely many basis products, so the approximants preserve the Sylvester axioms in the limit.
The resulting rank on the scalar extension of the completion is unique by C1023.
A division ring has the discrete rank metric and satisfies the stated condition with its center.

Each realization provides the required rank over the algebraic closure, and likewise over the complex numbers.
Uniqueness for all field extensions makes the rank sublevels invariant even under automorphisms that do not respect the involution.
C1022 (2) applies to \(L_aP\) over the extended algebra, with the entries of \(P\) central variables.
The reduced bases of vanishing polynomials in each bounded degree therefore descend to \(k'\) as in C515 (11).
An idempotent's ordinary trace fixes its dimension in characteristic zero.
The interval equations and all rank bounds have a common point over the larger field, so the ideal over \(k'\) is proper.
The finite residue extension in The26b U002 is trivial here.
Thus the replacement preserves dimension and can only increase the defect.
This transfers the complex maximum and every minimal strict extension, including the absence of an extension, to all the fields used in the proof.
C1282 (6) applies to the bounded free rows with summed trace, giving rank \(n-\nu\) at each realization.
Conjugation on the embedded algebraic closure has only finitely many choices on the fixed basis entries, hence on the projection formulas.

### The rank at the exponential cutoffs

Countability permits the diagonal choice of tests.
The violation forces \(T_i>i\log(i/n)\) for \(i>n\), so finite initial indices are immaterial.
For any fixed \(\epsilon>0\), eventually \(e^{-\epsilon u}\le i e^{-T_i/i}\).
Reciprocation includes the upper endpoint in (3) and ignores the kernel for rectangular matrices.
A nonzero scalar has unit mass, so (3) forces subexponential bounds in both directions.
Applying the monic root bound also to inverse elements extends these bounds to \(k'\).

The orders on the ring of nonnegative order add, allowing \(+\infty\), and every class outside the positive-order ideal has an inverse.
The root bound keeps roots of lifted monic polynomials in that ring.
The embedded \(k'\) survives the quotient because each nonzero element has order zero.

For a finite set of entries (3) allows right truncations at \(e^{u/j}\) with \(j\) increasing slowly and total rank loss tending to zero.
Intersecting a strict upper spectral space with the kernel of a perturbation and a low spectral space of the perturbed operator bounds the change in count by the perturbation rank.
One can first cap the upper space at a finite level and then pass to the limit, so the domain of an affiliated operator causes no loss.
The truncated entries have subexponential norms.
Hence lift changes of positive order give exponentially small errors in any fixed calculation, in addition to the vanishing rank losses.
The sum estimate with threshold divided by two absorbs these errors as \(\epsilon\downarrow0\), giving the same rank for all representatives of a tensor.
The product bounds follow by absorbing a subexponential norm into the threshold on either side.
For a triangular matrix the second diagonal equation costs a factor \(e^{\epsilon u}\) and the first costs at most \(e^{2\epsilon u+o(u)}\) after substitution.
Thus the direct sum of the chosen diagonal spaces misses the low space through \(e^{-4\epsilon u}\), giving the triangular axiom.
Block addition and normalization pass directly, and (3) removes the missing positive mass on every fixed matrix over \(R_a\).
Uniqueness now identifies the restriction to \(k'\).

### Projected rows and return to the original tests

The bounded moving projections descend to idempotents of the prescribed dimension in the residue field.
For (4) only \(L_a(W_{j-1}+X_i)\) needs the tensor rank.
Its component in \(Q_{a,j-1}\) has upper count bounded by the previous ordinary rank at every threshold.
Subadditivity for sequences thus gives the stated lower bound for the complementary component without any scalar descent of \(Q_{a,j-1}\).
The closed image of \(D_{aj}\) is the orthogonal difference of the nested closed row images.
Consequently the ordinary defects telescope, while the moving defects are at most the corresponding differences over the residue field.
Minimality excludes equality for every proper first trial when \(\nu>0\) and for every nonzero proper balanced trial.
The appended interval excludes equality even at its upper endpoint, also when \(h=0\).
These are precisely C1282 (2), and its threshold in (3) equals \(t_i\).

The graph argument uses the unital generating star rings of the cited finite systems, so coordinate rows are available.
For an affiliated equation matrix the kernel projection still represents the kernel on affiliated columns.
On its Hilbert space range the appended matrix acts by the bounded coordinate row and contains the whole kernel of the appended system.
Subtracting the equal nullities thus preserves the positive small-tail comparison of C516.
The same reasoning applies to a relative inverse.
The chosen scalar projections are selfadjoint at the realizations, so their conjugate entries are determined by transposition on the fixed list along \(\omega\).

Separability gives an invertible evaluation matrix for the finite coefficient extension.
Its entries and inverse entries belong to the embedded \(k'\) and have subexponential upper bounds.
The desired block contributes at most the total small mass of the direct sum, with no division by the degree.
The two inverse norms in C1275 increase \(e^{-u}\) to at most \(e^{-u/2}\) eventually along \(\omega\).
After division by \(b_L(t_i)>i e^{-T_i/i}\), (5) would give \(1\le o(1)+hq/i\).
For \(k/k_a\) algebraic, scalar tests in \(k_a\) already control all of \(k'\), and the same finite restriction works over each \(k_a\).

### Source scope

I checked the cited project results and arguments at the interfaces below, including the [rectangular graph equations](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) and the [interior subordination input](../literature/BBL21/Yin_U001.md#upper-half-plane-subordination-without-a-kernel-hypothesis) used through C1282.
I checked the [finite residue statement](../../literature/pdf/The26b/00FV--20261125.html#00FW) against its recorded edition.
I found no missing source input at these uses.
I relied on the accepted underlying results without a fresh audit of their entire proof chains or the original analytic foundations.
The comparison with C1146 supplies no premise.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1283_v1.md#statement) | All hypotheses, completion example, rank, uniform comparison, algebraic extensions and unital generating rings. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1283_v1.md#argument) | Whole proof through (2)–(5) and both variants of the test list. |
| [Finding](#finding) | [C1023](../../claims/Yin_C_A1023_v1.md#decision-reviewed-all-fields) | Uniqueness over the simple regular completion. |
| [Finding](#finding) | [C1022](../../claims/Yin_C_A1022_v1.md#polynomial-sublevels) | Closed sublevels for a normalized Sylvester rank over each extended algebra. |
| [Finding](#finding) | [C515](../../claims/Yin_C_A0515_v1.md#choosing-projections-over-the-given-field) | Descent of invariant equations and idempotents in an interval. |
| [Finding](#finding) | [The26b U002](../literature/The26b/Yin_U002.md#residue-fields-of-finite-type-algebras) | Finite residue field extension over the algebraically closed base. |
| [Finding](#finding) | [C1282](../../claims/Yin_C_A1282_v1.md#decision-reviewed-moving-scales) | Fixed kernel formula (6) and all strict tests for the moving comparison (3). |
| [Finding](#finding) | [C516](../../claims/Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Graph comparison on affiliated columns and separable restriction of scalars. |
| [Finding](#finding) | [C1275](../../claims/Yin_C_A1275_v1.md#elementary-changes-in-a-test) | Spectral comparison under invertible changes on both sides. |

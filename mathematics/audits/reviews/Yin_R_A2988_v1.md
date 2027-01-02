---
author: Yin
---

# Arbitrary commuting lamp automorphisms under the inverse word hypothesis

## Finding

At 2027-01-02T01:15 UTC I completed an initial independent review for Yin of the full [statement](../../claims/Yin_C_A2995_v1.md#statement) and [argument](../../claims/Yin_C_A2995_v1.md#argument) of C2995 v1.
I worked in an isolated agent context and took no part in developing the proof.
I received the fixed mathematics, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), the specified dependencies and the cited source passage, without prior findings, assessments or development discussion.
I find the argument valid throughout its stated scope.
I checked the upstream results at their uses below, with no claim of a new independent review of their entire proofs or of Task completion.

### The first restriction

Finite orbit of a lamp function under any subgroup is equivalent to finite orbit of every site in its support, by taking the union of translated supports in one direction and the finite permutation action on that union in the other.
This identifies \(K\) because the \(J\) component is fixed.
Removing that component on the left before deleting the finite-orbit coordinates gives a representative on \(\Omega_i\), unique because a ratio of two such representatives in \(K\) must be trivial.

The [coordinate calculation in C2985](../../claims/Yin_C_A2985_v1.md#which-coordinates-can-mix) applies before its extra hypothesis (1).
Moving the source while fixing the target repeats an image among commuting factors generating the target.
Moving the target while fixing the source repeats the source map, so a preimage of a lamp at the first target must cancel that source contribution at the second using factors commuting with the entire image.
At the first target the arbitrary prescribed value therefore commutes with the image as well.
Together with preservation of \(Z(D)\) this gives inclusion of the noncentral stabilizer sets under each automorphism and equality by inversion.
Thus the product and inverse rules for \(\sigma\) hold even in the semidirect product.

All labels in \(K g_i g_j^{-1}K\) can contribute exceptional stabilizers only from \(F\), since \(K\) contributes none.
Indeed applying the right coefficient to an identity column gives support in \(K\), translation moves it into \(g_i g_j^{-1}K\), and the left coefficient preserves the union of right \(K\)-cosets containing that set.
Hence [C2983 (3), (7)](../../claims/Yin_C_A2983_v1.md#how-to-choose-the-word) applies with at most \(|F|\) exceptional stabilizers, all of infinite orbit.
Its kernel equality permits the return from the nonzero cut to the cut including zero once \(P_*\) is injective.
The [block construction](../../claims/Yin_C_A2985_v1.md#discarding-stabilizers-with-infinite-conjugacy-orbit) retains precisely the surviving pairs, since each common right translation cancels within the Gram.
Separate columns prevent cross terms after merging equal positions.
This preserves \(E_KP\), the inverse average and the subgroup fixing the coefficients, with at most \(m\) positions and width at most \(mw\).

### Comparing the two restrictions

For [C2994](../../claims/Yin_C_A2994_v1.md#a-finite-family-of-subgroups), each distinct-position ratio has infinite orbit and is determined by the images of its support.
With the discrete length, [C2982 (5)](../../claims/Yin_C_A2982_v1.md#counting-a-high-moment) has \(|A_h|=q\le |F|\) and tuple multiplicity one.
The [moment choice in C2985](../../claims/Yin_C_A2985_v1.md#uniformity-in-the-lamp-entries) therefore gives the required uniform estimate for arbitrary phases, also on the subgroup by right cosets.
For empty support there are no ratios to test.

The finite conjugacy orbits of the stabilizers from \(F\cap\Omega_0\) give the asserted normal subgroup and conjugation-closed family of intersections.
Fixing \(F_W\) pointwise costs finite index in \(W\), so finite \(L\)-orbit implies finite \(W\)-orbit and \(K_L\subseteq K_W\).
Every \(h\in\Gamma_0\) preserves the stabilizer of each relevant site in \(\Omega_0\), hence its \(W\)-orbit size.
Across different blocks \(A'\) a translated ratio still has a site of infinite \(W\)-orbit in its support.
Its cross term vanishes under \(E_{K_W}\) because the coefficients are over \(K\subseteq K_W\).
Within each finer block the ratios have finite \(L\)-orbit, so the common finite-index subgroup \(L'\) fixes the \(D_C\).
Between finer blocks in one \(A'\), the \(\Omega_0\) parts are fixed by \(L\), forcing the central differences to have infinite orbit even under \(L'\).

I verified the attribution to Neumann in [LS08, Acta Arithmetica 131 (2008), p. 341, Theorem 1.1](../../literature/pdf/LS08.pdf#page=1).
The statement covers arbitrary groups and finite covers by left cosets, so the forbidden cosets of infinite-index stabilizers cannot cover \(L'\).
I checked the statement for attribution only.
The local convex hull proof also works, since the least-norm vector is invariant and supported on infinite orbits, and intersection sizes are nonnegative integers.
In two determinant products the last differing row has a distinguishing site outside every earlier support, and later contributions agree.
The \(r!\) distinct signed monomials lie in a finitely generated torsion-free abelian subgroup, regardless of torsion elsewhere.
The [Laurent estimate in C2037](../../claims/Yin_C_A2037_v1.md#uniform-bounds-on-the-abelian-fractions) at \(r^{r-1}\delta\) bounds the probability of any singular value at most \(\delta\), since \(\|M\|\le r\).
Multiplication by \(r\) gives the summed trace bound (5), including \(r=1\).

For a nonzero cut \(Q\) of \(Y_W\), the [inverse step](../../claims/Yin_C_A2983_v1.md#passing-the-spectral-cuts) applies to \(\tau(Q\,\cdot)/p\) by summing on the identity columns of \(Q\) and using Cauchy–Schwarz.
Generation by the inverse letters supplies words for the chosen translations, so the successive square roots give (6) from \(\tau(QP)\le p e^{-t}\).
The cross terms just excluded leave nonnegative block contributions.
Taking the adjoint after right translation gives exactly \(h_j(z_C^{-1})u_C^{-1}D_C^*Q\), with no commutation through \(D_C\).
For the \(rw\)-by-\(k\) column \(V\), (4) gives \(V^*V\le Q\).
Thus \(VV^*\le I\) bounds the low output contribution by \(w A_0\delta^\nu/k\), while the upper contribution is at most \(\delta^{-2}rp\exp(2d-2^{-l}t)\).
The specified \(\delta\) makes both exponentially small.
Summing recovers \(\tau(QY_L)\), and splitting against the two spectral projections of \(Y_L\) proves (3) by traciality without commuting \(Q\) with \(Y_L\).

This is the implication for the same \(P\) required by C2994.
With the marked action and \(F\) fixed, a ratio stabilizer depends only on its support and the partition by equal values.
These possibilities and the kernels of the bounded permutation actions of two generators are finite in number.
All required finite indices and orbit sizes are therefore bounded, and one can select the displacing words from finitely many lists for the resulting \(L'\), site sets and row counts.
Together with the initial word length bound \(36|F|^4\), this verifies uniformity.

### Original forms and polar factors

The [kernel and normalization arguments in C2987](../../claims/Yin_C_A2987_v1.md#filling-the-common-kernel) require neither of its extra hypotheses.
The invariant kernel projection belongs to the subgroup algebra by square summability.
Filling it adds \(k\) columns without adding positions.
The [invariant normalization](../../claims/Yin_C_A2987_v1.md#a-positive-lower-bound-after-normalization) gives the average \(1/(mb_0)\), length at most \(b_0-1\) and a positive lower bound for \(Y_0\).
Using the newly proved tail for the normalized form supplies all its positive logarithmic moments and a uniform first moment for the [loss comparison](../../claims/Yin_C_A2987_v1.md#the-loss-and-the-original-size).
With \(X\le mY\) and common kernel, [C2986 (1)–(4)](../../claims/Yin_C_A2986_v1.md#changing-the-normalizing-form) gives the finite relative loss and moment equivalence even when both omitted logarithms diverge.
For square integral \(A\), the positive singular values are squared and the trace multiplier is \(k\).
Restriction cannot increase the coefficient sum of \(AA^*\), bounded by \(\|A\|_{\ell^1}^2\).
When \(K=J\) is sofic, [C451](../../claims/Yin_C_A0451_v1.md#sofic-groups-and-arbitrary-conjugacy-classes) applies to the integral \(Y\) with zero omitted.
The occupied coset count is bounded by the coefficient sum for nonzero input, and zero contributes zero.

Finally the [polar normalization in C2980 v2](../../claims/Yin_C_A2980_v2.md#applying-the-estimate-to-7) preserves both initial projections by injectivity of the left multiplier.
The normalized Gram is injective by the new tail, so the two polar products differ by unitary factors on the left and right.
The tail times \(t\) tends to zero, giving \(\eta=d\) by [C2980 v2 (7a)](../../claims/Yin_C_A2980_v2.md#loss-from-two-rectangular-factors) without its ratio tests.
Equal initial projections give a unitary product and zero loss, and square coisometries have full initial projections.
This excludes those product factors for \(d>0\) while allowing a rectangular presentation and leaving unrestricted rectangular product factors subject to the loss equality.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2995 v1 statement](../../claims/Yin_C_A2995_v1.md#statement) | All hypotheses and conclusions, including uniformity, relative loss, integral bounds and the scaled identity. |
| [Finding](#finding) | [C2995 v1 argument](../../claims/Yin_C_A2995_v1.md#argument) | Whole proof, including both restrictions, central determinant, spectral cuts, normalization and applicability of the cited inputs. |

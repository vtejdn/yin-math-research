---
author: Yin
---

# Sparse observations, centralizers and the sign of the logarithm

## Finding

At 2026-12-27T09:18 UTC I independently reviewed [Yin_C_A2057_v1, initial decision of 2026-12-27T09:13 UTC](../../claims/Yin_C_A2057_v1.md#decision-initial) for Yin.
I was the isolated reviewing agent and took no part in developing the proof.
I formed my mathematical judgment from the fixed statement and proof, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the necessary mathematical inputs, without development dialogue, drafts, strategy material, defenses or prior verdicts on this claim.
I then checked the input selection and the selected decisions and review coverage of the direct dependencies.
I find the entire statement and argument correct, including both interpolation tests, the unconditional three-label result for injective \(X\) and the limitation on class summation.
The sparsity and kernel hypotheses restrict the conclusions relative to the Task.

### The intertwiner and its range

C2051 gives the progression for C2043 with no requirement on gaps or commutation.
The bound used for the integral lattice is the sum of the sizes of the disjoint occupied sets at selected times, so it remains \(b\).
The lattice rows span the selected rows over \(\mathbb C\), and invertibility on their target and injectivity of \(A\) give the two inclusions identifying the eventual kernel.
An empty stack forces nilpotence.
Common powers, left translations and stacking preserve that kernel and cannot increase the sum of the support counts.
A further identification of two directions or of two distinct numerical roots by a common power would already have been detected by the conjugacy or root-of-unity test on the original finite lists.

The finite-index normal subgroup \(H\) centralizes the original finite collection of conjugates, hence also the conjugates of all their powers.
After taking powers into \(H\), their span is in \(Z(H)\), and a multiple of the torsion exponent gives the free abelian \(L\), including the trivial case.
The union defining \(H_i\) is directed by divisibility and unchanged by powering.
The differences \(ys^{-1}\) use at most \(|S_i|-p_i\) generators for \(p_i\) occupied right cosets, all centralized after one common power.
An embedding takes the generalized left eigenspace basis to another basis at the conjugate root, so the resulting change on the concatenated matrix is the same invertible row operation on each part.

For (6), the image of the closed range under \(Z\) is closed and has the same projection trace by polar decomposition, hence equals that range.
It follows that \(\exp(T)\operatorname{ran}P=U^*\operatorname{ran}P\).
The Gram operator of \(V_w\) is bounded below in the corner by \(\|\exp(-wT)\|^{-2}\).
Traced differentiation there gives \(2\partial_w F=\mathrm t_G(TP_w)\).
Differentiating the inverse Gram matrix subtracts \(P_wT^*P_w\) from \(P_wT^*\) in \(\partial_{\bar w}P_w\), giving exactly \(2\|(I-P_w)TP_w\|_2^2\) for the Laplacian.
Conjugacy of \(P_{w+1}\) to \(P_w\) by \(U\) makes the horizontal boundary derivatives cancel.
Both exponential norms grow at most polynomially in \(|y|\) on the strip, so the convex horizontal mean has sublinear growth at both ends.
Its constancy forces the continuous nonnegative Laplacian to vanish, including at zero.
Thus \(T\) preserves the range, both exponentials preserve it, and \(U\) maps it onto itself.

The projections onto the generalized eigenspaces of \(T\) are orthogonal coordinate projections and preserve this range because they are polynomials in \(T\).
Within each radius, a nonzero Fourier coefficient of a block of \(P\) has finite orbit by square summability.
Return at time \(q\) forces both conjugacy of \(g_i^q,g_j^q\) and equality of the phases to power \(q\).
This gives exactly the diagonal blocks and support in \(H_i\).
Their projections fix every coset coefficient of \(D_{i,\lambda}\) separately.
Conversely the projection of the concatenation fixes \(D_{i,\lambda}\), whose range is dense in the projected range of the stack.
This identifies the two projections, and right cosets preserve the trace on passing from \(J_i\) to \(G\).

C1504 applies to the bounded intertwined operators and also to inclusion of each invariant block range.
Triangularity gives just the circle of radius \(|\lambda|\) on its ambient block, so domination puts mass \(r_{i,\lambda}\) on that circle.
The nilpotent restriction supplies exactly the complementary zero mass.
The power pushforward scales the logarithm by \(d\), with summed traces on all corners.
When the first two kernels agree, the initial Gram operator dominates that of the complementary compression, giving the asserted comparison by regularization, with equality for injective \(X\).

### Finite classes and arithmetic

In (7) the regularized left and right support operators are contractions converging strongly to the support projections.
Cyclicity and centrality therefore give equal traces on the two supports.
The other kernel term and every positive nilpotent degree on a range block have trace zero because the multiplying operators commute with the corresponding nilpotent restrictions.
For \(i\in I_1\) every label in \(g_i^nL\) has infinite order since \(g_i\) commutes with \(L\) and its positive powers have infinite conjugacy classes.
The finite sum used for pairing is invariant under \(J_i\).
Only its classes inside \(J_i\) contribute, and taking inverse classes conjugates the diagonal sums by selfadjointness.
Thus the restricted vanishing hypothesis suffices to remove the \(I_1\) terms.
Under \(D(J_i)\), C469 applies to the rectangular number-field matrix, and C417 puts \(BB^\dagger\) in the actual regular closure.
C711 applies there with the same group's determinant hypothesis because pairing with a central finite class sum factors through the center-valued trace.
C451 supplies the sofic case, including cyclic groups.

For \(i\in I_0\) the coefficient shift in (9) is \(l\mapsto v^{-n}l\).
The trace is independent of the chosen coset representative by cyclicity and centralization of \(L\) by \(H\).
The constant coefficient counts each of the \(c_{i,v}\) cosets once with weight \(r_{i,\lambda}\).
Rotation of closed words preserves the entire contribution to (8), including repetitions in the coset sum.
For fixed \(n\), the finitely many nonidentity cosets of labels in \(G/L\) exclude only finitely many primes at which their \(p\)-th powers could become trivial.
Thus the constant words give (11).

The initial Vandermonde determinant is a nonzero Laurent polynomial and vanishes on a Haar null set, so the identities descend to the rational function field.
Only \(1\le n\le r\) need simultaneous prime bounds.
After reduction preserving the distinct bases and the denominators, the second Vandermonde system forces \(f_j^p=f_j\) in the field itself.
A nonzero minor witnessing a nonconstant fraction survives all sufficiently large primes, which rules out such a fraction.
Uniqueness permutes the constants under the splitting-field automorphisms, so all conjugates of an integral multiple reduce to the prime field.

For \(R=\mathbb Z[c]\) of degree \(s\), the box argument produces a nonzero \(\beta\in I\) of coordinates \(O(X^{1/s})\) when the ideal index is in \((X/2,X]\).
The determinant bound gives \([I:\beta R]=O_R(1)\), and subgroups of \(m^{-1}\beta R/\beta R\) for fixed \(m\) give a uniform bound on the number of such \(I\) for each \(\beta\).
Thus the ideal count is \(O_R(X)\).
Complete splitting outside finitely many primes yields \(s\) independent choices per prime in a squarefree index, forcing growth at least of order \((t-1)^{-s}\) against an upper bound of order \((t-1)^{-1}\).
This proves rationality, hence equality at conjugate roots after division by the same coset count.
The product of moduli on each orbit is a positive integer, which proves the sign with the two conditions as stated.

### The two interpolation tests

Normalization leaves \(s^{-1}g_i s\) unchanged when both \(s\) and \(g_i\) are transformed as prescribed.
Equal positive powers within a direction force the labels into one original \(H_i\)-coset, whose relative labels commute with the final \(g_i\).
Across directions equality is excluded by conjugacy separation.
The fixed partition is available by finite thinning, and in the restricted test the inverse of the pair with \(v_C\) first gives the required relative label.
Left multiplication by \(D\) preserves the right cosets of \(K\), proving (13) with the relative label on the right.

After clearing a proposed dependence in (14), a collision between distinct translates requires \(u^n v^{-n}\) to lie in a fixed finite set.
Repetition would give equal positive powers, so the translates separate on a tail.
For each remaining coefficient C2043 applies to the rational restriction of the invertible exponential and polynomial shift.
On a progression of zeros the bases remain distinct after powering, so the shift argument of C2040 kills every polynomial.
Row independence therefore gives finitely many columns spanning the coordinate space.
Galois averaging preserves (15) and gives coefficients over \(\operatorname{Frac}\mathbb Q[E]\).
The finite conjugacy orbit of a common denominator has nonzero product in the Laurent domain of a finitely generated subgroup of \(E\).
That product is central in \(\mathbb ZK\).
The constant term and positive degrees of the nilpotent exponential then give (16) without commuting the interpolation coefficients past \(D\).

Here injectivity removes the initial kernel term in the trace calculation for \(B^n\).
The invariant factor \(f^n\) gives convolution by its coefficients on \(L'\), yielding (17) with the factor \([K:H']\).
Its reduction is nonzero for all large primes, so division by \(f^{pn}\) gives the same Frobenius congruence for the rational functions.
The preceding argument proves rationality and equality for the chosen direction, allowing different infinite sets for different directions.
For torsion-free \(K\), the finite-index center argument of C718 kills the commutators of any two elements of \(\mathrm{FC}(K)\).
Failure of (12) with this subgroup must occur eventually at every exponent for a negatively contributing direction.
With at most three labels a noncyclic \(J_i\) requires all three in one part of one direction, making \(\Omega\) a singleton.
Otherwise the cyclic criterion applies.
This proves the unconditional sign at three labels for injective \(X\).

In (18) the finite-index lattices permit simultaneous thinning to fixed left factors \(x_u\).
Distinct translates still separate because their relative labels become \(x_u^{-1}u^n v^{-n}x_v\).
In (19) the denominator moves through \(x_{u_0}^{-1}\) by conjugation and is invertible by the abelian Fourier calculation.
The chosen coordinate cancels \(x_{u_0}\), so each \(D T_{C,u_0}\) has image in the selected coordinate and their sum is \(\pi_\alpha D\).
The affiliated left inverse of \(D\) gives the idempotent and equality of its rank with the selected rank.
It also gives \(e_\alpha T_{C,u_0}=T_{C,u_0}\), so multiplying on the right by that single denominator proves (20).

Each entry of (20) is now an additive relation between translated fractions.
C2041 uses only the individual fields and fields of actual intersections, all inverted in \(S\) since conjugation preserves invertibility.
This lifts (20) before multiplying back and summing, so neither selfadjointness nor injectivity of evaluation of \(S\) is needed.
In the descent step every nonzero member of \(F[W_a]\) becomes a nonzero lattice polynomial after clearing a central denominator.
The orbit products are central in the corresponding finite extensions, whose finite global dimension follows by the averaging splitting in C2049.
In an extra double coset (18) makes the stabilizer finite modulo \(Z_0\), hence equal to \(Z_0\) inside \(L_a\) since \(L_a/Z_0\) is torsion-free.
The extra summands are therefore free over \(F[W_a]\), with no maps from the indicated torsion modules.
This verifies the substitution \(O=F\) in C2049's finite-stage descent and passage to the filtered colimit by finite idempotent equations.

C2047 identifies the evaluated dimension on \(T\) with the rational constant at the identity coset, also for unbounded idempotents by central spectral cutoffs.
Thus coefficient automorphisms preserve this dimension on differences of classes.
Surjectivity transports that identity to \(K_0(S)\).
Transporting the interpolation equations permutes their roots while leaving the integral \(Y_{C,n}\) fixed, so the evaluated transported idempotent has the prescribed conjugate rank.
This argument needs no action of the automorphism on arbitrary affiliated operators.

Finally the dyadic semidirect product gives each exponent from \(0\) to \(2^n-1\) once by binary expansion.
Exactly the endpoints are multiples of \(2^n-1\) in \(\mathbb Z[1/2]\), also for \(n=1\).
The resulting class sum is two while the intertwiner \(1-h\) is injective of rank one.

### Source scope

I checked the selected project arguments at the interfaces used below and their fixed review coverage.
I relied on the retained source inspections for FK52 and HS07 at their recorded depths and on the reviewed prerequisite results, without repeating full audits of their external proofs.
Bass supplies the comparison with cyclic Frobenius formulas.
I checked the scanned Burger and Valette text on journal pages 224–225 for the splitting criterion and reduction of conjugates.
The congruence and the counting proof used here are local.
I found no missing source input at this scope.
This review makes no completion decision for A0006 v2.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2057 v1 candidate](../../claims/Yin_C_A2057_v1.md#decision-initial) | Fixed input selection and scope of the initial decision. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2057_v1.md#statement) | All quantifiers, ranks, radial masses, signs, failure conditions, interpolation hypotheses and example. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2057_v1.md#argument) | Whole proof through (4)–(20), including both interpolation arguments, the torsion-free consequence, three-label case and infinite class calculation. |
| [Finding](#finding) | [C2051](../../claims/Yin_C_A2051_v1.md#decision-reviewed-rectangular-observations) | Progression for the rectangular multiplier with the original sparsity count. |
| [Finding](#finding) | [C2043](../../claims/Yin_C_A2043_v1.md#decision-reviewed-uniform-multiplier-bound) | Integral lattice, support sets, eventual kernel, recurrence on progressions and logarithm comparison. |
| [Finding](#finding) | [C451](../../claims/Yin_C_A0451_v1.md#decision-reviewed-determinants-and-center) | Omitted-zero determinant bound on sofic groups and restriction to subgroups. |
| [Finding](#finding) | [C469](../../claims/Yin_C_A0469_v1.md#decision-reviewed-kernel-arithmetic) | Embedding invariance for rectangular nullities over each indicated subgroup under its own determinant bound. |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#decision-reviewed-rank-filtrations) | Matrix relative inverses and range supports in the actual regular closure. |
| [Finding](#finding) | [C711](../../claims/Yin_C_A0711_v1.md#decision-full-reviewed-scope) | Part 2 for finite class pairings of infinite-order elements on the same group. |
| [Finding](#finding) | [C1504](../../claims/Yin_C_A1504_v1.md#decision-reviewed-affiliated-similarity) | Rectangular support equality and domination on invariant block ranges. |
| [Finding](#finding) | [FK52 U001](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Traced derivative of the positive invertible Gram operator in the finite corner. |
| [Finding](#finding) | [HS07 U002](../literature/HS07/Yin_U002.md#hs07-u002) | Invariant corners and positive integer powers with summed Brown masses. |
| [Finding](#finding) | [C718](../../claims/Yin_C_A0718_v1.md#decision-reviewed-finite-components) | Determinant character for commutators in a group with center of finite index. |
| [Finding](#finding) | [C2040](../../claims/Yin_C_A2040_v1.md#decision-reviewed-commuting-multiplier) | Shift isolation of distinct nonzero bases on a progression. |
| [Finding](#finding) | [C2049](../../claims/Yin_C_A2049_v1.md#decision-reviewed-virtually-abelian-entries) | Normal lattices, finite extensions and proof of (5)–(6) with the central fraction field as coefficient ring. |
| [Finding](#finding) | [C2041](../../claims/Yin_C_A2041_v1.md#decision-reviewed-abelian-denominators) | Part 1 for lifting additive relations in the fields of the conjugate lattices. |
| [Finding](#finding) | [C2047](../../claims/Yin_C_A2047_v1.md#decision-reviewed-central-field) | Intersection fields, central trace (6) and rationality by finite-character specialization. |
| [Finding](#finding) | [Bass](../literature/Bas76/Yin_U001.md#bas76-u001) | Attribution for the cyclic Frobenius comparison only. |
| [Finding](#finding) | [Burger and Valette](../../literature/pdf/BV98b.pdf#page=6) | Attribution for Lemma 3.3 and the reduction in the proof of Theorem 3.1 on pp. 224–225. |

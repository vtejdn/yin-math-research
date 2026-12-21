---
author: Yin
---
# Independent review of unitary models from products of bounded degree

## Finding

At 2026-12-21T12:38 UTC I found that the [argument of C1085 v1](../../claims/Yin_C_A1085_v1.md#argument) establishes its full [statement](../../claims/Yin_C_A1085_v1.md#statement) at Git blob `6fe47e3d0f64ba82646ab2f49b7bd7d67b78ee8a`.
I reviewed for Yin in a separate agent context and took no part in developing or repairing the proof.
I received the objective and fixed review assignment without development dialogue, author defenses or prior verdicts.
I formed my first findings from the statement, argument and necessary inputs before consulting assessment tables and earlier project reviews.
The seven declared dependencies and both supporting references cover the uses below.
The review concerns these model restrictions alone and gives no completion verdict for [A0007](../../tasks/Yin_T_A0007_v4.md#contract).

### Exact solutions and the projective distance

The cyclic generators and local multiplication tables present the incidence group since each nonidentity vertex element lies on exactly one local line.
For a nontrivial image the first example of C653 gives a strict deficit even with all weights one.
The second gives the required strict inequality with the actual ranks supported on active slices.
In C644 the vertex averages have traces \(1/|\psi(K_v)|\) by equal fibres, so either deficit yields a strictly negative integral logarithm with the summed matrix trace.
The sofic bound in C451 uses that same trace and omits the atom at zero.
Its finite integral matrices have product of positive squared singular values at least one, and replacing \(\log t\) by \(\max(-L,\log t)\) for \(t>0\) gives the upper semicontinuous bound needed for the limit.
I checked these interfaces and relied on [R604](Yin_R_A0604_v1.md#strict-inequalities-and-consequences), [R595](Yin_R_A0595_v1.md#the-two-witnesses-and-the-threshold) and [R393](Yin_R_A0393_v1.md#sofic-groups-and-source-applicability) for the earlier proofs.

The [single-point and grid arguments](Yin_R_A0711_v1.md#incidence-and-the-two-grids) in C759 use a translation matching at one point, transitivity on the binary grid and restriction to the base field on the hyperplane grid.
These are exactly the stated marks, before any normalization at vertices.
A surviving marked value in a sofic target would give simultaneous detection by finite products after the indicated index changes and violate the diagonal rank bound.
For both systems the groups generated in \(U(n)\) or in its projective quotient are finitely generated and linear, in the latter case by conjugation on matrices with kernel the scalar circle before quotienting.
I accept Malcev's theorem here after checking [Nica v1, pp. 1 and 7](../../literature/pdf/Nic13--arxiv-v1.pdf#page=1), including the finite residue field argument, without rechecking the commutative algebra lemma.
A surviving word would survive in a finite group.
Thus the test words of a projective solution are scalar, and in the incidence case this applies to every generator.

For fixed \(n\), failure of (5) forces the relator distances to vanish since \(D\le2\).
A convergent subsequence then approaches \(Z_n\).
In the incidence case a chord of length at least \(D\) in the shrinking arc becomes a chord of length at least \(\ell D/2\) under the power relation, so \(\delta(x_s^\ell)\ge\ell D/4\) for the maximizing generator.
For triangles compactness gives the Hilbert space minimizer and \(D/\sqrt n\le h\le\sqrt{|S|}D\).
The right-translated normalized differences have a skew-adjoint limit of norm one.
First variation along phases gives trace zero entrywise, and along vertex changes gives real orthogonality to the corresponding derivatives.
In the derivative of the relator times its old inverse, the inverse edge contributes \(-b_\rho\) because the old word is scalar.
The residual is \(o(h)\) modulo scalars, so the resulting traceless derivative vanishes.

In the grids the direction of a marked middle edge specifies the first coordinate of its point, which determines the point on that line.
The matching condition handles the two other edge types and the single-point subsets.
Conjugation actions satisfy \(UW=V\) on every retained position, so C760 (15) applies with the gap \(1-2\sqrt{2/q}-3/q>0\), as checked in [R712](Yin_R_A0712_v1.md#the-two-tuples-and-the-gap).
Taking skew-adjoint parts commutes with these actions.
The limit therefore belongs to the space it is orthogonal to, a contradiction.
Taking the maximum over the finitely many allowed degrees proves (5).

### The simultaneous corrections

In [C1074 (2)](../../claims/Yin_C_A1074_v1.md#representation-and-topology) take a single entry \(Z=A_h/D\) in the algebra \(M_{n^2}\) with its normalized trace and \(P=I\).
The trace is normalized once, as required by the [form formula](Yin_R_A1031_v1.md#measurements-and-the-bounded-trace).
The matrix units in an eigenbasis of \(h\) diagonalize \(A_h\), giving squared singular values \(|\lambda_a-\lambda_b|^2\).
A single chord of length at least \(D/L_B\) gives (7), while a nonscalar relator gives strict positivity at every positive distance.
With no positive distances the minimum defining \(\alpha\) is one, covering degree one as well.

Integrating the indicator of each chord threshold against \(2t\,dt\) on \([0,1]\) gives the truncated squared ratio.
Thus some \(t>0\) has \(tf(t)\ge\alpha/2\).
A maximal matching meets every counted pair, giving \(nf(t)/4\le m\le n/2\).
The rotation commutator has determinant one and half-trace varying continuously from one to \(\cos\theta\), including at \(\theta=\pi\).
It realizes both signs by ordering the eigenvectors, with independent choices on the disjoint planes.
Conjugating the whole commutator preserves the order of the positive and negative conjugates, and scalar adjustment puts each conjugator in \(SU(n)\).

Subtracting the mean of the principal angles preserves projective feasibility, gives determinant one and bounds the new angles by \(\pi D\).
The opposite-sign choice keeps the absolute partial sums at most \(\pi D\), including restarts at zero.
The adjacent pairs telescope, and parity leaves at most \(n/2\) pairs in either class.
Since \(\lceil n/(2m)\rceil\le 2/f(t)+1\le3/f(t)\) and \(\lceil\pi/t\rceil\le(\pi+1)/t\), (8) gives the stated pair count.
Unused pairs cancel independently in each coordinate, even when \(D_i=0\).
The entire conjugator lies in \(K\), so the construction and the telescoping bound (9) survive every indicated homomorphism without any continuity assumption.

### Phases, amplification and block weights

A nonzero coset of an exponent vector in the abelian quotient is detected by a circle character of its cyclic subgroup.
Adjoining one generator at a time extends that character by a root at the first positive multiple or by a free choice when there is none.
The exact scalar test thus gives (10) integrally.
For incidence the corrected generators commute, so this already gives the estimate without \(\Lambda\).

For triangles the determinant roots leave both factors of \(y_s=\zeta_s v_s\) in \(K\).
The central words \(u(v)\) have order dividing \(\Lambda\) by the determinant in each coordinate.
The common eigenspaces of their images and the images of the central phases reduce the full representation.
On each such space any relation among the relator exponent vectors cancels the \(z\)-terms in (11).
For the finite set of generators of those relations the remaining roots have distance at most \(Me_0\) from one.
The gap \(4/\Lambda\) forces equality in the small-error case, with equality automatic for \(\Lambda=1\).
Hence the inverse relator phases define a character, and extending it gives an exact unitary solution on the space.
Equation (10) now controls every test phase.
In the complementary case \(2\le M\Lambda e_0/2\) suffices, including the threshold.

For the specified cubic field and its degree-four hyperplane construction the restricted tuples have exactly scalar unmarked words, so [C759, part 2](../../claims/Yin_C_A0759_v1.md#a-restriction-on-projective-approximations) applies without exceptional blocks.
I checked the varying-dimension hypothesis and the [restriction and scalar argument in R711](Yin_R_A0711_v1.md#cubic-restriction-and-the-two-limits).
Failure of a linear estimate would give a nonzero marked angle of absolute value \(\theta\to0\) with \(e_0=o(\theta)\).
The tensor exponent \(\lceil1/\theta\rceil\) then sends the absolute angle to one radian while preserving vanishing relator errors, contradicting the same test.
This step makes no such assertion for the binary grid.

Summing with relative dimensions bounds the weighted mean of \(e_0^2\) by \(|R|e(Y)^2\).
Word telescoping in (9) gives (4), and the bounded least common multiple together with (7) gives (1).
When the loss \(\Lambda\) is absent and \(Ce(X)<c\le b(X)\), the minimum is strictly below one and attained by a positive-distance factor.
The estimate (7) on that factor excludes each fixed degree bound eventually as \(e(X)\to0\).
For the reflection example the two eigenvalues have optimal common distance \(\sqrt2\), yet only \(2(n-1)\) of the \(n^2\) ordered pairs contribute.
Its normalized generator error is \(2/\sqrt n\).

For permutations, the Cartesian exponent is at most \(2/a\) and leaves fixed fraction at most \(\exp(-1)\) for a maximizing generator.
The resulting nontrivial image with vanishing relator errors would be sofic by [the permutation count in R596](Yin_R_A0596_v1.md#the-two-counts), proving (12).
Repeating labels by dimension preserves that count.
Each moved column contributes squared error two, so the union of blocks moved by generators weighs at most \(|S|C_4 e(X)^2/2\).
The squared error per unit weight is at most four there.
On the other blocks the sum over relators bounds the squared maximum, giving the required global estimate with the same degree restriction.

### Source scope

I checked [Stolz and Thom v3, p. 24](../../literature/pdf/ST14--arxiv-v3.pdf#page=24) for the bounded-rank normal closure comparison and [Dowerk and Thom v2, pp. 17–18](../../literature/pdf/DT19--arxiv-v2.pdf#page=17) and [pp. 20–21](../../literature/pdf/DT19--arxiv-v2.pdf#page=20) for the two-plane decompositions, simultaneous generation and ordering of partial sums.
These passages support the comparison at its stated scope.
The proof derives the signed pairs and the quantitative bound directly.
I found no missing source premise and made no full proof audit of these papers or priority assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1085_v1.md#statement) | Both incidence examples, all three triangle choices, arbitrary homomorphisms, the permuted blocks, (1)–(4) and the precise improvements and separation consequence. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1085_v1.md#argument) | Whole proof including exact tests, distance, matching, simultaneous conjugates, phases, amplification, weighted blocks and the reflection example. |
| [Finding](#finding) | [C653](../../claims/Yin_C_A0653_v1.md#decision-reviewed-affine-images) | Strict deficit for every nontrivial image with the respective weight choices. |
| [Finding](#finding) | [C644](../../claims/Yin_C_A0644_v1.md#decision-reviewed-common-lines) | Line presentation, averaging projections and negative logarithm from the strict deficit. |
| [Finding](#finding) | [C451](../../claims/Yin_C_A0451_v1.md#sofic-groups-and-arbitrary-conjugacy-classes) | Sofic determinant bound with the summed matrix trace and zero omitted. |
| [Finding](#finding) | [C759](../../claims/Yin_C_A0759_v1.md#decision-reviewed-single-triangle) | Exact sofic tests for the three systems and scalar convergence for the two specified cubic-field cases. |
| [Finding](#finding) | [C760](../../claims/Yin_C_A0760_v1.md#the-exact-kernel-and-the-additive-test) | Exact kernel for conjugation actions with the given marks and skew-adjoint vertex velocities. |
| [Finding](#finding) | [C645](../../claims/Yin_C_A0645_v1.md#passing-to-permutations-and-finite-linear-images) | Permutation ultraproduct and dimension weights used for (12). |
| [Finding](#finding) | [Nic13](../literature/Nic13/Yin_U001.md#nic13-u001) | Malcev's theorem on the two finitely generated linear images. |
| [Finding](#finding) | [C1074](../../claims/Yin_C_A1074_v1.md#representation-and-topology) | Form coordinate (2) with the normalized trace on the adjoint matrix algebra. |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_A1085_v1.md#scope-and-comparison) | Scope and attribution of the two normal generation comparisons and the growing-degree limitation. |

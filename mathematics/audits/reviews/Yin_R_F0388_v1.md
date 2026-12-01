---
author: Yin
---

# Free Bernoulli observables and Bell operator norms

An agent outside the development of the four arguments independently checked the indicated v1 statements, proofs, and examples for Yin on 2026-12-01T21:23 UTC.
The reviewer worked from the fixed mathematical texts, their indicated dependencies, and the cited source passages, without the development dialogue, exploration notes, author explanations or previous findings.
The checks of Collins's projection law and of the tilted CHSH value concern the published statements and their applicability here.
The original proofs of those external results and questions of priority are outside these findings.

## Three settings on each side

The three-by-three functional has the stated strict ordering at \(\varepsilon=1/32\).
For a deterministic sign vector the diagonal term of each coordinate of \(Ca\) dominates the other two, so Bob's maximizing signs equal Alice's.
The smallest possible squared sign sum is one, giving the classical value \(3+2\varepsilon\).
The largest singular value of \(C\) is \(1+\varepsilon\), which bounds the absolute quantum expectation by \(3(1+\varepsilon)\) on the two triples of unit vectors.
The real Pauli observables at angles \(2\pi/3\) have zero trace and give the required off-diagonal correlations \(-1/2\) on the maximally entangled vector.

Distinct reduced words are orthonormal in the faithful tracial representation.
The diagonal action on each orbit in \(G\times G\) is regular, so the diagonal sum has the norm of adjacency on the three-regular tree.
For the operator summing over children, its adjoint replicates a parent's value at each child, giving \(TT^*=2I\).
The \(k\)-th sphere has \(3\cdot2^{k-1}\) vertices for \(k\ge1\), so each inner pair of successive levels contributes \(3\sqrt2\) to the adjacency quadratic form of the stated test function, while each nonzero level contributes \(3/2\) to its squared norm.
The limit of the quotient attains the upper bound \(2\sqrt2\) in norm.
The six additional terms contribute at most \(6\varepsilon\), and \(2\sqrt2<23/8\) gives the first strict inequality.
The exact tree norm concerns the diagonal operator.
The bound suffices for the perturbed functional.
The Markov normalization divides adjacency by the degree, as in [Abért, Glasner and Virág, introduction](https://arxiv.org/pdf/1111.2080#page=1).
The earlier unperturbed Bell comparison appears in [Yin et al., Section VI](https://arxiv.org/pdf/1512.00223#page=7).

## Biased free pairs

The upper spectral edge and the norm agree with \(2\sqrt{1+h_A h_B}\) whenever each of the four tracial parameters lies in \((0,1)\).
For ordered traces at most \(1/2\), Collins gives the spectral edges \(p+q-2pq\pm2\sqrt{pq(1-p)(1-q)}\), a strictly positive interior density, and atoms supported at zero or one.
These edges agree with \(t_\pm\).
The positive generic angle spectra for \((P,Q)\) and \((Q,P)\) agree by polar decomposition of \(QP\).
Complementing either projection reflects the generic interval about \(1/2\), as is also seen by substituting \(1-p\) or \(1-q\) in the endpoints.
Freeness survives these changes, giving the claimed support at every interior parameter. [Collins, Section 3.2, p. 7](https://arxiv.org/pdf/math/0406560#page=7).

If \(X\) is the upper right block of \(Q\), then \(XX^*=T(I-T)\), and polar identification makes the compression on the second component equal to \(I-T\).
Thus \(J=i[2P-I,2Q-I]\) has eigenvalues \(\pm4\sqrt{t(1-t)}\) in the two-dimensional fiber, while it vanishes on each intersection.
Faithfulness identifies the closed spectral support, so either sign of the extremum can be approximated.
Expansion gives \(S^2=4I+J_A\otimes J_B\), with the positive product endpoint realized spectrally by tensoring approximate eigenvectors.
On the generic product the first site's Pauli \(Y\) changes the sign of \(S\), and every other summand has norm at most two.
This verifies the positive edge as well as the absolute norm.
A scalar local projection forces \(S^2=4I\), giving the separate boundary norm.

The distance from \(1/2\) to the interval midpoint is \(|uv|/2\) for \(u=2p-1,\ v=2q-1\).
Comparison with the half-length gives \(u^2+v^2\le1\), including equality.
For equal plus probabilities \(1/4\) the sum of squares is \(1/2\), and for \(1/10\) it is \(32/25\).
In dimension ten each observable in the padded qubit construction has one positive eigenvalue, and the optimal qubit vector still gives \(2\sqrt2\).
The free tracial law and the optimizing state have distinct roles throughout.

## Two settings and matrix coefficients

The bit-flip dilation proves the norm and both selfadjoint spectral-edge formulas for every finite number of sites and every matrix coefficient size.
The isometry preserves norms because all \(2^d\) components are unitary translates with the same factor \(2^{-d/2}\).
Flipping bit \(j\) introduces \(R_j\), and moving \(T_j\) past that bit's \(R_j\) inverts \(T_j\).
The range reduces all generators, also after amplification by \(I_m\).
The joint spectral theorem gives precisely the two claimed matrices in each coordinate, including at \(z=\pm1\).
This gives the bounds for arbitrary commuting sites.
Each torus fiber is a tensor-product model, and continuity on the compact torus gives attainment in the finite fibers.

In the circle model, alternating odd words have zero diagonal and alternating even words of positive length have nonconstant conjugate Fourier monomials on the diagonal.
The integrals prove centered freeness, and the product Haar measure has full support.
A faithful trace recovers the norm of any polynomial \(Q\) from the moments of \(Q^*Q\), also with the normalized matrix trace on the coefficient factor.
Spectral edges follow by scalar shifts of a selfadjoint polynomial.
Thus the fixed faithful model gives every extremal value, with vector expectations approaching its edges.

For full correlations, multiplication by the product of the zero-settings gives a diagonal polynomial in the coordinate phases.
The all-zero bit realizes the whole torus, and simultaneous negation at one site also realizes the positive optimum.
The CHSH phase sum has maximum \(2\sqrt2\), consistent with [Werner and Wolf, (23)](https://arxiv.org/pdf/quant-ph/0102024#page=7) and [Yin et al., Theorem 2](https://arxiv.org/pdf/1512.00223#page=4).
The tilted expression has exactly the signs, normalization and range \(0\le\alpha<2\) of the optimum \(\sqrt{8+2\alpha^2}\) and classical value \(2+\alpha\) in [Bamps and Pironio, Section II.A](https://arxiv.org/pdf/1504.06960#page=2).

For finite support inside an amenable subgroup \(H\), the coefficients of almost invariant unit vectors for \(\lambda_H\) tend to one simultaneously on the support.
This yields norm convergence of the compressed finite sums, including matrix coefficients.
Multiplication at coordinate \(h\) by \(\pi(h)^{-1}\) conjugates \(\lambda_H\otimes\pi\) to \(\lambda_H\otimes I\), and restriction of \(\lambda_G\) to \(H\) gives a regular copy on each right coset.
Compressions preserve the selfadjoint order bounds, and the product regular model attains them as spectral edges.
This establishes the stated extension under the amenable-support hypothesis.

## Saturation for two by many settings

Both norm formulas and the equivalence with a common maximizing angle having at most two positive weights hold, including zero coefficients and \(m=1\).
The real Gram angle of Alice's two unit vectors gives the upper bound \(\sum_jw_j(\theta)\) on every absolute expectation.
Choosing Bob's planar directions along the nonzero column combinations attains that sum on the real Pauli qubit pair for each angle.

For the free norm, orthogonality of reduced words gives the regular representations.
With \(r=ab\), left multiplication by \(b\) sends \(r^n\) to \(ar^{n+1}\) and \(ar^n\) to \(r^{n-1}\).
These shifts give the indicated Fourier matrices.
Each nonzero fiber coefficient divided by its weight squares to the identity.
The diagonal unitary on the \(h\)-th coordinate conjugates the shift by \(g_j\) to the shift multiplied by \(\pi_z(g_j)\), since \(\pi_z(g_j h)\pi_z(h)^*=\pi_z(g_j)\).
This proves the fiber norm formula even at zero weights, which can be assigned any symmetry.
Continuity and full Haar support permit the ordinary maximum.

For support size two the regular dihedral fiber at \(1\) gives the sum of the two weights, with the ambient representation decomposing into regular subgroup copies.
For three or more positive weights one can subtract their common positive minimum \(\delta\) from any three selected weights.
The norm bound on those three generators gives a strict deficit of at least \((3-2\sqrt2)\delta\).
Compactness supplies a free maximizer, so pointwise strictness at every quantum maximizer suffices for strict inequality of the two optima.
After optimizing Bob's signs, the two relative choices for Alice's deterministic signs give exactly the two endpoint sums.
A strict quantum advantage forces every maximizing angle into the interior, where a vanishing weight is equivalent to a zero column.
For the three-column example the endpoint value is \(3\), and the unique maximum at \(\pi/2\) gives \(1+2\sqrt2\) with all three weights positive.
This verifies strict loss for the fixed free model in that example.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Three settings on each side](#three-settings-on-each-side) | independently reviewed |
| [Biased free pairs](#biased-free-pairs) | independently reviewed |
| [Two settings and matrix coefficients](#two-settings-and-matrix-coefficients) | independently reviewed |
| [Saturation for two by many settings](#saturation-for-two-by-many-settings) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Three settings on each side](#three-settings-on-each-side) | [Statement](../../claims/Yin_C_F0384_v1.md#statement) | Free upper bound and two strict inequalities. |
| [Three settings on each side](#three-settings-on-each-side) | [Classical and quantum values](../../claims/Yin_C_F0384_v1.md#classical-and-quantum-values) | Sign optimization, exact quantum bound and attaining balanced qubits. |
| [Three settings on each side](#three-settings-on-each-side) | [The free norm](../../claims/Yin_C_F0384_v1.md#the-free-norm) | Regular realization, diagonal subgroup, both tree estimates and perturbation. |
| [Three settings on each side](#three-settings-on-each-side) | [Source and scope](../../claims/Yin_C_F0384_v1.md#source-and-scope) | Unperturbed comparison and tree normalization. |
| [Biased free pairs](#biased-free-pairs) | [Statement](../../claims/Yin_C_F0381_v1.md#statement) | All interior traces, disk equivalence and scalar boundary norm. |
| [Biased free pairs](#biased-free-pairs) | [Argument](../../claims/Yin_C_F0381_v1.md#argument) | Generic angle support, commutators, signed edge and disk calculation. |
| [Biased free pairs](#biased-free-pairs) | [Fixed marginals and free realizations](../../claims/Yin_C_F0381_v1.md#fixed-marginals-and-free-realizations) | Two bias examples and the padded nonfree realization. |
| [Two settings and matrix coefficients](#two-settings-and-matrix-coefficients) | [Statement](../../claims/Yin_C_F0382_v1.md#statement) | Commuting and tensor-product optima, qubit attainment and the fixed free model. |
| [Two settings and matrix coefficients](#two-settings-and-matrix-coefficients) | [Argument](../../claims/Yin_C_F0382_v1.md#argument) | Intertwining, fiber bounds, attainment and faithful free law. |
| [Two settings and matrix coefficients](#two-settings-and-matrix-coefficients) | [Bell correlations and a marginal term](../../claims/Yin_C_F0382_v1.md#bell-correlations-and-a-marginal-term) | Phase optimization, CHSH and the tilted corollary at its external input. |
| [Two settings and matrix coefficients](#two-settings-and-matrix-coefficients) | [More settings and amenable word support](../../claims/Yin_C_F0382_v1.md#more-settings-and-amenable-word-support) | Følner compressions, absorption and regular-model norm and edges. |
| [Saturation for two by many settings](#saturation-for-two-by-many-settings) | [Statement](../../claims/Yin_C_F0383_v1.md#statement) | Both norm formulas, support criterion and strict-violation specialization. |
| [Saturation for two by many settings](#saturation-for-two-by-many-settings) | [Unrestricted quantum value](../../claims/Yin_C_F0383_v1.md#unrestricted-quantum-value) | Angle bound, qubit realization and zero weights. |
| [Saturation for two by many settings](#saturation-for-two-by-many-settings) | [Free model](../../claims/Yin_C_F0383_v1.md#free-model) | Regular representations, Fourier fibers and unitary absorption. |
| [Saturation for two by many settings](#saturation-for-two-by-many-settings) | [Equality criterion](../../claims/Yin_C_F0383_v1.md#equality-criterion) | Small and large supports, simultaneous optimization and the column test. |
| [Saturation for two by many settings](#saturation-for-two-by-many-settings) | [Three distinct settings on Bob's side](../../claims/Yin_C_F0383_v1.md#three-distinct-settings-on-bobs-side) | Classical value, unique quantum optimizer and strict free deficit. |
| [Biased free pairs](#biased-free-pairs) | [CHSH square expansion](../../ledger/Yin_L_F0073_v1.md#bell-observables) | Algebraic commutator identity used in the biased calculation. |
| [Saturation for two by many settings](#saturation-for-two-by-many-settings) | [Three-generator bound](../../claims/Yin_C_F0384_v1.md#the-free-norm) | The adjacency upper bound for three active weights. |

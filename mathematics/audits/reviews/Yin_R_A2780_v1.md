---
author: Yin
---

# Uniform spectral bounds for the clock and its auxiliary equations

## Finding

At 2026-12-31T18:54 UTC an isolated agent independent of proof development checked the entire statement and argument of C2793 v1.
The initial inputs were the mathematical text of C2793 v1, the clock passage of C2619 v1 and the A0006 v2 contract identified below.
The reviewer saw no prior assessments of C2793, development discussion or author defenses.
The argument establishes (1)–(3), including the sharpness assertion for \(H\), under the stated hypotheses.

Conjugation by a power of \(V\) rotates both diagonal projections because its phases cancel on diagonal entries, and it fixes \(L\).
Placing columns first at ties makes the cut from a row to the next column possible between sites, even when both sets consist of the same single site.
The block from column run \(j\) to row run \(i\) is constant with value one if \(j\le i\) and \(w\) otherwise.
Normalized indicators therefore give (4), and the orthogonal complement of the column indicators inside \(q\) contributes only the eigenvalue one to \(H\).
Empty sets give no kernel, and a single pair of runs gives one kernel dimension exactly when both counts equal one.

For \(l\ge2\) the diagonal gauge with entries \(e^{ij\theta/l}\), \(0\le j<l\), conjugates the shift to \(e^{i\theta/l}V_l(1)\) and commutes with the weights.
The derivative bound for the transformed norm follows from \(|f'|\le\sqrt{f(4-f)}\) away from the endpoints.
Nonconstant sinusoids meet those endpoints only at isolated points, so subdivision preserves the bound there.
Minimax over fixed subspaces preserves the constant \(1/l\) even at singular value crossings.
Writing \(\phi=2\arcsin(s_i/2)\), the cosine estimate gives \(|\theta-\phi|\le\pi\sqrt t\) on the upper semicircle in the event of the proof.
The lower increment bound \(1-1/l\) for \(\theta-\phi\) gives length at most \(4\pi\sqrt t\) and at most one exact zero there.
Conjugation and the factor \(l/m\le1\) yield uniformity after conditioning on the marks.
For \(m=3\) and \(p=q=I\) the displayed branch gives an eigenvalue of \(H\) comparable to \((\theta-\pi)^2\) on a punctured neighborhood of \(\pi\), so \(b_H(t)\) is at least a constant times \(\sqrt t\) for small \(t\).

The \(1-q\) component of \(D(u+v)\) is \(-v\), proving the kernel identity and bounding \(v\).
On the retained \(q\) space the inverse composed with \(B_0^*\) has norm at most \(\sqrt{1+\delta}/\delta\).
The normalized trace of every nonzero power of \(V\) vanishes after averaging the wrap, so the cutoff on \(|L|\) costs \(O(1/R_0)\) even after intersection with \(1-q\).
The resulting lower bound \(2t\) excludes the closed interval through \(t\), and the discarded \(q\) mass includes \(\kappa\) exactly once.
The threshold law gives \(m^2\) possible pairs of unique marks with conditional probability \(x^2(1-x)^{2m-2}\) each, yielding (2) after division by \(m\) and integration.
The joint tracial law determines the spectral distributions, with the complementary zero space \(1-q\) excluded when computing the kernel of \(H\).

For (6), on the bounded cutoff of \(Q_1^{-1}\) both imposed constraints are kernels of bounded maps into the respective large spectral spaces.
Polar decomposition bounds their codimensions by the two strict tails.
For each retained \(\xi\), the vector \(\eta=Q_1^{-1}\xi\) satisfies \(\|\xi\|\le h\|\eta\|\) and belongs to the domain of the ordinary product with \(\|P_1 B Q_1\eta\|\le h^2t\|\eta\|\).
This closed image has the retained dimension and intersects the strict upper spectral space of the closed product trivially.
The preliminary cutoff loss tends to zero by normality.
The same dimension argument justifies the sum and product tails.

Finiteness makes the polar isometry of square injective \(K\) unitary, so \(d_{K^{-1}}(h)=\mathrm t\mathbf1_{(0,1/h)}(|K|)\).
The affiliated shears give the claimed diagonal blocks, and the bounded row operation controls the first block on its entire low spectral space.
At \(h=t^{-1/3}\) the clock contributes \(n\kappa+O(t^{1/9})\), while the pivot and shear tails contribute \(O(t^{\beta/3})\).
Omitting the pivot also gives the stated bound.
Fixed bounded shears for \(Y\) leave the identity block above the cutoff for small \(t\) and replace \(t\) by a constant times \(\sqrt t\) for \(B\).
The total dimension covers larger \(t\).
For a triangular pivot of order \(k\), each inverse entry uses at most \(k\) diagonal inverses per product with tails \(O(1/h)\) for fixed scalar multiples.
The product and sum bounds give \(O(h^{-1/k})\), and \(a_K(t)\le d_{K^{-1}}(1/(2t))\) includes any atom at \(t\).

The review covers the clock estimates and the conditional system bounds only.
It does not verify a particular integral substitution or resolve the determinant questions in A0006 v2.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2793_v1.md#statement) | All hypotheses, trace conventions, uniform bounds, sharpness and triangular pivot cases. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2793_v1.md#argument) | Entire proof from cyclic compression through affiliated elimination and spectral endpoints. |
| [Finding](#finding) | [Clock construction](../../claims/Yin_C_A2619_v1.md#reading-the-position-by-two-finite-sums) | Identification of the clock, independent wrap and conditional threshold law used in (2). |
| [Finding](#finding) | [Contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace convention and limits of the claim relative to the determinant questions only. |

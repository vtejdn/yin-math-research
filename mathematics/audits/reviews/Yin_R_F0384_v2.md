---
author: Yin
---

# Review of marked absolutely continuous diagonal coordinates

<a id="marked-components-whole-proof"></a>
## Independent whole-proof finding

At 2026-12-01T20:05 UTC a separately assigned agent acting for Yin checked the [fixed second version](../../claims/Yin_C_F0378_v2.md#statement) and its necessary fixed mathematical inputs.
The reviewer did not participate in developing the marked-site, complementary-window or rectangular comparison and consulted no working draft, development discussion, author explanation or previous conclusion on the revision.
Both the all-size least-value failure bounds at finite free logarithm and the ordinary almost-sure logarithmic assertions hold in the stated pure-state scope.

Any nonzero absolutely continuous component contains a positive submeasure supported on a bounded interval with bounded density; its mass can be reduced to lie strictly between zero and one.
The product of the finitely many selected component probabilities is a fixed \(\alpha>0\), and the complement probability \(q\) is strictly positive.
The site markings are iid and independent of all strict upper entries.
Given the entire label array, distinct-site diagonal vectors remain independent, marked coordinates have their own bounded densities independent of the other actual draws, and the conditional second moments of every component or residual are bounded by a fixed constant.
The exceptional cardinalities outside \(n=qN+O(N^{2/3})\) have exponential tail on the \(N^{1/3}\) scale.

At finite free log, a factorization of \(A_0-E+\sum A_cx_c\) through fewer than \(m\) columns would force a positive-trace free kernel.
Thus this pencil is full, and common rescaling of its letters by \(\sqrt q>0\) preserves fullness by a free polynomial algebra automorphism.
The free small-value input gives finite log for the auxiliary full pencil as required by the finite-variance mean counting theorem.
After multiplying the \(J\)-minor with zero diagonal noise by \(\sqrt{qN/n}\), its strict upper part has exactly the desired native \(n\)-site law with coefficient \(\sqrt q\); its drift differs from \(A_0-E\) by \(O(N^{-1/3})\) on the size guard.
The actual active identities do not affect the native ordered upper law.
Choose \(0<\kappa<1/3\) smaller than the fixed lower-scale power in the mean-count theorem.
At \(r=N^{-\kappa}\), fixed multiples of \(r\) still lie in its applicable range for large \(N\).
The resulting expected count in the enlarged interval is \(O(Nr^\theta)=o(N/\log N)\).
Changing one independent strict-upper row and its reflection has rank at most \(2m\), giving interval count change at most \(4m\).
The bounded-differences tail is exponentially small at deviation \(hN/(2\log N)\).
Conditional diagonal blocks of norm exceeding \(r\) have per-site probability \(O(1/(Nr^2))\), are independent across sites, and the factorial estimate makes counts greater than \(hN/(4m\log N)\) negligible to every polynomial order.
The small diagonal remainder enlarges the interval by at most \(r\); the rank of the exceptional diagonal blocks times two bounds the additional count.
Thus the actual \(J,J\)-measurable spectral range \(V\) has dimension \(\le hN/\log N\) with the claimed tail and arbitrarily small fixed \(h>0\).

For a fixed unit vector on \(J\), the actual block rows in \(I\times J\) use disjoint unordered edges, independent even after giving the labels and the entire \(J,J\) block.
The orientation gives either the original variable or its conjugate, with the same unit absolute variance.
The squared norm of the raw observation in each row has expectation \(\sum_{j,c}\|A_cx_j\|^2\), bounded below by the square of the pure-state constant and bounded above in fixed channel dimension.
To get a uniform fixed lower probability from second moments, truncate each whole raw variable at a fixed large cutoff, centering the truncated variable.
The independent omitted centered remainders give uniform \(L^2\) approximation of the row norm vector, by the finite list of marginal tail second moments and \(\sum_j\|x_j\|^2=1\).
At that fixed cutoff the replacement sum has bounded fourth moment uniformly in the vector, by the centered independent expansion in each fixed output coordinate.
On the original row event of norm \(>L\) its contribution to the tail second moment is therefore \(O_R(1/L)\) by Cauchy--Schwarz and the original second moment.
The approximation error can be taken arbitrarily small first.
This proves uniform integrability of the original row norm squares and hence a uniform positive probability that the row norm exceeds a fixed constant.
The independent row indicators then give failure \(e^{-cN}\) for the normalized rectangular observation of a fixed unit vector since \(|I|\asymp N\).

A fixed measurable orthonormal basis for the old range can be obtained from its projection by coordinate-order Gram--Schmidt with zero columns skipped; a sphere net in these coordinates uses only the old data.
For any prescribed \(D\) choose a constant \(M\) so that \(\Pr(\|H_N\|>N^M)=O_D(N^{-D})\) by the full unconditional Hilbert--Schmidt second moment \(O(N)\).
The fine net then costs \(\exp((2M+O(1))hN)\) and is absorbed by the rectangular row exponent for sufficiently small fixed \(h\).
The norm guard is charged after the conditional tests, giving the simultaneous observation on \(V\).
For a near eigenvector with \(\|w_I\|\le N^{-L}\), where \(L=2M+\kappa+2\) and \(|\lambda-E|\le N^{-L}\), the old spectral theorem gives
\(\|(1-P_V)w_J\|\le r^{-1}(N^{-L}+N^{M-L})=o(1)\).
Yet its observed component satisfies \(\|H_{IJ}P_Vw_J\|\le (N^M+|E|+1)N^{-L}+N^Mr^{-1}(N^{-L}+N^{M-L})=o(1)\).
Since \(\|P_V w_J\|\to1\), this contradicts the uniform lower bound, including the case of the zero old subspace.
The argument covers the whole eigenspace at any eligible repeated eigenvalue.

At a marked site containing squared mass at least \(N^{-2L-1}\), the pure-state condition detects some selected real diagonal component with absolute raw-coordinate eigenvalue velocity at least \(cN^{-2L-3/2}\).
Conditional on the labels and the other original variables that component has its bounded density.
Ordered Hermitian eigenvalues are Lipschitz in the coordinate.
For almost every coordinate value every member of an eigenvalue cluster is differentiable, and its right and left ordered slopes are the eigenvalues of the derivative compression in opposite order.
This forces the compression to be scalar on a repeated eigenspace at such a point.
Simultaneous differentiability across the finite selected list follows conditionally by null sets, so any unit vector there gives the true derivative.
For almost every level \(u\) the rank-\(\le m\) perturbation has at most \(m\) inverse coordinate values counted with eigen-index multiplicity: its polynomial determinant in that scalar has degree \(\le m\), is nonzero at the origin away from the finite unperturbed spectrum, and each root has multiplicity at least its kernel dimension.
The one-dimensional area formula thus bounds the measure of the derivative event by \(2m\eta/\gamma\) with the displayed velocity \(\gamma\).
This estimate is applied to each actual coordinate before imposing any good global norm, eigenvector choice or success of the complement test.
After summing \(O(N)\) eligible coordinates one obtains \(O_D(N^{-D})+C N^{2L+5/2}\eta\).
Taking the radius \(N^{-K_D}\) with \(K_D>2L+5/2+D\) supplies the indicated floor.
For \(D>1\) these marginal events are summable over all sizes; outside them the polynomially clipped finite-target logarithm is the ordinary one.
The existing original two-moment clipping theorem yields the full-sequence almost-sure limit under each coupling.
When the free logarithm is minus infinity the fixed-clip upper bound already forces extended convergence.
The statements concern each prescribed real energy and the original normalization \(1/(mN)\).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Marked continuous components](#marked-components-whole-proof) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Marked continuous components](#marked-components-whole-proof) | [Statement](../../claims/Yin_C_F0378_v2.md#statement) | Any positive continuous component on each detecting diagonal, arbitrary remaining two-moment laws, real or complex channel directions as appropriate, all-size ordinary result. |
| [Marked continuous components](#marked-components-whole-proof) | [Actual complementary window](../../claims/Yin_C_F0378_v2.md#argument) | Distribution conditional on all labels, native minor law, fullness under dilation, count tails and diagonal perturbations. |
| [Marked continuous components](#marked-components-whole-proof) | [Physical rectangle](../../claims/Yin_C_F0378_v2.md#rectangle) | Original independent rows, conjugate reflection, uniform second-moment spreading and past-measurable complex or real net. |
| [Marked continuous components](#marked-components-whole-proof) | [Marked mass](../../claims/Yin_C_F0378_v2.md#observation) | Uniform complementary spectral bound, both true block equations and the marked overlap exponent. |
| [Marked continuous components](#marked-components-whole-proof) | [Coordinate coarea](../../claims/Yin_C_F0378_v2.md#coarea) | Marked coordinate density, two-sided differentiability on repeated eigenspaces, rank and probability bound and all couplings. |
| [Marked continuous components](#marked-components-whole-proof) | [Original laws](../../tasks/Yin_T_F0013_v1.md#input-model) | Independence and centering within each size, real diagonals, allowed complex reflections and arbitrary coupling. |
| [Marked continuous components](#marked-components-whole-proof) | [Free mass of a full pencil](../../claims/Yin_C_F0352_v1.md#statement) | Auxiliary positive common dilation and finite free log. |
| [Marked continuous components](#marked-components-whole-proof) | [Finite-variance mean count](../../claims/Yin_C_F0186_v40.md#statement) | Auxiliary fixed pencil, polynomial height and normalized expected singular mass. |
| [Marked continuous components](#marked-components-whole-proof) | [Rank coarea](../../claims/Yin_C_F0378_v1.md#argument) | Witness-independent derivative event with rank multiplicities and measurable coordinate slicing. |
| [Marked continuous components](#marked-components-whole-proof) | [Ordinary transfer](../../claims/Yin_C_F0378_v1.md#ordinary) | All-size Borel--Cantelli and the finite or minus-infinite free logarithm. |

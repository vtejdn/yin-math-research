---
author: Yin
---

# Independent two-dimensional coordinates in projected tests and Schur restoration

<a id="statement"></a>
## The physical coordinate law

Let each original raw coordinate be an independent vector in \(\mathbb R^2\), from a fixed finite collection of centered laws with finite second moments and strictly positive definite covariance matrices.
Allow the reflected law \((a,b)\mapsto(a,-b)\) as another member of this collection.
For a complex upper entry \(\xi\) with \(\mathbb E|\xi|^2=1\), this hypothesis on \((\Re\xi,\Im\xi)\) is equivalent to \(|\mathbb E\xi^2|<1\).
The two components within a coordinate may be dependent or atomic.
The same hypotheses hold for a difference of two independent copies when such differences are used below.

The following conclusions hold uniformly for matrices fixed before the indicated column draw.

1. If a real linear input map has at least \(s\) singular values at least \(b>0\), its output on these independent blocks lies within radius \(cb\sqrt s\) of any specified target with probability at most \(Ce^{-c's}\).
Complex output is viewed as a real Euclidean space.
2. For a fixed number of nodes and fixed \(m\), let \(H_z(g)=(g^*K_{ij,z}g)_{1\le i,j\le m}\) on a fresh complex column \(g\) with these independent physical entries, and let \(c_z\det H_z(g)+b_z(g)\) be the statistic with \(c_z\ne0\) and a polynomial in the raw real coordinates of degree below \(2m\) as its lower term.
Use \(2m\) physical panels of asymptotically positive proportions with their true conditional product law.
Assume the fixed-history joint real kernel basis, bounded approximant and macroscopic singular-count margins on each pair of distinct panels, and node-supported invertible detectors with conjugate separation, as in the [joint-basis polarization](Yin_C_F0363_v4.md#polarization), using the real symmetric kernels specified below.
Then for \(d\) designated nodes its simultaneous fixed-radius bad-ratio probability, with threshold \(C_0|c_z|\), is at most \(C n^{-d/2^{2m+1}}+Ce^{-cn}\).
3. If a fixed-degree \(d\) polynomial of the real components has a matching of \(L\) disjoint \(d\)-tuples of *physical sites*, with at least one component coefficient of magnitude \(\lambda>0\) on each tuple, its small-interval cost at width \(c_d\lambda\) is \(L^{-1/2+o(1)}\) for any target, as \(L\to\infty\).
For complex coefficients the conclusion is a disk bound at that scale.
Each tuple's indicated monomial uses one component from each of its \(d\) distinct sites.
These statements require no conditional independence between the real and imaginary parts of an entry.

<a id="argument"></a>
<a id="projection"></a>
## A fixed second-moment cutoff weighted by the input projection

In the first assertion take the real right singular projection onto \(s\) such directions, denoted by \(E\).
Restriction of the left singular map and division by its singular values reduces the event to \(\|E g-a\|\le c\sqrt s\) for a fixed \(a\in\operatorname{ran}E\).
For a site block inclusion \(J_i:\mathbb R^2\to\mathbb R^{2n}\), put \(w_i=\|EJ_i\|_{\rm HS}^2\le2\); their sum equals \(s\).
Choose a fixed cutoff so that on its bounded ball the conditional covariance of each retained block is at least \(cI_2\) and its retention probability is at least \(c>0\).
This is possible since the finitely many original covariances are positive definite and finite; the conditional first and second moments of these increasing balls converge to the original ones.
The independent ball indicators retain weight at least \(c's\) except with probability \(Ce^{-c''s}\), by exponential Markov for the bounded weights.
Condition on those indicators and rejected values, with no restriction on the resulting shift.
The retained coordinates are independent bounded two-dimensional blocks and the conditional second moment of the norm about the specified target is at least \(c\sum_{\rm retained}w_i\).
Their centered variance contribution gives this bound whatever the means do.
The norm of the projection with this shift is convex and 1-Lipschitz in the product Hilbert space.
The [bounded product convex concentration theorem on independent normed coordinate blocks](Yin_C_F0187_v2.md#argument) gives a bounded second moment about its conditional median by tail integration.
Hence this median is at least \(c\sqrt s\) for large \(s\), and its lower tail at half that size is \(Ce^{-c's}\); bounded \(s\) can be included by increasing \(C\).

<a id="realification"></a>
## Hermitian parts rather than transposed input matrices

Let \(\mathcal R(K)=\left(\begin{smallmatrix}\Re K&-\Im K\\\Im K&\Re K\end{smallmatrix}\right)\), grouping the two real components by physical site when considering panels.
The two real symmetric representatives of \(g^*K g\) are
\[
          \mathcal R((K+K^*)/2),\qquad \mathcal R((K-K^*)/(2i)).
\]
Their quadratic forms are respectively the real and imaginary parts of the given scalar, by the real inner product on complex Euclidean space.
A real linear combination of such representatives is the realification of the corresponding Hermitian combination.
On complex coordinate panel pairs every singular value of the latter occurs twice in the corresponding real corner, and a complex rank error of size \(r\) costs at most \(2r\) real ranks.
If the \(K\)'s are rational kernels in Hermitian old inputs, their adjoints reverse words and conjugate coefficients in the *same* old Hermitian inputs.
No probabilistic assertion about an array and its ordinary transpose is required by this representation.

The deterministic coefficient-span hypotheses in statement 2 can equivalently be tested on these Hermitian combinations, modulo scalar identities and the indicated rank corrections.
In particular a complex linear functional giving a matrix \(B_z\) at one node and zero on every other node and every adjoint-node entry supplies the real/imaginary coefficient inequality by combining it with its conjugate, as in the [joint coefficient test](Yin_C_F0363_v4.md#polarization).
The output-spread estimate needed for two-panel induction holds under the stated macroscopic basis margins for the present raw laws.
For details take an independent first-panel difference \(x\), and condition on the sites outside a sufficiently large fixed norm cutoff and their values.
These are at most \(\delta n\) sites except with \(Ce^{-cn}\), with \(\delta>0\) arbitrarily small at the choice of cutoff.
The retained blocks are independent, centered by symmetry, bounded, and have covariance at least \(cI_2\).
Project off the bounded approximants' images of the high-value vector, all rank-error ranges, the earlier determined fixed-dimensional space, and any allowed deletion of at most \(\rho n\) whole output sites.
For every real unit combination of the basis kernels the restriction to retained input blocks still has \(cn\) singular values bounded below and bounded operator norm after these projections, by the rank margin.
Consequently its output norm on the bounded conditional variables has second moment at least \(c'n\) and exceeds \(c''\sqrt n\) except with \(Ce^{-cn}\) by the same bounded-product concentration.
The high vector and errors vanish in the projected comparison.
Choose \(\rho\) small to absorb the entropy of all output deletions, and use a fixed fine net on the fixed-dimensional unit coefficient sphere; the retained input norm is \(O(\sqrt n)\).
This is the [two-panel output estimate](Yin_C_F0351_v6.md#border-tests) with whole real two-dimensional sites, including additional fixed linear spaces specified before the first difference.

<a id="fourier"></a>
## Fourier integration with two directions from each site law

After the output estimate, the \(d\) simultaneous real tests give fixed real \(d\)-by-two maps \(W_i\) for the last independent difference blocks.
The matrix concatenating them retains smallest row singular value \(\ge c\sqrt n\) after deleting any \(\rho n\) physical sites.
The estimate holds for the actual unprojected tests as well since projecting orthogonally only decreases the norm and annihilates the other pairings.
Greedily choose \(L\ge c_d n\) disjoint groups of at most \(d\) physical sites such that the concatenation in each group has smallest row singular value \(\ge c_d\).
Indeed a \(d\)-column basis of maximum absolute determinant among the remaining scalar columns reproduces every remaining scalar column with coefficients bounded by one.
Its smallest singular value is at least that of the whole remaining matrix divided by \(\sqrt{2nd}\).
Keep both components at every selected site and delete all those sites before repeating; a single selected basis may use two columns of the same site.

For any one of the raw last-panel laws \(Y\) on \(\mathbb R^2\), its characteristic function obeys \(1-|\phi(u)|^2=2\mathbb E\sin^2(\langle u,Y-Y'\rangle/2)\).
The support of \(Y-Y'\) spans \(\mathbb R^2\), by the strictly positive covariance.
Fix two disjoint bounded neighborhoods of independent support vectors with positive probabilities and a common positive lower bound for the smallest singular value of the two-vector matrix sampled one from each neighborhood.
All constants can be common over the finite law list.
Let \(D_1,D_2\) be independent auxiliary samples from these two conditional difference laws.
Splitting the nonnegative sine-square expectation over these two events and applying Jensen yields, for \(L\ge1\),
\[
 |\phi(u)|^L\le
   \mathbb E\exp\!\left[-cL\sum_{b=1}^2
                       \sin^2(\langle u,D_b\rangle/2)\right].
\]
This inequality concerns the one true two-dimensional characteristic function.
The auxiliary samples are used only to estimate it.

For one group of at most \(d\) sites, apply that inequality to \(\prod_i|\phi_i(W_i^{\mathsf T}t)|^L\).
Conditional on the auxiliary samples, the at most \(2d\) vectors \(W_iD_{i,b}\) together have smallest row singular value bounded below, since the corresponding two-direction matrix at each site has its fixed lower bound.
A maximum-volume \(d\)-column subbasis still has smallest singular value bounded below by a fixed constant.
For a standard real \(d\)-dimensional normal \(t\), the vector of the selected \(d\) inner products then has covariance at least \(cI\).
Modulo \(2\pi\mathbb Z^d\) its density is uniformly bounded, since its Fourier coefficients at \(k\in\mathbb Z^d\) have moduli bounded by \(\exp(-c\|k\|^2)\).
The integral over a period of \(e^{-cL\sin^2(v/2)}\) is \(O(L^{-1/2})\).
Ignoring the other nonnegative sine-square terms thus gives gaussian-weighted integral \(O_d(L^{-d/2})\) for this group product to power \(L\).
Gaussian smoothing of the last real \(d\) tests about any target and Hölder with exponent \(L\) over the disjoint groups yield \(O_d(L^{-d/2})\) for their fixed-radius small ball.
Independence is used between physical sites in these characteristic-function products; independence within a site is unnecessary.

The [fixed-dimensional polarized determinant recursion](Yin_C_F0363_v2.md#argument) now applies in the real doubled spaces, using the specified joint detector and the new two-panel estimate, and gives cost \(O(n^{-d/2})+O(e^{-cn})\) for the full \(2m\)-panel difference.
Cartesian Cauchy–Schwarz on the original conditionally independent *physical panels* recovers the probability bound in statement 2 after its \(2^{2m}\)-th root.
Reflected entries remain paired in every evaluation.

<a id="matching"></a>
## One fair selector for one physical coordinate

At each physical site draw the two independent original real two-component endpoints and then choose between the entire endpoints with one independent fair sign.
For a distinct-site \(d\)-tuple, collect every component choice of its degree-\(d\) coefficient into a \(2\times\cdots\times2\) real tensor \(A\).
For a complex polynomial one global real or imaginary part preserves a fixed fraction of the disjoint tensors and their indicated floors up to a fixed factor.
After substitution the coefficient of the sign monomial on that tuple is \(A[\Delta_1/2,\ldots,\Delta_d/2]\), where the \(\Delta_i\)'s are the original endpoint differences.
No lower degree or repeated-site monomial reaches this sign monomial.
There is a uniform positive probability for its modulus to exceed \(c_d\|A\|_{\rm HS}\).
Indeed conditional on all \(d\) differences lying in a sufficiently large fixed ball, they remain independent and have positive definite covariances and bounded norms.
The tensor second moment is at least \(c^d\|A\|_{\rm HS}^2\) by independent contraction of the \(d\) positive second-moment matrices, and the absolute value is bounded by a fixed multiple of \(\|A\|_{\rm HS}\).
These bounds prove the probability assertion, with the positive probability of the conditioning restored.
Disjoint site tuples retain a positive fraction above \(c_d\lambda\) except with \(e^{-cL}\) failure.
Conditional on the endpoints the [fixed-degree real multilinear sign theorem](../audits/literature/MNV16/Yin_U001.md#matching-rank) on these independent fair selectors gives \(L^{-1/2+o(1)}\) at a sufficiently smaller interval threshold.
The same argument applies after a real projection of a vector of coefficient tensors, as in the [reverse original-column comparison](Yin_C_F0362_v9.md#many-power-original-return).

## Current assessment
[Selected decision](#decision-planar-coordinate-reviewed)

## Assessment history

### Decision planar-coordinate-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T20:13 |
| status | open |
| reason | Whole two-dimensional blocks retain fixed-rank projection mass, two independent directions in the characteristic-function bound and true one-sign endpoint matching. The stated input and restoration bounds await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Independent real two-dimensional sites](#statement) | Fixed positive definite second covariance, projection, sesquilinear Schur determinant and top physical-site matching. |
| argument | [Fixed-weight cutoff](#argument) | Whole-site projection lower bound for every translated target. |
| support | [Hermitian kernel parts](#realification) | Real doubled representatives, singular counts, rank-error projections and first-panel spread. |
| support | [Two-direction Fourier estimate](#fourier) | Actual joint block characteristic function, transverse difference samples, disjoint groups and periodic Gaussian integral. |
| support | [Whole-site fair selectors](#matching) | Nondegenerate multilinear tensor evaluation with dependent components and original top-degree matching. |
| dependency | [Bounded-block convex concentration](Yin_C_F0187_v2.md#argument) | Dimension-free convex Lipschitz bound on independent bounded normed coordinate blocks. |
| dependency | [Panel determinant recursion](Yin_C_F0363_v2.md#argument) | Fixed-dimensional polarized induction and lower-degree cancellation. |
| dependency | [Joint coefficient detectors](Yin_C_F0363_v4.md#polarization) | Node-supported matrices, conjugate separation and conditional panel resampling. |
| dependency | [Sign interval theorem](../audits/literature/MNV16/Yin_U001.md#mnv16-u001) | Degree-\(d\) interval probability from disjoint fixed-threshold fair-sign coefficients. |

### Decision planar-coordinate-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-01T20:21 |
| status | proved |
| reason | A two-real-dimensional raw coordinate can be exposed as one original draw. Transverse difference directions give the stated panel Fourier estimate and one selector per physical site. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Two real components in one original draw](#statement) | The stated projection, conditional detector and original physical matching conclusions for positive definite planar covariance. |
| argument | [Original block estimates](#argument) | Planar projection, Hermitian realification, transverse Fourier directions and original-coordinate selectors. |
| review | [Independent whole-proof review](../audits/reviews/Yin_R_F0371_v5.md#two-component-whole-proof) | Both components of each actual entry, rank and physical normalization, and the explicit geometric hypotheses. |

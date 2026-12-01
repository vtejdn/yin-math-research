---
author: Yin
---

# Original Wigner determinants from marked upper edges and rank-one channel tests

<a id="statement"></a>
## Finite second moments, including all diagonal laws

Use the original [F0013 Wigner contract](../tasks/Yin_T_F0013_v1.md#input-model).
Assume a subset \(J_0\) of colors each has a positive absolutely continuous component in its strict upper law, with respect to the real line for a real law or the complex plane for a planar law.
The remainder of each upper law, every other upper law and all diagonal laws can be arbitrary under the contract.
Only the stipulated finite second moments are assumed, and the real and imaginary parts within a complex entry may be dependent.
Fix a square affine pencil \(L_N=A_0\otimes I_N+\sum A_c\otimes W_{c,N}\) with complex channel size \(m\).
Either of the following conditions suffices.

* At a prescribed complex center \(z\), suppose
\[
            \inf_{\|u\|=\|v\|=1}\max_{c\in J_0}
                        |\operatorname{Re}(u^* A_c v)|>0              \tag{1}
\]
over complex channel vectors.
* For a Hermitian pencil at a prescribed real center \(E\), it suffices that
\(\inf_{\|w\|=1}\max_{c\in J_0}|w^*A_c w|>0\) over complex channel vectors, or over real vectors if the entire pencil is real symmetric.

For every \(D>0\) there is a fixed \(K_D<\infty\) such that the probability of a physical singular value at most \(N^{-K_D}\) is \(O_D(N^{-D})\).
The ordinary normalized logarithm converges almost surely through all dimensions under every coupling to the free logarithmic determinant at the prescribed center.
For example (1) holds whenever the real span of the smooth coefficients contains all complex traceless matrices of size \(m\ge2\), because the real-trace annihilator of that space consists of scalar matrices and contains no nonzero rank-one matrix.
Rough colors and arbitrary constant changes in the drift may be present.
The [ordinary upper-mixture limsup for general coefficients](Yin_C_F0186_v45.md#statement) has different hypotheses and sequence conclusions.

<a id="argument"></a>
## No near-null vector can be concentrated on a small set of sites

Write \(T=L_N-zI\), or \(T=H_N-E\) in the Hermitian case.
In both coefficient regimes
\[
            \sum_c\|A_c w\|^2\ge c_1\|w\|^2,\qquad
            \sum_c\|A_c^*w\|^2\ge c_1\|w\|^2
\]
on the relevant channel space.
For (1) fix \(w\) on either side of the bilinear test; the Hermitian condition follows by taking the same vector on both sides.
These inequalities use the actual variance-one upper colors.
Fix \(M\ge2\) sufficiently large in terms of \(D\), so that the original Hilbert--Schmidt second moment bound gives \(\Pr(\|T\|>N^M)=O_D(N^{-D})\).
Set \(k=\lfloor hN/\log N\rfloor\) with \(h>0\) a sufficiently small fixed constant chosen below.

For each fixed subset \(S\) of \(k\) sites, the rectangular block \(T_{S^c,S}\) has independent rows of original physical upper entries and their indicated conjugates, over distinct unordered edges.
For each fixed unit \(x\) on \(S\), each raw row output has second moment uniformly bounded above and at least \(c_1\).
Its squared norm is uniformly integrable over choices of \(S,x\) and dimension by the [truncation and fourth-moment approximation for linear row forms](Yin_C_F0378_v2.md#rectangle).
The rectangle therefore has \(\|T_{S^c,S}x\|\ge c_2>0\) outside \(e^{-c_3N}\) failure, since \(N-k\asymp N\).
Apply the same argument to \(T^*\) with the second channel inequality.
The tests here use the original unconditional laws before any smooth labels are revealed.
Across fixed-site tests no independence between \(T\) and \(T^*\) is asserted.

A net of mesh \(c_2/(2N^M)\) in the sphere of the \(mk\)-dimensional physical channel space has cardinality at most \(\exp(2m k(M\log N+C))\).
The number of possible \(S\) is at most \((eN/k)^k=\exp(o(N))\).
Choose \(h\) sufficiently small compared with \(c_3/(mM)\), apply the union bound before intersecting with the unconditioned norm guard, and extend from each net using that guard.
Both rectangular maps then have least singular value at least \(c_2/2\) for every \(S\).
If a unit vector \(v\) has \(\|T v\|\le\eta\le N^{-M-3}\), the outside-row equation gives
\[
  (c_2/2)\|v_S\|\le \eta+N^M\|v_{S^c}\| .
\]
Thus \(\|v_{S^c}\|\ge N^{-M-1}\) for every \(S\) at all sufficiently large sizes.
The identical conclusion holds for unit near-null vectors of \(T^*\).
In particular, choosing \(\tau=N^{-M-2}\), each such vector has at least \(k\) sites whose channel norm is at least \(\tau\); otherwise its norm outside the \(k\) largest sites is at most \(\sqrt N\,\tau<N^{-M-1}\).

<a id="graph"></a>
## Original mixture labels and sufficient edges in every large pair of sets

For each selected color split out a bounded, boundedly supported positive fraction of its absolutely continuous measure.
For a planar component with bounded subdensity \(g(x,y)\) of positive integral, restrict further to those \(y\) for which \(\int g(x,y)\,dx\ge c>0\), choosing \(c\) small enough to preserve positive mass.
In this component the conditional density of the real part given the imaginary part is bounded uniformly.
The real component needs only its fixed bounded density.
Use independent original mixture labels on all unordered strict upper edges.
Define a graph edge to be marked when the smooth labels occur there in every selected color.
This iid graph has fixed positive edge probability \(p_0\).
Conditional on the labels and on the needed imaginary parts, an active real coordinate has uniformly bounded density and is independent of all other raw entries.
Reflection of its real variation changes the two physical positions with the same sign.

For every fixed \(c_4>0\), except with exponentially small probability every set of size at least \(c_4 k\) contains a marked internal edge, and every two disjoint sets of size at least \(c_4 k\) have a marked edge between them.
Indeed failure for prescribed sets costs \(\exp(-c k^2)\); a union over at most \(4^N\) choices is admissible.
Intersect with the simultaneous rectangle event afterwards, without treating any marked matrix entries as independent of the graph that marked them.

<a id="detection"></a>
## A large derivative on a marked edge

In the nonselfadjoint case work with the Hermitian dilation of \(T\).
For a near-zero eigenvalue choose the balanced unit eigenvector \((u,v)/\sqrt2\) as in the [original-coordinate dilation proof](Yin_C_F0378_v1.md#general); this choice is also possible at an exact zero because the square matrix has left and right kernels of the same dimension.
Both \(\|T v\|\) and \(\|T^*u\|\) are at most \(\eta\).
Hence there are at least \(k\) sites with \(\|u_i\|\ge\tau\) and at least \(k\) with \(\|v_i\|\ge\tau\).
Let \(S_0\) consist of the sites with both norms at least \(\tau^3\).

If \(|S_0|\ge k/2\), cover the product of two unit channel spheres by a fixed finite collection of caps of sufficiently small radius, retaining complex phases.
In one cap there are at least \(c_4 k\) sites with both normalized vectors close to its representatives \(u_0,v_0\).
By (1) pick a single selected \(A_c\) with \(|\operatorname{Re}(u_0^* A_c v_0)|\ge b_0>0\).
The radius is chosen so that for all such \(i,j\) the real parts between their respective normalized vectors have that same sign and absolute value at least \(b_0/2\).
Consequently at any distinct pair \(i,j\) in this cap,
\[
      |\operatorname{Re}(u_i^*A_c v_j+u_j^*A_c v_i)|\ge b_0\tau^6 .
\]
There is a marked edge in that cap on the graph guard.

If \(|S_0|<k/2\), the sets \(\{\|u_i\|\ge\tau\}\setminus S_0\) and \(\{\|v_i\|\ge\tau\}\setminus S_0\) are disjoint and each has size at least \(k/2\).
Take a marked edge between them.
The term with the two large vectors has real part of modulus at least \(b_0\tau^2\) for a selected \(A_c\) by (1); the reflected term has modulus at most \(\max_c\|A_c\|\tau^6\).
This gives a polynomial lower bound also in this case.
The orientation of the labeling of the unordered edge does not change the sum.

In the Hermitian case choose a unit eigenvector \(w\) of \(H_N\) in the target interval, choosing it real when using the real condition.
There are at least \(k\) sites with \(\|w_i\|\ge\tau\).
In a single fixed-radius cap of their normalized vectors the Hermitian condition gives a common \(A_c\) for which each \(\operatorname{Re}(w_i^*A_cw_j)\) has the same sign and absolute value at least \(c\|w_i\|\|w_j\|\).
An internal marked edge thus detects this eigenvector by its true reflected increment.

<a id="ordinary"></a>
## Individual original-coordinate integration

For each fixed mask, condition on all raw variables other than the real coordinate being tested, including its imaginary component in the planar case.
The [one-coordinate coarea bound](Yin_C_F0378_v1.md#argument) applies with rank at most \(4m\), including at repeated eigenvalues on the event of simultaneous coordinate differentiability, which has full conditional probability for the active coordinates.
On the joint graph and rectangle guards the preceding estimates give some such derivative of absolute value at least \(c\tau^6/\sqrt N\) whenever a near-zero singular value exists.
Sum the coarea probabilities on this derivative event over at most \(gN^2\) potential coordinates, without conditioning on the good guards or the chosen derivative.
The resulting bound for the original law is \(O_D(N^{-D})+C N^{5/2}\tau^{-6}\eta\).
Choose a fixed \(K_D\) sufficiently large that \(\eta=N^{-K_D}\le N^{-M-3}\) and this second term is \(O(N^{-D})\).
The [finite-variance clipped determinant and regularized upper bound](Yin_C_F0378_v1.md#ordinary) yield the full-sequence conclusions, also when the free target is minus infinity.

## Current assessment
[Selected decision](#decision-marked-edges-reviewed)

## Assessment history

### Decision marked-edges-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T20:08 |
| status | open |
| reason | Original rectangular rows exclude concentration on small site sets, and a dense graph of smooth marks supplies a real reflected edge with a detectable derivative. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Marked upper components](#statement) | Original two-moment inputs, arbitrary diagonals and other colors, hereditary channel tests and full-sequence determinants. |
| argument | [Simultaneous rectangles](#argument) | Uniform independent-row probabilities and near-vector spread on every set of the indicated size. |
| support | [True mixture graph](#graph) | Positive real or planar components, conditional real-coordinate density and uniform edge coverage. |
| support | [Marked reflected edge](#detection) | Balanced dilation vectors, two growth cases, common signs on a cap and the Hermitian alternative. |
| support | [Coarea and ordinary limits](#ordinary) | Actual raw-coordinate conditioning, polynomial floors, original normalization and all cross-size couplings. |

### Decision marked-edges-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-01T20:12 |
| status | proved |
| reason | Independent marked edges and the spread of original near vectors give a detectable ordinary coordinate even for a nonselfadjoint pencil. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Positive upper components](#statement) | Original second moments, real or planar positive smooth components, arbitrary other upper and diagonal laws, both channel tests and full-sequence convergence. |
| argument | [Uniform original-law rectangles](#argument) | A simultaneous polynomial mass lower bound outside every small site set. |
| support | [True marked edges](#detection) | Real derivatives, complex caps, disjoint supports and repeated-eigenvalue dilation. |
| review | [Independent whole-proof review](../audits/reviews/Yin_R_F0384_v3.md#marked-edge-coordinate-velocity) | Conditional density extraction, true reflected directions, rank-one or pure-state detection, and the original ordinary value. |

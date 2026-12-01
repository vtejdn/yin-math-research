---
author: Yin
---

# Principal ordered-polynomial trims for all original complex Hermitian Wigner laws

<a id="statement"></a>
## The original two-moment colors

Fix \(p,q\ge2\) and any real array \((c_{ab})_{0\le a\le p,0\le b\le q}\) with \(c_{pq}\ne0\).
Put \(P=1+\sum_{a,b}c_{ab}x^ay^b+yx\), \(B_b(x)=\sum_a c_{ab}x^a,\ G_a(y)=\sum_b c_{ab}y^b\).
In contrast to the real inputs of the [ordered-array trim theorem](Yin_C_F0367_v6.md#statement), use the full [F0012 input laws](../tasks/Yin_T_F0012_v3.md#contract) for two colors.
In particular a fixed centered complex upper variable has \(\mathbb E|\xi|^2=1\); its two real parts may be dependent, and support on any real line through the origin is allowed.
The original independent real diagonals are centered and have finite second moments, all entries have \(N^{-1/2}\) normalization and the two colors are independent within size.
Across sizes every coupling is allowed.
For any deterministic principal restrictions to \(n=N-o(N)\) sites before evaluating \(P\), set \(t_1(w)\le\cdots\le t_n(w)\) to be the singular values of \(P(X_0,Y_0)-wI\), \(b_j(w)=N^{-1}\sum_{a=j+1}^{n}\log t_a(w)\), and \(h_n=\lceil\log(n+3)\log\log(n+3)\rceil\).
For \(u(w)=\tau\log|P(s_x,s_y)-wI|\), under each coupling \(b_{h_n},b_{2h_n}\) converge to \(u\) and \((h_n/N)\log^-t_{2h_n+1}\) tends to zero almost surely in local planar \(L^1\).
At each prescribed deterministic \(w_N\to w\notin\mathbb R\) both trimmed logs converge almost surely to \(u(w)\).
The punctured pure polynomial bounds used below hold also in this full model.
This result concerns retained products and their adjacent loss.

<a id="argument"></a>
<a id="support"></a>
## Independent supports of real dimension one or two

For each fixed raw complex upper law use the real linear span of its support in \(\mathbb C=\mathbb R^2\).
It has dimension one or two, since the variable is centered of variance one.
Its covariance restricted to that span is positive definite.
Conjugates and independent differences furnish a finite collection of such laws; the difference has the same span and twice the covariance.
For any real linear map of independent such blocks with at least \(s\) singular values \(\ge b\) on their actual real support spaces, the original output lies in a fixed translated ball of radius \(c b\sqrt s\) with probability \(\le Ce^{-c's}\).
Indeed project onto its \(s\) leading right singular directions and use block weights \(\|EJ_i\|_{\rm HS}^2\le2\) summing to \(s\) in the real support space.
At a sufficiently large fixed norm cutoff every retained conditional covariance is uniformly positive on its own actual support space.
Independent indicators retain a fixed fraction of the total weight outside \(Ce^{-cs}\), and conditioning on the rejected values leaves independent bounded retained blocks.
Their projected second moment with arbitrary shift is at least \(c s\) and convex Lipschitz norm concentration gives the claimed lower tail, by the [weighted projection argument](Yin_C_F0186_v41.md#flattening) and the [convex inequality for independent normed coordinate blocks](Yin_C_F0187_v2.md#argument).

For later use, restricting a complex linear map with \(s\) singular values \(\ge b\) to \(D_\phi\mathbb R^m\) in its complex input, for an arbitrary diagonal unitary \(D_\phi\), still gives at least \(c s\) real singular values \(\ge c b\).
Conjugate the leading complex input projection by \(D_\phi\) and denote it by \(E\).
The real form on \(\mathbb R^m\) is \(\Re E\), a real positive contraction of trace \(s\) and rank at most \(2s\) by writing an orthonormal complex basis in real and imaginary parts.
It therefore has at least \(c s\) eigenvalues \(\ge1/4\) for an absolute \(c>0\).
Any nontrivial support contains a unit phase line; restrictions to these lines prove the same lower count on the full product of the actual supports.

<a id="rectangle"></a>
## The ordered true rectangle and arbitrary phase lines

Keep the degree thresholds \(A_j=(4(p+q)+10)j\) and \(D=20(p+q+2)^2\) in the [ordered-array proof](Yin_C_F0367_v6.md#rectangles).
On the left fix the old Hermitian \(X\) and a deterministic unit complex vector \(f\).
The adjoint action is \(f+\sum_b Y^b B_b(X)f+XYf\).
If a higher \(j\ge2\) is selected in descending threshold order, all terms above it are negligible at its width on the separate original norm guard.
In its consecutive-rectangle difference use the entire complex vector \(B_j(X)f\) and select the first coordinates by magnitude.
Every surviving product at the terminal set is the forward path through the \(j\) actual rectangles or their adjoints according to the ordered positions; no reversed whole path ends there.
For any previous fixed nonzero complex input \(v\), a given row of the next unnormalized rectangular difference times \(v\) has centered squared mean \(2\|v\|^2\), whether each coordinate is \(\xi-\xi'\) or its conjugate.
These rows are independent, and their normalized squared moduli divided by \(\|v\|^2\) are uniformly integrable: truncating and centering the whole raw number approximates each row in squared mean uniformly, and the bounded approximation has uniformly bounded fourth moment by independence.
Thus each has a fixed probability of fixed positive size times \(\|v\|\), uniformly in the vector and orientation.
Independent-row counting gives the normalized rectangular lower bound at fixed width with \(Ce^{-cl}\) failure for \(l\) physical sites comparable with \(N\).
Successive conditioning and the same Cartesian difference give the higher-degree fixed-vector exponential test under the true complex law.

If no higher degree is selected, the remaining affine term is \(XYf+YB_1(X)f\).
Put \(g=B_1(X)f\).
On the frozen two-interval eigenvalue event, \(X+\lambda I\) has \(c_0l\) singular values above \(c_1>0\) for every \(\lambda\in\mathbb C\), by the two separated real spectral intervals.
Partition the *ordered old indices* into a fixed number of consecutive sets, each of size at most \(\theta l\), with \(\theta<c_0/8\) fixed.
At least one such interval \(I\) has \(\|f_I\|\ge c_\theta>0\).
Take \(J=I^c\).
On revealing all except \(U=Y_{JI}\) and its true adjoint, project the output by \(\Pi\) off \(\operatorname{ran}X_{:,I}\) and the coordinate space on \(I\).
This kills both reflected terms \(X_{:,I}U^*f_J,\ \iota_I U^*g_J\).
The remaining variable part is \(\Pi X_{:,J} U f_I+\Pi\iota_J U g_I\).

Choose a real unit \(r\in\mathbb R^{I}\) with \(|f_I^{\mathsf T}r|\ge\|f_I\|/\sqrt2\), by aligning it with a real or imaginary component.
Let \(\lambda=g_I^{\mathsf T}r/(f_I^{\mathsf T}r)\).
Choose a unit direction \(e^{i\theta_0}\) in the original upper support.
For each \(j\in J\) all its edges to \(I\) have the same strict upper or lower orientation because \(I\) is consecutive in the ordered old set.
Write \(e^{i\theta_j}=e^{\pm i\theta_0}\) for the corresponding direction in that row's actual support.
In the **real linear domain** of the unnormalized independent rectangle restrict its row \(j\) to \(e^{i\theta_j}a_jr^{\mathsf T}\), \(a_j\in\mathbb R\).
This restriction is isometric and its tested output is
\[
        (f_I^{\mathsf T}r)\,\Pi(X+\lambda I)_{:,J}D_\phi a/\sqrt N,
            \qquad D_\phi=\operatorname{diag}(e^{i\theta_j}) .
\]
The \(J\)-restriction and \(\Pi\) cost at most \(3|I|\) ranks in the complex matrix.
The real-restriction estimate just proved therefore gives \(cl\) singular values \(\ge c/\sqrt N\) on the true supported raw domain.
The independent-block projection bound gives the required translated affine small ball at fixed width with exponentially small failure, without imposing the row restriction on a single random coordinate.
The small discarded high-degree terms and the original polynomial norm guard are handled as in the real proof.
The right scalar test follows by conditioning on Hermitian \(Y\) with \(G_a(Y)\) and using the reflected \(X\) rectangles in exactly these two cases.

<a id="punctures"></a>
## Hermitian frozen counts and both punctured frames

The required two fixed bulk intervals have positive original limiting mass and exponentially concentrated fixed interval counts for each single Hermitian input.
At scale \(t=N^{-\gamma}\), sufficiently small fixed \(\gamma>0\), the expected normalized counts in \([\alpha-2t,\alpha+2t]\) are also \(O(t)\) uniformly over all real centers \(\alpha\).
The [scalar real-center argument](Yin_C_F0351_v12.md#real-trim) applies at this input scope: its uniform scalar free comparison is independent of the scalar drift, and the [finite comparison for the original complex masks](Yin_C_F0186_v40.md#argument) permits dependent real and imaginary parts.
The finite errors \(O(N^{-1/2}t^{-3}+N^{-1}t^{-4}+t^2)\) are \(O(t)\) after decreasing \(\gamma\).
Unordered original Hermitian row groups still give the same bounded-rank change per group.
Thus the polynomial mesh of interval centers and all prescribed near-full old minors retain the \(O(l/\log^2N)\) window rank outside summable failure.

Apply the spectral theorem to each frozen Hermitian input.
For each normalized polynomial \(H\) of degree \(\le p\) on the left or \(\le q\) on the right, approximate on a polynomial coefficient mesh and use the inverse on the complement of the thin sublevel spectral space.
The [punctured inverse-image and net argument](Yin_C_F0367_v6.md#punctures) then uses only the complex sphere, these Hermitian counts and the just-proved independent-color complex rectangle tests.
With the same exponents and all \(|T|\le\lfloor l/\log^2N\rfloor\) it gives \(\|\pi_{T^c}H(X)f\|\ge N^{-12D}\) on the left and \(\|\pi_{T^c}H(Y)f\|\ge N^{-12D}\) on the right for unit scalar vectors of residual \(\le N^{-4D}\), outside the stated old exceptions.
The polynomial shift mesh covers compact nonreal regions, and the original \(N^2\) full norm guard costs \(O(N^{-3})\) by the squared Frobenius mean.

<a id="return"></a>
## The oriented column law and the two scalar cuts

The [ordered affine physical pencil](Yin_C_F0367_v6.md#pencil), auxiliary elimination and constant real basis change use adjoint old singular vectors of Hermitian inputs and remain exact.
The \(p+2\) incoming and \(q+2\) outgoing observations have the same fixed-coefficient pure polynomial floor on the corresponding entire low singular space.
At each new physical site the incoming map is complex linear in the actual two fresh color columns, while the outgoing map, or its adjoint, uses their actual conjugated occurrences.
A square complex singular-value lower count for such a projected map remains a real lower count of fixed proportional size on the two actual supported columns by the real-form calculation above, also for a mix of one- and two-dimensional supports.
Order-dependent conjugations of individual raw variables only conjugate their support spaces and preserve independence across the different physical edges.
The projected tests for an old deficit \(s\) therefore retain their \(Ce^{-cs}\) probability at an inverse-polynomial norm threshold, by the weighted original-block estimate.
Their fixed-dimensional complex auxiliary meshes, original norm cutoffs, paired reflected entries and \(d+4\) gain in retained index are exactly those of the [retained comparison](Yin_C_F0367_v6.md#return).
The sum over \(\lfloor n/\log^3(n+3)\rfloor\) original additions is summable down to either specified \(h_n\)-scale deficit.
No reflected entry is sampled independently of its conjugate.
The old native-scale free polynomial \(P(ax,ay)-w\) remains full by the fixed nonzero top coefficient.
The [finite-variance initial and clipped logarithms for complex Hermitian laws](Yin_C_F0186_v40.md#determinant), the same triangular pivot comparison and weak singular law give the two trimmed limits, with the original nondeterministic eigenvalue laws allowed across sizes.
The Fubini, disk \(L^2\) and adjacent-difference arguments apply on the two half-planes separately and require no conjugation symmetry of an individual finite sample.

## Current assessment
[Selected decision](#decision-complex-ordered-trims-reviewed)

## Assessment history

### Decision complex-ordered-trims-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T20:17 |
| status | open |
| reason | Contiguous old inputs give a common phase orientation per row, making the original supported rectangle and projected border effective for all complex upper laws. Whole-proof review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Ordered polynomials and all original Hermitian inputs](#statement) | Any real coefficient array with nonzero top corner, both two-moment colors including phase lines, two principal cuts and adjacent loss. |
| argument | [Supported projections](#argument) | Actual support dimensions, bounded-block covariance and restriction of a complex singular subspace to a rotated real form. |
| support | [Complex oriented rectangles](#rectangle) | Independent consecutive differences and a common phase per row in the true reflected affine increment. |
| support | [Hermitian punctures](#punctures) | Uniform real-center counts with complex input masks, spectral inverses and both frame estimates. |
| support | [Two scalar products](#return) | Actual oriented maps, fixed-dimensional nets, native initialization, planar passage and moving nonreal shifts. |
| dependency | [Exact ordered affine pencil](Yin_C_F0367_v6.md#pencil) | Root and auxiliary rows, fixed selected directions and retained-volume counts. |
| dependency | [Original complex log estimates](Yin_C_F0186_v40.md#argument) | Fixed-law Hermitian Wigner matrices with arbitrary dependence inside each complex entry. |

### Decision complex-ordered-trims-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-01T20:28 |
| status | proved |
| reason | The actual Hermitian rectangle accounts for orientation and supports on real lines or planes, giving the principal trims for all original complex two-moment colors. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Original complex upper laws](#statement) | Real coefficient array with nonzero top corner, arbitrary allowed complex upper laws, finite second moments, two principal cuts and the stated parameter modes. |
| argument | [True complex coordinate support](#argument) | Reflected original entries, real dimension of each support, frozen Hermitian spectra and trim assembly. |
| review | [Independent whole-proof review](../audits/reviews/Yin_R_F0375_v7.md#complex-ordered-trims-whole-proof) | Both trims, punctured directions and real-line or planar support, without an untrimmed assertion. |

---
author: Yin
---

# Fourier support of center-valued ranks from integral determinants on direct powers

## Statement

Let \(G\) be a discrete group with its left regular representation, group von Neumann algebra \(M_G\), trace \(\tau_G\), and affiliated algebra \(U_G=L^0(M_G)\).
Let \(D_G,R_G\) be the division and \(*\)-regular closures of \(\mathbb CG\) in \(U_G\), and \(E_G\) the closure of \(R_G\) in the rank metric.
Write \(\operatorname{tr}_G\) for the group trace summed on the matrix diagonal, without normalization.
Write \(T_G\) for trace-preserving expectation onto \(Z(M_G)\), also summed on the diagonal.
Let \(\Delta^+(G)\) be the subgroup of finite-order elements with finite conjugacy class, as in [C418](Yin_C_A0418_v1.md#conventions).
For \(a\in M_G\) the coefficient at \(g\) is \(\tau_G(g^{-1}a)\).

Suppose the integral determinant bound defined below holds on \(G^{2^j}\) for all integers \(j\ge1\).
In particular this hypothesis holds whenever \(G\) is **sofic**.
Then
\[
                T_G(P)\in M_{\Delta^+(G)}
       \qquad(P\text{ any finite matrix projection over }E_G).       \tag{1}
\]
In particular this holds for the kernel projection of every finite rectangular matrix over \(\mathbb CG\).
There is no bound on orders of finite subgroups, on the indices of nilpotence or on denominators.
There is no restriction on the cardinality of \(G\).

With [the rank denominator \(d(G)\) and scalar index of nilpotence \(\iota(R_G)\)](Yin_C_A0417_v1.md#conclusions), the consequences under the same determinant hypothesis for a torsion-free group are
\[
  T_G(P)=\operatorname{tr}_G(P),\qquad d(G)=\iota(R_G)
                  \quad\text{including infinity}.                \tag{2}
\]
Under the same hypothesis, **every group with finite \(d(G)\)**, including one with torsion, satisfies
\[
                              D_G=R_G=E_G.                          \tag{3}
\]
In the torsion-free case with finite denominator this is a single matrix ring of size \(d(G)\) over a division ring.
Hence on a finitely generated torsion-free sofic group, failure of [complete deletion in A0003](../tasks/Yin_T_A0003_v3.md#contract) requires unbounded nilpotence index in \(R_G\).
Equation (2) does not show that the index is one or even that it is finite.
For [A0001](../tasks/Yin_T_A0001_v1.md#contract) the scalar rank is still to be determined.
In particular (1) alone gives no integral lattice of center-valued ranks.

We first prove a determinant identity on the direct square, valid for arbitrary groups.
It detects a nonzero Fourier coefficient by its squared modulus.
For general coefficients use [C450](Yin_C_A0450_v1.md#statement) on the paired intertwiner spaces.
There is also a separate proof for sofic groups by power sums over field embeddings, which requires fewer direct powers for certain coefficient fields.
We retain its precise hypothesis below.

## Argument

### The determinant identity

Write \(\mathcal L(B)\) for the integral of \(\log s\) over the **strictly positive** singular values with the unnormalized group trace, allowing \(-\infty\).
Thus the zero matrix has \(\mathcal L(0)=0\).
Use the [kernel-removed convention of Lück](../audits/literature/Luc22/Yin_U001.md#luc22-kernel-removed-determinant).
The integral determinant bound on a group is the assertion \(\mathcal L(B)\ge0\) for all square matrices over its integral group ring.
The proof below makes explicit which matrices actually need a lower bound.

Let \(J\) be any discrete group and \(h\) an infinite-order central element of \(J\).
Take \(A\in M_{m,n}(\mathbb ZJ)\), \(p=\pi_{\ker A}\), and write
\[
 \begin{split}
   X&=A^*A,\qquad
   Y=X\otimes I_n+I_n\otimes X,\qquad v=(h,h^{-1})\in J^2,\\
   B_l&=\begin{pmatrix}Y&(1-v)^l I_{n^2}\\0&Y\end{pmatrix}
                         \quad(l=1,2,\ldots).
 \end{split}
\]
The two tensor positions are independent group coordinates.
Then
\[
 \boxed{\displaystyle
     \mathcal L(B_l)
        = 2\mathcal L(Y)
             - l\sum_{j=1}^{\infty}
                \frac{|\operatorname{tr}_J(h^{-j}p)|^2}{j}.}        \tag{4}
\]
All \(B_l\) are square integral group-ring matrices on \(J^2\).
Consequently the integral determinant bound on \(J^2\) forces
\[
                      \operatorname{tr}_J(h^{-1}p)=0.              \tag{5}
\]
It suffices that \(\limsup_{l\to\infty}\mathcal L(B_l)/l\ge0\) for this family.
A nonzero coefficient would give a strictly negative upper bound on this limit superior even if \(\mathcal L(Y)=-\infty\).

Indeed the two positive summands in \(Y\) have common kernel projection \(p\otimes p\), by spectral calculus on the independent factors.
The unitary \(v\) is central, and its spectral measure for the group trace is Haar probability measure \(m_{\mathbb T}\) on the circle, since all its nonzero integral powers have trace zero.
Let \(\mu\) be the measure of \(v\) against the projection \(p\otimes p\), with matrix trace included.
It satisfies
\[
  0\le \mu\le n^2 m_{\mathbb T},\qquad
  \int_{\mathbb T}z^{-j}\,d\mu(z)
   =\operatorname{tr}_J(h^{-j}p)\operatorname{tr}_J(h^j p)
   =|\operatorname{tr}_J(h^{-j}p)|^2.
\]
Use the joint spectral measure of \(Y\) and \(v I_{n^2}\), with total mass \(n^2\).
The \(2\)-by-\(2\) scalar matrix at \((t,z)\) has diagonal \(t,t\) and upper right entry \((1-z)^l\).
For \(t>0\) its two log singular values sum to \(2\log t\) by its determinant.
For \(t=0\) the only nonzero singular value is \(|1-z|^l\) when \(z\ne1\).
The exceptional point \(z=1\) has zero measure.
Taking the ordinary sum of the two log singular values with zeros omitted in each fiber therefore gives
\[
                \mathcal L(B_l)=2\mathcal L(Y)+
                         l\int_{\mathbb T}\log|1-z|\,d\mu(z).
\]
The joint spectral calculation can first use bounded truncations on the strictly positive singular values with value zero at zero.
Positive parts are bounded for each fixed \(l\) and the negative parts increase to their limits.
The last integral is finite by domination by Haar measure and integrability of the logarithmic singularity.
For \(1/2\le r<1\), use \(|1-rz|^2=(1-r)^2+r|1-z|^2\) to pass by dominated convergence to \(r=1\) in the integral of \(\log|1-rz|\).
For \(r<1\) its absolutely convergent expansion is \(-\sum_{j\ge1} r^j\operatorname{Re}(z^j)/j\).
The integrated terms after the minus sign are nonnegative.
Monotone convergence gives exactly (4), including convergence of its series.
This argument uses no product rule for two singular operators.

### Arbitrary coefficients by the trace pairing

For an infinite-order central element \(g\) of a group \(W\) write \(g^{[r]}=(g,\ldots,g)\in W^r\).
Apply (4) to \(J=W^{2^j}\), \(h=g^{[2^j]}\) for \(j\ge0\).
The integral determinant bounds needed are on \(W^{2^{j+1}}\).
They force the vanishing for all integral kernel projections at the stated diagonal elements.
By [the coefficient transfer in C450](Yin_C_A0450_v1.md#passing-through-coefficient-fields), it follows that
\[
                        \operatorname{tr}_W(g^{-1}\pi_{\ker A})=0
                               \qquad(A\text{ over }\mathbb CW).
\]
No invariance under coefficient embeddings is needed.
For a tower of \(s\) single adjunctions through conjugation-stable fields, exponents \(2^{j+1}\) with \(0\le j\le s\) suffice.
At a subgroup \(W\) of \(G\) these determinant bounds follow from the corresponding bounds on powers of \(G\), by the [right coset representation](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients).
It suffices in particular to have the bounds for the centralizers of the infinite-order elements of finite conjugacy class.

### An alternative proof by finite field extensions

Fix a group \(W\) with an infinite-order central element \(g\), and take \(A\in M_{m,n}(F W)\), where \(F\subset\mathbb C\) is generated as a field by finitely many complex numbers over \(\mathbb Q\).
Use a transcendence basis \(t=(t_1,\ldots,t_s)\) for \(F\) and put
\[
                      b=[F:\mathbb Q(t)].
\]
For this step assume the integral determinant bound on
\[
                    \big(W^r\times\mathbb Z^s\big)^2
                                      \qquad(1\le r\le b).         \tag{6}
\]
If \(s>0\), suppose also that the rank of the particular matrix \(A\) is unchanged by embeddings \(F\hookrightarrow\mathbb C\).
No embedding invariance is needed when \(s=0\).
We prove
\[
                   \operatorname{tr}_W(g^{-1}\pi_{\ker A})=0.       \tag{7}
\]

For each \(1\le r\le b\), form a matrix \(C_r\) over \(F[W^r]\) by stacking the \(r\) rectangular maps
\[
         I_n^{\otimes(i-1)}\otimes A\otimes I_n^{\otimes(r-i)}
                                                \quad(1\le i\le r).
\]
Its kernel projection after any one embedding \(\sigma:F\hookrightarrow\mathbb C\) is \((\pi_{\ker\sigma A})^{\otimes r}\).
Indeed the coordinate kernel projections commute and their product is the projection onto the intersection.
The same \(\sigma\) is used in all tensor positions.
Consequently the coefficient of the diagonal trace at \(g_r=(g,\ldots,g)\) is
\[
                        c_\sigma^r,\qquad
            c_\sigma=\operatorname{tr}_W(g^{-1}\pi_{\ker\sigma A}).
\]

Replace the scalar coefficients of \(C_r\) by their multiplication matrices on one fixed basis of \(F\) over \(\mathbb Q(t)\), as in the [finite field-extension calculation of C159](Yin_C_A0159_v1.md#transporting-inner-inverses-between-coefficient-fields).
Call the resulting matrix \(L_r(t)\) over \(\mathbb Q(t)[W^r]\).
At any algebraically independent tuple \(w\in\mathbb C^s\), all the coefficient evaluations are defined.
The multiplication matrices at \(w\) are simultaneously similar over \(\mathbb C\) to diagonal matrices indexed by the \(b\) embeddings \(\sigma\) of \(F\) sending \(t\) to \(w\).
Indeed the extension is finite separable and one may use the power basis of a primitive element.
Its irreducible polynomial remains separable under the field isomorphism \(\mathbb Q(t)\to\mathbb Q(w)\), and evaluation at the distinct roots gives the invertible Vandermonde change of basis.
At \(s=0\) use the empty tuple and all \(b\) number-field embeddings.

In particular \(L_r(w)\) differs from the direct sum of the \(\sigma C_r\) by invertible scalar matrices on its two sides.
The \(g_r\)-coefficient of the trace of the kernel projection is unchanged by these operations.
The left factor does not change the kernel, and the right factor gives a bounded invertible map between the kernels that intertwines the central \(g_r\).
The polar part of its restriction gives a partial isometry with the two kernel projections as its supports, also intertwining \(g_r\).
Taking the traces against \(g_r^{-1}\) on these supports proves equality.
Thus this coefficient for \(L_r(w)\) equals
\[
                           \sum_{\sigma(t)=w} c_\sigma^r .          \tag{8}
\]
This handles the change of metric for the kernel projection without assuming that the basis change is unitary.

### Resolving all the Fourier modes and returning to the given coefficients

Fix any vector \(a=(a_1,\ldots,a_s)\) of positive rationals.
Substitute \(t_i=a_i z_i\) into \(L_r\) and multiply by a common nonzero polynomial to clear the scalar denominators, including integer denominators.
Regard \(z_i\) as the group generators of the additional \(\mathbb Z^s\).
We obtain a matrix over \(\mathbb Z[W^r\times\mathbb Z^s]\).
For Haar almost every \(z\in\mathbb T^s\), the tuple \(w=(a_i z_i)_{i=1}^s\) is algebraically independent.
Indeed any nonzero rational polynomial in \(w\) vanishes on a Haar null set by induction in the variables and the one-variable root bound, and there are countably many such polynomials.
In particular the clearing factor is nonzero there.
After the Fourier transform on \(\mathbb Z^s\), the kernel projection has fibers \(\pi_{\ker L_r(w)}\) almost everywhere.
This follows by applying the decreasing resolvents \((I+q B^*B)^{-1}\), \(q\to\infty\), to the cleared matrix \(B\).
All group supports in this calculation lie in a countable subgroup, so one may carry it out on that subgroup.

For every \(v\in\mathbb Z^s\), the element \((g_r,v)\) is central of infinite order.
By (5) with \(J=W^r\times\mathbb Z^s\) and assumption (6), the coefficient at \((g_r,v)\) is zero.
This means that every Fourier coefficient in \(z\) of the bounded measurable function (8) vanishes.
The function is therefore zero almost everywhere.
For the empty tuple this gives zero directly.
For a common full-measure set of \(z\), (8) consequently vanishes for \(r=1,\ldots,b\).
The \(b\) complex numbers \(c_\sigma\) must all vanish.
Indeed if their distinct nonzero values are \(v_1,\ldots,v_c\) with multiplicities \(m_1,\ldots,m_c>0\), the first \(c\) identities are a Vandermonde system on \(m_i v_i\), forcing each \(m_i v_i=0\).
This use of powers precludes cancellation between embeddings.
At \(s=0\) the identity embedding already gives (7).

For \(s>0\), each \(t_i\ne0\).
Take sequences of positive rational radii tending to \(|t_i|\).
On each resulting torus choose a point of the common full-measure set with phases tending to the phases of the original \(t_i\).
This is possible because every nonempty open set of phases has positive measure.
Write \(w_l\to t\) for these tuples.
We can choose embeddings \(\sigma_l\) with \(\sigma_l(t)=w_l\) so that \(\sigma_l A\to A\) in norm.
In fact the coefficients of the polynomial of the primitive element are rational functions continuous at \(t\), and the root at the original embedding is simple.
A root near that root exists at all sufficiently near parameters, by continuity of roots at a simple root.
Choosing it and using the power-basis expressions gives the asserted convergence on the fixed finite support.

Put \(p_l=\pi_{\ker\sigma_l A}\) and \(p=\pi_{\ker A}\).
The assumed equality of ranks gives \(\operatorname{tr}_W p_l=\operatorname{tr}_W p\).
Also \(\|A p_l\|\le\|A-\sigma_l A\|\to0\).
For \(\varepsilon>0\), spectral calculus gives
\[
  \operatorname{tr}_W((I-p)p_l)
     \le \operatorname{tr}_W\big(\mathbf 1_{(0,\varepsilon]}(|A|)\big)
                   + n\varepsilon^{-2}\|A p_l\|^2 .
\]
First let \(l\to\infty\), then let \(\varepsilon\) decrease to zero.
Thus \(\operatorname{tr}_W((p-p_l)^2)=2\operatorname{tr}_W((I-p)p_l)\to0\).
The pairing with the fixed \(g^{-1}\) passes to the limit by the trace Cauchy–Schwarz inequality.
Since each \(c_{\sigma_l}\) vanishes, this proves (7).
This last argument is where preservation of the actual rank is needed.

### Sofic groups and arbitrary conjugacy classes

For sofic \(W\) all groups in (6) and all its finite direct powers are sofic.
For finitely many tested groups take the product of their permutation approximations, testing the projections of a fixed finite set of words on the respective factors.
A relation holds on almost all points of each factor and hence on almost all product points.
Every nonidentity word is detected on some factor and hence on almost all product points.
For \(\mathbb Z^s\) use the regular actions of large finite tori.
Restriction to subgroups follows by substituting the words of a chosen finite marking in the ambient approximation.
These operations use the [sofic approximation convention of JZ19](../audits/literature/JZ19/Yin_U001.md#rank-and-approximation-definitions).
The rank hypothesis of the alternative proof for (7) is [JZ19, Corollary 1.7, journal p. 471](../literature/pdf/JZ19.pdf#page=8) for the actual field \(F\) with its two embeddings into \(\mathbb C\).
The [existing source audit](../audits/literature/JZ19/Yin_U001.md#base-change-proof) includes this consequence of the sofic approximation theorem.

For clarity, the integral determinant bound used here requires only the elementary integral-matrix part of the [sofic determinant argument](Yin_C_A0347_v7.md#statement).
On a finitely generated support subgroup evaluate the same lifted word matrix \(B\) on the finite permutations, giving integral matrices \(B_i\) of uniformly bounded operator norm.
With traces divided by the sizes of the permutation sets, the spectral measures of \(|B_i|\) converge weakly to the measure for \(|B|\).
Indeed the moments of \(B_i^* B_i\) converge by the fixed-word tests, and polynomial approximation applies on their common compact spectral interval.
The product of the strictly positive eigenvalues of \(B_i^*B_i\) is a positive integer by the characteristic polynomial, using the empty product one.
Thus the normalized logarithmic integrals for \(|B_i|\), omitting zero, are nonnegative.
For \(L>0\) replace the logarithm on \(s>0\) by \(\max(-L,\log s)\) and give it value zero at \(s=0\).
This function is bounded above and upper semicontinuous on the common spectral interval, so its limit-measure integral is at least the limit superior of the finite integrals.
One can see the inequality by replacing its initial interval up to \(\delta<e^{-L}\) by the line from \(0\) to \(-L\) and then taking \(\delta\to0\).
Letting \(L\) increase gives the integral determinant bound.
This proof does not require convergence of untruncated logarithms.

Now let \(g\in G\) have infinite order and finite conjugacy class.
Take \(W=C_G(g)\), of finite index \(m\) in \(G\).
The coset representation over \(W\) of any group-ring matrix \(A\) over \(G\) has entries in \(\mathbb CW\) and takes the kernel projection to its kernel projection.
The coefficient of its diagonal trace at \(g\) is the sum of the coefficients of the original diagonal trace at \(u g u^{-1}\) for representatives \(u\) of the left cosets of \(W\).
These run over the conjugacy class exactly once.
Hence by the vanishing on \(W\) obtained from the trace pairing, or by (7) when using the alternative proof,
\[
                     m\tau_G\big(g^{-1}T_G(\pi_{\ker A})\big)=0 .
\]
This is the [finite-index trace transfer of C419](Yin_C_A0419_v1.md#traces-against-a-fixed-unitary).
For projections over \(R_G\) apply the [central dimension difference of C409, (7)](Yin_C_A0409_v1.md#central-supports-and-dimension-differences).
For projections over \(E_G\) use [rank approximation by projections over \(R_G\)](Yin_C_A0417_v1.md#operations-and-limits).
The trace norm of a difference of projections is at most its rank, so the trace pairing with the conjugacy class average passes to the limit.
Infinite conjugacy classes cannot support a nonzero coefficient of a central bounded operator, since the coefficients are square summable and constant on classes.
This proves (1).

For torsion-free \(G\), \(\Delta^+(G)\) is trivial and hence all these center-valued dimensions are constant.
The [last paragraph of the center comparison in C417](Yin_C_A0417_v1.md#center-valued-comparison), using the [central rank gap in C409](Yin_C_A0409_v1.md#the-gap-on-a-central-cut), deduces (2) from precisely that constancy.
The earlier filtration hypothesis in C417 is one way of obtaining constancy and is unnecessary for this last implication.

For \(d(G)<\infty\), the subgroup \(\Delta^+(G)\) is finite by the [finite conjugacy argument of C412](Yin_C_A0412_v1.md#the-fourier-support-of-a-central-projection).
Every central projection of \(R_G\) is central in \(M_G\) and is its own center-valued trace.
It therefore lies in \(\mathbb C\Delta^+(G)\subseteq D_G\) by (1).
The [block criterion of C412](Yin_C_A0412_v1.md#a-test-on-matrices-over-the-original-group-ring) gives \(D_G=R_G\), and the finite denominator makes \(R_G\) rank closed.
This proves (3).
In the torsion-free case the only central projections are zero and the identity.
The ring \(R_G\) is semisimple Artinian by [C399 v4](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures), so there is a single matrix ring.
In size \(k\) its primitive projections have trace \(1/k\) by equivalence.
The group generated by projection traces over this ring is precisely \(\Lambda(G)\) by the same rank calculation, giving \(k=d(G)\).

### Scope, other inputs and comparison

At a single infinite-order central element of a group \(W\), for algebraic coefficients one needs only integral determinant bounds on \(W^{2r}\) for \(r=1,\ldots,b\), with no soficity or rank-invariance hypothesis.
For rational coefficients just the square suffices in (4), after clearing denominators.
For arbitrary complex coefficients (6) and rank invariance under field embeddings are sufficient.
The trace pairing gives a second sufficient condition without that rank invariance premise.
One cannot assume the integral determinant bound for every torsion-free group, in view of the [conditional constructions and source scope of C434](Yin_C_A0434_v1.md#statement).

The earlier [C419 phase test](Yin_C_A0419_v1.md#finite-conjugacy-classes) and [C422 random partition test](Yin_C_A0422_v1.md#kernel-and-center-conclusions) use different hypotheses on the centralizer.
The determinant identity needs no such action.
The [center conjecture in JZ19, Corollary 1.6](../literature/pdf/JZ19.pdf#page=8) concerns the intersection of a rank completion with the complex scalars, with a consequence about the center for ICC groups.
Here the target is the Fourier support of center-valued traces with possibly nontrivial infinite-order finite conjugacy classes.
The [KLS17 finite-subgroup lattice and quotient approximation](../audits/literature/KLS17/Yin_U001.md#precise-coefficient-approximation-and-finite-subgroup-lifting) concern a stronger arithmetic conclusion and a particular approximation hypothesis.
For example (1) does not assert that a constant center-valued dimension is an integer.

On 2026-12-13 UTC the comparison used the terms “center-valued Atiyah”, “sofic”, “determinant”, “delocalized”, “infinite order” and “finite conjugacy”.
The bounded search led back to KLS17 and to the separate center and field-embedding assertions of JZ19.
The relevant statements of JZ19, Corollaries 1.6–1.7 were rechecked on journal p. 471.
The other source checks are those at the cited local inputs.
The determinant identity and the power sum proof are due to the delegated investigation for Yin on 13 December 2026 UTC.
The main investigation supplied the application of C450, which removes the hypothesis about embeddings and the additional free abelian factor.
These results include no priority claim.

## Assessment history

### Decision determinants-and-center

| Field | Value |
| --- | --- |
| date | 2026-12-13T07:06 |
| status | open |
| reason | The determinant identity, both reductions and the center-valued and deletion consequences await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Center-valued Fourier support, denominators, nilpotence index and closure equality under the hypotheses on powers, including all sofic groups. |
| argument | [Argument](#argument) | Whole proof, determinant identity (4), the hypotheses at one centralizer, both coefficient arguments, transfer to classes and all consequences. |
| dependency | [Determinant convention](../audits/literature/Luc22/Yin_U001.md#luc22-kernel-removed-determinant) | Logarithm integrated over strictly positive singular values. |
| dependency | [Central coefficients](Yin_C_A0450_v1.md#statement) | Diagonal tests on direct powers for the passage to arbitrary complex matrices. |
| dependency | [Subgroup inclusion](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Preservation of spectral measures by right cosets. |
| dependency | [Field extension](Yin_C_A0159_v1.md#transporting-inner-inverses-between-coefficient-fields) | Multiplication matrices for a finite separable extension in the second argument. |
| dependency | [Sofic approximations](../audits/literature/JZ19/Yin_U001.md#rank-and-approximation-definitions) | Markings, finite permutation convention and complex rank invariance under coefficient embeddings, Corollary 1.7 on journal p. 471 for the alternative argument. |
| dependency | [Finite index](Yin_C_A0419_v1.md#traces-against-a-fixed-unitary) | Pairing with a centralizing element in the finite-index coset representation. |
| dependency | [Central ranks](Yin_C_A0409_v1.md#central-supports-and-dimension-differences) | Formula (7) for coordinate images and the central gap argument. |
| dependency | [Rank closure](Yin_C_A0417_v1.md#operations-and-limits) | Projection approximation in rank and closedness at finite denominator. |
| dependency | [Constancy](Yin_C_A0417_v1.md#center-valued-comparison) | The deduction of equality of denominator and nilpotence index once all the center-valued ranks are constant. |
| dependency | [Block criterion](Yin_C_A0412_v1.md#a-test-on-matrices-over-the-original-group-ring) | Finiteness of the torsion subgroup of the finite conjugacy center at finite denominator and recovery of all central projections. |
| dependency | [Rank groups](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) | Semisimple Artinian structure, matrix size and generation by projection traces. |
| support | [Sofic determinant bound](Yin_C_A0347_v7.md#statement) | Established bound used for sofic groups, also proved directly in this argument. |
| support | [Comparison with center-valued Atiyah](../audits/literature/KLS17/Yin_U001.md#precise-coefficient-approximation-and-finite-subgroup-lifting) | The distinction between support and the arithmetic lattice. |
| support | [Scope of determinant assumptions](Yin_C_A0434_v1.md#statement) | Construction of determinants below one over torsion-free groups under the stated external input. |

### Decision reviewed-determinants-and-center

| Field | Value |
| --- | --- |
| date | 2026-12-13T07:39 |
| status | proved |
| reason | The independent review verifies the logarithmic identity, coefficient transfer by both methods, and the precise finite-denominator and deletion consequences. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Center-valued Fourier support, denominators, nilpotence index and closure equality under the hypotheses on powers, including all sofic groups. |
| argument | [Argument](#argument) | Whole proof, determinant identity (4), the hypotheses at one centralizer, both coefficient arguments, transfer to classes and all consequences. |
| dependency | [Determinant convention](../audits/literature/Luc22/Yin_U001.md#luc22-kernel-removed-determinant) | Logarithm integrated over strictly positive singular values. |
| dependency | [Central coefficients](Yin_C_A0450_v1.md#statement) | Diagonal tests on direct powers for the passage to arbitrary complex matrices. |
| dependency | [Subgroup inclusion](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Preservation of spectral measures by right cosets. |
| dependency | [Field extension](Yin_C_A0159_v1.md#transporting-inner-inverses-between-coefficient-fields) | Multiplication matrices for a finite separable extension in the second argument. |
| dependency | [Sofic approximations](../audits/literature/JZ19/Yin_U001.md#rank-and-approximation-definitions) | Markings, finite permutation convention and complex rank invariance under coefficient embeddings, Corollary 1.7 on journal p. 471 for the alternative argument. |
| dependency | [Finite index](Yin_C_A0419_v1.md#traces-against-a-fixed-unitary) | Pairing with a centralizing element in the finite-index coset representation. |
| dependency | [Central ranks](Yin_C_A0409_v1.md#central-supports-and-dimension-differences) | Formula (7) for coordinate images and the central gap argument. |
| dependency | [Rank closure](Yin_C_A0417_v1.md#operations-and-limits) | Projection approximation in rank and closedness at finite denominator. |
| dependency | [Constancy](Yin_C_A0417_v1.md#center-valued-comparison) | The deduction of equality of denominator and nilpotence index once all the center-valued ranks are constant. |
| dependency | [Block criterion](Yin_C_A0412_v1.md#a-test-on-matrices-over-the-original-group-ring) | Finiteness of the torsion subgroup of the finite conjugacy center at finite denominator and recovery of all central projections. |
| dependency | [Rank groups](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) | Semisimple Artinian structure, matrix size and generation by projection traces. |
| support | [Sofic determinant bound](Yin_C_A0347_v7.md#statement) | Established bound used for sofic groups, also proved directly in this argument. |
| support | [Comparison with center-valued Atiyah](../audits/literature/KLS17/Yin_U001.md#precise-coefficient-approximation-and-finite-subgroup-lifting) | The distinction between support and the arithmetic lattice. |
| support | [Scope of determinant assumptions](Yin_C_A0434_v1.md#statement) | Construction of determinants below one over torsion-free groups under the stated external input. |
| dependency | [Unrestricted equation](Yin_C_A0131_v1.md#which-rationality-is-detected) | Closure equality gives the full test on the finitely generated torsion-free groups in the statement. |
| review | [Whole independent finding](../audits/reviews/Yin_R_A0393_v1.md#determinants-and-center) | All assertions, both proofs of the coefficient step, all external input uses and the passage to the rank closure. |

## Current assessment

[Selected decision](#decision-reviewed-determinants-and-center)

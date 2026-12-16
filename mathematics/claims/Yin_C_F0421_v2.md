---
author: Yin
---

# Alignment and odd vertical dimension at the achieved singular scale

<a id="statement"></a>
## Accurate graph comparison and an algebraic channel choice

Take the [alignment setting](Yin_C_F0421_v1.md#statement), with (L-off), (D-trunc), initial sites including all diagonals larger than one in absolute value, and the same fixed channel bounds and countably many possible specifications.
In one such specification write
\[
       M=1+\sum_j B_j\otimes W_j,\qquad K_j=S B_j=\sigma_j B_j^{\mathsf T}S,
                              \qquad S^{\mathsf T}=\tau S .
\]
Fix \(a>0\) and a positive random variable \(\theta\) for each specification at each size.
It may depend on all data.
Use only its prescribed joint law in preparing the site construction.
Suppose each specification includes a fixed choice of equations satisfying the [channel condition below](#canonical).
It is always possible to split bounded patches to meet this condition.

From every subsequence one can extract another and make a common choice of reserved sites \(A\) and eliminated sites \(T\) by [the construction with additional directions](Yin_C_F0419_v1.md#statement).
The choice is independent of any planar level used for the coefficients when the original lists and inputs are independent of that level.
Put \(O=T^c\), and take \(I=O\) or delete from \(O\) a bounded number of deterministic sites which are required on the tested event to be outside \(A\cup T\).
Write
\[
           L=M_{O,O}-M_{O,T}M_{T,T}^{-1}M_{T,O} .
\]
Use primes for conjugation by an arbitrary deterministic diagonal unitary \(U\) on sites, with adjoint on the left, and hats for the fixed gauge from [the first active color](Yin_C_F0412_v2.md#gauge).
Use \(A'=S L'_{I,I}\) and \(E_j'=W_j'-\sigma_j W_j'{}^{\mathsf T}\).

On any further subsequence take any deterministic \(r_n=o(n)\), \(p_n\ge1\) with \(\log p_n=o(n)\).
Require invertibility of the eliminated block and \(\theta\le e^{-an}\).
Test for channel matrices \(R,G\), vectors \(y,z\) on \(I\), and \(F\subset I\), \(|F|\le r_n\), with
\[
 \begin{split}
       \|y\|=1,\qquad\|z\|,\|R^{\pm1}\|,\|G^{\pm1}\|&\le p_n,\\
       \|A'y\|+\|A'{}^{\mathsf T}z\|+\|\pi_{I\setminus F}(y-Rz)\|
                      +\max_j\|K_j R-GK_j\|&\le\theta,                  \tag{1}\\
       \nu_\theta\left((G^{-1} S R-S)\otimes 1_n+
                                 \sum_j K_j\otimes E'_j\right)&\le r_n .
 \end{split}
\]
Here \(\nu_t\) counts singular values strictly above \(t\).
The last test uses all sites.
The conclusions are on this event for each fixed specification, meaning up to probability tending to zero in intersection with the event.

For \(\tau=1\) the event has probability tending to zero.
For \(\tau=-1\) the graph of \(C\widehat L_{I,I}\) on the ordinary restriction has distance at most \(\theta e^{o(n)}\) from a maximal isotropic space of odd vertical dimension in the [projection and bilinear form convention](Yin_C_F0421_v1.md#statement).
The channel matrix \(C\) is a fixed rational formula in \(S,B_j\) and real scalar shifts \(d_j\) computed from diagonals and deterministic data alone.
It has bounded norm and inverse norm for small shifts, which tend to zero in probability.
The same distance conclusion holds for \(C\widehat L\) on \(O\) if the deterministic deleted sites erase squared Hilbert--Schmidt norm \(o(1)\) in probability from an orthonormal frame of the [physical correction space](#ordinary) there.
Such sites can be used in the [ordinary deletion list](Yin_C_F0418_v2.md#preparation).
All \(o(n)\) terms in the exponents may use deterministic rates for each test sequence.

<a id="canonical"></a>
## A fixed square subsystem

For real shifts \(d_j\) put \(D=S+\sum_j d_jK_j,\ \widetilde D=S+\sum_j\sigma_j d_jK_j\).
Use the linear equations in channel pairs \((R_*,G_*)\)
\[
                 K_j R_*=G_* K_j,\qquad D R_*=G_*\widetilde D .         \tag{2}
\]
At \(d=0\) their common kernel consists of scalar multiples of \((1_q,1_q)\) by irreducibility, as in [the channel choice by a singular space](Yin_C_F0413_v1.md#canonical).
Select \(2q^2-1\) scalar equations so that adjoining \((R_*)_{11}=1\) gives an invertible square system there.
Require its inverse uniformly bounded at zero.
The selection can be fixed on countably many patches by testing the finitely many determinants and exhausting by positive lower bounds.
For sufficiently small \(d\) use the solution of these selected equations with the normalization.
It converges uniformly to \((1_q,1_q)\) as \(d\to0\).
Average with \((G_*^{\mathsf T},R_*^{\mathsf T})\) and use \(R_*,G_*\) henceforth for this averaged pair.
Set
\[
                            C=G_*^{-1}S .                              \tag{3}
\]
Thus \(R_*=G_*^{\mathsf T}\), and all norms and inverse norms are bounded.
The formula uses just rational operations, without complex conjugation of any coefficient.
On failure of the small-shift bound the rational expression need not be used.
Set \(C=S\) there for probability tests.

<a id="preparation"></a>
## Applying the relative defect estimates

For each specification apply the [common space result at the random threshold](Yin_C_F0412_v2.md#statement) on the full inputs.
Use its deterministic sites \(I_0\), gauge \(\widehat U\), endpoint set \(P\), real shifts \(d_j\), median matrices \(A_j\) and space \(\mathcal L\).
Include \(I_0\) among the initial sites, extend \(\mathcal L\) by zero, and use \(\widehat U\mathcal L,P,\widehat U^2\) in the three lists of the reserved row construction.
As in [the simultaneous preparation](Yin_C_F0421_v1.md#preparation), take initial unions sufficiently slowly and finite sums and unions up to each list index.
The memberships needed on the reserved rows use individual edge tests.
The construction has the same compatibility with the earlier elimination and restoration estimates.
It does not observe \(\theta\).

Write \(O_*(\theta)\) for errors of norm at most \(\theta e^{o(n)}\), allowing a finite number of subexponential factors.
Use all assertions on (1) up to events of vanishing probability.
The common space result gives, with \(\Gamma=\widehat U^*U\), a unit scalar \(\lambda\) with \(\Gamma_{ii}^2=\lambda+O_*(\theta)\) outside \(o(n)\) sites.
Take \(\widehat y=\Gamma y\) and \(\widehat z=\lambda\bar\Gamma z\) on \(I\), increasing \(F\) by those exceptional sites.
As in [the gauge transfer](Yin_C_F0421_v1.md#gauge) both residuals transfer exactly, and the alignment outside \(F\) has error \(O_*(\theta)\).
The shift estimate for \(H=G^{-1} S R-S\) in the common space result gives
\[
                           DR-G\widetilde D=O_*(\theta)
\]
using \(K_j R-G K_j=O_*(\theta)\).

Consequently the original channel pair differs from its first entry \(R_{11}\) times the solution of the selected square system before averaging by \(O_*(\theta)\), by bounded inversion.
The scalar and its reciprocal are subexponentially bounded since \(\|R^{-1}\|\le p_n\).
The normalized solution thus satisfies **all** of (2) within \(O_*(\theta)\).
The same is true of its transposed interchange because \(D^{\mathsf T}=\tau\widetilde D,\ K_j^{\mathsf T}=\tau\sigma_jK_j\).
The interchanged pair is within \(O_*(\theta)\) of a scalar multiple of the normalized solution, using the square system again.
The scalar is \(1+O_*(\theta)\).
Indeed it tends to one since the pair tends to the identity pair, and applying the interchange twice shows its square is \(1+O_*(\theta)\).
Thus the averaging costs \(O_*(\theta)\).

Absorb \(R_{11}\) into \(\widehat z\) and set \(z_0=G_*^{\mathsf T}\widehat z\).
By (3),
\[
     \|C\widehat L_{I,I}\widehat y\|+
       \|(C\widehat L_{I,I})^{\mathsf T}z_0\|+
          \|\pi_{I\setminus F}(\widehat y-z_0)\|=O_*(\theta).            \tag{4}
\]
This is exact multiplication in the residuals, with no approximation to the eliminated inverse.

<a id="ordinary"></a>
## An approximation on all ordinary sites

On \(O\) let \(P_1=C\widehat M_{O,O}\) and \(P_0=(P_1+\tau P_1^{\mathsf T})/2\).
Use
\[
    \mathcal D=\mathbb C^q\otimes\left(
      \pi_O\mathcal L+\mathbb C^{P\cap O}
          +\sum_j(\operatorname{ran}\widehat X_{j,O,T}
                          +\operatorname{ran}\overline{\widehat X}_{j,O,T})\right)
\]
with \(X_j\) the zero-diagonal parts.
This is the promised correction space.
It is conjugation invariant and is contained, after return from the hatted coordinates, in [the permitted output space](Yin_C_F0419_v1.md#statement).
Its dimension is \(o(n)\) in probability.

The [ordinary square calculation](Yin_C_F0421_v1.md#channel) gives
\[
 \begin{split}
     P_1-P_0
       &=\frac12 G_*^{-1}
           \sum_j K_j\otimes(\widehat E_j-(1-\sigma_j)d_j1_n)_{O,O}
                    +O_*(\theta)\\
       &=R_0+E,\qquad \|E\|=O_*(\theta).                               \tag{5}
 \end{split}
\]
For the first equality use the residuals of (2) and the polynomial bound on the ordinary inputs, from the bounded diagonals there and the off-diagonal second moments.
For the second replace the hatted defects by medians plus their diagonals, using true values on the recorded edges.
The cutoff is at most \(n^{12}\theta\).
By (3) of the common space result, projection of the recorded sum outside \(\mathcal D\) on the left has norm \(O_*(\theta)\).
This also holds on the right since \(P_1-P_0\) has exact transpose sign \(-\tau\).
Take \(R_0\) by projecting the recorded expression on both sides into \(\mathcal D\).
It has polynomial norm on the stated events.
In particular the scalar \(\theta\) itself was not used to form \(R_0\).

Write
\[
        C\widehat L=P_0+H_0+E,\qquad
        H_0=R_0-C\widehat M_{O,T}\widehat M_{T,T}^{-1}\widehat M_{T,O}.
\]
Both ranges of \(H_0,H_0^*\) lie in \(\mathcal D\) by Hermitian reflection.
The matrix \(H_0\) is determined by the [permitted records](Yin_C_F0420_v1.md#data) and revealed edges, without a norm restriction.
Use the restricted operators on \(I\) below, writing \(\mathcal D_I=\pi_I\mathcal D\).
As in [the graph tests with deletions](Yin_C_F0421_v1.md#extension), freeze all edges touching the bounded list of deleted sites and use the same spread and restoration tests.
The reveal rule for the remaining entries is unchanged.

By (4)–(5), \(\widehat M_{I,I}(\widehat y-z_0)\) is within \(O_*(\theta)\) of \(\mathcal D_I\), using the sign of \(P_0\), conjugation invariance and bounded inversion of \(C\).
In fact
\[
                             \|\widehat y-z_0\|=O_*(\theta).            \tag{6}
\]
For any fixed \(\epsilon>0\), on a violation at \(\theta e^{\epsilon n}\) divide by the norm of the difference.
The unit vector has residual at most \(e^{-\epsilon n/2}\) modulo the allowed space and its norm off the \(o(n)\) exceptional sites is at most the same.
The width-one spread test at detection exponent \(\epsilon/4\) excludes this with probability tending to one.
The ordinary diagonal hypotheses hold by truncation and the original choices of \(T\).
A slowly decreasing \(\epsilon\) gives (6).

<a id="pairing"></a>
## Testing the largest singular value of the graph pairing

With the notation of [the common pair conclusion](Yin_C_F0420_v1.md#statement), (4)–(6) imply its hypothesis (4) with errors \(O_*(\theta)\), using \(H_0,P_0\) on \(I\).
This excludes \(\tau=1\).
For \(\tau=-1\), \(q\) is even.
Write
\[
              \mathcal G=\operatorname{graph}((H_0)_{I,I}|_{\mathcal D_I}),
             \qquad J(x,v)=(\bar v,\bar x),\qquad
                           d=\|\pi_{\mathcal G}J|_{\mathcal G}\| .
\]
The ordinary bounds for \(P_0=C\widehat M_{O,O}-R_0-E\) have exactly the form needed there, with the error allowed to depend on the sample.
We already know that \(d\le e^{-a n/8}\) and the full polar extension has odd vertical dimension, taking exponent \(a/2\) in that conclusion.

We claim \(d=O_*(\theta)\).
Fix \(\epsilon>0\) and suppose \(d>\theta e^{\epsilon n}\).
Apply the [isotropic extension construction](Yin_C_F0420_v1.md#extension) at the cutoff
\[
                            \xi=\min(e^{-a n/8},d/2).
\]
Unlike a cutoff computed from the achieved residual, this choice uses only the recorded graph.
Define it arbitrarily by a positive default when \(d=0\) and work on the tested event.
The small singular space \(W\) of the pairing up to \(\xi\) has dimension strictly below \(\dim\mathcal G\).
The pair \((\widehat y,-P_0\widehat y)\), using the restricted \(P_0\), has norm \(e^{o(n)}\) or less and lies within \(O_*(\theta)\) of both graphs extended by zero on \(\mathcal D_I^\perp\).
Indeed use \(\widehat y,z_0\) for their respective inputs and (4)–(6), without applying \(H_0\) to a difference.
The [projection argument](Yin_C_F0420_v1.md#relation) places the first projection on the graph, in its \(\mathcal D_I\oplus\mathcal D_I\) component, within \(O_*(\theta)/\xi\) of \(W\).
This is exponentially small at a fixed rate, since
\[
                       \theta/\xi\le e^{-7a n/8}+2e^{-\epsilon n}.
\]
The polar modification costs \(O(\xi)e^{o(n)}\), also exponentially small.
Thus an isotropic extension of the modified \(W\) gives a pair exponentially close to \((\widehat y,-P_0\widehat y)\) on the extended relation.
Choose the vertical parity making the [bounded skew border](Yin_C_F0420_v1.md#relation) even, which is possible precisely because there is a spare direction.
All choices use the permitted data, including the new cutoff.
The bordered matrix has an exponentially small first singular value by the pair estimate in that construction.
This contradicts the even case of (2)–(3) of the common pair conclusion up to probability tending to zero.
Letting \(\epsilon\downarrow0\) sufficiently slowly proves the claim.

The polar frame from the full graph is within \(O(d)\) in norm of the original orthonormal frame by the Gram matrix estimate of the isotropic extension.
Hence the distance to its isotropic space of odd vertical dimension is \(O_*(\theta)\), preserving the parity already determined using the fixed cutoff.
Extend by zero on \(\mathcal D_I^\perp\).
Adding the skew part by the shear \((x,v)\mapsto(x,v+P_0x)\) and then adding the error in (5) costs at most \(O_*(\theta)\) in distance.
For the full ordinary assertion first use [the real extension of restriction](Yin_C_F0418_v2.md#return) on the graph of \((H_0)_{I,I}\).
The asserted frame erasure gives restriction with least singular value at least \(1/2\) on \(\mathcal D\).
The real change of coordinates on the two copies and its inverse have bounded norms, so preserve the same error estimate as well as parity.
Now add \(P_0\) and \(E\) on \(O\).
This proves both assertions.

## Current assessment

[Selected decision](#decision-relative-reviewed)

## Assessment history

### Decision relative-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T18:05 |
| status | open |
| reason | The channel normalization uses a square subsystem. Cutting the pairing at half its norm provides a test independent of the achieved random threshold and preserves the relative accuracy. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Relative graph condition](#statement) | Both signs, uniform formulas and transfer to all ordinary sites. |
| argument | [Subsystem](#canonical) | Full proof starting with the rational channel choice. |
| support | [Preparation](#preparation) | Common extra spaces, rotation and residuals. |
| support | [Ordinary square](#ordinary) | Relative defect estimates with a recorded correction. |
| support | [Largest pairing](#pairing) | Data-dependent cutoff and exact choice of parity. |
| dependency | [Alignment](Yin_C_F0421_v1.md#statement) | Setting, common specifications and graph convention. |
| dependency | [Reserved rows](Yin_C_F0419_v1.md#statement) | Permitted lists, spread and compatibility. |
| dependency | [Physical gauge](Yin_C_F0412_v2.md#gauge) | Dependence only on the first active color and its sign. |
| dependency | [Deletion list](Yin_C_F0418_v2.md#preparation) | Frame cost for deterministic sites. |
| dependency | [Channel kernel](Yin_C_F0413_v1.md#canonical) | Scalar commutant and transpose signs. |
| dependency | [Random scale](Yin_C_F0412_v2.md#statement) | All witnesses, hatted coordinates, records, space and shifts. |
| dependency | [Previous lists](Yin_C_F0421_v1.md#preparation) | Combining countably many choices. |
| dependency | [Rotation](Yin_C_F0421_v1.md#gauge) | Exact residual change and loss only on exceptional sites. |
| dependency | [Square](Yin_C_F0421_v1.md#channel) | Shifted identity and ordinary compression. |
| dependency | [Sparse records](Yin_C_F0420_v1.md#data) | Information permitted in the border. |
| dependency | [Deletions](Yin_C_F0421_v1.md#extension) | Fixed removed sites and unchanged conditioning. |
| dependency | [Common pair](Yin_C_F0420_v1.md#statement) | Symmetric exclusion, even skew exclusion and initial parity. |
| dependency | [Extension](Yin_C_F0420_v1.md#extension) | Pairing distance, polar frame and the two choices of vertical parity. |
| dependency | [Skew realization](Yin_C_F0420_v1.md#relation) | Projection onto small singular space and bounded border. |
| dependency | [Real change](Yin_C_F0418_v2.md#return) | Undoing restriction with controlled graph distance. |

### Decision relative-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T18:12 |
| status | proved |
| reason | The normalized solution of the selected system is stable under transpose averaging. Independent inspection confirms the measured cutoff, the use of a spare direction and the relative comparison on the full ordinary square. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Relative graph condition](#statement) | Both signs, uniform formulas and transfer to all ordinary sites. |
| argument | [Subsystem](#canonical) | Full proof starting with the rational channel choice. |
| support | [Preparation](#preparation) | Common extra spaces, rotation and residuals. |
| support | [Ordinary square](#ordinary) | Relative defect estimates with a recorded correction. |
| support | [Largest pairing](#pairing) | Data-dependent cutoff and exact choice of parity. |
| dependency | [Alignment](Yin_C_F0421_v1.md#statement) | Setting, common specifications and graph convention. |
| dependency | [Reserved rows](Yin_C_F0419_v1.md#statement) | Permitted lists, spread and compatibility. |
| dependency | [Physical gauge](Yin_C_F0412_v2.md#gauge) | Dependence only on the first active color and its sign. |
| dependency | [Deletion list](Yin_C_F0418_v2.md#preparation) | Frame cost for deterministic sites. |
| dependency | [Channel kernel](Yin_C_F0413_v1.md#canonical) | Scalar commutant and transpose signs. |
| dependency | [Random scale](Yin_C_F0412_v2.md#statement) | All witnesses, hatted coordinates, records, space and shifts. |
| dependency | [Previous lists](Yin_C_F0421_v1.md#preparation) | Combining countably many choices. |
| dependency | [Rotation](Yin_C_F0421_v1.md#gauge) | Exact residual change and loss only on exceptional sites. |
| dependency | [Square](Yin_C_F0421_v1.md#channel) | Shifted identity and ordinary compression. |
| dependency | [Sparse records](Yin_C_F0420_v1.md#data) | Information permitted in the border. |
| dependency | [Deletions](Yin_C_F0421_v1.md#extension) | Fixed removed sites and unchanged conditioning. |
| dependency | [Common pair](Yin_C_F0420_v1.md#statement) | Symmetric exclusion, even skew exclusion and initial parity. |
| dependency | [Extension](Yin_C_F0420_v1.md#extension) | Pairing distance, polar frame and the two choices of vertical parity. |
| dependency | [Skew realization](Yin_C_F0420_v1.md#relation) | Projection onto small singular space and bounded border. |
| dependency | [Real change](Yin_C_F0418_v2.md#return) | Undoing restriction with controlled graph distance. |
| review | [Independent review](../audits/reviews/Yin_R_F0425_v2.md#finding) | Rational choice of channels, conditional data and odd vertical dimension at the achieved threshold. |

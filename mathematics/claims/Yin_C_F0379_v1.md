---
author: Yin
---

# Rank-two alternating pencils and the central logarithm of a free commutator

<a id="statement"></a>
## Finite and free reduction

Let \(X,Y\) be any pair of equally sized Hermitian matrices or selfadjoint elements of a finite tracial von Neumann algebra with normalized trace \(\tau\).
For \(c\in\mathbb R\setminus\{0\}\) put
\[
 K_c=\begin{pmatrix}0&cI&-Y\\-cI&0&X\\Y&-X&0\end{pmatrix},
       \qquad H_c=iK_c,\qquad S=YX-XY.
\]
At physical size \(N\),
\[
 \frac1{3N}\log|\det H_c|
      =\frac13\left(\log|c|+\frac1N\log|\det S|\right).
\]
The same identity holds for the normalized free logarithms, including a zero determinant in the extended sense.
In particular for free standard semicirculars \(s_1,s_2\) one has
\[
                 \log\Delta_\tau(s_1s_2-s_2s_1)=\log2-1 .
\]
The [scalar prescribed-point problem](../tasks/Yin_T_F0014_v1.md#contract) at zero for \(XY-YX\) is thus exactly the [three-channel affine problem](../tasks/Yin_T_F0013_v1.md#contract) for \(H_c\) at zero on the same input.
The identity does not require the two raw colors to have a symmetry or a density, or to be independent within or across sizes.
The numerical free value uses the stated semicircular law.

<a id="argument"></a>
## The constant pivot and its normalization

The inverse of the upper-left \(2\)-channel block \(D=\left(\begin{smallmatrix}0&cI\\-cI&0\end{smallmatrix}\right)\) is \(\left(\begin{smallmatrix}0&-I/c\\I/c&0\end{smallmatrix}\right)\).
The bottom row \((Y,-X)\) times \(D^{-1}\) times the right column \((-Y,X)^{\mathsf T}\), interpreted as the two displayed block entries, equals \((XY-YX)/c\).
The Schur complement at the pivot is therefore \(S/c\).
Block triangular elimination gives the finite identity since \(|\det D|=|c|^{2N}\).
In the tracial algebra the two unipotent triangular elimination matrices have Fuglede--Kadison determinant one, by triangularity or their logarithms being strictly triangular nilpotents.
Multiplicativity and the trace weights \(2/3,1/3\) of the diagonal blocks give exactly the same identity.
Multiplication by \(i\) or changing the sign of the commutator does not change any determinant modulus.

<a id="root"></a>
## The two-color physical Dyson solution at zero

Let \(X=s_1,Y=s_2\) and view \(H_c=h+\sum A_j s_j\) with Hermitian channel coefficients.
On channel matrices partitioned into two and one coordinates the covariance and drift are
\[
 \mathcal S\begin{pmatrix}P&x\\y^{\mathsf T}&z\end{pmatrix}
  =\begin{pmatrix} z I_2&-y\\-x^{\mathsf T}&\operatorname{Tr}P\end{pmatrix},
       \qquad h_2=ic\begin{pmatrix}0&1\\-1&0\end{pmatrix},
       \qquad h=\operatorname{diag}(h_2,0).
\]
This follows from the two Hermitian coefficient blocks with upper-right vectors \(i e_1,i e_2\), up to signs and order.
For \(\eta>0\) the physical partial resolvent \(M=(\operatorname{id}\otimes\tau)((H_c-i\eta)^{-1})\) solves \(M=(h-i\eta-\mathcal S[M])^{-1}\) by the semicircular Wick recursion and has the unique positive imaginary part solution as in the [finite Dyson argument](Yin_C_F0356_v8.md#algebraic).
Use \(z=i d_\eta\) in its lower diagonal position and set
\[
   P_\eta=(h_2-i(\eta+d_\eta)I)^{-1},\qquad
   1=\eta d_\eta+
       \frac{2d_\eta(\eta+d_\eta)}{c^2+(\eta+d_\eta)^2}.
\]
A positive solution exists by continuity since the right side is zero at \(d=0\) and diverges as \(d\to\infty\) for each fixed \(\eta>0\).
The resulting block-diagonal matrix has strictly positive imaginary part, so it equals the physical root.
As \(\eta\downarrow0\) its lower parameter cannot diverge, since the nonnegative second term would tend to two, nor can a subsequence tend to zero.
Every positive limit must solve \(2d^2/(c^2+d^2)=1\), hence \(d=|c|\).
Thus \(M_0=\operatorname{diag}(P_0,i|c|)\), \(P_0=(h_2+i|c|I)/(2c^2)\), and \(\operatorname{Im}M_0>0\).

For isolation the homogeneous linearized null equation is \(U=M_0\mathcal S[U]M_0\).
On its diagonal blocks \(U_{22}^{\rm bottom}=z'\) produces top block \(z'P_0^2\) and hence \(z'=(i|c|)^2 z'\operatorname{Tr}(P_0^2)=0\), since that trace vanishes.
The upper-right column \(x\) and transposed lower-left column \(y\) satisfy \(x=-i|c|P_0 y,\ y=-i|c|P_0^{\mathsf T}x\).
As \(P_0P_0^{\mathsf T}=-I/(2c^2)\), composing gives \(x=x/2\), then \(y=0\).
The complex Jacobian is invertible, giving an isolated physical root.
In the diagonal notation here the bottom block is the last scalar channel.

<a id="value"></a>
## Evaluation of the logarithm

For \(w\) in the upper half-plane let \(M(w)\) be the physical partial resolvent and \(U(w)=(\operatorname{tr}_3\otimes\tau)\log|H_c-w|\).
Then
\[
  3U(w)=-\log|\det M(w)|+
                 \tfrac12\operatorname{Re}\operatorname{Tr}(\mathcal S[M(w)]M(w)).
\]
Indeed on any analytic logarithm branch the complex derivative of the expression before taking its real part is \(-\operatorname{Tr} M(w)\).
To see this differentiate \(M^{-1}=h-w-\mathcal S[M]\), obtaining \(\operatorname{Tr}(M^{-1}M')=\operatorname{Tr}M+\operatorname{Tr}(\mathcal S[M]M')\), where selfadjointness of the channel coefficients gives the trace bilinear symmetry of \(\mathcal S\).
The free spectral integral \(3\int\log(t-w)\,d\mu_{H_c}(t)\) has the same derivative.
Their real parts agree at infinity up to \(o(1)\), since \(M(w)=-w^{-1}I+O(|w|^{-2})\) on the positive imaginary axis.
This fixes the additive constant in the whole half-plane.
At zero, \(|\det M_0|=1/(2|c|)\) and \(\operatorname{Tr}(\mathcal S[M_0]M_0)=2(i|c|)\operatorname{Tr}P_0=-2\).
The real spectral logarithms at \(i\eta\) decrease to the ordinary one as \(\eta\downarrow0\); subtracting a uniform upper bound allows monotone convergence because the free operator is bounded.
It follows that \(3U(0)=\log(2|c|)-1\), and the pivot identity gives the claimed scalar value.

If the pair consists of overlapping real linear forms in independent standard semicirculars with positive definite real covariance \(C_2\), whitening by \(C_2^{-1/2}\) gives a free standard semicircular pair.
The commutator of two linear forms in a pair is the determinant of their scalar coefficient change times the old commutator.
Thus the free logarithm is \(\log2-1+\tfrac12\log\det C_2\); adding scalar constants to either form leaves it unchanged.
For finite *real symmetric* pairs the scalar commutator is real alternating and its ordinary determinant vanishes at every odd physical size.
The exact pivot and free calculation do not bound its even-dimensional bottom singular values.

## Current assessment
[Selected decision](#decision-commutator-pivot-reviewed)

## Assessment history

### Decision commutator-pivot-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T20:14 |
| status | open |
| reason | Constant block elimination identifies the central commutator determinant, and the rank-two axial Dyson equation evaluates its finite free logarithm. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Exact reduction](#statement) | Finite and tracial pivot identity, standard free commutator value and the scope of the prescribed-point reduction. |
| argument | [Physical Schur complement](#argument) | Constant invertible pivot, sign and exact channel trace factor. |
| support | [Physical boundary value](#root) | Two-axis covariance, positive branch, complex isolation and root at zero. |
| support | [Free logarithm](#value) | Trace potential, normalization at infinity, covariance correction and real odd-size zeros. |

### Decision commutator-pivot-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-01T20:17 |
| status | proved |
| reason | The constant pivot gives the exact physical and tracial determinant reduction. The isolated Dyson root computes the central free commutator logarithm. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Central commutator and rank-two pencil](#statement) | Schur identity including singular values of the determinant, standard free value and equivalent prescribed-point tasks. |
| argument | [Constant pivot](#argument) | Schur sign, ordinary determinant, unipotent tracial factors and channel trace weights. |
| support | [Free root and logarithm](#value) | Semicircular trace potential, value at zero and the real covariance change. |
| review | [Independent whole-proof review](../audits/reviews/Yin_R_F0385_v1.md#central-commutator) | Both identities, complex Jacobian, normalization at infinity and real odd-dimensional scope. |

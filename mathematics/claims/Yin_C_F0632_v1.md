---
author: Yin
---

# Detecting contributions to a common perturbation through multiplicity spaces

<a id="statement"></a>
<a id="target"></a>
## A logarithmic cutoff for all the nonconstant types together

Consider the [Moore–Penrose question in Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) under (L-off), (D-trunc) and arbitrary coupling across sizes.
Use the [affine realization, notation and hypotheses of the common perturbation comparison](Yin_C_F0628_v1.md#statement), in particular the injectivity of \(Q(s)\).
Use the [choice of the flag giving the common matrix units](Yin_C_F0628_v1.md#units).
We extend the [logarithmic cutoff for a single strict block](Yin_C_F0623_v1.md#statement).
It allows arbitrary extensions between the factors and a growing nullity.

Use the [ordinary sites](Yin_C_F0502_v1.md#ordinary) with the schedule specified [below](#sources), and start with
\[
 E_0=\mathbb C^T+\mathcal K+\mathcal L,\qquad X_a=Y_a=E_0^{p_a},
\]
where \(\mathcal K,\mathcal L\) are the sums of physical channel images of \(\ker Q,\ker Q^*\), respectively.
For (1) allow all the further enlargements \(E\supseteq E_0,\ X_a,Y_a\supseteq E^{p_a}\) of the common comparison, with the same single-copy spaces on equivalent copies, chosen independently of the level.
For \(Z=\iota^*(U_M N_z V_M)^{-1}\kappa\) use the common coordinates of that comparison on the complements, and write \(K_r\) for the common determinant maximum with the same rank limit \(r\) on every type.
Thus, with \(\mathcal D(F)=\bigoplus_a I_{m_a}\otimes F_a\),
\[
 K_r(Z)=\max_{\|F_a\|\le1,\ \operatorname{rank}F_a\le r}
                       |\det(I+\mathcal D(F)Z)|.
\]
For some fixed \(C_*\), put \(L_n=\lceil C_*\log n\rceil\).
The conclusion is that for every choice of widths \(\mathbf r\) satisfying (1) of the common perturbation comparison,
\[
             \frac{\log K_{\mathbf r}(Z)-\log K_{L_n}(Z)}{n}
                              \longrightarrow 0 .                     \tag{1}
\]
Convergence is almost sure in every finite local \(L^v\), \(v\ge1\), in planar area with maximum absolute error over sheets.
In particular (2) of that comparison holds with \(K_{L_n}\), and weak convergence is equivalent to vanishing local \(L^1\) oscillation of \(n^{-1}\log K_{L_n}\) after subtraction of its unit disk mean on one sheet choice.
There is also a [version with successive tests of bounded order](#bounded), retaining the signs of the pairings on the copies, and a [sufficient test on the initial inverse](#initial).
The rank limit in this remaining test is independent of the nullity.
For the empty list of types the maximum is one.

For a nonempty list write \(M=\sum_a m_a\) and use
\[
       P=\bigoplus_a P_a\otimes I,\qquad P_a\in {\rm GL}_{m_a}(\mathbb C),
       \qquad
       b_d(Z)=\inf_P s_d^\downarrow(P Z P^{-1}).
\]
The identities here have the sizes of the single-copy coordinate spaces, also when those spaces are replaced by Gaussian source spaces.
The infimum can use a different similarity for each sample, level and index.
The pointwise estimate giving (1) is
\[
 \log^+ b_d(Z)\le C\log(e n/d)+C_n\log^+(C m_n/d)+C,
 \qquad C_n m_n/n\longrightarrow0,\quad C_n=O(\log n),               \tag{2}
\]
for \(C_0\log n\le d\le n\), where \(m_n\) is the small-set threshold of the ordinary site construction.
Use zero padding for indices beyond the size.
The estimate holds almost surely eventually on every regular compact set off area tending to zero, uniformly on the retained levels and sheets.
The constants \(C_0,C_*\) need only depend on the fixed dimensions.
It suffices to prove (2) for the initial spaces \(X_a=Y_a=E_0^{p_a}\).
Indeed each further compression uses common isometries on the copies on either side, intertwining the respective similarities, and decreases each singular value for each \(P\).
In particular (2) will hold simultaneously for all these compressions, even those chosen after observing the array.
The proof uses the freedom to minimize separately at each index twice, in balancing the two observed frames and in reducing the rank of the perturbation.

<a id="argument"></a>
<a id="rank"></a>
## Reducing the rank without estimating the largest singular values

Suppose \(b_d(Z)<H\) with \(H\ge1\).
Then
\[
        K_r(Z)\le (6H)^{Mr} K_{\min(r,M(d-1))}(Z).                    \tag{3}
\]
In fact \(\mathcal D(F)\) commutes with the similarities, so the determinant is unchanged if \(Z\) is replaced by \(P Z P^{-1}=A+U V^*\), where \(\|A\|\le H\) and \(U,V\) have at most \(d-1\) columns.
For each admissible \(F\), the determinant with \(tF\) is a polynomial of degree at most \(Mr\) in \(t\), by the rank bound.
Its value in modulus at one is at most \((2H)^{Mr}\) times its maximum on \(|t|=1/(2H)\), by the maximum modulus principle for the reversed polynomial.

On that circle put \(D=\mathcal D(tF)\) and \(X=(I+D A)^{-1}D U\).
The determinant factors as
\[
                \det(I+D A)\det(I+V^* X).
\]
In type \(a\), restrict \(F_a\) on the right by the orthogonal projection onto the span of the columns of \(U-A X\) in all \(m_a\) copies, identified in one single-copy space.
The resulting \(F'_a\) has norm at most one and rank at most \(\min(r,m_a(d-1))\).
Since \(X=D(U-A X)=\mathcal D(tF')(U-A X)\), the second factor is the same for \(F'\).
For both perturbations the first factor has modulus between \(2^{-Mr}\) and \((3/2)^{Mr}\) by rank and the norm bound \(1/2\) on the product with \(A\).
This gives (3) without any estimate on \(U,V\) or on the condition number of \(P\).

<a id="balance"></a>
## A common pair surviving loss of columns

Let \(B\) be any square matrix on \(\bigoplus_a\mathbb C^{m_a}\otimes\mathbb C^s\).
Assume \(b_d(B)>2h\), with \(h>0\).
There are a similarity \(P\), a singular decomposition of \(PBP^{-1}\) restricted to the singular values above \(h\) with left and right isometries \(U_0,V_0\) and positive diagonal \(\Sigma\), and a diagonal contraction \(D_w\) such that, writing \(U=U_0D_w,\ V=V_0D_w\), the following holds.
For one type \(a\) there are vectors \(v_0,w_0\in\mathbb C^{m_a}\) with \(|w_0^*v_0|\ge1/2\) such that for every row \(\ell\) on that multiplicity space,
\[
 \begin{split}
    \|(\ell\otimes I) U_a R\|_{\rm HS}&\ge c\sqrt d\,|\ell v_0|,\\
    \|(\ell\otimes I) V_a R\|_{\rm HS}&\ge c\sqrt d\,|\ell w_0|.
 \end{split}                                                         \tag{4}
\]
Subscripts denote restriction to the type.
Each inequality holds for every isometry \(R\) into the column domain with range of codimension at most \(\lfloor\delta d\rfloor\), for constants \(c,\delta>0\) depending only on \(M\).
The two isometries can be chosen separately.

To see this minimize
\[
    \operatorname{Tr}\varphi(B'(B')^*/h^2),\qquad
    \varphi(x)=
    \begin{cases}
        0&0\le x\le1,\\
        \log x-1+x^{-1}&x>1
    \end{cases}
\]
on the closure of the similarity orbit.
Sublevels there are compact since \(\varphi\) tends to infinity.
This uses [minimization on an orbit closure](Yin_C_A0833_v1.md#uniformity-in-the-coefficients) with conjugation as the action.
At a minimizing \(B'\), vary by \(e^{tJ}B'e^{-tJ}\) with arbitrary Hermitian \(J=\bigoplus_a J_a\otimes I\).
Set \(f(x)=x\varphi'(x)\), which vanishes for \(x\le1\) and equals \(1-1/x\) above one.
The derivative is
\[
       2\operatorname{Tr} J\big(f(B'(B')^*/h^2)-f((B')^*B'/h^2)\big)=0.
\]
For this differentiation one can replace \(\varphi\) by a polynomial matching its values and first derivatives on the finite spectrum at zero variation.
The error in the trace is \(o(|t|)\) by the variational bound on eigenvalue changes, and cyclicity gives the displayed derivative for the polynomial.

Thus the two matrices inside the difference have equal unnormalized partial traces over the single-copy space in every diagonal block.
Their total traces are at least \(3d/4\) by the assumption on \(b_d\) and continuity of singular values.
For some \(a\) the common partial trace \(\Gamma\) has a unit eigenvector \(e\) of eigenvalue \(\lambda=\|\Gamma\|\ge3d/(4M)\).
Approximate \(B'\) by a genuine orbit point \(PBP^{-1}\) so that both partial traces in that type change in norm by at most \(\lambda/100\), possible by continuity of \(f\).
Use \(D_w=f(\Sigma^2/h^2)^{1/2}\).
The two new partial traces are those of \(U_a U_a^*,V_a V_a^*\).

We need a uniform estimate for rows with possibly large components in directions of small mass.
For \(W=U_a\) or \(V_a\), define
\[
     g(\ell)=\min_R\|(\ell\otimes I) W R\|_{\rm HS}
\]
over the restrictions in (4), equivalently using orthogonal projections of codimension at most \(k=\lfloor\delta d\rfloor\).
There is a single projection \(Q_W\) of codimension at most \(m_a k\) in the column domain with
\[
       \|(\ell\otimes I) W Q_W\|_{\rm HS}\le 2m_a g(\ell)
                              \qquad\text{for all }\ell .             \tag{5}
\]
Indeed use [the maximum determinant choice](Yin_C_F0570_v1.md#argument) on the rows with \(g(\ell)\le1,\ \|\ell\|\le N\).
Take a basis in this set with absolute determinant at least half the supremum, positive because the set contains a ball about zero.
Every row in the set has coefficients bounded by two in this basis, by replacement.
Intersect the ranges of minimizing projections for the basis rows.
On the intersection the norm for any row in the set is at most \(2m_a\).
Let \(N\) tend to infinity through a subsequence with convergent projections onto the intersections.
The limit has the indicated codimension bound, and scaling gives (5) also on \(g=0\).

The partial trace \(\Gamma_W\) of \(W Q_W W^*\) differs from that of \(W W^*\) by at most \(m_a k\) in norm, since the positive difference has trace at most \(m_a k\) by contraction.
Choose \(\delta=1/(100 M^2)\).
Then \(\|\Gamma_W-\Gamma\|\le\lambda/20\).
Use \(v_0=\Gamma_{U_a}e/\lambda,\ w_0=\Gamma_{V_a}e/\lambda\), each within \(1/20\) of \(e\).
The pairing follows, and
\[
        |\ell\Gamma_W e|^2
          \le (\ell\Gamma_W\ell^*)(e^*\Gamma_W e)
          \le 2\lambda (2m_a)^2 g(\ell)^2
\]
gives (4).

<a id="sources"></a>
## The equations with a common Gaussian source for each type

Use the [two ranges and deterministic stages of the ordinary site construction](Yin_C_F0502_v1.md#ordinary).
Write \(A_{\rm res}\) for its reserved interval and \(O=T^c\).
Take \(E=E_0\) and \(X_a=Y_a=E^{p_a}\) until the final determinant comparison.
For the first Gaussian test take \(s=\lfloor m_n/8\rfloor\) and include the first \(s\) sites in \(T\) before the ordinary enlargement.
We will use [a second test](#large) at larger indices without changing \(T\).
The [rank convergence for the denominator](Yin_C_F0477_v1.md#arrays) gives \(k_Q=\dim\ker Q=o(n)\) almost surely.
Take the stages late enough that \((k_Q+\log n)/m_n\rightarrow0\) almost surely, by the tail supremum argument of [the source construction](Yin_C_F0623_v1.md#certificates).
At each stage the deterministic upper bound on the number of large diagonal sites can be taken below \(m_n/4\) except with exponentially small failure, by the same concentration argument.
Thus the starting set fits that construction and \(|T|\le 2m_n\) eventually almost surely.
We have \(\dim E\le |T|+2q k_Q\le3m_n\) eventually.

Write \(p'=\sum_a m_a p_a\), and use the fully changed three-block pencil \(\widehat H\) of [the simultaneous channel construction](Yin_C_F0628_v1.md#actions).
Write \(J\) for injection of the \(p'\) active channels into its middle block, in the chosen coordinates on either side.
For each type \(a\), take two \(p_a n\)-by-\(s\) matrices \(S_{0a},T_{0a}\) with independent centered circular Gaussian entries of absolute second moment \(1/n\) on \(O\), and zeros on \(T\).
All draws before masking are independent of the arrays and independent between matrices.
Let
\[
 S_0=\bigoplus_a I_{m_a}\otimes S_{0a},\qquad
 T_0=\bigoplus_a I_{m_a}\otimes T_{0a}.
\]
Let \(\Pi_S\) project orthogonally onto the domain vectors whose \(S_0\) images lie in \((E^\perp)^{p'}\), and define \(\Pi_T\) similarly.
Use \(S=S_0\Pi_S,\ T_1=T_0\Pi_T\) in the chosen coordinates of \((E^\perp)^{p'}\) and put
\[
                              B=T_1^* Z S .                            \tag{6}
\]
Here \(B\) denotes the compressed matrix throughout the proof and \(s\) denotes a source width.
We keep all \(Ms\) coordinates, with zeros on the discarded domain and range.
Both projections commute with every \(P\) on this space since the constraints agree on equivalent copies.
The maps \(S,T_1\) intertwine the corresponding actions on the two sizes of single-copy spaces.

To keep the projections out of the data exposed before a row test, let \(Q_\sharp\) be \(p'q\) copies of \(Q\oplus Q^*\).
Let \(\mathcal E\) take a family indexed by \(1\le i\le p'\), \(1\le j\le q\) of pairs of \(q\)-channel vectors to the \(p'\)-channel vector whose \(i\)-th component is the sum over \(j\) of the \(j\)-th components of both members.
Thus \(\mathcal E\ker Q_\sharp=\mathcal E\ker Q_\sharp^*=(\mathcal K+\mathcal L)^{p'}\).
Use
\[
 \begin{split}
   \mathcal H&=\widehat H\oplus Q_\sharp\oplus Q_\sharp
                   =\mathcal H_0+\sum_{j>0}\mathcal H_j W_j,\\
   \mathcal H\mathbf x&=(J S_0 a,0,\mathcal E^* S_0 a),
                \qquad \mathbf x=(x,w,\xi),\\
   \mathcal H^*\mathbf y&=(J T_0 b',\mathcal E^* T_0 b',0),
                \qquad \mathbf y=(y,\zeta,\widetilde w).
 \end{split}                                                         \tag{7}
\]
The order in channels is \(D=p+2q+4p'q^2\).
Set
\[
               X(\mathbf x)=J^* x+\mathcal E w,\qquad
               Y(\mathbf y)=J^* y+\mathcal E\widetilde w.
\]
The source coefficients \(a,b'\) may be matrices of columns.

At regular levels with \(N_z\) invertible the right and left systems are solvable for \(a=\Pi_S a,\ b'=\Pi_T b'\), respectively, and one can choose linear solutions with
\[
                  T_0^* X(\mathbf x)=B a,\qquad
                  S_0^* Y(\mathbf y)=B^* b'.                          \tag{8}
\]
Indeed the auxiliary inhomogeneous equations enforce precisely these projection constraints by orthogonality to the adjoint kernels and the masks on \(T\).
For the main right equation undo the upper triangular changes of the three-block system.
The last right side stays zero and the first one has physical components in \(E^\perp\), so the latter lies in \((\ker Q)^\perp\) and leaves the constraint on the middle solution unchanged.
The middle right side is \(U_M^{-1}\kappa S a\) in original coordinates.
The [middle solution calculation](Yin_C_F0628_v1.md#middle) therefore gives \(Z S a\) upon extracting the changed active input and projecting to \((E^\perp)^{p'}\).
In this extraction any term from the last component belongs to \(\mathcal L^{p'}\), and the unitary filling on the kernel is killed as well.
The adjoint calculation interchanges the first and last equations, \(Q\) and \(Q^*\), and \(\mathcal K\) and \(\mathcal L\).
It gives \(Z^* T_1 b'\) on the opposite side.
Finally \(T_0^*\mathcal E\ker Q_\sharp=\ker\Pi_T\), so varying \(w\) gives the orthogonal projection of \(T_0^*J^*x\) onto \(\operatorname{ran}\Pi_T\).
The same argument for \(\widetilde w\) gives (8), using linear right inverses on the indicated ranges.

<a id="observations"></a>
## Passing from the balanced pair to observations on many sites

Fix a compact set of regular evaluations excluding the finitely many singularities for the constructions below.
Constants in the estimates can depend on this set.
Write
\[
  t_d=C\log(e n/d)+C'_n\log^+(C m_n/d)+C,\quad
  C'_n=C(1+c_\sigma^{-1}),\qquad \alpha_d=e^{-t_d/4},                 \tag{9}
\]
using the ordinary exterior constant \(c_\sigma\) in the first range, so \(C'_n=O(\log n)\) and \(C'_n m_n/n\rightarrow0\).
We work with \(d\le s\), and take \(C\) sufficiently large.
Suppose \(b_d(B)>2 e^{t_d}\) and use (4) with \(h=e^{t_d}\).
Choose in (7) and (8) the sources
\[
              a=P^{-1} V\Sigma^{-1},\qquad b'=P^* U\Sigma^{-1}.
\]
These obey the projection constraints since the singular values used are positive and the projections commute with \(P\).
Writing \(P^{-*}=(P^*)^{-1}\), we have
\[
 \begin{split}
      \|P a\|,\ \|P^{-*} b'\|&\le e^{-t_d},\\
        P T_0^* X(\mathbf x)&=U,\qquad
        P^{-*} S_0^* Y(\mathbf y)=V .
 \end{split}                                                         \tag{10}
\]
Here \(V,U\) on the right are the weighted singular frames since \(D_w\) commutes with \(\Sigma\).

Use the type selected in (4), now denoted by \(a_0\) to distinguish it from the source \(a\).
Let \(j_*,i_*,l_*\) be its noise color, output and input coordinate from [the common pairing (13)](Yin_C_F0628_v1.md#units).
Denote the corresponding nonzero coefficient by \(c_*\), bounded away from zero after excluding its finitely many zeros and poles.
Place \(P_{a_0}^{-1}v_0\) in the copies of coordinate \(l_*\) of the input and \(P_{a_0}^*w_0\) in the copies of coordinate \(i_*\) of the output, with zeros elsewhere, obtaining \(v,w_*\) in the two channel spaces of (7).
Then
\[
                |w_*^* \mathcal H_{j_*} v|
                      =|c_* w_0^*v_0|\ge |c_*|/2.                    \tag{11}
\]
This pairing uses one of a fixed list of common coordinates, even if the maximizing singular directions in the original basis give zero.

Outside summably small sample failures the following bounds hold simultaneously for all the indicated data.
For every row \(\rho\) of length \(D\) and every column restriction \(R\) of codimension at most \(\delta d/2\),
\[
    \#\{i\in O\setminus A_{\rm res}:
              \|\rho\mathbf x_i R\|\ge\alpha_d|\rho v|\}\ge\beta n,     \tag{12}
\]
with \(\beta=1/4\).
The same holds for \(\overline{\mathbf y}\) and \(\overline{w_*}\) in place of \(\mathbf x\) and \(v\).
We give the details of the changes to [the visibility argument (13)–(18)](Yin_C_F0623_v1.md#spread).

First, for the scalar observation \(\rho\mathbf x_i\) use the [minimal row pair](Yin_C_F0622_v1.md#argument) on \(D\) copies of (7) with the fixed trace row, inserting \(\rho_j\mathbf x\) in copy \(j\).
Use the substitution of [the simultaneous actions](Yin_C_F0628_v1.md#actions), invertible also on both extra constant summands by the Hermitian choice of substitution.
The pure common matrix units on the active channels, zero elsewhere, are in every power of the noise ideal also for this enlarged system.
Indeed the channel algebra preserves the direct summands, and a matrix lifting a prescribed element of the original algebra exists by using its word expression.
To get a lift of a pure unit zero on the two extra summands, first lift an element acting as identity on the active simple types and zero on all constant simple types, by the simultaneous density argument there.
A high power vanishes on the two extra summands.
On the original system, sandwich that power by lifts of the pure selector of the entire chosen type.
The resulting active corner is invertible there, since it is upper triangular in copies with identity diagonal blocks.
A polynomial in this corner with zero constant term equals its identity there by the characteristic polynomial with nonzero constant term.
This gives the pure selector extended by zero, and sandwiching the lifted original units by the selector gives the claimed extensions.
The selector belongs to the noise ideal by choosing the initial simultaneous lift in that ideal.
Its idempotence gives membership in every power.

Thus the [successive removal of the common noise kernel](Yin_C_F0623_v1.md#active) gives, as bounded channel images of the final quotient coordinates \(Y_*\), the \(p_{a_0}\) components
\[
      \left(\sum_{\gamma=1}^{m_{a_0}}
        \rho_{\gamma l_*}(J^*x)_{\gamma j}\right)_{1\le j\le p_{a_0}} . \tag{13}
\]
Here the indices refer to the chosen type.
In fact the trace row multiplied by the common input unit \(E_{l_*j}\) gives the indicated component.
The trace row multiplied by any word with sufficiently many noise letters belongs to the final row space by the quotient argument, with bounded coordinate maps on regular compacts.
For the transpose use the common output units transposed and the coordinate \(i_*\).
All observation constructions are fixed before specifying \(\rho,P\) or either frame.

Put \(l_0=\lfloor\delta d/(4p)\rfloor\).
After imposing the restriction \(R\) in (12), require the coordinates (13) to vanish on the \(l_0\) ordinary sites of largest Hilbert–Schmidt norm of \(Y_*R\).
This costs at most \(p l_0\) further column directions, leaving total codimension at most \(\lfloor\delta d\rfloor\).
Call the resulting isometry \(R_1\) and apply \(T_{1,a_0}^*\) to (13) on this restriction, using the single-copy Gaussian map extended by zero on the omitted space.
The masks eliminate the sites in \(T\), and the projection kills \(\mathcal E w\).
The same Gaussian is used on every copy.
Consequently (10) gives precisely the restricted frame
\[
        \left((\rho_{\cdot l_*} P_{a_0}^{-1})\otimes I\right) U_{a_0}R_1.
\]
By (4) its Hilbert–Schmidt norm is at least \(c\sqrt d\,|\rho v|\).
The norm of \(T_0\) is bounded outside summable failure by [the Gaussian norm estimate](Yin_C_F0623_v1.md#certificates).
Let \(f(l)\) be the sum of squared site Hilbert–Schmidt norms of \(Y_*R\) on \(O\) after removing the \(l\) largest.
The right side of (13) on \(R_1\) is zero on the removed \(l_0\) sites and bounded on the others by a fixed constant times the corresponding norm of \(Y_*R\), since the map from the quotient in (13) is fixed.
Thus \(f(l_0)\ge c' d|\rho v|^2\).
For the conjugated left columns one uses \(\overline{S}\) and \(\overline V\), with row \(\rho_{\cdot i_*}\overline{P_{a_0}^*}\), obtaining \(c'd|\rho\overline{w_*}|^2\).

For completeness, the other estimates of that argument use only the following inputs.
In the extension of the two-range exterior estimate use the distinct physical columns of the source Gaussians, counted once even when they occur in several copies.
Their number is \(2s\sum_a p_a\).
In the first range take the stage fraction \(\theta=m_n/n\) up to rounding sufficiently small in terms of the reserved fraction \(\sigma\), so that the Gaussian net cost \(O(s)\) and the set count \(O(\theta\log(1/\theta)n)\) in logarithms fit the exponent proportional to \(\sigma n\).
In the second range take \(\xi_*\) sufficiently small absolutely as there.
The right sides of the quotient equations lie in these column spaces plus the omitted ranges, with unrestricted coefficients, and the final noise maps are jointly injective.
The [recurrence (15)](Yin_C_F0623_v1.md#spread) thus gives
\[
        f(\lfloor\xi_* n\rfloor)\ge c d|\rho v|^2
          \exp\{-C_1\log(e n/d)-C_{1,n}\log^+(C_1m_n/d)\}
\]
with \(C_{1,n}=O(1+c_\sigma^{-1})\), since \(l_0\) is a fixed fraction of \(d\) up to rounding.
For the upper implication (18) there use the [finite maps of the minimal system](Yin_C_F0622_v1.md#reconstruct) and the [vector estimate (2)](Yin_C_F0494_v1.md#statement) with [free omitted columns](Yin_C_F0495_v1.md#omissions).
Each group of \(s\) distinct Gaussian columns can come from the first \(s\) columns on \(O\) of an additional independent normalized GUE color, since the first \(s\) sites are in \(T\).
These colors have zero coefficients on the retained square and arbitrary omitted inputs.
The [Gaussian combination argument after (18)](Yin_C_F0623_v1.md#spread) now gives \(f(\lfloor\xi_* n\rfloor)\le C_2 n\alpha_d^2|\rho v|^2\) if (12) fails.
This contradicts the lower bound for sufficiently large \(C\) in (9).
The argument for the conjugated system uses the conjugate column spaces and the transpose noise maps.

<a id="rows"></a>
## Simultaneous deletion when the similarity depends on the rows

The similarity in (10) can be arbitrarily ill-conditioned and can depend on all the entries.
We test a set of rows against one common principal restriction.
This keeps their random parts conditionally independent and allows a polynomial count of the possible sign patterns after symmetrization.

Fix a regular level, an index \(d\) as in (9) with \(d\ge C_0\log n\), and \(\varepsilon>0\).
In addition to the properties of the frames suppose \(\varepsilon\|\mathbf x\|\le1\).
We remove this condition by a limit.
Reveal the original diagonals, the entries touching \(A_{\rm res}\) and then \(T\), and the independent source data.
Let \(\mathcal I\) consist of the sites of \(O\setminus A_{\rm res}\) good for [the linear concentration estimate (6)](Yin_C_F0398_v1.md#proof) in every color.
The goodness conditions on the entry laws remove \(o(n)\) sites.
We work on the initial size bounds for the omitted sets, so \(|\mathcal I|=n-o(n)\).
Choose a uniform random subset \(\Lambda\subset\mathcal I\) of size
\[
                        l=\lfloor\delta d/(8D)\rfloor
\]
independently of the remaining entries.
Let \(I=[n]\setminus\Lambda\).

For each \(i\in\Lambda\), ask for a unit combination \(\mathbf y'\) of the left columns vanishing on \(\Lambda\setminus\{i\}\) and satisfying
\[
                 |(\mathbf y'_i)^*\mathcal H_{j_*}v|\ge c_0\alpha_d,   \tag{14}
\]
where \(c_0>0\) is a uniform lower bound in (11).
On a full sample having the stated frames and (12), the conditional probability over \(\Lambda\) of at least \(\eta l\) successes is bounded below by \(\eta>0\), for instance \(\eta=\beta/4\).
Indeed order the random subset uniformly.
For each position first fix all other positions.
Vanishing at the fixed sites costs at most \(D(l-1)\) columns.
Apply the left form of (12) with \((\mathcal H_{j_*}v)^{\mathsf T}\), using (11).
There are at least \(\beta n-o(n)\) admissible choices of the remaining position with (14).
The expected success count is at least \(\beta l/2\), and the count is at most \(l\).
The unit combinations may differ from site to site.

Now fix \(\Lambda\) and reveal all entries except the edges between its sites and \(I\cap(O\setminus A_{\rm res})\).
The test domain consists of pairs \((\mathbf z,a')\) satisfying the right equations (7) on \(I,I\), with \(S_{0,I}\) on \(I\).
Give it the norm
\[
 \left(
       e^{2t_d}\|P a'\|^2+
       \|P T_{0,I}^* X(\mathbf z)\|^2+
       \varepsilon^2\|\mathbf z\|^2
 \right)^{1/2}.                                                       \tag{15}
\]
For fixed \(P\) the domain and norm are known before revealing the fresh edges.
No kernel projection enters (15).
For a row \(\rho\) of length \(D\) let \(Y^\flat(\rho)\) be the row map satisfying \(Y^\flat(\mathbf y_i^*)=Y(\mathbf y)_i^*\).
The random functional in the dual of (15) is
\[
    (\mathcal A_i\rho)(\mathbf z,a')
       =\rho\,\mathcal H_{i,I}\mathbf z
                       -Y^\flat(\rho) S_{0,i}a'.                    \tag{16}
\]
Here \(\mathcal H_{i,I}\) denotes a site block row, whereas a single color subscript on \(\mathcal H_j\) denotes a channel coefficient.
For a successful \(i\) take \(\rho=(\mathbf y'_i)^*\) with source coefficient \(b''\) for the corresponding combination.
Testing the left equation on \(\mathbf z\) extended by zero and subtracting the restricted right equation gives
\[
     (\mathcal A_i\rho)(\mathbf z,a')
         =(b'')^* T_{0,I}^*X(\mathbf z)
                            -Y(\mathbf y')^* S_0 a'.                  \tag{17}
\]
In fact every deleted site other than \(i\) has zero left vector, and the term subtracted in (16) restores the \(i\)-th summand in the last product.
By (10) the dual norm in (17) is at most \(2 e^{-t_d}\), using \(\|P^{-*}b''\|\le e^{-t_d}\) and \(\|P^{-*} S_0^* Y(\mathbf y')\|\le1\).
Put \(\lambda(\rho)=\rho\mathcal H_{j_*}v\).
After division by \(\lambda(\rho)\), (14) gives the strict test
\[
              \exists\rho:\quad \lambda(\rho)=1,\qquad
               \|\mathcal A_i\rho\|_{(15)^*}<u_d,\qquad
                  u_d=3 e^{-t_d}/(c_0\alpha_d).                       \tag{18}
\]

For parameters \(P,v,j_*\) with \(\lambda\ne0\) impose the following condition on the revealed data.
For every \(\lambda(\rho)=1\) and every subspace of the dual of (15) of dimension at most \(D\), at least \(\beta n/2\) of the fresh sites \(l'\in I\cap(O\setminus A_{\rm res})\) have a coefficient of the fresh row in (16) at distance at least \(\alpha_d/\sqrt3\) from that subspace.
This is [the hypothesis (3) of the row estimate](Yin_C_F0623_v1.md#row).
It holds for the parameters of the given frames.
Indeed restrict the full right columns to combinations vanishing on \(\Lambda\) and annihilated by that subspace of functionals.
This costs at most \(Dl+D\le\delta d/2\) columns for large \(n\).
Their restrictions to \(I\), paired with their source coefficients, satisfy the right equations of the test domain.
Each unit combination has norm at most \(\sqrt3\) in (15) by (10), vanishing on \(\Lambda\) and the extra \(\varepsilon\) bound.
By (12) with row \(\rho\mathcal H_{j_*}\), the coefficient
\[
            (\mathbf z,a')\longmapsto\rho\mathcal H_{j_*}\mathbf z_{l'}
\]
attains modulus at least \(\alpha_d\) on such a combination for at least \(\beta n/2\) fresh sites.
This gives the required distance by testing the difference from every member of the subspace.
In particular (18) holds at each successful site with the same parameters passing the revealed-data condition.

<a id="uniform"></a>
### A uniform test over unbounded parameters

Conditionally on the revealed data, for any fixed \(P,v,j_*\) passing the condition, (18) has probability at most \(\eta/8\) at each site by [the row estimate (4)](Yin_C_F0623_v1.md#row).
The ratio of its threshold to the coefficient lower bound is \(O(e^{-t_d/2})\).
The constant in (9) can be increased to make the estimate apply.
We show that the conditional probability of (18) at \(\eta l\) or more sites for some such parameters is at most
\[
                              2n^{C_3}e^{-c_3 l}.                     \tag{19}
\]

Choose a basis of the test domain from the revealed data, of size \(O(n)\).
Its Gram matrix \(G(P)\) for (15) is positive definite with entries of degree at most two in the real and imaginary parts of the entries of all \(P_a\).
The domain itself is independent of \(P\).
Write \(A_i\) for the matrix of the functional coefficients in (16) applied to the vector of entries of \(\rho\).
The squared dual norm is a Hermitian form in those entries with matrix
\[
                      A_i^* (G(P)^{-1})^{\mathsf T} A_i,
\]
using column vectors of coefficients for complex-linear functionals.
Subtract \(u_d^2\lambda^*\lambda\) from that form.
By homogeneity, (18) is equivalent to a negative eigenvalue, since a vector of negative value necessarily has \(\lambda\ne0\).
This is equivalent to negativity of at least one principal minor.
One direction follows by compression of a positive semidefinite matrix, and for the other use that \(\det(xI+H)\) has nonnegative coefficients if all principal minors of a Hermitian \(H\) are nonnegative.
Thus, after clearing powers of the positive determinant of \(G(P)\), each row test uses a fixed number of polynomial signs of degree \(O(n)\) in a fixed number of real parameters.
This description includes the zero-dimensional domain by using the zero form.

Draw an independent conditional copy of every fresh row.
The [polynomial sign estimate (2)](Yin_C_F0409_v2.md#signs) bounds the number of patterns of the \(2l\) tests by \(n^{C_3}\), including the finite color choice.
To include equality signs one can take one point per realized pattern and replace each polynomial by its two translates by \(\pm\epsilon\) for a common sufficiently small \(\epsilon>0\).
The strict signs at those points then distinguish all patterns.
Restricting to the parameters passing the revealed-data condition can only reduce the count.

If some such parameter gives at least \(\eta l\) successes on the first rows, then conditionally on those rows with probability at least \(1/2\) some such parameter gives that many successes and at most \(\eta l/2\) on the copies.
Use any witnessing parameter for the first rows and Markov's inequality for the copies.
The joint law is invariant under independent fair swaps of each row with its copy, since the unrevealed edge sets are disjoint.
For a fixed pattern the difference of the counts after swapping is a sum of independent fair signs with coefficients of modulus at most one.
The probability of a difference at least \(\eta l/2\) is at most \(\exp(-\eta^2 l/8)\) by exponential Markov and \(\cosh t\le e^{t^2/2}\).
Taking the union over patterns gives (19).
All the existence and subspace conditions are measurable by [the real quantifier elimination convention](Yin_C_F0583_v1.md#convention), using projection matrices or bases and real polynomial descriptions at each finite size.
In particular the Markov argument applies to the sections of the joint event without requiring a measurable optimizing basis.

Average (19) over \(\Lambda\) and the revealed data.
The lower bound \(\eta\) for the fraction of subsets with enough successes bounds the probability of the indicated frames satisfying (12) and the extra \(\varepsilon\) condition by \(2\eta^{-1}n^{C_3}e^{-c_3 l}\).
The conditional row estimate only used the condition on the revealed data.
The frame events increase as \(\varepsilon\downarrow0\), and every finite frame satisfies the extra condition for some \(\varepsilon>0\).
Taking the limit and choosing \(C_0\) large in terms of \(D,M\) yields failure \(O(n^{-12})\) summed over \(C_0\log n\le d\le s\) at the given level, apart from the simultaneous sample exceptions already specified.
On the retained sets this proves
\[
                              b_d(B)\le 2e^{t_d}.                     \tag{20}
\]

<a id="transfer"></a>
## Transferring the bound simultaneously over similarities

The right and left Gaussian tests in (6) must preserve a lower bound for all \(P\) at once.
Condition on the arrays and the two projections \(\Pi_S,\Pi_T\).
In orthonormal coordinates on their ranges, the matrices in each single copy have independent circular Gaussian entries of absolute second moment \(1/n\), with independence across types and between the two sides.
Indeed the determining Gaussian rows in the omitted directions on \(O\) are independent of their orthogonal complements.
In each type the width retained is at least \(s-2p_a q k_Q\), thus at least \(3s/4\) on the eventual dimension event.
No independence between copies of one type is used.

For either Gaussian matrix \(G=S,T_1\) on its respective space, a fixed subspace of its target of dimension at most \(c_1s\) satisfies
\[
                \|G^* x\|\ge c\sqrt{s/n}\,\|x\|
                          \quad\text{for all }x\text{ in it}          \tag{21}
\]
except with conditional probability \(C e^{-c's}\), for sufficiently small \(c_1>0\).
For a fixed unit vector some copy has component norm at least \(1/\sqrt M\), giving the scalar lower tail by the sum of independent exponentials in that copy.
An upper bound \(C\sqrt{s/n}\) follows by testing every nonzero component after normalization and summing squared norms.
Each failure is exponentially small in \(s\) by [the Gaussian stretch argument](Yin_C_F0623_v1.md#certificates).
Use a net of sufficiently small constant mesh on the given subspace to extend first the upper then the lower bound.
Its logarithmic size is \(O(c_1s)\), with constant depending only on \(M\).
We also use \(\|G\|\le C\) with exponentially small failure by the full Gaussian norm estimate.

For any family \(A(P)\) of matrices with \(O(n)\) rows and columns, independent of \(G\) conditionally on the fixed data, whose entries are fixed-degree polynomials in a bounded number of real parameters, we obtain simultaneously
\[
           s_d^\downarrow(A(P)G)\ge c\sqrt{s/n}\,s_d^\downarrow(A(P))
                                    \qquad(d\le c_1s) .             \tag{22}
\]
Here constants can be fixed for a prescribed bound on the number of parameters and degrees, and the failure probability is at most \(n^{C_4}e^{-c_4s}\).
Use the [bounded rational filter](Yin_C_F0409_v2.md#filter)
\[
       F(P,x)=(A(P)^*A(P)+x^2 I)^{-1} A(P)^* A(P),\qquad x>0.
\]
These positive contractions have a net in operator norm of mesh \(O(n^{-2})\) and cardinality at most \(n^{C_4}\).
Indeed use entry grids of mesh \(n^{-3}\) for real and imaginary parts, the adjugate formula with positive denominator of degree \(O(n)\), and [the polynomial sign bound](Yin_C_F0409_v2.md#signs) as for (19).
Take one representative in each box reached by the family, with measurable choices as in the filter argument.
Use (21) on the leading \(\lfloor c_1s\rfloor\) eigendirections of each representative, or all its directions when fewer.
By restricting \(G^*\) to the leading \(d\) directions after the filter, this gives a lower bound \(c\sqrt{s/n}\) for the \(d\)-th singular value of the representative times \(G\) whenever the representative's \(d\)-th eigenvalue is at least \(1/3\).
For \(x=s_d^\downarrow(A(P))>0\) the filter's \(d\)-th eigenvalue equals \(1/2\).
The net error times \(\|G\|\) is \(o(\sqrt{s/n})\).
Since \(\|F(P,x)y\|\le\|A(P)y\|/(2x)\) by scalar singular calculus, this proves (22).
Zero singular values require no lower test.

Apply (22) first to \(P Z P^{-1}\) and \(G=S\), then condition also on \(S\) and use \((P Z P^{-1} S)^*\) with \(G=T_1\).
For the polynomial description allow the entries of each \(P_a^{-1}\) as separate parameters throughout.
This only enlarges the families in the net argument.
Since the repeated sources intertwine the similarities, the result is
\[
             b_d(B)\ge c (s/n)b_d(Z),\qquad 1\le d\le c_1s .           \tag{23}
\]
The estimates (20) and (23) therefore give (2) up to \(c_1s\), absorbing \(\log(n/s)\) into \(\log(e n/d)\).
For \(c_1s<d\le R_*m_n\) with \(R_*=\lceil 8p/\delta\rceil\), use monotonicity from \(\lfloor c_1s\rfloor\).
This only increases the fixed constants in (2), since \(s=\lfloor m_n/8\rfloor\) and one may take \(C>2R_*\) in the second logarithm there.

<a id="large"></a>
## Larger indices and further common projections

The widths needed after a [further projection](Yin_C_F0625_v1.md#last) could be much larger than \(m_n\).
To handle \(d>R_*m_n\), repeat (6)–(23) with fresh independent Gaussian matrices of width \(s=\lfloor\kappa_0 n\rfloor\) for a sufficiently small fixed \(\kappa_0>0\), retaining \(O,T,E_0\) and all the original equations.
In this test use \(R_*m_n<d\le s\) and \(t_d=C\log(e n/d)+C\).
We specify why the increased width is allowed in both parts of (12).

* The lower bound starts at \(l_0=\lfloor\delta d/(4p)\rfloor\ge m_n\).
  Thus only the second range of the exterior estimate is used in the recurrence.
  The Gaussian extension there uses at least \(n/2\) rows.
  In [the proof with the filtered Gaussian columns](Yin_C_F0623_v1.md#spread), the norm and lower stretch tests on a fixed unit vector have failure \(C e^{-c n}\) independently of the column count.
  First take \(\xi_*\) small enough for the union over site sets and then \(\kappa_0\) sufficiently small for the net on \(2s\sum_a p_a\) columns, of logarithmic size \(O(\kappa_0 n)\).
  The recurrence now gives the lower bound with \(C_{1,n}=0\).
* For the upper implication (18) of the single-block visibility proof only, enlarge the omitted set there to \(T_*=T\cup[s]\).
  Generate each group of \(s\) source columns on \(O\setminus[s]\) from the first \(s\) columns of an independent normalized GUE color, and sample the remaining required source entries on \(O\cap[s]\) independently.
  This gives exactly the desired matrix law.
  On \(T_*^c\) the quotient equations have zero residual modulo the free omitted columns, since all contributions from the newly omitted sites through the original coefficients also belong to those ranges.
  Take the vector test at site fraction \(\xi_*/64\) and observation size \(\lfloor n/3\rfloor\), and then choose \(\kappa_0<\xi_*/8\) small enough for the allowed omitted fraction in [the omitted column argument](Yin_C_F0495_v1.md#omissions).
  If (12) fails, the small observations still contain this many observation sites in \(T_*^c\).
  Among \(\lfloor\xi_* n\rfloor\) large quotient sites in \(O\), at least \(\xi_* n/2\) remain.
  The Gaussian combination argument therefore still gives the upper bound for \(f(\lfloor\xi_* n\rfloor)\), since each large site survives the scalar test with probability at least \(9/32\) and Markov controls the observed norm on the same combination.

In the simultaneous deletion argument the size \(l\) is still at most \(\delta d/(8D)\).
All the previous sites have zero left vector in the test at a new position, and all sites in \(\Lambda\) have zero right vector on the restricted combinations used for the coefficient condition.
Hence neither count at positive threshold spends any sites in \(\Lambda\) except the tested position in (14).
The domain in (15) still has size \(O(n)\).
The sign count, symmetrization and Gaussian transfer apply unchanged.
This proves (2) through \(\lfloor c_1s\rfloor\) with \(C_n=0\) on this second range.
For larger \(d\) up to \(n\), monotonicity from that index gives a constant bound.

Apply Fubini to the pointwise failure bounds on any fixed regular compact set, summing over the finitely many sheets.
Markov with threshold \(n^{-2}\) in area gives summable failure, since \(s/\log n\rightarrow\infty\).
The simultaneous estimates and eventual dimension conditions can be imposed separately as in [the area argument for one block](Yin_C_F0623_v1.md#deletion).
The finitely many excluded levels for the inverse at each size have area zero.
This gives (2) by a countable compact exhaustion, and the conclusion descends to the original arrays because \(b_d(Z)\) no longer uses auxiliary Gaussians.

<a id="assembly"></a>
## The remaining determinant

Use any of the prescribed common projections and widths of [the common comparison](Yin_C_F0628_v1.md#statement).
Take \(r=\max_a r_a=o(n)\).
Every \(r_a\) eventually exceeds \(L_n\) almost surely since \(E\) contains the first \(\lfloor m_n/8\rfloor\) axes and \(m_n/\log n\rightarrow\infty\).
At each rank \(j>L_n\) use \(d=\lfloor j/(2M)\rfloor\), taking \(C_*\) large enough for \(d\ge C_0\log n\).
Combine (2) with (3), taking \(H\) twice the exponential of the bound in (2).
This reduces \(j\) to at most \(\lfloor j/2\rfloor\) at logarithmic cost
\[
              O\left(j\big(1+\log(e n/j)+
                                C_n\log^+(C m_n/j)\big)\right).
\]
With \(j=r,\lfloor r/2\rfloor,\ldots\), stopping at the first rank at most \(L_n\), the total cost is \(O(r\log(e n/r)+C_n m_n)=o(n)\).
Indeed each positive integer occurs at most once in this sequence, and each interval \((A2^{-k-1},A2^{-k}]\) contains at most one term.
Use \(A=r\) in the first logarithm and \(A=C m_n\) for the positive part of the second, summing \(2^{-k}(1+k)\).
Since \(K_{L_n}(Z)\le K_{\mathbf r}(Z)\le K_r(Z)\), (1) holds in area measure.
For each fixed sample the two maxima multiplied by \(|\det(U_M N_z V_M)|\) are [norms of vectors of algebraic expressions](Yin_C_F0628_v1.md#joint) of degree \(O(n)\), taking the supremum on the respective perturbation sets.
The [centered exponential bounds and their convergence criterion](Yin_C_F0506_v1.md#limit) applied to their logarithmic difference divided by \(n\) give (1) in all the stated powers.
The potential comparison and criterion follow by substituting (1) into [the joint potential comparison](Yin_C_F0628_v1.md#statement).

In the [two-copy example](Yin_C_F0628_v1.md#example) a similarity makes the spike strictly upper on the multiplicity space.
A further diagonal similarity shrinks it arbitrarily while leaving the two identical diagonal entries unchanged.
Thus even \(b_1\) there is bounded by the norm of the compressed resolvent, although the singular values in a fixed basis can violate the uncentered tail estimate by an arbitrarily large margin.
More generally (3) uses a comparison of maxima because the infima at different indices need not be realized by a common similarity.
The argument leaves the first \(O(\log n)\) ranks of the joint test untreated by (2).
In particular (19) uses a polynomial pattern count and an exponent proportional to \(d\), so it gives no fixed-rank cutoff or control of the first direction on a single strict block.

<a id="bounded"></a>
## Successive tests of bounded order

The cutoff allows the [successive Gaussian argument](Yin_C_F0628_v1.md#successive) to be applied one column at a time with negligible total error in every fixed local norm.
In a fixed order use \(L_n\) steps of each type, writing \(a_j\) for the type of the \(j\)-th step and \(J_n=|\mathcal A|L_n\).
Start with \(A^{(0)}=U_M N_z V_M\).
At step \(j\) of type \(a=a_j\), put
\[
   Z^{[j]}=\iota_a^*(A^{(j-1)})^{-1}\kappa_a,\qquad
   A^{(j)}=A^{(j-1)}+\kappa_a(I_{m_a}\otimes u_j v_j^*)\iota_a^* ,
\]
using the embeddings for all copies of \(a\).
Take the spaces and coordinates before the Gaussian draws.
Conditionally on the original data use independent columns \(u_j,v_j\in\mathbb C^{N_a}\) with independent centered circular Gaussian entries of absolute second moment \(1/n\), where \(N_a\) is the complementary dimension in one copy.
All additions are independent of the level.
The intermediate determinants are nonzero over the field almost surely by setting all draws to zero in the polynomial test.

For \(Z^{[j]}=(Z_{\gamma\nu}^{[j]})_{1\le\gamma,\nu\le m_a}\) use the matrix of pairings
\[
              C_j(x,y)=\big(y^*Z_{\gamma\nu}^{[j]}x\big)_{\gamma,\nu}.
\]
Let \(e_k(C)\) be the coefficient of \(t^k\) in \(\det(I+t C)\), including \(e_0=1\).
Test \(x,y\) in the finite set of \(N_a\)-vectors with at most \(m_a\) nonzero entries, each an \((m_a+1)\)-st root of unity divided by \(\sqrt{m_a}\).
Put
\[
              H_j=\max_{x,y,\ 0\le k\le m_a}|e_k(C_j(x,y))|.
\]
Then, almost surely on the Gaussian extension in the norms of (1),
\[
         \frac1n\left(\log K_{\mathbf r}(Z)-
                         \sum_{j=1}^{J_n}\log H_j\right)
                                 \longrightarrow0 .                   \tag{24}
\]
In particular there are at most \(m_a\) nonconstant signed sums of principal minors to test per choice of \(x,y\), and the number of these choices is polynomial in \(n\) with a fixed exponent.
The later tests use the inverse after the preceding additions.

To prove this let \(K^{[j]}\) be the maximum of \(|\det(I+C_j(x,y))|\) over \(\|x\|,\|y\|\le1\).
The determinant identity for rectangular factors makes this the common rank-one maximum in this type.
Taking scalar phases gives \(H_j\le K^{[j]}\).
Conversely \(e_k(C_j)\) has bidegree \((k,k)\) in \(x,\overline y\).
For any one of its monomials restrict to the supports of that monomial, each of size at most \(m_a\).
Taking the discrete Fourier coefficient on the indicated roots of unity isolates its coefficient times \(m_a^{-k}\), since no exponent exceeds \(m_a\).
That coefficient is therefore bounded by \(m_a^k H_j\).
There are at most \(N_a^{2k}\) monomials for \(k>0\), so \(K^{[j]}\le n^{O(1)} H_j\).

At a regular level the [Gaussian estimate (10)](Yin_C_F0628_v1.md#random) with rank one gives
\[
       \left|\log\left|\frac{\det A^{(j)}}{\det A^{(j-1)}}\right|
                                  -\log H_j\right|\le C\log n
\]
except with conditional probability \(O(n^{-12})\) given the earlier draws.
The hypothesis on products of minors holds by expansion of the determinant in the perturbation, as in [the comparison for successive additions](Yin_C_F0628_v1.md#telescoping).
On the other hand, grouping all Gaussian columns by type gives the same estimate (10) for \(\det A^{(J_n)}/\det A^{(0)}\) against \(K_{L_n}(Z)\), with error \(O((\log n)^2)\).
The union of the failures has probability \(O((\log n)n^{-12})\).
Hence the difference in (24) with \(K_{L_n}\) in place of \(K_{\mathbf r}\) is \(O((\log n)^2/n)\) off area at most \(n^{-2}\) eventually almost surely on each bounded disk, by telescoping, Fubini, Markov and summability.

For the local norms, \(|\det A^{(j-1)}| H_j\) is the maximum absolute value of a vector of algebraic expressions of degree \(O(n)\).
Indeed its components before absolute values are coefficients in the scalar \(t\) of the determinant after adding \(\kappa_a(I_{m_a}\otimes t x y^*)\iota_a^*\) to \(A^{(j-1)}\).
Thus the [centered bounds for algebraic norms](Yin_C_F0506_v1.md#statement) give every fixed finite moment bound for \(n^{-1}\log H_j\) after subtraction of a scalar, uniformly in \(j,n\).
The same holds for \(n^{-1}\log K_{L_n}(Z)\).
By the triangle inequality the normalized difference has local \(L^{2v}\) norm \(O(\log n)\) after centering.
Its centering scalar is itself \(O(\log n)\) by the bound off the small set on the unit disk.
The contribution on the exceptional area to its \(L^v\) norm is therefore \(O((\log n)n^{-1/v})\) by Hölder.
This proves (24) by (1).

Already for one type with two copies and \(Z^{[j]}=\left(\begin{smallmatrix}0&H\\ H&0\end{smallmatrix}\right)\), the first coefficient is identically zero but the second is \(-(y^*H x)^2\).
This elementary example concerns the algebra of the tests only.
In the [triangular spike example](Yin_C_F0628_v1.md#example) the same triangular basis persists after each common addition.
In fact in that basis the starting inverse is upper triangular on the two active copies with identical diagonal blocks, and the update of its compression is \(Z^{[j]}(I+(I_2\otimes u_jv_j^*)Z^{[j]})^{-1}\).
Thus every one of the tested determinants there is a square with the spike absent.
In general it is the oscillation of the sum in (24) that matters.
This formula leaves \(O(\log n)\) successive additions and supplies no common first-order pairing between two different array samples.

<a id="initial"></a>
## Detecting large absolute values on the initial inverse

For a nonempty list of types there is a one-sided test using only \(Z\), with a factor \(L_n\) in the logarithmic loss.
Set \(D_1=\sum_a m_a^2\) and take matrices \(S_a,T_a\) of size \(N_a\)-by-\(m_a\).
Write \(\mathcal S=\bigoplus_a I_{m_a}\otimes S_a\), and similarly \(\mathcal T\).
Restrict the entries in the entire tuple of \(S_a\)'s to at most \(D_1\) nonzeros, each a \((D_1+1)\)-st root of unity divided by \(\sqrt{D_1}\), and likewise for the \(T_a\)'s.
Define
\[
        H(Z)=\max_{\mathcal S,\mathcal T,\ 1\le k\le D_1}
                       |e_k(\mathcal T^*Z\mathcal S)|^{1/k}.
\]
Then for \(r\ge\max_a m_a\),
\[
            \max(1,H(Z))\le K_r(Z)
               \le (1+C n^2 H(Z))^{Mr}.                               \tag{25}
\]
Indeed the test matrices are contractions, so the first inequality follows by taking scalar phases of \(F_a=S_aT_a^*\).
For the second, any nonzero eigenvalue \(\lambda\) of \(\mathcal D(F)Z\) on an eigenvector \(x\) persists when \(F_a\) is restricted on the right to the span of the \(m_a\) components of \(Zx\) in that type.
The resulting rank is at most \(m_a\), hence the restricted contraction factors as \(S_aT_a^*\) of the stated sizes with both factors contractions, initially without the entry restriction.
Thus \(\det(I+t\mathcal T^* Z\mathcal S)\) vanishes at \(t=-1/\lambda\).
For some \(k\ge1\) we must have \(|e_k|\ge|\lambda|^k/D_1\).
By the same discrete Fourier coefficient extraction as in (24), each coefficient of this \(e_k\) in the entries of the factors and their conjugates has modulus at most \(D_1^k H(Z)^k\).
Its bidegree in \(S,\overline T\) is \((k,k)\), so at most \((C n)^{2k}\) monomials occur.
Consequently \(|\lambda|\le C n^2 H(Z)\), and there are at most \(Mr\) nonzero eigenvalues with multiplicity.
This proves (25).

In particular if \((\log n)\log^+ H(Z)/n\) tends to zero locally in area measure almost surely, then (25) at \(r=L_n\) gives the same conclusion for \(n^{-1}\log K_{L_n}(Z)\).
The [centered bounds](Yin_C_F0506_v1.md#limit) and (1) then give weak convergence.
Conversely a level with \(\log K_{L_n}\ge\epsilon n\) forces at least one signed sum among these tests on the initial inverse to have logarithm at least \(c_\epsilon n/\log n\) for large \(n\).
This detects absolute size only.
For oscillation, constants of arbitrary size can cancel upon centering and (24) retains the full sum.

## Current assessment

[Selected decision](#decision-orbit-reviewed)

## Assessment history

### Decision orbit-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T16:23 |
| status | open |
| reason | The comparison after minimizing separately on the multiplicity spaces and its two finite tests await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Joint cutoff](#statement) | The logarithmic rank reduction (1), pointwise bound (2), successive form (24) and one-sided finite test (25). |
| argument | [Rank reduction and comparison](#argument) | Whole proof, from an arbitrary orbit point to the uniform large-index and algebraic estimates. |
| support | [Common pair](#balance) | Row estimates under column restrictions after balancing multiplicity spaces. |
| support | [Simultaneous deletion](#rows) | Testing a fresh rectangle uniformly over the unbounded similarities. |
| support | [Successive tests](#bounded) | Common rank-one additions and polynomially many signed sums per step. |
| support | [Initial inverse](#initial) | A test at fixed order for absolute size with a logarithmic loss. |
| support | [Moore–Penrose question in Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Regularized convergence in the presence of a singular denominator. |
| dependency | [the joint potential comparison](Yin_C_F0628_v1.md#statement) | Realization, projections, widths, normalized maximum and weak convergence criterion. |
| dependency | [the common pairing (13)](Yin_C_F0628_v1.md#units) | Choice of bases and pure common noise pairing. |
| dependency | [logarithmic cutoff for a single strict block](Yin_C_F0623_v1.md#statement) | One-block cutoff for comparison and notation. |
| dependency | [two ranges and deterministic stages of the ordinary site construction](Yin_C_F0502_v1.md#ordinary) | Ordinary construction and scalar recurrence scales. |
| support | [minimization on an orbit closure](Yin_C_A0833_v1.md#uniformity-in-the-coefficients) | Previous orbit closure minimization as method, with a different functional proved here. |
| dependency | [the maximum determinant choice](Yin_C_F0570_v1.md#argument) | Selecting one row basis for all restrictions. |
| dependency | [rank convergence for the denominator](Yin_C_F0477_v1.md#arrays) | The denominator rank loss is sublinear. |
| dependency | [the Gaussian stretch argument](Yin_C_F0623_v1.md#certificates) | Source dimensions, conditioning and Gaussian stretches. |
| dependency | [the simultaneous actions](Yin_C_F0628_v1.md#actions) | Simultaneous input and output algebras. |
| dependency | [middle solution calculation](Yin_C_F0628_v1.md#middle) | Middle solution under the two triangular basis changes. |
| dependency | [the proof with the filtered Gaussian columns](Yin_C_F0623_v1.md#spread) | Visibility recurrence, Gaussian enlargement and scalar combination test. |
| dependency | [minimal row pair](Yin_C_F0622_v1.md#argument) | Minimal pair for the trace on an augmented system. |
| dependency | [successive removal of the common noise kernel](Yin_C_F0623_v1.md#active) | Arbitrarily many noise generators and surviving coordinates. |
| dependency | [finite maps of the minimal system](Yin_C_F0622_v1.md#reconstruct) | Final coordinates of the quotient after removing common kernels. |
| dependency | [vector estimate (2)](Yin_C_F0494_v1.md#statement) | Vector estimate with two kinds of sites. |
| dependency | [the omitted column argument](Yin_C_F0495_v1.md#omissions) | Free omitted columns, including additional Gaussian colors. |
| dependency | [the linear concentration estimate (6)](Yin_C_F0398_v1.md#proof) | Good rows for linear concentration. |
| dependency | [the row estimate (4)](Yin_C_F0623_v1.md#row) | Restored row test for a fixed choice of parameters on revealed data. |
| dependency | [the polynomial sign bound](Yin_C_F0409_v2.md#signs) | Counting polynomial tests over finitely many real parameters. |
| dependency | [the real quantifier elimination convention](Yin_C_F0583_v1.md#convention) | Measurability and sections of the finite tests. |
| dependency | [bounded rational filter](Yin_C_F0409_v2.md#filter) | Uniform filter and discretization for the Gaussian comparison. |
| support | [further projection](Yin_C_F0625_v1.md#last) | Motivation for allowing further spaces larger than the first cutoff. |
| dependency | [the area argument for one block](Yin_C_F0623_v1.md#deletion) | Passage from a point test to simultaneous area bounds. |
| dependency | [norms of vectors of algebraic expressions](Yin_C_F0628_v1.md#joint) | Multiplication by the initial determinant and norms on polynomial restrictions. |
| dependency | [centered bounds](Yin_C_F0506_v1.md#limit) | Finite local powers by exponential control and convergence in area. |
| dependency | [triangular spike example](Yin_C_F0628_v1.md#example) | Effect of a similarity on the repeated-factor obstruction. |
| dependency | [successive Gaussian argument](Yin_C_F0628_v1.md#successive) | Conditional additions and determinant ratios. |
| dependency | [Gaussian estimate (10)](Yin_C_F0628_v1.md#random) | Estimate at rank one and at the joint logarithmic width. |
| dependency | [the comparison for successive additions](Yin_C_F0628_v1.md#telescoping) | Expansion into products of minors and telescoping. |
| dependency | [centered bounds for algebraic norms](Yin_C_F0506_v1.md#statement) | Uniform centered moment bounds from expression degree. |

### Decision orbit-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T16:38 |
| status | proved |
| reason | The orbit minimum retains a common detecting pair across large restrictions. The independent review checked the simultaneous deletion and Gaussian transfer over unbounded similarities, the larger-index estimate, and the two distinct uses of the successive and initial tests. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Joint cutoff](#statement) | The logarithmic rank reduction (1), pointwise bound (2), successive form (24) and one-sided finite test (25). |
| argument | [Rank reduction and comparison](#argument) | Whole proof, from an arbitrary orbit point to the uniform large-index and algebraic estimates. |
| support | [Common pair](#balance) | Row estimates under column restrictions after balancing multiplicity spaces. |
| support | [Simultaneous deletion](#rows) | Testing a fresh rectangle uniformly over the unbounded similarities. |
| support | [Successive tests](#bounded) | Common rank-one additions and polynomially many signed sums per step. |
| support | [Initial inverse](#initial) | A test at fixed order for absolute size with a logarithmic loss. |
| support | [Moore–Penrose question in Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Regularized convergence in the presence of a singular denominator. |
| dependency | [the joint potential comparison](Yin_C_F0628_v1.md#statement) | Realization, projections, widths, normalized maximum and weak convergence criterion. |
| dependency | [the common pairing (13)](Yin_C_F0628_v1.md#units) | Choice of bases and pure common noise pairing. |
| dependency | [logarithmic cutoff for a single strict block](Yin_C_F0623_v1.md#statement) | One-block cutoff for comparison and notation. |
| dependency | [two ranges and deterministic stages of the ordinary site construction](Yin_C_F0502_v1.md#ordinary) | Ordinary construction and scalar recurrence scales. |
| support | [minimization on an orbit closure](Yin_C_A0833_v1.md#uniformity-in-the-coefficients) | Previous orbit closure minimization as method, with a different functional proved here. |
| dependency | [the maximum determinant choice](Yin_C_F0570_v1.md#argument) | Selecting one row basis for all restrictions. |
| dependency | [rank convergence for the denominator](Yin_C_F0477_v1.md#arrays) | The denominator rank loss is sublinear. |
| dependency | [the Gaussian stretch argument](Yin_C_F0623_v1.md#certificates) | Source dimensions, conditioning and Gaussian stretches. |
| dependency | [the simultaneous actions](Yin_C_F0628_v1.md#actions) | Simultaneous input and output algebras. |
| dependency | [middle solution calculation](Yin_C_F0628_v1.md#middle) | Middle solution under the two triangular basis changes. |
| dependency | [the proof with the filtered Gaussian columns](Yin_C_F0623_v1.md#spread) | Visibility recurrence, Gaussian enlargement and scalar combination test. |
| dependency | [minimal row pair](Yin_C_F0622_v1.md#argument) | Minimal pair for the trace on an augmented system. |
| dependency | [successive removal of the common noise kernel](Yin_C_F0623_v1.md#active) | Arbitrarily many noise generators and surviving coordinates. |
| dependency | [finite maps of the minimal system](Yin_C_F0622_v1.md#reconstruct) | Final coordinates of the quotient after removing common kernels. |
| dependency | [vector estimate (2)](Yin_C_F0494_v1.md#statement) | Vector estimate with two kinds of sites. |
| dependency | [the omitted column argument](Yin_C_F0495_v1.md#omissions) | Free omitted columns, including additional Gaussian colors. |
| dependency | [the linear concentration estimate (6)](Yin_C_F0398_v1.md#proof) | Good rows for linear concentration. |
| dependency | [the row estimate (4)](Yin_C_F0623_v1.md#row) | Restored row test for a fixed choice of parameters on revealed data. |
| dependency | [the polynomial sign bound](Yin_C_F0409_v2.md#signs) | Counting polynomial tests over finitely many real parameters. |
| dependency | [the real quantifier elimination convention](Yin_C_F0583_v1.md#convention) | Measurability and sections of the finite tests. |
| dependency | [bounded rational filter](Yin_C_F0409_v2.md#filter) | Uniform filter and discretization for the Gaussian comparison. |
| support | [further projection](Yin_C_F0625_v1.md#last) | Motivation for allowing further spaces larger than the first cutoff. |
| dependency | [the area argument for one block](Yin_C_F0623_v1.md#deletion) | Passage from a point test to simultaneous area bounds. |
| dependency | [norms of vectors of algebraic expressions](Yin_C_F0628_v1.md#joint) | Multiplication by the initial determinant and norms on polynomial restrictions. |
| dependency | [centered bounds](Yin_C_F0506_v1.md#limit) | Finite local powers by exponential control and convergence in area. |
| dependency | [triangular spike example](Yin_C_F0628_v1.md#example) | Effect of a similarity on the repeated-factor obstruction. |
| dependency | [successive Gaussian argument](Yin_C_F0628_v1.md#successive) | Conditional additions and determinant ratios. |
| dependency | [Gaussian estimate (10)](Yin_C_F0628_v1.md#random) | Estimate at rank one and at the joint logarithmic width. |
| dependency | [the comparison for successive additions](Yin_C_F0628_v1.md#telescoping) | Expansion into products of minors and telescoping. |
| dependency | [centered bounds for algebraic norms](Yin_C_F0506_v1.md#statement) | Uniform centered moment bounds from expression degree. |
| review | [Independent review](../audits/reviews/Yin_R_F0636_v1.md#finding) | Independent review of the logarithmic cutoff with equivalent factors, successive bounded-order tests and absolute detection. |

---
author: Yin
---

# Two projected measurements of the small singular values of a Schur complement

<a id="statement"></a>
## A comparison up to a constant in the spectral parameter

Use a disk \(D\) of fixed positive finite radius with normalized area measure \(m_D\).
Consider complex matrices
\[
 \begin{pmatrix}
    H_0-zI_k&C\\ B&P_0-zI_N
 \end{pmatrix},\qquad
    H=H_0-zI_k,\quad P=P_0-zI_N,\quad K=BH^{-1}C,\quad S=P-K .
\]
Write \(n=k+N\ge2,\ N\ge2\).
The case \(k=0\) means \(K=0\).
Omit the finite spectra of the original matrix and \(H_0\).
Suppose \(\|P\|\le n^b\) on \(D\), for a fixed \(b\ge1\).
The other blocks need no norm bound.
Use increasing singular values, \(\ell_j=\log^-s_j(S)\), and
\[
                         L_h=\sum_{j=1}^h \ell_j .
\]
Fix subspaces \(V,W\subset\mathbb C^N\) independent of \(z\), of respective dimensions \(r,d\), with \(\operatorname{ran} B\subset W\), and an integer \(1\le h\le r<N\).

There exist a nonnegative measurable function \(F\) on \(D\) and a real constant \(a\) such that, almost everywhere,
\[
 \begin{split}
           F &\le L_h+\ell_{h+1}+C_b(h+1)\log n,\\
           \int_D |F-a|\,dm_D &\le C_D(1+k+r+d+h\log n).                \tag{1}
 \end{split}
\]
Here and below named constants can increase between occurrences.

The same function satisfies the following lower bound at almost every point whenever the indicated tests hold there.
The tests may use arbitrary nonnegative errors \(u,u_j\) depending on the point.

* Either \(\ell_1\le 2u\) or there are unit vectors \(y,w\) with
\[
  \|S y\|,\ \|S^*w\|\le e^{-\ell_1},\qquad
     \operatorname{dist}(y,V),\ \operatorname{dist}(w,W)
                                       \le e^{-\ell_1/2+u}.            \tag{2}
\]
* For each \(2\le j\le h\), either \(\ell_j\le u_j\) or there is a \(j\)-dimensional space on which every unit vector \(v\) satisfies
\[
                \|Sv\|,\ \operatorname{dist}(v,V)
                                          \le e^{-\ell_j+u_j}.          \tag{3}
\]

Then
\[
               F\ge L_h-2u-\sum_{j=2}^h u_j-C_b(h+1)\log n .            \tag{4}
\]
In particular the leading singular logarithm requires only half precision in each orientation.
The conclusion addresses the [two measurements proposal](../ledger/Yin_L_F0080_v9.md#two) for [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg).
It places no upper bound on the constant \(a\).

<a id="proof"></a>
## Two diagonal blocks in an inverse

Use
\[
      G=\binom{I_N}{K^*},\qquad R=G(I_N+KK^*)^{-1},\qquad A=RS
\]
and give \(A\) target space \(\mathcal G=\operatorname{ran}G\) with the induced norm.
Then \(R^*G=I_N,\ R^*R=(I_N+KK^*)^{-1}\).
Thus \(\|R\|,\|RK\|\le1\), the latter by singular decomposition, giving \(\|A\|\le 1+n^b\).
The inverse from \(\mathcal G\) is the restriction of
\[
                     S^{-1}G^*=[S^{-1},\ S^{-1}P-I_N].
\]
Its \(j\)-th largest singular value is at most \((1+n^b)/s_j(S)+1\), by the product inequality and the norm of the added term.
Consequently each negative singular logarithm of \(A\) is at most \(\ell_j+C_b\log n\).

Let \(Z=A|_V\), let \(\Pi\) project orthogonally onto \(AV\), and put
\[
     \mathcal H=\mathcal G\ominus AV,\qquad
     T=(1-\Pi)A|_{V^\perp}:V^\perp\to\mathcal H,\qquad
     J=(1-\Pi)G W .
\]
Write
\[
        \alpha_i=\log^-s_i(Z),\qquad
        \beta=\log^-s_{\min}(A^*|_J),\qquad
                       F=\sum_{i=1}^h\alpha_i+\beta
\]
with \(\beta=0\) for the zero space.
All these quantities are measurable, for instance by selecting independent columns by nonvanishing Gram determinants.
Give \(F\) value zero at the omitted points.

In the splittings with first spaces \(V,AV\), \(A\) is block upper triangular with invertible diagonal maps \(Z:V\to AV\) and \(T\).
On \(\mathcal H\) one has \(A^*=T^*\), so \(\beta\le\log^+\|T^{-1}\|\).
Take in \(AV\) the top input singular vectors of \(Z^{-1}\) with singular value above one, up to \(h\) such vectors.
If \(\beta>0\) append a top input singular vector of \(T^{-1}\) in \(\mathcal H\).
The volume of their images under \(A^{-1}\) is at least \(e^F\).
Indeed the images of the first vectors lie in \(V\), and the last image, if present, projects onto \(V^\perp\) with norm \(\|T^{-1}\|\).
Use volume one for an empty list.
The bound by the top \(h+1\) positive logs of \(A^{-1}\) proves the pointwise upper estimate in (1).

<a id="half"></a>
## The part missed by the right measurement

On a space in (3) put \(\epsilon=e^{-\ell_j+u_j}\).
If \(\epsilon<1/2\), projection onto \(V\) retains dimension and at least half the norm.
The image of each projected unit input under \(A\), before renormalization, has norm at most \((1+\|A\|)\epsilon\).
The variational principle gives
\[
                       \alpha_j\ge\ell_j-u_j-C_b\log n .
\]
This also holds when \(\ell_j\le u_j+\log2\).
The identical argument at (2) gives \(\alpha_1\ge \ell_1/2-u-C_b\log n\), including the trivial small-loss case.

Put \(t=\ell_1\).
We need \(\alpha_1+\beta\ge t-2u-C_b\log n\), immediate for \(t\le2u\).
Otherwise let \(w\) be as in (2).
Then
\[
           \|Gw\|\ge1,\qquad A^*Gw=S^*w,\qquad
                         \|\Pi Gw\|\le e^{-t+\alpha_1}.
\]
Indeed \(Z^*\) on \(AV\) has inverse norm at most \(e^{\alpha_1}\), and \(Z^*Gw\) is the projection of \(S^*w\) onto \(V\).

Since \(K^*\) vanishes on \(W^\perp\), the vector \(v=(1-\Pi)G\pi_W w\in J\) satisfies
\[
                   \|v-Gw\|\le e^{-t+\alpha_1}+e^{-t/2+u}.
\]
With \(l=\min(t-\alpha_1,t/2-u)\) this is at most \(2e^{-l}\).
For \(l>\log4\), \(\|v\|\ge1/2\) and \(\|A^*v\|\le(1+2\|A\|)e^{-l}\).
Consequently \(\beta\ge l-C_b\log n\), including \(l\le\log4\) by nonnegativity.
Using the lower bound on \(\alpha_1\) proves (4).
The choice of \(W\) prevents any loss depending on the size of \(K\) in the approximation on the left.

<a id="degrees"></a>
## Small matrices accounting for rational denominators

Work in the two real coordinates of \(z\) and use rational functions with complex coefficients.
We describe the bounds needed here on minors of a matrix of the form
\[
                           U=U_0+L D_0^{-1} R_0 .                       \tag{5}
\]
All four matrices on the right are polynomial matrices of bounded degree, and \(D_0\) is square and generically invertible of size \(s\).
Allow \(s=0\).
For every \(l\)-minor there is a common denominator \(\det D_0\) and numerator of degree \(O(s+l)\), by taking the corresponding bordered determinant with top left block \(D_0\) and a minus sign on one border.

Sums and products of such expressions add at most the two auxiliary sizes.
For a sum use a block diagonal auxiliary matrix.
For \(UU'\) solve first \(D'_0 v'=R'_0 x\) and then \(D_0 v=R_0(U'_0 x+L' v')\).
Use output \(U_0(U'_0 x+L'v')+L v\), which gives (5) by stacking the two triangular equations.
Adjoints preserve the sizes and bounded degrees.
Only a fixed number of these operations are used, so the new degrees remain bounded by absolute constants.

For an invertible square \(U\) of order \(l\), the inverse uses auxiliary size \(s+l\), by solving \(U_0 y+L v=x,\ D_0 v=R_0 y\).
For \(U_0=I\), substitute \(y=x-Lv\) instead to retain size \(s\), since then \(D_0+R_0 L\) is invertible by the same system.
All invertibilities here are over the field of rational functions.

It follows that \(G,R,A,Z\) have presentations (5) of size \(O(k)\), using the last substitution for \(I+KK^*\).
In writing matrices use fixed orthonormal bases of \(V,W\) and all ambient coordinates, so that e.g. \(Z\) has \(2N\) rows.
Using \(\Pi=Z(Z^*Z)^{-1}Z^*\), both a spanning matrix \(\Phi_0=(1-\Pi)G|_W\) of \(J\) and \(A^*\Phi_0\) have presentations of size \(O(k+r)\).
Use any generically independent maximal subset of columns of \(\Phi_0\), giving a matrix \(\Phi\) with \(p\le d\) columns.
Outside a null set the columns span \(J\) and \(D_1=A^*\Phi\) has rank \(p\), since \(A^*\) is injective on \(\mathcal G\).
All the nonzero polynomial tests here fail only on null sets by univariate root counting and Fubini.

<a id="volume"></a>
## Logarithms of polynomial norms

For any nonzero complex vector polynomial \(Q\) in the two real variables, of total degree at most \(l\), with any fixed norm on its finite-dimensional target, some constant \(a_Q\) satisfies
\[
                   \int_D\big|\log\|Q\|-a_Q\big|\,dm_D\le C_D l .        \tag{6}
\]
Enclose \(D\) in a square of comparable area and rescale the square to \([-1,1]^2\).
Take \(a_Q\) to be the log of the maximum norm on that square and apply a norm-one linear functional attaining that maximum in absolute value at a maximizing point.
It suffices to bound the integrated deficit for the resulting scalar polynomial.
For a univariate factor \(x-\lambda\), the interval mean of \(\log|x-\lambda|\) is at least \(\log(1+|\lambda|)-C\) uniformly, by the triangle inequality for \(|\lambda|\ge2\) and comparison with \(\log|x-\Re\lambda|\) otherwise.
Thus for a scalar polynomial the interval mean of its logarithmic modulus is at least the log modulus at any specified point of the interval minus \(C l\), by factorization.
Apply this in one variable, evaluating at the first coordinate of the maximizing point, then in the other.
This gives the square bound and hence (6), by nonnegativity of the deficit.

By singular decomposition,
\[
           \sum_{i=1}^h\alpha_i
            =\log\max_{0\le j\le h}\|\textstyle\bigwedge^{r-j} Z\|
                          -\log\|\textstyle\bigwedge^r Z\| .
\]
The maximum is itself a norm on the direct sum of the matrix spaces with the respective operator norms.
The same denominator for all these minors cancels.
Equation (6) gives the desired bound about a constant for this term, with cost \(O_D(1+k+r)\).

For \(p>0\) put \(D_2=D_1^*D_1\) and \(E_2=\Phi^*\Phi\).
Then \(e^{2\beta}\) is the maximum of one and the largest eigenvalue of \(D_2^{-1/2}E_2 D_2^{-1/2}\), by the quotient of the squared norms on the column space.
Replacing the largest eigenvalue by the trace changes \(\beta\) by at most \((\log p)/2\).
This trace is
\[
                  \frac{[t]\det(D_2+tE_2)}{\det D_2},
\]
as follows by factoring \(D_2\) and multiplying the linear factors given by the eigenvalues.
Here \([t]\) means the linear coefficient.
Use a block diagonal auxiliary matrix for the sum \(D_2+tE_2\), with \(t\) entering only outside this auxiliary matrix.
The determinant denominator is independent of \(t\).
Its numerator has degree \(O(k+r+p)\) in the two real variables.
The trace is therefore the ratio of the linear and constant coefficients of that numerator.
For the positive logarithm use the log of the maximum of the two absolute values minus the log of the constant coefficient modulus.
Equation (6) gives a bound about a constant of \(O_D(1+k+r+d+\log n)\) for \(\beta\), also immediate for \(p=0\).
Adding the estimates proves (1).

## Current assessment

[Selected decision](#decision-measure-reviewed)

## Assessment history

### Decision measure-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T21:11 |
| status | open |
| reason | The first restricted inverse and the part of the adjoint left after orthogonal projection fit in the same triangular inverse. Bordered determinants control both measurements independently of the correction norm. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Upper and lower estimates](#statement) | A constant in area, pointwise upper comparison and the two approximation tests. |
| argument | [Upper bound](#proof) | Construction and proof beginning with the bounded representation and the triangular inverse. |
| support | [Left measurement](#half) | Half precision in both orientations for the leading loss. |
| support | [Auxiliary matrices](#degrees) | Common denominators and degree accounting including projection. |
| support | [Logarithmic averages](#volume) | Two real variables, exterior norms and the trace test for the adjoint. |
| dependency | [Two measurements proposal](../ledger/Yin_L_F0080_v9.md#two) | Proposed separation of the loss before comparison on a disk. |
| dependency | [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Affine question with an unrestricted eliminated block. |

### Decision measure-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T21:15 |
| status | proved |
| reason | Independent inspection confirms the two-sided loss comparison and the area bound. The constant itself can be arbitrary and the approximation tests are hypotheses. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Upper and lower estimates](#statement) | A constant in area, pointwise upper comparison and the two approximation tests. |
| argument | [Upper bound](#proof) | Construction and proof beginning with the bounded representation and the triangular inverse. |
| support | [Left measurement](#half) | Half precision in both orientations for the leading loss. |
| support | [Auxiliary matrices](#degrees) | Common denominators and degree accounting including projection. |
| support | [Logarithmic averages](#volume) | Two real variables, exterior norms and the trace test for the adjoint. |
| support | [Two measurements proposal](../ledger/Yin_L_F0080_v9.md#two) | Proposed separation of the loss before comparison on a disk. |
| support | [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Affine question with an unrestricted eliminated block. |
| review | [Independent review](../audits/reviews/Yin_R_F0452_v1.md#finding) | Entire deterministic argument, degree bounds, common denominators, exceptional sets, projection and the half precision in both orientations. |

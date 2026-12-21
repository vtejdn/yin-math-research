---
author: Yin
---

# Linear forms above half rank and their quadratic annihilators

The [rank profiles of C1109](Yin_C_A1109_v1.md#statement) give an upper end for the slopes at each degree.
Keeping track also of how much mass lies near that end improves the bound through successive degrees.
In five variables this puts every nonzero linear form strictly above half rank.
In four variables the same exchange tests, with the constants computed in that dimension, exclude quadratic annihilators.

I developed these estimates on 21 December 2026 UTC as a delegated researcher for Yin on [A0001](../tasks/Yin_T_A0001_v1.md#contract) along [S15](../strategies/Yin_S_A0015.md#route).

## Statement

Let \(Q\) be a discrete group such that the division closure \(D\) of \(\mathbb C Q\) in \(L^0(\mathcal N(Q))\) is a division ring.
Let \(V\) be a unitary representation of dimension \(r\ge1\).
Use the [twisted polynomial algebra of C1102](Yin_C_A1102_v1.md#statement) with right coefficients in \(D\), so \(gv=\rho(g)(v)g\) for \(g\in Q,\ v\in V\).
Write \(S_n=\operatorname{Sym}^n V\otimes_{\mathbb C}D\), \(d_n=\binom{n+r-1}{n}\).
The products of subspaces denote the spans of their products.
For \(0\ne F\in S_1\) set
\[
             a_n=\dim_D\ker(F:S_n\rightarrow S_{n+1})
\]
using right dimensions.

* For \(r\le4\) one has \(a_2=0\).
  The corresponding assertion holds for multiplication on the right, by passing to the conjugate representation.
  This removes the soficity hypothesis of [C426](Yin_C_A0426_v1.md#the-polynomial-ring) for the indicated degrees and unitary actions.
* For \(r=5\), define \(\alpha\) by [analytic rank on the dual unit sphere](Yin_C_A1112_v1.md#a-bound-in-each-degree).
  Then
  \[
               \alpha(F)=\lim_{n\rightarrow\infty}
                  \frac{\dim_D(F S_n)}{d_n}>\frac{101}{200}.         \tag{1}
  \]
  Consequently every polynomial \(G\) with \(FG=0\) satisfies \(\alpha(G)<99/200\).
  For \(G\in S_2\) more is forced.
  There exists \(0\ne H\in S_2\) with \(GH=0\), and
  \[
     \dim_D\ker(G:S_j\rightarrow S_{j+2})\ge
          \begin{cases}
              1& j=2,\\
              4& j=3,\\
              12& j=4,\\
              27& j=5 .
          \end{cases}                                               \tag{2}
  \]
  The left versions follow by reversal, with left dimensions.

The estimates leave open whether the [single possible quadratic line in five variables](Yin_C_A1109_v1.md#a-necessary-cut-for-the-remaining-line) can occur.
They do not give a general domain result.

## Argument

### Propagating the upper part of a rank profile

Use the notation of [C1109](Yin_C_A1109_v1.md#cuts-of-a-space-of-columns).
We recall the needed facts for \(r\ge3\).
For \(A\) a nonzero projection over \(M=\mathcal N(Q)\) and \(X\le\Phi(A)\), where \(\Phi=\Phi_V\) denotes entrywise twisting, the increasing slopes \(z_X\) have mass \(\mathrm t(A)\) and integral \(\mathrm t(X)\) in summed matrix trace.
For \(u_X(e)=\operatorname{rk}(\Phi(e)X)\) the upper part of the law satisfies
\[
 \begin{split}
       D_X(y)&=\int(z_X-y)_+\\
          &=\sup_{e\le A}\big\{\mathrm t(X\wedge\Phi(e))-y\mathrm t(e)\big\}\\
          &=\mathrm t(X)-y\mathrm t(A)+
                 \sup_{p\le A}\big\{y\mathrm t(p)-u_X(p)\big\}.
                                                                    \tag{3}
 \end{split}
\]
Indeed \(p=A-e\) gives the second equality, and the first follows from the optimal cuts in C1109 (3).
In particular \(U\le X\) has \(D_U(y)\le D_X(y)\) over the same \(A\).

Let \(Y(X)\) be the subspace of \(X\otimes V\) symmetric in the last two letters.
The extension denoted by \(X\otimes V\) has projection \(\Phi(X)\).
Write \(B_0=1\) and \(B_n=S_n\ominus F S_{n-1}\) for \(n\ge1\), in the affiliated realization with the symmetric tensor metric.
Then
\[
       b_n=\mathrm t(B_n)=d_n-d_{n-1}+a_{n-1},\qquad
       B_{n+1}=Y(B_n),\qquad
       B_{n+1}\wedge\Phi(U)=Y(U)\quad (U\le B_n).
\]
Use the slopes for \(B_n\) over \(B_{n-1}\), with upper end \(t_n\).
By [C1109 (6) and (9)](Yin_C_A1109_v1.md#successive-symmetric-spaces), for
\[
               f(v)=\frac{rv-1}{v+r-2},\qquad J(v)=v f(v)
\]
we have
\[
            \mathrm t(Y(U))\le\int J(z_U),\qquad
            t_{n+1}\le f(t_n).
\]

Suppose \(t_n\le x\), with \(1\le y<x\).
Convexity of \(J\) and monotonicity of \(f\) give
\[
     J(v)\le f(y)v+
            \frac{x(f(x)-f(y))}{x-y}(v-y)_+
                         \qquad(0\le v\le x).
\]
Use this in the bound for \(Y(U)\), since \(z_U\le x\) for \(U\le B_n\).
Taking the supremum in (3) for \(B_{n+1}\) gives
\[
    D_{B_{n+1}}(f(y))
          \le\frac{x(f(x)-f(y))}{x-y}\,D_{B_n}(y).
\]
Taking \(U=B_n\) gives the companion bound on \(b_{n+1}\).
In particular, given \(x_n,y_n,K_n\) with
\[
            t_n\le x_n,\quad
      \frac{x_n}{x_n-y_n}D_{B_n}(y_n)\le K_n,\qquad 1\le y_n<x_n ,
\]
the bounds persist with
\[
 \begin{split}
     x_{n+1}=f(x_n),\qquad y_{n+1}=f(y_n),\qquad
                          K_{n+1}&=x_{n+1}K_n,\\
      b_{n+1}&\le y_{n+1}b_n+(x_{n+1}-y_{n+1})K_n .                \tag{4}
 \end{split}
\]
Here \(K_n\) bounds a weighted integral and need not be an integer.
Each \(b_n\) is an integer by elimination over \(D\).

### The five-variable calculation

In this part \(r=5\), so \(b_1=4,\ b_2=10\) by [C1104](Yin_C_A1104_v1.md#statement), and \(b_3\le21\) by [C1109](Yin_C_A1109_v1.md#statement).
Let \(E\) be the range projection of \(F\).
If \(Y(E)=0\), the two upper-slope lines in [C1109 (15)](Yin_C_A1109_v1.md#enlarging-the-first-line) give
\[
         u_{B_2}(p)\ge
         \max\{(7/3)h-9/11,\ (63/22)h-16/11\},\qquad
                               h=\mathrm t(p),\quad p\le B_1.
\]
These two lines use only (11), (13), (14) and (6) there, so they hold also if \(a_2=0\).
The second gives \(t_2\le63/22\) by the intersection criterion in (3).
The first gives \(D_{B_2}(7/3)\le10-4(7/3)+9/11=49/33\).
Thus take
\[
            x_2=63/22,\qquad y_2=7/3,\qquad K_2=441/55.
\]
For \(Y(E)\ne0\) we use only \(b_{n+1}\le t_{n+1} b_n\) and the upper end \(t_2\le45/16\) of [C1109 (19)](Yin_C_A1109_v1.md#the-final-two-quadratic-bounds).
That upper end likewise precedes the use of any lower bound on \(a_2\).

Since \(f(1+4/u)=1+4/(u+1)\), put
\[
                P_n(c)=\prod_{i=1}^4(n+c+i).
\]
In the first case \(x_n=1+4/(n+6/41)\), \(y_n=1+4/(n+1)\) and
\[
                 K_n=\frac{441}{55}\frac{P_n(6/41)}{P_2(6/41)}.
\]
In the second \(t_n\le1+4/(n+6/29)\) for \(n\ge2\).
Here are common integer upper bounds, obtained starting at \(b_3\le21\).
\[
 \begin{array}{c|rrrrrr}
            n&3&4&5&6&7&8\\ \hline
            b_n\ \text{at most}&21&40&70&115&178&264 .
 \end{array}                                                        \tag{5}
\]
For verification each next entry, with \(n\) the new index and \(b\) the previous entry, is the floor of
\[
        \max\left\{ y_n b+(x_n-y_n)K_{n-1},\
                              (1+4/(n+6/29))b\right\},
\]
by (4) and the single upper end bound.

In the first case \(K_8=414206520/1696651<264\).
Iterating (4) without further rounding yields
\[
       b_n\le K_8\frac{P_n(6/41)}{P_8(6/41)}
               +(264-K_8)\frac{P_n(1)}{P_8(1)}
                                            \qquad(n\ge8).
\]
Indeed subtracting \(K_{n+1}\) from the inequality in (4) gives \(b_{n+1}-K_{n+1}\le y_{n+1}(b_n-K_n)\).
In the other case \(b_n\le264 P_n(6/29)/P_8(6/29)\).
As \(d_n=P_n(0)/24\), we get
\[
   \limsup_n b_n/d_n\le
       \max\left\{\frac{2997133481}{6065527325},\
                          \frac{31120364}{63143275}\right\}
                                   <\frac{99}{200}.
\]
This implies (1) by \(d_n/d_{n-1}\rightarrow1\) and the sphere comparison of [C1112 (1)](Yin_C_A1112_v1.md#a-bound-in-each-degree).

If \(FG=0\), the analytic range of \(G\) is in the kernel of \(F\), proving the rank restriction.
When \(G\in S_2\) we also have
\[
            \dim_D G S_j\le a_{j+2}
                              = b_{j+3}-(d_{j+3}-d_{j+2}).
\]
For \(j=2,3,4,5\) the bounds (5) give \(14,31,58,99\) respectively for this dimension.
Subtract from \(15,35,70,126\) to prove (2).

### Four variables

Now take \(r=4\), so \(b_1=3\), \(b_2=6\) by [C1104](Yin_C_A1104_v1.md#statement).
Suppose \(a_2\ge1\), so \(b_3=10+a_2\ge11\).
We first record how the arguments of [C1109 (11) and (12)](Yin_C_A1109_v1.md#first-restrictions-in-dimensions-five-and-six) apply here.

For \(e\in M\) a projection, let \(s=\mathrm t(e)\), \(w=u_E(e)\).
On the part of \(E\) killed by \(\Phi(e)\), appending one letter and symmetrizing gives an injection into the symmetric square over \(1-e\).
Thus \(4(1-w)\le10(1-s)\).
The same bound for the reversed form and [C1102 (2) and (3)](Yin_C_A1102_v1.md#twists-and-the-two-supports-of-a-column) give \(c_F\ge2/5\), where \(c_F\) is the lower end of the slopes of \(E\).
If \(Y(E)=0\), the exterior square gives \(4(1-w)\le6(1-s)\) as well.
Otherwise choose \(0\ne H_0\in S_1\) such that \(F\otimes_D H_0\) is symmetric.
Its projection on the old rows \(e\) has rank at least \(2w/5\), by applying the same lower bound to \(H_0\) on the initial projection of \(\Phi(e)F\), as the twisted map has the twist of that initial projection.
On bottom spectral cuts of \(E\) at prices \(v>c_F\), we have \(w>0\) and this rank is at most \(w f(v)\) by the exchange bound on the projected space, whose slopes are at most \(v\) as in C1109 (10).
Hence \(f(c_F)\ge2/5\).
We obtain
\[
  \begin{array}{ll}
       w\ge l(s)=\max\{2s/5,3s/2-1/2\},&Y(E)=0,\\
       c_F\ge1/2,&Y(E)\ne0.
  \end{array}                                                       \tag{6}
\]

In either case \(t_1=4-c_F\le18/5\), \(t_2\le67/28\) and \(t_3\le80/41\).
Thus \(b_3\le6\cdot80/41<12\), so \(b_3=11,\ a_2=1\).
By [C1109 (9)](Yin_C_A1109_v1.md#successive-symmetric-spaces), the support of \(Z_{B_n}\) in \(B_{n-1}\) is full whenever \(b_n>(b_{n-1}-1)t_n\), since a proper support loses at least one unit of dimension over \(D\).
This holds for \(n=2,3\) since \(6>2\cdot67/28,\ 11>5\cdot80/41\).
Applying C1109 (10) twice gives \(z_{B_2}\ge2/5\).

For a projection \(p\le B_1\), let \(h=\mathrm t(p)\) and \(W=E+p\).
Write \(w_j\) for the rank of the projection of \(B_{j+1}\) onto \(p\otimes\operatorname{Sym}^j V\), so \(w_1=u_{B_2}(p)\).
For a space \(X\) of columns let \(K_j(X)\) denote the kernel of symmetrization of the last \(j+1\) letters on \(X\otimes\operatorname{Sym}^j V\).
By [C1109 (13)](Yin_C_A1109_v1.md#enlarging-the-first-line),
\[
         \mathrm t(K_1(W))=4h-w_1,\qquad
         \mathrm t(K_2(W))=10h+1-w_2.                               \tag{7}
\]

If \(Y(E)=0\), apply C1109 (6) and (14) to \(W\) with \(G_1(v)=v(4v-1)/(6+v)\) and the function \(l\) of (6).
Its slopes \(2/5,3/2\) occur on lengths \(5/11,6/11\) with \(\int G_1(l')=9/16\).
Replacing those slopes from the right by \(4\) until their integral increases by \(h\) gives the upper bound for \(\mathrm t(K_1(W))\).
Together with (7) and \(z_{B_2}\ge2/5\), this gives
\[
        w_1\ge L(h)=\max\{2h/5,\,2h-9/16,\,75h/32-33/32\}.
\]
The two breakpoints are \(45/128,15/11\).
By C1109 (5) and (6),
\[
                  b_3\le\int_0^3 J(L')=\frac{195213}{17792}<11,
\]
a contradiction.

Suppose then that \(Y(E)\ne0\).
We claim the two bounds
\[
                   \mathrm t(K_j(W))\le \lambda_j(h+1/2),
            \qquad \lambda_1=12/7,\quad \lambda_2=40/7 .             \tag{8}
\]
We give the constants for the [correction of the second moment in C1109 (17) and (18)](Yin_C_A1109_v1.md#the-positive-partner-in-dimension-five).
Since \(W\ge E\), the slopes of \(W\) lie in \([1/2,4]\).
For slopes \(v\in[7/10,4]\) the functions
\[
                     G_1(v)=\frac{v(4v-1)}{6+v},\qquad
                     G_2(v)=\frac{5v(4v-1)}{7+2v}
\]
of C1109 (6) are at most \(\lambda_j(v-1/2)\), respectively.
Indeed they are convex, agree with the lines at \(4\) and have values \(63/335,3/4\) at \(7/10\).

For the lower slopes let \(X\) be one of the interval spaces for \(W\) in the [partition proof of C1109 (6)](Yin_C_A1109_v1.md#exchange-against-a-symmetric-block).
Let \(D_1\) be the compression of the exchange to \(X\otimes V\), \(I\) its corner identity, \(R\) the projection onto \(Y(X)\) and \(T\) the trace adjoint of the twist.
By C1109 (7),
\[
             D'=D_1-I/6-5R/6,\qquad
             \mathrm t((D')^2)=\mathrm t(T(X)^2)
                    -\frac29\mathrm t(X)-\frac{25}{36}\mathrm t(R).
\]
On \(K_1(X)\) the eigenvalue of \(D'\) is \(-7/6\).
Appending another letter, the compression of \(\Phi(D')\) to \(K_2(X)\) is at most \(-2/3\) times the identity there.
Indeed the two exchanges with the distinguished letter have equal compressions by symmetry of the last pair and their sum acts by \(-1\) on the kernel.
The lifted projection \(\Phi(R)\) is positive.
Tracing out the final letter of the projection onto symmetry of the last pair gives \(5/2\) times the identity.
Thus the squared trace Hilbert norm of this compression is at most \(5\mathrm t((D')^2)/2\).
Consequently
\[
               \mathrm t(K_j(X))\le C_j\mathrm t((D')^2),
                    \qquad C_1=36/49,\quad C_2=45/8 .
\]
The dimensions of the two kernels and of \(Y(X)\) are unchanged under invertible multipliers on the old rows.
We may therefore take the infimum in C1109 (4) for the first term of the moment.

Include the spectral cut \(e\) for \(W\) at \(7/10\) in the partition.
The sum of the positive dimensions \(\mathrm t(R)\) up to this cut is at least the rank of the projection of \(Y(W)\) onto those old rows.
The contribution from \(F\otimes_D H_0\) alone is at least \(2u_E(e)/5\ge\mathrm t(e)/5\).
As the mesh tends to zero, the resulting bound up to the cut is the integral there of
\[
         C_j(v^2-2v/9-5/36)=C_j(v-1/2)(v+1/2-2/9),\qquad v=z_W .
\]
Indeed on each interval of upper endpoint \(\beta\) the infimum of the first term is at most \(\beta\mathrm t(X)\), and \(\mathrm t(X)\) is the integral of the slopes there.
Since \(C_j(7/10+1/2-2/9)\le\lambda_j\) for both \(j\), the same affine bounds now hold after integration over all slopes.
This proves (8) since \(\int_0^1(z_W-1/2)=h+1/2\).

By (7) and (8) we have \(w_1\ge16h/7-6/7\), hence \(t_2\le16/7\) by (3).
It follows that
\[
                 t_3\le19/10,\qquad t_4\le22/13,\qquad t_5\le25/16 .
\]

Take \(0\ne G\in S_2\) with \(FG=0\).
For \(X=S_2\ominus GD\) over \(S_1\) the upper end is at most \(f(4)=5/2\) since \(X\le Y(S_1)\).
Its support is full since \(\mathrm t(X)=9>3\cdot5/2\), using the support argument of C1109 (9) for this projection over \(D\).
Hence \(z_X\ge1/4\).
Now \(Y(X)=S_3\ominus G S_1\), by orthogonality to the symmetrization of \(GD\otimes V\).
The secant of \(J\) on \([1/4,5/2]\), with mass \(4\) and mean \(9/4\), gives
\[
                   \mathrm t(Y(X))\le160/9<18.
\]
Thus \(a_3\ge\dim_D(G S_1)\ge3\), so \(18\le b_4\le11\cdot22/13<19\), giving \(b_4=18\).

Next let \(X'=S_3\ominus\ker(F:S_3\rightarrow S_4)\).
Its upper end over \(S_2\) is at most \(f(f(4))=2\), since \(X'\le Y(S_2)\).
The kernel in degree four contains the products of the preceding kernel with \(S_1\), so its orthogonal complement lies in \(Y(X')\).
Consequently
\[
                   35-a_4\le f(2)(20-a_3)=\tfrac74(20-a_3).
\]
Thus \(a_4\ge6\) and \(b_5\ge27\).
Since \(18>10\cdot22/13\) and \(27>17\cdot25/16\), both \(Z_{B_4}\) and \(Z_{B_5}\) have full support.
Applying C1109 (10) through all four full supports from \(B_5\) back to \(B_2\) now gives \(z_{B_2}\ge4/7\).

The secant of \(J\) on \([4/7,16/7]\) with mass \(3\) and mean \(2\) gives
\[
                    11=b_3\le\int_0^3 J(z_{B_2})
                         \le\tfrac12 J(4/7)+\tfrac52 J(16/7)=11.
\]
Strict convexity forces exactly these two slopes with masses \(1/2,5/2\).
Take the spectral cut \(p\) of \(Z_{B_2}\) at \(1\), so \(h=1/2\).
By the partial integral estimate of C1109 (6), the projection of \(B_3=Y(B_2)\) onto the corresponding old rows has rank \(w_2\le J(4/7)/2=1/7\).
Equations (7) and (8) now give
\[
                 41/7\le 6-w_2=\mathrm t(K_2(W))\le40/7 ,
\]
a contradiction.

This proves the assertion in four variables.
Adding trivial unitary summands embeds the smaller algebras in a four-variable algebra, giving the result for \(r<4\).
The anti-isomorphism to the algebra of the conjugate representation in [C1102](Yin_C_A1102_v1.md#twists-and-the-two-supports-of-a-column) gives the other side of the products.
On the sphere this reversal is adjunction under conjugation of the sphere coordinates, preserving analytic rank.

## Current assessment

[Selected decision](#decision-reviewed-quadratic-partners)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-21T16:20 |
| status | open |
| reason | The upper part of the rank profile, its iteration and the argument with a forced equality case in dimension four await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both dimensions, the two sides of the product, the asymptotic and analytic rank bounds and the forced quadratic annihilator of a quadratic partner. |
| argument | [Upper part](#propagating-the-upper-part-of-a-rank-profile) | Transfer of the weighted positive part and the two recurrences. |
| argument | [Five variables](#the-five-variable-calculation) | Integer bounds, the asymptotic comparison and kernel dimensions of a quadratic partner. |
| argument | [Four variables](#four-variables) | Both cases of the profile, corrected moments and the extremal law forced by a quadratic partner. |
| dependency | [C1102](Yin_C_A1102_v1.md#decision-reviewed-alternating-chains) | Twists, division ring coefficients and reversal for the conjugate representation. |
| dependency | [C1104](Yin_C_A1104_v1.md#decision-reviewed-exterior-cut) | Injectivity on linear forms through dimension five. |
| dependency | [C1109](Yin_C_A1109_v1.md#decision-reviewed-quadratic) | Rank profiles, interval and exchange estimates, full support tests and the numerical bounds in dimension five. |
| dependency | [C1112](Yin_C_A1112_v1.md#decision-initial) | Exact sphere comparison and analytic product rule for homogeneous and arbitrary holomorphic polynomials. |
| support | [C426](Yin_C_A0426_v1.md#decision-reviewed-twisted-polynomials) | Comparison to the domain result under soficity through dimension four. |

### Decision reviewed-quadratic-partners

| Field | Value |
| --- | --- |
| date | 2026-12-21T16:33 |
| status | proved |
| reason | Weighted slope propagation gives the strict five-variable bound. In four variables the forced extremal cuts violate the dimension inequality on the low part. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both dimensions, the two sides of the product, the asymptotic and analytic rank bounds and the forced quadratic annihilator of a quadratic partner. |
| argument | [Upper part](#propagating-the-upper-part-of-a-rank-profile) | Transfer of the weighted positive part and the two recurrences. |
| argument | [Five variables](#the-five-variable-calculation) | Integer bounds, the asymptotic comparison and kernel dimensions of a quadratic partner. |
| argument | [Four variables](#four-variables) | Both cases of the profile, corrected moments and the extremal law forced by a quadratic partner. |
| dependency | [C1102](Yin_C_A1102_v1.md#decision-reviewed-alternating-chains) | Twists, division ring coefficients and reversal for the conjugate representation. |
| dependency | [C1104](Yin_C_A1104_v1.md#decision-reviewed-exterior-cut) | Injectivity on linear forms through dimension five. |
| dependency | [C1109](Yin_C_A1109_v1.md#decision-reviewed-quadratic) | Rank profiles, interval and exchange estimates, full support tests and the numerical bounds in dimension five. |
| dependency | [C1112](Yin_C_A1112_v1.md#decision-initial) | Exact sphere comparison and analytic product rule for homogeneous and arbitrary holomorphic polynomials. |
| support | [C426](Yin_C_A0426_v1.md#decision-reviewed-twisted-polynomials) | Comparison to the domain result under soficity through dimension four. |
| review | [R1069](../audits/reviews/Yin_R_A1069_v1.md#finding) | Both dimension arguments, the numerical bounds and the analytic rank used from the independently inspected C1112. |

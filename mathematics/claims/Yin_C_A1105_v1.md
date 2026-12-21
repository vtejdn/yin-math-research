---
author: Yin
---

# Transferring a rank bound between the factors of a zero product

For two linear forms with zero product the rank of the second factor on a cut of the first gives a lower bound for a second moment.
One can transfer this bound back to the rank of the first factor on every projection.
The transfer works even if no individual tracial algebra realizes the optimal cut.
I used this argument on 21 December 2026 UTC for [A0001](../tasks/Yin_T_A0001_v1.md#contract) along [S15](../strategies/Yin_S_A0015.md#route), continuing [the exterior product test of C1104](Yin_C_A1104_v1.md#cutting-the-exterior-product).

## Statement

Let \(Q\) be a discrete group for which the division closure \(D\) of \(\mathbb C Q\) in \(L^0(\mathcal N(Q))\) is a division ring.
Let \(V\) be a unitary representation of dimension \(r\).
Use the [twisted polynomial algebra of C1102](Yin_C_A1102_v1.md#statement) with right coefficients in \(D\).

* For \(r\le6\), the product of any two nonzero homogeneous linear forms is nonzero.
* The same holds for a finite invariant filtration with successive quotients of dimension at most six given by unitary representations times scalar characters, provided that the character twists are automorphisms of \(D\) and the polynomial action extends to \(D\).
  Over \(\mathbb C Q\) neither extension hypothesis is needed.
  In particular for \(N\lhd L\), \(L/N=Q\), if \(\mathbb C\otimes_{\mathbb Z}N_{\rm ab}\) has such a finite filtration and \(I=\ker(\mathbb C L\rightarrow\mathbb C Q)\), then \(x,y\in I\setminus I^2\) imply \(xy\notin I^3\).

This uses no soficity.
It concerns the first homogeneous product and leaves higher degrees undecided.

### A transfer valid in arbitrary dimension

Use [the notation of C1102](Yin_C_A1102_v1.md#the-exchange-of-the-two-positions) on \(M=\mathcal N(Q)\) and its finite iterated tracial ultrapowers.
Thus \(\tau\) denotes the trace state, \(\mathrm t\) the summed matrix trace, \(\Phi=\Phi_V\) the twist and \(T\) its trace adjoint.
For a nonzero column \(F\) of right coefficients and a nonzero projection \(p\), set
\[
       h=\tau(p),\qquad q=\operatorname{rp}(\Phi(p)F),\qquad
       w=u_F(p)=\tau(q).
\]
Here \(\operatorname{rp}\) denotes the initial projection.
Write \(P(a)\) for the range projection of \(\Phi(a)F\), for invertible \(a\) in the \(p\)-corner of the current algebra, and
\[
          M_F(p)=\inf_a \tau(T(P(a))^2).
\]
Suppose uniformly on these algebras and projections that
\[
          w\ge c h,\qquad M_F(p)\ge \lambda w-B,
              \qquad 0<c\le\lambda,\quad B\ge0 .
\]
Then
\[
                      u_F(p)\ge\lambda\tau(p)-B/c .                 \tag{1}
\]

## Argument

### Near a minimizing projection

Assume \(\lambda>c\), the equality case being immediate.
Let \(b\) be the supremum of \(\lambda h-w\) over all these projections and algebras, also allowing zero.
If \(b>0\), for every \(0<\delta<b\) take a projection with \(b-\delta<\lambda h-w\le b\).
For \(E\le p\), including in further iterated ultrapowers,
\[
       u_F(E)\ge l(\tau E)-\delta,\qquad
       l(t)=\max\{ct,\ w-\lambda(h-t)\}\quad(0\le t\le h).
\]
Indeed the second affine function at \(t\), less \(\delta\), is at most \(\lambda t-b\).
The function \(l\) has endpoints \(0,w\).
We claim the bound
\[
             M_F(p)\le\int_0^h l'(t)^2\,dt+4r\delta
                       =(c+\lambda)w-c\lambda h+4r\delta .          \tag{2}
\]
The integral identity uses \(z^2=(c+\lambda)z-c\lambda\) at the two slopes.

Here are the changes in [C1102 (8)–(12)](Yin_C_A1102_v1.md#varying-the-left-multiplier).
For \(f_0\) the polar part of \(\Phi(p)F\) and any \(\eta>0\) there is a uniform \(\epsilon>0\) for which
\[
       \tau\mathbf1_{[\epsilon,1]}(f_0^*\Phi(E)f_0)
                            \ge l(\tau E)-\delta-\eta\qquad(E\le p).
\]
Otherwise a sequence for \(\epsilon=1/n\) gives a projection in one more ultrapower with support trace at most \(l(\tau E)-\delta-\eta\), by continuous tests vanishing near zero.
That trace is \(u_F(E)\), a contradiction.
For \(H_a=\frac12\log(a^*a)\) and the logarithmic function
\[
      B(a)=\tfrac12\tau\log(f_0^*\Phi(a^*a)f_0)
\]
in the respective \(p\)- and \(q\)-corners, C1102 (9) now uses the error \(2(\eta+\delta)\|H_a\|\).
Integrating \(l'\) against the decreasing quantile of \(H_a\) on \((0,h)\) cancels the endpoint term \(-w\|H_a\|\) because \(l(h)=w\).
Cauchy–Schwarz gives
\[
          B(a)\ge-\|l'\|_2\|H_a\|_2-2(\eta+\delta)\|H_a\|-C_\eta w .
\]
Use \(a_0=p,\ a_{i+1}=\exp(-s T(P(a_i)))a_i\) in the corner.
For \(X_n=n^{-1}\sum_{i<n}\tau(T(P(a_i))^2)\), the unchanged estimates of C1102 (12) imply
\[
          X_n\le \|l'\|_2\sqrt{X_n}+2r(\eta+\delta)+s r^2 w+
                                                  C_\eta w/(ns).
\]
Apply \(2\|l'\|_2\sqrt{X_n}\le \|l'\|_2^2+X_n\), use \(M_F(p)\le X_n\), take \(n\rightarrow\infty\), then let \(s,\eta\downarrow0\).
This gives (2).
No constant \(C_\eta\) needs to work at different choices of \(p\).
Consequently \(c(\lambda h-w)\le B+4r\delta\).
Let \(\delta\downarrow0\) to prove (1).

We also use the full-projection consequence of this calculation.
Whenever \(u_F(p)\ge l(\tau p)\) with \(l\) increasing continuous piecewise linear on \([0,1]\) with endpoints \(0,1\), one has
\[
                M_F(1)\le\int_0^1 l'(t)^2\,dt .                    \tag{3}
\]
Indeed take \(\delta=0\) in the argument for the integral bound, with \(h=w=1\), as in [C1104 (7)](Yin_C_A1104_v1.md#the-second-moment-on-the-full-projection).

### The two spaces of partners

It remains to consider dimension six by [C1104](Yin_C_A1104_v1.md#statement).
Suppose \(FG=0\) for two nonzero linear forms.
For any nonzero \(X\) use the two right \(D\)-spaces of columns \(Y\) defined by
\[
                  J\Phi(X)Y=\pm\Phi(X)Y,
\]
where \(J\) exchanges the tensor positions.
Call these the positive and negative spaces of \(X\).
Thus \(G\) belongs to the negative space of \(F\).
Reversing the product by [C1102 (2)](Yin_C_A1102_v1.md#twists-and-the-two-supports-of-a-column) gives \(G^\# F^\#=0\) for the conjugate representation.
Reversal preserves either sign relation.
Indeed it reverses the order of factors on the balanced tensor, sending the two basis vectors to the conjugate vectors in opposite order and moving the adjointed coefficient across both.
That twist commutes with exchange.

For clarity we record three estimates used below.

1. For any column \(X\ne0\),
   \[
        u_X(p)\ge\max\{h/6,6h-5\},\qquad
        u_{X^\#}(1-q_X)\le1-h,\quad q_X=\operatorname{rp}(\Phi(p)X).
                                                                    \tag{4}
   \]
   This is [C1102 (2)–(3)](Yin_C_A1102_v1.md#twists-and-the-two-supports-of-a-column).
   Thus a bound \(u_{X^\#}(e)\ge1-b(1-\tau e)\), \(b>0\), gives \(u_X(p)\ge h/b\).
   A bound \(u_X(p)\ge c h\) likewise gives \(u_{X^\#}(e)\ge1-(1-\tau e)/c\).

2. If the negative and positive spaces of \(X\) have dimensions \(i,j\), then
   \[
      \begin{split}
         6(1-u_X(p))-i+u_Y(q_X)&\le21(1-h),\\
         6(1-u_X(p))-j+u_Z(q_X)&\le15(1-h) .                        \tag{5}
      \end{split}
   \]
   Use any nonzero negative partner \(Y\) and positive partner \(Z\), setting the corresponding \(u\) term to zero for a zero-dimensional space.
   Indeed cut \(\frac12(1+J)\Phi(X)\) and \(\frac12(1-J)\Phi(X)\) on \(\Phi(1-q_X)\) as in [C1104 (5)](Yin_C_A1104_v1.md#cutting-the-exterior-product).
   Their images are in the corresponding twists of \(1-p\) in the symmetric and exterior squares.
   The kernels before cutting are generated over the affiliated ring by the partner spaces, by elimination over \(D\).
   Projecting the kernel onto \(\Phi(q_X)\) has rank at least that of the indicated column there, giving (5).

3. As in [C1104 (3)–(4)](Yin_C_A1104_v1.md#both-extremal-eigenspaces), the exchange compression on a corner of trace \(6w\) has trace \(w\) and second moment \(\tau(T(P(a))^2)\).
   If the masses at \(-1,+1\) are at least \(xw,yw\), with \(x+y<6\), then
   \[
                M_F(p)\ge w\,L(x,y),\qquad
                L(x,y)=x+y+\frac{(1+x-y)^2}{6-x-y},                \tag{6}
   \]
   provided the mass bounds hold for every multiplier.
   We may use \(x=u_G(q)/w\) and, for any nonzero positive partner \(H\), \(y=u_H(q)/w\), or smaller nonnegative values.
   The two partner ranks give orthogonal subspaces in the compression by applying the adjoint of the twisted polar isometry to the two products.
   For \(p=1\) we may use the two entire dimensions, or lower bounds on them.

By [C1102 (13)](Yin_C_A1102_v1.md#iterating-the-comparison), \(c_F=\inf w/h\ge2/5\).
Hence \(M_F(1)\le 1+5(1-c_F)\le4\) by C1102 (7).
Since \(L(2,0)=17/4\) and \(L(1,3)=9/2\), the negative space has dimension one and the positive space has dimension \(j\le2\).
This argument applies to the first factor of every such zero product, in particular \(G^\#\).

If \(G^\#\) has no positive partner, (5) and (4) give \(c_G\ge2/5\).
Then C1102 (13) gives \(c_F\ge3/4\).
If \(F\) has no positive partner either, (5) allows \(l(t)=\max\{3t/4,1-(5/2)(1-t)\}\) in (3).
The upper bound is \(11/8<L(1,0)=9/5\).
If \(F\) does have a positive partner, (6) with \(x=2/5,\ y=1/6\) gives \(c_F\ge L(2/5,1/6)>3/4\), by using [C1102 (6)](Yin_C_A1102_v1.md#varying-the-left-multiplier) along \(w/h\rightarrow c_F\).
This gives \(M_F(1)<9/4=L(1,1)\).
Apply the argument to \(G^\# F^\#\) as well.
Both first factors must therefore have a positive partner.

### The extra line in the rank bound

Let \(H\) be a nonzero positive partner of \(F\).
Suppose \(c_H\ge t\), where \(t\) will be \(1/6\) or \(1/4\).
Write
\[
             s=1/6,\qquad c=L(s,t),\qquad d=4/3 .
\]
Then \(c_F\ge c\) as above by (6) on projections with \(w/h\rightarrow c_F\).
The function \(x\mapsto L(x,t)\) is convex for \(x+t<6\), since the second derivative of its fractional term is nonnegative.
At \(x=s\) its derivative is \((1+(1+s-t)/(6-s-t))^2\), respectively \(400/289\) and \(6084/4489\), both greater than \(d\).
Whenever \(u_G(q)\ge a w-b\) uniformly with \(a>s,\ b\ge0\), it follows that
\[
             M_F(p)\ge c w+d\big((a-s)w-b\big).
\]
Indeed \(u_G(q)/w\ge s\), and (6) gives the tangent estimate.
If the chosen two lower mass ratios sum to six, approach the first one from below and use the same affine lower bound.
They cannot sum to more than six.
Now (1) gives
\[
      u_F(p)\ge\big(c+d(a-s)\big)h-db/c .                           \tag{7}
\]

First take \(t=1/6\).
The first line of (5) for \(X=G^\#\), with \(i=1,\ Y=F^\#\), gives by (4)
\[
      6(1-u_{G^\#}(e))-1+u_{G^\#}(e)/6\le21(1-\tau e).
\]
Putting \(e=1-\operatorname{rp}(\Phi(q)G)\) and using (4) once more gives
\[
                      u_G(q)\ge(5/18)w-5/126 .
\]
For \(F\), (4), the first line of (5) and (7) thus give \(u_F(p)\ge l_2(h)\) with
\[
  l_2(h)=\max\left\{\frac{26}{51}h,\
            \frac{302}{459}h-\frac{85}{819},\
            \frac{18}{5}h-\frac{96}{35},\ 6h-5\right\}.             \tag{8}
\]
As computed below, \(\int_0^1(l_2')^2<3=L(1,2)\).
This rules out \(j=2\) by (3) and (6) on the full projection.
So every first factor \(F\) of a zero product as above has exactly one positive and one negative partner up to right scalars.

We can now take \(t=1/4\).
Indeed \(H^\#\) has the positive partner \(F^\#\).
If \(H^\#\) has no negative partner, the first line in (5) gives \(c_H\ge2/7\) by (4).
Otherwise it has exactly one positive partner up to right scalars.
Since \(c_F\ge26/51>1/2\), one has \(u_{F^\#}(e)\ge1-2(1-\tau e)\).
The second line in (5) for \(X=H^\#,\ Z=F^\#\) now implies
\[
                     4(1-u_{H^\#}(p))\le15(1-h),
\]
hence \(c_H\ge4/15\).
Both bounds exceed \(1/4\).

Finally the second line of (5) for \(X=G^\#\), with \(j=1\) and dropping its nonnegative partner term, gives \(u_G(q)\ge(2/5)w-1/15\) by (4).
Use this in (7).
For \(F\), (4) and the second line of (5) with \(j=1,\ Z=H\) now yield, together with (7),
\[
  u_F(p)\ge l_1(h)=
        \max\left\{\frac{38}{67}h,\
            \frac{2648}{3015}h-\frac{134}{855},\
            \frac{60}{23}h-\frac{40}{23},\ 6h-5\right\}.            \tag{9}
\]
The two integrals are
\[
     \int_0^1(l_2')^2=\frac{620936}{208845}<3,\qquad
     \int_0^1(l_1')^2=\frac{2877314}{1317555}<\frac94 .
\]
For direct verification write the four lines in each maximum as \(m_i h-b_i\), \(1\le i\le4\), in the order displayed.
The consecutive intersections \((b_{i+1}-b_i)/(m_{i+1}-m_i)\) lie respectively in
\((0.69,0.71),(0.89,0.90),(0.94,0.95)\) for (8) and
\((0.50,0.51),(0.91,0.92),(0.96,0.97)\) for (9).
Thus the integral is \(36-\sum_{i=1}^3(m_i+m_{i+1})(b_{i+1}-b_i)\) in each case.
By (3) the last bound contradicts \(M_F(1)\ge L(1,1)=9/4\).
This proves nonvanishing in dimension six.

The [filtered argument and group expansion of C1104](Yin_C_A1104_v1.md#filtered-actions-and-group-extensions) use only nonvanishing in each quotient dimension.
The same proof therefore gives the stated consequences with the new cutoff.

## Current assessment

[Selected decision](#decision-reviewed-transferred-cut)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-21T15:10 |
| status | open |
| reason | The transfer inequality, the two additional affine bounds and the dimension-six consequences await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | General transfer, dimension-six nonvanishing, filtered representations and the group quotient. |
| argument | [Argument](#argument) | Near minimizers across tracial extensions, corner variation, partner spaces, two estimates for each first factor and the final contradiction. |
| dependency | [C1102](Yin_C_A1102_v1.md#decision-reviewed-alternating-chains) | Twists, reversal, partial trace, exchange, uniform cuts, logarithmic variation and chain comparison. |
| dependency | [C1104](Yin_C_A1104_v1.md#decision-reviewed-exterior-cut) | Smaller dimensions, two masses, exterior cuts, full-projection argument and filtered and nonsplit application. |

### Decision reviewed-transferred-cut

| Field | Value |
| --- | --- |
| date | 2026-12-21T15:15 |
| status | proved |
| reason | Near minimizers yield the additional affine bound in arbitrary dimension. Independent inspection confirms the two resulting strict inequalities, nonvanishing through dimension six and the extension consequences. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | General transfer, dimension-six nonvanishing, filtered representations and the group quotient. |
| argument | [Argument](#argument) | Near minimizers across tracial extensions, corner variation, partner spaces, two estimates for each first factor and the final contradiction. |
| dependency | [C1102](Yin_C_A1102_v1.md#decision-reviewed-alternating-chains) | Twists, reversal, partial trace, exchange, uniform cuts, logarithmic variation and chain comparison. |
| dependency | [C1104](Yin_C_A1104_v1.md#decision-reviewed-exterior-cut) | Smaller dimensions, two masses, exterior cuts, full-projection argument and filtered and nonsplit application. |
| review | [R1062](../audits/reviews/Yin_R_A1062_v1.md#finding) | Full statement, transfer proof, iterated comparisons, arithmetic, filtered cases and both adopted inputs. |

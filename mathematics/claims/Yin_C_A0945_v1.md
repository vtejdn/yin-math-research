---
author: Yin
---

# Sharp area tests for normality at one threshold

Take all complex translates of one operator and count the singular values below a threshold.
Averaging with a linear weight in their squares gives a sharp lower bound independent of the operator.
Equality at any one positive threshold forces normality, even for an unbounded operator.
For bounded operators the excess above a sufficiently large threshold is exactly a constant times the squared Hilbert space norm of the self-commutator.

## Statement

### Two tests

Let \(M\) have a faithful normal tracial state \(\tau\), \(T\in L^0(M)\) and
\[
  D_z=zI-T,\qquad H_z=D_z^*D_z,\quad K_z=D_zD_z^*,\qquad R_z=D_z^{-1}
\]
with the affiliated inverse used off its countable exceptional set.
Let \(dA\) denote planar area.
Set
\[
  \begin{split}
        F(s)&=\frac1\pi\int_{\mathbb C}
                   \tau(1_{[0,s)}(H_z))\,dA(z),\\
        L(s)&=\frac1\pi\int_{\mathbb C}
                   \tau((sI-H_z)_+)\,dA(z)-\frac{s^2}2,\\
        B(t)&=\frac t\pi\int_{\mathbb C}
                   \tau((|R_z|-tI)_+)\,dA(z).
  \end{split}
\]
For every \(s,t>0\),
\[
                  L(s)\ge0,\qquad B(t)\ge1 .                       \tag{1}
\]
Each equality at a single positive parameter is equivalent to normality of \(T\).
The inequalities allow infinity.
For bounded \(T\) put \(a=\inf_{\lambda\in\mathbb C}\|T-\lambda I\|\).
Then
\[
             F(s)=s,\qquad
             L(s)=\frac{1}{12}\|T^*T-TT^*\|_2^2
                                    \quad(s\ge a^2,\ s>0).          \tag{2}
\]
In particular, at large thresholds the unweighted count alone takes its normal value even for nonnormal operators.

### Local comparison

Write \(\nu_u\) for the probabilities at cutoff \(\sqrt u\) in [C944](Yin_C_A0944_v1.md#arbitrary-affiliated-translates).
For every nonnegative convex function \(f\) finite on \((0,\infty)\), with value at zero given by its right limit, one has
\[
        \frac1\pi\tau(f(H_z))\,dA(z)
                         \ \ge\ \int_0^\infty f(u)\nu_u(dz)\,du .   \tag{3}
\]
This is an inequality on all Borel sets, with extended nonnegative integrals.
If \(\tau(\log^+|T|)<\infty\), then for every bounded nonnegative continuous \(\psi\) on the plane,
\[
   \liminf_{t\to\infty}\frac t\pi\int_{\mathbb C}
            \psi(z)\tau((|R_z|-tI)_+)\,dA(z)
                      \ \ge\ \int\psi\,d\mu_T                       \tag{4}
\]
where \(\mu_T\) is the Brown probability.
The same conclusion holds for the measures
\(\frac{2}{\pi s^2}\tau((sI-H_z)_+)\,dA(z)\)
as \(s\downarrow0\).
The tests in (1) concern the actual operator with the given involution.
The [weighted test in C938](Yin_C_A0938_v1.md#two-charts) allows a change of metric.

## Argument

### Convexity on one segment

With \(\kappa_z\) as in C944 the two marginals agree.
For finite positive \(x,y\) put
\[
        b_f(x,y)=\frac{f(x)+f(y)}2-\int_0^1 f((1-v)x+v y)\,dv .
\]
This is nonnegative by the chord inequality.
Almost every \(z\) gives no mass at zero in either marginal, by [C938](Yin_C_A0938_v1.md#exceptional-points-continuity-and-necessity).
Consequently (3) follows by integrating the chord inequality against \(\kappa_z\) and applying [C944 (1)](Yin_C_A0944_v1.md#holomorphic-matrices).
For integrable \(f\) the total mass on the right is \(\int_0^\infty f(u)\,du\).
The excess on the left is
\[
                \frac1\pi\int_{\mathbb C}
                      \int b_f(x,y)\,d\kappa_z(x,y)\,dA(z).         \tag{5}
\]
If a measure on the left has infinite mass, the identity follows by adding the two nonnegative integrals in the chord formula.

Take \(f(x)=(s-x)_+\) and then \(f(x)=t(x^{-1/2}-t)_+\).
Their integrals are \(s^2/2\) and one.
The latter test uses that \(|R_z|\) has the distribution of \(H_z^{-1/2}\) by polar decomposition at an affiliated unit.
This proves (1).
The corresponding normalized functions of \(u\) are probability densities supported in \([0,s]\) and \([0,t^{-2}]\), respectively.
Under the logarithmic hypothesis the lower measures thus converge weakly to the Brown probability by C944.
This gives both limits in (4).

### Rigidity of a single cut

Fix a level \(c>0\).
For almost every \(z\) the law of \(H_z\) has no atom at \(c\).
Indeed on any fixed horizontal line \(z=r+i y\), \(H_z-cI\) has form
\[
                    r^2 I+r A+B,\qquad A,B\in L^0(M).
\]
Its kernel on affiliated columns embeds by \(h\mapsto(h,rh)\) into the \(r\)-eigenspace of \(\left(\begin{smallmatrix}0&I\\-B&-A\end{smallmatrix}\right)\).
The embedding preserves summed dimension since projection on the first component recovers \(h\), by [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns).
The countability result of C938 applied with the normalized two-by-two trace and Fubini prove the assertion.
Measurability follows from the continuity of the singular laws in C944.
The same holds for \(K_z\).

If (1) is an equality take \(c=s\) or \(c=t^{-2}\) in the respective test.
In either case \(b_f(x,y)>0\) whenever \(x<c<y\) or \(y<c<x\), by strict departure from the chord on part of the interval.
Hence (5) forces
\[
                   P_z=1_{[0,c)}(H_z)=1_{[0,c)}(K_z)
                                                \quad\text{a.e. } z .\tag{6}
\]
Indeed the two cross products of a lower projection with the complementary upper projection have trace zero and thus vanish by taking their squared norms.
Since the corresponding spectral projections intertwine \(D_z\), \(P_z\) commutes with \(T\) and its adjoint in the affiliated algebra.
It lies in the von Neumann algebra generated by \(T\) and is central there.
For clarity, this algebra is generated by the polar factor and spectral projections of the modulus of \(T\).
A projection commuting with \(T,T^*\) reduces those operators and hence commutes with all the generators, by spectral calculus and polar decomposition on its two summands.

Choose a countable dense set \(\mathcal E\) of points where (6) holds and no atom occurs at \(c\).
Set \(r_0=\sqrt c\) and \(C=T^*T-TT^*\), possibly unbounded.
For \(z,w\in\mathcal E\) with \(d=|z-w|<r_0\) consider the central intersection \(P_z(I-P_w)\).
There \(T\) is bounded since \(D_z\) has norm at most \(r_0\).
Both \(D_w,D_w^*\) are bounded below by \(r_0\) on this intersection, so both \(D_z,D_z^*\) are bounded below by \(r_0-d\).
Thus the restrictions of \(H_z,K_z\) lie between \((r_0-d)^2 I\) and \(r_0^2 I\).
Their difference \(C\) has norm at most \(2r_0d\) there.
Interchange \(z,w\) for the other difference of the projections.
Consequently \(P_z\) and \(P_w\) agree on \(1_{[\epsilon,\infty)}(|C|)\) whenever \(2r_0d<\epsilon\) and \(d<r_0\).
By joining points of \(\mathcal E\) by finite chains of such steps, the restricted projections all agree.

The meet of the \(P_z\) over \(\mathcal E\) is zero, since two translates at distance greater than \(2r_0\) cannot both have norm at most \(r_0\) on a common nonzero summand.
Their join is the identity.
Otherwise on its nonzero central complement all \(D_z\) for \(z\in\mathcal E\) have inverses bounded by \(1/r_0\), by the two lower bounds and polar decomposition.
The bounded inverse formula with the Neumann series extends this to all \(z\), with a bound of \(2/r_0\) by taking a center within \(r_0/2\).
This gives a bounded entire resolvent in the corner, constant by the scalar Liouville theorem on continuous linear functionals.
The resolvent identity would make its square zero, impossible for an affiliated unit.
Thus \(1_{[\epsilon,\infty)}(|C|)=0\) for every \(\epsilon>0\), giving normality.
Conversely when \(T\) is normal the coupling is on the diagonal, so (5) is zero in both tests.

### Counting without the linear weight

Assume \(T\) bounded.
Translations of \(T\) do not change the area integrals or \(C\).
First take \(s>\|T\|^2\).
In polar coordinates \(z=r e^{i\theta}\) set
\[
  A_\theta=\operatorname{Re}(e^{-i\theta}T),\qquad
  D=(sI-T^*T)^{1/2},\qquad
  Q_\theta=\begin{pmatrix}2 A_\theta&D\\D&0\end{pmatrix}.
\]
For \(r>0\) the trace of the negative subspace of \(H_z-sI\) equals the **summed** trace of \(1_{(r,\infty)}(Q_\theta)\).
Indeed the lower diagonal block of \(rI-Q_\theta\) is strictly positive.
Its Schur complement is
\[
           rI-2A_\theta-r^{-1} D^2=r^{-1}(H_z-sI).
\]
The bounded invertible triangular congruence diagonalizing the two blocks preserves the negative dimension.
To verify this directly, any subspace with strictly negative quadratic form projects injectively into the negative spectral subspace, so has no greater tracial dimension.
The spectral subspace itself has that form.
An invertible congruence transports such subspaces in both directions preserving dimensions by polar decomposition.

Integrating in \(r\) with weight \(r\) gives
\[
            F(s)=\frac{1}{2\pi}\int_0^{2\pi}
                              {\rm tr}\big((Q_\theta)_+^2\big)\,d\theta .
\]
Since \(Q_{\theta+\pi}\) is conjugate to \(-Q_\theta\) by the diagonal sign matrix, this average is half the average of
\(4\tau(A_\theta^2)+2\tau(D^2)\).
The angular average of \(\tau(A_\theta^2)\) is \(\tau(T^*T)/2\).
Thus \(F(s)=s\).
Translating the center gives the same answer for all \(s>a^2\).
The count is continuous at every positive \(s\) by the absence of atoms for almost every \(z\) at that fixed level, with a common bounded integration disk for a neighborhood of the level.
This includes the endpoint \(s=a^2>0\).

### The value of the excess

By integration in the height,
\(L(s)=\int_0^s (F(v)-v)\,dv\), so the preceding calculation makes \(L\) constant above \(a^2\).
We evaluate that constant by averaging from \(R\) to \(2R\) as \(R\to\infty\).

For \(f_s(x)=(s-x)_+\) we have
\[
       b_{f_s}(x,y)=\frac{(s-x)(y-s)}{2(y-x)}
                     \quad(x<s<y),\qquad
          \int_0^\infty b_{f_s}(x,y)\,ds=\frac{(x-y)^2}{12}.
\]
Use symmetry for the opposite order and zero for \(s\) outside the interval.
The integral of \((x-y)^2\) against \(\kappa_z\) is
\(\tau((H_z-K_z)^2)=\|C\|_2^2\), independent of \(z\).
Both marginal supports lie between
\((|z|-\|T\|)_+^2\) and \((|z|+\|T\|)^2\).
For \(R\) sufficiently large the whole integral in \(s\) is therefore captured between \(R\) and \(2R\) for every \(z\) with
\[
                 \sqrt R+\|T\|\le |z|\le\sqrt{2R}-\|T\|.
\]
It vanishes over this range of \(s\) if \(|z|\) is outside the annulus with endpoints \(\sqrt R-\|T\|\) and \(\sqrt{2R}+\|T\|\).
These two annuli both have area \(\pi R+O_T(\sqrt R)\).
Apply (5) and divide the integrals by \(R\).
The two area bounds give exactly \(\|C\|_2^2/12\) in the limit.
This proves (2).

## Current assessment

[Selected decision](#decision-reviewed-threshold-rigidity)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T12:38 |
| status | open |
| reason | Decide whether equality with the normal value at one area cutoff suffices for normality, and whether the defect has a direct operator interpretation. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Sharp inequalities with extended values at every threshold, equality for arbitrary affiliated inputs, local comparison, limiting lower bounds and the exact large-threshold identities in the bounded case. |
| argument | [Argument](#argument) | Convexity, threshold atoms on lines, the two lower projections, propagation on a dense set, the entire corner resolvent, radial Schur complements with summed trace and the averaged excess. |
| dependency | [C944](Yin_C_A0944_v1.md#statement) | Segment formula, equal marginals, positive scale probabilities, spectral continuity and Brown limit with the stated moment. |
| dependency | [C938](Yin_C_A0938_v1.md#exceptional-points-continuity-and-necessity) | Countability of exceptional points of an affiliated inverse, also on the companion matrix. |
| dependency | [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Dimension and spectral kernels on affiliated columns. |

### Decision reviewed-threshold-rigidity

| Field | Value |
| --- | --- |
| date | 2026-12-20T12:42 |
| status | proved |
| reason | Equality makes the two spectral cuts central. Comparison of nearby cuts forces the self-commutator to vanish. At large thresholds radial counting and integration of the segment gaps evaluate the excess exactly. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Sharp inequalities with extended values at every threshold, equality for arbitrary affiliated inputs, local comparison, limiting lower bounds and the exact large-threshold identities in the bounded case. |
| argument | [Argument](#argument) | Convexity, threshold atoms on lines, the two lower projections, propagation on a dense set, the entire corner resolvent, radial Schur complements with summed trace and the averaged excess. |
| dependency | [C944](Yin_C_A0944_v1.md#statement) | Segment formula, equal marginals, positive scale probabilities, spectral continuity and Brown limit with the stated moment. |
| dependency | [C938](Yin_C_A0938_v1.md#exceptional-points-continuity-and-necessity) | Countability of exceptional points of an affiliated inverse, also on the companion matrix. |
| dependency | [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Dimension and spectral kernels on affiliated columns. |
| review | [R903](../audits/reviews/Yin_R_A0903_v1.md#finding) | All inequalities and equalities with the given normalizations, the unbounded case, both limiting comparisons and the constant for the bounded case. |

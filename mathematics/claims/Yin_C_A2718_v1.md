---
author: Yin
---

# An integrated logarithm for two analytic columns at a branch point

For A0006 v2 on S49, [C2715](Yin_C_A2715_v1.md#statement) bounds the negative logarithmic accuracy of observation on a set of given measure at each finite degree.
Here we control the integral of the negative logarithm itself and allow infinitely many nonnegative frequencies.
Only a first moment for one combination of the columns will be needed.

## Statement

Let \(\mathcal H\) be a complex separable Hilbert space.
Use normalized Haar measure on the circle, and let \(p,q\) be analytic \(\mathcal H\)-valued functions in the disk with square summable Taylor coefficients.
Use their Fourier series in \(L^2\) for the boundary values and set
\[
  F_0(t)=\exp\sqrt{2-\cos t},\qquad h(t)=F_0(t)p(e^{it})+q(e^{it}),
  \qquad L^2=\|p\|_2^2+\|q\|_2^2 .
\]
For \(r=3/5\) write
\(L_r^2=\int(\|p(r e^{it})\|^2+\|q(r e^{it})\|^2)\,dt/(2\pi)\).
Assume \(L>0\).
With \(\log^- x=\max(0,-\log x)\) and \(\log^-0=+\infty\), we have
\[
            \int\log^-\frac{\|h(t)\|}{L}\,\frac{dt}{2\pi}
                       \le C\big(1+\log(L/L_r)\big).                   \tag{1}
\]
The constant is numerical.
In particular \(h\) cannot vanish on a set of positive measure.

Suppose \(w=A p+Bq\) for complex scalars \(A,B\), with coefficients \(w_j\) normalized by \(\sum_{j\ge0}\|w_j\|^2=1\).
Then
\[
     \int\log^-\|h(t)\|\,\frac{dt}{2\pi}
       \le C'\left(1+\log^+ L+\log^+\sqrt{|A|^2+|B|^2}
                              +\sum_{j\ge0} j\|w_j\|^2\right).          \tag{2}
\]
The linear order in the first moment cannot be decreased in general, even for scalar polynomials with \(L\) and \(|A|+|B|\) bounded.

## Argument

### Recovering a small disk from a boundary integral

Scale to \(L=1\) for (1).
On the annulus \(2-\sqrt3<|z|<1\) set
\[
                F(z)=\exp\sqrt{2-(z+z^{-1})/2},\qquad H(z)=F(z)p(z)+q(z).
\]
The real part of the radicand is positive there, so the positive-real-part square root continues the one on the circle.
For \(0<\delta\le1\) put \(u_\delta(z)=\tfrac12\log(\|H(z)\|^2+\delta^2)\).
This is smooth and subharmonic since its complex mixed derivative is
\[
   \frac{(\|H\|^2+\delta^2)\|H'\|^2-|\langle H',H\rangle|^2}
             {2(\|H\|^2+\delta^2)^2}\ge0 .
\]
At radius tending to one the functions \(H\) converge in \(L^2\) to \(h\) by square summability and uniform convergence of the scalar multiplier.
For fixed \(\delta\) the function of the vector defining \(u_\delta\) is Lipschitz, giving convergence of the circular means to the boundary mean.
Write \(I_\delta\) for the integral of the negative part of this boundary function.
Its positive part has integral bounded by a numerical constant by the \(L^2\) bound.

By [convexity of circular means in log radius](Yin_C_A2560_v1.md#negative-logarithms-on-real-intervals), compare with the mean on radius \(2/5\) and that boundary mean.
The mean on radius \(2/5\) is bounded above by a constant since both power series have norm at most \((1-|z|^2)^{-1/2}\).
Thus for \(11/20\le |z|\le13/20\) the circular mean at that radius is at most \(C_1-c_1 I_\delta\) with \(c_1>0\).
The constants here and below are independent of dimension and of \(\delta\).

On \(1/2\le |z|\le7/10\) we have \(u_\delta\le C_2\) by the same series bound.
The nonnegative superharmonic function \(C_2-u_\delta\) has area integral at least \(c_2 I_\delta-C_3\) on the smaller closed annulus of the preceding paragraph, by integration in radius.
Cover that smaller annulus by finitely many disks of a common fixed small radius \(b>0\), centered there, with the concentric disks of radius \(4b\) still in the larger annulus.
Some disk has integral of \(C_2-u_\delta\) at least \(c_3 I_\delta-C_4\).
For any point of this disk, the disk of radius \(2b\) about that point contains the selected disk.
The supermean inequality and nonnegativity on the larger disk therefore give, throughout the selected disk,
\[
                              \|H\|\le C_5 e^{-c_4 I_\delta}.           \tag{3}
\]

### Recovering the two columns

Starting at each possible disk center, choose a path in the annulus to \(r=3/5\) and traverse the circle of radius \(r\).
From \(r\) also use a loop inside the unit disk winding once around \(2-\sqrt3\), avoiding zero and winding zero times about zero, and traverse the same circle again after the loop.
Choose piecewise smooth paths avoiding all singularities of the two branches.
The change of sign of the square root around the simple zero gives \(p/F+q\) on the second traversal.

These finitely many paths have bounded length and lie in a compact subset of the punctured disk away from \(2-\sqrt3\).
For some \(a\in(0,b)\) both branches are defined on every disk of radius \(8a\) centered on the paths and uniformly bounded there.
This uses the series bound for \(p,q\) and compactness for the exponential and its inverse.
By the [disk calculation of C2715](Yin_C_A2715_v1.md#recovering-the-two-coefficients), moving at most \(a\) along a path replaces a small bound on radius \(a\) by at most a fixed constant times its square root on the next such disk.
The calculation holds with the Hilbert norm by the vector Cauchy formula or by testing unit linear functionals.
Thus (3) gives a bound \(C_6 e^{-c_5 I_\delta}\) for both continuations on the whole circle of radius \(r\).
There \(|F-F^{-1}|\) is bounded away from zero since the square root has strictly positive real part.
Subtract the continuations to bound \(p\), and then use either one to bound \(q\), giving
\[
                                L_r\le C_7 e^{-c_5 I_\delta}.
\]
As \(L_r>0\), taking logarithms and using monotone convergence of the negative parts proves (1).

### The first moment

Return to arbitrary \(L\) and put \(M=(|A|^2+|B|^2)^{1/2}\).
Cauchy–Schwarz and convexity give
\[
               M^2 L_r^2\ge\sum_{j\ge0} r^{2j}\|w_j\|^2
                         \ge r^{2\sum_{j\ge0}j\|w_j\|^2}
\]
when the moment is finite.
Also \(ML\ge1\).
Thus \(\log(L/L_r)\le\log^+ L+\log^+ M+|\log r|\sum j\|w_j\|^2\) and \(\log^- L\le\log^+ M\).
Using \(\log^-(xy)\le\log^- x+\log^- y\) now gives (2).
For infinite moment (2) is automatic.

For the order of growth take \(p=w=z^n\), \(A=1,\ B=0\) and
\[
                       q=-z^n\sum_{|k|\le n}\widehat F_0(k)z^k.
\]
These are analytic polynomials and \(L\) is bounded by the fixed boundary norm of \(F_0\) plus one.
The scalar function \(F\) is holomorphic on an annulus strictly containing the unit circle, by the same real part test.
Integrating on two fixed circles there, one inside and one outside, gives \(|\widehat F_0(k)|\le C_8 e^{-c_6 |k|}\).
Consequently \(\|h\|_\infty\le C_9 e^{-c_6 n}\).
The left side of (2) grows at least linearly up to an additive constant while the first moment equals \(n\).

## Current assessment

[Selected decision](#decision-reviewed-integrated-branch)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T09:45 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A negative logarithm bound for two analytic Hilbert space columns in terms of an interior norm or one first moment, and necessity of linear growth. |
| argument | [Argument](#argument) | Subharmonic means, a small disk of fixed radius, recovery after continuation and a polynomial truncation example. |
| dependency | [C2560](Yin_C_A2560_v1.md#decision-reviewed-polynomial-model) | Convexity of circular means on an annulus. |
| dependency | [C2715](Yin_C_A2715_v1.md#decision-reviewed-branch-recovery) | The fixed disk propagation estimate and recovery by changing the square root branch. |

### Decision reviewed-integrated-branch

| Field | Value |
| --- | --- |
| date | 2026-12-31T09:49 |
| status | proved |
| reason | At every fixed regularization the boundary means converge. The supermean estimate produces a whole disk of smallness, and a common number of steps to each branch controls both columns. A shifted Laurent truncation gives the linear lower example. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A negative logarithm bound for two analytic Hilbert space columns in terms of an interior norm or one first moment, and necessity of linear growth. |
| argument | [Argument](#argument) | Subharmonic means, a small disk of fixed radius, recovery after continuation and a polynomial truncation example. |
| dependency | [C2560](Yin_C_A2560_v1.md#decision-reviewed-polynomial-model) | Convexity of circular means on an annulus. |
| dependency | [C2715](Yin_C_A2715_v1.md#decision-reviewed-branch-recovery) | The fixed disk propagation estimate and recovery by changing the square root branch. |
| review | [R2702](../audits/reviews/Yin_R_A2702_v1.md#finding) | Independent check of both estimates, Hilbert space and boundary arguments, continuation, normalization and sharp growth. |

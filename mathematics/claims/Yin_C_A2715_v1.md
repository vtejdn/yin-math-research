---
author: Yin
---

# Observation on a measurable arc set with degree growing linearly in the logarithmic accuracy

For A0006 v2 on S49, the degree needed on each circle can grow as the observed set shrinks.
On one region the smooth coefficient of [C2622](Yin_C_A2622_v1.md#operations-on-the-lamps) uses the [analytic branch of C2621](Yin_C_A2621_v1.md#flat-functions-and-two-analytic-branches).
We estimate the loss for a linear expression in this branch.
The same exponential scale fails for quadratic expressions.

## Statement

Give the circle Haar probability and put
\[
                        F_0(t)=\exp\sqrt{2-\cos t}
\]
with positive real square root for real \(t\).
Let \(p,q\) be trigonometric polynomials with both frequency supports in a common integer interval of length \(n\ge0\), counting length as the difference of the endpoints.
For every measurable set \(E\) of measure \(\eta>0\),
\[
             \|pF_0-q\|_{L^2(E)}
                \ \ge\ (\eta/C)^{C(n+1)}
                    \big(\|p\|_2^2+\|q\|_2^2\big)^{1/2}                 \tag{1}
\]
for a fixed \(C>1\).
The measure on \(E\) is the restricted measure, without renormalization.
The same estimate holds for finitely or countably many pairs in a Hilbert sum, allowing the interval to move with the pair at the same length.

The order \(n\log(C/\eta)\) in the negative logarithm is necessary up to constants for small \(\eta\) and \(n\ge1\).
If one allows three coefficient polynomials multiplying \(1,F_0,F_0^2\), the analogous uniform estimate fails even with \(\eta=1\).

## Argument

For the analytic comparison on a real set see [Kovrijkine, Lemma 1 and (8)–(9), pp. 4–6](../literature/pdf/Kov01--arxiv-v1.pdf#page=4).
That comparison uses a disk maximum relative to a value at the center.
Here smallness may hold for an entire linear combination whose two coefficients we need to recover.
We give a direct interpolation argument including the recovery, using the branch point of [C2713](Yin_C_A2713_v1.md#separated-translates-of-the-analytic-background).

### Recovering the two coefficients

Remove a common character so all frequencies lie in \(0,\ldots,n\).
Normalize the rightmost norm in (1) to one, omitting the trivial zero case.
Set \(g=pF_0-q\).
Write \(a>0\) for the number with \(\cosh a=2\).
Continue the germ at zero along a closed path winding once around \(i a\) and around no other zero of \(2-\cos t\), avoiding all zeros.
This is possible since the zeros are the discrete set \(2\pi k\pm i a\).
The zero is simple, so a square root changes sign, as seen by writing the radicand there as a linear factor times a holomorphic unit.
The returning germ is therefore \(p/F_0-q\).

Use paths from any point of \([0,2\pi]\) back to zero on the real axis and then along the real interval on both branches, with the specified loop before the second traversal.
There exist \(r>0\) and \(A>1\) such that at every center on these paths the continued function on the closed disk of radius \(8r\) is bounded by
\[
                                 M=A^{n+1}.
\]
Indeed the compact paths stay a positive distance from the zeros, both branches are bounded on the chosen disks, and the coefficient norms give bounds \(\sqrt{n+1}\exp(C_0 n)\) for the trigonometric polynomials there.
The paths can be taken piecewise smooth with bounded lengths.

On any such disk, a bound \(\delta\) on the concentric disk of radius \(r\) implies a bound \(4\sqrt{M\delta}\) on the disk of radius \(2r\).
The absolute value of each Taylor coefficient of order \(j\) is at most the geometric mean of \(\delta r^{-j}\) and \(M(8r)^{-j}\) by Cauchy's formula.
Sum the geometric series of ratio \(2/\sqrt8\).
Thus the bound propagates to the next disk of radius \(r\) after moving at most \(r\) along the path.
Use a bounded number of steps, covering the real interval and respecting continuation on successive disks.
For some fixed sufficiently large \(K\), a bound \(e^{-K(n+1)}\) on any initial disk centered in that interval of radius \(r\) would make both branches of \(g\) smaller than any prescribed fixed positive tolerance on the whole real interval.
Indeed after \(l\) steps the bound is at most \(16 M^{1-2^{-l}}e^{-2^{-l}K(n+1)}\).
Subtracting gives small \(p\) since \(F_0-F_0^{-1}\ge e-e^{-1}\), and then small \(q\) since \(F_0\) is bounded there.
Choose the tolerance small enough to contradict normalization, and fix \(K\) accordingly.

### Interpolating from the measured set

Write \(b=\|g\|_{L^2(E)}\).
On a subset of \(E\) of measure at least \(\eta/2\) one has \(|g|\le b\sqrt{2/\eta}\).
Partition \([0,2\pi]\) into a fixed number of equal intervals of length at most \(r\).
Some interval with midpoint \(t_0\) contains a part of this subset of ordinary length at least \(c\eta\), for a fixed \(c>0\).

For each integer \(k\ge2\) choose \(k\) points of that part separated by \(c\eta/(3k)\).
Successive deletions of intervals of this radius permit the choice since their total length is less than \(c\eta\).
On \(|t-t_0|\le r\) the interpolation polynomial at the ordered nodes has absolute value at most
\[
                        b\sqrt{2/\eta}\,(C_1/\eta)^k .
\]
Indeed the denominator at the \(j\)-th node, numbering from one, is bounded below in modulus by
\((c\eta/(3k))^{k-1}(j-1)!(k-j)!\).
The numerator in its Lagrange basis polynomial is at most \((2r)^{k-1}\).
Summing uses \(\sum_j 1/((j-1)!(k-j)!)=2^{k-1}/(k-1)!\) and \((k-1)!\ge((k-1)/e)^{k-1}\).

The error is at most \(2 M (2/7)^k\).
In fact with \(w\) the monic product of the linear factors at the nodes the error is the contour integral of
\[
                  \frac{g(z)w(t)}{w(z)(z-t)}\frac{dz}{2\pi i}
\]
on \(|z-t_0|=8r\), by the residues at \(t\) and at the nodes, using continuity at the nodes.
Each factor in the ratio has modulus at most \(2/7\).
Take \(k=B(n+1)\) with a fixed sufficiently large integer \(B\) so the error is at most \(e^{-K(n+1)}/2\).
The recovery argument forces the interpolation bound to exceed \(e^{-K(n+1)}/2\).
This gives (1) after increasing \(C\).
Summing the squared inequalities proves the Hilbert sum assertion.

### Limits of the estimate

For the small set example take \(q=0,\ p(t)=(e^{it}-1)^n\) and the arc \(|t|\le\pi\eta\) modulo \(2\pi\).
The full norm of \(p\) is at least one by its constant coefficient, and the observed norm is at most \(e^{\sqrt3}(\pi\eta)^n\sqrt\eta\).

For the quadratic example put
\[
                   S_j(t)=2\sum_{k=0}^j\frac{(2-\cos t)^k}{(2k)!}.
\]
All three coefficients of \(F_0^2-S_j F_0+1\) use the interval \([-j,j]\) and their combined norm is at least one.
But \(F_0+F_0^{-1}=2\cosh\sqrt{2-\cos t}\).
The supremum of the expression is at most \(2e^{\sqrt3}\sum_{k>j}3^k/(2k)!\), smaller than any fixed exponential in the interval length for all sufficiently large \(j\).

## Current assessment

[Selected decision](#decision-reviewed-branch-recovery)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T09:29 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Degree and measure dependence in a linear observation on one circle, a Hilbert sum version and two limitations. |
| argument | [Argument](#argument) | Branch change, bounded analytic continuation, separated interpolation and the even Taylor series. |
| support | [C2713](Yin_C_A2713_v1.md#decision-reviewed-lamp-direction) | The analytic branch point used in the translate estimate, here continued around once. |
| support | [Kov01, Lemma 1](../literature/pdf/Kov01--arxiv-v1.pdf#page=4) | Related local Remez comparison. The proof here uses interpolation and recovers both coefficients directly. |

### Decision reviewed-branch-recovery

| Field | Value |
| --- | --- |
| date | 2026-12-31T09:33 |
| status | proved |
| reason | Both continuations are controlled along paths of uniformly bounded length. The two factorials in interpolation pay for node spacing, giving the stated linear dependence on width, and the even series supplies the quadratic obstruction. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Degree and measure dependence in a linear observation on one circle, a Hilbert sum version and two limitations. |
| argument | [Argument](#argument) | Branch change, bounded analytic continuation, separated interpolation and the even Taylor series. |
| support | [C2713](Yin_C_A2713_v1.md#decision-reviewed-lamp-direction) | The analytic branch point used in the translate estimate, here continued around once. |
| support | [Kov01, Lemma 1](../literature/pdf/Kov01--arxiv-v1.pdf#page=4) | Related local Remez comparison. The proof here uses interpolation and recovers both coefficients directly. |
| review | [R2699](../audits/reviews/Yin_R_A2699_v1.md#finding) | Independent check of uniform constants, the Hilbert sum, the small set example, quadratic failure and scope of the source comparison. |

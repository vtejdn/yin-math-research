---
author: Yin
---

# Computing the leading power and logarithm of a semialgebraic volume

For subsets of a cube depending semialgebraically on one parameter we give a direct calculation of the leading power and logarithmic degree of volume at zero.
Move successive one-dimensional sections to the left without changing their lengths.
After these rearrangements only comparisons of individual monomials in the defining tests are needed for the two exponents.
A bounded neighborhood of the minimizing faces in logarithmic coordinates gives the leading constant in the limit.

I obtained the proof on 25 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It refines [the volume bound of C1832](Yin_C_A1832_v1.md#volume-estimates) for the calculation of endpoint slopes.
For the general stability of constructible functions under integration compare [Cluckers and Miller, Theorem 1.3](../audits/literature/CM11/readme.md#yin).
Here we prove the needed leading asymptotic directly.

## Statement

Let \(E\subset (0,1)\times[0,1]^d\) be semialgebraic, \(d\ge1\).
Write \(v(t)\) for Lebesgue volume of its section at \(t\).
Either \(v(t)=0\) for all sufficiently small \(t>0\), or
\[
            v(t)\sim C t^\lambda (\log(1/t))^m\quad(t\downarrow0)
                                                                        \tag{1}
\]
with \(0<C<\infty,\ \lambda\in\mathbb Q_{\ge0},\
m\in\{0,\ldots,d-1\}\).
The following rule determines the alternative and the exponents by finitely many real polynomial tests and rational linear inequalities.

Apply the successive fiber rearrangements in [C1832 (2)](Yin_C_A1832_v1.md#volume-estimates) in the \(d\) section coordinates.
Use a quantifier-free description of the resulting downward closed family.
Combine like monomials and discard identically zero polynomials after fixing their signs.
For each monomial \(c t^a X_1^{b_1}\cdots X_d^{b_d}\) use the affine form
\[
                        a+\sum_i b_i y_i .
\]
In the positive orthant \(y_i>0\), take the nonempty open cells defined by strict orderings of the forms within each polynomial.
Use the sign of the coefficient at the least form to evaluate that polynomial's sign on the cell.
Keep the cells accepted by the Boolean tests with these signs.

If no cell remains then \(v\) is eventually zero.
Otherwise let \(P\) be the union of the closures of the kept cells.
Minimize \(\ell(y)=\sum_i y_i\) on \(P\) to obtain \(\lambda\).
The largest dimension of a minimizing face among these closures is \(m\).

## Argument

### Bounded displacement in logarithmic coordinates

The rearrangements are semialgebraic with parameters by [C1832](Yin_C_A1832_v1.md#volume-estimates) and [real quantifier elimination](../audits/literature/Cos00/readme.md#ordered-real-field).
They preserve volume and produce a family decreasing in every coordinate in the sense of downward closure.
Set \(t=e^{-s}\) and write \(A_s\subset[0,\infty)^d\) for the set of \(x\) with \(X_i=e^{-x_i}\) in the rearranged section.
It is upward closed and
\[
                         v(e^{-s})=\int_{A_s}e^{-\ell(x)}\,dx .
\]
Zero coordinates in the original cube do not affect volume.

Choose \(K>0\) so large that if all pairwise gaps of the affine forms for a polynomial at \(x/s\) exceed \(K/s\) in absolute value, the sign is determined by the least form.
Indeed every other monomial is then smaller by a factor at most \(e^{-K}\) times a fixed ratio of absolute coefficients.
There are only finitely many tests.
For large \(s\) the comparisons between forms differing by a nonzero constant automatically meet the gap condition.
There is \(L<\infty\) such that every point \(x\in A_s\) has \(x+u\in sP\) for some \(u\in(0,L)^d\), for all large \(s\).
Indeed the excluded set of \(u\) for a pair of forms with different linear parts has volume at most \(2K L^{d-1}\), by fixing all but a coordinate with nonzero integral coefficient.
Choose \(L\) large enough for the union not to cover the cube.
Since \(x+u\in A_s\) by upward closure, \((x+u)/s\) is in a kept cell.
In particular no kept cells implies eventual zero volume.

Conversely there is \(L'<\infty\) such that
\[
                        sP+L'\mathbf1\subset A_s                        \tag{2}
\]
for all large \(s\), with \(\mathbf1\) the all-ones vector.
In each kept cell choose a point \(w\) where all the strict gaps and coordinates exceed some \(\epsilon>0\).
For \(y\) in its closure the point \((s-D)y+D w\) has positive coordinates and meets the gap condition in the same ordering for fixed \(D>K/\epsilon\) and \(s>D\).
It thus lies in \(A_s\).
It is coordinatewise at most \(s y+D w\), giving (2) by upward closure with a common constant over the cells.
This proof does not require bounded cells.

### Location of the leading contribution

Assume a cell was kept.
The minimum is attained since the sublevel sets of \(\ell\) in the nonnegative orthant are compact.
Each minimizing face is a rational polytope, so \(\lambda\) is rational.
Indeed intersect each cell closure with \(\ell\le R\) for a rational \(R\) above the minima.
On a bounded polyhedron each point is a convex combination of vertices by moving in both directions along lines in its face until another independent constraint becomes active, then iterating.
Vertices solve full rank systems of rational equations.
One may also find the minima by testing vertices of the original closures, since a minimizing vertex of a truncation is below its extra cut.
All minimizing faces lie in \(\ell=\lambda\), so \(m\le d-1\).
Let \(F\) be the union of the minimizing faces.
There is a constant \(C_1\) such that
\[
               {\rm dist}(y,F)\le C_1(\ell(y)-\lambda)
                                  \qquad(y\in P).                       \tag{3}
\]
On each closure truncated at \(\ell=\lambda+1\), if nonempty, use the same vertex argument.
At each nonminimizing vertex the ratio of distance to the value gap is finite.
For a cell meeting \(F\) one can use distance to its own minimizing face, a convex function, and extend the inequality to all convex combinations.
For a cell missing \(F\) compactness gives a positive minimum gap on the truncation.
Above the truncation use \(\|y\|\le\ell(y)\) and compare to one fixed point of \(F\).

Put \(a_s(x)=\ell(x)-s\lambda\).
The displacement bound for \(x\in A_s\) and (3) give
\[
            a_s(x)\ge-C_2,\qquad
            {\rm dist}(x,sF)\le C_3(a_s(x)+C_2+1).                    \tag{4}
\]
In each band \(j\le a_s(x)<j+1\) for integral \(j\ge0\), the portion of \(A_s\) has volume at most \(C_4 s^m (1+j)^d\) for large \(s\).
Indeed each face of dimension \(k\le m\) after dilation is in a ball of radius \(O(s)\) within its affine hull.
Its neighborhood of radius \(O(1+j)\) has volume at most \(C(s+1+j)^k(1+j)^{d-k}\) by orthogonal projection.
Thus in
\[
             s^{-m}e^{s\lambda} v(e^{-s})
                 =s^{-m}\int_{A_s}e^{-a_s(x)}\,dx                     \tag{5}
\]
the part with \(a_s(x)>R\) tends uniformly to zero as \(R\to\infty\).

### Convergence on a bounded band

Fix \(R>0\) and truncate (5) at \(a_s\le R\).
By (4) it suffices to integrate within distance \(D_R\) of \(sF\) for some fixed \(D_R\).
The neighborhoods of the faces of dimension below \(m\) contribute \(o(1)\) after normalization by the same volume bound.
Take the distinct affine \(m\)-planes \(L_i\) spanned by the remaining faces.
For fixed sufficiently large \(K_0\) it therefore suffices to integrate over the union of the cylinders
\[
  x=s y+z,\quad y\in L_i,\quad \|y\|\le K_0,\quad
      z\perp (L_i-L_i),\quad \|z\|\le D_R .
\]
Indeed \(F\) is bounded, so the projections of the indicated neighborhoods lie within these truncations after rescaling, for large \(s\).
Assign intersections to the first cylinder in any fixed order.

In each cylinder Lebesgue measure is \(s^m\,dy\,dz\) with the Euclidean measures in the two factors, using counting measure in dimension zero.
We have \(a_s(s y+z)=\ell(z)\) since \(\ell=\lambda\) on \(L_i\).
Almost every \(y\in L_i\) lies on none of the other planes.
For such \(y\) the distance from \(s y+z\) to each other scaled plane tends to infinity for fixed \(z\), so assignments stabilize.
At each fixed \(y,z\) membership of \(s y+z\) in \(A_s\) also stabilizes.
Indeed each nonnegativity test on the coordinates stabilizes, and each polynomial evaluated there is a finite sum of real exponentials of \(s\) with fixed real coefficients.
Collecting equal exponents gives either identically zero or an eventual sign.
Hence the normalized integral on the band converges by dominated convergence on the bounded coordinate sets.
The uniform tail bound proves existence of a finite limit in (5).

Finally take a minimizing face \(F_0\) of dimension \(m\).
By (2) and upward closure \(A_s\) contains all points
\[
          s y+(L'+1)\mathbf1+z,\qquad
          y\in F_0,\quad z\perp{\rm span}(F_0-F_0),\quad\|z\|\le1 .
\]
This set has volume a fixed positive multiple of \(s^m\) and \(a_s\) is bounded above there.
It gives a positive lower bound in (5), proving (1).

## Current assessment

[Selected decision](#decision-reviewed-volume-leading-term)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-25T02:24 |
| status | open |
| reason | The displacement estimates for unbounded cells, lower-dimensional intersections and the leading limit await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A leading power and logarithmic degree for every one-parameter semialgebraic volume in a cube, and finite tests for both exponents. |
| argument | [Argument](#argument) | Fiber rearrangement, dominant monomial cells, bounds by displacements of the minimizing faces and convergence on bounded bands. |
| dependency | [C1832](Yin_C_A1832_v1.md#decision-reviewed-endpoint-slopes) | Successive semialgebraic fiber rearrangements preserving volume. |
| dependency | [Coste, Theorem 2.6](../audits/literature/Cos00/readme.md#ordered-real-field) | Elimination for the rearrangement with parameters. |
| support | [CM11](../audits/literature/CM11/readme.md#yin) | Comparison with Theorem 1.3 on closure under integration. |

### Decision reviewed-volume-leading-term

| Field | Value |
| --- | --- |
| date | 2026-12-25T02:28 |
| status | proved |
| reason | I accept (1) and the finite rule. As the proof of (5) specifies, the normalized limits on bounded bands give the full constant on subsequently letting their bounds increase without limit. The cells meeting \(F\) in the argument for (3) refer to their closures. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A leading power and logarithmic degree for every one-parameter semialgebraic volume in a cube, and finite tests for both exponents. |
| argument | [Argument](#argument) | Fiber rearrangement, dominant monomial cells, bounds by displacements of the minimizing faces and convergence on bounded bands. |
| dependency | [C1832](Yin_C_A1832_v1.md#decision-reviewed-endpoint-slopes) | Successive semialgebraic fiber rearrangements preserving volume. |
| dependency | [Coste, Theorem 2.6](../audits/literature/Cos00/readme.md#ordered-real-field) | Elimination for the rearrangement with parameters. |
| support | [CM11](../audits/literature/CM11/readme.md#yin) | Comparison with Theorem 1.3 on closure under integration. |
| review | [R1799](../audits/reviews/Yin_R_A1799_v1.md#finding) | Independent inspection of the full statement, both displacements, integration and positivity, with clarifications of the limiting order and cell closures. |

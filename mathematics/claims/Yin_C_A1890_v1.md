---
author: Yin
---

# Square root control of directed returns from closed walk growth

For an integral directed walk divided by a positive integral diagonal, a bound on the exponential growth of closed walks gives a uniform square root estimate for their partial sums.
The only exceptions are finite critical components in the lift.
No symmetry, control of the operator spectral radius or bound on the length of a path back along a directed edge is needed.
The exponent of the diagonal product is optimal at fixed size and fixed number of edges.

I obtained the estimates on 25 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
They quantify the convergence in [C1886](Yin_C_A1886_v1.md#statement).
The issue in extending the argument of [C1885](Yin_C_A1885_v1.md#two-sites-on-a-cyclic-subgroup) is to find a translate with large first-visit weights in both directions.
A finite determinant bounds the return paths that can stay in a finite part of the lift.

## Statement

Take a discrete group and the labelled directed graph of [C1886](Yin_C_A1886_v1.md#statement), with \(k\ge1\) types, positive integral \(D=\operatorname{diag}(d_i)\), nonnegative integral \(W\) and \(K=D^{-1}W\).
Put
\[
           b=\max(1,\#\{\text{edges of the type graph}\}),\qquad
           \Delta=\prod_i d_i .
\]
Each directed labelled edge counts once, independently of its positive weight.
Let \(\mathrm t\) be the summed regular trace and suppose
\[
                     \limsup_n\mathrm t(K^n)^{1/n}\le1 .
\]
For every subset of the labelled edges lift it to the group and ignore orientations.
Let \(m\) be the largest number of sites of one type in any finite connected component so obtained, allowing the empty edge set.
This number is finite and equals one for torsion-free groups.
It is at most the uniform bound on finite subgroup orders when such a bound is available.
Put
\[
                      L=(2k-1)m b\Delta^m.
\]

For each site \(x\) outside the finite strongly connected components of the original lift that are critical in C1886, and \(s>0\),
\[
         R_x(s):=\sum_{n\ge0}\frac{(K^n)_{xx}}{(1+s)^{n+1}}
                           \le\sqrt{\frac{L}{2s}}.                   \tag{1}
\]
On a critical finite component \(R_x(s)\) instead has order \(1/s\) at zero.
In particular, when there are no such components, for \(N\ge1\) and \(0<u<1\)
\[
 \begin{split}
       \sum_{n=0}^N\mathrm t(K^n)&\le 6k\sqrt{LN},\\
       \sum_{n>N}\frac{\mathrm t(K^n)}n&\le 30k\sqrt{L/N},\\
       \sum_{n\ge1}\frac{1-u^n}{n}\mathrm t(K^n)
                                    &\le k\sqrt{2L(1-u)/u}.         \tag{2}
 \end{split}
\]
The power \(s^{-1/2}\) in (1) is necessary even on the line, and at that power the factor \(\Delta^{1/2}\) for torsion-free groups cannot have smaller exponent even at each fixed \(k\ge2\) and fixed \(b=2k\).

## Argument

### Finite sets and the weight of an exit

For a fixed edge subset, right translations take connected components of the unoriented lift to connected components.
The right stabilizer of a component acts freely and transitively on its sites of each represented type, since two components meeting at a site coincide.
Up to translation there are at most \(k\) components.
There are finitely many edge subsets, proving the assertions about \(m\).

Work in the original strongly connected component of \(x\), ignoring all edges leaving it since they cannot contribute to returns.
Write \(u=(1+s)^{-1}\) and use weight \(u k_e\) on each edge, where \(k_e\) is its coefficient in \(K\).
Let \(G_{zy}\) be the total walk weight from \(y\) to \(z\), with empty walks included, and use \(F(y,z)=G_{zy}/G_{zz}\) for the first visit weight, with \(F(y,y)=1\).
All entries within this component are finite by [C1886](Yin_C_A1886_v1.md#components-and-the-finite-case).
We have
\[
           F(y,z)\ge F(y,v)F(v,z),\qquad
           p(y,z):=F(y,z)F(z,y)\le1 ,
\]
by splitting the walks visiting \(v\) at their first visit.
Thus \(p\) is symmetric and satisfies the same product inequality.

If the full component is finite and critical, the sum of the \(R_y(s)\) over it is the ordinary trace of the finite inverse \(((1+s)I-K_C)^{-1}\).
This is the algebraic multiplicity of one divided by \(s\), plus a bounded term by triangularization.
The positive diagonal entries are comparable near zero by appending fixed paths in both directions, proving the assertion in this case.
Assume henceforth that the component is not finite critical.

For an edge \(e:y\to z\) within this component define
\[
                        f_e=u k_e G_{yz}.
\]
It is unchanged by translating the edge, with the corresponding translation of the component.
For distinct endpoints, walks returning to \(y\) without hitting \(z\) have weight \(G_{yy}(1-p(y,z))\), by the first visit decomposition.
Following these returns with \(e\) gives a lower bound on \(F(y,z)\).
Multiplying by \(F(z,y)\) gives \(p(y,z)\ge f_e(1-p(y,z))\), hence
\[
                          p(y,z)\ge f_e/(1+f_e).                    \tag{3}
\]
This holds also for identical endpoints.

Let \(C\) be any finite set in the component containing \(x\) with at most \(m\) sites per type.
For its internal walk series \(G^C\) we claim
\[
                        G^C_{yy}\le\Delta^m\quad(y\in C).            \tag{4}
\]
Every finite restriction has spectral radius at most one by the closed walk bound, as in C1886.
No strongly connected piece of \(C\) has eigenvalue one by the [exclusion of a proper finite critical subset](Yin_C_A1886_v1.md#components-and-the-finite-case).
The determinant of \(I-uK_C\) is positive and nonincreasing from one by the exponential of the negative trace series.
Its value at \(u=1\) is nonzero and at least \(\Delta^{-m}\) by clearing the row denominators.
The analogous determinant after deleting \(y\) is at most one.
The ratio proves (4).

Split returns at the first exit from \(C\).
The internal first visit weight is bounded by the unrestricted one, so
\[
  G^C_{yx}\le F(x,y) G^C_{yy},\qquad
                   F(x,y)G_{xz}\le G_{yz}.
\]
It follows that
\[
    G_{xx}=G^C_{xx}+\sum_{e:y\in C\to z\notin C} G^C_{yx}\, u k_e G_{xz}
             \le\Delta^m\left(1+\sum_{e:y\in C\to z\notin C} f_e\right). \tag{5}
\]
Only edges internal to the full strongly connected component appear here.

### Reaching many translates

Abbreviate \(R=R_x(s)=uG_{xx}\).
Mark every labelled edge within this component and its translates for which
\[
                       f_e\ge a:=\frac{R/\Delta^m-1}{m b}.
\]
For \(R>\Delta^m\) the connected component of \(x\) on the marked edges, ignoring orientations, must be infinite.
Indeed these marks come from a subset of type edges by translation, and every marked lift stays in a strongly connected component.
If the marked component \(C\) were finite it would have at most \(m\) sites per type.
There are at most \(m b\) exiting edges in (5), all unmarked.
Thus (5) gives \(G_{xx}<\Delta^m(1+m b a)=R\), an impossibility.

In this infinite marked component take a spanning tree of the represented types rooted at the type of \(x\), using both directions of traversal.
Going out on the tree, crossing a marked edge in either direction and coming back on the tree gives walks of length at most \(2k-1\).
Their labels, using inverses for reversed traversals, generate the subgroup of returns at this type, since successive inserted tree pieces cancel.
This subgroup is infinite by transitivity of the stabilizer on each represented type.
Its balls of integer radius \(n\) in these generators have size at least \(n+1\), since a finite ball in an infinite connected graph has a neighbor outside it.
Hence we can choose distinct translates \(x_n\) of \(x\), starting with \(x_0=x\), reachable by at most \((2k-1)n\) marked steps.

For \(R>\Delta^m\) put \(q=a/(1+a)\).
By (3) and symmetry of \(p\),
\[
                 p(x,x_n)\ge q^{(2k-1)n}.
\]
Differentiating the convergent diagonal series and counting all possible cuts of each walk gives
\[
  -R_x'(s)=u^2\sum_y G_{yx}G_{xy}
      \ge R^2\sum_{n\ge0}p(x,x_n)
      \ge \frac{R^2}{1-q^{2k-1}}
      \ge\frac{R^2(1+a)}{2k-1}
      \ge R^3/L .
\]
The sum uses sites in the original component, with equal diagonals at translates of \(x\).
When \(R\le\Delta^m\) the term \(y=x\) alone gives \(-R_x'(s)\ge R^2\ge R^3/L\).
Integrating \((R_x^{-2})'\ge2/L\) from a positive lower endpoint and sending it to zero yields (1).

Take \(s=1/N\) in (1) and use \((1+1/N)^{N+1}\le2e<6\) to obtain the first bound of (2).
Sum over \(2^jN<n\le2^{j+1}N\) for the second, using \(6\sqrt2/(1-2^{-1/2})<30\).
The last follows by integrating (1) from zero to \((1-u)/u\), discarding the empty walks and summing over types.

### Sharp powers

For the symmetric walk \(K=(g+g^{-1})/2\) on \(\mathbb Z\) with generator \(g\), Fourier transformation gives the mean of \(1/(1+s-\cos\theta)\) in (1).
Restricting to \(|\theta|\le\sqrt s\) gives a lower bound of order \(s^{-1/2}\) near zero.

For fixed \(k\ge2\) and integers \(n\ge2\) let \(D-W\) be the Gram matrix of
\[
            n v_j-v_{j-1}\quad(2\le j\le k),\qquad (1-g)v_k .
\]
Use diagonal \(D\) with entries \(1\), then \(n^2+1\) at the intermediate types, then \(n^2+2\).
There are \(2k\) edges, and \(\Delta\) has order \(n^{2k-2}\).
Here \(K\) is similar to \(U=D^{-1/2}W D^{-1/2}\) by a positive diagonal, so diagonal walk weights agree.
The self-adjoint \(U\) is at most \(I\) by the Gram form and has norm at most one by testing absolute vectors.
The lift is connected in both directions and infinite.
At each Fourier angle test \(I-U\) on \(D^{1/2}v\) with \(v_j=n^{1-j}\).
The squared norm is at least one, and the form is at most \(4n^{2-2k}\).
Thus for \(s=n^{2-2k}\) the ordinary trace of the inverse of \((1+s)I-U\) at each angle is at least \(1/(5s)\).
After integration and summation over the \(k\) types this is a lower bound for the sum of (1)'s left sides.
It forces a prefactor of order at least \(\sqrt\Delta\) at the claimed power of \(s\).

## Current assessment

[Selected decision](#decision-reviewed-directed-returns)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-25T06:44 |
| status | open |
| reason | The proof using a threshold on the weights of the exiting edges awaits independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A square root bound for directed return sums off the finite critical components, including its uniform constants and sharp powers. |
| argument | [Argument](#argument) | Finite exit comparison, marked components, first visits to repeated types, the derivative estimate and line examples. |
| dependency | [C1886](Yin_C_A1886_v1.md#decision-reviewed-logarithmic-returns) | Entry convergence within a component, finite restrictions and exclusion of critical proper subsets under return growth. |

### Decision reviewed-directed-returns

| Field | Value |
| --- | --- |
| date | 2026-12-25T06:47 |
| status | proved |
| reason | I accept the proof after R1853 checked the exit weights, the growth argument for the marked graph and both sharpness tests. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A square root bound for directed return sums off the finite critical components, including its uniform constants and sharp powers. |
| argument | [Argument](#argument) | Finite exit comparison, marked components, first visits to repeated types, the derivative estimate and line examples. |
| dependency | [C1886](Yin_C_A1886_v1.md#decision-reviewed-logarithmic-returns) | Entry convergence within a component, finite restrictions and exclusion of critical proper subsets under return growth. |
| review | [R1853](../audits/reviews/Yin_R_A1853_v1.md#finding) | Independent inspection of all estimates, the finite critical exception and the sharpness statements. |

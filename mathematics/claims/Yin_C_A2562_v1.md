---
author: Yin
---

# A two-dimensional cut and the entropy bound in six coordinates

I obtained this improvement of [C2421](Yin_C_A2421_v1.md#statement) for Yin on 30 December 2026 UTC on [S42](../strategies/Yin_S_A0042.md#next-discriminating-step-and-decision-conditions) for [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract).
The key case in dimension five uses one plane with two different orders of projection.
Their determinant terms have opposite signs.

## Statement

Assume \(D(J)\), nonnegativity of the omitted-zero logarithm on all square integral group matrices over a discrete group \(J\).
Assume also integral ranks for matrices over \(\overline{\mathbb Q}J\).
Use the regular trace summed on matrix diagonals, real scalar metrics, the actual star-regular closure of \(\mathbb QJ\) and any height \(h\) of [C676, condition 2](Yin_C_A0676_v1.md#statement).
For a projection \(P\) over that closure in \(n\) coordinates set
\[
  r=d(P),\quad \rho=r/n,\quad
  J_B(P)=2h(P)+\mathrm t_P\log(PBP|_P),\qquad
  H(t)=-t\log t-(1-t)\log(1-t).
\]
Here \(d\) is trace dimension, \(\mathrm t_P\) is the restricted trace, and \(0\log0=0\).
Write \(P\) for its range as well.
Suppose
\[
       d(P\cap V)\le\rho\dim V\qquad(V\text{ rational scalar}).       \tag{1}
\]
Rational spaces are extended to the complex numbers and amplified on the group Hilbert space.
For every \(1\le n\le6\) and every real positive definite symmetric \(B\) we have
\[
                   J_B(P)-\rho\log\det B\ge (n/2)H(\rho).            \tag{2}
\]
In five coordinates and ranks two or three the left side is at least \(1.7524\).
In six coordinates under strict inequality in (1) on nonzero proper rational spaces, the lower bounds for \(\min(r,n-r)=1,2,3\) are respectively \(1.3527,1.9499,2.1336\).

For two groups \(J_i\) satisfying the hypotheses separately, use \(G=J_1*J_2\) and
\[
      T(z_1,z_2,x)=(X_1z_1+Y_1 x,X_2z_2+Y_2 x),
      \qquad X_i,Y_i\text{ integral over }J_i .
\]
With at most six common input coordinates \(x\), arbitrary private sizes and arbitrary kernels,
\[
           \mathcal P_G(T)\ge
           \sum_{i=1}^2\big(\mathcal P_{J_i}(X_i)
                          -h_i(\overline{\operatorname{im}}X_i)\big)\ge0.  \tag{3}
\]
Here \(h_i\) are any of the respective heights and \(\mathcal P\) uses the summed trace and omits zero.

## Argument

### Retaining the logarithm of a quotient projection

Use [C2421 (5)–(9)](Yin_C_A2421_v1.md#subspaces-quotients-and-complements).
Dimensions of the subspaces in the rational cuts are integers by [C399 v4](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures).
The left side of (2) is unchanged by rescaling \(B\) and by replacing \(P,B\) with \(P^\perp,B^{-1}\).
The latter substitution preserves (1), including its strict form.
An equality at a proper nonzero space splits the target estimate into two in smaller dimensions with the same density \(\rho\), by (5) there.

For a fixed \(P\) satisfying (1), choose a sequence of metrics of determinant one approaching the infimum in (2), with
\[
                          E(P[B])=\rho I+o(1).
\]
This is [C2421 (7)](Yin_C_A2421_v1.md#finding-the-metric-for-a-projection), whose proof is for arbitrary size.
Here \(E\) takes the entrywise group trace, and \(P[B]\) is the projection onto \(B^{1/2}P\).
The error is in operator norm for fixed \(n\).
The cuts below may depend on the metric.

Let \(W\) be rational of dimension \(l\) with \(0<l<n\), and set \(a=d(P\cap W),\ b=r-a>0\).
Use a basis of \(W\cap\mathbb Z^n\) extended to a unimodular basis.
Write \(B_W\) and \(B_1\) for the restricted and quotient metrics, \(P_0=P\cap W\) in the restricted coordinates, and \(P_1\) for the closed image of \(P\) in the quotient.
By the [weighted height inequality C692 (7)](Yin_C_A0692_v1.md#changing-the-inner-product),
\[
    J_B(P)\ge J_{B_W}(P_0)+J_{B_1}(P_1)
               +b\log\frac{b}{\rho(n-l)}+o(1).                      \tag{4}
\]
Indeed the quotient map in its two metrics identifies on \(B^{1/2}P\) with projection off \(B^{1/2}W\), followed by an isometry.
Writing \(Q\) for the scalar projection onto \(B^{1/2}W\), the sum of its squared singular values is
\(\operatorname{Tr}((I-Q)E(P[B]))=\rho(n-l)+o(1)\).
Its positive singular mass is \(b\).
Jensen in the normalized trace on that support bounds twice its omitted logarithm above by \(b\log(\rho(n-l)/b)+o(1)\).
This proves (4), uniformly in these spaces at fixed dimensions.
For a line we use the stronger estimate separately.
Projection off a primitive shortest vector \(v\) with squared length \(c\), when \(a=0\), gives the gain \(-\log(1-\rho)+o(1)\) of [C2421 (9)](Yin_C_A2421_v1.md#removing-one-short-direction).
Here \(\log\det B_1=-\log c\).

### Two orders of projection in dimension five

Put
\[
  L_j=\log j-\sum_{i=3}^j\frac{i-2}{i(i-1)}\log2\qquad (2\le j\le5).
\]
These are the bounds in [C2421 (3)](Yin_C_A2421_v1.md#statement) for rank one and corank one.
In five dimensions start with \(r=3\), which by duality also gives the result for \(r=2\).
Coprimality makes (1) strict on nonzero proper rational spaces.

Choose a primitive shortest vector \(v\) with \(c\le2^{3/5}\) by [Korkine and Zolotareff](../audits/literature/KZ77/Yin_U001.md#kz77-u001).
Its line has intersection of dimension zero with \(P\).
The image \(P'\) in the four-dimensional quotient has rank three.
For rational subspaces of dimensions \(1,2,3\) there, the intersection ranks are at most \(1,1,2\), respectively.
Indeed take the full preimages of dimensions \(2,3,4\) and use strictness as in C2421 (8).

If \(P'\) satisfies (1) in its own dimension and rank, C2421 (9) gives
\[
                    J_B(P)\ge L_4+\log(5/2)-\tfrac34\log c+o(1).
                                                                        \tag{5}
\]
Otherwise it contains a rational line, the only possible violation by the three bounds just obtained.
Let \(W\) be the full preimage of that line in five coordinates.
Then \(W\) is a rational plane and \(d(P\cap W)=1\).
The latter intersection satisfies (1) inside \(W\) since \(P\) contains no rational line.
The final quotient \(P''\) modulo \(W\) has dimension two in three coordinates and satisfies (1) there.
Indeed preimages of one- and two-dimensional subspaces have dimensions three and four, with intersection ranks at most one and two, and we subtract one to pass to the quotient.

Write \(u=\log\det B_W\).
First remove the line of \(v\) by C2421 (9), then project off the contained line of \(P'\) by C2421 (5), using just contractivity for this second split.
Its squared lattice length in the quotient metric is \(e^u/c\) by the Schur complement, since a basis of \(W\cap\mathbb Z^5\) can start with \(v\).
The contained line is a full coordinate in that split, with height zero.
The last metric has determinant \(e^{-u}\).
This gives
\[
 \begin{split}
 J_B(P)&\ge \log(5/2)+(u-\log c)+L_3-\tfrac23u+o(1)\\
       &=L_3+\log(5/2)-\log c+\tfrac13u+o(1).
 \end{split}                                                         \tag{6}
\]
Next remove the whole plane in the first step, using (4) with \(l=2,\ a=1,\ b=2\).
This gives
\[
 \begin{split}
 J_B(P)&\ge L_2+\tfrac12u+L_3-\tfrac23u+
                               2\log(10/9)+o(1)\\
       &=L_3+\log2+2\log(10/9)-\tfrac16u+o(1).                      \tag{7}
 \end{split}
\]
Both hold for the same metric and plane.
Take one third of (6) and two thirds of (7).
Regardless of the size of the plane determinant, the result, after removing \(o(1)\) in the limit, is at least
\[
       L_3+\tfrac13\big(\log(5/2)-\tfrac35\log2\big)
                     +\tfrac23\big(\log2+2\log(10/9)\big)>1.7524 .
\]
The right side of (5) without \(o(1)\) is greater than \(1.7596\).
This proves the five-dimensional improvement even if the two cases alternate along a minimizing sequence.

### The six-dimensional lattice bound

Let \(\gamma_j\) be the supremum of the squared minimum length of a covolume one Euclidean lattice of dimension \(j\).
These constants are finite by the elementary cube bound.
We need just
\[
                     \gamma_6\le\gamma_5^{5/4}\le2^{3/4}.
\]
The first inequality is [Mordell's inequality as stated by Bacher](../audits/literature/Bac08/readme.md#yin), and the second uses the same five-dimensional bound as above.
Here is the direct argument.
For a six-dimensional lattice of covolume one choose a shortest nonzero dual vector \(w\).
It is primitive, so its integer pairing onto \(\mathbb Z\) is surjective.
The section of the original lattice perpendicular to \(w\) has covolume \(\|w\|\), since the spacing of the parallel layers is \(1/\|w\|\).
The squared minimum of the original lattice is thus at most
\(\gamma_5\|w\|^{2/5}\le\gamma_5\gamma_6^{1/5}\).
Take the supremum and rearrange.

### Six coordinates and two free factors

The result through five is already known.
For six, the zero and full ranks and the equality splits are covered as above.
In the strict case take \(1\le r\le3\) by duality.
Project off a shortest line, disjoint from \(P\) in trace dimension by strictness.
The upper bounds on intersection dimensions in the quotient for scalar dimensions \(1,2,3,4\) are
\[
    \left(\left\lceil r(l+1)/6\right\rceil-1\right)_{l=1}^4
      =
   \begin{cases}
     (0,0,0,0) & r=1,\\
     (0,0,1,1) & r=2,\\
     (0,1,1,2) & r=3 .
   \end{cases}
\]
In each case these are at most \(rl/5\) at the corresponding \(l\).
Thus the five-dimensional estimate applies with \(M_1=L_5,\ M_2=M_3=1.7524\).
The infimum is at least
\[
                  M_r-\frac{3r}{20}\log2-\log(1-r/6)
\]
by C2421 (9) and the six-dimensional lattice bound.
In order of increasing \(r\), these three expressions exceed \(1.3527,1.9499,2.1336\), whereas \(3H(r/6)\) is below \(1.3517,1.9096,2.0795\), respectively.
All decimal comparisons here can be made with rationals.
Expand the logarithms in \(\log2,\log3,\log5\).
For \(x=2,3,5\) use \(t=(x-1)/(x+1)\), lower sum \(2\sum_{j=0}^{30} t^{2j+1}/(2j+1)\) and upper error \(2t^{63}/(63(1-t^2))\).
This proves (2).

Finally use [C2421 (11)–(12) and the two-factor argument there](Yin_C_A2421_v1.md#the-stack-with-private-variables).
The step depending on the number of common inputs is the weighted flag bound of C692 (6), applied on the middle quotient of a metric flag.
The induction giving that bound uses (2) for projections satisfying the complex scalar intersection test, which implies (1), and only restrictions and quotients of no greater size.
Thus it is now available through size six.
The two private-block bounds, the regularized free sum formula and its integration are unchanged.
This yields (3), with the height costs on the original factors.
It gives no sign for arbitrary numbers of common coordinates, nor a uniform estimate independent of path length for all words as asked in S42.

## Current assessment

[Selected decision](#decision-reviewed-six-coordinates)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T15:13 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The entropy bound (2) for the rational test through dimension six, the improved constants for five and six coordinates and the two-factor stack (3) including arbitrary private variables and kernels. |
| argument | [Argument](#argument) | Uniform trace comparison for quotient cuts, two orders for one plane, the dual lattice section, number checks and extension of the two-factor proof. |
| dependency | [C2421](Yin_C_A2421_v1.md#decision-reviewed-five-coordinates) | Metric reduction, complement and quotient formulas, balance along a minimizing sequence, constants through five and the two-factor argument (11)–(12) after the entropy estimate. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Integral ranks in the actual regular closure under the stated algebraic coefficient hypothesis. |
| dependency | [C676](Yin_C_A0676_v1.md#decision-reviewed-heights) | Height setting and axioms. |
| dependency | [C692](Yin_C_A0692_v1.md#decision-reviewed-entropy-bound) | Weighted change of metric and deduction of the rational flag bound through a fixed size. |
| dependency | [KZ77](../audits/literature/KZ77/Yin_U001.md#kz77-u001) | The squared minimum at determinant one in dimension five. |
| support | [Bac08](../audits/literature/Bac08/readme.md#yin) | Mordell's upper bound on the next Hermite constant, proved directly here. |

### Decision reviewed-six-coordinates

| Field | Value |
| --- | --- |
| date | 2026-12-30T15:18 |
| status | proved |
| reason | I verified the two projection orders and the rational comparisons of the constants. I accept R2541 and corrected the local equation references for the line gain to C2421 (9), already used in the proof. The separate estimate (4) is used for the plane. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The entropy bound (2) for the rational test through dimension six, the improved constants for five and six coordinates and the two-factor stack (3) including arbitrary private variables and kernels. |
| argument | [Argument](#argument) | Uniform trace comparison for quotient cuts, two orders for one plane, the dual lattice section, number checks and extension of the two-factor proof. |
| dependency | [C2421](Yin_C_A2421_v1.md#decision-reviewed-five-coordinates) | Metric reduction, complement and quotient formulas, balance along a minimizing sequence, constants through five and the two-factor argument (11)–(12) after the entropy estimate. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Integral ranks in the actual regular closure under the stated algebraic coefficient hypothesis. |
| dependency | [C676](Yin_C_A0676_v1.md#decision-reviewed-heights) | Height setting and axioms. |
| dependency | [C692](Yin_C_A0692_v1.md#decision-reviewed-entropy-bound) | Weighted change of metric and deduction of the rational flag bound through a fixed size. |
| dependency | [KZ77](../audits/literature/KZ77/Yin_U001.md#kz77-u001) | The squared minimum at determinant one in dimension five. |
| support | [Bac08](../audits/literature/Bac08/readme.md#yin) | Mordell's upper bound on the next Hermite constant, proved directly here. |
| review | [R2541](../audits/reviews/Yin_R_A2541_v1.md#finding) | Independent check of (1)–(7), the stronger line estimate and the dimension dependence in the application to two free factors. |

---
author: Yin
---
# Integrating the marked observations without a norm bound

A positive functional on a polynomial algebra can have several representing measures or none.
The marked observations supply further information.
We show that interchanging two columns at arbitrary backgrounds characterizes the tracial realizations with all moments, and that integration loses none of these observations.
No continuity axiom, inverse in the original algebra or bounded action is needed.

## Statement

### Definition of the exchange test

Let \(A\) be a unital complex \(*\)-algebra and \(Q\) a marked point for quadratic cost in [C1068](Yin_C_A1068_v1.md#definition-by-substitution-and-splitting).
Write \(q(C)=Q(\varnothing,C)\).
Use the integral with natural normalization, so the \(J\) here equals \(\log 2\) times the one in C1068,
\[
           J(B,C)=\int_0^1 Q([B,\sqrt t\,C],C)\,dt .
\]
It exists even without bounded left action.
Consider the exchange test for individual columns \(c,d\) at **every** fitting matrix \(B\) of compatible height,
\[
            J(B,c)+J([B,c],d)=J(B,d)+J([B,d],c).                   \tag{1}
\]

The following are equivalent.

1. The exchange test holds.
2. There is a quadratic point \(V\) of [C1059](Yin_C_A1059_v1.md#definition-of-the-spectrum-of-finite-systems) such that
   \[
             J(B,C)=(\log 2)\big(V([B,C])-V(B)\big)               \tag{2}
   \]
   for all blocks.
3. For a unital \(*\)-homomorphism \(\pi:A\rightarrow L^0(\mathcal M)\) into the affiliated algebra of a von Neumann algebra with a faithful normal tracial state \(\tau\), all \(\tau(\pi(x)^*\pi(x))\) are finite and
   \[
        Q(B,C)=\mathrm t_k\big(C^*(I_p+BB^*)^{-1} C\big),\qquad
                   \mathrm t_k=\operatorname{Tr}_k\otimes\tau.     \tag{3}
   \]
   Here \(C\) has size \(p\times k\), and matrices in operator formulas denote their images under \(\pi\).

Every such realization gives a marked point satisfying (1).
The square integrability condition for all elements is equivalent to finiteness of every positive integer moment of \(|\pi(x)|\) for each \(x\).
The potential in (2) is unique and continuous at zero, with
\[
           (\log 2)V(B)=\mathrm t_p\log(I_p+BB^*),\qquad
           q(C)=(\log 2)\lim_{h\downarrow0}\frac{V(\sqrt h\,C)}h .  \tag{4}
\]
It determines \(Q\) and the generated realization up to normal trace preserving isomorphism.
Conversely a quadratic point occurs as such a potential exactly when the limits in (4) are finite for every single entry.
There is no requirement that the polynomial moments determine an operator law uniquely.

## Argument

### Elementary changes in a fitting problem

Use the [automatic consequences in C1068](Yin_C_A1068_v1.md#argument), including independent additivity, splitting into columns, homogeneity \(Q(B,a C)=|a|^2 Q(B,C)\), and invariance under unitary changes of the fitting variables or marked inputs.
We give some details of how the comparison works.
An inequality between sums of squares in formal variables below means that the difference of the two augmented matrices of the forms is a sum of hermitian squares over \(A\).
For a column \(z\) use \(|z|^2=z^*z\).

Adding fitting columns can only decrease the cost, by setting the extra variables to zero.
Also \(Q(aB,C)\le Q(B,C)\) when \(a\ge1\), by replacing the left fitting variables by \(z/a\).
Consequently the integral defining \(J\) has a nonnegative decreasing integrand bounded by \(q(C)\).
Proportional blocks in the fitting position can be merged by scalar unitary rotations, so \([\sqrt r C,\sqrt s C]\) has the effect of \(\sqrt{r+s}\,C\) for \(r,s\ge0\).
For \(s\ge0\) we also have
\[
          Q([B,\sqrt s I_p],C)=\frac{1}{1+s}
                       Q\left(\frac B{\sqrt{1+s}},C\right).          \tag{5}
\]
Indeed with \(a=Cw-Bz\) the identity
\[
      |a-\sqrt s\,v|^2+|v|^2
       =\frac{|a|^2}{1+s}+(1+s)\left|v-\frac{\sqrt s}{1+s}a\right|^2
\]
gives the two comparisons by dropping the last square and by choosing \(v\) to kill it.
The other cost \(|z|^2\) is the same on both sides.

For later use the comparison and additivity give
\[
                  Q(B,C)+Q(B^*,B^*C)\ \ge\ q(C).                  \tag{6}
\]
Indeed, with \(a=Cw\), the difference
\[
     |a-Bz|^2+|z|^2+|B^*a-B^*v|^2+|v|^2-|a|^2
                     = |v-Bz|^2+|z-B^*(a-v)|^2
\]
compares the mark alone with the two systems on the left using independent fitting variables.
The marks there are stacked, so the cost is the sum by the column result in C1068 applied separately to each input.

### Integrating one column at a time

Assume (1).
For \(X\) define \(P(X)\) by starting at zero and summing \(J\) as its individual columns are appended from left to right.
Adjacent transpositions preserve \(P\) by (1), since later backgrounds differ by permutations.
This construction gives
\[
                   P([B,C])-P(B)=J(B,C)                              \tag{7}
\]
even for a block \(C\).

To prove this, first note that by homogeneity
\[
      J(B,\sqrt r\,c)=\int_0^r Q([B,\sqrt t\,c],c)\,dt .
\]
Adding proportional columns successively therefore gives the same increment as merging them, by the rotation above.
The merge does not affect later increments either.
For \(r,h\ge0\), the difference between \(P([B,\sqrt{r+h}\,C])\) and \(P([B,\sqrt r\,C])\) is thus the sum of the increments from appending the columns of \(\sqrt h\,C\) at the latter background.
For each such column the cost along the step lies between its costs at the two endpoint backgrounds, using monotonicity and merging.
Since \(Q\) adds the individual costs, this bounds the difference between
\[
         h Q([B,\sqrt{r+h}\,C],C)\quad\text{and}\quad
         h Q([B,\sqrt r\,C],C).
\]
Sum on partitions of \([0,1]\) and take the limit to obtain (7).
Zero fitting columns make no contribution.

In particular \(P(X)=J(\varnothing,X)\).
It respects direct sums by additivity of independent systems.
It vanishes on zero matrices, \(P(1)=\log 2\) by (5), and \(P(aX)\le a^2 q(X)\) for \(a>0\).
It depends only on \(X^*X\), since for each \(t\) the first part of the cost in \(Q(\sqrt t\,X,X)\) is \(|X(w-\sqrt t\,z)|^2\).

### Adjoint symmetry from exchange

Fix a \(p\)-by-\(n\) matrix \(B\) and abbreviate
\[
          f(s)=Q(\sqrt s B,B),\qquad g(s)=Q(\sqrt s B,I_p).
\]
Compute \(P([\sqrt r B,\sqrt h I_p])\) in the two orders for \(r,h>0\).
Using (5) in (7) gives
\[
 \int_0^r f(s)\,ds+\int_0^h g(r/(1+t))\,\frac{dt}{1+t}
       =p\log(1+h)+\int_0^{r/(1+h)} f(s)\,ds .
\]
Indeed in the second order the added scalar block rescales the fitting matrix and the cost in the integrand together.
Substitution shows that
\(\int_a^r (s f(s)+g(s)-p)\,ds/s=0\)
for every \(0<a<r\).
Since \(f,g\) are nonincreasing, averaging from either side of any positive \(s\) gives \(s f(s)+g(s)=p\) there.
For example on the interval to the right, both functions are at most their endpoint values at \(s\), and on the interval to the left both are at least those values.
Thus
\[
                  Q(B,B)+Q(B,I_p)=p .                              \tag{8}
\]

Apply (6) to \(B,I_p\), then to \(B^*,I_n\).
Adding, the two lower bounds are attained by (8) for the two matrices.
Hence both are equalities and
\[
                       Q(B,B)=Q(B^*,B^*).
\]
Scaling \(B\) by \(\sqrt t\) and integrating gives \(P(B)=P(B^*)\).
In particular \(P\) depends also just on \(BB^*\).
Together with (7) this proves that \(J(B,C)\) depends only on \(BB^*\) and \(CC^*\), and is increasing in \(CC^*\) in the algebraic cone by adding columns.
It decreases with additional fitting columns by its definition.

### Recovering the unmarked comparison

We prove that \(V=P/\log 2\) is a quadratic point.
This is the step that turns the integration rule into an operator representation.
Suppose
\[
       C^*C\le X^*D^*D X,\qquad
       I+S^*S=X^*(I+T^*T)X+Z^*Z .
\]
By adjoint symmetry and (7) we need \(J(S^*,C^*)\le J(T^*,D^*)\).
Monotonicity allows replacement of \(C\) by \(DX\).
For \(a>0\) we obtain
\[
 \begin{aligned}
 \frac{a^2}{1+a^2}J(S^*,X^*D^*)
    &\le J(a[I,S^*],aX^*D^*)\\
    &=J(a[X^*,X^*T^*,Z^*],aX^*D^*)\\
    &\le J(a[X^*,X^*T^*],aX^*D^*)\le J(T^*,D^*).
 \end{aligned}                                                      \tag{9}
\]
For the first line eliminate \(aI\) by (5) inside the integral.
The mark contributes \(a^2/(1+a^2)\), and scaling all remaining fitting columns by \(a/\sqrt{1+a^2}\le1\) can only increase the integrand.
The equality is the given identity of the two background Gram matrices.
Next drop the \(Z^*\) fitting columns.
For the last inequality, at parameter \(t\), take the residual on the right to be
\(d=D^*w-T^*z-\sqrt t D^*v\).
Choose the three left fitting variables as \(d,z,v\).
The residual there is zero and the left variable cost is exactly the right total cost.
This is an allowed substitution over \(A\).
Let \(a\rightarrow\infty\) in (9).
This proves comparison without a factorization over a Hilbert space.
The other axioms and continuity at zero were proved after (7).

By [C1066](Yin_C_A1066_v1.md#the-points-and-their-comparison) the resulting point has a unique generated affiliated tracial realization and the logarithmic formula in (4), using the equal nonzero spectra with multiplicities for the two squares.
Here and below that equality means equality of the measures off zero for the summed traces.
For \(s>0\), (6) yields
\[
             q(C)-s q(C^*C)\le Q(\sqrt s C,C)\le q(C).
\]
Thus \(P(\sqrt h C)/h\rightarrow q(C)\) by integration.
On the represented side monotone convergence of \(h^{-1}\log(1+h t)\) as \(h\downarrow0\) now gives
\[
                          \mathrm t_k(C^*C)=q(C)<\infty .           \tag{10}
\]
Applying this to powers of \(x^*x\) gives all positive integer moments by scalar domination.

### The represented marked point

For any realization as in 3 denote the right side of (3) by \(Q_0(B,C)\).
It is finite since the inner form lies between zero and \(C^*C\).
All logarithmic expressions below are also finite by (10), or directly by square integrability in the converse construction.
The potential in (4) is a quadratic point by [C1066](Yin_C_A1066_v1.md#the-points-and-their-comparison).

The expression \(Q_0\) satisfies the marked rules.
Splitting follows by the summed trace on the diagonal, and normalization is immediate.
Work in the affiliated algebra and put \(Z_0=(I+B^*B)^{-1}B^*C\).
For a matrix \(Z\) of fitting columns one has
\[
  |C-BZ|^2+|Z|^2=C^*(I+BB^*)^{-1}C+
                     (Z-Z_0)^*(I+B^*B)(Z-Z_0).
\]
This follows by multiplication, where \(|F|^2=F^*F\).
In a comparison of marked systems as in C1068 (1), use the minimizing columns on the right, with its marks changed by \(U\).
The substituted left columns have cost at least the displayed minimum for the left system.
Indeed every sum of squares witnessing the comparison remains positive after this affiliated substitution.
Taking the trace of the two minima gives the desired bound since congruence by the scalar contraction \(U\) cannot increase the summed trace of a positive form with finite trace.
For example apply polar decomposition to the product of its square root with \(U\).

Put \(K=I+BB^*\) and \(L=C^*K^{-1}C\).
The [affiliated logarithmic increment in C1062](Yin_C_A1062_v1.md#converse-for-affiliated-matrices) and the polar decomposition of \(K^{-1/2}C\) give
\[
     P([B,\sqrt h\,C])-P(B)=\mathrm t_k\log(I+hL)
       =\int_0^h Q_0([B,\sqrt t\,C],C)\,dt.                          \tag{11}
\]
Here \(P\) denotes the trace logarithm of (4).
For the last equality multiply out
\[
 C^*(K+tCC^*)^{-1}C=L(I+tL)^{-1}
\]
and use nonnegative spectral integration.
The trace is continuous in \(t\ge0\), by domination by \(L\) in its own spectral calculus.
Thus every such realization gives (2) and (1).
Likewise (2) implies (1) for any quadratic point, by telescoping and invariance under column permutation.

### Recovering a mark at zero

Return to the point satisfying (1) and the realization recovered in (10).
By (7), (11) and homogeneity, for each \(h>0\),
\[
 \int_0^h Q([B,\sqrt t\,C],C)\,dt
      =\int_0^h Q_0([B,\sqrt t\,C],C)\,dt .
\]
The left integrand is decreasing and the right one is continuous.
Taking one-sided averages at positive \(t\) proves equality there.
At zero we have \(Q(B,C)\ge Q_0(B,C)\).
This is the step where a possible jump has to be ruled out.

Take \(C\) of width \(k\), choose \(\epsilon>0\), and set
\[
        D=\epsilon C^*C,\qquad
        B'=\binom B0,\quad C'=\binom CD,\quad G=\binom C0,\quad
        B_t=[B',t C'] .
\]
The lower block has \(k\) rows.
For any \(\delta>0\), choose \(t>0\) small enough that
\[
                t^2 C^*C\le\delta(I+t^2D^*D) .                     \tag{12}
\]
This is an algebraic square inequality.
For \(R=C^*C\) the difference is
\(\delta t^2\epsilon^2(R-(2\delta\epsilon^2)^{-1}I)^2+
(\delta-t^2/(4\delta\epsilon^2))I\).
It follows that
\[
                      Q(B,C)\le(1+\delta) Q(B_t,G).                 \tag{13}
\]
In fact write \(a=Cw-Bz\).
The inequality \(|a|^2\le(1+\delta)|a-tCv|^2+(1+\delta^{-1})|tCv|^2\)
and (12) compare the left cost with \(1+\delta\) times the cost on the right with fitting variables \(z,v\).
Implement the factor in (1) of C1068 by dividing the left mark and the substituted \(z\) by \(\sqrt{1+\delta}\), and use homogeneity.

For \(\gamma>0\), substitution by a scalar contraction on the marks and splitting give
\[
 \begin{split}
 Q(B_t,G)
 &\le(1+\gamma) Q(B_t,C')+
           (1+\gamma^{-1})Q\left(B_t,\binom 0D\right)\\
 &\le(1+\gamma)\big(Q_0(B,C)+q(D)\big)
                        +(1+\gamma^{-1})q(D).
 \end{split}                                                       \tag{14}
\]
The first bound uses the two coefficients \(1/\sqrt{1+\gamma}\) and \(-1/\sqrt{1+\gamma^{-1}}\) on the correspondingly enlarged pair of marks.
Their squared moduli sum to one.
In the second bound \(Q(B_t,C')=Q_0(B_t,C')\) since \(t>0\).
Drop the extra columns for \(Q_0\) and use independent additivity and (10).
The last cost is bounded by the cost of its mark alone.

In (13)–(14) take \(\delta=\gamma=\epsilon\) and let \(\epsilon\downarrow0\).
The choice of \(t>0\) may vary, while \(q(D)=\epsilon^2q(C^*C)\).
We get \(Q(B,C)\le Q_0(B,C)\), proving equality in all cases.
No density assertion about an unbounded graph domain was needed.

Finally (7) forces \(V(X)=J(\varnothing,X)/\log 2\).
A quadratic point with finite single entry limits in (4) has no scale invariant term by [C1062](Yin_C_A1062_v1.md#the-limit-at-zero).
By C1066 and monotone convergence its realization satisfies the required square integrability on every element.
Equation (11) constructs the marks and also recovers them by division by \(h\) and passage to zero.
This proves all the claims, with empty blocks contributing zero.

## Current assessment

[Selected decision](#decision-reviewed-unbounded-exchange)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-21T11:08 |
| status | open |
| reason | The exchange test yields the full potential comparison via adjoint symmetry, with a separate argument excluding lost values of marks at zero. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All marked points in a quadratic background, column exchange, tracial realization, all moments, potentials and recovery. |
| argument | [Argument](#argument) | Integration by partitions, saturation, symmetry, comparison, affiliated realization, the extra rows excluding a jump and the converse. |
| dependency | [C1068](Yin_C_A1068_v1.md#decision-reviewed-marked-systems) | The two marked rules and automatic identities before boundedness, including addition for a stacked single column and independent fitting variables. |
| dependency | [C1059](Yin_C_A1059_v1.md#definition-of-the-spectrum-of-finite-systems) | Definition of the quadratic comparison. |
| dependency | [C1066](Yin_C_A1066_v1.md#decision-reviewed-general-representation) | Tracial realization and uniqueness of continuous points over arbitrary algebras with involution. |
| dependency | [C1062](Yin_C_A1062_v1.md#decision-reviewed-scale-decomposition) | The generator test, logarithmic increments on affiliated matrices and the scalar spectral integral. |

### Decision reviewed-unbounded-exchange

| Field | Value |
| --- | --- |
| date | 2026-12-21T11:18 |
| status | proved |
| reason | Column exchange yields the comparison by saturation and adjoint symmetry. A small additional row rules out jumps at zero and recovers the marked law even for unbounded variables. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All marked points in a quadratic background, column exchange, tracial realization, all moments, potentials and recovery. |
| argument | [Argument](#argument) | Integration by partitions, saturation, symmetry, comparison, affiliated realization, the extra rows excluding a jump and the converse. |
| dependency | [C1068](Yin_C_A1068_v1.md#decision-reviewed-marked-systems) | The two marked rules and automatic identities before boundedness, including addition for a stacked single column and independent fitting variables. |
| dependency | [C1059](Yin_C_A1059_v1.md#definition-of-the-spectrum-of-finite-systems) | Definition of the quadratic comparison. |
| dependency | [C1066](Yin_C_A1066_v1.md#decision-reviewed-general-representation) | Tracial realization and uniqueness of continuous points over arbitrary algebras with involution. |
| dependency | [C1062](Yin_C_A1062_v1.md#decision-reviewed-scale-decomposition) | The generator test, logarithmic increments on affiliated matrices and the scalar spectral integral. |
| review | [R1028](../audits/reviews/Yin_R_A1028_v1.md#finding) | All implications, integrals, trace representation, pointwise recovery, the extra row argument and all inputs. |

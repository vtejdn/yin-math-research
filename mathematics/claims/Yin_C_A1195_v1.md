---
author: Yin
---
# First variations of marked observations detect algebraic membership

A state on a normed algebra can fail to distinguish an algebraic subspace from its norm closure.
There is a way to ask an exact question using the same marked observations.
Fix a faithful state, keep its values as the first coordinate in a lexicographic order and examine the second coordinates compatible with comparison and splitting.
For the bounded parts of the two group closures, these variations distinguish individual members of the smaller algebra.
The necessary variations can be realized on any finite list of observations by ordinary states, using vectors of finite support for group algebras.

I developed this test for Yin on 22 December 2026 UTC for [the problem of deleting the local test in A0003](../tasks/Yin_T_A0003_v3.md#contract).
I use the [bilateral comparison of C1186 v2](Yin_C_A1186_v2.md#bilateral-valuations-and-the-spectrum).
The second coordinate by itself is not required to be a positive function.

## Statement

### Variations at a faithful state

Let \(B\) be a unital star subalgebra of a von Neumann algebra \(\mathcal M\) with faithful normal tracial state \(\tau\).
Assume \((I+X^*X)^{-1}\) has entries in \(B\) for each finite matrix \(X\) over \(B\).
Use the quadratic bilateral valuations of C1186 v2.
For an observation \(o\) with fitting block \(X\) and marked block \(C\) define the following element of the selfadjoint real space \(B_{\rm sa}\).
\[
      K({\rm L},X,C)=\sum_j \big(C^*(I+XX^*)^{-1}C\big)_{jj},
           \qquad K({\rm R},X,C)=K({\rm L},X^*,C^*).                \tag{1}
\]
The marks on the left are columns and those on the right are rows.

A first variation assigns a second coordinate \(d(o)\in\mathbb R\) to each observation so that
\[
                        \big(\tau K(o),d(o)\big)                    \tag{2}
\]
satisfies Definition 2 of C1186 v2 with coordinatewise addition, lexicographic comparison and normalization \((1,0)\).
We call the variation homogeneous if
\[
               d({\rm L},\varnothing,t x)=t^2 d({\rm L},\varnothing,x)
                          \qquad(x\in B,\ t\in\mathbb R).             \tag{3}
\]

All first variations, without (3), are exactly
\[
    \boxed{\quad d(o)=\eta(K(o)),\qquad
          \eta:B_{\rm sa}\longrightarrow\mathbb R\text{ additive},
                           \quad\eta(1)=0 .\quad}                   \tag{4}
\]
The map \(\eta\) is unique.
Condition (3) is equivalent to real linearity of \(\eta\).
It is also equivalent to each of the following requirements.

* On any finite list the coordinates \(d(o)\) are simultaneous derivatives at zero of the ordinary observations of states with densities \(1+t h\) against \(\tau\), for one selfadjoint \(h\) of trace zero and all sufficiently small real \(t\).
* On any finite list the coordinates are simultaneous derivatives at zero along vector states with normalized vectors proportional to \(1+t h/2\) in \(L^2(\mathcal M,\tau)\), for one such \(h\).

In both statements \(h\) may be required to lie in **any prescribed** unital star subalgebra of \(\mathcal M\) dense in \(L^2(\mathcal M,\tau)\).
No one vector is required to work on all finite lists.

### The two group closures

For a discrete group \(G\) use the regular unitaries, \(M=\mathcal N(G)\), \(U=L^0(M)\), and let \(D,R\) be the actual division and regular closures of \(\mathbb CG\) in \(U\).
Put \(B_D=D\cap M,\ B_R=R\cap M\).
For \(u\in U\) let
\[
     P_u=\binom{1}{u}(1+u^*u)^{-1}\begin{pmatrix}1&u^*\end{pmatrix}
\]
be the projection onto its graph.
For the four columns
\[
       a\in\mathcal A=\left\{\binom10,\binom01,\binom11,\binom1i\right\},
                   \qquad k_a(u)=a^*P_u a,
\]
the following are equivalent.

1. \(u\in D\).
2. Every homogeneous first variation on \(M\) vanishing on the observations of \(B_D\) vanishes on the four left observations with empty fitting block and single marked column \(P_u a\).
3. There is a finite list of observations over \(B_D\) with the following property.
   Whenever the vector states of two finitely supported unit vectors in \(\ell^2(G)\) give equal readings on that list, they give equal values on all four \(k_a(u)\).

One may drop homogeneity in condition 2.
In condition 3 only left observations with empty fitting block and one scalar mark are needed on the list.
The two vectors may be restricted to any prescribed open neighborhood of \(\delta_e\) in the unit sphere.

If \(u\in R\) the variations in condition 2 may be taken on \(B_R\) instead.
For finitely generated \(G\), [equation (1) of A0003](Yin_C_A0131_v1.md#statement) with all its witnesses existentially quantified is equivalent to this hypothesis \(u\in R\).
Thus the **universal** assertion of complete deletion for a fixed marking is equivalent to injectivity of restriction from homogeneous first variations on \(B_R\) to those on \(B_D\).
Restriction is always onto.
In taking restrictions here one simply evaluates on the smaller matrices.
Even if the center changes with the algebra, formula (4) makes the restricted variation admissible.

This gives a separation test for the rationality of a specified element and identifies the additional information beyond ordinary bounded states.
It leaves open whether every such restriction is injective for torsion-free groups.

## Argument

### Recovering an additive map

Write \(q(Z)=d({\rm L},\varnothing,Z)\).
Equality of column Gram matrices gives equality of \(q\) by comparison in both directions.
At zero, comparison and splitting give value zero.
To spell this out, adjoining or deleting a zero fitting column has no effect, by the inclusion and projection substitutions of [C1186 v2](Yin_C_A1186_v2.md#quadratic-bilateral-valuations-and-central-contractions).
Hence splitting separates the columns at fixed fitting block.
All zero marks at empty fitting have the same value by comparison with zero mixing in both directions, and additivity gives zero.
Unitary scalar mixing of columns leaves the value unchanged by the inverse mixing.
These steps use equality of ordered pairs, so they apply to the second coordinate even though by itself it need not be monotone.

For any column \(z\), mixing \([z\ \ 0]\) by the two-by-two real Hadamard matrix divided by \(\sqrt2\) gives \(q(z)=2q(z/\sqrt2)\).
Mixing the two separate columns of the block diagonal matrix with diagonal columns \(x,y\) by the same matrix and using equality of the column Grams gives
\[
                            q\binom xy=q(x)+q(y).
\]
Thus on any matrix \(q\) is the sum over its entries.
Mixing \([x\ \ y]\) for two scalars gives the parallelogram identity
\[
                   q(x+y)+q(x-y)=2q(x)+2q(y).
\]
The polarization \(\beta(x,y)=(q(x+y)-q(x-y))/4\) is symmetric biadditive.
Indeed \(q\) is even and the parallelogram identity gives
\(\beta(x+z,y)+\beta(x-z,y)=2\beta(x,y)\).
Setting \(z=x\) gives doubling and substituting half-sums then gives additivity.
For \(h=h^*\) put \(\eta(h)=\beta(1,h)\).
Using the equal Grams of \(1+x^*x\) and the column with entries \(1-x^*x,2x\) gives
\[
                           \eta(x^*x)=q(x).
\]
Here \(q(2x)=4q(x)\) by the parallelogram identity.
Normalization gives \(\eta(1)=0\), and every selfadjoint \(h\) is a difference of two squares by using \((1+h)/2,(1-h)/2\).
This gives uniqueness and shows that (3) is equivalent to real linearity, since all nonnegative real multipliers are squares.

The right side similarly yields an additive map evaluated on \(xx^*\).
The difference coupling of C1186 v2 for the scalar \(h=h^*\) gives agreement of the two maps on \(1+2h\), hence everywhere.
For any fitting block, the two comparisons for the algebraic least squares solution in [C1194](Yin_C_A1194_v1.md#algebraic-least-squares) give equality with an empty-fitting observation.
This proves the necessity of (4).

### Sufficiency and realization of the linear variations

For each comparison \(o\le o'\) in the defining rules,
\[
                            K(o')-K(o)\ge0
\]
in the ambient von Neumann algebra.
Indeed every vector state of a faithful Hilbert space representation restricts to a state on \(B\), and its readings are the values on (1) by [C1194 (2)](Yin_C_A1194_v1.md#marked-observations).
In particular they satisfy the comparison, including the permitted central mixing.
The same reasoning gives the operator equalities in splitting, normalization and difference coupling.
If the leading coordinates in a comparison agree, faithfulness forces the positive difference to be zero.
Thus any additive \(\eta\) as in (4) gives the ordered-pair rules.
This proof does not assume continuity of \(\eta\).

For a real linear \(\eta\), prescribe the finite-dimensional real subspace \(W\) spanned by the desired elements \(K(o)\) and \(1\).
The trace pairing with the selfadjoint part of the prescribed dense algebra maps onto \(W^*\).
Indeed an annihilator in \(W\) would vanish by density in the real Hilbert space of selfadjoint \(L^2\) vectors and faithfulness.
The selfadjoint part is dense there by symmetrizing.
Thus choose \(h=h^*\) with \(\tau(h z)=\eta(z)\) on \(W\), including \(\tau(h)=0\).
The densities \(1+t h\) are positive for sufficiently small \(|t|\), and give the prescribed derivatives.
So do the indicated normalized vectors by expanding both the numerator and denominator, using traciality.
Conversely either property applied to two marks \(t x,x\) forces (3), since the ordinary observations satisfy that identity.

### Separation by a finite list

The algebras \(B_D,B_R\) satisfy the matrix inverse condition by [C1194](Yin_C_A1194_v1.md#algebraic-least-squares).
The entries of \(P_u\) lie in \(B_D\) if and only if \(u\in D\), and likewise for \(R\).
The forward implication follows from
\[
                     u=(P_u)_{21}(P_u)_{11}^{-1}
\]
because the first diagonal entry is invertible in \(U\).
The reverse follows from the displayed graph formula by division closure and boundedness of the graph projection.
The four real quadratic forms recover its entries by polarization.
They are exactly the elements in (1) for the four indicated marks, since \(P_u^2=P_u=P_u^*\).

An additive map as in (4) vanishes on the smaller observations precisely when it vanishes on \((B_D)_{\rm sa}\), by the difference of two squares.
If a \(k_a(u)\) is outside this space, a real linear functional vanishing on the smaller space and taking value one on \(k_a(u)\) exists by extending a vector space basis.
This works already in \((B_R)_{\rm sa}\) when \(u\in R\).
Conversely all four values are forced on the smaller space when \(u\in D\).
This proves condition 2 and its variants, and extension of real linear maps by a basis also proves surjectivity of restriction.

If \(u\in D\), express each \(k_a(u)\) as the difference of two squares in \(B_D\), giving the finite list in condition 3.
If some \(k_a(u)\) is outside, take any proposed finite list and the separating functional just constructed.
Use the finite realization with \(h=h^*\in\mathbb CG\) on this list and on the extra mark, and the two normalized vectors proportional to \(1\pm t h/2\).
For any selfadjoint \(z\) in the test the difference of their evaluations is exactly
\[
                      \frac{2t\,\tau(hz)}{1+t^2\tau(h^2)/4}.
\]
It vanishes on the list and is nonzero on the extra mark for all sufficiently small \(t>0\).
Both vectors have finite support and tend to \(\delta_e\).
This disproves condition 3.

Finally injectivity of restriction is equivalent to \(B_D=B_R\) by (4) and separation.
Using graph projections converts this to \(D=R\).
The [finite-rank equivalence of C131 v1](Yin_C_A0131_v1.md#decision-group-algebra-criterion) identifies this equality with complete deletion as claimed.

## Current assessment

[Selected decision](#decision-reviewed-first-variations)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T01:36 |
| status | open |
| reason | I submit the classification of first variations, finite realization and the resulting algebraic separation criterion, including the distinction between additive and real linear maps. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | First variations, homogeneity, finite realization, all separation criteria and the restriction map. |
| argument | [Argument](#argument) | Polarization, saturation of inequalities at a faithful state, interpolation and graph entries. |
| dependency | [C1186 v2](Yin_C_A1186_v2.md#decision-reviewed-symmetric-spaces-and-valuations) | Bilateral comparison and splitting, central mixing and coupling, including removal of zero fitting columns. |
| dependency | [C1194](Yin_C_A1194_v1.md#marked-observations) | Algebraic least squares, the observation formula for real states and matrix inverse closure. |
| dependency | [C131 v1](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | The relation between the finite-rank equation, the regular closure and complete deletion. |

### Decision reviewed-first-variations

| Field | Value |
| --- | --- |
| date | 2026-12-22T01:45 |
| status | proved |
| reason | The two-coordinate rules give additive functionals, and real homogeneity gives real linear functionals. Finite lists are realized by trace polynomials, with exact equality on all prescribed tests in the smaller algebra. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | First variations, homogeneity, finite realization, all separation criteria and the restriction map. |
| argument | [Argument](#argument) | Polarization, saturation of inequalities at a faithful state, interpolation and graph entries. |
| dependency | [C1186 v2](Yin_C_A1186_v2.md#decision-reviewed-symmetric-spaces-and-valuations) | Bilateral comparison and splitting, central mixing and coupling, including removal of zero fitting columns. |
| dependency | [C1194](Yin_C_A1194_v1.md#marked-observations) | Algebraic least squares, the observation formula for real states and matrix inverse closure. |
| dependency | [C131 v1](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | The relation between the finite-rank equation, the regular closure and complete deletion. |
| review | [R1146](../audits/reviews/Yin_R_A1146_v1.md#finding) | All claims about the first variations, finite realization and the group tests, with the three direct inputs. |

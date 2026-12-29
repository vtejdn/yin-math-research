---
author: Yin
---

# Factoring a fixed central difference at every precision with fixed group labels

I developed this construction on 29 December 2026 UTC for Yin on the modular route of [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
[C642](Yin_C_A0642_v1.md#statement) keeps the widths fixed while increasing precision.
[C2176](Yin_C_A2176_v1.md#products-of-cyclic-subgroups) forces exponential growth of supports for certain fixed right factors.
Here the widths grow polynomially while the group elements on **both** sides stay in a fixed finite set.
This permits rank tests on a fixed list of products, with no error proportional to the widths after normalization.

## Statement

Let \(p\) be prime, \(q=p^e\ge40\) and \(s=\lfloor q/20\rfloor\).
There are a finitely presented torsion-free group \(H\), an infinite-order central element \(\zeta\) and finite subsets of \(H\) depending only on \(q\), with the following property.
For every integer \(m\ge1\), put
\[
   n=e q(sm)^5,\qquad b=81 e q^5 m^5,\qquad
                   b/n=81q^4/s^5\le 81\cdot40^5/q .                    \tag{1}
\]
Over \((\mathbb Z/p^m\mathbb Z)H\) there are matrices \(U_m,V_m\) of sizes \(n\times b,b\times n\) such that
\[
                        U_m V_m=(1-\zeta)I_n .                        \tag{2}
\]
The support of all entries of each matrix together is contained in the corresponding fixed subset.
One can use sets of at most \(q^{11}\) elements each.
Thus at any fixed prime, an arbitrarily small ratio can be chosen **before** the precision, with a single finite presentation and a single finite alphabet at that ratio.
All of the data are effective.

The widths in (2) are unbounded, and the coefficient residues can require \(m\log_2 p\) bits up to rounding.
The construction alone gives no integral matrix of fixed size with divergent logarithm.

## Argument

### Two independent parts of a line direction

Use \(k=\mathbb F_q\) and points
\[
               z=(t,x,y)\in k\times k^2\times k^2.
\]
Write \(\alpha_u=(u,u^2)\) for \(u\in k\).
For a block pair \(u,v\in k\), partition the points into lines
\[
              (t,x_0+t\alpha_u,y_0+t\alpha_v),\qquad t\in k .          \tag{3}
\]
The first displacement depends only on the row block and the second only on the column block.
This separation will also hold for the errors in lifting the residues.

Fix \(S\subset k\) of size \(s\) and mark the grid \(S^5\).
Use vertices \(O,V_u,W_v\), edges \(\lambda_{z,u}:O\to V_u\), \(\rho_{z,v}:O\to W_v\), and \(\xi_{i,u,v}:V_u\to W_v\) for each line \(i\) of the pair.
For each point of that line attach the triangle on the three corresponding edges.
Use the group presentation
\[
           \lambda_{z,u}\xi_{i,u,v}\rho_{z,v}^{-1}
                   =\zeta^{-{\bf1}_{u=v}{\bf1}_{z\in S^5}},
                  \qquad \zeta\ \text{central}.                      \tag{4}
\]
The link at \(O\) is simple bipartite since the legs determine at most one face.
At \(V_u\) the link is the incidence graph of points and lines for fixed \(u\) and all \(v\).
Two distinct points determine at most one such line.
Three lines forming an incidence six-cycle would have pairwise distinct \(v\)'s.
The displacements around the triangle project in the \(t,y\) coordinates to nonzero multiples of the three independent vectors \((1,v,v^2)\), impossible by the Vandermonde determinant.
The same proof uses \(t,x\) at \(W_v\).
Thus the finite connected complex satisfies the link assumptions of [C787 (2)](Yin_C_A0787_v1.md#a-central-element-for-prescribed-triangular-relations), giving the asserted properties of \(H,\zeta\).

### Interpolation with multiplicities

Use the finite commutative ring \(R=(\mathbb Z/p^m\mathbb Z)[w]/(f)\) for a monic degree \(e\) polynomial lifting an irreducible polynomial defining \(k\).
This is free of rank \(e\) over the coefficient ring and reduces modulo \(p\) to \(k\).
Elements with nonzero residue are units by lifting a reciprocal and using nilpotence of \(p\).
Fix a section \(c\mapsto\widehat c\) from \(k\) to \(R\), applied to tuples componentwise.
No ring property of the section is assumed.

Use truncated variables
\[
 \mathcal B=R[T]/(T^m),\qquad
 \mathcal J=\mathcal B[X_1,X_2,Y_1,Y_2]/(X_1^m,X_2^m,Y_1^m,Y_2^m).
\]
Write \(X,Y\) for the corresponding pairs.
For each \(t\in k\) let
\[
      d_t(T)=\prod_{a\in k,\ a\ne t}(\widehat t+T-\widehat a)^m ,
      \qquad
      \Lambda_t(h)=[T^{m-1} X_1^{m-1} X_2^{m-1} Y_1^{m-1} Y_2^{m-1}]
                                   \frac{h}{d_t(T)}.                 \tag{5}
\]
The denominators are units.
The pairing \(\Lambda_t(hh')\) on \(\mathcal J\) is perfect, since extraction of the indicated coefficient alone pairs each monomial with its complementary monomial, and the multiplier is invertible.

For any polynomial \(F(Z)\) of degree at most \(qm-2\) over \(R\) or over the truncated \(X,Y\) ring, one has
\[
                  \sum_{t\in k}[T^{m-1}]
                           \frac{F(\widehat t+T)}{d_t(T)}=0.          \tag{6}
\]
In fact the polynomial
\[
      \sum_{t\in k}
         \left(\prod_{a\ne t}(Z-\widehat a)^m\right) h_t(Z-\widehat t),
       \qquad
      h_t(T)= F(\widehat t+T)/d_t(T)\pmod {T^m}
\]
with each representative of degree below \(m\), agrees with \(F\) modulo all \((Z-\widehat t)^m\).
These ideals are pairwise comaximal by the unit differences, so the polynomial equals \(F\) by the degree bound and monicity of their product generator.
Comparing degree \(qm-1\) proves (6).

### A nonsingular contribution from the marked grid

Let \(\mathcal F\) be the polynomials in five variables over \(R\) of degree below \(sm\) in each variable separately, with the monomial basis.
For \(z,u,v\) use the intercepts \(x_0,y_0\) in (3) and define
\[
 E_{z,u,v} F=F\left(\widehat t+T,\
       \widehat{x_0}+(\widehat t+T)\widehat{\alpha_u}+X,\
       \widehat{y_0}+(\widehat t+T)\widehat{\alpha_v}+Y\right)
                                   \in\mathcal J .                  \tag{7}
\]
Denote by \(K_{z,u,v}\) the scalar matrix of the bilinear form
\[
            (F,G)\longmapsto
                 \Lambda_t\big((E_{z,u,v}F)(E_{z,u,v}G)\big).
\]
Its sum along any line of the pair is zero.
Indeed use the polynomial in \(Z\) obtained from \(FG\) with the fixed lifted intercepts in (7) and with \(Z\) in place of \(\widehat t+T\).
Its degree is at most \(10(sm-1)\le qm-2\).
Apply (6) and take the indicated coefficients in \(X,Y\).

For each \(u\) the map
\[
               E_u=(E_{z,u,u})_{z\in S^5}:
               \mathcal F\longrightarrow\bigoplus_{z\in S^5}\mathcal J \tag{8}
\]
where the maps on the left are stacked on one input, is square and invertible.
To check this, reduce modulo \(p\).
For \(t\in S\) first evaluate the first variable at \(t+T\) over \(k[T]/(T^m)\).
These evaluations together are invertible by the same comaximality argument with \(S\) in place of \(k\).
For fixed \(t\) translate the two remaining pairs of polynomial variables by \(T\alpha_u\) each.
This is an invertible operation on the polynomials in those four variables of the indicated separate degree bounds, over \(k[T]/(T^m)\).
Finally evaluate at \(x+X,y+Y\) on the grid, with each new variable truncated at exponent \(m\).
This is invertible by the four separate one-variable interpolation isomorphisms.
These operations give exactly (8) modulo \(p\).
In particular the translations act **before** the last four truncations.
Invertibility lifts to \(R\) by the unit determinant.

Form a block matrix over \(R H\) with blocks of order \((sm)^5\),
\[
                A_{u,v}=\sum_z \lambda_{z,u}^{-1}\rho_{z,v} K_{z,u,v}.
\]
By (4) and the zero sums over the lines it is block diagonal with
\[
      A_{u,u}=(\zeta-1)E_u^{\mathsf T}
              \operatorname{diag}_{z\in S^5}
                        (\xi_{i(z),u,u} J_t) E_u ,                   \tag{9}
\]
where \(i(z)\) is the line of \(z\) for the diagonal pair and \(J_t\) represents the perfect pairing in (5).
The matrix after \(\zeta-1\) is invertible over \(R H\).

### The dimension at a point

For fixed \(z\), put all \(K_{z,u,v}\) together in a block matrix with row indices \((u,F)\) and column indices \((v,G)\) for basis monomials \(F,G\).
This matrix factors over \(R\) through \(81m^5\) scalar coordinates.
It is essential that this number has no factor of \(q\).

Write \(F=f_0 f_x f_y\) and \(G=g_0 g_x g_y\) in the three sets of variables.
The second and third arguments in (7) are \(\widehat x+D_u\) and \(\widehat y+D'_v\) respectively.
Indeed \(x_0=x-t\alpha_u\) and \(y_0=y-t\alpha_v\).
Each component \(j\) of \(D_u\) is a sum of a multiple of \(p\), a multiple of \(T\) and \(X_j\), and similarly for \(D'_v\) using \(Y_j\).
Thus the \(3m\)-th power of each component vanishes by the three truncations.
In evaluating \(g_x\) about \(\widehat x\) and \(f_y\) about \(\widehat y\), write \(g_{x,i}\) and \(f_{y,j}\) for the corresponding coefficients of the polynomial expansions, with \(i,j\in\{0,\ldots,3m-1\}^2\).
Higher powers of either component make no contribution.

Write \([X^{\rm top}]\) and \([Y^{\rm top}]\) for extracting exponent \(m-1\) in both indicated variables.
For each such pair of indices put in \(\mathcal B\)
\[
 \begin{split}
   l_{u,F,i,j}&=
         f_0(\widehat t+T) f_{y,j}
                 [X^{\rm top}]\big(f_x(\widehat x+D_u)D_u^i\big),\\
   r_{v,G,i,j}&=
         g_0(\widehat t+T) g_{x,i}
                 [Y^{\rm top}]\big(g_y(\widehat y+D'_v)(D'_v)^j\big).
 \end{split}
\]
Then the required entry is
\[
              \sum_{i,j}[T^{m-1}]\frac{l_{u,F,i,j}r_{v,G,i,j}}{d_t(T)} .
\]
This follows by the two expansions and by separating the \(X\) and \(Y\) variables.
The final pairing in \(T\) factors through \(m\) coordinates for each \(i,j\), which proves the bound \((3m)^4m\).

Multiply the resulting left rows by \(\lambda_{z,u}^{-1}\) and right columns by \(\rho_{z,v}\).
Concatenate over \(q^5\) points to obtain \(A\) through width \(81q^5m^5\).
Normalize (9) on the left by the negative inverse of its last three matrix factors.
The original left labels numbered at most \(q^5\) per \(u\), and after normalization they are products of a diagonal inverse line label with an original left label for the same \(u\).
There are at most \(q^5\) choices for each part for each \(u\).
The right labels are unchanged.
Finally represent \(R\) by its multiplication matrices on the free module of rank \(e\), keeping group labels as scalar group matrices.
This proves (1)–(2) with the promised fixed sets.

## Current assessment

[Selected decision](#decision-reviewed-fixed-labels)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T23:46 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite fixed supports on a single torsion-free central extension at all powers of a prescribed prime, with both widths of order the fifth power of the precision and arbitrarily small ratio. |
| argument | [Argument](#argument) | Separated directions, interpolation over truncated rings, invertible grid evaluations and the pointwise bilinear factorization. |
| dependency | [C787](Yin_C_A0787_v1.md#a-central-element-for-prescribed-triangular-relations) | The right isosceles triangle presentation and central extension with infinite central generator under the stated link hypotheses. |
| support | [C642](Yin_C_A0642_v1.md#statement) | Earlier construction keeping widths fixed. |
| support | [C2176](Yin_C_A2176_v1.md#products-of-cyclic-subgroups) | Comparison with the support cost for specified fixed right factors. |

### Decision reviewed-fixed-labels

| Field | Value |
| --- | --- |
| date | 2026-12-29T23:48 |
| status | proved |
| reason | R2456 checks the single group and fixed support lists for every precision, the interpolation on truncated polynomials, the factor widths and the normalization of all marked blocks. The matrix sizes grow. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite fixed supports on a single torsion-free central extension at all powers of a prescribed prime, with both widths of order the fifth power of the precision and arbitrarily small ratio. |
| argument | [Argument](#argument) | Separated directions, interpolation over truncated rings, invertible grid evaluations and the pointwise bilinear factorization. |
| dependency | [C787](Yin_C_A0787_v1.md#a-central-element-for-prescribed-triangular-relations) | The right isosceles triangle presentation and central extension with infinite central generator under the stated link hypotheses. |
| support | [C642](Yin_C_A0642_v1.md#statement) | Earlier construction keeping widths fixed. |
| support | [C2176](Yin_C_A2176_v1.md#products-of-cyclic-subgroups) | Comparison with the support cost for specified fixed right factors. |
| review | [R2456](../audits/reviews/Yin_R_A2456_v1.md#finding) | Independent inspection of the complete argument, its estimates, the central extension and the two comparisons. |

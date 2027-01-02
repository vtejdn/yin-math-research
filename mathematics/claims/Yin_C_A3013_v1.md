---
author: Yin
---

# The same integral changes of basis on every row, length and bounded interval of translates

On 2 January 2027 UTC along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions) for Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract), agent-S proposed a triangular basis for the coefficients of the independent powers, compatible with the partial augmentation in [C3012](Yin_C_A3012_v1.md#coefficients-and-their-norms).
I use one new column to distinguish all rows by the heights of their largest powers of a single central variable.
The changes respect the right action in all other directions.
The [module comparison of C2928](Yin_C_A2928_v1.md#before-and-after-the-free-extension) suggested keeping some group translations in the comparison.
Here I use coefficient vectors on one group and include prescribed central translates of those vectors.

## Statement

### A single central variable

Retain \(G,B,k,b,V,v\) from C3012.
In this claim put
\[
  h=k+1,\quad J=G\times V\times\langle z\rangle,\qquad
  \langle z\rangle\cong\mathbb Z .
\]
Choose an integer \(a\ge0\), and positive integers \(d_1<\cdots<d_h=L\) with \(d_1>a\) and \(d_{i+1}-d_i>a\).
For \(u_i=z^{-d_i}-1-z^{d_i}\) form
\[
     X_B=\begin{pmatrix} B(1-v)&(u_i)_{i\le k}\\0&u_h\end{pmatrix}
                    \in M_h(\mathbb Z J).
\]
Use \(b'=2b+3h\), so \(\|X_B\|_{\ell^1}\le b'\).
All conclusions of [C3012 (1)–(3)](Yin_C_A3012_v1.md#statement) hold with these data and \(1+3\sqrt h\) in place of seven, with constants independent of the chosen exponents and \(a\).
Use \(m\ge(b')^4+(b')^2\) as there.
In particular the weighted series still tests both lower bounds.

### Partial augmentations on the coefficient arrays

Use one prescribed order of the remaining rows for each first row.
For each subset \(S\subseteq\{1,\ldots,h\}\) containing the first **copy** \(1\), retain those copies of \(J\) and send the rest to the identity.
Use this operation at every one of the \(q\) sites in \(W^{(i)}_{n,q}\) of C3012.
Write \(W^{(i,S)}_{n,q}(B;m)\) for the resulting tensor of integral group coefficients, with one site module
\[
          M_S=\mathbb Z[J^S],\qquad
          R_S=\mathbb Z[(G\times V)\times J^{S\setminus\{1\}}].
\]
The central \(z\) in copy one gives \(M_S=R_S[z,z^{-1}]\).
Its exponent will be called the height at this site.
The scalar coefficient \(V^{(i)}_{n,q}\) uses \(S=\{1\}\).
At each site put
\[
       a^{(S)}_{i,\ell}(B;m)
\]
for the same projection of the coefficient at degree \(\ell\) in [C3012 (4)](Yin_C_A3012_v1.md#positive-coefficients-after-forgetting-some-factors).
Here degree refers to the series variable before use in the power.
It is distinct from height.

There is one integral additive automorphism \(\Theta_{B,S}\) of \(M_S\) for each \(S\), with the following simultaneous properties.

1. It is right \(R_S\)-linear, fixes the unit and respects all the partial augmentations \(M_S\to M_{S'}\) for \(1\in S'\subset S\).
   On passing to the quotient that kills the copy of \(V\) in each factor it induces the identity.
   In particular all finite-dimensional linear representations of the site group over any field evaluate an element and its image identically.
2. For every integer \(m\) in the coefficient formula, every \(i,\ell\), and any integer \(t\) with \(|t|\le a\),
   \[
         \Theta_{B,S}\big(a^{(S)}_{i,\ell}(0;m) z^t\big)
                          =a^{(S)}_{i,\ell}(B;m)z^t .                 \tag{1}
   \]
   In particular for all allowed \(m,\ n\ge q\ge1\) and all \(g_j\in J^S\) of heights in \([-a,a]\),
   \[
       \Theta_{B,S}^{\otimes q}
            \left(W^{(i,S)}_{n,q}(0;m)\,(g_1\otimes\cdots\otimes g_q)\right)
             = W^{(i,S)}_{n,q}(B;m)\,(g_1\otimes\cdots\otimes g_q).    \tag{2}
   \]
   The same maps work for all these choices.
3. The maps and their inverses fix each entire height space \(z^p R_S\) pointwise outside the set
   \[
          \mathcal H=\bigcup_{i=1}^h\bigcup_{\ell\ge1}
                 \big(2d_i+4L(\ell-1)+[-a,a]\big)\cap\mathbb Z .
   \]
   The upper density of this set in intervals of increasing length, uniformly in the initial height, is at most \(h(2a+1)/(4L)\).
   For fixed \(k,a\) it can be made arbitrarily small at the same coefficient budget, by increasing \(L\).
   The word lengths of the central powers then grow.
4. Any finite list of the instances in (1)–(2) is realized by unimodular maps on finite coordinate spaces after adjoining enough zero coordinates.
   One can use the same maps on all occurrences of the same site, compatibly with the stated augmentations.

Intertwining right multiplication by **every** element while fixing the unit would force the identity on the whole group ring.
The extra height assertion (2) is only on the indicated vectors.
No preservation of the real inner product, of the group basis or of multiplication of arbitrary inputs is required.

## Argument

### Retaining the criterion

The left multiplier of \(\operatorname{diag}(B(1-v),1)\) has blocks \(I_k,(u_i)_{i\le k},0,u_h\).
Each \(u_i\) has norm at most three and inverse norm at most one by the same circle computation as in [C3012](Yin_C_A3012_v1.md#the-extra-factors).
Adding the norm of the last column to that of the initial \(k\) columns bounds the multiplier by \(1+3\sqrt h\).
The inverse has last column \((-(u_i u_h^{-1})_{i\le k},u_h^{-1})^{\mathsf T}\), giving the same bound.
This proves the stated version of C3012 (1) with the same argument for nullity, finite-dimensional representations and group properties.

After augmentation the matrix has only its last column nonzero, consisting of \(-1\) in all rows.
The augmented \(H=X_B^*X_B\) is \(h\) times the last coordinate projection.
Every augmented \(\beta_j\) is the negative last coordinate vector, and the active entry of the augmented \(C_{j-1}\) in C3012 (4) is \(h^2+j-1\).
It lies between four and \(m\).
Thus the numerical series bound \(5/4\) there applies unchanged.
The first factor has the same formula with \(D=X_B X_B^*\) and all \(h\) rows.
The expansion, comparison of norms, summation and transfers of C3012 now apply directly with the new \(h,b'\).

### The largest height at each length

It suffices first to work in all copies, since partial augmentation retaining the first copy preserves height.
The \(\ell\)-th nonconstant coefficient of the first factor in C3012 (4) is
\[
                        [D(mI-D^2)^{\ell-1}]_{ii}.
\]
Write \(u=(u_i)_{i=1}^h\) as a column.
Then \(D=D_0+u u^*\) where \(D_0\) has height zero.
All entries of \(u u^*\) have largest height at most \(2L\).
In \((D^p)_{ii}\) for \(p\ge1\) every term using \(D_0\) has height at most \(2L(p-1)\).
The term using only \(u u^*\) is
\[
                 u_i u_i^*\left(\sum_{j=1}^h u_j^*u_j\right)^{p-1}
\]
by centrality of the new powers.
Since \(u_j^*u_j=3-z^{2d_j}-z^{-2d_j}\), its highest height is \(2d_i+2L(p-1)\) with coefficient \((-1)^p\).
This is strictly larger than the bound on terms using \(D_0\).
For \(p=2\ell-1\) the leading sign from the polynomial in \(D\) is \((-1)^{\ell-1}\), so multiplication gives the sign \((-1)^\ell\).
All smaller powers have strictly lower height.

The other site factors in the product have height zero with respect to the first copy.
Their constant coefficients in the series are one.
A nonconstant term in any of them leaves less length available in the first factor.
Thus, with \(p_{i,\ell}=2d_i+4L(\ell-1)\), we have for every \(\ell\ge1\)
\[
      a^{(S)}_{i,\ell}(B;m)=(-1)^\ell z^{p_{i,\ell}}
                              +\sum_{b_0<p_{i,\ell}} z^{b_0} c_{b_0},
                         \qquad c_{b_0}\in R_S ,                     \tag{3}
\]
a finite sum.
The coefficient of that largest height is a scalar unit also before any augmentation.
This computation is polynomial and holds at \(m=0\) as well.

### The simultaneous change of basis

Write \(\Psi_{B,S}\) for the right \(R_S\)-linear map that fixes all the basis vectors \(z^p\) outside \(\mathcal H\) and sets
\[
             \Psi_{B,S}(z^{p_{i,\ell}+t})
                  =(-1)^\ell a^{(S)}_{i,\ell}(B;0)z^t
                      \qquad(|t|\le a,\ \ell\ge1).
\]
Here zero in the last argument means substitution into the coefficient polynomial, without using the analytic criterion at zero.
All indicated height intervals are disjoint and positive by the spacing and \(d_1>a\).
By (3) the map minus the identity lowers height strictly on every vector it changes, and vanishes on all heights at most zero.
Here the lowering refers to the largest height in the support of the difference compared with that of the input.
Consequently this difference is locally nilpotent on finite sums.
The finite geometric inverse on each vector defines an inverse on the whole module.
Both maps fix every height space outside \(\mathcal H\).

Put
\[
                          \Theta_{B,S}=\Psi_{B,S}\Psi_{0,S}^{-1}.
\]
It gives (1) at \(m=0\) by evaluating on the same initial basis vector, including the unit and its indicated shifts at \(\ell=0\).
The maps \(\Psi\) commute with passage to a smaller set \(S'\) containing the first copy by their definition and the extension on coefficients.
Upon killing all copies of \(V\), the two maps \(\Psi_{B,S},\Psi_{0,S}\) give exactly the same map on the quotient.
Indeed \(B(1-v)\) and its adjoint vanish there, so all the coefficients in the formula become independent of \(B\).
These arguments pass to the inverses as well, since the maps on the target modules are invertible by the same height argument.
The evaluation assertion now follows from [C2964 (2)](Yin_C_A2964_v1.md#a-single-presentation) on each copy of \(V\).

For an arbitrary integer \(m\), let \(y\) be the formal series variable of C3012 (4).
The nonconstant part of a factor there is
\[
        \beta_j^* y\big(I-y(mI-C_{j-1})\big)^{-1}\beta_j .
\]
This is its value at parameter zero with \(y\) replaced by \(y/(1-my)\).
The substitution works on the product since it is the same at every factor.
At positive length the new coefficient is therefore
\[
        a^{(S)}_{i,\ell}(B;m)=
                \sum_{j=1}^\ell \binom{\ell-1}{j-1}
                           m^{\ell-j}a^{(S)}_{i,j}(B;0).
\]
Thus (1) holds at every \(m\).
Apply it to each tensor factor of [C3012 (5)](Yin_C_A3012_v1.md#positive-coefficients-after-forgetting-some-factors), using right \(R_S\)-linearity for the remaining pieces of each \(g_j\).
This gives (2).
The interval count in the statement follows because each complete period of \(4L\) consecutive integers contains at most \(h(2a+1)\) exceptional heights, and a final incomplete period costs at most this many more.

### Finite lattices

For a finite collection of instances take all group coordinates appearing at any site in the indicated inputs and outputs, including both choices of \(B\) and the translates used.
Close this finite set under the supports of both maps \(\Psi_{B,S},\Psi_{0,S}\) on individual group coordinates.
This takes finitely many additions since new terms have smaller height, no terms are added at nonpositive height and the branching at any coordinate is finite.
For the smaller sets \(S'\) include also the projections of the already chosen coordinates in the larger sets and perform the same closure, working downwards in cardinality.
The resulting coordinate lattices are preserved by both maps and their inverses by the same triangular calculation.
In this basis both matrices have determinant one.
The restrictions therefore give unimodular maps and respect the projections.
If the full coefficient modules are infinite this assertion still uses only finite coordinate lattices at a time.
An additive map fixing the unit and commuting with every right group multiplication would fix every basis vector, proving the last limitation.

## Current assessment

[Selected decision](#decision-reviewed-compatible-integral-bases)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-02T03:24 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The series criterion with a single new column. Compatible unimodular changes for any bounded interval of central translates, all parameters and lengths, partial augmentations keeping the first copy, and a full right action at height zero. |
| argument | [Argument](#argument) | Highest powers of a central variable in a column Gram matrix. Triangular basis over the remaining group ring, a uniform series substitution, passage to quotients and finite support closure. |
| dependency | [C3012](Yin_C_A3012_v1.md#decision-reviewed-coefficient-series) | Preparation and coefficient norm estimates with the new multiplier and numerical augmentation verified here. |
| dependency | [C2964](Yin_C_A2964_v1.md#decision-reviewed-universal-matrix-tests) | All finite-dimensional representations kill the copies of the extra group. |
| support | [C2928](Yin_C_A2928_v1.md#decision-reviewed-free-translation) | Earlier comparison retaining group translations. |

### Decision reviewed-compatible-integral-bases

| Field | Value |
| --- | --- |
| date | 2027-01-02T03:29 |
| status | proved |
| reason | The new column has a separate leading height for each row and length. The resulting triangular maps apply at every integer parameter by a formal substitution. They respect the retained augmentations, finite-dimensional representations and the stated bounded central translates. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The series criterion with a single new column. Compatible unimodular changes for any bounded interval of central translates, all parameters and lengths, partial augmentations keeping the first copy, and a full right action at height zero. |
| argument | [Argument](#argument) | Highest powers of a central variable in a column Gram matrix. Triangular basis over the remaining group ring, a uniform series substitution, passage to quotients and finite support closure. |
| dependency | [C3012](Yin_C_A3012_v1.md#decision-reviewed-coefficient-series) | Preparation and coefficient norm estimates with the new multiplier and numerical augmentation verified here. |
| dependency | [C2964](Yin_C_A2964_v1.md#decision-reviewed-universal-matrix-tests) | All finite-dimensional representations kill the copies of the extra group. |
| support | [C2928](Yin_C_A2928_v1.md#decision-reviewed-free-translation) | Earlier comparison retaining group translations. |
| review | [R3007](../audits/reviews/Yin_R_A3007_v1.md#finding) | Independent review of the entire criterion and construction, including spacing, signs, all changes of parameter, group actions, and the finite lattice restrictions. |

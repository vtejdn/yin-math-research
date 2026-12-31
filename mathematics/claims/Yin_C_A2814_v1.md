---
author: Yin
---

# An obstruction at every table prime to splitting the arithmetic matrix

For [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md), an agent working on strategies for Yin proposed using the coinvariants of the rows of an inverse at one table prime.
I use columns and two choices of scale to test every prime, including those dividing all the prescribed weights.
The test concerns a change of basis of the entire matrix.
There is no requirement on how it treats the original inputs, trial columns or intermediate gates.

## Statement

### Stable changes of basis

Use the full matrix \(X\) on the group \(H\) of [C2801](Yin_C_A2801_v1.md#statement) for any of the prescribed nonzero weights, or the original [C1108](Yin_C_A1108_v1.md#statement).
For C1108 put \(a_b=(-1)^b\binom{N-1}{b}\) for \(0\le b<s\).
Use \(n\) for the number of outer inputs including all repetitions, \(P\) for the scale and \(Q\) for the product of the chosen primes.
Write \(Y\in M_k(\mathbb Z J_0)\) for any integral matrix over a discrete group \(J_0\).
Suppose there is an equality
\[
   L_1\left(\bigoplus_{i=1}^{u}\alpha_i(X)\ \oplus I\right)L_2
        =\bigoplus_{j=1}^{v}\beta_j(Y)\ \oplus B,                         \tag{1}
\]
where \(u,v\ge1\), the maps \(\alpha_i:H\to G\) and \(\beta_j:J_0\to G\) are embeddings into a discrete group \(G\), and \(L_1,L_2,B\) are square and invertible over \(\mathbb QG\).
Allow empty auxiliary blocks.
There is no torsion restriction on \(G\).

Write \(\epsilon\) for augmentation and \(h=\dim_{\mathbb Q}\ker\epsilon(Y)\).
Then \(v h=u n\).
At every sufficiently large stage and for **each** prime \(p\mid Q\), if the coefficients of \(L_1,L_2,L_1^{-1},L_2^{-1}\) are integral at \(p\), then
\[
                       k\ge h\ge c P^{10^{-6}-20\cdot10^{-9}} .          \tag{2}
\]
The starting scale may depend on the weight bound.
In particular at bounded \(k\) the least common denominator of these four matrices is divisible by \(Q\) and its logarithm is at least \(P\log 2-\log P\) eventually.
All these restrictions also hold if the copies of \(X\) in (1) are replaced by their integral circuit matrices with a variable and equation per gate and the same output map after elimination.

### Loss and positive spectral mass

Use left convolution, regular trace summed on matrix diagonals, \(\mathcal P\) the logarithmic integral on positive singular values omitting the kernel, and \(b_T(t)\) their mass in \((0,t]\).
All the blocks in (1) are injective with finite logarithms, and
\[
           v\mathcal P(Y)
            =u\mathcal P(X)+\mathcal P(L_1)+\mathcal P(L_2)-\mathcal P(B).
                                                                          \tag{3}
\]
Thus if \(\mathcal P(X)\le-c_0 nP\) as in the two constructions, a net contribution of the last three terms at most \(c_0 u nP/2\) would give \(\mathcal P(Y)\le-c_0 P h/2\).
A sequence with that control, torsion-free \(J_0\), bounded \(k\) and bounded **total** absolute coefficient sum of \(Y\) would disprove uniformity in A0006, even on one group for one template.
In fact there are only finitely many signed entry patterns with fresh letters for the group labels under those bounds.
Use one recurring pattern and embed the corresponding groups in their restricted direct product.

Also for the prescribed construction of C2801 put \(\Omega=\max(1,\|L_1\|)\max(1,\|L_2\|)\) in regular operator norm.
For (1) as displayed one has
\[
                    v b_Y(t)+b_B(t)\ge un,\qquad t=\Omega 2^{-P/4}.       \tag{4}
\]
Hence if \(B=I\) and \(\log\Omega=o(P)\), the matrix \(Y\) would retain mass at least \(h\) at depth \(P(\log 2)/4-o(P)\).
The denominator restriction alone does not give a lower bound for the net contribution in (3).

## Argument

### The two normalizations

In each copy in the [block formula of C1108](Yin_C_A1108_v1.md#the-integral-matrix-to-be-computed), including the [weight modification in C2801](Yin_C_A2801_v1.md#line-identities-and-integral-division), the scalar pivot is invertible.
The Schur complement has a factor \(1-z\) with \(z=\zeta\).
Thus the nullity at augmentation is the full number of outer inputs.
All the changes of basis and auxiliary blocks are invertible at augmentation, proving \(v h=u n\).
The circuit equations defining the additional variables have a unit triangular pivot, with integral inverse by finite substitution.
Eliminating them by integral block shears, permutations and signs leaves \(X\) and identity blocks, so a change as in (1) for the circuit gives one for \(X\) with the same integrality at \(p\).

Group embeddings preserve the singular measures by right coset decomposition.
In the regular representation, injectivity of \(X\) and invertibility of the changes give injectivity throughout.
Use [determinant multiplication](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) and direct sums to get finiteness and (3), since the logarithm on the left of (1) is finite.
For (4) take the small spectral subspaces of the \(u\) copies from C2801 (1) and pull their direct sum back by \(L_2\).
The dimension is at least \(un\), unchanged under the pullback by invertibility and polar decomposition.
The left side of (1) has norm at most \(t\) on this space.
This subspace therefore has zero intersection with the input spectral space strictly above \(t\), and the [spectral dimension comparison](Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold) gives (4).

### A dimension from the columns of the inverse

Fix \(p\mid Q\), let \(\mathcal O=\mathbb Z_{(p)}\) and let \(W(K)=\mathcal W_{\mathcal O}(K)\) in the left regular affiliated algebra of any discrete group \(K\).
This is the additive space of [C2797 (1)–(2)](Yin_C_A2797_v1.md#coefficients-and-intersections), using translated fractions on finitely generated free abelian subgroups with numerator coefficients in \(\mathcal O\) and primitive integral Laurent denominators.
It is preserved by left and right translations, the latter by conjugating the subgroup.
Use the bimodule
\[
                        E(K)=W(K)/(pW(K)+\mathcal O K)
\]
over \(\mathbb F_p K\).
Involution preserves the two defining spaces and interchanges sides.
We only act on classes by elements of a group ring.

Fix a nonzero scalar \(\eta\in p\mathcal O\).
For an injective square \(T\) over \(\mathbb QK\) with \(\eta T^{-1}\) entrywise in \(W(K)\), take the right module generated by the columns of its class in \(E(K)\).
Let \(d(T)\) be the dimension over \(\mathbb F_p\) of its coinvariants, the quotient by the linear span of \(v g-v\) with \(v\) in this module and \(g\in K\).
Thus \(d(T)\) is bounded by the number of nonzero generating columns.
This dimension adds on direct sums.
Right multiplication of the inverse by a matrix invertible over \(\mathcal O K\) preserves the generated module and left multiplication induces a module isomorphism.
A finite rational inverse contributes zero whenever the scaled inverse lies in \(W(K)\), since \(W(K)\cap\mathbb CK=\mathcal O K\) by C2797 (2).

The dimension does not change upon embedding into \(G\).
First membership of an entry from the affiliated algebra of \(K\) in \(W(G)\) descends to \(W(K)\) by C2797 (2).
For distinct right cosets \(K x_i\) the translates \(E(K)x_i\) inject as a direct sum in \(E(G)\).
By involution it suffices to show this for left cosets \(y_i K\).
A relation lifts to
\[
                        \sum_i y_i w_i=F+p w,\quad
      w_i\in W(K),\quad F\in\mathcal O G,\quad w\in W(G).
\]
Split \(F\) among those cosets and finitely many additional ones.
Then \(w\) belongs to the sum of the corresponding translates of the affiliated algebra of \(K\).
Apply C2797 (1) to a presentation of \(w\) and this list of cosets to express \(w\) as a sum of translates of elements of \(W(K)\) on that list.
The resulting zero sum separates on the distinct cosets since the transfer assertion of C2797 (1) has no intersections between their constituent lattice cosets.
Each \(w_i\) therefore already vanishes in \(E(K)\).
It follows that the enlarged right module is the direct sum of translates of the original one over \(K\backslash G\).
Its coinvariants identify each translate with the original copy and impose just the \(K\)-relations.
Indeed the inverse to inclusion sends \(\sum_i v_i x_i\) to \(\sum_i [v_i]\), unchanged by right translation since changing representatives introduces only \(K\)-multipliers.

### Selecting the scale

Write \(g\) for the table containing \(p\).
Use \(m=\max_{b<s} v_p(a_b)\), put \(\delta=1\) if any one of the \(a_b\) is a unit at \(p\), and put \(\delta=0\) otherwise.
Use \(\eta=D_0 p^{m+\delta}\) with the actual common multiplier \(D_0\).
Here \(m+\delta\ge1\).
The symbol \(\delta\) is local to this proof.

In [C1108 (10)–(13)](Yin_C_A1108_v1.md#the-integral-matrix-to-be-computed) there are \(J T_0\) copies, denoting the repetition counts by \(J,T_0\), with \(n=J T_0 n_0\).
In each copy the pivot is \(B_*=\bigoplus_l Q_l I_{m_l}\) and the Schur complement is \((1-z)D/Q\), where \(D\) has entries \(a_b\xi_{\rho,b',j}\) with block index \(\rho\), grid coordinates \(b,b'\) and sheet \(j\).
Use [the same formulas with prescribed coefficients](Yin_C_A2801_v1.md#line-identities-and-integral-division) for C2801.
Block inversion gives the corresponding part of \(\eta X^{-1}\) as
\[
  p^{m+\delta}\begin{pmatrix} B_*^{-1}&0\\0&0\end{pmatrix}
  + A(1-z)^{-1},\qquad
  A=p^\delta Q\binom{-B_*^{-1}V}{I}
                (p^mD^{-1})\begin{pmatrix}-U B_*^{-1}&I\end{pmatrix}.    \tag{5}
\]
Here \(z\) is central in \(H\).
The first summand has coefficients in \(\mathcal O\).
The middle factor \(p^mD^{-1}\) is integral at \(p\) and only \(Q_g\) among the table products contains \(p\).

If \(\delta=1\), the scalar \(pQ\) clears both denominators at \(p\) and modulo \(p\) only the block
\[
                       A_{gg}=\frac{pQ}{Q_g^2}V_g(p^mD^{-1})U_g          \tag{6}
\]
can remain.
If \(\delta=0\), all the \(c_t\) of [C2801](Yin_C_A2801_v1.md#a-longer-line-with-a-prescribed-initial-segment) are divisible by \(p\) by integer linearity in the prescribed weights.
The original C1108 has \(a_0=1\), so never needs this case.
The reductions \(c_{g,t}\) remain divisible by \(p\) since \(p\mid Q_g\), so \(V_g\) is zero modulo \(p\) by (8) of C1108, also on the rows selecting points of removed lines.
Thus \(B_*^{-1}V\) is integral at \(p\).
The scalar \(Q\) clears the other denominator and only the \(g\)-table **columns** can remain modulo \(p\).
Their lower block is
\[
                         -\frac{Q}{Q_g}(p^m D^{-1}) U_g.                 \tag{7}
\]
In either case \(\eta X^{-1}\) belongs to \(W(H)\) entrywise and \(d(X)\le J T_0 m_g\).

### Positivity and the table width

For a column \(r\) obtained from the columns of \(\eta X^{-1}\) by right \(\mathcal O H\)-linear combinations, \((1-z)r\) is finite over \(\mathcal O H\) by (5).
Its augmentation modulo \(p\) defines a linear map on the coinvariants.
Indeed if two representatives differ by \(p w+F\) with entries of \(w\) in \(W(H)\) and \(F\) over \(\mathcal O H\), then \((1-z)w\) is finite, hence over \(\mathcal O H\) by C2797 (2).
The term \((1-z)F\) augments to zero and the other contribution is divisible by \(p\).
Right translations do not change the augmentation.
On the original columns this map gives the augmented columns of \(A\) modulo \(p\).

Put \(d=20,\ S=32PR+1\) and \(R=\lfloor P^{10^{-6}}\rfloor\) as in C1108, and let \(b\in[s]=\{0,\ldots,s-1\}\) attain the maximum \(m\).
For \(b'\in[s]^d\) and a sheet \(j\) use the main column at \((b,b',j)\) of \(U_g\).
By [the grid values and sheet stacks](Yin_C_A1108_v1.md#triangles-and-interpolation), after augmentation and reduction modulo \(p\) it has one entry \((Q_g/p)w_p\) at \((\rho,b,b',j+p\rho)\) for each block \(0\le\rho<R\), and is zero elsewhere.
Indeed \(b'\) lies in the active box for \(p\), and only the specified coordinate survives at the grid point.
All sheet indices are modulo \(S\).
Columns on removed lines play no role here.
For (7), already the output positions at \(\rho=0\) give independent columns as \(b,b',j\) vary over these choices.
The scalar \(p^m/a_b\) is a unit at \(p\) and \((Q/p)w_p\equiv1\pmod p\) by [C1108 (3)](Yin_C_A1108_v1.md#parameters-and-the-split-weights).

For (6) use the main rows \((t,b'',j')\) of \(V_g\) with \(t\in[N]\), \(b''\in[s]^d\).
The common sheet permutation gives zero pairing unless \(j'=j\), and the grid in the last \(d\) coordinates gives zero unless \(b''=b'\).
Otherwise the entry of the augmented (6) reduced modulo \(p\) is
\[
        \frac{pQ}{Q_g^2}\frac{Q_g}{p}w_p\,
                 R\,\frac{p^m}{a_b}\, c_t f(t-b)
              \equiv R\,\frac{p^m}{a_b}\, c_t f(t-b)\pmod p ,           \tag{8}
\]
by (8) of C1108 and the same prime congruence.
Here \(f\) is the degree \(2s-2\) grid polynomial of C1108.
As \(R<p\) and \(N<p\) eventually, the column vectors in (8) are independent for the chosen \(b\)'s.
To see this for all the weights, at least one initial \(c_b=a_b\) is nonzero modulo \(p\) by \(\delta=1\).
The moment sums of degrees zero through \(2r_0-2\) vanish by [C2801 (3)](Yin_C_A2801_v1.md#a-longer-line-with-a-prescribed-initial-segment), or by the binomial difference of order \(N-1\) for C1108.
The support of \((c_t)\) modulo \(p\) thus has size at least \(2r_0\), since a smaller nonempty support would give an invertible Vandermonde system on its distinct residues.
In particular its size exceeds \(2s-2\).
A linear combination of the polynomials \(f(t-b)\) vanishing on that support therefore vanishes identically.
Their evaluations on \([s]\) are distinct coordinate vectors, proving independence.

Writing \(t_m\) for the number of grid indices \(b\) attaining \(m\), we have proved
\[
           0<J T_0 S s^d t_m\le d(X)\le J T_0 m_g .                     \tag{9}
\]
The independence across copies follows because \(X\) is their direct sum.

Under (1) with all four changes integral at \(p\), the scaled inverse on the right of (1) belongs to \(W(G)\) entrywise because the one before the changes does.
The auxiliary block contributes zero, and invariance and descent give
\[
                           0<u d(X)=v d(Y)\le u J T_0 m_g .
\]
Since \(d(Y)\) is a positive integer, \(v\le u J T_0 m_g\).
Now \(v h=u n\) gives \(h\ge n_0/m_g\).
Here \(m_g=m_0+O(SP^9)\), \(m_0=S N(16P)^d\), \(n_0=R S s^{d+1}\) and \(N=O(s)\), by [C1108 (2)](Yin_C_A1108_v1.md#parameters-and-the-split-weights) and [C2801](Yin_C_A2801_v1.md#line-identities-and-integral-division).
Using \(s=\lfloor P^{1-10^{-9}}\rfloor\) gives (2).
For bounded \(k\) this is impossible at large stages.
Thus each chosen prime occurs in the common denominator, and their square-free product has logarithm at least \(\lfloor P/\log_2 P\rfloor\log P\), as claimed.

## Current assessment

[Selected decision](#decision-reviewed-all-table-primes)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T20:52 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Stable equal-block changes, the obstruction at every prime and the logarithmic and spectral comparisons. |
| argument | [Argument](#argument) | Augmentation and kernel-free estimates, right coinvariants under extension of groups and both cases of table detection. |
| dependency | [C1108](Yin_C_A1108_v1.md#decision-reviewed-divergence) | Full block matrix (13), grid and sheet formulas (3) and (8), table widths and original finite loss. |
| dependency | [C2801](Yin_C_A2801_v1.md#decision-reviewed-prescribed-weights) | Allowed weights, moment equations, row representatives, modified widths, logarithmic and spectral estimates. |
| dependency | [C2797](Yin_C_A2797_v1.md#decision-reviewed-primitive-denominators) | Intersections with group rings and affiliated subgroups, and relations on finite lists in (1) and (2). |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Multiplication of determinants in the regular algebra. |
| dependency | [C448](Yin_C_A0448_v1.md#decision-reviewed-injective-determinants) | Dimension comparison on positive singular subspaces. |

### Decision reviewed-all-table-primes

| Field | Value |
| --- | --- |
| date | 2026-12-31T20:56 |
| status | proved |
| reason | I accept the proof. The scale with one fewer power of the prime applies when all the grid weights vanish modulo that prime. It makes the lower block visible without introducing a second table. The other scale detects every grid index of maximal valuation by interpolation. Coinvariants are taken after forming the generated column module, so arbitrary overgroups preserve the count. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Stable equal-block changes, the obstruction at every prime and the logarithmic and spectral comparisons. |
| argument | [Argument](#argument) | Augmentation and kernel-free estimates, right coinvariants under extension of groups and both cases of table detection. |
| dependency | [C1108](Yin_C_A1108_v1.md#decision-reviewed-divergence) | Full block matrix (13), grid and sheet formulas (3) and (8), table widths and original finite loss. |
| dependency | [C2801](Yin_C_A2801_v1.md#decision-reviewed-prescribed-weights) | Allowed weights, moment equations, row representatives, modified widths, logarithmic and spectral estimates. |
| dependency | [C2797](Yin_C_A2797_v1.md#decision-reviewed-primitive-denominators) | Intersections with group rings and affiliated subgroups, and relations on finite lists in (1) and (2). |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Multiplication of determinants in the regular algebra. |
| dependency | [C448](Yin_C_A0448_v1.md#decision-reviewed-injective-determinants) | Dimension comparison on positive singular subspaces. |
| review | [R2803](../audits/reviews/Yin_R_A2803_v1.md#finding) | Independent review of both scales, extension of groups, the full rank lower bound and both analytic consequences of the splitting. |

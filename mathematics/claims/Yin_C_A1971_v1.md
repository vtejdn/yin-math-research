---
author: Yin
---

# Recovering exceptional row coefficients from equations on direct powers

For [A0001](../tasks/Yin_T_A0001_v1.md#contract) on [S99](../strategies/Yin_S_A0099.md#next-discriminating-step-and-decision-conditions), a delegated researcher for Yin investigated the support minimum of [C1964](Yin_C_A1964_v1.md#recovering-all-entries-on-the-original-support) on 26 December 2026 UTC.
I checked the elimination, the determinant identities and the field and quotient consequences.
I added the decomposition by scalar directions with recursion (10) and the limiting coefficient (11).

Delete all coefficients of one row of a smallest fractional matrix, keeping the positions of its terms and all the other rows.
One system on a direct power then detects whether **any** choice of that row has positive nullity.
Its larger versions recover the largest possible nullity as an exponential rate.
The joint eigenspaces of commuting affiliated operators on a smaller power count the exceptional directions.
In particular they bound the order of every abelian quotient on which just this row varies.
The argument supplies a converse to the kernel implication of [C96](Yin_C_A0096_v1.md#alternation-in-actual-affiliated-rings).

## Statement

### The row and its replacements

Let \(G\) be a finitely generated torsion-free group.
Use left convolution, \(U_G=L^0(\mathcal N(G))\), the group trace normalized at the identity, and its extension by the sum of matrix diagonals.
Use right modules of affiliated columns, with kernels, images, dimension and passage to tensor factors as in [C453](Yin_C_A0453_v1.md#conventions-on-modules-and-traces).
In particular the dimension of a kernel in this convention equals the trace of the Hilbert space kernel projection.
All tensor products of affiliated operators below denote products of their images in the separate factors of the affiliated algebra of the product group.
A unit need only have an affiliated inverse.

Assume that \(B\) has nonintegral rank over \(\mathbb CG\), minimizing first the sum of its sizes and then the total number of nonzero coefficients counted separately at each matrix position.
By [C892](Yin_C_A0892_v1.md#the-size-of-the-witness) its size is \(n\) by \(n\), with full kernel \(P\) of dimension \(a\in(0,1)\).
Fix a row \(i\), list its \(k=r+1\) nonzero terms as multiples of
\[
              L_j=\lambda_{g_j} e_{h_j}^*,\qquad 0\le j\le r,
\]
and write \(D\) for the matrix of the other rows.
The pairs \((g_j,h_j)\) are distinct.
For \(n=1\) use the empty matrix with one input.
The kernel \(K=\ker D\) has dimension one by the deletion argument in C892.
Here \(k\ge2\), since a single term killing \(P\) would force a coordinate to vanish there, contrary to C892.

Every nonzero linear combination of a **proper** sublist of the \(L_j\) is an isomorphism from \(K\) onto \(U_G\).
Indeed, upon replacing row \(i\) by that combination, the resulting rank is integral by the coefficient minimum and at least \(n-1\).
At rank \(n-1\) the replacement vanishes on \(K\), hence on \(P\).
The unique row relation in [C1964](Yin_C_A1964_v1.md#recovering-all-entries-on-the-original-support) makes it proportional to the original row, impossible for a nonzero shorter row.
Thus the rank is \(n\), giving the asserted isomorphism by restriction and equality of dimensions.
No nonzero combination of the entire list can vanish on \(K\) either.
Such a combination would likewise be proportional to the original row, which has rank \(1-a\) on \(K\).
In particular the same unique scalar relation holds on every nonzero submodule of \(P\), since subtracting an appropriate multiple of the original relation makes any independent one shorter.

Normalize the row by dividing by its first coefficient, and put
\[
   R(c)=L_0-\sum_{j=1}^r c_j L_j,\qquad
   a_c=\dim\big(K\cap\ker R(c)\big),\qquad c\in\mathbb C^r.
\]
Every projective direction of positive nullity occurs in this chart, and each of its \(c_j\) is nonzero.
The original direction has \(a_c=a\).

### The system without the row coefficients

For \(m\ge r\), take \(r+1\) columns \(u_0,\ldots,u_r\) of height \(n^m\) over \(U_{G^m}\).
A superscript \((q)\) on a matrix indicates its action on the \(q\)-th group and coordinate factors, with identities elsewhere.
Impose the group-ring equations
\[
 \begin{aligned}
      D^{(q)}u_j&=0 && (1\le q\le m,\ 0\le j\le r),\\
      L_0^{(q)}u_0-\sum_{j=1}^r L_j^{(q)}u_j&=0 && (1\le q\le m).
 \end{aligned}                                                       \tag{1}
\]
Write \(b_m\) for the kernel dimension of this one stacked matrix.
Only the other rows retain their original scalar coefficients.
The following bounds hold with \(a_*=\max_c a_c\).
\[
 \boxed{\quad
     \sum_{c:\,a_c>0} a_c^r\le b_r=1,\qquad
     \sum_{c:\,a_c>0} a_c^m\le b_m\le a_*^{\,m-r}\quad(m>r).
       \quad}                                                        \tag{2}
\]
In particular \(0<a_{*}<1\), every \(m\ge k\) gives \(0<b_m<1\), and
\[
                            \lim_{m\to\infty} b_m^{1/m}=a_* .
\]
The bounds and the limit also hold for other lists on a module of dimension one satisfying the proper sublist isomorphism condition, allowing \(a_*=0\) or \(1\) in that generality.
At \(m=k\) a single test of \(b_k>0\) is equivalent to existence of a direction of positive nullity.

For a scalar list \(L_j=\lambda_{g_j}\) of distinct group elements there is an additional equivalence requiring **no** minimality.
Some nonzero linear combination has nonzero kernel if and only if the element
\[
   \sum_{\sigma\in S_k}\operatorname{sgn}(\sigma)
        (g_{\sigma(1)},\ldots,g_{\sigma(k)})\in\mathbb Z[G^k]         \tag{3}
\]
has nonzero kernel on the product group, where the list in (3) is renumbered from \(1\) to \(k\).
The \(k!\) ordered tuples are distinct and the corresponding left translations are linearly independent by evaluation at the identity.
At the support minimum the nullity of (3) equals \(b_k\).

In the minimum above, all ratios in a direction of positive nullity are algebraic over the field of the other rows and \(F(G)\), with the simultaneous degree bound (8).
For abelian quotients killing the labels of the other rows one has the order bound (9).
More precisely for the asymptotics, (10) below splits \(b_m\) for \(m>r\) into contributions of the individual directions.
The ratio \(b_m/a_*^m\) decreases weakly to a positive finite number given in (11).
The contributions can include more than just the simple joint eigenspaces.

## Argument

### A rank comparison for commuting substitutions

For any group \(J\), let \(T(x)\) be a rectangular matrix over \(U_J[x_1,\ldots,x_s]\) with central variables.
Suppose \(C_1,\ldots,C_s\in U_H\) commute with one another for a second group \(H\).
Then
\[
           \operatorname{rk}_{J\times H} T(C)
                \ \ge\ \inf_{c\in\mathbb C^s}\operatorname{rk}_J T(c).
                                                                        \tag{4}
\]
The entries of \(C\) may be unbounded and need not be normal.

To see this, enlarge \(J\) to \(J'=J*\mathbb F_2\), which is ICC by the [free product argument of C1025](Yin_C_A1025_v1.md#rank-preserving-automorphisms-before-identifying-their-field).
Subgroup inclusions preserve the affiliated operations and ranks on both sides.
Then \(E=U_{J'}\) is a simple regular ring complete for its normalized rank, with center \(\mathbb C\), by [C1024](Yin_C_A1024_v1.md#the-initial-ring-and-its-extensions) applied to the whole factor.
Indeed every affiliated element is a fraction of bounded ones there.
Pull the product rank back to \(E\otimes_{\mathbb C}\mathbb C[x_1,\ldots,x_s]\) by substitution in the separate factor.
This is a normalized Sylvester rank, so [C1034 (2)](Yin_C_A1034_v1.md#a-spectral-measure) bounds it below by the integral of the residue ranks at prime ideals.
Every prime is contained in a maximal ideal, whose residue is \(\mathbb C\) by the [weak Nullstellensatz](../audits/literature/The26b/Yin_U002.md#residue-fields-of-finite-type-algebras).
[C1035](Yin_C_A1035_v1.md#sublevels-over-the-ground-field) bounds the prime rank below by that scalar specialization.
This proves (4), including its direction of comparison.
The same proof works with the commuting tuple in any nonzero projection corner in the second factor.
Use the normalized corner trace on the product corner as well.
Substitution is still unital there, so the very same comparison applies with that normalization.

### Alternation and a commuting tuple

Take \(X_1,\ldots,X_l\in U_G\).
Write
\[
  A_{qj}=X_j^{(q)}\quad (1\le q,j\le l),\qquad
  \Delta(X_1,\ldots,X_l)
        =\sum_{\sigma\in S_l}\operatorname{sgn}(\sigma)
                  \prod_{q=1}^l A_{q,\sigma(q)}.
\]
We claim that \(\Delta\) is a unit if and only if every scalar combination with a nonzero coefficient vector is a unit.
In that case \(A\) is invertible as well.
If a combination has nonzero kernel projection \(p\), then the \(X_jp\) are linearly dependent and
\[
            \Delta(X_1,\ldots,X_l)p^{\otimes l}
                      =\Delta(X_1p,\ldots,X_lp)=0.
\]
This is the implication in C96, using the positive product trace.

For the converse we first give the needed determinant identities.
All entries from different rows commute.
For any additional \(X_0\in U_G\), write \(y_q=X_0^{(q)}\) and let \(\Delta_j\) be the determinant with column \(j\) replaced by \(y\).
When \(\Delta\) is a unit, we have
\[
                   C_j=\Delta^{-1}\Delta_j,\qquad
                   A C=y,\qquad [C_i,C_j]=0 .                       \tag{5}
\]
Indeed the matrix \(H\) with entry \(H_{jq}\) the signed cofactor deleting row \(q\) and column \(j\) satisfies \(HA=\Delta I_l\).
Each entry of the product is the expansion along the replaced column, since the complementary minor commutes with the entries from the deleted row.
A repeated column gives zero by pairing permutations.
Thus \(\Delta^{-1}H\) is a left inverse, hence an inverse by finiteness of the affiliated matrix algebra.
The same expansion gives \(Hy=(\Delta_j)_j\), proving the first two identities.

For two distinct rows \(p<q\), use \(AC=y\) twice.
In \(\sum_{i,j}A_{pi}A_{qj}C_i C_j\), move \(A_{qj}\) to the left, sum over \(i\), then commute \(y_p\) past \(A_{qj}\).
The result is \(y_p y_q\).
The corresponding sum with \(C_j C_i\) gives \(y_q y_p\).
Subtracting gives
\[
       \sum_{i<j}(A_{pi}A_{qj}-A_{pj}A_{qi})[C_i,C_j]=0.
\]
Fix \(u<v\), multiply each such equation on the left by
\((-1)^{p+q+u+v}\) times the determinant deleting rows \(p,q\) and columns \(u,v\), and sum over \(p<q\).
Use the empty minor \(1\) for \(l=2\).
The coefficient of \([C_i,C_j]\) is the determinant replacing columns \(u,v\) by columns \(i,j\), by the two-column expansion.
The expansion only reorders entries from distinct rows.
Every coefficient vanishes except \(\Delta\) at \((i,j)=(u,v)\).
This proves commutation, automatic for \(l=1\).

Now assume every nontrivial scalar combination of \(X_1,\ldots,X_l\) is a unit.
Induct on \(l\), the assertion being immediate for \(l=1\).
For \(l>1\) use the first \(l-1\) columns and copies, with determinant \(\Delta'\) a unit by induction.
Use \(X_l\) as the additional column in (5) for that smaller system.
Expansion of the full determinant along the last row gives
\[
            \Delta=\Delta'\left(X_l^{(l)}
                       -\sum_{j<l} X_j^{(l)} C_j\right).
\]
In each term with \(j<l\), moving the final column of the complementary minor to position \(j\) accounts for the displayed minus sign together with the cofactor sign.
By (5) the \(C_j\) commute and belong to the first \(l-1\) copies.
Every scalar specialization of the parentheses has rank one, so (4) gives rank one there and hence a unit.
This proves the claim and (3).

### Counting the exceptional directions

Choose an isomorphism \(V:U_G\to K\), for instance the inverse of \(L_1|_K\), and put \(X_j=L_jV\).
The first line of (1) means that each \(u_j\) belongs to the range of the tensor power of the kernel projection of \(D\).
Indeed the kernel projections on distinct factors commute and their product is this tensor power.
The map \(V^{\otimes m}\) identifies that range with one copy of \(U_{G^m}\), using the tensor product of its inverses on \(K\).
Making this change of unknowns, denoting the new unknowns by \(v_j\), leaves the single system
\[
                   X_0^{(q)} v_0=\sum_{j=1}^r X_j^{(q)} v_j
                              \qquad(1\le q\le m).                     \tag{6}
\]
This deduction only uses affiliated isomorphisms to compute the dimension of the original group-ring system.

All nontrivial combinations of \(X_1,\ldots,X_r\) are units.
Apply (5) on the first \(r\) copies.
There \(v_0\) is arbitrary and \(v_j=C_jv_0\), giving \(b_r=1\).
For every \(c\), the joint eigenspace
\[
        \bigcap_{j=1}^r\ker(C_j-c_j)
             =p_c^{\otimes r} U_{G^r},\qquad
        p_c=\pi_{\ker(X_0-\sum_j c_j X_j)}
                                                                        \tag{7}
\]
has dimension \(a_c^r\).
In fact \(v_j=c_jv_0\) solves the first \(r\) equations precisely when \(v_0\) belongs to the kernel in every factor, and the solution for those \(v_j\) is unique.
For any finite set of distinct points these joint eigenspaces are in algebraic direct sum.
For each one, a scalar polynomial equal to one there and zero on the others is a product of normalized coordinate differences.
Its evaluation at \(C\) isolates the corresponding summand.
Dimension gives \(\sum_c a_c^r\le1\).
Hence there are only finitely many directions at each positive threshold and at most countably many altogether.
A positive supremum is attained, and in the minimum under consideration it is strictly below one by the calculation on \(K\).

For \(m>r\) the remaining equations on \(v_0\) are the stack
\[
           \left(X_0^{(q)}-\sum_j X_j^{(q)} C_j\right)v_0=0
                                    \qquad(r<q\le m).
\]
At \(m=r+1\) the one entry is the determinant for the ordered list \(X_1,\ldots,X_r,X_0\) multiplied on the left by \(\Delta(X_1,\ldots,X_r)^{-1}\).
In the scalar case the full determinant differs from (3) by a column permutation sign and right multiplication by the unit \(V^{\otimes k}\), obtained by factoring \(V\) on the right in every copy.
This gives the equality of nullities for (3).
At any \(m>r\), substituting scalar \(c\) in the stack leaves kernel dimension \(a_c^{m-r}\) over the last \(m-r\) factors by the product of their kernel projections.
Thus (4) bounds the actual rank below by \(1-a_*^{m-r}\).
For the opposite bound on nullity, take \(v_0\in p_c^{\otimes m}U_{G^m}\) and \(v_j=c_jv_0\).
These give solutions in direct sum by (7) on the first \(r\) factors.
This proves (2), and taking \(m\)-th roots gives the limit.

### Restrictions on the row coefficients and group labels

Let \(F\) be the field generated by the coefficients in \(D\) over the rank field \(F(G)\) of [C1025 (1)](Yin_C_A1025_v1.md#one-group-and-one-auxiliary-group).
Every direction \(c\) with \(a_c>0\) satisfies
\[
                           [F(c):F]\le a_c^{-r}.                     \tag{8}
\]
Indeed every automorphism of \(\mathbb C\) fixing \(F\) preserves the rank of the matrix with the replacement row \(R(c)\) and the other rows \(D\).
Thus the orbit of \(c\) has at most \(a_c^{-r}\) points by (2).
A transcendental coordinate would have infinitely many images by translating it in a transcendence basis over \(F\) and extending to the algebraic closure.
For an algebraic tuple, every embedding of the finite extension over \(F\) extends to an automorphism of \(\mathbb C\) by using a transcendence basis over the algebraic closure of \(F\) in \(\mathbb C\).
Separability now gives (8).
This is a simultaneous bound on all ratios in the selected row conditional on the other rows.

Multiply rows on the left and columns on the right by group elements, arranging that one term of row \(i\) has label \(e\).
These operations preserve rank, both minima and the distinct positions within each matrix entry.
Let \(H\) be generated by the resulting labels.
Let \(A\) be any abelian quotient of \(H\) killing every label of every other row.
If exactly \(d\) distinct nonidentity elements of \(A\) occur on row \(i\), then
\[
                                |A|\le a^{-d}.                      \tag{9}
\]
For \(d=0\) the quotient is trivial.
Otherwise group the actual terms of the row by their images in \(A\), keeping their original coefficients in each sum.
Write the resulting row as \(M_0+M_1+\cdots+M_d\), where \(M_0\) corresponds to the identity.
Each nontrivial combination of a proper sublist of these maps is an isomorphism on the corresponding \(K\), by disjointness of the lists and the earlier proper sublist result.
Thus the proof of (2) applies with \(r=d\).

Right coset decomposition gives the same ranks on \(H\).
Each character \(\chi:A\to\mathbb T\) multiplies the labels by its values without changing the rank, by conjugation by the diagonal unitary with entries \(\chi(\bar h)\) at \(h\in H\).
All other rows are fixed.
The coefficients of \(M_1,\ldots,M_d\) in the twisted sum are the values on the \(d\) generating elements of \(A\), so different characters give distinct normalized directions of nullity \(a\).
There are at most \(a^{-d}\) of these by (2).
A finitely generated abelian group has infinitely many characters if infinite and exactly its order many otherwise, by decomposition into cyclic groups.
This proves (9).
Applying the argument to the adjoint gives the column versions of (2), (8) and (9).

### Separating directions in the higher powers

Work in (6) after eliminating \(v_1,\ldots,v_r\).
Let \(E_m\) be the allowed submodule for \(v_0\) on the first \(m\) copies, \(m\ge r\), so \(\dim E_m=b_m\).
It is the full module for \(m=r\).
Each \(C_j\) on the first \(r\) copies preserves \(E_m\), by their commutation and the other separate copies.
On \(E_m\) they therefore define a commuting tuple in the corner for its projection.
This uses invariance, with no assertion that the projection commutes with the tuple.

Let \(\mathcal A=\{c:a_c>0\}\).
Choose a linear form \(l\) separating its points, possible since a countable union of proper complex hyperplanes has Lebesgue measure zero.
Use \(T_m=l(C)|_{E_m}\).
Define
\[
           w_{m,c}=\lim_{j\to\infty}
                         \dim\ker_{E_m}(T_m-l(c))^j
                       \qquad(c\in\mathcal A).
\]
Distinct scalar values have generalized eigenspaces in direct sum at each finite power by polynomial interpolation modulo pairwise coprime powers of distinct linear factors.
For example one can isolate a summand by multiplying the powers for the other summands and inverting that product modulo the power of the chosen summand by the Euclidean algorithm.
Hence \(\sum_c w_{m,c}\le b_m\).
By the tensor solutions used in (7) and (2) we have \(w_{m,c}\ge a_c^m\).
We claim
\[
 \boxed{\quad b_m=\sum_{c\in\mathcal A} w_{m,c}\quad(m>r),\qquad
             w_{m+1,c}\le a_c w_{m,c}\quad(m\ge r).\quad}            \tag{10}
\]

Here is the comparison needed for one more copy.
If \(W\subseteq E_m\) is any submodule given by a projection and invariant for all \(C_j\), extend it by the identity on the new copy.
Write \(h(W)\) for the dimension of the kernel on this extended module of
\[
                    X_0^{(m+1)}-\sum_j X_j^{(m+1)} C_j .
\]
For \(W\ne0\) let \(\mu_W\) be the probability of C1034 in the proof of (4), using \(X_j\) on the new copy and using the tuple restricted to \(W\) for the commuting substitutions.
Then
\[
             h(W)\le (\dim W)\sum_{c\in\mathcal A}
                                  a_c\,\mu_W(\{\mathfrak m_c\}),
\]
where \(\mathfrak m_c\) is the maximal ideal of \(c\).
Indeed if a prime gives positive nullity in (4), every scalar specialization above that prime has nullity at least that large by C1035.
Only finitely many scalar points do so.
The prime must itself be maximal.
To see this, for each coordinate the product of the linear differences from the corresponding finitely many scalar values belongs to the prime.
Otherwise localize the residue domain by inverting that product and take a maximal ideal of this nonzero finitely generated complex algebra.
The weak Nullstellensatz gives a scalar point avoiding the product's zeros, a contradiction.
Primality now puts one such linear difference in the prime for each coordinate.
This proves the claim about prime ranks and hence the comparison, with the factor \(\dim W\) undoing the corner normalization.
Zero submodules can just be omitted.

For \(W=\ker_{E_m}(T_m-l(c))^j\), the measure is supported on \(l=l(c)\) by [C1034 (1)](Yin_C_A1034_v1.md#a-spectral-measure), since the indicated power vanishes there.
Thus \(h(W)\le a_c\dim W\).
The restricted kernel in this comparison is exactly \(\ker_{E_{m+1}}(T_{m+1}-l(c))^j\), since the extension of \(E_m\) only needs the new equation to give \(E_{m+1}\).
This proves the inequality in (10) on increasing \(j\).

Finally fix \(\epsilon>0\), let \(B_\epsilon=\{c:a_c\ge\epsilon\}\), and put \(D=\prod_{c\in B_\epsilon}(T_m-l(c))\) on \(E_m\), with empty product the identity.
Use \(W_j=\operatorname{im}_{E_m} D^j\), understood as a module and therefore given by the range projection.
These modules are invariant for the tuple.
The mass of the zero set of the product polynomial for \(\mu_{W_j}\), multiplied by \(\dim W_j\), is
\[
               \dim W_j-\lim_{i\to\infty}\dim W_{j+i}
\]
by C1034 (1) on the restriction.
Thus \(h(W_j)\) has upper limit at most \(\epsilon b_m\).
Multiplication by \(D^j\) in the old copies maps \(E_{m+1}\) into the kernel counted by \(h(W_j)\) by commutation.
The kernel of that multiplication on \(E_{m+1}\) has dimension at most \(\sum_{c\in B_\epsilon}w_{m+1,c}\) by the same polynomial decomposition.
It follows that
\[
                   b_{m+1}\le\sum_{c\in B_\epsilon}w_{m+1,c}
                                                +\epsilon b_m .
\]
Letting \(\epsilon\downarrow0\) proves equality in (10).

In particular \(b_{m+1}\le a_* b_m\) even at \(m=r\).
When \(a_*>0\) the ratios \(w_{m,c}/a_c^m\) decrease weakly to numbers \(\ell_c\ge1\).
We obtain
\[
                 \lim_{m\to\infty} b_m/a_*^m
                        =\sum_{c:\,a_c=a_*}\ell_c .                 \tag{11}
\]
Indeed \(w_{m,c}/a_*^m\le a_*^{-r} w_{r,c}(a_c/a_*)^{m-r}\), with \(\sum_c w_{r,c}\le1\).
Thus the limit is finite, and every smaller positive direction contributes zero to it.

### Checks and unresolved step

For two scalar labels the determinant reduces, after multiplying by units, to the difference of two independent copies of one group element.
It has zero kernel for distinct labels in a torsion-free group, since the ratio in the product group has infinite order and a square summable function constant on each of its orbits is zero.
If the group instead has an element of order \(h>1\), the scalar list consisting of the identity and this element has \(h\) directions of nullity \(1/h\), by Fourier transformation on its cyclic subgroup.
The sum in (2) at \(r=1\) is then one and \(b_m=h^{1-m}\), since all \(m\) eigenvalues must coincide in (6).
This also attains (9).

The commuting tuple need not act normally.
For example in a matrix algebra with normalized trace take \(r=1\), \(X_1=I_2\) and \(X_0\) the size-two Jordan block at one.
Only \(c=1\) occurs with \(a_c=1/2\), but \(b_2=1/2\), since the difference of the two nilpotent parts kills the first basis tensor and the symmetric sum of the two mixed basis tensors and has rank two.
Thus the lower sum \(1/4\) need not be the full nullity.
This check concerns the affiliated calculation, without a group-basis realization.

For the minimal matrix all the scalar coefficients of one row have been removed from the test on the product, and a nonzero kernel there forces a scalar direction on the original group.
To exclude the putative minimal witness one would need to deduce vanishing of the kernel of (1) at \(m=k\) directly from the retained rows, the group labels and torsion-freeness.
Even for a minimal scalar list one still has to exclude a kernel of the signed element (3) for arbitrary length.
The upper bound in (2) permits strictly positive nullities tending to zero, and (9) gives no obstruction when the relative abelian quotient is trivial.
The other rows remain fixed throughout, so (8) gives no unconditional reduction to algebraic numbers.

## Current assessment

[Selected decision](#decision-reviewed-row-directions)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-26T15:31 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Row and column tests, the converse for alternating scalar lists, simultaneous degree and quotient bounds, direction contributions, recursion and limiting coefficient. |
| argument | [Argument](#argument) | The proper sublists, rank at commuting substitutions, all cofactor identities and kernel dimensions, conjugate directions, generalized eigenspaces and the comparisons on a further copy. |
| dependency | [C892](Yin_C_A0892_v1.md#decision-reviewed-minimal-fractional-matrix) | Size and trace at the minimum, deletion of a row and nonvanishing at every coordinate. |
| dependency | [C1964](Yin_C_A1964_v1.md#decision-reviewed-finite-coefficients) | Uniqueness of the row relation on its original nonzero positions under both minima. |
| dependency | [C453](Yin_C_A0453_v1.md#decision-reviewed-tensor-differences) | Affiliated column dimensions and operations on independent group factors. |
| dependency | [C96](Yin_C_A0096_v1.md#decision-alternating-coefficients) | Alternation on independent copies for the implication from a kernel to the alternating tensor. |
| dependency | [C1025](Yin_C_A1025_v1.md#decision-reviewed-single-group-field) | Free enlargement to an ICC group and rank invariance under coefficient automorphisms fixing the rank field. |
| dependency | [C1024](Yin_C_A1024_v1.md#decision-reviewed-factor-field) | Simple complete rank ring and center for the affiliated algebra of the enlarged factor. |
| dependency | [C1034](Yin_C_A1034_v1.md#decision-reviewed-central-measure) | Probability on prime ideals, limit on principal opens and lower rank bound from specialization, including restrictions to corners. |
| dependency | [C1035](Yin_C_A1035_v1.md#decision-reviewed-specialization) | Rank monotonicity on specialization from the prime to a closed point. |
| dependency | [The26b U2](../audits/literature/The26b/Yin_U002.md#residue-fields-of-finite-type-algebras) | Weak Nullstellensatz for finitely generated complex algebras, also after inverting one element. |

### Decision reviewed-row-directions

| Field | Value |
| --- | --- |
| date | 2026-12-26T15:36 |
| status | proved |
| reason | I accept the proof after R1938. The scalar alternating test needs no minimality. The uniform direction bounds for a row of a matrix use both minima, and the degree is relative to the remaining rows and the rank field. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Row and column tests, the converse for alternating scalar lists, simultaneous degree and quotient bounds, direction contributions, recursion and limiting coefficient. |
| argument | [Argument](#argument) | The proper sublists, rank at commuting substitutions, all cofactor identities and kernel dimensions, conjugate directions, generalized eigenspaces and the comparisons on a further copy. |
| dependency | [C892](Yin_C_A0892_v1.md#decision-reviewed-minimal-fractional-matrix) | Size and trace at the minimum, deletion of a row and nonvanishing at every coordinate. |
| dependency | [C1964](Yin_C_A1964_v1.md#decision-reviewed-finite-coefficients) | Uniqueness of the row relation on its original nonzero positions under both minima. |
| dependency | [C453](Yin_C_A0453_v1.md#decision-reviewed-tensor-differences) | Affiliated column dimensions and operations on independent group factors. |
| dependency | [C96](Yin_C_A0096_v1.md#decision-alternating-coefficients) | Alternation on independent copies for the implication from a kernel to the alternating tensor. |
| dependency | [C1025](Yin_C_A1025_v1.md#decision-reviewed-single-group-field) | Free enlargement to an ICC group and rank invariance under coefficient automorphisms fixing the rank field. |
| dependency | [C1024](Yin_C_A1024_v1.md#decision-reviewed-factor-field) | Simple complete rank ring and center for the affiliated algebra of the enlarged factor. |
| dependency | [C1034](Yin_C_A1034_v1.md#decision-reviewed-central-measure) | Probability on prime ideals, limit on principal opens and lower rank bound from specialization, including restrictions to corners. |
| dependency | [C1035](Yin_C_A1035_v1.md#decision-reviewed-specialization) | Rank monotonicity on specialization from the prime to a closed point. |
| dependency | [The26b U2](../audits/literature/The26b/Yin_U002.md#residue-fields-of-finite-type-algebras) | Weak Nullstellensatz for finitely generated complex algebras, also after inverting one element. |
| review | [R1938](../audits/reviews/Yin_R_A1938_v1.md#finding) | Independent verification of all assertions, including the determinant order, specialization, compression and the limiting contributions. |

---
author: Yin
---

# Determinant bounds when the convex subgroups of each finitely generated subgroup are well ordered

A delegated researcher for Yin developed this project deduction on 14 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [S31](../strategies/Yin_S_A0031.md#mechanism).
The [finite matrix test of C622](Yin_C_A0622_v1.md#the-matrices-for-arbitrary-right-actions) only involves supports from paths on an ordered set.
We descend to smaller convex subgroups using the [coefficient matrices of C621](Yin_C_A0621_v2.md#statement).
Although the sizes of these matrices can grow, a descent through infinitely many jumps would use only finitely many distinct parts of the original supports.
This allows us to impose the order condition of C622 separately on finitely generated subgroups.

The main researcher for Yin revised [C623 v1](Yin_C_A0623_v1.md#statement) on 14 December 2026 UTC after [R571](../audits/reviews/Yin_R_A0571_v1.md#finding) identified the missing unit condition in the descent it cited.
We now apply [C621 v2](Yin_C_A0621_v2.md#statement), checking its condition (U) on every inner series ring.
The two conclusions are unchanged.

## Statement

Let \(\Gamma\) be a bi-ordered group satisfying
\[
  \text{for every finitely generated }\Delta\le\Gamma,\quad
  \text{the convex subgroups of }\Delta
                    \text{ are well ordered by inclusion}.           \tag{1}
\]
The order on \(\Delta\) is the restricted order.
Equivalently, none of these \(\Delta\) has an infinite strictly decreasing sequence of convex subgroups.
Condition (1) passes to subgroups with their restricted orders.
Every bi-ordered abelian group satisfies (1).
Indeed in a finitely generated abelian subgroup a strict inclusion of convex subgroups strictly increases the dimension of their rational spans.
If a positive multiple of an element lies in a convex subgroup, the element itself lies there by the order bounds.

Let \(S\) be a unital subring of a division ring \(F\).
Use [crossed ordered series](Yin_C_A0567_v1.md#series-ranks-and-positive-letters) on \(\Gamma\), with automorphisms preserving \(S\) and factors in \(S^\times\).
Write \(R_L=S((L))\) and \(\mathcal E_L=F((L))\) using the restricted multiplication on a subgroup \(L\le\Gamma\).
Supports are well ordered.
Suppose \(v:F^\times\to\mathbb R\) is a homomorphism in additive notation, invariant under the indicated automorphisms, with
\[
            v(\operatorname{Det}_F D)\ge0
     \quad\text{for every square }D\text{ over }S
                                     \text{ invertible over }F .     \tag{2}
\]
Use the [Dieudonné determinant](Yin_C_A0517_v1.md#statement).
Write \(\nu_L\) for the value of \(v\) on the first coefficient of a nonzero series in \(\mathcal E_L\), and also for its application to a determinant over that division ring.
This gives a homomorphism since the two first terms multiply and \(v\) vanishes on \(S^\times\) by (2).

Let \(D\) be a square matrix over \(R_\Gamma\) invertible over \(\mathcal E_\Gamma\).
For each entry support \(A\) assume the following two properties.

* For each [convex jump](Yin_C_A0525_v1.md#finitely-many-jumps) \(N<H\) in \(\Gamma\) and each \(g\in\Gamma\), the image of \(g^{-1}(A\cap gH)\) in \(H/N\subseteq\mathbb R\) meets each interval \((-\infty,c]\) in a finite set.
* For every decreasing sequence of cosets \(g_iL_i\) of convex subgroups, the intersections \(A\cap g_iL_i\) eventually agree.

Then
\[
                                  \nu_\Gamma(D)\ge0.                 \tag{3}
\]
There are no support restrictions on the inverse beyond membership in the full ordered series division ring.

In the setting of [C572](Yin_C_A0572_v1.md#statement), replace the cyclicity alternative at a jump by **(1) on \(J_0/H_0\)**.
Keep the other alternatives, the provision for restrictions to finitely generated subgroups and the approximation by equivariant torsion-free quotients of \(K\).
In the countable case it also suffices to impose (1) directly on each \(\Gamma=J_v/H\) used at such a jump in [C572, (7)](Yin_C_A0572_v1.md#which-classes-the-weight-detects).
Then for the extension \(1\to K\to G\to B\to1\) and the conventions of C572,
\[
 \ell_G(A)\ge\ell_K(c(A)),\qquad
 \mathcal P_G(T)\ge\ell_K(c(A))
       \ge\sum_{p\ \mathrm{prime}}(r-r_p(T))\log p\ge0.               \tag{4}
\]
The first inequality is for every full square \(A\) over \(\mathbb C(K)*B\).
The second chain is for every rectangular integral group-ring matrix \(T\) of positive rank \(r\) and each full square submatrix \(A\) of size \(r\).
Matrix traces are summed on the diagonal.
The nonnegative bound for the omitted-zero logarithm includes rank zero and finite extensions.

## Argument

### Convex subgroups and translations

All convex subgroups of \(\Gamma\) are normal.
In fact conjugation permutes them in order, and they form a chain.
If a subgroup \(L\) moves, take \(t\), replacing it by its inverse if necessary, with \(tLt^{-1}\subsetneq L\).
For \(a\in L\setminus tLt^{-1}\) and \(\Delta=\langle t,a\rangle\), the intersections
\[
                       \Delta\cap t^iLt^{-i},\qquad i\ge0,
\]
would form a strictly decreasing sequence of convex subgroups, witnessed by \(t^iat^{-i}\) at step \(i\).
This contradicts (1).

In particular, cutting a translated support \(rAs\) by a coset of a convex subgroup \(L\) amounts to cutting \(A\) by a coset of the **same** \(L\).
The first support hypothesis also holds after such translations.
Indeed if \(rAs\) meets \(gH\), use \(r^{-1}gs^{-1}\) as the representative for the cut on \(A\).
After taking out the representatives, the change in \(H\) is conjugation by \(s^{-1}\).
This induces an increasing automorphism on \(H/N\), preserving finiteness below because the nonzero ordered subgroup \(H/N\) is cofinal in \(\mathbb R\).
Both support hypotheses pass to subsets.

### One step of the descent

Suppose (3) fails and put \(G_0=\Gamma,\ D_0=D\).
At step \(i\) we have a convex subgroup \(G_i\) of \(\Gamma\) and a full square matrix \(D_i\) over \(R_{G_i}\) with \(\nu_{G_i}(D_i)<0\).
The group \(G_i\) cannot be trivial by (2).
For each nonempty entry support we will have a description
\[
                    rUs,\qquad U=A\cap aG_i,                        \tag{5}
\]
where \(A\) is an original entry support and \(r,s,a\in\Gamma\).
We keep the identity of that original entry with the set \(U\).
Initially use the entire original supports with \(r=s=e\).

Left multiply the matrix by a scalar homogeneous unit of degree \(d^{-1}\), where \(d\) is the least degree of all entries together, and denote the result by \(P\).
Here and below a lift of a degree means a monomial at that degree with coefficient a unit of \(S\).
All such lifts have value zero.
Thus \(P\) has the same negative determinant value, and all its degrees are at least \(e\).

Write \(b^{-1}\) for the least degree of \(P^{-1}\).
Then \(b>e\).
Otherwise both \(P\) and \(P^{-1}\) are supported in degrees at least \(e\) and their constant matrices are inverse.
In this case the determinant value is that of the constant matrix of \(P\), contradicting (2).
Indeed Gaussian elimination with the nonzero constant pivots gives those same pivots on taking constants, since inversion of each pivot series preserves nonnegative support and inverts its constant.
This also gives value zero for an identity matrix plus a matrix supported strictly above \(e\).

Let \(G_{i+1}<H_i\) be the jump of \(b\) in \(\Gamma\).
It lies in \(G_i\) by convexity.
Write \(\pi_i:H_i\to H_i/G_{i+1}\subseteq\mathbb R\) for the ordered quotient.
Keep in \(P\) exactly the terms with degree \(h\) satisfying
\[
                         h\in H_i,\qquad \pi_i(h)\le\pi_i(b),         \tag{6}
\]
and call the result \(Q\).
Thus each occupied \(G_{i+1}\)-coset is kept or discarded in full.
Every deleted degree is strictly greater than \(b\), since all degrees of \(P\) are nonnegative.
It follows that
\[
                  Q=P(I+Z),\qquad Z=P^{-1}(Q-P)
\]
with \(Z\) supported strictly above \(e\).
The geometric inverse of \(I+Z\) exists and differs from \(I\) only in strictly positive degrees, by the [ordered support calculation of C567](Yin_C_A0567_v1.md#series-ranks-and-positive-letters) applied to the union of the entry supports.
Thus \(Q\) is full and has the same negative determinant value.
The least degree of \(Q^{-1}=(I+Z)^{-1}P^{-1}\) is still \(b^{-1}\), since the correction has all degrees strictly above \(b^{-1}\).
Consequently some retained degree is outside \(G_{i+1}\).
Otherwise \(Q^{-1}\) would be over \(\mathcal E_{G_{i+1}}\) by elimination over this division subring.

By the first support hypothesis and (5), there are only finitely many projected degrees in \(Q\).
For each projected degree choose an entry meeting that coset and lift the projected degree by a homogeneous unit at the least degree of the entry in the coset.
For degree zero we may use the identity, since \(P\) starts at \(e\).
For the subgroup of the real quotient generated by the finitely many projected degrees, choose representatives that are products of these lifts and their inverses.
The preimage of this subgroup in \(H_i\) contains all supports of \(Q\).

Group the series by these cosets, with coefficient division ring \(\mathcal E_{G_{i+1}}\), subring \(R_{G_{i+1}}\) and homomorphism \(\nu_{G_{i+1}}\).
This grouping is compatible with products since the cosets are convex and the representatives act by conjugation.
Conjugation preserves both coefficient rings and the first coefficient value, and each factor from the chosen representatives is a homogeneous unit over \(G_{i+1}\).
The value obtained by first taking the lowest projected degree and then the first inner coefficient agrees with the original value.
Indeed the first occupied coset contains the least original degree, and extracting its representative only multiplies by a lift of value zero.
This also gives equality for determinants by elimination.
In particular all the homogeneous factors here have value zero by their original degrees and unit coefficients.
For (U) of C621 v2 we also check every unit of \(R_{G_{i+1}}\).
Its first coefficient times a conjugate of the first coefficient of its inverse, followed by a unit factor of the crossed product, is one.
Thus that first coefficient has a right inverse in \(S\) and hence is a unit of \(S\), since \(S\) is contained in the division ring \(F\).
Its \(v\)-value is zero by (2) for scalars and their inverses.
This verifies (U) without assuming the matrix inequality over the inner series ring.

The matrix \(Q\) is a polynomial in the projected degrees and is full over the corresponding division ring by elimination over the division subring of definition.
Applying [the finite coefficient implication of C621, (3)](Yin_C_A0621_v2.md#statement) to \(Q\) gives a full finite square matrix \(D_{i+1}\) over \(R_{G_{i+1}}\) with negative determinant value.
Each nonzero entry comes from a single projected term of \(Q\) up to multiplication on the left and right by products of the chosen lifts and their inverses.
In particular its support has form (5) at step \(i+1\).
In fact the chosen coefficient takes the part of \(rUs\), after the normalization by \(d^{-1}\), in one \(G_{i+1}\)-coset and removes a representative.
By normality its part in the original coordinates is a set \(U'=A\cap a'G_{i+1}\) contained in \(U\).
Multiplication by homogeneous units only translates the resulting support.
This completes the step.

### Finitely many parts of the original supports

Consider the whole putative descent.
At step \(i\) record, for each original support \(A\), the nonempty sets \(U\) occurring in (5).
Also include at level \(i+1\) every part \(U'\) retained in (6) from a current entry, even if it is unused in \(D_{i+1}\).
There are finitely many sets at each level.
For one original support, distinct sets at the same level are disjoint.
Each set at level \(i+1\) has a unique parent at level \(i\), namely its containing set for that support.

Only finitely many distinct sets occur throughout.
Indeed if a set repeats from one level to the next, its new occurrence is the only child of the old one.
This uses that all the copies in (5) are cut by cosets of the same original subgroup \(G_{i+1}\).
Contract consecutive repetitions, also keeping just one vertex for a repetition that continues forever.
Each vertex still has finitely many children, since a first strict change, if any, occurs at a finite level.
If there were infinitely many vertices, we could choose a root and then successive children each having infinitely many descendants.
This would give an infinite sequence of strictly decreasing intersections of one \(A\) with nested convex cosets, contrary to the second support hypothesis.
This argument uses the same finite branching observation as [C622 for the sets of prefixes](Yin_C_A0622_v1.md#descending-chains-of-cosets).

Let \(\Delta\) be generated by the least elements of all the recorded sets.
This subgroup is finitely generated.
We verify inductively that all the \(r,s\) in (5) and all the degrees of the lifts used above belong to \(\Delta\).
Initially the translations are trivial.
The least element \(d\) at a step is \(r(\min U)s\) for one entry, by bi-invariance.
For a projected degree retained in (6), the representative chosen from an entry has degree \(d^{-1}r(\min U')s\).
The other representatives are products of these and their inverses.
The description of the entries given by C621 therefore puts all new translations in \(\Delta\).
This explains the need to keep the parts used for choosing the lifts even when the finite matrix uses fewer coefficients.

At every step we retained a nonzero projected degree.
Its lift has degree in \(\Delta\cap H_i\) outside \(G_{i+1}\).
Thus
\[
                        \Delta\cap G_{i+1}\subsetneq\Delta\cap G_i
                            \quad\text{for all }i.
\]
These are convex subgroups of \(\Delta\), contradicting (1).
This proves (3).

### Passage to the regular logarithm

For each countable group in the comparison take \(S=S'\), \(F=D_H\) and \(v\) from [C572, (5)–(9)](Yin_C_A0572_v1.md#which-classes-the-weight-detects).
In particular (2) is [C572, (9)](Yin_C_A0572_v1.md#positive-matrices-and-their-reductions).
The right group \(\Gamma=J_v/H\) embeds as an ordered subgroup of \(J_0/H_0\).
Its lifts preserve both \(S\) and \(v\), and their factors belong to \(H\subseteq S^\times\).
Condition (1) holds by restriction or by the direct assumption for this \(\Gamma\).

For every matrix in [the sufficient test of C622](Yin_C_A0622_v1.md#the-matrices-for-arbitrary-right-actions), the two support hypotheses hold by the [first and third support conclusions there](Yin_C_A0622_v1.md#statement).
Thus (3) supplies the required positivity, in particular on the matrices used with the fixed denominator for all powers in [C620, (7)](Yin_C_A0620_v1.md#one-denominator-for-all-powers).
The test gives the comparison at this jump.
Applying it at each jump treated by (1) gives (4) by [the summation and passage to subgroups in C622](Yin_C_A0622_v1.md#elimination-at-the-exceptional-orbits).
Indeed the only order condition needed in passing from \(J_0/H_0\) to its ordered subgroups is inherited here.
The other jump alternatives and the passages to equivariant quotients of \(K\), integral matrices and finite extensions are unchanged.
The version imposing the condition directly on the individual \(J_v/H\) uses the groups required in the countable proof, without asserting inheritance for a changed choice of simple classes.

### An example with an infinite decreasing chain in every order

We construct a finitely generated example to distinguish (1) from the order condition in [C622, (3)](Yin_C_A0622_v1.md#statement).
Put \(D_*=\mathbb Z[1/2]\) and take the ordered index set
\[
                  I=\{-\infty\}\cup\mathbb Z\cup\{+\infty\}.
\]
Write \(-,+\) for the two endpoints in subscripts.
Let \(U\) consist of upper unitriangular matrices on \(I\) with finitely many nonzero entries above the diagonal, with entries there in \(D_*\) in row \(-\) and in \(\mathbb Z\) elsewhere.
Products and inverses obey these restrictions by calculation on each finite set of indices.
Write \(u_{ij}(a)=1+aE_{ij}\), where \(E_{ij}\) is a matrix unit.
The subgroup
\[
                         Z=\{z_a=u_{-,+}(a):a\in D_*\}
\]
is central in \(U\).
Let \(t\) act by increasing every integer index by one and doubling the entries above the diagonal of row \(-\).
The first operation permutes indices, and the second is conjugation by the diagonal with entry two at \(-\) and one elsewhere.
Set \(B=U\rtimes\langle t\rangle\).

The group \(B\) is generated by \(t,u_{0,1}(1),u_{-,0}(1),u_{0,+}(1)\).
Indeed shifts and
\[
       [u_{ij}(a),u_{jk}(b)]=u_{ik}(ab)\qquad(i<j<k),
       \qquad [x,y]=xyx^{-1}y^{-1},
\]
give the integral transvections on the integer indices and in the last column at integer rows.
Shifting the first-row generator gives \(u_{-,j}(2^j)\) for every \(j\in\mathbb Z\).
Commuting with \(u_{j,i}(1)\) for arbitrarily negative \(j<i\) gives all dyadic entries at \(i\), including \(i=+\).
These transvections generate by clearing the superdiagonals in order inside each finite index set.

Here is a bi-order on \(B\).
Use the exponent of \(t\) first.
Inside \(U\) use the matrix on integer indices first, comparing entries on successive superdiagonals of increasing distance \(j-i\), and at the least differing \(i\) on each.
This is a bi-order since the correction on a superdiagonal in a product uses only earlier superdiagonals.
In the kernel of this projection compare next the first row at integer columns in increasing order of the indices, then the last column at integer rows in decreasing order, and finally the entry in \(Z\).
These comparisons make sense by finite support.
Modulo \(Z\) the two vectors in this kernel add.
Conjugation by an internal matrix \(M\) sends the row to its product on the right by \(M^{-1}\) and the column to its product on the left by \(M\).
It preserves the least nonzero position and value of the row and the greatest nonzero position and value of the column.
Conjugations within the kernel preserve both vectors, and \(Z\) is central there.
The shift and positive scaling preserve all comparisons.
Thus the successive orders are invariant under conjugation by the ambient group, proving bi-invariance.

Every finitely generated subgroup of \(U\) has only finitely many convex subgroups for this order.
It uses only a fixed finite set of indices.
There are finitely many possible first nonzero positions, and positive elements with the same first position bound one another by positive powers, since the entries at that position add under powers.
Thus a convex subgroup is determined by the positions occurring among its positive elements.
For the top jump of \(B\) the quotient is cyclic.
Every other jump lies in \(U\).
For a convex \(H_0\subseteq U\), each finitely generated subgroup of \(J_0/H_0\) lifts to a finitely generated subgroup of \(J_0\) by choosing lifts of generators.
Such a subgroup has only finitely many convex subgroups if \(J_0\subseteq U\).
In this case the ordered quotient also has only finitely many, by taking preimages.

To see that \(J_0\subseteq U\) for these jumps, the jump of any element of \(U\setminus Z\) is determined by its first position.
Indeed distinct first positions give strictly different convex closures by comparison of powers, and every element in the same position generates the same convex subgroup.
Conjugation by \(U\) preserves the first position and its entry.
For the internal block this follows from multiplication on the first nonzero superdiagonal, and for the remaining positions from the row and column formulas above.
Any nonzero power of \(t\) moves an integer index in that position and hence changes the jump.
At \(Z\) it acts by a nontrivial power of two.
This verifies the alternative (1) at every jump below the top one.

Now put \(C=\{z_a:a\in\mathbb Z\}\), \(K=\mathbb Z^{(B/C)}\) with the left permutation action, and \(G=K\rtimes B\).
The basis element \(e_C\) together with the generators of \(B\) generates \(G\).
Hence (4) applies.

We verify that the obstruction at \(Z\) to the stronger order condition cannot be removed by changing the bi-order on \(B\).
In any bi-order, if \(c=[x,y]\ne e\) commutes with \(x,y\), then \(|c|^m<|x|\) for every positive integer \(m\), where \(|g|=\max(g,g^{-1})\).
Indeed the conjugates \(y^n x y^{-n}=c^{-n}x\) have the sign of \(x\) for all integers \(n\), giving the assertion for either sign.

Every \(x\in U\setminus Z\) dominates \(Z\) in the sense that \(|x|>|z|\) for all \(z\in Z\).
For \(x=1+X\) supported off the diagonal only in the last column, commute with \(u_{-,j}(1)\) at a nonzero integer row \(j\) in that column.
This gives a nontrivial central commutator.
Its powers bound all of \(Z\), since the order on the dyadics is determined by the sign of one.
Otherwise choose an integer column \(j\) of \(X\) which is nonzero and \(m\ge1\) maximal with \(X^m E_{j,+}\ne0\).
Set \(Y=X^{m-1} E_{j,+}\).
Then \(1+Y\in U\), \(YX=0\) and
\[
                       [x,1+Y]=1+XY\ne1 .
\]
This commutes with \(x,1+Y\) since \(X^2Y=0\) and \(Y^2=0\).
It is supported off the diagonal only in the last column, so the preceding case or membership in \(Z\) proves the assertion.
For \(x\in B\setminus U\) with exponent \(k\ne0\), the conjugates \(z_n x z_{-n}=z_{(1-2^k)n}x\) have the sign of \(x\) for all integers \(n\), giving the same domination.
Consequently \(Z\) is convex in every bi-order and \(1<Z\) is a jump with \(J_0=U\).

In \(U/Z\) the commutator of \(u_{0,n}(1)\) and \(u_{n,n+1}(1)\) is \(u_{0,n+1}(1)\) for every \(n\ge1\), writing these elements also for their images.
It is nontrivial and commutes with both.
The convex subgroups generated by the successive \(u_{0,n}(1)\) therefore decrease strictly in every order.
Even the stabilizer in the countable formulation can be the entire \(U/Z\).
Use the lattice generated by \(z_1\) and choose \(u=z_1\) or \(z_{-1}\) positive.
The quotient by the right ideal generated by \(1-2u\) in the skew Laurent ring over \(\mathbb C(K)\) is one-dimensional over the coefficient field and hence simple over the skew Laurent ring.
Indeed all powers of \(u\) reduce to scalars on the cyclic generator, which is nonzero since the difference between largest and smallest degree adds on products.
The polynomial has ordered initial term one, and its logarithmic weight is \(\log 2\) by restriction to the infinite cyclic group generated by \(u\), as in [C569](Yin_C_A0569_v1.md#the-value-of-a-nonunit-modulo-the-central-element).
Indeed the logarithm of \(|1-2e^{i\theta}|\) has mean \(\log 2\) by expanding the logarithm of \(1-e^{-i\theta}/2\) and taking real parts.
The rational direction can be chosen to send \(u\) to one, with kernel \(K\) on the preimage of \(Z\).
Thus the initial cyclic localization in C572 is the same Laurent ring, and all lifts in the copy of \(U\) fix the polynomial.
They preserve the class and its orbit count in [C572, (5)](Yin_C_A0572_v1.md#multiplicities-measured-at-a-fixed-cyclic-subgroup), so \(J_v/H=U/Z\).

Finally the dyadics have no nonzero homomorphism to \(\mathbb Z\), by divisibility by all powers of two.
The period of \(e_C\) under \(z_{2^{-i}}\) is \(2^i\).
As in [the example of C572](Yin_C_A0572_v1.md#summation-and-the-example), a common multiple \(m=2^j d\) of the finite periods on any equivariant quotient, with \(d\) odd, would make \(z_{d/2}\) fix the image of \(e_C\) by taking \(i=j+1\).
Since \(z_1\) already fixes it, \(z_{1/2}\) would also fix it.
This quotient cannot separate \(e_C\) and \(e_{z_{1/2}C}\).
Thus the example distinguishes the order and action hypotheses for this extension.

## Current assessment

[Selected decision](#decision-reviewed-local-convex-chains)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-14T15:28 |
| status | open |
| reason | The new argument checks the unit condition explicitly at each descent. The complete proof including the application and example awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Matrix inequality (3) under the two support hypotheses and the determinant comparison (4) under the local order alternative. |
| argument | [Argument](#argument) | Whole argument including normality, preservation of whole coset intersections, finite generation along the descent, the application and the example in every order. |
| dependency | [C517](Yin_C_A0517_v1.md#statement) | Dieudonné determinant and elimination conventions. |
| dependency | [C525](Yin_C_A0525_v1.md#finitely-many-jumps) | Convex closures by powers and the ordered real quotient of each jump. |
| dependency | [C567](Yin_C_A0567_v1.md#series-ranks-and-positive-letters) | Crossed ordered series over division rings and inverses of positive perturbations of the identity. |
| dependency | [C572](Yin_C_A0572_v1.md#argument) | Coefficient weights, stabilizers and inequality (9) over the localized ring, applied to the test for (4). |
| dependency | [C620](Yin_C_A0620_v1.md#one-denominator-for-all-powers) | Finite determinant inequalities used for the powers in the comparison of the two systems, through C622. |
| dependency | [C621](Yin_C_A0621_v2.md#statement) | Descent assertion (3) for individual terms of a finite polynomial in real degrees with (U) on the inner ring and the chosen lifts. |
| dependency | [C622](Yin_C_A0622_v1.md#statement) | Finiteness of jump projections below a bound, stabilization of nested coset intersections and the [sufficient matrix test](Yin_C_A0622_v1.md#the-matrices-for-arbitrary-right-actions) for the full comparison. |
| support | [C569](Yin_C_A0569_v1.md#the-value-of-a-nonunit-modulo-the-central-element) | One-variable logarithm of the linear factor, evaluated again in the example. |
| support | [C623 v1](Yin_C_A0623_v1.md#argument) | Earlier version using the wider descent assertion, replaced by the argument with (U). |

### Decision reviewed-local-convex-chains

| Field | Value |
| --- | --- |
| date | 2026-12-14T15:39 |
| status | proved |
| reason | The inner unit check permits the corrected descent at every step. Finiteness of the recorded parts keeps all the necessary lifts inside a fixed finitely generated subgroup. Its convex chain cannot continue decreasing. The stated example separates the two order conditions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Matrix inequality (3) under the two support hypotheses and the determinant comparison (4) under the local order alternative. |
| argument | [Argument](#argument) | Whole argument including normality, preservation of whole coset intersections, finite generation along the descent, the application and the example in every order. |
| dependency | [C517](Yin_C_A0517_v1.md#statement) | Dieudonné determinant and elimination conventions. |
| dependency | [C525](Yin_C_A0525_v1.md#finitely-many-jumps) | Convex closures by powers and the ordered real quotient of each jump. |
| dependency | [C567](Yin_C_A0567_v1.md#series-ranks-and-positive-letters) | Crossed ordered series over division rings and inverses of positive perturbations of the identity. |
| dependency | [C572](Yin_C_A0572_v1.md#argument) | Coefficient weights, stabilizers and inequality (9) over the localized ring, applied to the test for (4). |
| dependency | [C620](Yin_C_A0620_v1.md#one-denominator-for-all-powers) | Finite determinant inequalities used for the powers in the comparison of the two systems, through C622. |
| dependency | [C621](Yin_C_A0621_v2.md#statement) | Descent assertion (3) for individual terms of a finite polynomial in real degrees with (U) on the inner ring and the chosen lifts. |
| dependency | [C622](Yin_C_A0622_v1.md#statement) | Finiteness of jump projections below a bound, stabilization of nested coset intersections and the [sufficient matrix test](Yin_C_A0622_v1.md#the-matrices-for-arbitrary-right-actions) for the full comparison. |
| support | [C569](Yin_C_A0569_v1.md#the-value-of-a-nonunit-modulo-the-central-element) | One-variable logarithm of the linear factor, evaluated again in the example. |
| support | [C623 v1](Yin_C_A0623_v1.md#argument) | Earlier version using the wider descent assertion, replaced by the argument with (U). |
| review | [Independent finding R573](../audits/reviews/Yin_R_A0573_v1.md#finding) | Complete v2 proof including (3), (4), the prescribed order, the forced jump and the infinite decreasing chains in every order in the example. |

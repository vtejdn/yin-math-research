---
author: Yin
---

# Repeated first differences above an abelian normal subgroup

On 29 December 2026 UTC I continued [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) for Yin.
The [two simple differences](Yin_C_A2362_v1.md#statement) give a cocycle, which is lost on taking higher powers.
For an infinite cyclic quotient the two sequences of powers on a cyclic module are polynomials in the exponent.
Their comparison gives an ideal in the group ring of the normal subgroup.
The proof treats both finite rational rank and the unrestricted shift on independent generators.

## Statement

Let \(G\) be a discrete group with regular probability trace \(\tau\) and affiliated algebra \(U_G\).
As in [C2362](Yin_C_A2362_v1.md#statement) let \(\mathcal A_{\Lambda,d}\) be the space of finite sums of
\[
           \lambda x\prod_{i=1}^k(1-v_i)^{-1},
     \qquad x\in G,\quad \lambda\in\Lambda,\quad 0\le k\le d ,
\]
where \(\Lambda\) is any additive subgroup of \(\mathbb C\), and the \(v_i\) commute within the term and have infinite order.
Allow repetitions.
Write \(\Lambda[G]=\mathcal A_{\Lambda,0}\) and \(\mathcal A=\bigcup_d\mathcal A_{\mathbb C,d}\).

For infinite-order \(s,t\in G\), positive integers \(p,q\) and \(X,Y\in\mathcal A_{\Lambda,d}\), put
\[
             Z=(1-s)^{-p}X,\qquad Z'=(1-t)^{-q}Y,\qquad T=Z-Z' .
\]
Suppose some nonzero powers of \(s,t\) commute or some nonzero powers generate a group with torsion-free abelian normal subgroup and cyclic quotient.
Then
\[
    \boxed{\quad \liminf_{u\to\infty}u\,\tau\mathbf1_{(u,\infty)}(|T|)=0
                   \quad\Longrightarrow\quad T\in\Lambda[G] .\quad}     \tag{1}
\]
If no nonzero powers commute, under this tail condition we also have
\[
              Z\in\mathcal A_{\Lambda,d+p},\qquad
              Z'\in\mathcal A_{\Lambda,d+q}.                           \tag{2}
\]
In each term representing \(Z\), the right denominator directions can be taken from powers of the input directions of \(X\) and conjugates of powers of \(s\), with nonzero exponents.
The corresponding assertion holds for \(Z'\).
In either case \(T=0\) persists under finitely many true word equalities on the labels, assuming the original infinite orders and commutations in each term persist.
The group hypothesis is only needed at the starting point.
One can also subtract any additional term in \(\mathcal A_{\Lambda,d}\) in (1) and in this assertion about equality, by absorption into \(X\).

This covers arbitrary pairs in the restricted wreath product \(\mathbb Z\wr\mathbb Z\) and in \(\mathbb Z[1/m]\rtimes\mathbb Z\) with the generator acting by multiplication by \(m\ge2\).
The ambient group, the numerators and the right directions need not lie in these classes.
The result gives no general case for arbitrary repeated first differences in amenable groups.

### A criterion on an ideal

The following two facts are also part of the statement.

1. For a single infinite-order \(s\),
   \[
        W\in\mathcal A,\qquad (1-s)^p W\in\mathcal A_{\Lambda,d}
                 \quad\Longrightarrow\quad W\in\mathcal A_{\Lambda,d+p} .       \tag{3}
   \]
   The control of directions is as in (2).
2. Let \(N\) be torsion-free abelian, normalized by \(s\) with \(s^j\notin N\) for \(j\ne0\).
   Put \(R=\mathbb C N\) and, for \(C\le N\), set
   \[
                   R_C=R[(1-c)^{-1}:1\ne c\in C] .
   \]
   All these rings are inside \(U_N\) and the fraction field of \(R\).
   Indeed each nonzero polynomial is supported on a finitely generated free abelian subgroup, where its zero set on the torus has measure zero by successive one-variable evaluation.
   Let \(\mathcal E\subset U_G\) be a complex vector space containing \(\mathbb C G\), stable under left group translations and satisfying
   \[
                        \mathcal E\cap\mathcal A=\mathbb C G .
   \]
   Suppose \(W\in U_G\), \((1-s)^pW\in\mathcal A\), and let
   \[
                  I=\{D\in R:D W\in\mathcal A+\mathcal E\}.
   \]
   This is an ideal.
   Assume \(I\) is nonzero and that for every subgroup \(C\le N\)
   \[
             z\in\operatorname{Frac}(R),\quad zI\subset R_C
                       \quad\Longrightarrow\quad z\in R_C .           \tag{4}
   \]
   If each member of \(\mathcal E\) has the tail condition of (1), then \(W\in\mathcal A\).

## Argument

### Recovering the original coefficients

We recall the [double coset calculation of C2355](Yin_C_A2355_v1.md#coordinates-on-double-cosets) for any torsion-free abelian \(N\).
At the greatest positive transverse rank a sum of abelian fractions has separate tensors at positions \(N x B\), where \(B\) is finitely generated free abelian and \(N\cap x Bx^{-1}=\{1\}\).
At such a position use
\[
 \begin{split}
 C&=\{c\in N:c\text{ centralizes } x B'x^{-1}
                      \text{ for some finite-index } B'\le B\},\\
 Q_B&=\mathcal L(B)/\mathcal L_{<}(B).
 \end{split}
\]
Here \(\mathcal L(B)\) uses all monomials and inverted nonidentity differences on \(B\), and the lower space is the span of monomial multiples from smaller rank subgroups.
The tensor lies in \(R_C\otimes_{\mathbb C}Q_B\).
It comes from terms
\[
             \lambda\, n\prod_i(1-c_i)^{-1}\ x\prod_j(1-v_j)^{-1},
        \qquad n\in N,\quad v_j\in B,\quad c_i\in C .                  \tag{5}
\]
The left directions commute with \(x Bx^{-1}\), using a finite-index refinement as necessary.
Indeed the intersection procedure in [C2333](Yin_C_A2333_v1.md#removing-intersections-with-the-right-subgroup) absorbs a conjugate of a product of integer powers of the directions in one abelian group.
It cancels one factor by telescoping and retains the other right directions, up to powers.
The absorbed element commutes with the conjugated remaining directions because it comes from the same abelian group and the intervening endpoint changes come from that group.
Powers and conjugations here and below refer to group elements.

We use three features checked in C2355.

* In an equality, the tensors at maximal rank agree after common splitting by [C2332 (3)](Yin_C_A2332_v1.md#statement), applied to adjoints.
  A vanishing or divisibility conclusion after splitting passes back at the original position by recombining the right monomials.
  The subgroup \(C\) is unchanged and the lower rank span maps into the lower rank span.
* If a tensor is zero, one may replace its sum by terms at strictly smaller transverse ranks, using [C2333 (1)](Yin_C_A2333_v1.md#lattice-directions) with the left coefficients as vectors.
  Each such term keeps an integer multiple of an original coefficient and uses at most the original number of factors with right directions from powers of the original ones.
* Any given tensor can be lifted to a sum in \(\mathcal A\), by taking representatives, expanding the left coefficients in \(R_C\) and shrinking \(B\) so the required commutations hold.
  In using such a lift we compare the tensors after splitting, where the lift represents the split image of the specified tensor.
  Indeed splitting sends a lower rank function to lower rank functions on the separate cosets, by splitting its own subgroup over the intersection.

To prove (3) take \(p=1\) and \(N=\langle s\rangle\).
Set \(F=(1-s)W\).
At each position of greatest positive rank the tensor of \(F\) is divisible by \(1-s\) in \(R_C\otimes Q_B\).
In fact any higher ranks of \(W\) reduce away first by injectivity of \(1-s\) on the coefficient ring, and then one compares and recombines as above.

If \(C\ne\{1\}\), divide the whole position directly by using
\[
        (1-s)^{-1}=(1+s+\cdots+s^{m-1})(1-s^m)^{-1},\qquad s^m\in C,
                                     \quad m>0 ,
\]
shrinking \(B\) first.
Otherwise there are no left denominators.
Replace each left power \(s^j\) by \((s^j-1)+1\).
The first part divides by \(1-s\) with an integral Laurent polynomial quotient.
The remaining sum has zero tensor by divisibility and evaluation at \(s=1\), so reduces to smaller transverse ranks.
After subtraction of the quotients from \(W\) we can repeat.
At rank zero direct division is possible.
All steps retain the original additive coefficients and cost at most one extra factor per resulting term.
The surviving right factors use powers of the original directions.
Every left direction in (5), including an absorbed product, already lies in the cyclic group \(N\) and so is a nonzero power of \(s\).
Moving it to the right of the endpoint gives a conjugate of that power, still commuting with the remaining right list.
Repeated application to \((1-s)^j W\) for decreasing \(j\) preserves the allowed directions since a power of a conjugate of a power is still of that form.
This proves (3).

### Removing a right rank with an ideal

Prove the criterion of (4).
Choose a nonzero \(D_0\in I\).
For each \(D\in I\) choose
\[
                      D W=F_D+E_D,\qquad
                   F_D\in\mathcal A,\quad E_D\in\mathcal E .
\]
Then
\[
                    D F_{D_0}-D_0 F_D\in\mathbb C G                    \tag{6}
\]
by commutativity and the intersection assumption.
Take the largest transverse rank of \(F_{D_0}\).
When it is positive, let \(H\) be its tensor at a position \(N x B\) there.
For every \(D\in I\), (6) gives
\[
                 D H\in D_0(R_C\otimes Q_B) .
\]
As before, any higher ranks of \(F_D\) reduce first by injectivity of \(D_0\), and splitting and recombination may be done separately for each \(D\).
In a basis of the finite span of the right tensor factors, the coefficients of \(H/D_0\) therefore satisfy (4).
Thus \(H/D_0\in R_C\otimes Q_B\).

Lift the divided tensors at this rank to \(W_0\in\mathcal A\).
Replacing \(W\) by \(W-W_0\) and \(F_D\) by \(F_D-D W_0\) leaves the ideal unchanged and allows the rank of \(F_{D_0}\) to decrease.
Iterate through the positive transverse ranks, writing \(W_*\in\mathcal A\) for the sum of the lifts.
At rank zero, \(U=W-W_*\) satisfies
\[
        D_0 U=\sum_x f_x x+E,\qquad
        f_x\in R_N,\quad E\in\mathcal E ,
\]
where the sum is finite.
The \(f_x\) can still have denominators in \(N\).
Take the product \(B_0\in R\) of all their binomial denominators with multiplicities, or \(1\) if there are none.
It is nonzero and \(B_0 f_x\in R\) for every \(x\).
Thus \(D_1=B_0D_0\ne0\) satisfies
\[
            D_1 U\in\mathcal E,\qquad (1-s)^p U\in\mathcal A .
\]
Use that \(s\) normalizes \(N\) and set \(D_*=\prod_{k=0}^p s^k D_1 s^{-k}\ne0\) in \(R\).
For every \(k\) in this product, \(D_*s^k U\) is a left \(R\)-multiple of \(s^k D_1 U\), hence belongs to \(\mathcal E\).
Therefore \(D_*(1-s)^p U\) belongs both to \(\mathcal E\) and to \(\mathcal A\), hence belongs to \(\mathbb C G\).
So \((1-s)^p U\) is in \(\mathcal V_N=\sum_x U_N x\), using finite sums.
Every component on \(N x\) of an element of \(\mathcal A\cap\mathcal V_N\) belongs to \(\mathcal A\), by [the separate comparison in C2362](Yin_C_A2362_v1.md#following-the-first-exact-direction).
Indeed compare with the components as rank zero terms in (5), reduce positive ranks by separation and use uniqueness of coset components.
Since \(D_1\) is a unit in \(U_N\), [C2358 (4)](Yin_C_A2358_v1.md#statement) now applies.
It expresses \(U\) as a finite integer sum of left translates of these components, proving the criterion.

### Reduction to one shift

To prove (1), let \(\mathcal E\) consist of all finite sums of bounded left and right multiples of \(T\) and arbitrary bounded terms.
The common cutoff argument of [C2362 (3)](Yin_C_A2362_v1.md#argument) gives the tail condition throughout \(\mathcal E\), and
\[
                   \mathcal E\cap\mathcal A_{\Lambda,k}=\Lambda[G]
                            \quad\text{for all }\Lambda,k .           \tag{7}
\]
This uses [C2348 (4)](Yin_C_A2348_v1.md#statement) with no first product.
We have
\[
              (1-s)^p Z=X,\qquad (1-t)^q Z\in Y+\mathcal E .           \tag{8}
\]
Replacing \(s,t\) by nonzero powers just multiplies the corresponding numerators by integral Laurent polynomials and preserves the exact definitions of \(Z,Z'\).
If the powers commute, multiply \(T\) by both new denominators on the left.
The result lies in \(\mathcal A_{\Lambda,d}\cap\mathcal E\).
By (7) it is finite, and inverting the commuting differences puts \(T\) itself in \(\mathcal A_{\Lambda,p+q}\).
Apply (7) again.
When \(T=0\) the commutations and the vanishing after multiplication are certified by finitely many true word equalities by [C2333 (4)](Yin_C_A2333_v1.md#positive-word-tests).

Otherwise take the powers in the second group hypothesis.
The cyclic quotient must be infinite since a finite one gives commuting powers.
At least one direction, say \(s\), has nonzero image.
When interchanging the directions use \(Z'\) as the exact primitive and replace \(T\) by \(-T\).
For \(t\) of nonzero image pass again to signed nonzero powers so both images agree.
Use the same letters for the resulting pair and retain (8).
Let \(\varphi\) be conjugation by \(s\) on the abelian normal subgroup and define
\[
 a=\begin{cases}
       t &\text{if }t\text{ is in the normal subgroup},\\
       s t^{-1} &\text{if the two images agree},
    \end{cases}
       \qquad a_i=\varphi^i(a),\qquad N=\langle a_i:i\in\mathbb Z\rangle .
\]
This \(N\) is torsion-free abelian, normalized by \(s\), and no nonzero power of \(s\) lies in it.
Moreover \(N\) is noncyclic.
Otherwise \(s^2\) centralizes \(N\), so commutes with \(t\) in either case.

Work in the complex left group module \(U_G/(\mathcal A+\mathcal E)\) and denote the class of \(Z\) by \(v\).
Write \(I\) for its annihilator in \(R=\mathbb C N\), as in (4).
By (8) both \((1-s)^p v\) and \((1-t)^q v\) are zero.
In particular
\[
                    s^i v=P(i),\quad t^i v=Q(i) \qquad(i\in\mathbb Z) \tag{9}
\]
for vector polynomials of degrees less than \(p,q\).
For example \(P(i)=\sum_{k<p}\binom ik(s-1)^k v\), valid for negative \(i\) as well by truncating modulo the \(p\)-th power.

If \(t=a\), we have \((1-a_i)^q P(i)=0\).
For any \(p\) distinct integers in \(J\), multiply each equation by the other factors and interpolate \(P(0)=v\).
Thus
\[
                           \prod_{i\in J}(1-a_i)^q\in I .             \tag{10}
\]
In the equal-image case put \(b_i=s^i t^{-i}\).
Then \(b_0=1,\ b_{i+1}=a_i b_i\), and \(P(i)=b_i Q(i)\).
For any \(p+q\) distinct indices \(i\), the determinant with the following rows belongs to \(I\).
\[
      \big(1,i,\ldots,i^{p-1},\ -b_i,-i b_i,\ldots,-i^{q-1}b_i\big) .  \tag{11}
\]
Indeed the matrix kills the column of polynomial coefficients in (9), so its determinant kills each coefficient by the adjugate identity, in particular \(v\).

### The ideal for independent shifts

First suppose the \(a_i\) are independent, meaning there is no nonzero finite integral relation among them.
They form a free abelian basis of \(N\).
In (10) the ideal contains two nonzero polynomials on disjoint finite sets of variables.
This is also true in (11), using disjoint sets of positive indices and the basis \(b_i\) for \(i\ne0\).
Indeed the latter is a basis by the recurrence from \(b_0=1\), on each finite interval containing zero.
Expanding a determinant in (11) by the last \(q\) columns gives distinct monomials with nonzero coefficients by the two Vandermonde determinants.

Call the two resulting elements \(D_1,D_2\).
Multiplication by \(D_2\) is injective modulo \(D_1\) in \(R\).
This follows by tensoring the quotient on the first variables over \(\mathbb C\) with the Laurent ring on the remaining variables, on which multiplication by \(D_2\) is injective.
The same is true after any of the localizations to \(R_C\), by clearing denominators.
If \(zI\subset R_C\), reduce \(D_2(zD_1)=D_1(zD_2)\) modulo \(D_1\).
Thus \(zD_1\in D_1 R_C\), proving (4).

### The ideal when a relation holds

Now take a nonzero finitely supported integer relation
\[
                        \prod_l a_{i+l}^{e_l}=1 \qquad(i\in\mathbb Z).
\]
It holds at all shifts by \(\varphi\), and we take the coefficients relatively prime by torsion-freeness.
We claim that
\[
           \text{for each }c\in N,\quad (1-c)^{n(c)}\in I
                                  \text{ for some }n(c)>0 .            \tag{12}
\]
It suffices to check that every homomorphism of complex algebras from \(R/I\) into a field sends \(c\) to \(1\).
If no power vanishes, localization at \(1-c\) is nonzero and a maximal ideal gives such a field with image of \(c\) different from \(1\).

Write bars for the field images.
In (10) all but finitely many \(\bar a_i\) must equal one.
In (11) all finite maximal minors vanish.
Thus the row span over the field has dimension below \(p+q\), giving polynomials \(P_0,Q_0\) not both zero with \(P_0(i)=\bar b_i Q_0(i)\) for every integer \(i\).
Neither polynomial vanishes identically since the \(\bar b_i\) are units and the field has characteristic zero.
It follows that \(\bar a_i=H(i)\) except at finitely many indices, with
\[
                H(z)=\frac{P_0(z+1)Q_0(z)}{P_0(z)Q_0(z+1)} .
\]
Then \(\prod_l H(z+l)^{e_l}=1\) as a rational function, by evaluation at all but finitely many integers.
This forces \(H\) to be constant.
For a nonconstant rational function take the orders of its zeros and poles on an integer translation orbit in the algebraic closure containing a finite zero or pole.
This would give a nonzero Laurent polynomial whose product with \(\sum_l e_l X^{-l}\) vanishes.
The ratio of leading coefficients in \(H\) is one.
So in both cases \(\bar a_i=1\) outside a finite set.

In fact every \(\bar a_i=1\).
If the finitely generated abelian group of these images were nontrivial, it would have a nontrivial quotient of prime order.
In additive notation in this quotient the sequence of images is finitely supported, and its Laurent polynomial times \(\sum_l e_l X^{-l}\) vanishes.
The second factor is nonzero modulo every prime by primitivity, a contradiction.
This proves (12).

To check (4) take any \(c_0\ne1\) and \(z I\subset R_C\).
By (12) we have \((1-c_0)^k z\in R_C\) for some \(k\ge0\), so use the smallest such \(k\).
Suppose \(k>0\).
Then \(C\cap\langle c_0\rangle=\{1\}\), since otherwise \(1-c_0\) would be a unit in \(R_C\).
The nonzero class of \((1-c_0)^k z\) modulo \(1-c_0\) is killed by \((1-c)^{n(c)}\) for every \(c\in N\), since \(z(1-c)^{n(c)}\in R_C\).
As in [C2355](Yin_C_A2355_v1.md#the-obstruction-modulo-a-difference), the quotient ring is a localization of \(\mathbb C[N/\langle c_0\rangle]\) in which the inverted differences are nonzero divisors.
Indeed each nonidentity member of \(C\) has infinite order in the quotient.
Clearing a common denominator gives a nonzero finitely supported function there killed by all these powers.
On an infinite orbit of a translation, a finite difference of positive order is injective on finite support.
On a finite orbit a power of a difference has the kernel of that difference, by diagonalizing the permutation.
Hence this function is invariant under every translation.
But \(N/\langle c_0\rangle\) is infinite by noncyclicity and torsion-freeness.
This contradiction proves (4), including when \(N\) has rational rank one.

### Conclusion and positive tests

In both cases the nonzero ideal satisfies (4), so the criterion applied to (8) gives \(Z\in\mathcal A\).
Apply (3) using the exact first equation in (8) to recover \(Z\) with the original additive coefficients.
Now \((1-t)^q T\) lies in \(\mathcal E\) and in an abelian fraction space with these coefficients, so is in \(\Lambda[G]\) by (7).
Division by this one cyclic power puts \(T\) in \(\mathcal A_{\Lambda,q}\), and (7) proves (1).
In particular both original primitives are in \(\mathcal A\), irrespective of any interchange of the two directions.
Applying (3) to each original equation proves (2) with the indicated directions.

All calculations can take place inside the group generated by the labels, using the right coset decomposition of the regular representation.
For \(T=0\) keep a word expression for \(Z=Z'\) from (2) with the power and conjugation identities giving the infinite orders, and the required commutations.
The two original equations are abelian fraction relations, so the positive tests of C2333 suffice as in [C2362](Yin_C_A2362_v1.md#restoring-the-coefficients-and-transferring-equality).
The earlier commuting case used the same tests directly.
The examples follow by intersecting the subgroup of the pair with the indicated abelian kernel and projecting to the cyclic quotient.
The argument uses polynomial dependence only along the two specified generators and the shifts of a single element in the abelian normal subgroup.

### Revision

This version keeps the [original statement](Yin_C_A2371_v1.md#statement).
It accounts for products absorbed into the cyclic group in (3) and clears the remaining left denominators after reducing to transverse rank zero.

## Current assessment

[Selected decision](#decision-reviewed-normal-abelian)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T16:02 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Repeated first differences, integral recovery, ideal criterion, positive word tests and examples. |
| argument | [Argument](#argument) | Whole argument including the double coset calculation, divided tensors, shift comparison, two ideal tests and extraction of the original weights. |
| dependency | [C2362](Yin_C_A2362_v1.md#decision-reviewed-arbitrary-pair) | Common cutoff, coset components and positive word transfer. |
| dependency | [C2348](Yin_C_A2348_v1.md#decision-reviewed-successive-products) | Weak tail implication with no first product. |
| dependency | [C2355](Yin_C_A2355_v1.md#decision-reviewed-commuting-primitive) | Double cosets, normalization, recombination and localization at commuting directions. |
| dependency | [C2332](Yin_C_A2332_v1.md#decision-reviewed-abelian-separation) | Separation of the coefficient tensors and subgroup conventions. |
| dependency | [C2333](Yin_C_A2333_v1.md#decision-reviewed-retained-directions) | Intersection removal, integral rank reduction and word certificates. |
| dependency | [C2358](Yin_C_A2358_v1.md#decision-reviewed-cyclic-cosets) | Removing higher cyclic differences on finite coset sums after a multiplier in the normal subgroup. |
| support | [Prior statement](Yin_C_A2371_v1.md#statement) | Same statement with the two proof changes described in the revision. |

### Decision reviewed-normal-abelian

| Field | Value |
| --- | --- |
| date | 2026-12-29T16:06 |
| status | proved |
| reason | The two shift comparisons give a nonzero ideal satisfying (4). The revised argument clears every remaining left denominator before using the tail test and counts absorbed products as powers of the cyclic generator in (3). R2341 v2 confirms both repairs and the remaining reasoning. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Repeated first differences, integral recovery, ideal criterion, positive word tests and examples. |
| argument | [Argument](#argument) | Whole argument including the double coset calculation, divided tensors, shift comparison, two ideal tests and extraction of the original weights. |
| dependency | [C2362](Yin_C_A2362_v1.md#decision-reviewed-arbitrary-pair) | Common cutoff, coset components and positive word transfer. |
| dependency | [C2348](Yin_C_A2348_v1.md#decision-reviewed-successive-products) | Weak tail implication with no first product. |
| dependency | [C2355](Yin_C_A2355_v1.md#decision-reviewed-commuting-primitive) | Double cosets, normalization, recombination and localization at commuting directions. |
| dependency | [C2332](Yin_C_A2332_v1.md#decision-reviewed-abelian-separation) | Separation of the coefficient tensors and subgroup conventions. |
| dependency | [C2333](Yin_C_A2333_v1.md#decision-reviewed-retained-directions) | Intersection removal, integral rank reduction and word certificates. |
| dependency | [C2358](Yin_C_A2358_v1.md#decision-reviewed-cyclic-cosets) | Removing higher cyclic differences on finite coset sums after a multiplier in the normal subgroup. |
| support | [Prior statement](Yin_C_A2371_v1.md#statement) | Same statement with the two proof changes described in the revision. |
| review | [R2341v2](../audits/reviews/Yin_R_A2341_v2.md#finding) | Independent recheck of both repairs, all affected steps and the full proposal using unchanged coverage as recorded. |

---
author: Yin
---

# Ordered subquotients, finite index and local tests for the first determinant coefficient

The main researcher for Yin developed this argument on 14 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [S31](../strategies/Yin_S_A0031.md#finite-matrices-over-the-right-group).
In [C625](Yin_C_A0625_v1.md#passing-through-the-tower) all the ordered quotients in a fixed tower are tested on their finitely generated subgroups.
Here one can alternate forming convex extensions and passing to directed unions in either order.
For this we keep a bound on the supports before both restriction to a subgroup and passage to a quotient.
Finite index is also allowed.
The criterion gives a new case with unbounded common divisors in [C626 (1)](Yin_C_A0626_v1.md#statement).

## Statement

For a bi-ordered group \(B\), let \(P^*\) denote the monoid of finite products of letters from a finite set \(P\) of strictly positive elements of \(B\).
Suppose \(V\le B\), \(N\trianglelefteq V\) is convex in \(V\) and \(q:V\to\Gamma=V/N\) is the ordered quotient.
We allow supports contained in finite unions of
\[
                                q(P^* b\cap V),\qquad b\in B.         \tag{1}
\]
Neither \(V\) nor \(N\) need be convex in \(B\).

Let \(\mathcal C\) be the smallest class of bi-ordered groups containing the groups of [C623 v2 (1)](Yin_C_A0623_v2.md#statement) and closed under the following operations, with induced orders throughout.
The initial condition is that the convex subgroups of every finitely generated subgroup be well ordered by inclusion.

* Take ordered subgroups and quotients by convex normal subgroups.
* Take directed unions.
* Include \(B\) when a convex normal subgroup \(W\) and \(B/W\) are in the class.
* Include \(B\) when it has a subgroup of finite index in the class.

These conditions refer to the specific orders.
In addition to the initial examples, \(\mathcal C\) contains every bi-order on every metabelian group.
More generally it contains every bi-order on a group with a nilpotent normal subgroup such that the quotient has a finite subnormal series with abelian factors of finite rational rank.
One can also impose the latter condition separately in every finitely generated subgroup, allowing different normal subgroups.

For \(B\in\mathcal C\) the following implication holds for all \(V,N\) above.
Take a unital subring \(S\) of a division ring \(F\) and crossed ordered series on \(\Gamma\), with automorphisms preserving \(S\) and multiplication factors in \(S^\times\).
Let \(v:F^\times\to\mathbb R\) be an invariant homomorphism in additive notation.
Use the Dieudonné determinant and suppose
\[
      v(\operatorname{Det}_F D)\ge0
           \quad(D\text{ square over }S\text{ and full over }F).
\]
Then for every full square matrix \(D\) over \(S((\Gamma))\) with entry supports as in (1),
\[
                       \widehat v(\operatorname{Det}D)\ge0.           \tag{2}
\]
Here fullness means invertibility over \(F((\Gamma))\) and the hat means taking \(v\) of the first coefficient.
There is no support condition on the inverse.

### Consequence for group rings

Let \(K\) be torsion-free abelian and
\[
                       1\to K\to G\xrightarrow{\pi}B\to1
\]
a group extension with \(B\) bi-ordered.
If \(B\in\mathcal C\), then for every action and twisting in this extension,
\[
   \ell_G(A)\ge\ell_K(c(A)),\qquad
   \mathcal P_G(T)\ge\ell_K(c(A))
             \ge\sum_{p\ \mathrm{prime}}(r-r_p(T))\log p\ge0.         \tag{3}
\]
Use the conventions of [C568](Yin_C_A0568_v1.md#statement), including left convolution, regular trace summed on matrix diagonals, the ordinary logarithmic determinant \(\ell\), the omitted-zero logarithm \(\mathcal P\) and the first coefficient \(c(A)\) of the ordered determinant.
The first inequality uses any full square \(A\) over the finite crossed sums \(\mathbb C(K)*B\).
The second chain uses any integral rectangular group-ring matrix \(T\) of positive rank \(r\), any full submatrix \(A\) of size \(r\) and the [residue ranks of C567](Yin_C_A0567_v1.md#statement).
Nonnegativity includes rank zero and holds on every finite extension of \(G\).

More generally allow the following alternative at any convex jump \(N_0<H_0\) of \(B\) in [C626](Yin_C_A0626_v1.md#statement), with \(J_0\) as there.
Choose convex subgroups \(L\le W\) of \(B\) such that
\[
                L\le H_0,\qquad J_0\le W,\qquad
                       L\trianglelefteq W,\qquad W/L\in\mathcal C.  \tag{4}
\]
In each countable comparison one may replace \(J_0\) here by \(\pi(J_{[P]})\) for the actual class \(P\) of [C624 (4)](Yin_C_A0624_v1.md#a-weight-and-a-finite-list-independent-of-the-direction).
All the other alternatives, the provisions on restrictions to finitely generated subgroups and equivariant quotients of \(K\), and (3) remain valid.
This leaves the question for arbitrary bi-orders and actions open.

## Argument

### Restricting positive words

We first check a fact about the bound on supports.
For \(W\le B\) either convex or of finite index, the set
\[
                              P^* b\cap W                            \tag{5}
\]
is contained in a finite union of \(Q^* w\) with \(Q\) finite and strictly positive in \(W\) and \(w\in W\).

Use paths from \(bW\) to \(W\) in the left coset set \(B/W\), applying the letters on the left.
If \(W\) has finite index only finitely many vertices occur.
If \(W\) is convex, the left cosets are ordered intervals and each positive letter moves a coset weakly forward.
There are only finitely many words of strict transitions after omitting the letters fixing the current coset.
Indeed two such words cannot be in proper subsequence relation since an extra strict step precludes equality at the end.
Apply the [finite alphabet argument of C622](Yin_C_A0622_v1.md#paths-between-two-classes).
Thus also in this case only finitely many vertices occur.

Keep the resulting finite graph of possible edges.
For a vertex \(C\) choose a representative \(s_C\), with \(s_W=1\).
Give the edge \(C\xrightarrow{a}C'\) the label \(s_{C'}^{-1}a s_C\in W\).
Multiply labels in order of action, with later labels on the left.
The label of every nonempty closed walk is strictly positive by cancellation and conjugation.
The product along an accepted path times \(s_{bW}^{-1}b\) on the right is the desired element.

Here is the finite graph argument when individual labels need not be positive.
For any two vertices consider the sets of labels of paths with intermediate vertices in a prescribed subset.
These sets have the bound by finite unions of \(Q^* w\).
Maintain also that each \(w\) used is realized by a path of the indicated kind with those endpoints.
For no intermediate vertices use the finitely many edges and any empty path.
Unions preserve the assertion, and products for composable paths preserve it by moving the fixed group elements past the finite alphabets by conjugation.
For a collection of paths from a vertex back to itself, the realized \(w\)'s are all nonnegative.
All concatenations are therefore bounded by one monoid on the union of the alphabets and the strictly positive \(w\)'s.
Use the identity as the new translate, realized by the empty path.
On adding an intermediate vertex, paths either avoid it internally or consist of an initial path to it, a concatenation of returns there and a final path from it, each piece using only the preceding intermediate vertices.
This proves the assertion by induction, including when an endpoint is the added vertex.
Inserting the fixed right factor proves (5).

### The initial groups and ordered subquotients

Consider the class of \(B\) for which (2) holds with all the stated quantifiers.
As in [C621 v2](Yin_C_A0621_v2.md#series-operations), the hypothesis on \(S\) gives \(v(S^\times)=0\), so the first coefficient defines a homomorphism, invariant under changing lifts by such units.
For \(B\) satisfying the initial local order condition, \(\Gamma\) satisfies it too.
Each finitely generated subgroup of \(\Gamma\) is the image of a finitely generated subgroup of \(V\), and preimages of convex subgroups are convex there.

Take the convex hull \(\bar N\) of \(N\) in \(B\).
It consists of elements between two members of \(N\), by bi-invariance.
Hence \(V\cap\bar N=N\), and \(V\) normalizes \(\bar N\).
The commuting actions of \(B\) on the left and \(\Gamma\) on the right on \(B/\bar N\) satisfy the order conditions of [C622 (1)](Yin_C_A0622_v1.md#statement).
Indeed right multiplication by a lift of \(\gamma\) preserves the order of the intervals and is independent of the lift.
Each orbit map on the right is strictly increasing by \(V\cap\bar N=N\) and the induced order.
Each set (1) is contained in the right degrees reached from \(b\bar N\) with endpoint in the orbit of \(\bar N\) using \(P\).
The support conclusions of C622 give both hypotheses of [C623 v2 (3)](Yin_C_A0623_v2.md#statement).
This proves (2) in the initial case.

The property (2) for all these data passes to ordered subgroups since one may use the same letters and translates in the larger ambient group.
It passes to a convex normal quotient by pulling \(V,N\) back to their preimages.
Indeed choose positive lifts of the finitely many positive letters and any lifts of the translates.
A word projecting into \(V\) lies in its preimage and gives precisely its required degree modulo the preimage of \(N\).

The property also passes to directed unions.
A fixed matrix bound (1) uses finitely many letters and translates, so take one stage containing them, intersect \(V,N\) with it and use the resulting ordered subgroup of \(\Gamma\).
The matrix remains full over the smaller series division ring by Gaussian elimination, and the same pivots give the same value.
This argument works also when a condition is imposed on every finitely generated subgroup.

### A convex extension

Suppose \(W\) is convex normal in \(B\) and both \(W\) and \(B/W\) have property (2).
Put \(V_1=V\cap W\).
The convex subgroups \(V_1,N\) of \(V\) are comparable.
If \(V_1\le N\), project into \(B/W\) and use the subquotient
\[
                        (V/V_1)/(N/V_1)=\Gamma .
\]
This respects orders, and the bound (1) projects into a bound of the same form by dropping letters that become the identity.
This case follows from the property of \(B/W\).

Now assume \(N<V_1\).
Let \(Y=V_1/N\), a convex normal subgroup of \(\Gamma\).
Group the series by \(\Gamma/Y\), using coefficient division ring \(\mathcal E_Y=F((Y))\) and monomial lifts in the original series with unit coefficients.
As in [C625](Yin_C_A0625_v1.md#passing-through-the-tower), this works for the entire division ring by convexity, and the two successive first coefficients give the original value.
Let \(S_Y\) consist of series in \(S((Y))\) satisfying (1) for the ambient group \(W\) and \(V_1,N\).
These form a unital subring.
Indeed products of the sets of possible lifts in \(V_1\) preserve the bound by conjugation of the finite positive alphabets.
Conjugation by each lift from \(\Gamma\) preserves the subring because representatives from \(V\) normalize \(W,V_1,N\) and preserve the order of \(W\).
All factors in the new multiplication rule are units there since monomials with unit coefficients and degrees in \(Y\) are such units.
The first coefficient value on \(\mathcal E_Y\) is invariant under these conjugations and satisfies the matrix hypothesis on \(S_Y\) by (2) for \(W\).

The regrouped coefficients of the matrix belong to \(S_Y\).
In fact selecting one outer degree and removing its representative amounts on the lifted supports to restriction to that coset and translation by a fixed element of \(V\).
After this translation one intersects the translated positive word bound with \(V_1\), since \(N\le V_1\).
Intersect first with \(W\) by (5), then with \(V_1\), and take the image modulo \(N\).
This gives exactly the required containment.
The outer supports have the bound (1) in \(B/W\) for the subgroup \(V/V_1=\Gamma/Y\) by projection.
Apply (2) for \(B/W\) with coefficient subring \(S_Y\).
This proves (2) for the extension.

### Finite index

Suppose \(W\le B\) has finite index and satisfies the property.
Let \(V_1=V\cap W,\ Y=q(V_1)\), so \(m=[\Gamma:Y]\) is finite.
Normality and convexity of \(Y\) are not assumed here.
Use representatives \(g_i\) for the left cosets \(g_iY\) in \(\Gamma\) and monomial lifts \(u_i\) with unit coefficients.
The whole series division ring is a right vector space over \(\mathcal E_Y\) with basis \(u_1,\ldots,u_m\).
Indeed the decomposition just separates the supports by cosets, and finite unions of well-ordered subsets remain well ordered.
Write \(\mathcal L(x)\) for the matrix of left multiplication by \(x\) on this space and apply the same substitution to matrices.

The restricted matrix \(\mathcal L(D)\) is full.
Each entry corresponding to an input coset \(j\) and output coset \(i\) of the scalar \(x\) is the part of \(u_i^{-1}x u_j\) on \(Y\), hence is over \(S((Y))\).
Its support has a bound (1) in \(W\) for \(V_1,N\cap V_1\).
To prove this choose lifts of the \(g_i\) in \(V\).
Translate the original sets of words accordingly on both sides, moving any left translate to the right by conjugation of the alphabet.
Keep degrees projecting into \(Y\).
Each such lifted element lies in \(V_1 N\) and can be put in \(V_1\) by multiplying on the right by an element of a fixed finite subset of \(N\).
Indeed use inverses of representatives for \((V_1\cap N)\backslash N\).
The multiplication does not change its projected degree.
For each adjustment, use (5) with \(W\), then intersect with \(V_1\) and project.
This proves the bound, using the ordered identification \(V_1/(V_1\cap N)=Y\).

Write \(\nu\) for the first coefficient value for \(\Gamma\), and \(\nu_Y\) for \(Y\).
Then
\[
                  \nu_Y(\operatorname{Det}\mathcal L(D))
                                      =m\,\nu(\operatorname{Det} D). \tag{6}
\]
It suffices by elimination to check a scalar.
Indeed block elementary shears have determinant value zero and block permutations contribute at most a sign, also of value zero.
A single monomial gives a permutation times a diagonal matrix with each diagonal value equal to that of its coefficient by invariance.
Any other nonzero scalar can be factored as its first monomial times \(1+x\) with \(x\) supported strictly above the identity.
For the matrix \(Z=\mathcal L(x)\) every term of degree \(h\) in \(Z_{ij}\) satisfies
\[
                                 g_i h g_j^{-1}>1.                  \tag{7}
\]
In particular each diagonal correction has only strictly positive degrees.
On eliminating in \(I+Z\), a diagonal pivot \(1+z\) has inverse \(1+z'\) with strictly positive correction by [C621 v2](Yin_C_A0621_v2.md#series-operations).
A product of an \(i,k\) correction, this inverse at \(k\) and a \(k,j\) correction still satisfies (7), by cancellation of the intermediate representatives and bi-invariance.
Thus (7) persists through the Schur complements and all pivots have first coefficient one.
This proves (6).
Applying (2) over \(W\) to \(\mathcal L(D)\) now gives the desired sign.
We have proved the closure assertions for (2), and hence (2) throughout \(\mathcal C\).

### Nilpotent normal subgroups

Suppose \(U\) is bi-ordered with a nilpotent normal subgroup \(A\) of class at most \(c\).
Suppose
\[
                 A=U_0\trianglelefteq U_1\trianglelefteq\cdots
                      \trianglelefteq U_l=U
\]
with each \(U_i/U_{i-1}\) abelian of finite rational rank.
We prove that \(U\) admits a finite tower of convex subgroups, each normal in the next, whose factors satisfy the initial local order condition.

First \(A\) normalizes every convex subgroup of \(U\).
For \(a\in A\) put \(\delta(g)=aga^{-1}g^{-1}\).
The iterates of \(\delta\) on \(g\) reach the identity since \(\delta(g)\in A\) and \(\langle a,\delta(g)\rangle\) is nilpotent.
For any nonidentity \(g\) let its jump be the pair formed by the union of the convex subgroups omitting \(g\) and the smallest convex subgroup containing it, as in [C525](Yin_C_A0525_v1.md#finitely-many-jumps).
By induction on the number of iterates, conjugation by \(a\) preserves this jump and acts identically on its real quotient.
Indeed it does so when \(g\) is fixed, because an increasing automorphism of a subgroup of the reals fixing a nonzero element is the identity by comparison of integer multiples.
Otherwise the assertion holds for \(\delta(g)\) by induction.
If \(g\) belongs to the upper subgroup of the jump of \(\delta(g)\), the identity action on that quotient forces \(\delta(g)\) into the lower subgroup, a contradiction.
Thus the jump of \(\delta(g)\) is strictly lower than that of \(g\).
Now \(aga^{-1}=\delta(g)g\) has the same jump as \(g\) with the same nonzero image, proving the induction.
This proves normalization by \(a\) and its inverse.

For a convex subgroup \(C\) of \(U\), let \(r(C)\) be the sum over \(1\le i\le l\) of the rational ranks of the images of \(C\cap U_i\) in \(U_i/U_{i-1}\).
It is a bounded nondecreasing integer on the chain of convex subgroups.
If \(C\le D\) have the same rank then
\[
                   C\trianglelefteq D,\qquad
                   D/C\text{ is nilpotent of class at most }c.       \tag{8}
\]
To see this write \(D_i=D\cap U_i\).
The normalizer of \(C\) contains \(D_0\) by the preceding paragraph.
For \(g\in D_i\) some positive power belongs to \((C\cap U_i)D_{i-1}\), since the two images at level \(i\) have identical rational spans and a torsion difference can also be killed by a positive multiple.
Inductively that power normalizes \(C\), so \(g\) does too, since conjugation permutes the convex subgroups in order.
This proves normality.
In \(D/C\) every element has a positive power in the image of \(D_0\), by the same calculation applied successively to the resulting elements at the earlier levels.

We use the following elementary root argument.
Bi-ordered groups have unique roots since the maps \(x\mapsto x^n\) for \(n>0\) are strictly increasing by replacing factors one by one.
In any group with unique roots, the centralizer of \(x^n\) equals that of \(x\) by conjugation.
The quotient of a group with unique roots by its center again has unique roots.
Indeed \(x^n y^{-n}\) central implies \(y\) commutes with \(x^n\), hence with \(x\), so \((xy^{-1})^n\) is central and then \(xy^{-1}\) is central.
If every element has a positive power in a subgroup of nilpotency class at most \(c\), the entire group with unique roots has class at most \(c\).
For \(c=0\) this is torsion-freeness.
The center of the subgroup is central in the whole group by the centralizer assertion.
Pass to the quotient by the center of the whole group and use induction on \(c\), since the image of the subgroup now has class at most \(c-1\).
This gives (8) by taking the image of \(D_0\) as the subgroup.

Every finitely generated nilpotent group with a bi-order has just finitely many convex subgroups.
Its lower central series has finitely generated abelian factors.
Write \(D'\) for this nilpotent group and \(\gamma_1=D',\ \gamma_{i+1}=[D',\gamma_i]\).
The images of a generating list generate the first factor.
Modulo \(\gamma_{i+2}\), commutators of an element of \(D'\) with one in \(\gamma_i\) are central and hence multiply in each argument, and changing the second argument by \(\gamma_{i+1}\) has no effect.
Thus commuting the generators with representatives of the previous generating list gives a new finite list.
This proves the assertion on factors.
In the resulting finite series the same rational rank sum, now including every factor down to the identity, increases strictly at every strict inclusion of convex subgroups.
In fact equality would put all elements of the larger one in the smaller one by induction up the series using the power calculation and convexity.
This proves the finiteness and verifies the local order condition for the quotient in (8).

For each attained rank let \(I_r\) and \(J_r\) be the intersection and union of the convex subgroups of that rank.
The union has rank \(r\), since finitely many elements suffice to realize all the rational dimensions, and the subgroups form a chain.
If the intersection has smaller rank, it equals the union at the preceding attained rank, since all subgroups of smaller rank lie in every subgroup of rank \(r\).
In either case \(I_r\) is normal in \(J_r\).
Indeed every subgroup of the given rank is normal in \(J_r\) by (8).
Moreover \(J_r/I_r\) has nilpotency class at most \(c\), since it embeds in the product of the quotients by these same subgroups.
Equivalently each commutator of length \(c+1\) vanishes in every such quotient and hence modulo the intersection.
If \(I_r\) has rank \(r\) and there is a preceding rank, the inclusion from the preceding union to \(I_r\) is a jump by the definitions, hence normal with abelian quotient.
The first intersection is trivial and the last union is \(U\).
Together these subgroups give the promised finite tower, omitting repetitions.
The factors all satisfy the initial order hypothesis, so \(U\in\mathcal C\).

This applies to a finitely generated metabelian group with \(A\) its abelian derived subgroup and finitely generated abelian quotient.
The assertion for arbitrary metabelian groups follows by directed unions.

### Applying the matrix implication

Under (4) work with the fixed matrices \(D_m\) of [C624 (6)](Yin_C_A0624_v1.md#testing-one-power).
As in [C625 (4)](Yin_C_A0625_v1.md#fixing-the-comparisons), the identity and full support estimate are available before positivity, independently of any order or separation condition on the hull.
Here one can fix a single rational extension of the chosen primitive direction from the outset.
Use \(F=D_{\mathbb C}(H),\ H=\pi^{-1}H_0\), the localized subring \(S'\) and the normalized invariant weight of [C624](Yin_C_A0624_v1.md#a-weight-and-a-finite-list-independent-of-the-direction) as \(S,v\) in (2).
The needed coefficient matrix inequality is part of [the coefficient calculation in C624](Yin_C_A0624_v1.md#one-coefficient-stage).
Put \(U=\pi(J_{[P]})\le W\).
The acting group is \(U/H_0\), with multiplication factors coming from \(H\) and thus units of \(S'\).

Each entry of \(D_m\) has its support after expansion over \(B\) contained in finitely many \(P_1^* b\cap U\) by [C624 (7)](Yin_C_A0624_v1.md#supports-before-grouping-into-sites).
Apply (5) with \(W\) before intersecting with \(U\).
Projecting into \(W/L\) then gives the bound (1) with
\[
           V=U/L,\qquad N=H_0/L,\qquad V/N=U/H_0 .
\]
Indeed the projection of a positive letter is positive or trivial, and a nonzero coefficient at a degree of \(U/H_0\) contributes at least one full degree in its coset.
The subgroup \(N\) is convex normal in \(V\).
Thus (2) gives \(w_P+m(w_Q-w_P)\ge0\) in C624 (6) for all \(m\ge1\).
Consequently \(w_Q-w_P\ge0\), giving the desired jump comparison by [the signed sum in C624](Yin_C_A0624_v1.md#choosing-the-direction-after-the-power).

For the general alternative, on restriction to an ordered subgroup intersect \(L,W\) with that subgroup.
The new right stabilizer in the base lies in \(J_0\) by the [jump restriction in C568](Yin_C_A0568_v1.md#equivariant-quotients-of-the-kernel), and the new ordered quotient in (4) embeds in the given one.
This proves inheritance.
The version for individual stabilizers uses (4) directly at each specified countable comparison.
The remaining summation, approximation, arithmetic bound and finite extensions follow as in C624 and [C626](Yin_C_A0626_v1.md#the-integer-count-and-the-regular-determinant).
For \(B\in\mathcal C\) take \(W=B\) and \(L=1\) at every jump.

### Unbounded common divisors

Take \(B,N_*,D_*,H_0,L_*\) with the order in [the example of C626](Yin_C_A0626_v1.md#an-example-with-unbounded-periods-and-dyadic-denominators).
Recall that \(H_0=D_*\times N_*\) is convex normal, \(D_*=\mathbb Z[1/2]\), and
\[
                      B/H_0=\left(\bigoplus_{j\in\mathbb Z}L_*\right)
                                         \rtimes\langle s\rangle
\]
is ordered first by the exponent of \(s\).
The kernel of that exponent is metabelian since every \(L_*\) is abelian by cyclic.
Hence \(B/H_0\in\mathcal C\), by the result for all metabelian orders and a convex extension.
Also \(H_0\) is abelian, so \(B\in\mathcal C\).

Replace the action of C626 by \(K=\mathbb Z^{(B/C)}\) for the central cyclic subgroup \(C=\langle z_1\rangle\le D_*\), with the left permutation action, and take \(G=K\rtimes B\).
Then \(e_C\) has period \(2^i\) under \(z_{2^{-i}}\) in \(H_0\).
Every nonzero rational direction on \(H_0/N_* = D_*\) is multiplication by a fixed nonzero rational number and has denominators divisible by arbitrarily high powers of two.
Thus C626 (1) fails.
Even on any equivariant quotient satisfying that alternative for this jump, the orders of the images of these rotations on the image of \(e_C\) are bounded.
Indeed they divide \(2^i\), and (1) bounds their common divisors with all the above denominators.
Taking a common power \(2^j\) and using \(i=j+1\) forces \(z_{1/2}\) to fix the image of \(e_C\), so such quotients cannot separate \(e_C\) and \(e_{z_{1/2}C}\).

The failure of the tower test at this jump in C626 used only the order of \(B\), the lifted slots and the stabilizer of \(1-2z_1\).
That stabilizer still gives the entire right group since \(z_1\) is central in \(B\) and the copy of \(B\) preserves the coefficient ring, also after equivariant quotients.
Hence the same failure holds in this order.
The new argument gives both bounds of (3) for this example.
The comparison concerns the hypotheses yielding the first coefficient bound, with no assertion that other methods cannot give nonnegativity.

## Current assessment

[Selected decision](#decision-reviewed-ordered-subquotients)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-14T16:33 |
| status | open |
| reason | Positive words restricted to a convex or finite-index subgroup still admit finite positive alphabets and translates. This allows successive restrictions to finitely generated groups, regrouping of coefficients and finite-index transfer before taking the leading determinant. The proof awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Matrix implication (2) for the class and subquotients specified, nilpotent normal subgroup criterion, metabelian orders, regular bounds (3)–(4) including the countable, subgroup, quotient and finite extension provisions. |
| argument | [Argument](#argument) | Whole proof including (5)–(8), closure operations, convex subgroups by rank, regular determinant and the action with unbounded common divisors. |
| dependency | [C623 v2](Yin_C_A0623_v2.md#statement) | Matrix implication for the initial local order condition. |
| dependency | [C622](Yin_C_A0622_v1.md#paths-between-two-classes) | Finitely many strict itineraries and the two support properties used with C623 v2. |
| dependency | [C621 v2](Yin_C_A0621_v2.md#series-operations) | Crossed series operations, first coefficient on products and geometric inversion. |
| dependency | [C625](Yin_C_A0625_v1.md#passing-through-the-tower) | Regrouping over convex normal subgroups and use of the fixed matrices before positivity. |
| dependency | [C525](Yin_C_A0525_v1.md#finitely-many-jumps) | Ordered jumps, conjugation and real quotients. |
| dependency | [C624](Yin_C_A0624_v1.md#testing-one-power) | Coefficient matrix inequality and weights, fixed matrix identity (6), full supports (7) and the signed orbit sum. |
| dependency | [C568](Yin_C_A0568_v1.md#equivariant-quotients-of-the-kernel) | Jump restrictions, coefficient approximation and finite extensions. |
| dependency | [C567](Yin_C_A0567_v1.md#statement) | Rank and arithmetic bounds. |
| dependency | [C626](Yin_C_A0626_v1.md#statement) | Other alternatives and the [group and order in the example](Yin_C_A0626_v1.md#an-example-with-unbounded-periods-and-dyadic-denominators). |

### Decision reviewed-ordered-subquotients

| Field | Value |
| --- | --- |
| date | 2026-12-14T16:40 |
| status | proved |
| reason | The finite graph argument keeps the positive word bound under restriction to convex and finite-index subgroups. Passing to ordered subquotients allows directed unions to alternate with convex extensions. A finite tower obtained from the ranks of the images proves the nilpotent normal subgroup criterion. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Matrix implication (2) for the class and subquotients specified, nilpotent normal subgroup criterion, metabelian orders, regular bounds (3)–(4) including the countable, subgroup, quotient and finite extension provisions. |
| argument | [Argument](#argument) | Whole proof including (5)–(8), closure operations, convex subgroups by rank, regular determinant and the action with unbounded common divisors. |
| dependency | [C623 v2](Yin_C_A0623_v2.md#statement) | Matrix implication for the initial local order condition. |
| dependency | [C622](Yin_C_A0622_v1.md#paths-between-two-classes) | Finitely many strict itineraries and the two support properties used with C623 v2. |
| dependency | [C621 v2](Yin_C_A0621_v2.md#series-operations) | Crossed series operations, first coefficient on products and geometric inversion. |
| dependency | [C625](Yin_C_A0625_v1.md#passing-through-the-tower) | Regrouping over convex normal subgroups and use of the fixed matrices before positivity. |
| dependency | [C525](Yin_C_A0525_v1.md#finitely-many-jumps) | Ordered jumps, conjugation and real quotients. |
| dependency | [C624](Yin_C_A0624_v1.md#testing-one-power) | Coefficient matrix inequality and weights, fixed matrix identity (6), full supports (7) and the signed orbit sum. |
| dependency | [C568](Yin_C_A0568_v1.md#equivariant-quotients-of-the-kernel) | Jump restrictions, coefficient approximation and finite extensions. |
| dependency | [C567](Yin_C_A0567_v1.md#statement) | Rank and arithmetic bounds. |
| dependency | [C626](Yin_C_A0626_v1.md#statement) | Other alternatives and the [group and order in the example](Yin_C_A0626_v1.md#an-example-with-unbounded-periods-and-dyadic-denominators). |
| support | [C568 jump restriction](Yin_C_A0568_v1.md#from-the-count-to-the-logarithm) | Final paragraph immediately before the equivariant quotient section, for inheritance of the stabilizer condition. |
| review | [Independent finding R578](../audits/reviews/Yin_R_A0578_v1.md#finding) | Whole proof of (1)–(8), including the subquotient quantifiers, finite-index substitution, convex tower, group-ring applications and example, with the jump restriction paragraph of C568 identified in the finding. |

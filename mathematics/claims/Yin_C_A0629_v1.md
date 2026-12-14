---
author: Yin
---

# Reordering the degrees in a single finite determinant comparison

The main researcher for Yin developed this argument on 14 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [S31](../strategies/Yin_S_A0031.md#finite-matrices-over-the-right-group).
The ordered group used to test a matrix in [C627](Yin_C_A0627_v1.md#statement) can be changed after the matrix is fixed.
We show that this works even for an infinite series with the indicated support bound and preserves the whole first coefficient over the jump subgroup.
We use a new order only on a finitely generated subgroup of the convex hull.
It need not extend to an order on the original group.

## Statement

Let \(K\) be torsion-free abelian and
\[
                       1\to K\to G\xrightarrow{\pi} B\to1
\]
a group extension with \(B\) bi-ordered.
For a convex jump \(N_0<H_0\) in \(B\) use the notation of [C628](Yin_C_A0628_v1.md#statement).
Thus \(\chi_0:H_0\to\Lambda=H_0/N_0\subseteq\mathbb R\) is the jump map,
\(J_0\) is the part of the normalizer of \(H_0\) acting identically on \(\Lambda\), and \(\mathcal S\) consists of all least finite periods on \(K\) under single elements of \(H_0\).
Let \(W\) be the convex hull of \(J_0\) in \(B\).

Allow the following alternative at any jump in C628.
For every finitely generated subgroup \(\Delta\le W\) and every finite set \(P_+\) of elements strictly positive in \(\Delta\), require a homomorphism
\[
 f:\Delta\to T,\qquad
       T\in\mathcal C,\qquad \Delta\cap H_0\le\ker f,\qquad
                             f(a)\ge1\quad(a\in P_+),                \tag{1}
\]
with \(\mathcal C\) the class of bi-ordered groups in [C627](Yin_C_A0627_v1.md#statement).
The map is allowed to kill members of \(P_+\).
For this same map require the following property.
For every finitely generated subgroup \(D\le\ker f\) the homomorphisms
\(\rho:\chi_0(D\cap H_0)\to\mathbb Q\) satisfying
\[
       \sup_{x\in\chi_0(D\cap H_0),\ s\in\mathcal S}
                         \gcd(\operatorname{den}(\rho(x)),s)<\infty   \tag{2}
\]
must separate points.
In particular it suffices that \(\chi_0(D\cap H_0)\) always be finitely generated.
Here \(\operatorname{den}\) is the positive reduced denominator, with value one at zero.
There is no requirement that \(\ker f\) be convex for the given order or that \(f\) be defined on all of \(W\).
In the countable calculation one may take \(W\) to be the convex hull of \(\pi(J_{[P]})\) for the individual classes \(P\) of [C624 (4)](Yin_C_A0624_v1.md#a-weight-and-a-finite-list-independent-of-the-direction).

Keep the other alternatives and the provisions for restrictions to finitely generated subgroups and equivariant quotients of \(K\) from C628.
Then in the **original order**,
\[
      \ell_G(A)\ge\ell_K(c(A)),\qquad
      \mathcal P_G(X)\ge\ell_K(c(A))
             \ge\sum_{p\ \mathrm{prime}}(r-r_p(X))\log p\ge0.         \tag{3}
\]
Use the conventions of [C568](Yin_C_A0568_v1.md#statement) for the ordinary and omitted-zero logarithms, left convolution and regular trace summed on matrix diagonals.
The first bound is for any full square \(A\) over the finite crossed sums \(E*B\), where \(E=\mathbb C(K)\) and \(c(A)\) is the first determinant coefficient.
The second is for an integral rectangular group-ring matrix \(X\) of positive rank \(r\), any full submatrix \(A\) of size \(r\) and the [residue ranks of C567](Yin_C_A0567_v1.md#statement).
Nonnegativity includes rank zero and holds on every finite extension of \(G\).
The general question for arbitrary actions and bi-orders remains open here.

## Argument

### Finite sign constraints for series

Here use an arbitrary bi-ordered group \(\Delta\) and any crossed series division ring over it with division ring coefficients.
Consider series whose supports are contained in finite unions
\[
                              \bigcup_j P_j^* b_j ,                 \tag{4}
\]
where \(P_j\) is finite and strictly positive, \(P_j^*\) is its monoid of finite products and \(b_j\in\Delta\).
We need no rationality of the coefficients or of the subsets of these monoids.

Every nonzero such series, with least degree \(d\), has support in \(Q^* d\) for one finite strictly positive \(Q\).
To see this right translate the bound by \(d^{-1}\) and consider words on \(P_j\) whose product times \(b_jd^{-1}\) is strictly positive.
They are closed upwards under insertion of letters and have finitely many minimal words by the [finite alphabet lemma of C521](Yin_C_A0521_v1.md#word-supports-and-finite-sums).
Write a word containing such a minimal word \(a_1\cdots a_l\) as
\[
                       w_0 a_1 w_1\cdots a_l w_l .
\]
In its product move all the \(w_i\) to the left.
Each uses just letters conjugated by the fixed prefix \(a_1\cdots a_i\), still strictly positive.
The remaining product \(a_1\cdots a_l b_jd^{-1}\) is one fixed strictly positive element.
This includes the case \(l=0\).
Collect all these finitely many generators for all \(j\) and include the empty product for the leading degree.

Bounds (4) are preserved by addition and multiplication, using conjugation of the finite alphabets for multiplication.
For inversion remove the first monomial on the right, and use the geometric inverse of the resulting series with constant one and remaining support strictly positive in \(Q^*\).
The [series rules of C621 v2](Yin_C_A0621_v2.md#series-operations) give finite sums at each degree and another bound (4).
It follows that in a finite calculation by addition, subtraction, multiplication and inversion, starting with such series, every result again has (4).
For each nonzero input and intermediate result collect the finite list \(Q\) just proved.
In every bi-order keeping their union strictly positive the same formal series have well-ordered supports and unchanged least degrees.
All operations hold on exactly the same coefficient arrays, since the finite sums at each degree are unchanged, including in the identities verifying inverses.
This extends the [finite change of order in C621 v2](Yin_C_A0621_v2.md#finite-supports-and-a-change-of-order) to these supports.

In particular, for a full matrix with this support bound there are finitely many strict signs ensuring that it remains full with exactly the same Gaussian pivots as formal series and the same least degree for each pivot.
One uses one fixed elimination, including its nonzero tests.
The original finite lists of positive letters in (4) may always be added to the sign constraints.

### Restricting one power

Work in the countable comparison at a fixed jump and class \(P\) as in C624.
Use
\[
         H=\pi^{-1}H_0,\qquad F=D_{\mathbb C}(H),\qquad
         J_*=J_{[P]},\quad U=\pi(J_*),\quad \Gamma=U/H_0 .
\]
Fix a positive integer \(m\).
We use the matrix \(D_m\) of [C624 (6)](Yin_C_A0624_v1.md#testing-one-power).
The positive presentation, the preliminary list, the lattice \(L\), the class \(P\), the primitive direction \(\psi\) on \(L\), the exceptional orbits and the chosen maps of the comparison can all be fixed at this point.
In fact the weights of [C628 (4)–(5)](Yin_C_A0628_v1.md#extending-from-a-later-cyclic-subgroup) have the same indicator on \(L\), with the same ratio on every detected class at larger lattices.
Those calculations precede the boundedness of the counts, so the fixed matrix is available even before the choice of a subgroup on which to obtain (2).
It is over \(F((\Gamma))\).
For each such normalized weight \(v'\) and its coefficient ring \(S'\) it is over \(S'((\Gamma))\) and
\[
                  \widehat v'(\operatorname{Det}D_m)
                                    = w_P+m(w_Q-w_P) .              \tag{5}
\]
The two costs are fixed even as \(m\) varies.
The hat takes the value on the first coefficient.

Expand the matrix over \(B\) with coefficients in \(E\).
Its full supports lie in \(U\), bounded by finite unions of positive word sets with right translates in \(B\), by [C624 (7)](Yin_C_A0624_v1.md#supports-before-grouping-into-sites).
Apply [C627 (5)](Yin_C_A0627_v1.md#restricting-positive-words) to their intersection with \(W\).
This gives bounds (4) inside one finitely generated \(\Delta\le W\), taking the subgroup generated by all the new letters and translates.
Write
\[
       H_1=\Delta\cap H_0,\quad U_1=\Delta\cap U,\quad
          \Gamma_1=U_1/H_1\le\Gamma,\qquad
                     F_1=F\cap E((H_1)).
\]
The intersection uses the original series embedding of \(F\) over \(H_0\).
It is a division subring, with no assertion identifying it with a division closure over the smaller group.
Here \(H_1\) is normal in \(U_1\) and convex in \(\Delta\).
Choose lifts for \(\Gamma_1\) in \(J_*\) with \(B\)-degrees in \(U_1\).
The lifts preserve \(F_1\) by conjugation and their factors belong to \(H\) with degrees in \(H_1\).

In these coordinates \(D_m\) is over \(F_1((\Gamma_1))\).
Indeed removing a lift in \(U_1\) leaves its full support in \(H_1\), and any change of two original lifts is by an element of \(H\).
The support assertion uses disjointness of the cosets supporting different coefficients.
The coefficient ring for \(v'\) can likewise be intersected with \(F_1\), since \(H\) consists of units of \(S'\).
The matrix remains full over this division subring by elimination, with the same determinant value since changing lifts costs zero.

### Changing the order while retaining whole coefficients

The ring \(F_1((\Gamma_1))\) embeds by expansion into \(E((\Delta))\).
Indeed the cosets of \(H_1\) in \(U_1\) are ordered intervals in \(U_1\) and orders inside them are translates of the order on \(H_1\).
Each nonzero outer coefficient contributes a nonempty support in its own coset.
The multiplication agrees on expansion by the finite sums at each degree, as in [C624](Yin_C_A0624_v1.md#supports-before-grouping-into-sites).

Take the finite sign list from the first subsection for one elimination of the expanded \(D_m\) in \(E((\Delta))\), including the positive letters for the original bound within \(\Delta\).
Choose \(f\) by (1) with this list and put \(V=\ker f\).
Give \(\Delta\) the new order by comparing first in \(f(\Delta)\) and then using the original order in \(V\).
This is a bi-order since the original order in \(V\) is conjugation invariant.
Every member of the list stays strictly positive.
The subgroup \(H_1\) lies in \(V\), remains convex and retains its order.
Thus the same coefficient field \(F_1\) and lifts work with the new induced order on \(\Gamma_1\).
The entries in the new outer series are well defined because their full supports remain well ordered and the cosets are still convex.
Their coefficients in \(F_1\) have not changed.
The same is true of the smaller coefficient rings used in (5).

Using that elimination again in the new order gives the same full pivots in \(E((\Delta))\), with the same least degrees.
Elimination can be performed in the smaller crossed division ring in each order, since the nonzero tests are preserved by the embeddings.
For each pivot the least full degree selects the first \(H_1\)-coset.
Its **entire** coefficient in \(F_1\) is obtained from the full terms in that coset by removing the chosen lift.
All those terms are unchanged, so (5) holds in the new order as well.
Keeping just the first coefficient in \(E\) without the rest of the coset would not by itself give (5).

### The kernel of the chosen map

Use the new order through the rest of the comparison at this \(m\).
Let \(Y=(U_1\cap V)/H_1\), a convex normal subgroup of \(\Gamma_1\).
Take the countable invariant division subring \(F_0\le F\) of [C628](Yin_C_A0628_v1.md#a-common-weight-for-the-outer-quotients) containing \(H\) and all the original coefficients of \(D_m\), so it contains the coefficients with our new lifts as well.
Exhaust \(V\) by increasing finitely generated \(D_l\).
For each \(D_l\) use the directions supplied by (2), and then the weights \(v_{l,i}\) and rings \(S_{l,i}\) of [C628 (4)](Yin_C_A0628_v1.md#extending-from-a-later-cyclic-subgroup).
This step only uses the subgroups \(\chi_0(D_l\cap H_0)\), the original data on \(H\) and the original stabilizer \(J_*\).
It does not require \(V\) to be convex in \(B\), or even to contain all of \(H_0\).
Condition (2) tests the original periods, so [C628 (3) and (6)–(8)](Yin_C_A0628_v1.md#a-discrete-limit-on-the-restricted-subgroup) apply for each \(l\).

Take the successive pointwise subsequential limits on \(F_0^\times\) in \(i\) and then \(l\), as in C628, writing them as \(v_l\) and \(v\).
The pointwise bound there applies since it uses the original lattice indicator.
Put
\[
       F_2'=F_0\cap F_1,\qquad S_2'=F_2'\cap\bigcap_{l,i}S_{l,i}.
\]
These rings are invariant under the chosen lifts of \(\Gamma_1\).
The homogeneous factors belong to their units and have value zero for all the weights.
Equation (5) holds for \(v\) in the new order since first coefficients of the fixed pivots lie in \(F_2'\).
The matrix has coefficients in \(S_2'\).

Let \(R_Y\) consist of those series in \(S_2'((Y))\) with full supports over \(V\) bounded by finite unions of \(Q^* b\), using finite positive \(Q\subseteq V\) and \(b\in V\).
This is a unital subring of \(\mathcal E_Y=F_2'((Y))\), since translations and products preserve such bounds by conjugating finite alphabets.
Conjugation by the chosen lifts of \(\Gamma_1\) preserves the subring and the first coefficient value for \(v\).
Every group lift from \(J_*\) with \(B\)-degree in \(U_1\cap V\) gives a unit in the subring by its singleton full support and the group factors of the section.

We claim
\[
              \widehat v(\operatorname{Det}D)\ge0
           \qquad(D\text{ square over }R_Y\text{ and full over }
                                                 \mathcal E_Y).      \tag{6}
\]
To spell out the restriction in this application of C628, all full supports of \(D\) lie in \(D_l\cap U_1\) for all sufficiently large \(l\), since the words use only a fixed finite collection of elements in \(V\).
Representatives for the occupied subgroup, the image of \(D_l\cap U_1\) in \(Y\), can be chosen with degrees in \(D_l\cap U_1\).
The changes of lifts have degrees in \(H_1\).
After removing these lifts each coefficient has full support in \(D_l\cap H_1=D_l\cap H_0\).
Its internal order is the original one.
By the coset restriction in [C628](Yin_C_A0628_v1.md#a-common-weight-for-the-outer-quotients) it belongs to \(F_{A_*}\) there for the direction at \(l\), since its degrees lie over \(A_*=\mathbb Z+\varphi(\chi_0(D_l\cap H_0))\).
It also belongs to every \(S_{l,i}\).
Thus [C628 (8)](Yin_C_A0628_v1.md#controlling-the-ring-at-the-limit) puts it in the localized ring \(S_*\) with discrete value \(v_*\).

The new lifts preserve that ring and value, and their factors belong to \(H_*=\phi^{-1}(A_*)\) as in C628.
Fullness passes to this smaller choice of outer group and coefficient field by elimination in the common larger series division ring over \(F\) with the new order on \(Y\).
First coefficients of the pivots are in both \(F_{A_*}\) and \(F_0\), by performing the same elimination there.
Thus the [discrete comparison of C624](Yin_C_A0624_v1.md#a-discrete-coefficient-calculation) gives nonnegativity for \(v_l\) by [C628 (7)](Yin_C_A0628_v1.md#a-discrete-limit-on-the-restricted-subgroup).
Taking the second limit gives (6).

### The ordered image

Regroup \(D_m\) by \(\Gamma_1/Y=f(U_1)\) with coefficient division ring \(\mathcal E_Y\).
Use as lifts elements of \(J_*\) with \(B\)-degrees in \(U_1\).
The new action preserves \(R_Y\) and the first coefficient value and the new factors are units in \(R_Y\) by the preceding calculation.
After restricting to one outer coset and removing a lift, the full support is bounded by the translated word sets in \(\Delta\) intersected with \(V\).
Since \(V\) is convex in the new order, [C627 (5)](Yin_C_A0627_v1.md#restricting-positive-words) supplies exactly the finite positive alphabets in \(V\) required for \(R_Y\).
The new outer supports are bounded by finite unions of positive word sets with right translates in \(f(\Delta)\), intersected with \(f(U_1)\).
This follows by projecting (4) and dropping letters with trivial image.
The projected alphabets remain positive by the choice of finite signs.

Now \(f(\Delta)\in\mathcal C\), since the class is closed under ordered subgroups.
Apply [C627 (2)](Yin_C_A0627_v1.md#statement) for that ambient group and its subgroup \(f(U_1)\), with coefficient subring \(R_Y\) and hypothesis (6).
Fullness and the first coefficient value agree under regrouping by the convex normal subgroup \(Y\), as in [C627](Yin_C_A0627_v1.md#a-convex-extension).
We obtain \(w_P+m(w_Q-w_P)\ge0\).
The comparison works for each \(m\), and the costs in (5) have not changed.
Hence \(w_Q-w_P\ge0\), as required.

The [signed orbit sum of C624](Yin_C_A0624_v1.md#choosing-the-direction-after-the-power) now applies in the original order, as no calculation of the lattice weights, the costs or the positive presentation used a changed order.
For the general alternative, on restriction to a subgroup the new hull lies in \(W\) and the new upper group is the intersection with \(H_0\), by the [last paragraph of the jump comparison in C568](Yin_C_A0568_v1.md#from-the-count-to-the-logarithm).
Use the same \(f\) for each required \(\Delta\) and sign list.
The subgroup tested in (2) has the same degree image upon identification and only fewer periods are tested.
This proves inheritance.
The version for individual stabilizers applies at the specified countable comparisons.
The remaining arguments of [C628](Yin_C_A0628_v1.md#a-common-weight-for-the-outer-quotients) give (3).

### Changing the position of a free subgroup

Use the group of [C625](Yin_C_A0625_v1.md#a-central-extension-and-a-shift) with a different order.
Recall the central extension
\[
  1\to D_*=\mathbb Z[1/2]\to\widetilde L_*\to L_*\to1,\qquad
  L_*=(X\oplus Y')\rtimes\langle t\rangle
\]
where \(X,Y'\) have bases \(x_i,y_j\) indexed by the integers, \(t\) shifts both indices by one and the pairing in the extension is \(\omega(x_i,y_j)=2^{i-j}\).
Write \(z_c\) for the element of \(D_*\) with coordinate \(c\).
The group \(\widetilde L_*\) is generated by \(x_0,y_0,t\) since the commutators give every \(z_{2^{i-j}}\).

On \(B=\widetilde L_*\times F_2\) now use the Magnus order on the free group of rank two **first**, followed by the order of \(L_*\) in C625 and finally the central coordinate in \(D_*\).
These orders give a bi-order by the same shift invariance and centrality as there.
All jumps above \(D_*\) have cyclic quotient by the exponent of \(t\), the first differing vector coordinate or the first differing Magnus coefficient.
At the bottom jump \(1<D_*\) we have \(H_0=D_*,\ J_0=W=B\).

For each \(l\ge1\) let \(N_l\) be the kernel of the Magnus expansion of \(F_2\) truncated through total degree \(l\), using the expansion and order of [C624](Yin_C_A0624_v1.md#a-free-group-in-the-normalizer).
The expansion of a group element has constant term one, and multiplication by any other such series on either side preserves the first differing coefficient.
Thus the quotient has the order given by the retained coefficients.
It is nilpotent of class at most \(l\), since for two elements with first positive degrees at least \(i,j\) the commutator differs from one only in degrees at least \(i+j\) by expanding \((ab-ba)a^{-1}b^{-1}\).
We obtain a homomorphism
\[
       B\longrightarrow (F_2/N_l)\times L_*
\]
with this truncated order first and the given order on \(L_*\) second.
The target belongs to \(\mathcal C\) by [C627](Yin_C_A0627_v1.md#nilpotent-normal-subgroups), since the first factor is nilpotent, the second is metabelian and the latter is convex normal.
Given any finite positive list in any \(\Delta\), take \(l\) large enough to retain the first difference from one for each of its nontrivial free projections.
The other elements of the list map to nonnegative elements by the order of \(L_*\).
The kernel before restricting is \(D_*\times N_l\).
Every finitely generated subgroup of it has cyclic projection to \(D_*\), so (1)–(2) hold.
Consequently (3) applies for every torsion-free abelian kernel and arbitrary action and twisting, with the original free coordinate still first in the bound.

For an action distinguishing the tests take \(C=\langle z_1\rangle\le D_*\), \(K=\mathbb Z^{(B/C)}\) with the left permutation action and \(G=K\rtimes B\).
The period of \(e_C\) under \(z_{2^{-i}}\) is \(2^i\), and every nonzero rational direction on \(D_*\) has denominators divisible by arbitrarily large powers of two.
In [C628 (1)](Yin_C_A0628_v1.md#statement), a convex starting subgroup projecting nontrivially to \(F_2\) contains \(\widetilde L_*\).
Testing on this finitely generated subgroup requires a separating family on the whole \(D_*\), which is impossible by these periods.
Even on an equivariant quotient satisfying this test the periods of the image of \(e_C\) would divide a fixed \(2^j\).
Using \(i=j+1\) forces \(z_{1/2}\) to fix that image, precluding separation of \(e_C\) and \(e_{z_{1/2}C}\).
For a starting subgroup projecting trivially to \(F_2\), the tower cannot reach \(F_2\) by the [free pair argument of C628](Yin_C_A0628_v1.md#a-free-group-and-a-dilation).
That same argument rules out C627 (4) and applies here to the individual stabilizer of \(1-2z_1\) since \(z_1\) is central in \(B\).
Thus the change of order extends the indicated criteria for the coefficient bound in this order.

## Current assessment

[Selected decision](#decision-reviewed-reordering-degrees)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-14T16:52 |
| status | open |
| reason | A finite list of signs preserves all series pivots and hence the whole first coefficient at the jump. It suffices to realize those signs weakly in an ordered image, retaining the original order in the kernel. The proof awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Conditions (1)–(2), both inequalities (3) in the original order, individual stabilizers, subgroups, equivariant quotients and finite extensions. |
| argument | [Argument](#argument) | Whole proof including (4)–(6), the calculation with arbitrary series supports, the restricted subgroup and new order, positivity at the kernel and image and the example. |
| dependency | [C521](Yin_C_A0521_v1.md#word-supports-and-finite-sums) | Finite minimal words under subsequence inclusion. |
| dependency | [C621 v2](Yin_C_A0621_v2.md#series-operations) | Geometric inversion and leading coefficient values, with the [finite change of order](Yin_C_A0621_v2.md#finite-supports-and-a-change-of-order) as a model. |
| dependency | [C624](Yin_C_A0624_v1.md#testing-one-power) | Fixed comparisons, discrete calculation, full expansion, signed sum and Magnus order. |
| dependency | [C628](Yin_C_A0628_v1.md#extending-from-a-later-cyclic-subgroup) | The counts and their pointwise bound, identity (5), discrete limit, (8), successive subsequences, the kernel calculation and the free pair argument. |
| dependency | [C627](Yin_C_A0627_v1.md#statement) | The class of ordered groups, restriction of positive words, matrix implication (2), regrouping and the group criteria. |
| dependency | [C625](Yin_C_A0625_v1.md#a-central-extension-and-a-shift) | Central extension and shift in the example. |
| dependency | [C568](Yin_C_A0568_v1.md#from-the-count-to-the-logarithm) | Inheritance of stabilizers and transition to the analytic estimates. |
| dependency | [C567](Yin_C_A0567_v1.md#statement) | Series conventions, arithmetic bound and residue ranks. |

### Decision reviewed-reordering-degrees

| Field | Value |
| --- | --- |
| date | 2026-12-14T17:00 |
| status | proved |
| reason | A finite list of signs preserves all pivot series, including every coefficient on the leading coset. The kernel keeps its original order, so the local period comparison applies there. The image gives the second comparison over ordered subquotients. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Conditions (1)–(2), both inequalities (3) in the original order, individual stabilizers, subgroups, equivariant quotients and finite extensions. |
| argument | [Argument](#argument) | Whole proof including (4)–(6), the calculation with arbitrary series supports, the restricted subgroup and new order, positivity at the kernel and image and the example. |
| dependency | [C521](Yin_C_A0521_v1.md#word-supports-and-finite-sums) | Finite minimal words under subsequence inclusion. |
| dependency | [C621 v2](Yin_C_A0621_v2.md#series-operations) | Geometric inversion and leading coefficient values, with the [finite change of order](Yin_C_A0621_v2.md#finite-supports-and-a-change-of-order) as a model. |
| dependency | [C624](Yin_C_A0624_v1.md#testing-one-power) | Fixed comparisons, discrete calculation, full expansion, signed sum and Magnus order. |
| dependency | [C628](Yin_C_A0628_v1.md#extending-from-a-later-cyclic-subgroup) | The counts and their pointwise bound, identity (5), discrete limit, (8), successive subsequences, the kernel calculation and the free pair argument. |
| dependency | [C627](Yin_C_A0627_v1.md#statement) | The class of ordered groups, restriction of positive words, matrix implication (2), regrouping and the group criteria. |
| dependency | [C625](Yin_C_A0625_v1.md#a-central-extension-and-a-shift) | Central extension and shift in the example. |
| dependency | [C568](Yin_C_A0568_v1.md#from-the-count-to-the-logarithm) | Inheritance of stabilizers and transition to the analytic estimates. |
| dependency | [C567](Yin_C_A0567_v1.md#statement) | Series conventions, arithmetic bound and residue ranks. |
| review | [Independent finding R580](../audits/reviews/Yin_R_A0580_v1.md#finding) | Whole proof of (1)–(6), including the series calculation, the kernel and image inequalities, the action and order in the example, subgroups, individual stabilizers, equivariant quotients and finite extensions. |

---
author: Yin
---

# Finite logarithmic tests at a fixed rank denominator

For [A0006](../tasks/Yin_T_A0006_v2.md#contract) the [finite tests of C816](Yin_C_A0816_v1.md#statement) use integer ranks.
We allow a prescribed denominator by using a [bounded row as in C823](Yin_C_A0823_v1.md#statement).
One complication is that the coefficients of a minimal expression in a division corner are themselves affiliated operators.
A second is that the normal subgroup over which they are defined can change with the marking.
Only finitely many elements of that subgroup will be needed in each estimate.
We include them in the tests, with finite witnesses for finite abelianization.

## Statement

Use left convolution, the group trace summed on matrix diagonals and the [omitted-zero logarithm](Yin_C_A0823_v1.md#statement) \(\mathcal P\) of the singular values.
Say a group has rank bound \(L\) over \(k\), for a positive integer \(L\), if all finite matrices over its group algebra with coefficients in \(k\) have rank in \(L^{-1}\mathbb Z\).

### Given a bounded row

Fix a marking length \(d\), the integer \(L\), a tuple \(h_0\) of words in the marking, and a finite list of relators on this tuple whose exponent vectors span the rational vector space on the tuple letters.
Fix rational word expressions for a scalar \(e\) and a row \(U\) of length \(L\) on the tuple.
In a marked group \(W\), require that the listed relators hold, and that
\[
  e=e^*=e^2,\qquad \operatorname{tr}(e)=1/L,\qquad
  U\operatorname{diag}(e,\ldots,e)=U,\qquad \operatorname{rk}(U)=1.             \tag{1}
\]
Thus \(P_0=\langle h_0(W)\rangle\) has finite abelianization.
The empty tuple is allowed.

A test is a tuple \(h\) of words starting with \(h_0\), together with an integral square word matrix \(Y\) of positive size on \(h\).
Let \(f(h,Y)\) be any nonnegative integer function of the tests.
Passing a test means satisfying the implication
\[
   \left.
   \begin{array}{l}
     P=\langle h(W)\rangle\text{ has finite abelianization},\\
     Y(h(W))\text{ is injective}
   \end{array}
   \right\}
   \quad\Longrightarrow\quad
               \mathcal P_P(Y(h(W)))\ge -f(h,Y).                                \tag{2}
\]

1. For each fixed rectangular rational word matrix \(X\) in the marking, a finite list of tests and a nonnegative integer \(C\) suffice to give
   \[
                                 \mathcal P_W(X(W))\ge-C                        \tag{3}
   \]
   for every such \(W\) with rational rank bound \(L\) passing the listed tests.
   The list and \(C\) are computable from the indicated finite data and oracle access to \(f\), without a group as input.
   The assertion includes singular matrices.
2. The marked groups with the specified data satisfying (1), the rational rank bound and **all** tests form a compact set.
   On this set the ranks of rational word matrices are determined by finitely many word tests, with decision tables computable using the same oracle.
   For the rank bound one can equivalently check it on the finitely generated subgroups with finite abelianization containing \(P_0\).
3. Along a sequence with (1) and the rational rank bound, suppose \(\mathcal P_{W_i}(X(W_i))\to-\infty\).
   There are one fixed tuple \(h\), one fixed integral matrix \(Y\) as above and a subsequence along which the hypotheses in (2) hold and
   \[
                            \mathcal P_{P_i}(Y(h(W_i)))\to-\infty .              \tag{4}
   \]
   A constant sequence is allowed.
   No rank jump is required and no finite abelianization at a limiting marking is asserted.

### Without a specified row

For a fixed \(L\) let \(\mathcal C_L\) be **all** discrete groups with complex rank bound \(L\).
For \(L>1\) put \(B=C_L*C_L*C_L\), and for \(L=1\) put \(B=1\).
For each of the following two questions on \(\mathcal C_L\) it suffices to test injective integral square matrices on finitely generated members with finite abelianization containing a copy of \(B\).

* Is \(\mathcal P\) finite on every individual integral matrix?
* Is there a finite lower bound for \(\mathcal P\) for each size and bound on the total absolute coefficient sum, uniform over the class?

In the second question the bound for general matrices can be computed from \(L\), size, total absolute coefficient sum bound and any nonnegative integer loss function for the stated injective tests in terms of their size and coefficient sum bound.
In the first question no effectiveness of the individual bounds is required.
All the testing groups have \(\ell(P)=L\), the exact least common multiple of finite subgroup orders.
The reduction may change the group.
It gives no estimate for the growth of the computed loss and assumes no answer to [A0005](../tasks/Yin_T_A0005_v1.md#contract).

## Argument

### Compactness of the ranks to be tested

Use the construction of [C816](Yin_C_A0816_v1.md#the-space-of-tables) with a table of matrix ranks in place of its division table.
Use coordinates for the marked normal subgroup of the free group and a number \(q(X)\) in the grid \(L^{-1}\mathbb Z\) between zero and the smaller matrix size for each rational word matrix.
Impose the marking conditions, the given relators, the first three requirements in (1), and the following.
Write \(r\) for actual regular rank.

* Require that \(q\) be a normalized Sylvester rank descending to \(\mathbb Q W\), that \(q\ge r\) on every matrix and that \(q(UU^*)=1\).
* For all tests in (2) replace the hypothesis of injectivity by **full table rank** and the logarithm in the conclusion by the ordinary logarithm \(\ell\) counting zero.

Call the space of pairs satisfying these conditions \(K_f\).
It is compact with computably enumerable forbidden finite patterns relative to \(f\).
Indeed all coordinates have finite alphabets.
Equality of two given word matrices after evaluation is read from finitely many word tests, so descent and the rank axioms are finite checks for each instance.
The moment formula for \(r\) and decreasing upper approximations to \(\ell\) are those in [C816, (4)](Yin_C_A0816_v1.md#the-space-of-tables).
They use a rational bound on the norm from the formal coefficients.
Each strict violation is enumerable by finite moments and approximations to logarithms of positive rationals.
Finite abelianization of a given tuple subgroup has a finite witness by spanning relators.
Retain the test labels on forbidden patterns using (2).

On \(K_f\), testing a multiple of \(UU^*\) already gives full actual rank in (1).
On any subgroup \(P\) in (2) of finite abelianization, \(q=r\) on all rational matrices over \(P\).
To prove this, use [the realization of C814](Yin_C_A0814_v1.md#realizing-full-matrices-by-units) for \(q\).
In the target ring rank is faithful and full square matrices are invertible.
The division closure of the image of \(\mathbb QP\) has ranks in the grid by the bordered calculation there.
Since \(q\) dominates \(r\), the ranks agree on \(e,1-e\) by complementarity.
The corresponding corner of this division closure is a division ring.
Indeed a nonzero corner element has rank \(1/L\), so adjoining the complementary \(1-e\) makes it full.
For this calculation the rank of the sum on disjoint corners equals the sum of ranks by mutual factorization with the block diagonal, using the complementary idempotents.
The inverse restricts to the corner.

If \(q(X)=a/L>0\) for a matrix over \(\mathbb QP\), the compressed \(U_m^* X U_n\) of [C823, (2)](Yin_C_A0823_v1.md#a-bounded-compression-of-the-original-matrix) has the same table rank because \(UU^*\) is a unit in this realization.
Elimination over the corner division ring gives an \(a\)-square minor of full corner rank.
Indeed the normalized rank there is ordinary division-ring rank by elimination and its value on the unit.
Fill it with the complementary identity and clear denominators.
This integral matrix has full table rank, so the test on a generating tuple of \(P\) starting with \(h_0\) forces actual injectivity.
Its corner then has actual rank \(a/L\), giving \(r(X)\ge q(X)\).
This proves the equality, including rank zero by domination.

Part 1 of [C823](Yin_C_A0823_v1.md#decision-reviewed-bounded-row) now gives \(q=r\) on every matrix and the rational rank bound on \(W\).
Conversely, the actual rank table of any marking in part 2 of the present statement belongs to \(K_f\).
This proves compactness and uniqueness of the table over its marking.
The finite decision tables of part 2 follow as in C816.
For each rank coordinate the images of its distinct level sets on the markings are compact and disjoint.
Enumerate finite word windows until every cylinder excludes all but at most one of the values.
Every exclusion has a finite witness by covering a closed cylinder with forbidden patterns, so dovetailing these searches terminates.
C823 also gives the last assertion of part 2.

### Finite calculations on a fixed subgroup

Use the actual division closure \(D_J=\operatorname{Div}_{U_J}(\mathbb QJ)\) in the affiliated algebra for every subgroup \(J\).
All ranks agree under actual inclusions by right cosets, and so do spectral laws.
For \(J\) containing \(P_0\), \(eD_J e\) is a division ring by (1) and the grid, as in C823.
Use \(H\) for the trace of the positive part of the logarithm as in [C824](Yin_C_A0824_v1.md#statement), writing \(H_e\) for the same quantity in the corner with trace normalized by \(L\).
For a nonzero element \(x\) of a division corner seek a common nonnegative integer upper bound on
\[
                               H_e(x),\quad H_e(x^{-1}).                         \tag{5}
\]

All the following finite calculations with rational expressions are read on clopen sets in \(K_f\).
Use full scalar inverses, or return zero at a failed inversion.
For a corner inverse adjoin \(1-e\) before inversion and cut back.
At each successful step a common Schur pivot over the original rational group ring computes ranks from the table, subtracting its size from the bordered rank.
Thus equality, vanishing and the validity of the inversions each have finite Boolean tests, by splitting into cases on the finitely many inverse inputs.
This works also for an actual marking satisfying just the unconditional hypotheses and using its own actual table.

Suppose an expression \(z\) on a tuple \(h\) starting with \(h_0\) has only successful full scalar inversions, has value in the corner and is nonzero there.
There is a bound (5) for \(z\) if the subgroup \(P\) on \(h\) has finite abelianization and passes two specified tests.
Take the Schur pivot and full matrix of \(z+1-e\) over \(\mathbb QP\).
Both are injective by construction.
Clear denominators and use (2) on the two resulting integral matrices.
For a pivot or full matrix \(A\) of size \(n\) cleared by \(m\ge1\), this gives
\[
                   \ell(A)\ge -f(h,mA)-n\log m,\qquad
                   H(A^{-1})=H(A)-\ell(A).                                     \tag{6}
\]
Here \(H(A)\) is bounded by the norm estimate from the formal coefficients, for instance by \(n(1+\|A\|_{\ell^1})\) using the formal sum of absolute coefficients.
The [logarithmic ring criterion](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) gives the inverse in that ring.
Use the Schur formula and the bottom right corner of the full inverse to recover \(z+1-e\) and its inverse.
The addition and product estimates [C824, (2)](Yin_C_A0824_v1.md#products-sums-and-full-pivots) bound both positive parts.
Cut back and use the factor \(L\) for normalization.
All bounds can be computed as integers using \(\log m\le m\).
Here and below tests can use any fixed clearing multiple for the specified formal matrices.

There is another useful calculation in the same situation.
Let
\[
                           x=e c g e,\qquad c\in D_P,\quad g\in W,
\]
with \(c\) specified by an expression over \(P\) and \(g\) by a word.
Suppose \(x\ne0\) and all the conjugates by \(g\) of the generators in \(h_0\) are specified by words on \(h\).
Then \(xx^*=e c (g e g^{-1})c^* e\) has an expression over \(P\), and is nonzero.
By the preceding calculation for \(xx^*\) we get (5) for \(x\).
In fact both logarithmic parts for \(xx^*\) in the corner are twice the corresponding ones for \(x\), by polar decomposition.
Thus the bound for such a term uses no character or degree and does not require \(g\in P\).
On a chosen branch, failed inverses inside expressions for coefficients may always be replaced by zero, imposing the branch conditions on the table.

### Certificates and their soundness

A goal specifies a corner expression on a clopen domain by finite patterns of word and table coordinates.
It asserts nonvanishing and an integer bound (5).
A certificate is a finite tree, allowing a finite cover by subdomains with the worst bound on those pieces.
The empty cover suffices on an empty domain.
Here are the remaining rules.
All equations, nonvanishing tests, finite witnesses and listed word relations in a rule are required throughout its domain.
They will be checked on \(K_f\).
At the end we explain the finite number of tests that must be retained to use a certificate elsewhere.

Choose a tuple starting with \(h_0\) that generates \(P\) with finite abelianization, witnessed by specified spanning relators.
Call a displayed nonzero \(e c g e\) as above a homogeneous term in this calculation, requiring the conjugate words just described.
This designation is used relative to characters killing \(P\).
Use the two tests for \(xx^*\) to bound any such term.
An equality with a single such term settles a goal.

For a further rule, write the goal value as
\[
                                  a=\beta v,                                    \tag{7}
\]
with \(v\) one such term and \(\beta\) an expression in such terms by addition, multiplication and actual corner inversions.
Require the output \(b\) of \(\beta\) and all its inverse inputs nonzero.
The bound for \(v\) and the product estimate of C824 reduce the goal to bounding \(b\) and its inverse.
Choose a finite tuple \(g_1,\ldots,g_l\) of marking words, so that each group word in the terms of \(\beta\) is a word in this tuple.
Also give one nonzero term \(e c_j g_j e\) for each \(j\), with its bounds and conjugate words.
There is no such restriction on the group word in the outside factor \(v\).
Put \(J=\langle P,g_1,\ldots,g_l\rangle\).

If \(J\) has finite abelianization use (6) for \(b\) on the tuple for \(P\) followed by the \(g_j\).
All terms and the inversions for \(b\) are over \(J\), with corner inversions converted to full inversions.
Retain these tests whether or not this case is realized on the domain.

For the other case supply the following finite data.
Use signs of words on the \(g_j\) induced by a nonzero homomorphism of the free abelian exponent lattice onto a totally ordered abelian group.
As in [C514](Yin_C_A0514_v1.md#orders-of-the-degrees), these signs form a compact space.
One imposes zero at the origin, opposite signs on negatives, closure of the nonnegative set under addition with strict positivity if either summand is positive, and some nonzero sign on a letter.
Require zero signs also on a specified finite list of words in the \(g_j\) with values represented by supplied words in \(P\).
Cover this space by finitely many pieces given by finite sign conditions.

On each piece and for each occurrence \(c\) on the list \(\mathcal I\) of the output of \(\beta\) and its inverse inputs, give equalities
\[
    Q_c c=P_c,\qquad
    Q_c=\sum_i q_{ci}w_{ci},\qquad P_c=\sum_j p_{cj}y_{cj}.                     \tag{8}
\]
Here \(P_c\) is a numerator, distinct from the subgroup \(P\).
Each sum is nonempty.
The \(w_{ci},y_{cj}\) are nonzero homogeneous terms as above with group words on the \(g_j\), strictly increasing in degree in each sum as specified by the signs.
All coefficients are nonzero rational expressions in homogeneous terms on words of sign zero, allowing scalar corner constants.
As before specify the coefficient expressions with all inverse inputs nonzero and the conditions on their terms over \(P\).
Require a child goal bounding (5) for each
\[
                             z_c=(q_{c1}w_{c1})^{-1}p_{c1}y_{c1}.                \tag{9}
\]
Use the same domain for these checks, shrinking it when constructing a certificate.
Equations (8) are tests of actual values and do not depend on an order once the expressions have been specified.

To verify the rule when \(J\) has infinite abelianization, choose an epimorphism \(\chi:J\to\mathbb Z\) by the [structure theorem](../literature/pdf/Hun74.pdf#page=102).
It kills \(P\), so its signs occur in some covered piece.
Let \(K=\ker\chi\), and \(t\in J\) a lift of one.
Use the action multiplying each group element by the corresponding power of a circle scalar.
This action is implemented on \(\ell^2(J)\) by the diagonal of the character, fixes \(U_K\) and preserves the group trace and the corner.

The algebra \(D_K\) is invariant under conjugation by \(J\).
A nonzero term of degree \(j\) in the rule for \(\beta\) lies in \(eD_K t^j e\), and its inverse lies in \(eD_K t^{-j}e\) by the formula \((x^*x)^{-1}x^*\) in the corner.
These facts hold for terms used in (8) as well.
Take a product \(u\) of the supplied terms on the \(g_j\) and their inverses with degree one.
This is possible because their degrees generate \(\mathbb Z\).
Then \(u\) normalizes \(E'=eD_K e\), is a unit of the logarithmic ring in the corner by the estimates on those terms, and every term of degree \(j\) becomes an element of \(E'\) on right multiplication by \(u^{-j}\).
We need no uniform bounds on the length of the product or on its logarithm.

Use [C824](Yin_C_A0824_v1.md#statement) with ambient division ring \(eD_J e\), coefficient ring \(E'\), generator \(u\) and the indicated normalized corner trace.
In (8) the coefficients lie in \(E'\), so each sum has exactly the displayed first term in lowest degree.
Consequently (9) is \(\operatorname{in}c\).
The child bounds give integer lower bounds on its ordinary logarithm since \(\ell_e(z_c)\ge-H_e(z_c^{-1})\).
The leaf estimates and C824 now bound (5) for \(b\), uniformly over this piece.
Use the worst of the bounds for the pieces and the finite abelianization case.
This proves soundness without any prescribed quotient of the marked group.

### Existence of certificates near a marking

Fix a point of \(K_f\).
At this marking let \(N\) be the union of the finitely generated subgroups with finite abelianization, \(Q=W/N\) and \(E=eD_N e\).
By [C823](Yin_C_A0823_v1.md#the-normal-subgroup-and-the-bounded-row), the union is directed, \(Q\) is locally indicable and \(D_N\) has the indicated matrix coordinates over \(E\).
In \(eD_W e\) the ring of finite sums of \(e c g e\), \(c\in D_N,\ g\in W\), is an actual crossed product \(E*Q\) by the lifting argument in [C823](Yin_C_A0823_v1.md#a-rank-comparison-on-the-quotient).
In particular every degree has a nonzero term, and every nonzero term in one degree is a unit homogeneous for this crossed product.
Any lift \(g\) of its degree suffices to write it as \(e c g e\), by absorbing the difference of lifts into \(c\).

Every finite list of these terms admits the finite descriptions in the rules.
Indeed each expression for a coefficient uses finitely many elements of \(N\), and we can include those and the finitely many required conjugates of \(P_0\) together in some \(P\) from the directed union.
Choose words in a generating tuple of \(P\) starting with \(h_0\), and record finitely many spanning relators and the conjugate identities.
The conditions hold locally by the word and table checks.
In particular a single nonzero term has a certificate near this point.

Write \(F_H\subseteq eD_W e\) for the division ring generated by \(E*H\) for \(H\le Q\).
For every corner expression with nonzero value \(a\in F_Q\) we prove local existence of a certificate by induction on the least tree of \(a\) in the homogeneous units of \(E*Q\).
Use the [complexity and source rules of JZLA20](../audits/literature/JZLA20/Yin_U001.md#rational-complexity), including Lemmas 4.1–4.3 and Theorem 4.4, as in [C814](Yin_C_A0814_v1.md#descent-on-a-minimal-expression).
The inverse operation returns zero at a zero argument.
The well-order and least tree concern the value at this one point.
No algorithm for finding such a minimum is used.

Strip a right homogeneous unit \(v\) from a minimizing expression to obtain a primitive minimizing \(\beta\) as in (7).
Multiplication by the unit leaves minimum complexity unchanged by multiplying back.
Write \(H\le Q\) for the image of the source of \(\beta\).
Then \(H\) is finitely generated and \(\beta\) uses homogeneous units over \(H\).
Its tree remains minimal over \(H\) because the expression is available there and every expression over \(H\) retains its tree over \(Q\).
If \(H=1\), then \(a\) is a single nonzero homogeneous term and the first rule suffices.
Otherwise write \(\beta\) with actual nonzero inverse inputs.
A zero subexpression may be deleted at the first surviving sum, and any zero factor or failed inverse propagates zero until one meets such a sum.
The strict decrease rules for sums and products in a minimizing expression exclude such deletions.
Every inverse input has strictly smaller tree than the output.
Choose \(g_j\) lifting generators of \(H\), nonzero terms on those lifts, and represent every term in \(\beta\) with its group word on these lifts.

Consider now the compact space of nonzero ordered abelian quotient signs of \(H\) on these generators.
These are exactly the signs in the rule with all the true relators of \(H\) required to have sign zero.
For one such quotient \(\psi:H\to\Lambda\) put \(K_0=\ker\psi\).
The ordered image is finitely generated free abelian.
The sums of terms with coefficients in \(F_{K_0}\) and representatives of the degrees in \(\Lambda\) form a crossed product inside \(F_H\).
Indeed homogeneous units normalize \(F_{K_0}\), and distinct cosets are independent there.
To see the latter point, use the preimage \(W_0\) of \(K_0\) in \(W\).
The ring \(F_{K_0}\) lies in \(e U_{W_0}e\), since subgroup inclusion preserves full corner inverses.
Coefficients times representatives have the form of affiliated coefficients over \(W_0\) times lifts of the distinct cosets.
One common left multiplier \((1+\sum_i a_i a_i^*)^{-1/2}\) makes all those coefficients \(a_i\) bounded.
The resulting Fourier supports are disjoint, and the multiplier is an affiliated unit.

For \(\Lambda\cong\mathbb Z^s\) the box dimension argument of [C514](Yin_C_A0514_v1.md#orders-of-the-degrees) gives common left multiples.
The spaces of left multiples of two given nonzero sums by boxes of side \(n\) both have left dimension \(n^s\) inside a space of dimension at most \((n+C)^s\) for fixed \(C\).
Thus the fractions form a division ring and give all of \(F_H\).
Choose equations (8) for all the specified occurrences.
The coefficients in \(F_{K_0}\) are rational expressions in homogeneous terms on words of sign zero.
Choose those words and also the representatives in both sums on the tuple of lifts, using the freedom of choice above.
This makes all conditions on degrees finite.

For these equations one epimorphism of \(H\) onto \(\mathbb Z\) kills \(K_0\) and realizes all the indicated strict inequalities.
Indeed the finite list of positive differences in \(\Lambda\) has convex hull missing zero by the rational barycentric-coordinate argument of C514.
A rational separating functional gives the epimorphism after clearing and removing common factors.
With no comparisons choose a primitive coordinate.
Thus \(z_c\) in (9) is the first homogeneous term for that cyclic quotient at the chosen point.
For this quotient with kernel \(K_1\), the same fraction argument realizes \(F_H\) inside the skew Laurent series over the division ring \(F_{K_1}\), since common denominators test equality in both rings.

By [JZLA20, Proposition 5.1](../audits/literature/JZLA20/Yin_U001.md#key-induction) all these terms have strictly smaller least tree over \(Q\) than \(a\).
In detail, the proposition applies with regular coefficient ring \(F_{K_1}\) and ambient skew Laurent series ring, whose division closure for \(E*H\) is the fraction ring just identified.
For the inverse inputs the weak bound by their own smaller trees suffices.
For the output, equality for a term would force every minimizing expression into the rational expressions over the kernel times one homogeneous lift.
Theorem 4.4(iii) would then put the projected source of \(\beta\) in \(K_1\), contradicting its image \(H\).
Passing from \(H\) to \(Q\) cannot increase the minimum tree.
This is [the strict comparison of C513](Yin_C_A0513_v1.md#the-rank-reduction) for the crossed product here.

Use induction for each child \(z_c\).
This gives the required checks and child bounds on a neighborhood of the chosen point, with finite sign conditions around the chosen order.
Cover the compact space of signs for \(H\) by finitely many such pieces.
Only finitely many relators of \(H\) are needed to force this cover among all signs of the free exponent lattice.
Indeed the complement of the union of pieces is compact and is covered by conditions saying that some true relator of \(H\) has nonzero sign.
Retain a finite subcover.
The corresponding words in \(W\) lie in \(N\).

Now choose a single \(P\) containing these finitely many relator values and the elements needed for all coefficient descriptions, conjugates and auxiliary terms in the finitely many pieces.
Rewriting the descriptions over this \(P\) preserves the equalities at the chosen point.
If a child uses an earlier expression for its input, require equality with the rewritten (9) by the table.
Take a common smaller clopen neighborhood on which all these checks and child domains persist.
Every integer-valued character of the enlarged \(J\) kills \(P\), so its signs on the \(g_j\) still satisfy the finite conditions giving the cover whenever the character is nonzero.
If there are no nonzero such characters, the separate test on \(J\) applies.
This proves local existence of a certificate.
Only the fixed marking used the quotient \(Q\).
The neighboring markings need not have the same normal subgroup or quotient.

### The matrix estimate and finite search

On \(K_f\) use the finitely many branches of [C823, (2)](Yin_C_A0823_v1.md#a-bounded-compression-of-the-original-matrix) for the compressed \(U_m^* X U_n\).
Rank zero gives logarithm zero.
For rank \(a/L>0\) select a full \(a\)-square corner minor \(T\).
Elimination over the division corner gives expressions for the entries of \(T^{-1}\), with a finite choice of pivot branches.
These branches and zero entries are decided by the finite table operations above.
Each compressed entry is a sum of rational multiples of terms \(e g e\), by the two corner supports of the row and its adjoint.
Hence at every marking the entries of \(T^{-1}\) lie in \(F_Q\) for the quotient at that marking.
For nonzero entries take finite covers by the local certificates just proved.
Use [C824, (2)](Yin_C_A0824_v1.md#products-sums-and-full-pivots) to bound \(H_e(T^{-1})\) by adding the embedded entries.

With \(Z=T+(1-e)I_a\), one has \(H(Z^{-1})=H_e(T^{-1})/L\).
Take an integer \(c\ge1\) bounding \(\|U\|^2\) from the formal coefficients.
Using \(b\) for the positive small singular-value count of C823 gives
\[
   -\mathcal P_W(X)\le\int_0^1 b_X(t)\,\frac{dt}{t}
                \le\int_0^c b_Z(t)\,\frac{dt}{t}
                \le H(Z^{-1})+a\log c .
\]
The last inequality uses injectivity of \(Z\) and spectral integration.
Use \(c\) for \(\log c\) and take the worst branch, rounding up.

Enumerate all finite proposed certificates and dovetail their checks as in [C816](Yin_C_A0816_v1.md#existence-and-extraction-of-finite-certificates).
Use finite descriptions by word and table cylinders for domains and by finite sign conditions for the order pieces.
An empty domain is certified by covering it with forbidden patterns.
Each required implication or covering of domains reduces to such an emptiness check on the closed failure set.
The sign cover likewise uses the closed conditions on exponent signs and the **finite** list of zero-sign words supplied by the certificate.
A finite covering by enumerated forbidden patterns is decidable once the proposed patterns are listed, by checking the finite coordinate alphabets involved.
The checks of formulas, sizes, spanning and integer costs are finite.
Neither least trees nor the construction of \(N\) need to be verified in this enumeration.
They were used only to show that some finite certificate exists.
Compactness gives finite witnesses to every required emptiness in such a certificate.
Thus the search terminates.

Retain the tests of (6) in the certificate, including for each \(xx^*\) and the alternative case for \(J\), and every test label used in a forbidden pattern of the finite checks.
For a marking satisfying the hypotheses of part 1 and just the retained tests, take its actual rank table.
It obeys the unconditional requirements and avoids every retained forbidden pattern.
Consequently all the verified domain and equality checks hold there.
Apply the soundness rules by induction on the finite certificate and then the matrix estimate.
This gives (3) without assuming the other tests.

For part 3, if (4) were impossible, each test would have some integer loss bound holding eventually whenever applicable.
Otherwise take successive applicable indices with losses tending to infinity.
Choosing these bounds separately defines \(f\).
The finite list for \(X\) passes on a common tail, contradicting (3).

### The class with a complex rank bound

Take \(G\in\mathcal C_L\) and restrict to the subgroup generated by the finite support of the input matrix.
Adjoin \(B\) by free product and include its indicated generators in the marking.
Use the row of [C823, (4)](Yin_C_A0823_v1.md#a-row-in-a-fixed-free-factor) and the cyclic power relators on the three generators for \(L>1\).
For \(L=1\) use \(e=U=1\) and the empty tuple.
This enlarged group remains in \(\mathcal C_L\) by [C820](Yin_C_A0820_v1.md#decision-reviewed-coproduct-ranks).
Every tested subgroup contains \(B\) and inherits the complex rank bound by right cosets.
Each finite subgroup order divides \(L\) by its averaging projection.
The copy of \(B\) forces equality of the least common multiple with \(L\), also for \(L=1\).

Under the individual hypothesis take \(f\) large enough separately for every applicable test at this one enlarged marking.
Then (3) gives the finite logarithm for the input, whose spectral law did not change.
For the uniform hypothesis use the given loss function on the size and formal absolute coefficient sum of \(Y\), since evaluation can only decrease that sum.
For given size and sum bound use the finitely many templates with a separate new letter for each signed occurrence of a group element in a matrix entry, allowing coincidences in evaluation.
Take the largest computed bound, including zero for a zero matrix.
This proves the promised uniform reduction.
The converses follow by restriction.

## Current assessment

[Selected decision](#decision-reviewed-prescribed-denominator)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-16T19:19 |
| status | open |
| reason | The table realization, finite witnesses for the degree conditions, logarithmic estimates and the two class reductions await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite tests and effective bounds, compactness, sequence transfer and the individual and uniform questions for a complex rank denominator. |
| argument | [Argument](#argument) | The full proof from the compact space through the graded argument, finite search and fixed free factor. |
| dependency | [C823](Yin_C_A0823_v1.md#decision-reviewed-bounded-row) | The bounded row, directed union, comparison over the rationals, spectral estimate and fixed free factor. |
| dependency | [C824](Yin_C_A0824_v1.md#decision-reviewed-graded-logarithm) | Quantitative operations and control of both logarithmic parts in the graded corner. |
| dependency | [C816](Yin_C_A0816_v1.md#decision-reviewed-finite-logarithmic-tests) | Moment enumeration, finite certificates and keeping the labels of the tests. |
| dependency | [C814](Yin_C_A0814_v1.md#decision-reviewed-rank-comparison) | Faithful realization, full pivots, compactness and least trees in crossed products. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic units, reciprocal spectral laws and matrix normalization. |
| dependency | [C514](Yin_C_A0514_v1.md#decision-reviewed-uniform-indicable) | Orders of degrees, left multiples and finite comparison by a cyclic character. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | The source normalization and strict decrease of the homogeneous terms of a primitive expression. |
| dependency | [JZLA20](../audits/literature/JZLA20/Yin_U001.md#rational-complexity) | Lemmas 4.1–4.3, Theorem 4.4 and [Proposition 5.1](../audits/literature/JZLA20/Yin_U001.md#key-induction) over a skew Laurent series division ring. |
| dependency | [Hun74](../literature/pdf/Hun74.pdf#page=102) | Theorem II.2.1 for the cyclic quotient and the exponent lattice. |
| dependency | [C820](Yin_C_A0820_v1.md#decision-reviewed-coproduct-ranks) | The complex rank bound on free products. |

### Decision reviewed-prescribed-denominator

| Field | Value |
| --- | --- |
| date | 2026-12-16T19:24 |
| status | proved |
| reason | Full table rank and the bounded row recover actual rank on the subgroups. A finite set of relations controls all relevant orders of the degrees. The estimates for the whole leading terms and their inverses then give a finite search for logarithmic bounds, including for singular matrices. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite tests and effective bounds, compactness, sequence transfer and the individual and uniform questions for a complex rank denominator. |
| argument | [Argument](#argument) | The full proof from the compact space through the graded argument, finite search and fixed free factor. |
| dependency | [C823](Yin_C_A0823_v1.md#decision-reviewed-bounded-row) | The bounded row, directed union, comparison over the rationals, spectral estimate and fixed free factor. |
| dependency | [C824](Yin_C_A0824_v1.md#decision-reviewed-graded-logarithm) | Quantitative operations and control of both logarithmic parts in the graded corner. |
| dependency | [C816](Yin_C_A0816_v1.md#decision-reviewed-finite-logarithmic-tests) | Moment enumeration, finite certificates and keeping the labels of the tests. |
| dependency | [C814](Yin_C_A0814_v1.md#decision-reviewed-rank-comparison) | Faithful realization, full pivots, compactness and least trees in crossed products. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic units, reciprocal spectral laws and matrix normalization. |
| dependency | [C514](Yin_C_A0514_v1.md#decision-reviewed-uniform-indicable) | Orders of degrees, left multiples and finite comparison by a cyclic character. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | The source normalization and strict decrease of the homogeneous terms of a primitive expression. |
| dependency | [JZLA20](../audits/literature/JZLA20/Yin_U001.md#rational-complexity) | Lemmas 4.1–4.3, Theorem 4.4 and [Proposition 5.1](../audits/literature/JZLA20/Yin_U001.md#key-induction) over a skew Laurent series division ring. |
| dependency | [Hun74](../literature/pdf/Hun74.pdf#page=102) | Theorem II.2.1 for the cyclic quotient and the exponent lattice. |
| dependency | [C820](Yin_C_A0820_v1.md#decision-reviewed-coproduct-ranks) | The complex rank bound on free products. |
| review | [R779](../audits/reviews/Yin_R_A0779_v1.md#finding) | All conclusions for the given row and the fixed denominator class, including the oracle computations, change of groups, and the proof of existence and soundness of finite certificates. |

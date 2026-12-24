---
author: Yin
---

# Exact rank formulas on a neighborhood from finite tests in the kernel

For a compact family of marked quotients built by tree actions, we determine the rank of one matrix from finitely many kernel ranks.
The formula also works on locally indicable quotients in a neighborhood of the family.
Only designated positive differences of kernel ranks need a lower bound.
No rank of the target matrix is assumed known.

I developed this result on 24 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract), [A0004](../tasks/Yin_T_A0004_v2.md#contract) and [A0003](../tasks/Yin_T_A0003_v3.md#contract), along [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).
It uses [C1581](Yin_C_A1581_v1.md#statement) to keep track of exact equations alongside a real limiting rank.
Compare [the approximation of C1475](Yin_C_A1475_v1.md#statement) for all locally indicable quotients.

## Statement

### Finite data

Fix finitely many group letters and scalar parameters \(z\).
Use the space of marked groups on these letters, with the topology of finite word equalities and inequalities.
Let \(\mathcal K\) be a compact set of such groups belonging to [the class \(\mathcal H\) of C1580](Yin_C_A1580_v1.md#a-class-of-groups).
Fix a positive rational \(\delta\).
Let \(X\) be a fixed finite rectangular matrix expression in the group letters, integers and parameters by arithmetic, adjoints and entries of matrix relative inverses.
Word matrices below use only sums of group words with coefficients in \(\mathbb Z[z,\bar z]\).

Take any discrete group \(G\) with \(N\lhd G\) and a marking in \(G\).
Use \(Q\) for the marked subgroup generated in \(G/N\).
Require \(Q\) locally indicable.
One may restrict \(G\) to its preimage.
Use arbitrary complex parameter values, the affiliated operators of left group von Neumann algebras and regular ranks \(r\) with traces summed on matrix diagonals.
Use a test word matrix if all the words in its specified presentation evaluate in \(N\), so its rank is taken over \(N\).

There exist a neighborhood \(\mathcal V\) of \(\mathcal K\), given by finitely many word patterns, a finite list \(\mathcal T\) of test word matrices and designated pairs \((D,B)\) from it with \(B\) obtained by adjoining rows to \(D\).
For \(Q\in\mathcal V\) require only
\[
           r(B)-r(D)\in\{0\}\cup[\delta,\infty)
                          \quad\text{on the used pairs}.               \tag{1}
\]
Both members must be used for a pair to be used.
Then \(r(X)\) is given by one of a specified finite list of integer linear combinations of the used ranks.
A finite rule selects the formula by word equalities in \(Q\) and equality tests between used ranks.
In particular at \(\delta=1/d\) for a positive integer \(d\), if the used ranks are in \(d^{-1}\mathbb Z\), (1) holds and \(r(X)\in d^{-1}\mathbb Z\).
The construction uses no common denominator on the whole kernel or target.

All data are computable given an enumeration of forbidden finite word patterns describing the complement of \(\mathcal K\), with the stated promise about \(\mathcal K\).
The algorithm does not have to decide membership in \(\mathcal K\) or solve the word problem of an input group.
The proof also gives finite data for testing equality of any two such matrix expressions of the same size, by taking the rank of their difference.

## Argument

### Tables retaining exact comparisons

We describe a compact space of tables.
Coordinates have finite alphabets and number only countably many.
Conditions below are imposed on all finite inputs, with failures witnessed by finite patterns.
Apart from the given forbidden patterns for \(\mathcal K\), these failures can be enumerated effectively.
We separate the tests requiring the exact marked family and the kernel gaps from the other conditions, which hold on every actual instance with locally indicable marked subgroup.

Use these coordinates and requirements.

1. Word equality defines a marked group \(Q\).
   For every tuple of words record integral linear comparisons of degrees of its letters in a totally ordered abelian group.
   Every relation on that tuple in \(Q\) must have degree zero.
   On a nontrivial tuple at least one degree must be nonzero.
   On a trivial tuple use zero degrees.
   As in [C1439](Yin_C_A1439_v1.md#table-conditions), the degrees generate a finitely generated ordered free abelian group \(\Gamma\), the image of the tuple subgroup.
   They make \(Q\) locally indicable.
2. Use all formal scalar expressions as for \(X\), called ordinary expressions, also adding auxiliary symbols specified below and closing the enlarged syntax under the same operations.
   Record equality as a congruence giving a unital ring \(V\) with positive definite involution, unitary group letters and central parameters.
   Impose the four [relative inverse equations](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions) on all matrices.
   Write \(W\) for the subring of ordinary expressions and \(A\) for the subring of **kernel expressions**, using the operations on parameters, integers and words trivial in \(Q\).
   Require no triviality of these words in \(V\).
   Conjugation by each word preserves \(A\) since all group letters are unitaries and relative inverses are unique.
3. Record the signs of all rational linear combinations of matrix ranks \(\rho\) and a constant \(1>0\).
   Impose a translation invariant total preorder compatible with positive rational multiplication, with equality given by sign zero.
   Thus after quotient by zero the values lie in an ordered rational vector space.
   The same comparison convention with integer coefficients gives the degree groups in 1.
   Impose the [normalized Sylvester axioms](../audits/literature/JZLA20/Yin_U001.md#rank-and-closures), equality of ranks on equal matrices and adjoints, and rank zero exactly on zero matrices.
   Require \(\rho(\sum b_j^*b_j)\ge\rho(b_k)\) for every finite list of scalar expressions and every \(k\).
4. For a finite nonempty list of words \(w_j\) with distinct labels in \(Q\) and \(b_j\in A\), require
   \[
                   k\,\rho\left(\sum_{j=1}^k b_j w_j\right)\ge\rho(b_l)
                                  \qquad(1\le l\le k).               \tag{2}
   \]
   For any one tuple impose (2) also for tuple words \(w_j\) of distinct degrees, now allowing \(b_j\) generated by the ordinary operations from \(A\) and the tuple words of degree zero.
   For this tuple impose [the finite compression inequalities of C1438 (2)](Yin_C_A1438_v1.md#a-finite-compression-in-a-cyclic-quotient) in the form of [C1439, condition 4](Yin_C_A1439_v1.md#table-conditions).
   Explicitly for a matrix \(Y\) on \(n\) inputs with entries sums of kernel coefficients times tuple words, let \(S\) be the displayed degree set with zero included.
   For a finite nonempty set \(P\) of distinct degrees with tuple word lifts \(g_a\), use
   \[
       |P|\rho(Y)-n|(P+S)\setminus P|\le\rho(Y[P])\le|P+S|\rho(Y),
       \qquad Y[P]_{a,b}=g_aY_{b-a}g_b^{-1},                        \tag{3}
   \]
   grouping the summands of \(Y\) by their degrees.
5. For each nontrivial tuple and each nonzero projection \(p\) given by a kernel expression, require [the leading data of C1581](Yin_C_A1581_v1.md#leading-data) in \(pVp\) with the tuple degrees.
   The subring must contain each \(p b w p\), where \(b\in A\) and \(w\) is a tuple word.
   When nonzero this has the degree of \(w\) and is its own first coefficient.
6. Finally require \(Q\in\mathcal K\) and
   \[
                    b\in A,\quad b\ne0\ \Longrightarrow\
                                        \rho(b)\ge\delta .           \tag{4}
   \]
   Use scalar kernel expressions here.

Here and below equations between matrices mean entrywise equality.
For 5 use membership bits for the subring on terms of \(V\), an order symbol and a first coefficient symbol on every term, indexed by the tuple and the written \(p\).
These first coefficients are the auxiliary scalar symbols of 2.
Generate terms in finite stages, so a first coefficient may itself occur inside a longer term.
Use the signs of all integral combinations of the order symbols and tuple degrees, with the same comparisons on tuple degrees as in 1.
The ordered group may be larger than \(\Gamma\).
Restrict the requirements to the indicated projection and membership conditions, enforcing well-definedness on equal arguments.
Order and first coefficient symbols on zero or outside the subring need no prescribed values.
Check invertibility of a corner element by the two products with its relative inverse being \(p\), since a corner unit has that relative inverse in the entire ring.
This makes the inverse rule a condition on finitely many coordinates.
All the subring, order and leading conditions are thus given by forbidden finite patterns.
No enumeration of infinite formal series is needed.

### Filling a table from a group

At an actual instance use its own equality and ranks.
The matrix rank of a scalar sum of squares is at least that of each factor by the support formula.
For (2), put \(x_j=b_j w_j\) and use the inverse square root of \(\sum x_j^* x_j\) on its support, zero elsewhere, as a common right multiplier.
As in [C1579](Yin_C_A1579_v1.md#passing-to-the-rank-quotient), it lies in the kernel algebra of affiliated operators in the first case, or the degree-zero algebra in the second.
The squared sum of the normalized operators has norm at most \(k\) and its trace is the trace of that support by orthogonality.
Here the squared sum means the squared absolute value of the sum.
That support has trace at least the rank of each \(b_l\), proving (2).
For the second assertion and (3), take any epimorphism of the nontrivial tuple subgroup onto the integers, using the circle action on the affiliated preimage group.
Apply C1438 (2), which needs no rank grid.
For the trivial tuple (3) is immediate.
Ranks and units are unchanged under [subgroup inclusion](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients).

For 5 use the circle action in the preimage corner, with [the data obtained in C1581](Yin_C_A1581_v1.md#obtaining-the-rules-from-an-action).
The prescribed \(p b w p\) are homogeneous.
At an actual instance one can interpret all the additional symbols recursively in the full affiliated ring, using arbitrary defaults on invalid inputs.
Restrict the membership and other relations to the resulting term ring.
An inverse required by a unit test is in that ring by relative inversion.
Thus conditions 1–5 always hold, independently of condition 6.

### The two ranks of an allowed table

Now impose all conditions.
The rank \(\rho\) takes values between zero and the smaller matrix size.
For any bounded value \(a\) use the real number
\[
                  \operatorname{st}(a)=\sup\{q\in\mathbb Q:q\le a\}.
\]
It is additive and weakly order preserving by rational approximation.
Then \(s=\operatorname{st}\rho\) is a real Sylvester rank.
The original \(\rho\) need not be real.
It is faithful, so \(V\) and its nonzero corners are stably finite.
Indeed a square matrix with a one-sided inverse has full rank, and the missing identity has defect an idempotent of rank zero by the complementary support decomposition.
In detail, for \(XY=I\) the idempotent \(YX\) also has full rank by the product inequalities and \(X(YX)Y=I\).
The ranks of complementary idempotents add to the size by the rectangular equivalence of their block diagonal with the identity.
Use the same argument with the corner identity.

The ideal of scalar \(s\)-rank zero gives a quotient \(V_0\) with faithful real rank by the [entrywise argument of C814](Yin_C_A0814_v1.md#realizing-full-matrices-by-units).
The quotient inherits the involution and the relative inverse equations, with positive definiteness by the inequality on sums of squares.
Thus square matrices of full rank in a corner have inverses there, since the two defects of a relative inverse have zero rank.
Condition (4) makes \(s\) faithful on \(A\), with strict inclusions of principal right ideals giving projection increments of rank at least \(\delta\).
By [the finite length argument in C399 v4](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures), \(A\) is semisimple Artinian.
Indeed the range projections of comparable principal ideals are ordered and their difference is a projection in \(A\).
Chains have length at most \(1/\delta\), and the regular module splits into a finite sum of simple summands by splitting proper principal summands until none remain.

Let \(B\) be generated by \(A\) and the marked letters with inverses.
The conjugations and kernel words give a crossed product \(A*Q\) in \(V\) and in \(V_0\), since (2) makes every nontrivial sum over distinct labels nonzero even for \(s\).
Use [the orbit coordinates of C1436](Yin_C_A1436_v1.md#matrix-units-on-an-orbit) as in [C1439](Yin_C_A1439_v1.md#corners-of-a-formal-table).
On each orbit choose a minimal projection \(p\) of a representative simple block of \(A\), with stabilizer \(L\le Q\) of that block.
Write \(F=pAp\), \(c=s(p)>0\).
Then \(pBp=F*L\), and the orbit component of \(B\) is a full matrix ring over that corner.
These identifications preserve rank by the two factorizations using the matrix units, with the unnormalized rank of \(p\) as weight.

### Division in the two rings

For \(F*L\) in \(p V_0 p\) use the normalized rank \(s/c\).
For a nontrivial finitely generated subgroup \(H\le L\) use a tuple generating it, with the degrees supplied in 1.
The box argument of [C1438 (3)](Yin_C_A1438_v1.md#boxes-in-the-ordered-image) applies to \(s\) by (3) and standard parts.
For clarity, the homogeneous lifts in the corner are kernel coefficients times tuple words.
Changing the representatives in \(Y[P]\) to corner lifts preserves the rank, by the two block multiplications of [C1439](Yin_C_A1439_v1.md#corners-of-a-formal-table).
Dividing by \(c|P|\) gives the error at most \(n|(P+S)\setminus P|/(c|P|)\).
The same tuple and comparisons apply to the transverse compression for the kernel of any epimorphism \(\Gamma\to\mathbb Z\).
The box limit in that kernel and then the interval limit in the remaining coordinate give natural extension in this cyclic direction.
Thus [C814](Yin_C_A0814_v1.md#statement) gives integrality and maximality, also on each subgroup by restriction, since the argument applies on every nontrivial finitely generated subgroup.
The trivial subgroup is already over \(F\).

The division closure \(D\) in \(p V_0 p\) is a division ring by the bordered rank calculation of C814.
A nonzero scalar in that closure has integer normalized rank, hence full rank there.
For the tuple map \(\pi:H\to\Gamma\), the division subring \(D_{\ker\pi}\) is represented by expressions in \(A\) and tuple words of degree zero.
Indeed the inversion of a unit in the quotient corner can be represented by the relative inverse of a lift.
Multiplication by a homogeneous corner lift gives a coefficient of the same kind times a tuple word of the prescribed degree.
Thus (2) at distinct degrees gives independence over \(D_{\ker\pi}\), since every nonzero such product has \(s\)-rank \(c\).

Use \(L\in\mathcal H\) by [subgroup closure in C1580](Yin_C_A1580_v1.md#subgroups-and-products).
The partial leading data in 5 apply to each such tuple in \(pVp\) and give the prescribed values on the homogeneous units of \(F*H\).
[C1581](Yin_C_A1581_v1.md#extending-an-evaluation) gives an embedding of \(D\) into \(pVp\) extending the original map.
It is a section on \(D\) of the quotient map, by uniqueness on rational expressions.
Crucially we now have actual units in \(pVp\), even though a full \(s\)-rank alone would have given only units modulo the ideal.

The image of \(D\) lies in \(pWp\) by taking rational expressions and using relative inverses.
It is closed under the involution since \(pBp\) is, by taking the adjoint of each expression.
Reassembling the full matrix rings over these division rings gives \(W\) itself, as in [C1439](Yin_C_A1439_v1.md#corners-of-a-formal-table).
Indeed the reassembled subring is generated by \(B\) and the images of the division rings, hence is closed under adjoints even for nonunitary matrix coordinates.
It is semisimple with positive definite involution, so its matrices have the same relative inverses as in \(V\) by uniqueness.
This contains all ordinary expressions, and the reverse inclusion was just proved.
For every matrix of ordinary expressions,
\[
                     \rho(X)=\sum_j n_j\,\rho(p_j),                  \tag{5}
\]
where \(j\) indexes the orbits and \(n_j\) is the integer division rank in those coordinates.
This holds for the original ordered rank by elimination, with one copy of \(p_j\) per unit diagonal place.

### Finite selection using the kernel alone

Keep only word equalities in \(Q\) and equalities of kernel expressions as the data for selecting a formula.
Two allowed tables agreeing there have canonically identified \(A\) and \(B\).
Use the same word representatives in both.
Indeed the products of word lifts, their conjugations on \(A\) and all twist factors are fixed by these data, since a trivial-label word itself is a kernel expression.
Use identical matrix units and projection terms \(p_j\).
The uniqueness assertion of C1581 identifies the corresponding \(D\)'s over their crossed products.
This identifies the reassembled rings over \(B\), preserving involution since they are generated using rational operations on \(B\), and hence preserving all ordinary expressions and relative inverses.
Thus (5) with the same integers and the same projection terms holds throughout this set of tables, though the values of \(\rho(p_j)\) can vary.

We give the finite search explicitly.
Include validity of each kernel word whenever using a kernel expression in a condition.
This turns the retained data into finite-alphabet coordinates, using an invalid symbol when necessary.
For any particular complete choice of retained data realized by an allowed table, the formula (5) just obtained is a finite condition on the whole table, since the rank comparisons are coordinates.
Its validity, with the validity of the indicated kernel terms, holds on an entire neighborhood specified by finitely many of the retained coordinates within the allowed tables.
Otherwise a sequence of counterexamples agreeing on longer initial lists of retained coordinates would have a coordinatewise convergent subsequence, by successive selection on finite alphabets and diagonalization.
Its limit would be an allowed counterexample with the same complete retained data.

By the same compactness argument finitely many such neighborhoods with formulas cover all allowed tables.
Each formula is required on its entire neighborhood, even where neighborhoods overlap.
This cover and the implications already follow from finitely many of the forbidden patterns.
Indeed failure of the finite cover or a failure of any one implication is a closed finite condition, and a sequence of failures satisfying longer initial lists of requirements would again give a prohibited complete table.
One may include the empty family for inconsistent requirements.

Enumerate candidate covers by retained coordinates with integer formulas on ranks of kernel expressions.
Require validity of all terms in each formula on its neighborhood.
Dovetail these candidates with finite initial lists of the forbidden patterns.
Check the cover and every implication on all truth assignments to the finite coordinates involved that avoid the patterns so far.
The preceding argument proves termination given the stated enumeration.
Without effectiveness the same argument gives the finite data.
For the neighborhood \(\mathcal V\) use the exclusion of just the finitely many forbidden patterns for \(\mathcal K\) in this search.
Use the finitely many scalar kernel tests (4) whose instances were required.
For an actual group with \(Q\in\mathcal V\) passing those tests when valid, the table constructed above satisfies every condition needed by the finite verification.
Select the first matching formula.

### Replacing the terms by word matrices

For each kernel expression \(b\) used in a gap, equality or formula, use [the graph system of C516](Yin_C_A0516_v1.md#a-single-graph-for-both-tails).
For an equality use the difference of the two expressions.
There is an ordinary word matrix \(D\) over the given kernel words and parameters with designated output selector \(J\), such that
\[
                        r(b)=r\binom{D}{J}-r(D).
\]
This follows from the affiliated image of the graph and its output, as in [C1577 (4)](Yin_C_A1577_v1.md#tests-without-relative-inverses).
The same calculation works on matrix expressions.
Validity of the original kernel words is a separate finite word condition.
Whenever valid, both constructed matrices are used, so (1) on the pairs for (4) suffices even if additional pairs are used elsewhere.
Each equality test on expressions is now an equality of ranks.
Substituting the differences into the selected formula proves the assertion, including its grid consequence.

## Current assessment

[Selected decision](#decision-reviewed-exact-kernel-tests)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T05:07 |
| status | open |
| reason | The abstract leading tables, uniqueness on fixed kernel data and finite search await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Local rank gaps on a finite list, exact integer linear formulas, selection by kernel tests and effectiveness near a compact family. |
| argument | [Argument](#argument) | Finite-alphabet conditions, realization on actual groups, two ranks, division in both rings, compact selection, algorithm and kernel matrices. |
| dependency | [C1580](Yin_C_A1580_v1.md#decision-reviewed-tree-evaluations) | The group hierarchy and subgroup closure. |
| dependency | [C1581](Yin_C_A1581_v1.md#decision-reviewed-partial-leading-data) | Leading data realized at actual sites, extension to the ring of exact equations and uniqueness over the crossed product. |
| dependency | [C1439](Yin_C_A1439_v1.md#table-conditions) | Group and kernel syntax, compression representatives and the matrix algebra at each orbit. |
| dependency | [JZ19 U1](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions) | Regularity, relative inverse equations and positive definite involution. |
| dependency | [JZLA20 U1](../audits/literature/JZLA20/Yin_U001.md#rank-and-closures) | Normalized rank axioms imposed by comparison coordinates. |
| dependency | [C1438](Yin_C_A1438_v1.md#a-finite-compression-in-a-cyclic-quotient) | Finite inequalities at a group and the two limits of boxes for natural extension. |
| dependency | [C1579](Yin_C_A1579_v1.md#decision-reviewed-upper-bound-transfer) | Lower rank estimate on sums of operators of distinct labels or degrees. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Subgroup ranks and reflection of units. |
| dependency | [C814](Yin_C_A0814_v1.md#statement) | Rank quotient, integer values and maximality under the cyclic conditions, and the bordered rank argument. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) | Finite length from a lower bound on projection increments. |
| dependency | [C1436](Yin_C_A1436_v1.md#matrix-units-on-an-orbit) | Orbits of blocks and matrix coordinates. |
| dependency | [C516](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | Finite graph equations in the original coefficients. |
| dependency | [C1577](Yin_C_A1577_v1.md#decision-reviewed-free-coefficient-tests) | Output selector rank identity for a regular expression. |

### Decision reviewed-exact-kernel-tests

| Field | Value |
| --- | --- |
| date | 2026-12-24T05:11 |
| status | proved |
| reason | I accept the proof of exact rank formulas by finite tables. The subring of ordinary expressions is determined by the complete kernel equalities and quotient labels, and the rank comparison coordinates preserve the identities before taking standard parts. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Local rank gaps on a finite list, exact integer linear formulas, selection by kernel tests and effectiveness near a compact family. |
| argument | [Argument](#argument) | Finite-alphabet conditions, realization on actual groups, two ranks, division in both rings, compact selection, algorithm and kernel matrices. |
| dependency | [C1580](Yin_C_A1580_v1.md#decision-reviewed-tree-evaluations) | The group hierarchy and subgroup closure. |
| dependency | [C1581](Yin_C_A1581_v1.md#decision-reviewed-partial-leading-data) | Leading data realized at actual sites, extension to the ring of exact equations and uniqueness over the crossed product. |
| dependency | [C1439](Yin_C_A1439_v1.md#table-conditions) | Group and kernel syntax, compression representatives and the matrix algebra at each orbit. |
| dependency | [JZ19 U1](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions) | Regularity, relative inverse equations and positive definite involution. |
| dependency | [JZLA20 U1](../audits/literature/JZLA20/Yin_U001.md#rank-and-closures) | Normalized rank axioms imposed by comparison coordinates. |
| dependency | [C1438](Yin_C_A1438_v1.md#a-finite-compression-in-a-cyclic-quotient) | Finite inequalities at a group and the two limits of boxes for natural extension. |
| dependency | [C1579](Yin_C_A1579_v1.md#decision-reviewed-upper-bound-transfer) | Lower rank estimate on sums of operators of distinct labels or degrees. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Subgroup ranks and reflection of units. |
| dependency | [C814](Yin_C_A0814_v1.md#statement) | Rank quotient, integer values and maximality under the cyclic conditions, and the bordered rank argument. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) | Finite length from a lower bound on projection increments. |
| dependency | [C1436](Yin_C_A1436_v1.md#matrix-units-on-an-orbit) | Orbits of blocks and matrix coordinates. |
| dependency | [C516](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | Finite graph equations in the original coefficients. |
| dependency | [C1577](Yin_C_A1577_v1.md#decision-reviewed-free-coefficient-tests) | Output selector rank identity for a regular expression. |
| review | [R1542](../audits/reviews/Yin_R_A1542_v1.md#finding) | Independent inspection of the full statement and argument, including group realization, the two ordered ranks, selection, termination and the thirteen direct interfaces. |

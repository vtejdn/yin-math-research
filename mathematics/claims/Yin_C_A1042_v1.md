---
author: Yin
---

# Minimal complex lifts of a tracial rank and the orbit of the original lift

A comparison of all scalar extensions requires both copies of a scalar, one in the original completed regular ring and one in the new field.
The prime ideals describing their relations give actual ranks over the original algebra with complex coefficients.
The original rank itself is minimal.
For a countable original algebra, its coefficient orbit gives every minimal extreme lift, and one orbit point at a time suffices for exact matching on a countable field of coefficients.

## Statement

### The space of lifts

Let \(M\) be a von Neumann algebra with a faithful normal tracial state, \(R\subseteq M\) a unital star subring containing \(\mathbb Q\).
Use the tracial rank \(r\) on \(L^0(M)\) with sums on matrix diagonals.
Let \(D\) be the actual star-regular closure of \(R\) there and \(E\) its closure for the distance \(r(a-b)\).
Suppose
\[
                          F=Z(E)=E\cap\mathbb C ,
\]
as holds if \(R\) generates the factor \(M\).
Set
\[
 B=F\otimes_{\mathbb Q}\mathbb C,\qquad
 X=\operatorname{Spec}B,\qquad
 T=R\otimes_{\mathbb Q}\mathbb C,\qquad
 S=E\otimes_{\mathbb Q}\mathbb C=E\otimes_F B.
\]
Use the constructible topology on \(X\).
The tensor products are **formal** even if multiplication in \(L^0(M)\) has a kernel on them.
Let \(\mathcal L\) be all normalized Sylvester matrix ranks on \(T\) restricting to \(r|_R\), with pointwise order and convergence.
Write \(r_{\mathbb C}\in\mathcal L\) for the actual rank from multiplication.
For \(\gamma\in\operatorname{Aut}(\mathbb C)\) let
\[
                    r^\gamma(V)
                         =r_{\mathbb C}((\mathrm{id}\otimes\gamma^{-1})V).
\]

1. Restriction from **all** normalized ranks on \(S\) gives an affine homeomorphism and order isomorphism onto \(\mathcal L\).
   The latter is a closed face in the full rank space on \(T\).
   Write \(\widehat\rho\) for the unique lift to \(S\).
   The probability and integral rank of [C1034](Yin_C_A1034_v1.md#statement) give
   \[
        \mu_\rho(D(b))=\lim_l\widehat\rho(b^l),\qquad
        P\rho=\int_X s_{\mathfrak p}\,d\mu_\rho(\mathfrak p)\ \le\ \rho ,
                                                                    \tag{1}
   \]
   where \(b\in B\) and \(s_{\mathfrak p}\) is the restricted residue rank at \(\mathfrak p\).
   The image of \(P\) is a closed face affinely homeomorphic to all regular probabilities on \(X\).
   It consists of the ranks with \(\widehat\rho(b^2)=\widehat\rho(b)\) for all \(b\in B\).
   It is also the closed convex hull of the \(r^\gamma\).
   Its extreme points are the \(s_{\mathfrak p}\), exactly the closure of the orbit of \(r_{\mathbb C}\).
   Every extreme point of \(\mathcal L\) has \(\mu_\rho\) a unit mass.
2. Every \(r^\gamma\) is minimal in \(\mathcal L\) and extreme even in the full rank space.
   In particular the actual lift is minimal.
   For every \(\mathfrak p\in X\) and every **countable list of matrices** over \(T\), some single \(r^\gamma\) agrees with \(s_{\mathfrak p}\) on the whole list.

### Countable center

Suppose \(F\) is countable, as holds when \(R\) is countable.
Then the following additional statements hold.

3. The minimal extreme points of \(\mathcal L\) are precisely the \(r^\gamma\).
   They are indexed without repetition by embeddings \(F\hookrightarrow\mathbb C\), using \(\gamma|_F\).
   For every \(\rho\in\mathcal L\),
   \[
            P\rho(V)=\sup\{\eta(V):\eta\le\rho,\,
                                   \eta\text{ minimal in }\mathcal L\}       \tag{2}
   \]
   and one sequence of such \(\eta\) converges to \(P\rho\) on all matrices.
   The face in part 1 is the sequential closure of the minimal ranks.
4. For every \(\mathfrak p\) and subfield \(k\subseteq\mathbb C\) of cardinality strictly below that of \(\mathbb C\), there is a single \(\gamma\) with
   \[
                  r^\gamma\le s_{\mathfrak p}\quad\text{on }T,\qquad
                  r^\gamma=s_{\mathfrak p}\quad\text{on }R\otimes_{\mathbb Q} k .
                                                                    \tag{3}
   \]
   Every extreme \(\rho\in\mathcal L\) dominates a member of this orbit, with the equality in (3) for \(P\rho\).
   In particular, if some extreme \(\rho\) has only integer values on matrices, then \(\rho=s_{\mathfrak p}\) for some \(\mathfrak p\).

For a discrete ICC group take \(R=\mathbb Q G\) in the left regular representation, so \(T=\mathbb C G\).
Here \(F=F(G)\) of [C1025](Yin_C_A1025_v1.md#statement), and the smallest ranks in the sense of minimal extreme points for countable \(G\) are precisely the stated conjugates of the canonical rank.
No coefficient automorphism is required to preserve the involution.
There is no assertion of a least element or of automatic integrality of the canonical rank.

## Argument

### Passing to the two scalar fields

By [C1024](Yin_C_A1024_v1.md#the-initial-ring-and-its-extensions), \(E\) is simple regular and complete for a faithful rank.
It has a unique normalized rank by [C1023](Yin_C_A1023_v1.md#statement) with the unchanged field.
The map \(R\to D\) is epic by [Jaikin-Zapirain, Proposition 6.1](../audits/literature/JZ19/Yin_U001.md#epic-rank-linearization).
Apply [C1040](Yin_C_A1040_v1.md#arbitrary-other-factors) with the canonical tensor maps and second algebra \(\mathbb C\) over \(\mathbb Q\).
This gives the homeomorphism and order assertion because every rank on \(S\) has the prescribed restriction to \(E\).

The rank \(r|_R\) is extreme.
Indeed the image of the ranks on \(D\) is a face by [C1040](Yin_C_A1040_v1.md#a-closed-face-given-by-finite-equations).
Any convex decomposition of \(r|_R\) thus lifts uniquely to one of \(r|_D\).
Each summand with positive weight \(a\) is bounded by \(r/a\) on all matrices.
The difference of its values at two matrices is bounded in absolute value by the summand's rank of their difference.
So each extends by continuity from \(D\) to \(E\), where all rank axioms persist and uniqueness forces each extension to equal \(r\).
This proves extremality and shows that \(\mathcal L\) is a closed face by restriction.
Transporting [C1034](Yin_C_A1034_v1.md#statement) and [C1035](Yin_C_A1035_v1.md#statement) proves the measure and order assertions in (1), including the closed face and its extreme points.
Here \(D(b)\) in (1) means the principal open, independent of the notation \(D\) for the ring.

For a coefficient automorphism \(\gamma\), define
\[
            \mathfrak m_\gamma=\ker\big(B\to\mathbb C,\,
                              f\otimes z\mapsto\gamma(f)z\big).
\]
The map is onto, and the lift of \(r^\gamma\) defined by \(e\otimes z\mapsto e\gamma^{-1}(z)\) in \(L^0(M)\) has scalar ranks zero on \(\mathfrak m_\gamma\) and one on its complement.
Uniqueness at those scalar values gives \(r^\gamma=s_{\mathfrak m_\gamma}\).
It is extreme in the face from C1034, hence extreme in the full space.
If \(\eta\le r^\gamma\) in \(\mathcal L\), then \(P\eta\le r^\gamma\) and the ordered coupling of C1035 starts at a maximal ideal, so its second marginal is the same unit mass.
This gives \(r^\gamma=P\eta\le\eta\), proving minimality.

### Exact matching on countably many matrices

Fix \(\mathfrak p\in X\).
The field \(\kappa(\mathfrak p)\) contains embedded copies of \(F\) and \(\mathbb C\), denoted by \(i\) and \(j\), respectively.
For an individual matrix on the list write its image as \(V(z)\), with \(V\) a polynomial matrix over \(E\) and \(z\) a finite tuple from \(\mathbb C\) in the second tensor factor.
Consider the polynomial parameter ring \(F[x]\) for this tuple.
By [the Zariski assertion of C1035](Yin_C_A1035_v1.md#sublevels-over-the-ground-field), for each rational \(a\) the condition
\[
                       r_{\mathfrak q}(V(x))\le a
\]
on \(\operatorname{Spec}(F[x])\) is cut out by polynomials over \(F\), finitely many by Noetherianity.
Evaluation at \(j(z)\) over \(i(F)\) gives the value \(s_{\mathfrak p}\) of the matrix.
Indeed the parameter residue field embeds into \(\kappa(\mathfrak p)\), so the pulled ranks are equal by C1023.
Similarly, evaluation in the actual \(\mathbb C\) at \(\gamma^{-1}(z)\) over \(F\) gives \(r^\gamma\).

Take the countable subfield \(F_0\) of \(F\) generated by all coefficients of these equations for the countable list and all rational \(a\).
Let \(k_0\subseteq\mathbb C\) be generated by all the tuples.
Embed \(i(F_0)j(k_0)\) into \(\mathbb C\) by \(\psi\) taking \(i(f)\) to \(f\) for \(f\in F_0\).
This is possible by embedding a countable transcendence basis over \(i(F_0)\) into an independent set over \(F_0\), then using algebraic closedness.
Extend the embedding \(\psi j|_{k_0}\) to an automorphism \(\gamma^{-1}\) of \(\mathbb C\).
Indeed the two countable subfields have transcendence bases of their ambient extensions in \(\mathbb C\) of the same cardinality, that of the continuum, and the isomorphism extends after matching such bases and passing to algebraic closures.
The vanishing of every chosen polynomial at the evaluated tuple is unchanged.
The rational sublevels determine each real rank exactly.

In particular each \(s_{\mathfrak p}\) is in the orbit closure, and the set of these points is compact by C1034.
Every regular probability is a limit of finite convex combinations of unit masses, by matching clopen partitions and using uniform approximation of continuous functions.
This proves the remaining two closure assertions of part 1.

### Specialization through an embedding of the center

When \(R\) is countable so is \(D\), by finite expressions using relative inverses and ring operations.
The set \(F\) is discrete in \(E\), since distinct scalars have rank distance one.
The disjoint balls of radius \(1/3\) about those scalars meet the countable dense set \(D\), proving countability.

Suppose \(F\) countable.
Then \(B\) is countably generated as a \(\mathbb C\)-algebra via its second factor.
By [C1041](Yin_C_A1041_v1.md#order-reconstruction) the minimal extreme ranks of \(S\) are exactly the residue ranks at maximal ideals.
Every maximal ideal is the kernel of evaluation over the second factor with the first factor mapped by some embedding \(F\hookrightarrow\mathbb C\).
Distinct embeddings have distinct kernels, seen by testing \(f\otimes 1-1\otimes z\).
Every embedding extends to an automorphism by the same basis argument.
Thus the corresponding ranks are exactly the indicated orbit in \(\mathcal L\).
The minimal sequence of C1041 transports by restriction.
Every minimal rank below \(\rho\) also lies below \(P\rho\) by the transported order, so convergence of this sequence proves (2) on \(T\) itself, and proves the sequential closure assertion.

To obtain (3), take \(\mathfrak p\) as above.
The vector space \(B\) over the second copy of \(\mathbb C\) has countable dimension or finite dimension.
Choose a basis of the subspace \(\mathfrak p\) over \(\mathbb C\) and enlarge \(k\) by the at most countably many second-factor coefficients in its finite tensor expressions, obtaining \(k'\) still of cardinality less than the continuum.
Embed \(i(F)j(k')\) into \(\mathbb C\) by a map \(\phi\) with \(\phi j\) the identity on \(k'\).
The same transcendence basis argument works since there is room for the countably many generators from \(F\).
Extend \(\phi i\) on \(F\) to \(\gamma\in\operatorname{Aut}(\mathbb C)\).
Then every chosen basis vector of \(\mathfrak p\) is killed by \(f\otimes z\mapsto\gamma(f)z\).
Thus \(\mathfrak p\subseteq\mathfrak m_\gamma\), giving the inequality by specialization.
On \(F\otimes_{\mathbb Q} k'\) the two kernels agree by injectivity of \(\phi\).
Field uniqueness in C1023 after restriction to the common residue field gives equality for all matrices over \(R\otimes_{\mathbb Q} k'\), proving (3).

For extreme \(\rho\), \(P\rho\) is a single \(s_{\mathfrak p}\) by (1), so (3) applies.
If \(\rho\) has integer values, [C1040](Yin_C_A1040_v1.md#arbitrary-other-factors) transfers integrality to \(\widehat\rho\).
Each scalar has rank zero or one and keeps that value on squaring by the rank inequalities.
Hence \(\rho=P\rho\).
The group assertions follow from [C1024](Yin_C_A1024_v1.md#scalar-points-and-coefficients) and [C1025](Yin_C_A1025_v1.md#one-group-and-one-auxiliary-group).

## Current assessment

[Selected decision](#decision-reviewed-minimal-lifts)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T21:56 |
| status | open |
| reason | Check the orbit statement at both cardinality levels, and the status of the canonical rank in the full order on lifts. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The closed faces, minimality, all exact matching and closure statements, the countable center conclusions and the ICC application. |
| argument | [Argument](#argument) | Epimorphism and rank density, extremality at the base, independent scalar sublevels for countable tests, specializations through one embedding and recovery of the lower rank. |
| dependency | [C1040](Yin_C_A1040_v1.md#statement) | Both face and order statements, the canonical tensor map and transfer of discreteness. |
| dependency | [JZ19](../audits/literature/JZ19/Yin_U001.md#epic-rank-linearization) | Epimorphism for the actual star-regular closure in Proposition 6.1. |
| dependency | [C1024](Yin_C_A1024_v1.md#the-initial-ring-and-its-extensions) | Rank completeness and simplicity under the center condition, including factors. |
| dependency | [C1023](Yin_C_A1023_v1.md#statement) | Rank uniqueness for every residue field and the ground field itself. |
| dependency | [C1034](Yin_C_A1034_v1.md#statement) | Integral ranks, fixed points, closed face and extreme points. |
| dependency | [C1035](Yin_C_A1035_v1.md#statement) | Closed sublevels over the center, specialization, ordered couplings and greatestness below a rank. |
| dependency | [C1041](Yin_C_A1041_v1.md#statement) | Maximal ideals, minimal sequences and order recovery at a countable center. |
| dependency | [C1025](Yin_C_A1025_v1.md#one-group-and-one-auxiliary-group) | The ICC rank field. |

### Decision reviewed-minimal-lifts

| Field | Value |
| --- | --- |
| date | 2026-12-20T22:02 |
| status | proved |
| reason | The two scalar copies encode all extensions without losing the order. The original rank is a closed point. Over a countable center every closed point arises by changing coefficients, and even an uncountable center permits exact matching of countably many tests for each residue rank. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The closed faces, minimality, all exact matching and closure statements, the countable center conclusions and the ICC application. |
| argument | [Argument](#argument) | Epimorphism and rank density, extremality at the base, independent scalar sublevels for countable tests, specializations through one embedding and recovery of the lower rank. |
| dependency | [C1040](Yin_C_A1040_v1.md#statement) | Both face and order statements, the canonical tensor map and transfer of discreteness. |
| dependency | [JZ19](../audits/literature/JZ19/Yin_U001.md#epic-rank-linearization) | Epimorphism for the actual star-regular closure in Proposition 6.1. |
| dependency | [C1024](Yin_C_A1024_v1.md#the-initial-ring-and-its-extensions) | Rank completeness and simplicity under the center condition, including factors. |
| dependency | [C1023](Yin_C_A1023_v1.md#statement) | Rank uniqueness for every residue field and the ground field itself. |
| dependency | [C1034](Yin_C_A1034_v1.md#statement) | Integral ranks, fixed points, closed face and extreme points. |
| dependency | [C1035](Yin_C_A1035_v1.md#statement) | Closed sublevels over the center, specialization, ordered couplings and greatestness below a rank. |
| dependency | [C1041](Yin_C_A1041_v1.md#statement) | Maximal ideals, minimal sequences and order recovery at a countable center. |
| dependency | [C1025](Yin_C_A1025_v1.md#one-group-and-one-auxiliary-group) | The ICC rank field. |
| support | [The26b](../audits/literature/The26b/readme.md#yin-on-countably-generated-algebras) | Finite generation for the sublevel ideals and the maximal residue fields. |
| support | [Transcendence bases](../audits/literature/The26b/readme.md#yin-on-transcendence-degree) | Existence of bases for extensions of embeddings. |
| review | [R1001](../audits/reviews/Yin_R_A1001_v1.md#finding) | The full proof at both cardinality levels, including the two different exact matching conclusions and the ICC application. |

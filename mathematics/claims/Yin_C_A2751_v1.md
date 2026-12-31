---
author: Yin
---

# Removing amenable cosets before a rank test on the remaining subgroups

For A0006 v2 on S49, [C2750](Yin_C_A2750_v1.md#statement) bounds the loss of dimension by testing kernel vectors on finite unions of amenable cosets.
We can also leave a nonamenable group at the end, or several nonamenable groups with suitable intersections.
The elimination in [C763](Yin_C_A0763_v1.md#eliminating-the-coefficients-on-one-subgroup) used a group-ring matrix spanning an entire local kernel.
An approximation from below now suffices because the missing dimension is charged only once for a whole matrix of solutions.

## Statement

### Tracial limit

As in [C2750 (1)](Yin_C_A2750_v1.md#trace-and-relation-hypotheses), let \(u_l\) be finite unitary tuples of a common length in finite von Neumann algebras with faithful normal tracial states, with marked limit group \(G\).
Require for every word \(w\)
\[
      \tau_l(w(u_l))\longrightarrow\mathbf1_{\{w(G)=1\}},\qquad
      \operatorname{rk}(w(u_l)-I)\longrightarrow0
                                      \text{ if }w(G)=1 .            \tag{1}
\]
Use regular left convolution on \(G\), the regular probability trace and the sum trace on matrices throughout.
Use the ranks of closed ranges, affiliated rings \(U_H\) and actual star-regular closures \(R_H\) of \(\mathbb C H\).
Say a subgroup \(H\le G\) has **rank convergence** if all finite matrices over \(\mathbb C H\) evaluated on word lifts at \(u_l\) have ranks converging to their ranks on \(H\).
Here each group label in a fixed expression is represented by a fixed word.
This condition is independent of the lifts by (1).

### Subgroup lists

Allow a finite ordered list \(L_1,\ldots,L_s\) of subgroups with rank convergence.
An initial segment, possibly empty or the entire list, consists of amenable subgroups.
Require for each \(i<s\) **after** this initial segment a subgroup \(J_i\le L_i\) with the following properties.

* For some \(j>i\) one has \(J_i\le L_j\).
* For every \(h>i\),
  \[
                 [L_i\cap L_h:L_i\cap L_h\cap J_i]<\infty .
  \]
* For every finite projection \(p\) over \(R_{L_i}\), the support of the entrywise trace preserving expectation \(\mathbb E_{J_i}(p)\) has entries in \(R_{J_i}\).

No intersection condition is imposed on the initial segment or on the last subgroup.
For example one may take any finite number of amenable subgroups followed by one locally indicable subgroup and then **any** subgroup with rank convergence.
One may also take any number of subgroups with rank convergence and pairwise finite intersections after the amenable segment.

### Dimension retained

Let \(A\) be any complex word matrix with \(n\) inputs.
Use \(h\) for the dimension of the closed right invariant span of all square summable kernel vectors of \(A_G\) whose supports are contained in finite unions of left cosets of the groups of an allowed list.
The list can depend on the vector.
Then
\[
           \operatorname{rk} A_G
             \ \le\ \liminf_l\operatorname{rk} A(u_l)
             \ \le\ \limsup_l\operatorname{rk} A(u_l)
             \ \le\ n-h.                                              \tag{2}
\]
In particular, at a limit of injective matrices there are no nonzero such vectors.
There is no torsion or rank denominator assumption for (2).
For a fixed integral template on converging torsion-free markings with \(h=\nu(A_G)\), [C2733, assertion 1](Yin_C_A2733_v1.md#marked-groups-and-low-mass) again suffices for a common finite lower bound on the omitted-zero logarithmic integrals.
Here \(\nu\) is the nullity.

## Argument

### Products of coefficients from different groups

Use the quotient \(\mathcal Q\) of the product of the affiliated algebras at the finite indices by sequences of rank tending to zero, as in [C2750](Yin_C_A2750_v1.md#carrying-the-subgroup-rings-to-the-sequence).
For a matrix over \(\mathcal Q\) write \(\bar r\) for the upper limit of ranks of representatives.
It is independent of representatives, subadditive on sums and concatenations, and does not increase on multiplication on either side.
Word lifts give a homomorphism on \(\mathbb C G\).
For every subgroup with rank convergence the argument of C2750 gives a homomorphism on \(R_H\) preserving the ranks of all fixed matrices in the limit.
Indeed the graph of any regular expression is presented by a polynomial system and the output dimension is a difference of two nullities by [C516 (3)](Yin_C_A0516_v1.md#a-single-graph-for-both-tails).
This applies to differences as well and the resulting maps agree on regular closures of common subgroups.

For a fixed matrix \(X\) presented by sums and **products** of such local regular expressions and group elements, denote the associated product and sum in \(\mathcal Q\) by \(\widetilde X\).
This notation records the presentation.
Then any representatives \(X_l\) satisfy
\[
                         \liminf_l \operatorname{rk} X_l
                                       \ge\operatorname{rk} X .        \tag{3}
\]
Use the proof of C2750 (5), feeding successive outputs to inputs to realize products.
Take separate auxiliary coordinates for every occurrence.
At zero external input every intermediate output is zero, so the unconstrained graph system has nullity equal to the external input size plus the sum of the local zero-input nullities.
All these local nullities converge by rank convergence.
Imposing zero final output gives a polynomial system over the whole marking.
Its nullity is upper semicontinuous by convergence of Gram moments on a bounded interval using (1).
The difference proves (3).
Only local relative inverses are used.

Every amenable group on a list has rank convergence by C2750.
Every locally indicable one has it by [C2497 (2)](Yin_C_A2497_v1.md#consequence-for-approximations), using the free group on names for its elements as source, with their word lifts for the representing unitaries.
The normal subgroup for the relative rank test is trivial, so one needs just the ranks of constant matrices there.
The word traces and ranks of the relation errors follow from (1).
The required rank denominator is one by [C1436](Yin_C_A1436_v1.md#statement) with trivial kernel.
For a locally indicable subgroup before the last choose the intersection of those two groups if only one group remains.
The expectation condition then holds by [C1596](Yin_C_A1596_v1.md#statement) applied to a projection as its own range projection.
For pairwise finite intersections take \(J_i\) trivial, proving the other example.

### An assertion for row equations

Take row variables in blocks, the entries of each block being square summable functions on the corresponding \(L_i\).
Consider a homogeneous system with coefficients on the right, with matrix \(D\).
In a row belonging to \(L_i\) allow finite sums of \(b g\) with \(b\in R_{L_i}\cap\mathcal N(L_i)\), \(g\in G\), and require polynomial coefficients in rows of the initial segment.
We claim that given any such solution and any \(\epsilon>0\), there is a finite matrix \(T\) presented as in (3) satisfying both properties below.

* The given solution belongs to the left \(U_G\)-row span of \(T\).
* The **entire** lifted matrix satisfies
  \[
                          \bar r(\widetilde T\widetilde D)<\epsilon .     \tag{4}
  \]

For a single group \(L\) collect each output of \(D\) by distinct right cosets \(L g\) to write \(D=B J\).
Here \(B\) has bounded entries over \(R_L\) and \(J\) reinserts the representatives at their prescribed outputs, with zeros elsewhere.
Since multiplication on the right by a bounded operator over \(L\) preserves the trace square space of \(L\), the equations for a supported row \(x\) imply \(xB=0\) by disjointness of those cosets.
Thus \(T=I-BB^\dagger\) suffices.
Use \(B^\dagger\) for the actual matrix relative inverse, with \(BB^\dagger\) the range projection.
All collection identities hold in \(\mathcal Q\), by the local homomorphism and the identities on words.
This proves the assertion at the last group.
Empty variables or unused outputs may be padded by zeros.

### Two ways to remove a group

At any earlier step write \(L=L_i\), and collect the equations on that block as
\[
                            x B J+z A'=0,                             \tag{5}
\]
with \(z\) the later variables, as in [C763 (4)](Yin_C_A0763_v1.md#eliminating-the-coefficients-on-one-subgroup).
Every coordinate of \(xB\) is supported on a finite union of right cosets inside \(L\) of subgroups \(L\cap L_h\), \(h>i\).
Indeed, in an output on \(L g\) each nonzero position also occurs in a later contribution on some \(L_h f\) by (5).
For a representative \(a\in Lg\cap L_h f\), removal of the final \(g\) leaves the coset \((L\cap L_h)a g^{-1}\) in \(L\).

If \(L\) is after the initial segment, subdivide these cosets further by their finite index intersections with \(J_i\).
In both cases partition the actual support by assigning positions to the resulting cosets.
Writing each part after removing its right representative in \(L\) gives
\[
                    x B=y C,\qquad y C J+z A'=0,                     \tag{6}
\]
where \(C\) is over \(\mathbb C L\).
All new functions are square summable.
Use
\[
                          P=I-B^\dagger B .
\]
Then \(y C P=0\).

In the initial segment assign each coordinate of \(y\) to its associated later group.
Here \(B\) is polynomial over \(L\).
Choose finitely many polynomial kernel columns \(W\) for \(B\) with
\[
                    W W^\dagger\le P,\qquad
                    \mathrm t(P-W W^\dagger)<\epsilon/2
\]
by C1 v2 (3) and normality of the trace.
Allow the zero column.
Alongside \(y C J+z A'=0\) use \(y C W=0\).
These coefficients are group polynomials, as required for every later block.
The rank estimate also holds in \(\mathcal Q\) by the local map on \(L\).

After the initial segment all coordinates of \(y\) lie over \(J_i\).
Assign them to the one later group containing \(J_i\) in the hypothesis.
Let \(q\) be the range projection of \(C P\), and \(\pi=s(\mathbb E_{J_i}(q))\) the support of its expectation.
As in [C763 (14)](Yin_C_A0763_v1.md#proof-of-the-second-version), \(\pi\) is the smallest projection over \(J_i\) dominating \(q\) by faithfulness of the expectation.
The kernel projection of \(y\) is over \(J_i\) and dominates \(q\), so \(y\pi=0\).
Use this as the other equation.
By hypothesis \(\pi\in M_d(R_{J_i})\) for the corresponding size \(d\), so it is an allowed bounded coefficient on the chosen later group.
The identity \(\pi C P=C P\) transfers by the local map on \(L\), and the same lift of \(\pi\) serves on the later group.

### Lifting the stack

Apply the row assertion inductively to the reduced system on \(y,z\) with tolerance \(\epsilon/4\).
Write the resulting matrix in block columns as \([Y,Z]\).
Use
\[
                     T=
              \begin{pmatrix}
                 Y C B^\dagger&Z\\
                 I-B B^\dagger&0
              \end{pmatrix}.                                        \tag{7}
\]
The lower rows are exact solutions after lifting by the local identities.
The original row belongs to the indicated span, since \(y,z\) are in the span of the reduced stack and
\[
                        x=y C B^\dagger+x(I-B B^\dagger).
\]
For the upper rows the lifted error in (5) is the lift of
\[
                     Y C J+Z A' -Y C P J .
\]
The first two terms together cost less than \(\epsilon/4\) in upper rank by the reduced system.
In the initial segment write \(P=W W^\dagger+(P-W W^\dagger)\).
Then the last term costs at most the lifted rank of \(Y C W\) plus the lifted rank of \(P-W W^\dagger\), hence less than \(\epsilon/4+\epsilon/2\).
This charges the missing dimension just once, without a factor for the number of rows of \(Y\).
After the initial segment use \(Y C P=Y\pi C P\), so the last term costs less than \(\epsilon/4\).
This proves (4) and finishes the induction.

### The original kernel

For a single vector take its adjoint row over trace \(L^2\), supported in right cosets, and split its entries into square summable functions on the prescribed groups times right representatives.
The row thus has form \(x J_0\) with \(J_0\) polynomial over \(G\).
Its equation is \(x J_0 A_G^*=0\).
Use the row assertion with \(D=J_0 A_G^*\) and take \(T J_0\) as the resulting stack for the original coordinates.

For any finite family of vectors do this separately, splitting an arbitrary tolerance \(\epsilon>0\) among them.
Vertically stack the resulting matrices as \(Z\).
At the limit the left row span contains all the original adjoint rows, so \(\operatorname{rk} Z\) is at least the dimension of the closed right invariant span of the vectors by [C2750](Yin_C_A2750_v1.md#keeping-the-dimension-of-the-chosen-solutions).
At the finite indices take representatives \(Z_l\).
By (4), \(\limsup_l\operatorname{rk}(Z_l A(u_l)^*)<\epsilon\).
Use (3) and \(\nu(A(u_l))\ge\operatorname{rk} Z_l-\operatorname{rk}(Z_l A(u_l)^*)\) as in C2750 (4).
Letting \(\epsilon\) decrease to zero and taking the supremum over finite families proves (2), with the first inequality from the polynomial Gram moments.
The final logarithm implication is the same as in C2750, since the additional condition of C2733 gives integer ranks and local boundedness at constant rank.

## Current assessment

[Selected decision](#decision-reviewed-ordered-elimination)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T13:53 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The dimension bound for an ordered family with an initial amenable segment and the examples beyond amenability. |
| argument | [Argument](#argument) | Products in the rank quotient, two eliminations and an error bound on the full lifted stack. |
| dependency | [C2750](Yin_C_A2750_v1.md#decision-reviewed-coset-kernels) | Tracial hypotheses, product quotient, local evaluations, graph systems, kernel dimension and the rank comparison. |
| dependency | [C763](Yin_C_A0763_v1.md#decision-reviewed-coset-elimination) | Reduction to subgroup variables and the conditional support elimination, (4) and (14). |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Graph equations on finite tracial algebras. |
| dependency | [C1 v2](Yin_C_A0001_v2.md#decision-reviewed-complete-localization) | Approximation of the local kernel projection from below on the initial amenable groups. |
| dependency | [C2497](Yin_C_A2497_v1.md#decision-reviewed-relative-maximality) | Rank convergence on the locally indicable limiting subgroup. |
| dependency | [C1436](Yin_C_A1436_v1.md#decision-reviewed-finite-denominator) | Integral ranks for locally indicable groups. |
| dependency | [C1596](Yin_C_A1596_v1.md#decision-reviewed-finite-support-formulas) | Expectation supports of regular projections over locally indicable groups. |
| dependency | [C2733](Yin_C_A2733_v1.md#decision-reviewed-local-low-mass) | Logarithm conclusion when ranks converge under the additional hypothesis. |

### Decision reviewed-ordered-elimination

| Field | Value |
| --- | --- |
| date | 2026-12-31T14:03 |
| status | proved |
| reason | The independent review verifies the two forms of elimination, the common lifts on intersections and the rank estimate for a whole finite collection, including the examples and the conditional logarithm bound. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The dimension bound for an ordered family with an initial amenable segment and the examples beyond amenability. |
| argument | [Argument](#argument) | Products in the rank quotient, two eliminations and an error bound on the full lifted stack. |
| dependency | [C2750](Yin_C_A2750_v1.md#decision-reviewed-coset-kernels) | Tracial hypotheses, product quotient, local evaluations, graph systems, kernel dimension and the rank comparison. |
| dependency | [C763](Yin_C_A0763_v1.md#decision-reviewed-coset-elimination) | Reduction to subgroup variables and the conditional support elimination, (4) and (14). |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Graph equations on finite tracial algebras. |
| dependency | [C1 v2](Yin_C_A0001_v2.md#decision-reviewed-complete-localization) | Approximation of the local kernel projection from below on the initial amenable groups. |
| dependency | [C2497](Yin_C_A2497_v1.md#decision-reviewed-relative-maximality) | Rank convergence on the locally indicable limiting subgroup. |
| dependency | [C1436](Yin_C_A1436_v1.md#decision-reviewed-finite-denominator) | Integral ranks for locally indicable groups. |
| dependency | [C1596](Yin_C_A1596_v1.md#decision-reviewed-finite-support-formulas) | Expectation supports of regular projections over locally indicable groups. |
| dependency | [C2733](Yin_C_A2733_v1.md#decision-reviewed-local-low-mass) | Logarithm conclusion when ranks converge under the additional hypothesis. |
| review | [R2736](../audits/reviews/Yin_R_A2736_v1.md#finding) | Full independent verification of the statement and argument, including the restrictions on the ordered list and the single charge for the missed projection. |

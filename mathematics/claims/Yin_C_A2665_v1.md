---
author: Yin
---

# Exact rank near an amenable marking despite large normal torsion

For [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md), an elementary amenable group can have arbitrarily large finite subgroups even with their exponent bounded.
We rule out the kernel hypothesis of [C2660](Yin_C_A2660_v1.md#statement) when the remaining finite subgroups after a normal quotient have bounded orders as below and the limit satisfies a domain condition.
The calculation also applies to expressions with relative inverses and controls both logarithmic tails at rational parameters.

## Statement

### Marked groups and expressions

Fix a prime \(p\) and an integer \(m\ge1\).
Consider finitely marked groups \(G_i\) with
\[
           E_i\lhd G_i,\qquad Q_i=G_i/E_i
\]
where \(E_i\) is a locally finite \(p\)-group and \(Q_i\) is elementary amenable, has no nontrivial finite normal subgroup and has least common multiple of finite subgroup orders at most \(m\).
Assume \(G_i\) and the induced markings on \(Q_i\) both converge by finite word tests to the **same** marked group \(L\).
In particular, if \(G_i\to L\) with \(L\) torsion-free, it suffices that the \(E_i\) have a common exponent bound.
Indeed a word mapping to the identity of \(Q_i\) then has a fixed positive power trivial in \(G_i\), and a relation in \(L\) holds in both groups eventually.

Assume that \(L\) is torsion-free elementary amenable.
More generally it suffices that \(L\) be amenable with \(kL\) a domain over every field \(k\) of characteristic \(p\) and over \(\mathbb C\).
The first hypothesis implies the second by [Kropholler, Linnell and Moody, Theorem 1.4](../literature/pdf/KLM88.pdf#page=2).

Use a fixed finite rectangular expression \(X(z)\) in the marked letters, integer scalars and a finite list of complex parameters \(z\), with arithmetic, blocks, adjoints and entries of matrix relative inverses in the affiliated algebra as in [C1582](Yin_C_A1582_v1.md#finite-data).
Use left convolution, rank \(r\) given by trace of the closed image, and
\[
       L_\pm(Y)=\int_{(0,\infty)}\max(0,\pm\log t)\,d\mu_{|Y|}(t)
\]
with sums of the group trace on the diagonal.

### Conclusions

For all sufficiently large \(i\), simultaneously for every complex specialization,
\[
                 r_{G_i} X(z)=r_L X(z)\in\mathbb Z .                 \tag{1}
\]
In particular every fixed word matrix has exactly its limiting kernel dimension at late stages, and the same simultaneous rank comparison works at all spectral atoms by taking the expression \(X^*X-\lambda I\) with an additional parameter.

For rational specializations with numerator magnitudes and positive denominators at most \(H\ge1\) the same late stages and the limit satisfy
\[
                 L_+(X(z))+L_-(X(z))\le C_X\log(2+H) .               \tag{2}
\]
Here one can choose a computable constant depending only on the expression.
The index from which the conclusions hold is independent of \(H\).
In particular the bound controls the entire positive singular spectrum at all ranks.
Ordinary integral word matrices already have nonnegative omitted logarithm on all these groups by amenability.

### Finite tests

For a fixed \(X,p,m\), (1)–(2) follow on a neighborhood of each such \(L\) described by finitely many word tests on both markings.
There is an effective search enumerating sufficient finite patterns, each with a rule for the rank as a function of the parameters by finitely many integer polynomial equality tests on \(z,\bar z\).
The search covers every such \(L\) with its two markings identical.
More precisely a single listed pattern works for every pair \(G,Q\) as in the hypotheses on \(G_i,Q_i\) satisfying the pattern, and for every limit type \(L\) satisfying the same pattern on both copies.
Their rank functions on that pattern are the same.
No promise of a decision procedure for the group hypotheses is made.

## Argument

### Testing all scalar coefficients on a fixed support

Take any finite list of words \(W\) in the marking.
Record the equality pattern in \(L\), to be required in both marked groups under consideration.
In particular the quotient is injective on the set of values of \(W\) in the first group.
Put \(D=W\cup\{1\}\) as a set of values in \(L\).
By amenability choose a nonempty finite set \(S\) of word values in \(L\) with
\[
              |DS\setminus\{t:D^{-1}t\subseteq S\}|<|S|/m .          \tag{3}
\]
Such sets occur along left Følner sets since there are finitely many left shifts.
Record the equalities and inequalities of words needed for this boundary and the multiplication table for \(D S\).
For instance it suffices to include the products \(d s\), the tests \(d^{-1}d' s\in S\) and the original lists with all their equality patterns.
Require them in both markings.

Over every field \(k\) of characteristic \(p\), nonzero elements supported on \(D,S\) have nonzero product in \(kL\).
This assertion uses only the recorded table.
It excludes (3) of [C2664](Yin_C_A2664_v1.md#passing-through-a-normal-subgroup) in the quotient.
By (3) here and the bound on its least common multiple, C2664 gives injectivity of **every** nonzero complex scalar supported on \(W\) in the first group.
This means nonzero after collection of equal words.
It applies directly to \(G_i\) at late stages.
In \(L\) the same conclusion follows from its complex domain property and [C1 v2 (3)](Yin_C_A0001_v2.md#rational-kernel-localization).
The operators are affiliated units by polar decomposition.

The assertion on products over all fields of characteristic \(p\) admits an affirmative finite certificate which can be searched for.
Use one variable per coefficient and impose the equations of product zero from the table.
Split the nonzero conditions into finitely many choices of a nonzero coordinate in each list and invert those two coordinates by auxiliary equations.
For each choice enumerate finite constraints on the equality bits of terms in these symbols, ring operations and inversion with zero sent to zero.
Require a congruence, all field laws on terms including inversion at nonzero elements, and characteristic \(p\).
If all finite lists were consistent then compactness of the binary table would give a field of term classes realizing the system.
Conversely any realization supplies its table.
Thus in the absence of a solution an inconsistent finite list is found by testing all assignments on its finite set of bits.
This is the field argument of [C1584](Yin_C_A1584_v1.md#an-effective-compact-description) without valuation data.
The search for \(S\), the word patterns and the finite certificates can be interleaved, with no bound needed in advance.

### Elimination at finite supports

We first prove the finite rule for an ordinary word matrix, allowing arbitrary coefficients as separate scalar slots.
Collect equal words in every entry.
A zero matrix has rank zero.
Otherwise choose a nonzero entry \(a\), permute it into the first position and eliminate the other entries of its column.

We explain why products needed in elimination use only a bounded finite set of words independent of all coefficients.
At a given step let \(D\) include the identity and all the current possible supports.
Take a finite nonempty set \(F\) of word values in \(L\) with
\[
                                |FD|<2|F| .                          \tag{4}
\]
Use a right Følner set and fix these word tests on both markings.
For a nonzero entry \(b'\) in the same column solve
\[
                              c b'=e a
\]
for \(c,e\) supported in \(F\).
This homogeneous system has \(2|F|\) unknowns and fewer equations, by (4).
Choose the scalar tests above also on \(F\) and on the current supports.
Then a nonzero pair has both components nonzero, since \(a,b'\) are affiliated units.
Both \(c,e\) are also affiliated units.

Replace the corresponding row by \(c\) times itself minus \(e\) times the first row.
This is an invertible operation in affiliated matrices.
The pivot row is unchanged and the new entries have support in \(FD\), still chosen independently of the coefficients.
Use the same \(F\) throughout the elimination in this column, leaving any row with a zero in the column unchanged.
The resulting rank is one plus the rank after deleting the first row and column, by clearing the first row using \(a^{-1}\) on the right in column operations.
These rank identities for affiliated matrices follow from invariance of module dimension under invertible row and column operations, or from the range and kernel modules given by polar decomposition.

Repeat with the enlarged possible supports and one fewer row and column.
Finitely many steps suffice.
Each solution of a finite scalar system can be chosen by a fixed scalar elimination rule with one free coordinate set to one and the others to zero.
After separating the branches by the nonzero pivots, all entries used are rational functions of the scalar slots over the integers and their equality tests clear denominators.
All word equalities required at every step can be included in the finite pattern.
For example after each step one can carry the union of \(D\) and \(FD\) forward for every branch.
The same numerical calculations now give the actual ranks in every qualifying first group and every qualifying \(L\) on this pattern.
This proves the assertion simultaneously in the slots.

### Relative inverses and logarithms

Apply [C1582](Yin_C_A1582_v1.md#finite-data) and [C1583 (2)](Yin_C_A1583_v1.md#two-logarithmic-tails) with the entire group as kernel, trivial quotient family and \(\delta=1\).
The trivial quotient is locally indicable, the singleton is effectively closed, and all their test word matrices are used.
Take the finite patterns just constructed for that finite list with the given polynomial coefficients.
All tested ranks are integers, so adjoining rows gives either zero increase or an increase of at least one.
The rule of C1582 now proves (1), including its use of equality tests between ranks which have already been determined.
C1583 bounds both costs by a computable constant times one plus the sum of negative logarithmic costs of those same word matrices.

For each tested word matrix \(B(z)\), the fixed integer polynomials in the finitely many rational parameters give a positive common denominator \(D_0\) such that \(D_0 B(z)\) is integral and
\[
           D_0+\|D_0 B(z)\|_{\ell^1}\le C(2+H)^C
\]
for a computable \(C\).
Indeed use the product of the input denominators raised to the largest total degree and sum absolute values of the expanded coefficients.
Every such group is amenable.
For integral word matrices the logarithm on positive singular values is nonnegative by the [Følner argument of C499](Yin_C_A0499_v1.md#a-pencil-detecting-just-the-trace), padding by zeros for rectangles if needed.
In detail finite compressions have integral Gram matrices, with product of positive eigenvalues an integer at least one by the characteristic polynomial.
Their spectral measures normalized by the size of the Følner set converge by bounded support and moments to the group measure.
The logarithm with zero assigned at zero is bounded above and upper semicontinuous on the common compact interval, so the limiting integral is nonnegative.
Passing to singular values halves the Gram logarithm.

Consequently the negative cost of the integral multiple is bounded by its positive cost, at most its number of columns times the logarithm of the larger of one and its absolute coefficient sum.
On removing \(D_0\), the negative cost increases by at most the number of columns times \(\log D_0\).
All constants are computable from the finite lists.
This proves (2).

The choices above are finite word conditions and finite numerical certificates.
Enumerate all such choices, using the strict size conditions (3) and (4), the field tests and fixed products and sums for elimination.
A qualifying marking \(L\) supplies all of them at some finite step by the argument above.
If the marking has a word problem oracle the search may of course be restricted to patterns it satisfies.
No such oracle is needed to enumerate the sufficient patterns.

## Current assessment

[Selected decision](#decision-reviewed-two-markings)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T03:54 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Simultaneous rank stabilization with normal locally finite p-subgroups, rational logarithmic estimates and an effective enumeration of sufficient patterns on two markings. |
| argument | [Argument](#argument) | A finite scalar test in positive characteristic, elimination at uniformly chosen word supports, trivial quotient reduction for relative inverses and integral estimates with common denominators. |
| dependency | [C2664](Yin_C_A2664_v1.md#decision-reviewed-modular-witness) | Finite boundary criterion and scalar lifting to analytic injectivity. |
| dependency | [KLM88, Theorem 1.4](../audits/literature/KLM88/Yin_U001.md#klm88-u001) | The domain statement over every field for torsion-free elementary amenable limits. |
| dependency | [C1 v2](Yin_C_A0001_v2.md#decision-reviewed-complete-localization) | Finite-support localization for amenable groups. |
| dependency | [C1584](Yin_C_A1584_v1.md#decision-reviewed-residual-series) | Compact field tables and effective testing of inconsistency. |
| dependency | [C1582](Yin_C_A1582_v1.md#decision-reviewed-exact-kernel-tests) | Exact rank of expressions from tests on the entire group as kernel. |
| dependency | [C1583](Yin_C_A1583_v1.md#decision-reviewed-finite-full-integral) | Both logarithmic tails controlled by negative costs of the same word matrices. |
| dependency | [C499](Yin_C_A0499_v1.md#decision-reviewed-fourier-compression) | Følner proof of the integral sign. |
| support | [C2660](Yin_C_A2660_v1.md#decision-reviewed-disappearing-kernel) | Disappearing kernel hypothesis being tested. |

### Decision reviewed-two-markings

| Field | Value |
| --- | --- |
| date | 2026-12-31T04:00 |
| status | proved |
| reason | R2647 verifies the simultaneous rank rule, the finite certificate search and the rational logarithmic estimates. Its independent proof of scalar localization suffices. I also checked the cited C1 v2 (3) in the mathematical text already read, for the finitely generated limit and the finitely generated stage groups. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Simultaneous rank stabilization with normal locally finite p-subgroups, rational logarithmic estimates and an effective enumeration of sufficient patterns on two markings. |
| argument | [Argument](#argument) | A finite scalar test in positive characteristic, elimination at uniformly chosen word supports, trivial quotient reduction for relative inverses and integral estimates with common denominators. |
| dependency | [C2664](Yin_C_A2664_v1.md#decision-reviewed-modular-witness) | Finite boundary criterion and scalar lifting to analytic injectivity. |
| dependency | [KLM88, Theorem 1.4](../audits/literature/KLM88/Yin_U001.md#klm88-u001) | The domain statement over every field for torsion-free elementary amenable limits. |
| dependency | [C1 v2](Yin_C_A0001_v2.md#decision-reviewed-complete-localization) | Finite-support localization for amenable groups. |
| dependency | [C1584](Yin_C_A1584_v1.md#decision-reviewed-residual-series) | Compact field tables and effective testing of inconsistency. |
| dependency | [C1582](Yin_C_A1582_v1.md#decision-reviewed-exact-kernel-tests) | Exact rank of expressions from tests on the entire group as kernel. |
| dependency | [C1583](Yin_C_A1583_v1.md#decision-reviewed-finite-full-integral) | Both logarithmic tails controlled by negative costs of the same word matrices. |
| dependency | [C499](Yin_C_A0499_v1.md#decision-reviewed-fourier-compression) | Følner proof of the integral sign. |
| support | [C2660](Yin_C_A2660_v1.md#decision-reviewed-disappearing-kernel) | Disappearing kernel hypothesis being tested. |
| review | [R2647](../audits/reviews/Yin_R_A2647_v1.md#finding) | Independent full review. The reviewer could not consult C1 v2 and instead established both needed localization implications directly. The other input interfaces were checked as recorded. |

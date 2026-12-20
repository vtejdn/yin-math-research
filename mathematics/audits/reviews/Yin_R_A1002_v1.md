---
author: Yin
---

# Integral free product tests for a common coefficient automorphism

## Finding

At 2026-12-20T22:05 UTC an independent agent for Yin reviewed the complete [statement](../../claims/Yin_C_A1043_v1.md#statement) and [argument](../../claims/Yin_C_A1043_v1.md#argument) in the [initial registration](../../claims/Yin_C_A1043_v1.md#decision-initial) of 2026-12-20T22:02 UTC.
The reviewer took no part in proof development and received the fixed claim, its mathematical inputs, the applicable rules and the human scope in isolation.
The review started with the claim and then followed its dependencies and checked the relevant Task contracts for scope.
No proposer discussion, defense or earlier review of this claim was supplied.

The argument proves all stated equivalences, including the one-sided ICC criterion with the two prescribed integral restrictions.
The automorphism is common to both ranks and all matrices of each countable subgroup.
The claim makes no global choice for an uncountable group.
It compares rank values and their denominators without establishing an integrality or bounded torsion conjecture.
This finding concerns the claim alone.

### Restriction and canonical ranks

The ring coproduct over the complex scalars is the complex group ring of the free product, since the common scalars commute with every generating factor.
All normalized ranks agree on scalar matrices by elimination.
In [C982, (4)](../../claims/Yin_C_A0982_v1.md#a-system-of-assignments) an expression in the subgroup rings uses the same assignment matrices and scalar constraints before and after inclusion.
For a trial with basis matrix \(P\), the image term on side \(i\) is the restricted rank of \(Z_iP\).
The full trial family is unchanged and the unused blocks vanish.
This gives equality under restriction, which allows the full greatest extension to compete for the grouped problem.
Every grouped competitor also competes for the original problem.

[C1026](../../claims/Yin_C_A1026_v1.md#graph-rank) applies to a tree with trivial edge groups over \(K=\mathbb C\).
Its [comparison of nullities](../../claims/Yin_C_A1026_v1.md#greatestness-and-the-additive-groups) uses the same integer shift and full auxiliary input for both ranks.
The edge projections of [C981](../../claims/Yin_C_A0981_v1.md#the-two-extreme-optimizers) on original edges are complex scalar trials in [C983](../../claims/Yin_C_A0983_v1.md#incidence-formula).
Thus the canonical rank is greatest with the canonical factor restrictions.
Simultaneous coefficient change is invertible on competitors and fixes integral matrices.
The cyclic rank is unchanged because each nonzero Laurent polynomial vanishes at only finitely many points of the Fourier circle and diagonal reduction computes the matrix rank.
A single finitely generated subgroup contains all factor letters of any given test, so the finitely generated version of condition 1 already gives conditions 2 and 3 and the two-factor equality.

### The comparison on two ICC factors

Clearing denominators uses invertible integer scalars in the complex rings.
For countable ICC \(G\), [C1042](../../claims/Yin_C_A1042_v1.md#passing-to-the-two-scalar-fields) applies to \(R=\mathbb QG\) generating the group factor.
The [center calculation](../../claims/Yin_C_A1024_v1.md#the-initial-ring-and-its-extensions) puts \(F=Z(E)\) in the actual scalars and gives a simple complete regular \(E\).
The tensor case of [C1040](../../claims/Yin_C_A1040_v1.md#arbitrary-other-factors) uses the canonical map to \(R\otimes_{\mathbb Q}\mathbb C\), with \(D\) dense in \(E\).
The two lifts restrict to the same tracial rank on \(E\).
Their greatest joint extension \(v\) over the second scalar copies pulls back to a competitor, hence lies below \(\sigma\star\tau\) on the group matrices.

In the [stack formula](../../claims/Yin_C_A0982_v1.md#the-extension) for the two rows of [C1027](../../claims/Yin_C_A1027_v1.md#two-copies-of-a-scalar), the full plane and zero give zero, and the vertical line gives \(-1\).
Every other line gives one minus the sum of the two indicated ranks at the same \(c\).
The stack rank is \(1+v(a_1-a_2)\) by a unit pivot, yielding (4) even for abstract ranks.

For \(a\in D\), the [two graph presentations](../../claims/Yin_C_A1040_v1.md#graphs-over-the-original-ring) work on all modules of either target.
The projection of the common kernel onto \(x\) is onto.
At \(x=0\) the two sets of variables separate, so the nullity of \(L\) is one plus the sum of the two nullities computed with the input fixed at zero.
These two side values are fixed independently by agreement on rational factor matrices.
Consequently \(v(L)=r_{G*G}(L)\) under the indicated maps.
The one-sided hypothesis gives \(v(W)\le(\sigma\star\tau)(W)\le r_{G*G}(W)\).
Subtracting the common value for \(L\) gives (5) by [C982, (2)](../../claims/Yin_C_A0982_v1.md#dimensions-of-projected-equations), since the appended output ranges over the image of the difference on unrestricted \(x\).

Right coset amplification preserves the actual affiliated ranks in the two subgroup copies.
Approximating \(f\in F\) by \(a\in D\) costs at most \(2\epsilon\) in the actual difference and another \(2\epsilon\) in \(v\).
Thus the infimum in (4) is zero.
Two distinct approximating scalars with first rank below \(1/2\) would give a nonzero scalar of rank less than one by subtraction.
Eventual constancy and nonnegativity force both ranks to vanish at the same scalar.
The second scalar field embeds in each quotient by the rank-zero ideal, so the common assignment is additive, multiplicative and unital.

As in [C1042](../../claims/Yin_C_A1042_v1.md#specialization-through-an-embedding-of-the-center), the countable dense ring \(D\) meets the pairwise disjoint balls of radius \(1/3\) around all members of \(F\), proving countability of \(F\).
The transcendence degrees of \(\mathbb C\) over \(F\) and over \(\beta(F)\) both equal the cardinality of the continuum.
Matching bases and extending to algebraic closures gives \(\gamma|_F=\beta\).
For \(B=F\otimes_{\mathbb Q}\mathbb C\) the two lifts give zero on the kernel of \(f\otimes z\mapsto\beta(f)z\) and one elsewhere.
[The uniqueness argument of C1034](../../claims/Yin_C_A1034_v1.md#description-of-the-closed-face) applies to any ranks with these scalar values, by [C1023](../../claims/Yin_C_A1023_v1.md#statement) over the residue field.
The pullback by \(e\otimes z\mapsto e\gamma^{-1}(z)\) has exactly this kernel on \(B\), confirming the inverse in (1).

### Subgroups and the free generator

In an ICC group the iterated countable enlargement supplies infinitely many conjugates for each element other than the identity from every stage.
The union remains countable, so restriction gives (1) on the original subgroup.
For countable \(J\) of order greater than two, conjugating a nonempty cyclically reduced word in \(J*J\) as specified loses at most one syllable from the concatenation.
This proves the ICC property by unbounded length.
Grouping the two equal-rank pairs gives the two-factor equality there, including both factor restrictions.
The countable ICC implication therefore supplies one automorphism on both pairs.
For order two the two rational idempotents of rank \(1/2\) determine the rank after independent matrix elimination in the two field components.
For the trivial group scalar elimination suffices.

The four conjugate subgroups form a free product since successive distinct indices leave nonzero intervening powers of \(t\) in a reduced word.
Conjugation invariance gives the upper bound by the greatest fourfold extension.
For the [periodic substitution](../../claims/Yin_C_A1027_v1.md#a-periodic-substitution-for-the-free-letter), the \(i\)-th diagonal entry for \(t^jgt^{-j}\) is \(g_{(i+j)\bmod 4}\) because \(4\mid n\).
Flattening and dividing by \(n\) averages rotations, each preserving the greatest fourfold rank by permutation of the identical restrictions.
After removal of a monomial the scalar kernel dimension is at most the fixed polynomial degree by the gcd with \(t^n-1\).
A cluster point along the tails in the compact rank space therefore has the prescribed cyclic matrix rank by diagonal reduction.
It keeps the fourfold rank exactly, giving the reverse bound by greatestness on \(G*\mathbb Z\).
Right cosets preserve canonical ranks, so condition 3 implies condition 2.
Taking \(\tau=r_G\) in (1) forces equality with \(r_G\), and coefficient bijectivity preserves every prescribed support and matrix size in both directions.

### Source coverage

I found no missing substantive source input at the stated uses.
The [JZ19 journal audit](../literature/JZ19/Yin_U001.md#epic-rank-linearization) supplies Proposition 6.1, pp. 491–492, for the actual star-regular closure and Proposition 4.1 for the tensor criterion.
The application precedes rank completion and requires no approximation theorem for sofic groups.
I used the recorded [rank conventions](../literature/JZLA20/Yin_U001.md#rank-and-closures), [simple regular ring criteria](../literature/BS24/Yin_U001.md#bs24-u001) and [transcendence basis input](../literature/The26b/readme.md#yin-on-transcendence-degree) at the indicated dependency interfaces.
This review checked the applicable arguments and source records without a fresh audit of the original external proofs or of unrelated conclusions in those claims.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1043_v1.md#statement) | All three equivalent tests, the finitely generated variant, the ICC equality and one-sided comparison, the canonical member test and the sets of ranks at fixed shapes and supports. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1043_v1.md#argument) | Entire proof and all seven declared dependency uses, including both directions of restriction, common graph nullity, simultaneous scalar identification, subgroup cases and periodic substitution. |

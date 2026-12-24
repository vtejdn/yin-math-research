---
author: Yin
---

# Finite downward shifts and the two inverse criteria

## Finding

At 2026-12-24T05:31 UTC I independently reviewed the entire [initial proposal of C1586](../../claims/Yin_C_A1586_v1.md#decision-initial) for Yin.
I had no part in developing the argument.
In an isolated context I read the fixed statement and proof, then the mathematical inputs used below.
I received no development discussion, defense or earlier review of this proposal.
I find (1) and both consequences proved under the stated assumptions.

**Real degrees and trees.**
At rank zero the ordered group is trivial and each inversion raises the tree strictly above its operand.
At positive rank the [rational cuts of C1581](../../claims/Yin_C_A1581_v1.md#the-leading-coefficient-induction-in-a-ring) give an additive weakly increasing map sending the largest absolute generator to one.
The kernel has smaller rank, and the restriction of \(\pi\) to \(\ker\sigma\) surjects onto this kernel with unchanged independence over \(D_{\ker\pi}\).
At a single real degree, right multiplication by a homogeneous unit or its inverse preserves the tree and translates all fine degrees equally.
This step works for arbitrary \(H\), even if \(\ker\sigma\) is infinitely generated.

The [fraction argument of C1578](../../claims/Yin_C_A1578_v1.md#separating-the-largest-scale) applies since both abelian degree groups used for fractions are free of finite rank.
In the [box calculation](../../claims/Yin_C_A1271_v1.md#the-algebra-at-a-nonterminal-tuple), right multiplication by a fixed polynomial is left linear over the coefficient division ring.
Clearing common left denominators over \(\ker\lambda\) leaves disjoint fine supports for different real degrees.
Thus the real series embedding is faithful, and each bounded initial range of a geometric inverse is finite even for dense real degrees.

For [the coefficient bound](../../claims/Yin_C_A1578_v1.md#finite-expansions-and-the-tree-bound), a sum can retain its tree at one degree only if every summand contributes there without decrease.
In a word of several formal real degrees at least one factor decreases from a one-child tree, so the largest child of each product and hence of their sum decreases strictly.
For a multiple-degree operand \(a\), the inverse of its first term \(c_0\) has twice iterated tree logarithm \(T(c_0)<T(a)\).
The higher terms satisfy the same strict logarithmic bound, which survives finite products and sums.
The resulting coefficients have single real degree, so their calculations come from the smaller abelian rank regardless of inverse nesting.
For polynomials the restriction and coefficient constructions use only homogeneous leaves, sums and products before the allowed shifts.

**Finite remainders.**
Opposite leaves at unbounded positive degrees handle zero, and lowering to the smaller fine degree preserves a common strict real lower bound.
For factors \(f,g\) with first degrees \(s_1,s_2\), the proposed truncations \(P,Q\) give
\[
                 fg-PQ=(f-P)g+P(g-Q).
\]
The first term uses a calculation of \(g\) at \(s_2\), and every summand of \(P\) has real degree at least \(s_1\).
Both errors are therefore above the cutoff, as are discarded products in \(PQ\).

At an inverse the strict real excess of \(a-c_0\) allows a strict fine shift to the degree calculated for \(c_0\).
The two boundaries \(a,c_0\) and their common nonzero center all have representatives of tree at most \(T(a)<T_*\).
Thus the calculation of \(a^{-1}\) is already available when the finite geometric identity uses it in the tail.
The order of factors follows from \(a=c_0(1+x)\).
For \(x\ne0\), its calculated real degree and its first series degree are both positive, so a single \(m\) puts the tail strictly above the cutoff in both senses.
For \(x=0\) the tail vanishes.
Subtracting \(c_0\) from a truncation of \(a\) through any cutoff at least \(v\) leaves the same error.
This justifies applying the product estimate to the finite powers without another inversion.
At the first nonzero degree of \(b\) the final shift kills only the remainder's center, preserving the required smaller representative.

**Consequences.**
The translated labels contain the identity and generate a finitely generated subgroup.
If the subgroup is nontrivial, the images of the labels include zero and a nonzero degree, forcing strict descent for the final center.
In the subring argument the induction thus supplies the inverses of that center and both inputs at every inversion.
The stated implication and undoing the unit translation give inversion in \(A\) for every nonzero represented value.
The trivial subgroup gives values in \(F\) directly.

For [the extension criterion](../../claims/Yin_C_A1580_v1.md#an-extension-criterion), a single nonzero component already maps to a unit.
A collected polynomial with \(k>1\) labels has tree \(k\), and the inversion-free center has fewer than \(k\) terms even before collection of its distributed representative.
This proves the unit condition without a rational zero hypothesis.
On each \(J\) satisfying the conditional zero premise, subtraction compares any two successful expressions, including a computed input and its smaller representative.
Induction first makes the original expression evaluable, then justifies each inversion of the calculation in order by this comparison on both inputs.
Shifts use the successful expression \(1-1\) for zero.
The same comparison identifies the unit center and transfers the boundary unit to the translated expression.
This gives a well-defined unital evaluation on \(D_J\).
The hierarchy, stable finiteness and maximal rank hypotheses match C1580, which supplies the unique embedding.

**Sources and limits.**
I checked the tree conventions against [JZLA20, §4, Lemmas 4.1–4.3 as recorded in U1](../literature/JZLA20/Yin_U001.md#rational-complexity) and the other cited interfaces at the scopes below.
I found no missing source for the argument.
I used C1580 as an established criterion without a new audit of its underlying literature or of the original combinatorial proofs.
This finding covers the claim alone.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1586_v1.md#statement) | All hypotheses and conclusions of (1), the polynomial case and both consequences. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1586_v1.md#argument) | Whole proof, including both inverse inputs, strict degree shifts, the finite geometric tail and the inductions in both applications. |
| [Finding](#finding) | [C1431](../../claims/Yin_C_A1431_v1.md#trees-and-finite-sets-of-labels) | Written tree operations, distribution, formal labels and restriction by homogeneous units. |
| [Finding](#finding) | [C1578](../../claims/Yin_C_A1578_v1.md#decision-reviewed-moving-leading-terms) | Real expansion in the division ring and tree bound (4) for its whole terms. |
| [Finding](#finding) | [C1581](../../claims/Yin_C_A1581_v1.md#decision-reviewed-partial-leading-data) | Nonzero real scale and descent in abelian rank. |
| [Finding](#finding) | [C1580](../../claims/Yin_C_A1580_v1.md#decision-reviewed-tree-evaluations) | Group class and extension criterion with its polynomial condition and conditional extension on every subgroup. |

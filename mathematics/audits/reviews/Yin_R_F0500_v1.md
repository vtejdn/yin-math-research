---
author: Yin
---

# Polynomial constraints on grids of sums and the width of a summand

## Finding

At 2026-12-16T01:22 UTC an isolated Codex reviewer for Yin checked the entire statement and argument of [F0496 v1](../../claims/Yin_C_F0496_v1.md#statement) in the revision dated 2026-12-16T01:21.
The reviewer took no part in developing the proof and received the candidate, applicable rules and the two contextual references below without development discussion, author defenses or prior review conclusions.
The polynomial estimate and its square matrix consequence hold as stated.

The span of \(S_p-x_p\) equals that of \(S_p-S_p\), since every difference is a subtraction of two steps.
A proper complex span gives a unit annihilator, including for a singleton.
Otherwise fix one representation of a maximizing sum.
For any distinct indices, adding the steps from any subset to the maximizing sum gives a grid point even if some sums coincide.
If the maximum \(M\) were zero and \(k=\deg f>0\), then \(k\le D\le m\) permits fixing \(k\) distinct indices.
Inclusion and exclusion cancel every Taylor monomial missing a step, leaving only the term with each step once, with coefficient one in front of \(d^k f\).
Vanishing on the product of the spanning sets forces this entire multilinear form to vanish, contradicting the nonzero leading part of \(f\).
A nonzero constant already contradicts (1).

At stage \(j\le D-1\) at least \(d(D-j)+1\) indices remain.
Choosing from \(d\) distinct indices successively outside the span of the preceding choices gives a nonzero determinant.
For a maximizing basis, replacing column \(i\) by a step from any index left after that stage multiplies the determinant by the step's \(i\)-th coordinate, by alternation and multilinearity.
The replacement was eligible in the maximization, so each such coordinate has modulus at most one regardless of the determinant size.

For \(l\) distinct retained indices the same cancellation gives the displayed Taylor coefficients \(1/\prod b_i!\) in the proof.
For each \(h>l\), the \(h-l\) extra occurrences can use different bases numbered \(D-h+1\) through \(D-l\), since the original \(l\) indices survive all those removals.
Each expanded term then uses \(h\) distinct indices surviving the first \(D-h\) removals, precisely the domain of the higher derivative bound.
The mixed difference has at most \(2^l\) summands of modulus at most \(M\), and each expansion has at most \(d^{h-l}\) terms with coefficients of modulus at most one.
Thus one can choose the constants in (3) by the finite recursion
\[
 K_l=2^l+\sum_{h=l+1}^D d^{h-l}K_h
       \sum_{\substack{b_1+\cdots+b_l=h\\ b_i\ge1}}
       \frac{1}{b_1!\cdots b_l!}.
\]
This starts at \(K_D=2^D\), also covering \(D=1\) with no basis choices.
At least one index remains even at \(m=d(D-1)+1\).
In the spanning case \(0<M\le\epsilon\|df(x)\|\) forces both factors on the right to be positive.
Normalizing \(df(x)\) and subtracting two steps of the same remaining index gives (2) with \(C_{d,D}=2K_1\).
For \(\epsilon=0\) only the annihilator case is possible.

At an invertible \(X\), the linear term in \(\det X\det(I+X^{-1}H)\) is \(\det X\,\mathrm{tr}(X^{-1}H)\).
The trace functional on \(H\) has Hilbert–Schmidt dual norm \(\|X^{-1}\|_{\rm HS}\), attained on the normalized adjoint of \(X^{-1}\).
This norm is at least \(1/s_{\min}(X)\), giving (1) when \(s_{\min}(X)\le\epsilon\).
At a singular matrix the left side vanishes even if the differential does too.
The determinant is a nonzero polynomial of degree \(r\) on \(\mathbb C^{r^2}\), so the same threshold on \(m\) with \(d=r^2,D=r\) applies.

The proof uses only direct polynomial and linear algebra calculations, with no outstanding external source dependency identified.
The [marked star](../../claims/Yin_C_F0442_v1.md#statement) provides a binary pattern for comparison.
An application still needs additive matrix sums and the singular value hypothesis at every corner.
For \(r>1\) a two-element matrix set already has width zero in some direction, so the binary pattern alone gives no constraint on a prescribed larger set.
The estimate permits any number of alternatives per set but selects only some index.
This review covers neither the probabilistic construction nor completion of [Axis A](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Grid width](../../claims/Yin_C_F0496_v1.md#statement) | All parameters, uniform linear estimate, determinant specialization and quantifier on the selected set. |
| [Finding](#finding) | [Mixed differences](../../claims/Yin_C_F0496_v1.md#proof) | Complete proof including the maximum, disjoint bases, descent, normalization and degenerate cases. |
| [Finding](#finding) | [Marked star](../../claims/Yin_C_F0442_v1.md#statement) | Binary alternatives and the limits of the comparison only. |
| [Finding](#finding) | [Axis A](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Almost-sure research objective for context only. |

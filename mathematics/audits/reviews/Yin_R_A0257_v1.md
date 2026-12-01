---
author: Yin
---

# Independent review of legal repeated-label coefficient changes

Review time: 2026-12-01T18:34 UTC.
Human record author: Yin.
The reviewer was outside the substantive development of C193 v4 and inspected its complete fixed statement and argument without reading development drafts or proof-generation discussion.
Earlier independent inspections of C193 v2 and v3 supplied no participation in the new proof.
The statement and proof were checked and an initial judgment was formed before the candidate assessment was read.
The final finite-window scope sentence was checked after clarification against the quantifiers already present in the model construction.
No new proof step or repair of the construction was supplied by this reviewer.

## Inputs and scope

The target is the final worktree revision of [C193 v4, Statement](../../claims/Yin_C_A0193_v4.md#statement) and [Argument](../../claims/Yin_C_A0193_v4.md#argument) inspected at the review time.
Coverage is the entire statement and argument, including equations (1)--(8), the compensation by original subgroup boundaries, actual complex ranks after denominator clearing, the graph-matrix criterion, the finite-tracial model, its finite-window quantifier and the regular-group exclusion.
Exact dependency and comparison interfaces are declared below.
This is no review of unrestricted three-term recovery or completion of A0003.

## Legal change, conditional elimination and exact model

The complete bounded result is mathematically supported under its stated hypotheses.
No unresolved mathematical gap remains in the reviewed statement or argument.
In particular, the clarified closing paragraph claims only the obstruction to one fixed finite moment window uniformly over the constructed family, as the proof establishes.

### Complex tensor error and actual subgroup correction

The intersection \(C_g=B\cap gBg^{-1}\) is a field: every nonzero member has the same inverse in both fields.
Conjugation \(c\mapsto g^{-1}cg\) therefore gives the stated embedding into \(B\), without implying that it is onto \(B\).
For \(c'=\sigma_g(c)\), the identity \(cg=gc'\) has the correct orientation.

The new pair sum minus the old pair sum expands to
\[
 l_2cg\otimes r_1-l_2c\otimes gr_1
 -l_2g\otimes c'r_1+l_2\otimes gc'r_1.
\]
Using \(cg=gc'\) in the first and last terms gives exactly
\[
 l_2g\,\delta(c')\,r_1-l_2\,\delta(c)\,gr_1.
\]
Thus equation (3) is the error added to the old external sum.
Subtracting this error from the old subgroup contribution restores the original complex tensor identity.
The minus sign in this compensation is compatible with the target's statement that the error is cancelled by subgroup terms.

For \(b\in B=\mathbb C(h)\), the derivation identity and inverse identity for \(\delta b\) are identities in \(U\otimes_{\mathbb C}U\) with the specified outer actions.
They start from \(\delta h=\Psi_h(1,1)\), and a rational expression involves finitely many ring operations and actual inverses.
Therefore each \(\delta b\) is a finite sum of \(h\)-boundaries.
Multiplying on the outer sides preserves the label, so both terms of the error have this property.
No balancing over \(B\), centrality of \(B\), or equality of the two coefficient positions is used to establish the complex identity.

After the finite correction, include \(u\) and every first and second tensor factor in the common-denominator construction.
It gives bounded affiliated units \(s,t\) with all corrected factors bounded after left multiplication by \(s\) and right multiplication by \(t\), and with \(su,ut\) bounded.
The accepted finite-tracial construction is recorded in Lin00-U001.
These outer multiplications are injective complex-linear maps on the factors, preserving nonzero simple tensors and their complex rank one.
There are still at most two displayed external simple tensors at the repeated label, and the total external budget remains at most three.
The finite number of subgroup terms may increase, as allowed.

The original-witness correspondence in C131 uses
\(\Theta\Psi_g=[\rho_g,\Theta(\,\cdot\,)]\) and the negative choice of finite-rank witnesses.
It consequently restores the original commutator equation for the same \(u\).
Changing the two bounded fraction pairs is permitted by that existential equation.
The argument proves a legal change of actual original witnesses, rather than only an identity after balancing.

### The graph matrix and sufficient root condition

The binomial-unit assumption makes \(a\mapsto l_i a\) injective on the right \(B\)-space \(A=B+gB\), for each nonzero \(l_i\).
In the failure configuration, \(E_3\) lies in the four-dimensional sum \(E_1\oplus E_2\) and is complementary to both summands.
Its first projection and second projection are isomorphisms.
This gives the unique right \(B\)-linear isomorphism \(T:A\to A\) used in (5).

For \(a=a_0+ga_1\),
\[
 ca=ca_0+g c'a_1.
\]
Thus left multiplication by \(c\in C_g\) preserves \(A\) and has matrix \(\operatorname{diag}(c,c')\) in the right basis \((1,g)\).
Since \(B\) is commutative, the stated determinant is the ordinary determinant over the field \(B\).
Its vanishing gives a nonzero \(a\in A\) with \(T(a)=ca\).

The vector \(l_1a+l_2ca\) is nonzero: its component \(l_1a\) in \(E_1\) is nonzero, and the two summands are complementary.
It belongs to both the unchanged third plane and the new first plane.
In particular the new first factor cannot vanish.
The legal coefficient change and subgroup compensation leave a valid original solution with the same labels.
If a factor disappears, the zero-, one- or two-external-term result of C193 v1 applies under the unchanged binomial assumptions.
Otherwise C193 v2's necessary pairwise disjointness excludes the displayed nonzero intersection for a hypothetical \(u\notin D_G\).
If all three labels coincide, the same term-count and intersection alternatives remain valid.
No division hypothesis on a larger subgroup is invoked.

Every complex scalar belongs to \(C_g\) and is fixed by \(\sigma_g\).
A constant eigenvalue therefore supplies the required coefficient.
The denominators of the actual entries of \(\mathsf T\) can be cleared by a nonzero polynomial in \(h\), independent of the scalar parameter \(\lambda\).
The resulting numerator vanishes identically in \(h\) exactly when its finitely many coefficient polynomials all vanish at \(\lambda\).
This verifies the exact algebraic test.
The matrix from v2 with characteristic polynomial \(X^2-h\) supplies no root in \(B\), and in particular no constant root.
The target correctly treats it only as an abstract obstruction, without claiming its realization by original witnesses.
For nonconstant coefficients the condition remains the actual constrained equation in \(C_g\).

### The finite-tracial representation and binomial units

For odd \(N\ge1\), the second summand of the model sends \(h,g\) to the independent torus coordinates \(s,t\).
It makes both the group representation and the represented complex group algebra injective.
The trace averaging the two Haar integrals is faithful and normal on the displayed direct sum.
It is not the canonical group trace.

A nonzero rational function of \(\widehat h\) has null zero and pole sets on each summand, so \(B_0=\mathbb C(\widehat h)\) is an embedded field.
In a binomial \(b_0(\widehat h)+\widehat g b_1(\widehat h)\), the first component is \(b_0(z^2)+z^N b_1(z^2)\).
If it vanished identically, substitution of \(-z\) and oddness of \(N\) would force both rational coefficients to vanish.
Otherwise its zero set on the circle is null.
In the second summand, conditioning on \(s\) leaves a nonzero affine expression in \(t\) except on a null exceptional set.
That expression has a null zero set.
This establishes affiliated invertibility on both summands.
Commutativity gives the left binomial assertion as well.

For \(f_1\), the numerator and denominator are \(\widehat g,1\).
For \(f_2\), they are \(\widehat h^N,\widehat g\).
They lie in the stated binomial space, have actual unit denominators, and are independent over \(B_0\) because the second coordinate \(t\) is not a rational function of \(s\).
Thus both fractions are outside \(B_0\).
Their difference has first component zero and second component \(t-s^Nt^{-1}\).
The second component vanishes only on the Haar-null set \(t^2=s^N\).
The kernel projection is consequently the first central summand and has trace exactly one half.
The difference is nonzero and is not an affiliated unit.

### Finite windows and the actual regular representation

Haar integration gives precisely
\[
 \tau(\widehat h^a\widehat g^b)
 =\tfrac12\mathbf1_{\{2a+Nb=0\}}
  +\tfrac12\mathbf1_{\{a=b=0\}}.
\]
Because \(\gcd(2,N)=1\), every nonzero solution of \(2a+Nb=0\) has
\((a,b)=(Nk,-2k)\) for a nonzero integer \(k\).
Its shortest symmetric word length in \(\mathbb Z^2\) is \(N+2\).
For each preassigned finite radius \(R\), choosing odd \(N\) with \(N+2>R\) therefore gives exact agreement on that ball, and hence on any prescribed finite set contained in it.
Both marked cyclic subgroups individually have Haar trace at every power.

The construction proves
\[
 \text{for every fixed finite }R,\quad
 \text{there exist a model and a difference depending on }R
 \text{ with the stated properties}.
\]
It does not produce one model agreeing with all canonical moments.
It also does not exclude moment checks whose radius is chosen after the expression.
The clarified final paragraph now preserves exactly this distinction.
At the nonidentity word \(h^{-N}g^2\), the trace is one half, so each particular model explicitly fails canonicality outside its chosen window.

For arbitrary actual \(h,g\) in a torsion-free group, the factorization
\[
 g-g^{-1}h^N=g(1-g^{-2}h^N)
\]
has the correct multiplication order and needs no commutativity.
If \(g^{-2}h^N=e\), the difference is zero.
Otherwise this word has infinite order.
Its regular action on its right cosets is a sum of bilateral shifts, and the cyclic calculation makes \(1-g^{-2}h^N\) an affiliated unit.
Multiplication by \(g\) preserves invertibility.
Thus the short difference is always zero or a unit in the actual regular representation.
The model's first summand forces that nonidentity word to act as the identity on positive trace, explaining exactly which regular-group fact it fails.

### Limits and source applicability

The direct checks establish the legal coefficient change, its sufficient graph-plane criterion, the exact noncanonical model and the regular-group exclusion of the short formula.
They do not solve the constrained determinant equation for all original witnesses or prove a dichotomy for arbitrary pairs of binomial fractions in actual regular groups.
The finite-window example does not produce an original-group counterexample or a surviving original three-boundary witness.

C140 and C100 were read only to check the stated comparison with other noncanonical tracial models.
Their constructions are not needed for this self-contained two-summand example and were not re-audited here.
The common-denominator and finite-tracial affiliated-algebra foundations were reused at their recorded scope.
The actual tensor and cyclic interfaces were checked directly.
No formal verification, numerical evidence, exhaustive literature-priority conclusion or Task-completion conclusion is claimed.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Legal change, conditional elimination and exact model](#legal-change-conditional-elimination-and-exact-model) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Legal change, conditional elimination and exact model](#legal-change-conditional-elimination-and-exact-model) | [C193 v4 statement](../../claims/Yin_C_A0193_v4.md#statement) | Entire statement: legal original-witness change, sufficient determinant condition, model with the fixed-window quantifier and regular-group exclusion. |
| [Legal change, conditional elimination and exact model](#legal-change-conditional-elimination-and-exact-model) | [C193 v4 argument](../../claims/Yin_C_A0193_v4.md#argument) | Entire final argument, equations (1)--(8), all examples and the clarified distinction between a fixed uniform window and an expression-dependent window. |
| [Legal change, conditional elimination and exact model](#legal-change-conditional-elimination-and-exact-model) | [C193 v2 statement](../../claims/Yin_C_A0193_v2.md#statement) | Original witness scope, cyclic coefficient field, both binomial-unit assumptions and at most three external rank-one terms. |
| [Legal change, conditional elimination and exact model](#legal-change-conditional-elimination-and-exact-model) | [C193 v2 disjointness](../../claims/Yin_C_A0193_v2.md#a-necessary-four-dimensional-configuration) | The necessary four-dimensional, pairwise-disjoint endpoint configuration for a hypothetical failure, including repeated labels. |
| [Legal change, conditional elimination and exact model](#legal-change-conditional-elimination-and-exact-model) | [C193 v2 failed coefficient change](../../claims/Yin_C_A0193_v2.md#repeated-labels-and-a-failed-change-of-coefficients) | Contrast with arbitrary B-linear recombination and the abstract matrix with no B-eigenvalue; no claim of its witness realization. |
| [Legal change, conditional elimination and exact model](#legal-change-conditional-elimination-and-exact-model) | [C193 v1 one term](../../claims/Yin_C_A0193_v1.md#one-rank-outside-the-subgroup) | Zero- and one-external-term recovery and the rational subgroup-boundary identity used when terms vanish. |
| [Legal change, conditional elimination and exact model](#legal-change-conditional-elimination-and-exact-model) | [C193 v1 two terms](../../claims/Yin_C_A0193_v1.md#two-ranks-outside-the-subgroup) | Recovery after fewer than three nonzero external pairs remain, under the retained binomial-unit hypotheses. |
| [Legal change, conditional elimination and exact model](#legal-change-conditional-elimination-and-exact-model) | [C189 endpoint interface](../../claims/Yin_C_A0189_v1.md#endpoint-spaces) | Actual complex rank decomposition and clearing/restoring common outer denominators. |
| [Legal change, conditional elimination and exact model](#legal-change-conditional-elimination-and-exact-model) | [C131 original equation](../../claims/Yin_C_A0131_v1.md#statement) | The original existential bounded fractions and finite-rank commutator equation, allowing a different fraction pair for the same u. |
| [Legal change, conditional elimination and exact model](#legal-change-conditional-elimination-and-exact-model) | [C131 tensor interface](../../claims/Yin_C_A0131_v1.md#balancing-and-ordinary-finite-rank) | Complex tensor boundary signs, finite-rank identification and reconstruction of original bounded witnesses. |
| [Legal change, conditional elimination and exact model](#legal-change-conditional-elimination-and-exact-model) | [Cyclic calculation](../../ledger/Yin_L_A0002_v1.md#cyclic-rational-functions) | The cyclic coefficient field and affiliated invertibility of one minus an actual infinite-order group element. |
| [Legal change, conditional elimination and exact model](#legal-change-conditional-elimination-and-exact-model) | [Common denominators](../literature/Lin00/Yin_U001.md#bounded-fractions-and-common-denominators) | Accepted finite-tracial construction applied to all corrected tensor factors and u, producing bounded affiliated-unit outer denominators. |
| [Legal change, conditional elimination and exact model](#legal-change-conditional-elimination-and-exact-model) | [Finite-trace foundations](../literature/MSY23/Yin_U004.md#msy23-u004) | Reused affiliated-algebra, invertibility and direct-finiteness foundations at the recorded scope. |
| [Legal change, conditional elimination and exact model](#legal-change-conditional-elimination-and-exact-model) | [C140 statement](../../claims/Yin_C_A0140_v1.md#statement) | Comparison only: finite-ball agreement in noncanonical tracial representations with witnesses depending on the ball. |
| [Legal change, conditional elimination and exact model](#legal-change-conditional-elimination-and-exact-model) | [C100 statement](../../claims/Yin_C_A0100_v1.md#statement) | Comparison only: abelian noncanonical models and their explicit separation from regular-group assertions. |

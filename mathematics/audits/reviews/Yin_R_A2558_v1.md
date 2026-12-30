---
author: Yin
---
# Uniform rank comparisons for growing integral matrices and exceptional parameters

## Finding

At 2026-12-30T17:24 UTC an isolated agent for Yin independently checked the full [statement](../../claims/Yin_C_A2579_v1.md#statement) and [argument](../../claims/Yin_C_A2579_v1.md#argument) of C2579 v1.
The reviewer had no part in developing the proof and received the fixed mathematics, the specified direct inputs and the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), without prior findings or development discussion.
The argument establishes the uniform radius assertion, (2)–(5) and their cost consequences, and (6) under either stated hypothesis on the coefficient limit.

### Common limiting rank

For the bounded criterion, each fixed matrix of relations has rank tending to zero by the sum of the entry ranks, and multiplication and adjoints preserve the zero-rank ideal in the limit.
Thus the [cluster construction of C1128](../../claims/Yin_C_A1128_v1.md#limiting-ranks-and-projections) gives a normalized Sylvester rank on the quotient by the limiting relations.
The marked unitaries together with the base generate the algebraic crossed product, since any twist in writing a group element as a marked word can be removed by a unitary in the base.
For each fixed polynomial matrix the spectral measures of the squared modulus have support in a common compact interval and converge weakly by moments.
Mass off zero gives the required lower bound on every cluster rank, while the assumed coefficient ranks give equality on the base.
This is the direction of comparison in [C2578 (1)](../../claims/Yin_C_A2578_v1.md#groups-and-crossed-products) with trivial kernel.
No greatest-rank hypothesis from the full criterion of C1128 is needed.
Every nonprincipal ultralimit therefore agrees with the spatial rank.

The same weak convergence gives the fixed affine slopes by integration of \(u\mapsto(1+u)^{-1}\).
Listing the adjoints explicitly meets [C972 (1)–(2)](../../claims/Yin_C_A0972_v1.md#a-pointwise-criterion) and [C958](../../claims/Yin_C_A0958_v1.md#a-uniform-test).
Their slope at \(\sqrt t D\) is \(h_t(D)\), so a further unrestricted scalar slot covers all \(t>0\).
The fixed shapes suffice for the ranks, the relative inverses and the joint words in projection entries, including when coefficients share slots.

For the tensor models, reduction modulo commutations and group relators leaves a finite sum over distinct group elements with coefficient polynomials.
The squared \(L^2\)-norm of this sum in the limit is the sum of the squared \(L^2\)-norms of those coefficients.
Faithfulness reduces every vanishing relation to the indicated generators, each of which vanishes eventually or in limiting rank.
The tensor traces also give convergence of all joint moments for the bounded lists.

### Compactness and the quantifiers

The normalized bound in (1) is exactly the hypothesis on [integral models in C2499](../../claims/Yin_C_A2499_v1.md#integral-models).
On the resulting subsequence \(U_i,V_i\) have joint moment convergence by continuous approximation of the square root on \([0,1]\), and convergence of every fixed polynomial matrix rank by the regular-expression conclusion there.
The inverse of \(I+y_i^*y_i\) is injective even for affiliated \(y_i\), so \(V_iU_i^\dagger\) recovers the original coordinate at every evaluation.
Adding its graph equations from C1128 and projecting out the auxiliary columns leaves precisely the desired solution space, with fixed enlarged shapes.

A failure of the radius assertion permits \(j\to\infty\) and agreement radii tending to infinity simultaneously.
Diagonal extraction on the free group gives one limiting normal subgroup for both markings, and the first family puts the common quotient in \(\mathcal F\).
Using the same scalar subsequence gives comparison to the same limiting tuple on both sides, uniformly in the slots.
Restriction of the regular trace to the marked subgroup preserves all these evaluations in an overgroup.
For (2), a violating sequence can likewise be taken with \(j\to\infty\) and \(\delta\downarrow0\).
Subtracting \(n-r(D)\) removes exactly the kernel from \(h_{\delta^{-2}}(D)\), whose remaining integrand is at least \(1/2\) on \(0<|D|\le\delta\).
Uniformity in the scale transfers this bound to a single limiting expression, where the residual integral tends to zero by dominated convergence.
Fixed slots in (2) are essential to this last step.

### Polynomial tests and cost

Allowing the scalar monomials as slots gives subsequential convergence in supremum norm over the entire parameter space.
If no tail admitted a finite \(\eta\)-net, successive later indices could avoid the \(\eta\)-balls around all preceding choices, contradicting this convergence.
For the finite set of centers, [C1022 (2)](../../claims/Yin_C_A1022_v1.md#polynomial-sublevels) applies to the affiliated algebra with its normalized Sylvester rank and central polynomial variables.
Finite equations suffice by Noetherianity in finitely many variables, as used in [its interpolation argument](../../claims/Yin_C_A1022_v1.md#interpolation-at-a-point).
The grid bounds the center's oscillation by \(\eta\), and two approximation errors give \(3\eta\).
In one variable the sublevel at the center's supremum minus \(\eta\) is proper even without attainment of that supremum.
Its finite exceptional set gives the same \(3\eta\) bound by also comparing the two suprema.
Empty tails are vacuous.

With at most \(h\) words, collecting coincident labels and padding by zeros keeps one fixed expression.
The [one-site estimate of C2488](../../claims/Yin_C_A2488_v1.md#the-two-upper-bounds-on-height) for the trivial subgroup and the [coefficient calculation of C2577](../../claims/Yin_C_A2577_v1.md#from-group-coefficients-to-cost) bound each collected coefficient's cost by \(h\) times the group cost.
Row and column compression cannot increase any singular value.
Thus for \(mN\)-by-\(nN\) matrices the sum of the costs of all \(N\)-square coefficient blocks of both matrices is at most \(mnh^2 C\) after division by \(N\).
Using (4) with \(\varepsilon/2\) and the value at zero excludes even equality at the loss threshold in (5) outside the finite set.
Along \(j\to\infty\) with \(|q|\to\infty\), bounded \(\Phi(X)\) and fixed positive loss, any bounded subsequence of \(\Phi(Y)\) contradicts this exclusion.
For \(s'\) additions, [C2488 (9)](../../claims/Yin_C_A2488_v1.md#size-of-the-two-factors) gives \(\Phi(Y)\le (s'/N)\log 5+m\log 2\) with the allowed free operations, proving the circuit consequence.

### Crossed product in the second factor

For the constant tuple \(x\) and the converging integral tuple, [C2499 (2) and parts 1–2](../../claims/Yin_C_A2499_v1.md#comparing-the-mixed-ranks) supply domination, the tensor rank formula and hence equality over \(E(x)\otimes D_0\) by commutativity of \(D_0\).
The bounded base \(A\otimes D_0\) inherits this equality.
The second-leg unitaries normalize that base, have their twists in it and satisfy the off-identity trace condition by factorization.
C2578 (1) with trivial kernel gives equality on \(A\otimes D_1\).
The separate closure comparison of C2499 now includes \(x\) and all the \(y_i\) in the respective factors by hypothesis.
Mixed polynomials are finite sums of separate polynomial tensors, so the ultralimit prescription applies to the original evaluations without choosing model lifts of the crossed product unitaries.
The regular group law gives the special case \(D_0=\mathbb C\).

All nonprincipal ultrafilters yield the same fixed ranks, and transformed joint moments factor by legs.
[C1077](../../claims/Yin_C_A1077_v1.md#coordinates-on-the-generators) and [C1074](../../claims/Yin_C_A1074_v1.md#spectral-measures-and-inverse-operations) therefore give weak spectral convergence and fixed slopes even for affiliated limits.
C972 and C958 give a rank error tending to zero uniformly in \(q\).
At zero the limiting rank is \(r(X)\) by the state normalization, so C1022 makes its sublevel at \(r(X)-\varepsilon/2\) finite.
Along any sequence with \(|q|\to\infty\), eventually \(q\) avoids this set and the rank error is less than \(\varepsilon/2\), giving the strict inequality in (6).

The cited fixed inputs cover the substantive source uses at these interfaces.
I found no missing source at this scope and did not re-audit their upstream proofs or external references.
The result gives neither a growth rate for the cost nor the omitted-zero lower bounds of the Task, and makes no determination of membership in \(\mathcal F\) for the example groups.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2579 statement](../../claims/Yin_C_A2579_v1.md#statement) | All measurements, normalizations, family and parameter quantifiers, (1)–(6), rectangular and circuit consequences. |
| [Finding](#finding) | [C2579 argument](../../claims/Yin_C_A2579_v1.md#argument) | Whole proof including both crossed product applications, scalar compactness, spectral tails, polynomial tests, coefficient costs and the cited direct interfaces. |

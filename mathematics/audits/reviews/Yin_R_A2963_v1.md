---
author: Yin
---

# Independent review of simultaneous log volumes in C2972 v1

## Finding

At 2027-01-01T22:30 UTC an isolated agent for Yin reviewed the complete statement and argument of C2972 v1.
The reviewer had no part in development and received the fixed mathematics, the relevant [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), the specified sources and the review instructions without prior findings or proposer discussion.
I find (1)–(3) proved at their stated quantifiers.
I checked the cited upstream arguments for the uses below, with no reliance on a regular join bound.
This review covers neither the other conclusions of those materials nor completion of the determinant questions.

### Source and normalization

I accept the finite realization in the proof of [BCDL15, arXiv:1306.6434v1, Theorem 7.1, p. 15](../../literature/pdf/BCDL15--arxiv-v1.pdf#page=15) for the bounded invertibles used here.
I checked the Horn index convention on pp. 2–3, the positive criterion on pp. 6–7 and the relevant definitions and deductions on pp. 8–15.
The finite Horn theorem and the flag intersection theorem enter as established inputs without a new review of their proofs.
APS17 is a comparison only.

With the source's subdivision size denoted by \(d\), the ambient intersection bounds are \(\ell/d\) by §5.4, as required in Lemmas 6.1 and 6.2.
Lemma 6.1 bounds \(\tau(P\wedge E(t))\) below by \(u(t)=|F_I\cap[0,t]|\).
At interior points of \(F_I\), deleting any subprojection of \(P\) of trace at most \(u(t)\) leaves an intersection with \(E(t+\delta)\) of trace at least \(u(t+\delta)-u(t)>0\) for small \(\delta>0\).
This gives the singular value comparison in (33) by right continuity, with factor \(d/r\) in (32) from the corner trace.
Inverse images of flags preserve these dimensions because the operators are invertible.

There is a further misprint in [p. 13, (36)](../../literature/pdf/BCDL15--arxiv-v1.pdf#page=13).
With \(Q=C\cdot P,\ R=BC\cdot P\) and \(U=W_{Q,P}, V=W_{R,P}\), the first determinant in the \(R\) corner requires \(VAR\) in place of the printed \(VAP\).
Indeed \(A\) carries the range of \(R\) onto that of \(P\).
C2972 already uses the preceding common-corner factorization
\[
                 (PAV)(V^*BU)(U^*CP)=PARBQCP=P.
\]
Transporting the first two factors by \(V\) and \(U\) gives \(VAR\) and \(UV^*BQ\), preserving the normalized determinants.
Thus (32) gives (35) for \(r>0\), and the empty triple is automatic.
The corrected log integral at the end of Corollary 6.4 follows from §5.3.
Inverting the product reflects the third index set by \(k\mapsto d+1-k\) as in (4).
Multiplication of (37) by \(d\) and exponentiation give exactly (21), and total log additivity gives (20).
These checks resolve the source issues for the invoked realization.

### Simultaneous construction

The [auxiliary factor](../../claims/Yin_C_A2870_v2.md#spectral-intervals-of-trace-one) is diffuse, and the original right coset decomposition preserves all three laws with the matrix trace divided by \(m\).
Right multiplication by \(s\) preserves the first list, and inversion reverses the cells and negates their logarithms.
Consequently the finite singular value decompositions leave just one intervening unitary after reversing the second diagonal.
Both the geometric and arithmetic cell means of \(a\) converge to \(a\) at continuity points and stay in \([\kappa,R]\), giving vanishing normalized square distance.
For large \(d\) divisible by \(m\), [C2967's compression](../../claims/Yin_C_A2967_v1.md#balanced-selections-approximating-a-sorted-diagonal) uses \(d/m\) copies and \(d\) spectral pieces of summed trace one.
The pieces reduce \(K_n\), and taking identity coefficients contracts the trace square norm in the [full orthogonal approximation](../../claims/Yin_C_A2919_v1.md#removing-a-diagonal-ambiguity-in-the-orthogonal-approximation).
This yields the required identity columns under [C2951's convention](../../claims/Yin_C_A2951_v1.md#comparing-the-volumes).

The root difference estimate has multiplier at least \(2\sqrt\kappa\), and inversion costs at most a further factor \(1/\kappa\).
The relative singular values lie in \([\sqrt{\kappa/R},\sqrt{R/\kappa}]\).
A normalized Hilbert–Schmidt error \(b>0\) loses at most fraction \(b\) above threshold \(\sqrt b\).
Intersecting the remaining space with the high spectral spaces in both directions and using [C1192's tail identity](../../claims/Yin_C_A1192_v1.md#area-between-tails) gives the claimed \(O(\sqrt b+b)\) bound before the Lipschitz logarithm.
All constants here may depend on the fixed regularization.

For \(q=\infty\), [C2967's phase argument](../../claims/Yin_C_A2967_v1.md#attainable-spectral-phases-of-the-distinguished-label) damps each prescribed finite set of nonzero moments by choosing tensor powers before multiplication tolerances.
For the previously fixed \(d\), the finitely many rotated copies of the limiting circle law have the same arc masses.
Matching eigenvectors inside arcs of diameter \(h\) leaves squared normalized error at most \(h^2\) plus four times the unmatched fraction.
Conjugating all labels preserves the tests, while tensoring the target product by an orthogonal preserves its normalized singular list.
Repetition and permutation implement the target compression independently of the change of basis.
Realification doubles each singular multiplicity and uses two copies of that real compression.

The [C2966 transfer](../../claims/Yin_C_A2966_v1.md#the-simultaneous-dyadic-approximation) sets \(W_s=s^{-1}WL\) on the final copies, preserving admissibility and exact transport.
After the operator tolerance is fixed, [C2962 (2)](../../claims/Yin_C_A2962_v1.md#simultaneous-approximation) bounds every required index sum by \(9|\mathcal E|(N_0-1)C/D\) in the final dimension \(D\).
Thus amplification controls the entire finite range without changing the prior tolerances.

### Arbitrary weights and tensor orders

The [congruence in C2961](../../claims/Yin_C_A2961_v1.md#shifted-real-volumes) works at zero shift since each tensor sum dominates \(\kappa^N I\).
The [trace differentiation in C1192](../../claims/Yin_C_A1192_v1.md#expansion-in-a-positive-direction) works for any bounded positive invertible congruence factor since the exponential path has uniform positive bounds at each fixed \(N\).
The removed half log trace is \(Nv(C_0)\), and the relative operators are \(S^*S\) and \(T^*T\).
Their independent spectral coordinates give (4) even for correlated weights.
Using common independent uniform arguments, each positive sum is at most \(\exp(2\sum_i|z_i-z_i'|)\) times the other, including when some weights vanish.
The supremum of the normalized errors is therefore at most \(\|\ell_S-\ell_T\|_1<\eta\), and restoring the base volume adds less than \(\eta\).

The Bernoulli product gives the single weighted gain.
For the [constant paths](../../claims/Yin_C_A2966_v1.md#what-the-constant-paths-remove), \(Z=\sum_i z_i\) is centered by unitary conjugacy.
The weighted arithmetic-geometric mean and the maximum exponent bound their gain between zero and \(\mathbb E|Z|/(2N)\le\log(R/\kappa)/(4\sqrt N)\), including both endpoints.
This proves (3) and permits choosing \(N\) anew before the assignment at each \(n\), without passing to a logarithm at zero regularization.
Only the real volume comparison is uniform over all orders and weights.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2972 v1 statement](../../claims/Yin_C_A2972_v1.md#statement) | All hypotheses, simultaneous estimates (1)–(3), unsubtracted volumes and diagonal choice. |
| [Finding](#finding) | [C2972 v1 argument](../../claims/Yin_C_A2972_v1.md#argument) | Entire proof, finite source realization, upstream applicability, both lists, table and lattice constraints, and uniform tensor comparison. |

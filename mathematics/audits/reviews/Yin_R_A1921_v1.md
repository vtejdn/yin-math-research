---
author: Yin
---

# Independent review of partial input domains and recovery over the center

## Finding

At 2026-12-26T12:46 UTC I independently checked the full statement and argument of [C1954 v1, initial decision](../../claims/Yin_C_A1954_v1.md#decision-initial) for Yin.
I was the reviewing agent in a separate context and took no part in developing the proof.
I formed my findings from the fixed mathematics, the [A0003 v3 contract](../../tasks/Yin_T_A0003_v3.md#contract) and the necessary inputs before checking the decisions and review scopes of the dependencies.
I received no development discussion, author defense or prior verdict on C1954.

The proof is correct at the stated scopes.
In the direct sum assertion I read “constant parallel sum” as the **positive constant ordinary sum** \(\sum_j s_j(x)\) for realizations of the same element, as dictated by the direct sum and the summed diagonal trace.
That wording would be clearer with the formula.
The argument gives no test based on a harmonic sum or a zero total.

### Recovering the projection

The actual range requirement precedes application of the output matrix.
C1953 gives the square rational \(C\) and agreement \(YE=ZE\) even if \(Y\) is only known to be affiliated over the subgroup.
Thus \(E=P_C\) lies over \(R\) and \(s(x)=k-r_x(C)\).
All uses of the converse concern outputs over \(R\) in the prescribed free extension.

For separation the order of the ideals matters.
If \(v\not\preceq w\), take \(a\in P_v\setminus P_w\).
The word ball formula applied to the range support of \(a\) gives \(H(a)\) with support \(z(a)\), zero near \(v\) and invertible near \(w\).
The supports of the \(H(a)\) are central, so products retain invertibility on their intersection even when the factors do not commute.
The two finite covers, first of the zero set required and then of the set requiring invertibility, give the asserted positive separator by summing products times their adjoints.
Empty sets allow the stated empty product or sum.

Write \(C_0=C^{\oplus q}\), choosing \(q\) so the minimum \(a\) on \(\uparrow K\) is integral.
For \(a>0\) the left multiplier gives full row rank of \(N=VC_0\) on \(\uparrow K\).
The exceptional clopen set is disjoint from \(\uparrow K\), so the separator \(t\) exists and vanishes on all of \(\uparrow K\) by ideal inclusion.
Positivity makes \(NN^*+tI_a\) a unit globally, and matrix inversion over \(D\) applies before taking any quotient.
On \(\uparrow K\) the rational matrix \(P=N^*(NN^*+tI_a)^{-1}N\) is the initial projection of \(N\), of rank \(a\), dominated by the initial projection of \(C_0\).
Equality on \(K\) follows by faithfulness on the difference of these projections.
Each entry of \(C_0(I-P)\) is rational and vanishes on \(K\), so it vanishes throughout \(\uparrow K\).
There \(C_0=C_0P\) gives rank at most \(a\), hence exactly \(a\), and equality of the initial projections follows again.
For \(a=0\) the entries of \(C_0\) themselves vanish throughout \(\uparrow K\).
Taking the first diagonal block of \(I-P\), with \(P=0\) in this last case, gives the required representative of \(E\).

### The individual test

For each maximal ideal the same realization works on the whole compact set \(K=\{x:x\preceq y\}\).
The preceding argument needs the maximum only on \(\uparrow K\).
The clopen set \(U_0\) of agreement and constant positive rank contains \(K\), so no point of its complement precedes \(y\).
The separator \(t_y\) therefore cuts the rational representative down to that set while staying invertible at \(y\).
On this cut the sum of the diagonal entries of \(E\) has strictly positive center-valued trace everywhere.
The conjugates of its support by \(W_{B-1}\) join to the whole cut, giving full support of their corresponding positive sum \(d\) there.
Consequently \(a_y=d t_y\) has both supports equal to \(z(t_y)\).
The identity
\[
 u a_y=\sum_{g\in W_{B-1}}\sum_i (Z_g\widetilde E)_{ii}\,g^{-1}t_y
\]
uses the prescribed order of the factors and holds in \(U\) because \(t_y\) vanishes outside the cut.
For central \(u\) replace \(Z_g\) by \(gZ\).
This avoids evaluation of a general \(u\) in any quotient of \(R\).
Every \(P_x\) lies in a maximal \(P_y\), so \(a_y\notin P_y\) implies \(a_y\notin P_x\).
A finite subcover makes the sum of \(a_ya_y^*\) a unit, yielding the claimed rational expression for \(u\).
For rational \(u\) the zero constraint gives full surviving dimension.
Direct sums preserve the actual input condition coordinate by coordinate, and the output permutation puts the blocks in the order of the stack.

### Exact loss and the obstruction

For arbitrary index, \(e=bb^\dagger\) belongs to \(R\) even when it is unavailable in \(D\).
The identity \(L(I_k-LZ)=L^2(Y-Z)\) gives precisely the kernel of \(Y-Z\) on \(e\) and the full space off \(e\).
On \(e\), \(LZE_Z=E_Z\) implies \(ZLZE_Z=YE_Z\), and off \(e\) both sides vanish.
Hence the rational witness \(ZLZ\) realizes \(E_Z\) globally.
For every realization the witness \(Z\) from (1) gives \(E\le P_{Y-Z}\le E_Z\).
For any indicated rank \(\rho\), factoring a matrix and its initial support through one another gives
\[
 \rho(I_k-E_Z)=\rho(L(I_k-LZ))=\rho(L-LZL)
 \le \rho(Y-Z)\le \rho(I_k-E)
\]
when \(Z\) witnesses that \(E\).
All comparisons through \(\rho(Y-Z)\) hold for every \(Z\).
Indeed conjugating \(L-LZL\) by \(L+(1-e)I_k\) gives \(L(I_k-LZ)\), and \(L^2(Y-Z)\) has rank at most \(\rho(Y-Z)\).
The last inequality follows from \(Y-Z=(Y-Z)(I_k-E)\).
Taking the two infima proves (5) without faithfulness or attainment, including \(e=0,1\).

At finite index a positive maximum at \(x\in F_e\) would propagate both the projection representative and its positive rank to every \(y\succeq x\).
The rational equation \((I_k-LZ)\widetilde E=0\) propagates as well, forcing the representative to vanish at the chosen \(y\notin[e]\).
This proves the strict increase assertion, and \(s(x)=k\) is impossible, so the gap for \(I_k-E\) gives \(1/B\).
The clopen support of the loss is exactly \(\{x:s(x)<k\}\).
It contains \(F_e\) and can be confined to each prescribed clopen neighborhood \(O\) by the separator for \([e]\setminus O\) and \(X\setminus[e]\).
Indeed \(b^*(bb^*+t)^{-1}\) agrees with the inverse on the former cut, while (4) already loses nothing off \([e]\).
Approximation of the closed set from above proves the formula for the trace of the central support.
C788 supplies a positive contraction with nonempty \(F_e\) if \(D\ne R\), whereas \(D=R\) permits full survival.
C131 identifies this equality with deletion for all affiliated inputs of the given group.
The test conditional on finite scalar nilpotence index leaves the universal torsion-free question open.

### Source and coverage limits

I checked the four fixed proof interfaces and found no missing substantive source for these uses.
The selected bindings for [C1953](Yin_R_A1920_v1.md#review-bindings), [C420](Yin_R_A0362_v1.md#review-bindings) and [C788](Yin_R_A0740_v1.md#review-bindings) cover their respective arguments independently.
The [C131 finding](Yin_R_A0165_v1.md#review-bindings) is a self-review.
I checked its equalizer and finite-rank implications against the contract, including the two outer denominators for the same \(u\) and the sign of the commutator, using the [recorded JZ19 inputs](../literature/JZ19/Yin_U001.md#epic-rank-linearization) on the regular dominion and epic closure.
This review uses the established inputs at their indicated scopes and does not re-audit all transitive source proofs or certify Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1954 v1 statement](../../claims/Yin_C_A1954_v1.md#statement) | All of (1)–(6), both maximum sets, central and direct sum cases, the three infima, the closed set formula and the deletion test. |
| [Finding](#finding) | [C1954 v1 argument](../../claims/Yin_C_A1954_v1.md#argument) | Whole proof including separation, propagation of the amplified projection, local agreement for affiliated outputs, finite covering, realization and rank comparisons. |
| [Finding](#finding) | [C1953 v1](../../claims/Yin_C_A1953_v1.md#decision-reviewed-input-closures) | Actual input closures, necessity for subgroup affiliated outputs, realization for regular outputs, relative inverses and matrix inversion over the division closure. |
| [Finding](#finding) | [C420 v1](../../claims/Yin_C_A0420_v1.md#decision-reviewed-central-rank-tests) | Clopen central ranks with denominator bound, support saturation at radius \(B-1\) and the simultaneous left multiplier with \(a\) rows. |
| [Finding](#finding) | [C788 v1](../../claims/Yin_C_A0788_v1.md#decision-reviewed-maximal-ideals) | Faithful quotient ranks, closed order relation, maximal ideal cover, clopen approximation of the measure and the positive contraction witnessing failure of equality. |
| [Finding](#finding) | [C131 v1](../../claims/Yin_C_A0131_v1.md#decision-group-algebra-criterion) | The unrestricted equation detects precisely the regular closure for every affiliated input, hence deletion is equivalent to equality of the closures. |

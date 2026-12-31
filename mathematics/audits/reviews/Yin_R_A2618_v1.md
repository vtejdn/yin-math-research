---
author: Yin
---

# Independent review of the scalar construction at every prime in C2636

## Finding

At 2026-12-31T00:20 UTC I found the full statement of C2636 v1 supported by its argument and the direct inputs below.
I conducted this initial review as an isolated agent outside proof development, with the fixed Claim, the Task contract and the indicated mathematical inputs, without prior findings or proposer discussion.
I checked the uses of those inputs without recursively reviewing their earlier dependencies.

The inverse substitution on the shift is correct since \(\alpha(e_1^{-1}g)=e_0^{-1}h=g\).
Both substitutions are fixed words in the marks, so the finite word tests for the lamp groups suffice for the extensions.
The cyclic quotient of \(J_p\) by \(K_p\) is infinite and \(L_p\) is torsion-free, giving the asserted embedding of each finite subgroup into \(C_p\).
At infinity the action preserves positivity both for nonzero shift exponent and in the ordered lamp subgroup.

The difference of \(1-g\) and \(1-h\) has absolute value \(|1-g^{-1}h|\), so (4) gives injectivity and the uniform square-root bound by the circle law.
On \(E\), the relations \(gs=sh\) and \(Ys=h^2-g\) give exactly the same \(X\xi\) on the two separate axes in (5), even for \(p=2\).
The adjoint of \(X|_E\) has dense range in \(E\), so the adjoint of \((X|_E)^{\otimes d}\) has dense range in \(E^{\otimes d}\).
Thus \(FW\) is injective on the indicated subspace and preserves its matrix component in \(V\).
Polar decomposition gives dimension \(p^{-d}b_B(u)\) for the closure of the range of \(W\) with the summed trace, regardless of angles between input spaces.
Continuity preserves the inclusion of its \(F\)-image in \(V\) tensored with the auxiliary space.
The quadratic form bound and injectivity of \(T\) prove (3) for every \(u>0\).

For (6) the second restriction costs at most the dimension of the low spectral projection of the padded matrix, since the restriction is the kernel of that projection composed with \(F\).
The padding costs zero because \(u/v<1\).
On any nonzero remaining vector the quadratic form of \(T\) would strictly exceed \((u/v)v\) times its squared norm.
The product trace and the union bound give the other cost in (6).
With \(N=p\) in C2179, both powers become \(u^{1/(2d+16)}\) and the defect remains \(O(p^{-p-2})\).
The endpoint \(u=1\) uses scalar trace one.
The lower coefficient absorbs \(p^{-p-2-d}\) and the fixed translation of \(t\), with a threshold allowed to depend on \(p\).
For every prescribed \(0<\gamma<10^{-9}\) the resulting lower bound has divergent integral in \(t\), while the fixed word controls the positive logarithm.

Formal selfadjointness is compatible with the word substitution.
Use the Gram expression for \(P\) and write the displayed direct product element \((z+z^{-1})T\) as \(zT+(zT)^*\) before substituting the two-letter words.
These representatives agree because \(z\) commutes with \(T\) in the product, and the latter expression is formally selfadjoint without imposing that commutation in the free group.
The independent circle factor has no atom at zero and has mass \(O(r)\) in absolute value through \(r\) for \(0<r\le1\).
The cuts at \(u/2\) and \(\sqrt u\) therefore preserve the lower rate and allow half the upper exponent.
Collection leaves only \(z\)-exponents \(1,-1\), ensuring infinite order.

The warning about torsion in products holds even for products of support elements.
Trace out all factors of \(T\) except the first \(J_p\).
In the resulting quadratic expression in \(X,Y\), the coefficient multiplying \(X^*X\) is strictly positive by injectivity and positivity of the padded matrix applied to the nonzero column in the first block.
The cross terms have nonzero \(s\)-exponent and \(Y^*Y\) involves only the identity and \(h^{\pm1}\), so the coefficient of \(g\) is strictly negative.
Since the identity coefficient of \(T\) is positive, \(zg\) and \(z^{-1}\) both survive in the support of \(Q\) and multiply to \(g\).

The distinct ordered differences of powers of two isolate the intended commutator for any fixed number of marks.
Both shifts have infinite order, so each finite subgroup embeds successively into products of its finite coordinate images, all elementary abelian at the same prime.
The recovered copy supplies order \(p\) and preserves both spectral laws by right cosets.
Finitely many step discontinuities suffice for each word test.
At infinity the functions have support bounded below, making the first differing coordinate available for the invariant order.
The solvable extension argument supplies left Følner sets and the unique extreme product gives the domain hypothesis of C2273.
Its Gram comparison includes zero and is uniform in coefficients and cut, and its integral assertion applies separately to both limit words.
For (2), a primitive period dividing \(qj\) but not \(j\) supplies the entire required prime power.
For a period \(m\mid j\), absence of \(q\)-torsion equates the two return conditions and the coefficient congruence supplies \(q^{1+v_q(j/m)}\) before multiplication by \(m\).

Finally the two axis kernels have zero intersection and dimensions summing to at most one.
Positive dimensions for both would give a nonintegral scalar nullity, precisely enough for the conditional matrix conclusion of C1114 on torsion-free groups.
Here the dimensions are \(1/p\) and vanish in the limit.
The examples refute both unrestricted bounds in A0006 v2 already at scalar size, leaving both torsion-free questions unresolved.

The direct mathematical sources cover the uses checked here.
C2274 identifies the two-shift construction and gives the finite-list proof.
I found no missing external premise in C2636 and did not recheck original publications or assess Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2636 statement](../../claims/Yin_C_A2636_v1.md#statement) | All quantifiers, both word polynomials, group properties, spectral assertions, congruences and general scalar comparison. |
| [Finding](#finding) | [C2636 argument](../../claims/Yin_C_A2636_v1.md#argument) | Whole argument including the two-axis calculation, trace estimates, word substitution, marked limits and conditional obstruction. |
| [Finding](#finding) | [C2179 statement](../../claims/Yin_C_A2179_v1.md#statement) | Fixed Gram template, injectivity, finite subgroups, convergence and both bounds at distance equal to the prime. |
| [Finding](#finding) | [C2179 argument](../../claims/Yin_C_A2179_v1.md#argument) | Lamp pair, shift convention, limiting groups and applicability of the uniform template and estimates. |
| [Finding](#finding) | [C2274 construction](../../claims/Yin_C_A2274_v1.md#passing-to-two-letters) | Arbitrary fixed list, word tests, order, Følner sets and cyclic counting for every allowed prime. |
| [Finding](#finding) | [C2273 statement](../../claims/Yin_C_A2273_v1.md#statement) | Uniform singular distributions and nonnegative logarithm at the limit. |
| [Finding](#finding) | [C2273 argument](../../claims/Yin_C_A2273_v1.md#argument) | Gram cuts, summed trace, domain and Følner hypotheses and scope of the integral conclusion. |
| [Finding](#finding) | [C1114 statement](../../claims/Yin_C_A1114_v1.md#statement) | Conditional torsion-free matrix conclusion from failure of complex strong Atiyah. |
| [Finding](#finding) | [C1114 scalar step](../../claims/Yin_C_A1114_v1.md#from-a-matrix-to-one-element) | Involutions in the unconditional passage and omission of this step for the conditional matrix. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace convention, individual and uniform lower bounds and remaining torsion-free scope. |

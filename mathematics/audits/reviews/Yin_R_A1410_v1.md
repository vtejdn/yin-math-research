---
author: Yin
---
# Subgroup coefficient lengths and the primes in two-row cancellation

## Finding

At 2026-12-23T17:53 UTC I independently checked the full [C1454 proposal](../../claims/Yin_C_A1454_v1.md#decision-initial) dated 2026-12-23T17:52 UTC for Yin.
I was a separate agent outside proof development.
I read the fixed proposal and the mathematical inputs used below in isolation, without proposer discussion, defenses or prior findings on this submission.
The proof establishes both length bounds, the primitive relation test and the stated sign conclusion under their given hypotheses.

The order hypothesis implies local indicability of \(H\), so C1453 applies on \(H\).
On \(xH\) the order transported to \(H\) is the pullback of the order on \(xHx^{-1}\) by conjugation, by right invariance.
Thus C1451 gives the required finite expression, and C1452 supplies the increasing leading maps on all of \(G\).
Each layer of the ambient series space carries the residue action, so the defining matrix inverses lift through its finite filtration and the \(N\)-th power of the reduction ideal acts by zero.
At each inverse in the expression the nonzero residue coefficient identifies the exact output label.
The operand and its residue inverse therefore give mutually inverse maps between the respective closed support segments and also between the strict segments at precision one.
Lifts supported on the same segments identify every successive layer with the corresponding residue space.
This proves bijectivity of both restrictions at every precision and justifies lifting the inverse.
For division by \(\pi\), multiplication by \(\pi\) identifies \(V_N\) with \(\pi V_{N+1}\) coefficientwise, so no forbidden label can appear upon division at the lower precision.

The minimizing preimage \(x=a_jh\) gives \(m_{h\eta_i}(a_j)=m_{\eta_i}(x)\le a_i\) for each nonzero component, with equality at \(j\).
Left multiplication by \(h\) preserves the row relation.
The lifted combination before division is invertible as a row operation since \(t_j\) is a unit.
Its scalar determinant multiplier is the unit \(\tau_j\), so division decreases the determinant valuation by one and is impossible at valuation zero.
If \(C'\) is the divided matrix, scaling coordinate \(j\) induces an injection of its right cokernel into that of the undivided combination with quotient \(D\).
This proves the length induction, including the surjective case by lifting a right inverse.
Finite length forces a power of \(\pi\) to kill the cokernel, which gives full row rank after inversion.

Restoring source columns takes a quotient.
The omitted target coordinates have total length \((n-r)N\) and map onto the kernel of projection on reduced cokernels.
For fixed \(r\) the scalar minors generate an invariant ideal by expansion in both directions.
On the diagonal the minimum counts each nonzero pivot with valuation capped at \(N\) and each missing pivot with weight \(N\), including the zero matrix by the empty minor.
This computes the desired scalar length since \(\widehat V/\pi^N\widehat V=V_N\).
Over \(S_N\) central powers of \(\pi\) allow elimination on both sides.
A pivot \(\pi^e\) contributes \(e\) both to the left row kernel and to the right column cokernel.
Splitting by the distinct right cosets therefore gives the claimed comparison for relations, and one unit component embeds a copy of the left regular module of length \(N\).

In C1449 the translated order is the pullback under \(g\mapsto xgx^{-1}\), which carries every conjugate of \(x^{-1}Hx\) to a conjugate of \(H\).
The two supports \(x^{-1}E_l\) and \(\{1\}\) meet the separate coset requirements.
The determinant \(l^{N_l}\Delta\) thus has valuation at least \(N_l\) when \(N_l>0\).
C1449 covers \(N_l=0\), the other primes and rank one.
Taking \(H=G\) at each exceptional prime gives the stated nonnegativity at termination.

The cited inputs suffice at the indicated interfaces.
I also checked the [order and series conventions](../literature/Gra20/Yin_U001.md#identification-over-the-group-algebra), the [self-Tor hypothesis](../../claims/Yin_C_A1431_v1.md#statement) and the [trivial-stabilizer estimate](../../claims/Yin_C_A1448_v1.md#the-determinant-estimate) used by those inputs.
I found no missing source for this deduction.
I relied on the accepted prerequisites without a fresh audit of their full proofs or the original literature.
This review covers neither termination nor Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1454_v1.md#statement) | All precisions, full row rank, primitive relations and the sign for terminating integral instances. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1454_v1.md#argument) | Full proof from the ambient action through row division, truncation, equality of left and right lengths and prime removal. |
| [Finding](#finding) | [C1453](../../claims/Yin_C_A1453_v1.md#decision-reviewed-valuation-lift) | Finite quotient construction, layer actions and complete valuation ring on the subgroup. |
| [Finding](#finding) | [C1452](../../claims/Yin_C_A1452_v1.md#decision-reviewed-conradian-subgroups) | Ambient residue action, left cosets and increasing leading bijections. |
| [Finding](#finding) | [C1451](../../claims/Yin_C_A1451_v1.md#decision-reviewed-conradian-cuts) | Order criterion and finite rules for a prescribed leading label. |
| [Finding](#finding) | [C1449](../../claims/Yin_C_A1449_v1.md#decision-reviewed-prime-divisibility) | Translated congruence, exceptional primes and logarithmic determinant bounds at termination. |

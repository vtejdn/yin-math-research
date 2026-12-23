---
author: Yin
---
# Independent review of prime divisibility in ordered two-row elimination

## Finding

At 2026-12-23T17:17 UTC I found the full [C1449 v1 proposal](../../claims/Yin_C_A1449_v1.md#decision-initial) of 2026-12-23T17:16 UTC proved at its stated scope.
I reviewed it for Yin as an isolated agent with no role in its development.
I received the proposal and its mathematical prerequisites without proposer discussions, defenses or prior findings on the submission.
After forming my findings I checked the existing reviews of the two prerequisites at the interfaces used below.

### Prime divisibility

For \(a,b\in M\), right invariance gives \(ab\le b\le1\), with \(ab=1\) possible only for \(a=b=1\).
This gives multiplicativity at \(1\) and also justifies taking that coefficient in a product of a series supported in \(M\) with a finite sum there.
The associated left order places every label surviving modulo \(l\) in \(yM\), so \(\eta-t\) is divisible by \(l\) and \([t_j]_1\) is a unit.
The congruence makes \(w\) integral, and in the constant determinant only the term from row \(j\) survives multilinearity.
This proves (5) and the first factor of \(l\), including \(n=1\) and the case of zero determinant.

Discarding zero terms modulo \(l^N\) first ensures that the translated supports lie in \(H'a_j^{-1}a_i\) even before reduction.
At each lift the new error is \(l^b(fu-gt_j)\), and \(\bar f\bar c=\bar f\bar d\ne0\) by the domain property.
This also works for \(\bar u=0\).
Left multiplication by \(RH'\) preserves each indicated coset, and division of the coefficient differences by \(l\) introduces no labels.
Expanding \(l\psi'T'\) leaves precisely the error \((dt_j-c\eta_j)T_j\) in addition to \(c\eta T\).
Thus the new primitive row has precision \(N-1\) for the conjugate Ore subgroup, which completes induction by (5).
For amenable subgroups a right Følner set gives fewer equations than the \(2|F|\) scalar unknowns for the left multipliers, and neither multiplier can vanish in a nontrivial solution for two nonzero inputs.

For two rows at precision at least two, dividing \(\eta T\) by \(l\) and reducing gives the second identity of (7).
Scalar right division over \(\mathbb F_l\) eliminates the \(j\)-term, using only associativity with finite right factors.
If the remaining coefficient series \(q=\bar h_i-\xi\bar t_i\) is nonzero, its largest label cannot exceed \(1\).
Indeed a larger label would give a label above \(1\) in \(qa\) since the leading map of the chosen entry fixes \(1\) and is strictly increasing for the original right order.
Consequently \(-[\bar w]_1=[q]_1[\bar T_i]_1\), also when \(q=0\).
This contradicts independence under the unit assumption on the new determinant, giving the second factor by (5).

### Determinant and sign

With trivial stabilizer and \(k=\mathbb Q\), the maximizing label is unique and the \(d_i\) are nonzero integers.
All scalar tests of C1448 apply, including at a zero initial row.
At rank one its omitted-zero bound is at least the logarithm of the absolute value of a nonzero integer.
At rank two the unequal ratios give \(\Delta\ne0\), and the ordinary logarithm agrees with the omitted-zero one.
For summed traces the scalar determinant contributes \(\log|\Delta|+\sum_j\log|d_{i_j}(x_j)|\) by the triangular row calculation.
The sum to be subtracted is finite and equals zero when \(h=0\).

Right translation by \(s_i^{-1}\) carries the bound \(xs_i\) to \(x\).
Thus \(P_i\) and the translated residual \(B_i\) have the required supports for the transported right order, even when one last residual coefficient vanishes.
Scaling by \(l^{N_l}\) clears all local denominators and the second component \(1\) ensures primitivity.
The points \(x_j\) are distinct, so reduction modulo \(l^{N_l}\) for \(N_l>0\) keeps exactly \(x^{-1}E_l\) in the first component.
Conjugation preserves the Ore condition and the singleton in the second component fits the same subgroup.
Subtracting \(N_l\) from the determinant valuation bound gives at least \(2-N_l\) at exceptional primes and at least zero elsewhere, with \(N_l=0\) following directly by integrality.
There are only finitely many denominator primes, giving (3).

Two points \(u,v\) lie in \(\langle uv^{-1}\rangle v\), so the cyclic case covers every calculation with at most two subtractions.
At each subtraction the scaled residual equations give both integers \(D\lambda_j d_i(x_j)\).
Bézout's identity gives \(D\lambda_j\gcd(|d_1(x_j)|,|d_2(x_j)|)\) integral, and the enlarged denominator remains a multiple of \(D\).
This verifies the product test, the cube-free case and the prime-by-prime combination.
The application assumes termination throughout.

### Sources and limits

I found no missing source input at this scope.
I checked the scalar series argument in C1421, with Dubrovin's theorem in Bergman's presentation identified there and inspected in [R1377](Yin_R_A1377_v1.md#source-scope), and the orientation of the [amenable Ore argument](../literature/Lin06/Yin_U001.md#amenable-domain-localization).
I checked the trivial-stabilizer specialization of C1448 and its factorization using the [ordered coefficients of C1446](../../claims/Yin_C_A1446_v1.md#ordered-cosets-and-the-calculation).
I used the analytic comparison at the scope reviewed in [R1404](Yin_R_A1404_v1.md#determinants-and-inverses).
This review covers C1449 alone and does not repeat the underlying external proof audits.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1449_v1.md#statement) | All sizes and precisions under the specified hypotheses, unconditional bounds, terminating calculation, exceptional primes and sign criteria. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1449_v1.md#argument) | Whole proof from the choice of order through (5)–(7), the translated congruence, determinant comparison and denominator induction. |
| [Finding](#finding) | [C1421](../../claims/Yin_C_A1421_v1.md#decision-reviewed-ore-cosets) | Right multiplication on reverse well-ordered series over the residue field, scalar division, leading labels and finite-set Ore argument. |
| [Finding](#finding) | [C1448](../../claims/Yin_C_A1448_v1.md#decision-reviewed-single-window) | Trivial stabilizer, rank tests, scalar triangular factorization and determinant estimates at both ranks. |

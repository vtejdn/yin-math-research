---
author: Yin
---

# Repeated first differences and the rank zero remainder in C2371

## Finding

At 2026-12-29T16:02 UTC an isolated agent for Yin reviewed the entire [initial proposal](../../claims/Yin_C_A2371_v1.md#decision-initial) of 2026-12-29T15:59 UTC.
The reviewer had no role in proof development and received the fixed proposal and its necessary inputs without development discussion, author defenses or prior findings.
The review found two defects in the argument and does not support acceptance of this version.
Neither example below refutes the stated implications.

### The rank zero remainder

The [descent after (6)](../../claims/Yin_C_A2371_v1.md#removing-a-right-rank-with-an-ideal) stops when the transverse rank of \(F_{D_0}\) is zero.
This only removes the right denominators in (5).
The left coefficients can still lie in \(R_N\) outside \(R\).
In particular the inference \(D_0 U\in\mathcal E\) has no justification at that step.

Take \(G=\langle c,s\rangle\cong\mathbb Z^2\) with the displayed basis, \(N=\langle c\rangle\), \(\mathcal E=\mathbb C G\), \(W=(1-c)^{-1}\) and \(p=1\).
All the ideal criterion's hypotheses hold, including (4) since \(I=R\).
Choose \(D_0=1+2c\) and \(E_{D_0}=1\), so \(F_{D_0}=3c/(1-c)\).
For all other \(D\) take \(F_D=DW\) and \(E_D=0\).
There is no positive rank to remove, yet \(D_0W\) has a pole at \(c=1\) and lies outside \(\mathcal E\).
Nor does (6) imply divisibility of \(F_{D_0}\) by \(D_0\) at rank zero.
For \(D=1\) the error is \(-1\), and evaluation at \(c=-1/2\) is defined on \(R_N\) and kills \(D_0\) while sending \(F_{D_0}\) to \(-1\).
In this example \(W\) already belongs to \(\mathcal A\), so the defect concerns what the positive rank descent achieves.

Both the argument with \(D_*\) and the tail hypothesis for C2358 (4) use the missing conclusion.
Consequently this proof leaves the ideal criterion and its use for noncommuting powers unresolved.

### The absorbed directions

The assertion following [formula (5)](../../claims/Yin_C_A2371_v1.md#recovering-the-original-coefficients) and its use at the end of the proof of (3) overstate [C2333's intersection removal](../../claims/Yin_C_A2333_v1.md#removing-intersections-with-the-right-subgroup).
That operation absorbs a product of integer powers of the input directions, which need not be a power of any one of them.
For \(G=\langle u,v\rangle\cong\mathbb Z^2\) with this basis, take \(s=uv\), \(N=\langle s\rangle\) and input \((1-u)^{-1}(1-v)^{-1}\) at the identity endpoint.
The identity \(1-uv=(1-u)+u(1-v)\) absorbs \(uv\), leaving one transverse factor in each term.
No nonzero power of \(u\) or \(v\) belongs to \(N\), and conjugation changes nothing here.
Thus returning the absorbed direction to the right does not have the asserted effect.
The stated direction lists in (2) and (3) also allow conjugates of powers of \(s\), so this example only invalidates the stronger step in the argument.

### Checks of the remaining reasoning

At positive rank the group ring error in (6) contributes zero.
The adjoint separation in C2332 and recombination in C2355 apply to each pair of expressions separately.
Splitting a lower rank function over the intersection with the refined lattice preserves its smaller rank on every coset.
Thus the lifted tensors compare after splitting, and the injectivity of \(D_0\) on the coefficient ring eliminates higher ranks.
Applying (4) to the finitely many coordinates of \(H/D_0\) gives the claimed division there.
In (3) the nontrivial cyclic centralizing subgroup permits direct division after refinement.
For trivial \(C\), evaluation at \(s=1\) kills the divisible tensor and C2333 (1) preserves the integer weights and length on the remainder.
The Laurent quotients also work for negative exponents.
Given the disputed \(D_0 U\in\mathcal E\), each conjugate factor of \(D_*\) handles the corresponding translate of \(U\).
The resulting finite coset equation, component comparison in C2362 and C2358 with all phases one would then apply.

For (7) the common cutoff loses only finitely many multiples of a single spectral count, and C2348 (4) permits zero first products.
Signed powers preserve both primitives by integral Laurent multipliers.
The commuting case uses (7) twice with commuting denominator inverses and the positive tests of C2333 on the cleared relation.
In the other case a finite cyclic quotient or a cyclic \(N\) would give commuting powers.
The two polynomial orbits in (9) include negative indices by the truncated binomial identity.
Interpolation in (10) and the adjugate in (11) work over the indicated module, since the row coefficients in (11) lie in the commutative ring \(R\).

For independent shifts the recurrence for the \(b_i\) is an invertible integral change of basis on finite intervals about zero.
The Vandermonde coefficients in the expansion on positive indices are nonzero and the monomials distinct.
The disjoint variables give injectivity modulo the first polynomial, preserved by localization even if the quotient becomes zero.
For dependent shifts the field test by localization needs no finite generation.
The orders on a translation orbit give a finite Laurent convolution in characteristic zero, forcing \(H\) constant with value one.
The primitive relation remains nonzero modulo every prime, excluding all finitely supported exceptional images in the prime order quotient.
In the least exponent argument following (12), the inverted differences are regular modulo \(1-c_0\) when the asserted intersection is trivial.
One can therefore test each translation on the same nonzero finite numerator.
Invariance on finite orbits and injectivity on infinite orbits contradict finite support on the infinite quotient, including the case of rational rank one.

Conditional on the criterion and the claimed recovery, applying (7) to the second difference and then its primitive recovers the finite answer.
The two original equations restore the respective length bounds after any change of generators.
The indicated direction lists would suffice for the word tests inside the group generated by the labels.
The additional summand is absorbed by subtracting its first difference of order \(p\) from \(X\).
The wreath product and the semidirect product in the statement have the specified abelian kernel and cyclic image on restriction to the subgroup of the pair.

### Sources and limits

The six declared project inputs were checked at the interfaces below.
The attribution to C2333 for the stronger absorption claim fails as explained above.
I found no other missing substantive source at this scope.
The review takes the fixed input results as given and covers neither their full proof chains nor Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Initial decision](../../claims/Yin_C_A2371_v1.md#decision-initial) | Fixed proposal and selected inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2371_v1.md#statement) | Both alternatives, direction and length bounds, transfer, examples, single primitive and ideal criterion. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2371_v1.md#argument) | Whole proof with the two defects and conditional consequences above. |
| [Finding](#finding) | [C2362](../../claims/Yin_C_A2362_v1.md#decision-reviewed-arbitrary-pair) | Common cutoff, separate coset comparison and transfer. |
| [Finding](#finding) | [C2348](../../claims/Yin_C_A2348_v1.md#decision-reviewed-successive-products) | Weak endpoint with zero first products. |
| [Finding](#finding) | [C2355](../../claims/Yin_C_A2355_v1.md#decision-reviewed-commuting-primitive) | Double cosets, coefficient rings, recombination and localization. |
| [Finding](#finding) | [C2332](../../claims/Yin_C_A2332_v1.md#decision-reviewed-abelian-separation) | Subgroup calculus and maximal rank separation on adjoints. |
| [Finding](#finding) | [C2333](../../claims/Yin_C_A2333_v1.md#decision-reviewed-retained-directions) | Actual intersection removal, integral rank reduction and positive tests. |
| [Finding](#finding) | [C2358](../../claims/Yin_C_A2358_v1.md#decision-reviewed-cyclic-cosets) | Cyclic powers with unit multiplier and the unestablished tail premise. |

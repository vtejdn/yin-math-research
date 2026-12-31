---
author: Yin
---

# Singular values of polynomial matrices in the six commuting lamps

## Finding

At 2026-12-31T08:45 UTC an isolated agent outside proof development independently checked the entire statement and argument of C2709 v1.
The agent received the fixed mathematical texts listed below and the Task contract for comparison, without development discussions, defenses or prior findings.
The proof establishes (1)–(3) with the stated uniformity.

### Nonflatness

For the periodic analytic background \(f_0\), shifting by \(2\pi n\) gives a polynomial in \(n\) times a character for each class of frequencies modulo \(\mathbb Z^2\).
On polynomials through the largest degree, a coordinate shift minus the eigenvalue of a competing character acts on the chosen character's polynomial factor by a nonzero scalar plus a nilpotent operator whenever the two eigenvalues differ.
Taking sufficiently high powers for all competitors therefore isolates the chosen class.
Vanishing on the integer lattice forces the isolated polynomial to vanish identically, by univariate interpolation in each coordinate.
In a nonzero class choose a surviving angle monomial of maximal total degree after collecting equal frequencies, with exponent \(\alpha\).
Only this monomial contributes to the coefficient of \(n^\alpha\).
The coefficient vanishes as a function of the starting angles but gives a nonzero formal Laurent relation, since the frequency offsets within the class and the powers of \(f_0\) index distinct monomials.
C2621 excludes this relation by the local algebraic change of variable to \(\sqrt{2-\cos\theta}\), exponential growth and separation of the second Laurent variable.

The constructed \(f\) is analytic in each open region and has the full jet of \(f_0\) on their common boundary, including intersections of the sine zero sets, by the derivative estimate before C2621 (4).
A flat point in a component would give vanishing there and hence zero jets at its boundary by continuity.
Each component is a proper open subset of the plane with nonempty boundary contained in the equality set.
At any such point analyticity of the expression with \(f_0\) would give the excluded global identity.

For any \(B_j\) not identically zero, the analytic product \(B_jd^j\) has a nonzero joint Taylor series even at zeros of \(d\).
The series of \(F'^{-j}\) is a unit.
Choosing a nonzero mixed coefficient selects a derivative in the last four angles that leaves a nonzero jet in the first two for at least one power of \(F\).
The same derivative applied to every coefficient and restricted to the fixed last angles leaves exponential polynomials in the first two.
Flatness of the sum would contradict the two-angle conclusion.

### Uniformity and matrix trace

For degree at most \(k\), C2708 thus applies to the fixed list \((1,D,\ldots,D^k)\), including \(k=0\).
After grouping by distinct \(a\), the threshold divided by the largest coefficient vector norm is at most \(s\).
The term bound controls the number of characters.
C2708 allows arbitrary torsion-free abelian extensions with no bound on the degrees of roots of the original characters.
In its quotient argument a finite order \(q\) of a nonzero difference modulo \(L\) forces the corresponding real frequency difference to have norm at least \(1/q\), since the multiple in \(L\) is nonzero.
Thus no separation assumption on the original positions enters (1).

Finite supports lie in a finitely generated free abelian subgroup, so formal rank is detected by minors.
An order \(j\) minor has degree at most \(jk\) and at most \(j!m^j\) terms before collection for entry bound \(m\).
For \(r>0\), (1) gives a null zero set for a fixed nonzero minor of order \(r\), and all larger minors vanish identically.
The exterior power of a rectangular singular value decomposition has norm \(p_j\), bounded below by the modulus of the fixed minor attaining \(h_j\) in coefficient size and above by \(C h_j\) using boundedness of \(D\) and the exterior dimensions.
This yields the exponential lower tail of \(\log(p_j/h_j)\) and a bounded upper part.
The finite range of \(j\) permits common constants.
Taking consecutive differences with \(p_0=h_0=1\) costs at most a factor two in the tail exponent.

On the input space the summed regular trace integrates the ordinary matrix trace of the spectral projections of \(|T(D)|\) against Haar probability.
Omitting every zero singular value leaves \(\log p_r\) on the full measure set of fibers of rank \(r\), with integrability supplied by the tails.
Integrating the absolute tail at order \(r\) gives (3).
For rank zero the empty product gives logarithm zero, and for positive rank integral formal coefficients give \(h_r\ge1\) after collection.

The direct mathematical inputs cover the uses made of them.
I found no missing substantive source for these steps.
The review excludes the arithmetic rounding and divergence constructions in the supporting Claims and any independent literature audit.
The estimates concern a single fixed \(D\) over abelian extensions and leave the general integral group-ring questions of A0006 v2 open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2709 statement](../../claims/Yin_C_A2709_v1.md#statement) | All scalar and matrix hypotheses, uniform bounds, ranks and trace conventions. |
| [Finding](#finding) | [C2709 argument](../../claims/Yin_C_A2709_v1.md#argument) | Whole proof of (1)–(3), including all direct applications. |
| [Finding](#finding) | [C2621 statement](../../claims/Yin_C_A2621_v1.md#statement) | Identification of the fixed positive smooth function. |
| [Finding](#finding) | [C2621 construction](../../claims/Yin_C_A2621_v1.md#flat-functions-and-two-analytic-branches) | Positivity and analyticity on the open regions. |
| [Finding](#finding) | [C2621 smoothness](../../claims/Yin_C_A2621_v1.md#smoothness-and-decay) | Equality of boundary jets with the background. |
| [Finding](#finding) | [C2621 polynomial tests](../../claims/Yin_C_A2621_v1.md#polynomial-tests) | Transcendence of the analytic background over Laurent variables. |
| [Finding](#finding) | [C2622 lamps](../../claims/Yin_C_A2622_v1.md#operations-on-the-lamps) | Formula (5) for the single coefficient. |
| [Finding](#finding) | [C2622 polynomial tests](../../claims/Yin_C_A2622_v1.md#individual-polynomial-tests) | Taylor coefficient argument adapted to real frequencies. |
| [Finding](#finding) | [C2708 statement](../../claims/Yin_C_A2708_v1.md#statement) | Nonflatness, vector normalization, Haar law and uniformity for arbitrary extensions. |
| [Finding](#finding) | [C2708 argument](../../claims/Yin_C_A2708_v1.md#argument) | Applicability of the uniform estimate with moving and coincident real frequencies. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Comparison of scope and trace normalization only. |

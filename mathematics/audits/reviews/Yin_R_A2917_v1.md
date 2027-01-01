---
author: Yin
---
# Independent review of the two scalar representations in C2927 v1

## Finding

At 2027-01-01T15:42 UTC an isolated agent for Yin reviewed the complete [statement](../../claims/Yin_C_A2927_v1.md#statement) and [argument](../../claims/Yin_C_A2927_v1.md#argument) in the working copy of C2927 v1.
The reviewer had no part in development and received the fixed mathematics, rules and review scope without prior findings or author defenses.
I find the stated comparison proved with the cited upstream results taken as inputs.
It separates the Brown tests even with all the stated arithmetic agreements.
The divergent input has torsion in its support subgroup, so this gives no resolution of the torsion-free questions in the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract).

### Inputs and thresholds

The unconditional scalar in [C1114 (1)](../../claims/Yin_C_A1114_v1.md#statement) supplies injectivity, the lower tail at every sufficiently large real argument and the order restriction.
In the free product the six nonconstant labels of \(C\) are distinct, giving \(\tau(C^2)/\tau(C)=5\), and the factorization through \((1+h)/2\) bounds the rank by \(1/2\).
Consequently \(Y_1\ge A\) is injective and contains the law of \(A\) with weight at least \(1/2\) on the reducing kernel of \(C\).
The independent circle factor has integrable logarithm of mean zero by the infinite cyclic calculation in [C2655](../../claims/Yin_C_A2655_v1.md#keeping-the-two-operators-in-the-fixed-ring), applied to the squared modulus.
Positive logarithmic parts are bounded, so the divergent integral survives the product.
The inequalities \(20L\le4\|Y_j\|\le36L<2d\) place \(d\) strictly inside both ranges and \(2d-D_j\ge2L\).
The conditional intervals exhaust each range up to endpoints, and each quadratic branch preserves equivalence of measures on its interior.
This gives the common measure class on \([0,d^2]\) and the two different logarithm conclusions.

The expansion bound \(36L(38L+36L)\) per expression and zero augmentation give the common template and \(b=5328L^2\).
Both \(w^2\) and \(w^2h\) survive since the identity and \(h\) coefficients of \(Y_1^2\) are positive.
Their quotient gives the involution, while the other base and its wreath extension are torsion-free.
With \(k=1\) and \(H=B^2\), [C2922 (1)–(5)](../../claims/Yin_C_A2922_v1.md#statement) uses exactly the displayed pencil and scalar trace.
Indeed \(E(B_0)\le1+b^2\le K\), \(M(1+b^2)<S_0\) and \(E(B_1)=\infty\), giving separation at every allowed parameter, including the endpoints.
For [C2923 (1)–(2)](../../claims/Yin_C_A2923_v1.md#the-decreasing-exponent), the two site conventions coincide here.
Taking \(\log m\ge e^{c_b}\log(1+b^2)\) suffices on the first side, and the converse rules out every allowed \(m\) on the second.

### Ranks, integral coordinates and intersection

Distinct heights are orthogonal and the site variables have independent laws equivalent to Lebesgue measure on their common interval.
This proves faithfulness and gives the same maximum matrix norm and generic rank on each finite height window, since a nonzero minor vanishes only on a null set.
Right translates of the windows suffice for the norm.
The unital isometric star identification extends to the matrix closures, giving spectral permanence and equality of inverse norms.
Both groups are countable and the windows retain all reached outputs, so [C136](../../claims/Yin_C_A0136_v1.md#interval-overlap-and-the-trace-estimate) applies to their summed base nullities without a division closure assumption.
The integer increments agree and converge to the full nullity, which must therefore be integral.

For the free product graph the four edges incident at \(\langle h\rangle g\) are \(g,hg,a^{-1}g,a^{-1}hg\).
A reduced nonempty walk retains an \(a\)-syllable, excluding cycles, and endpoint summation has Gram operator \(C\).
Every selected child in a rooted component has just one parent.
Thus a deepest edge of a nonzero \(t\) contributes its coefficient uncancelled at its selected child in \(Ct\).
This verifies independence by degree descent and the coefficient one permits generation by depth induction.
The other basis \(1,z\) follows from inversion and the quadratic relation.
The two quadratic changes have unit leading coefficient, and adding \(A\) is triangular with identity diagonal even on the infinite coefficient basis because each expansion is finite.
Modulo \((w-1)^2\) the representatives \(1,w\) are free, and multiplication by \(\eta\) is injective, validating the direct decomposition in each \(Y\)-degree.
The resulting countably infinite bases contain the identity.
On finite tensors the shift permutes the basis, giving left freeness at every height and a single isomorphism commuting with right shift.
Integrality of both directions gives preservation of divisibility over every modulus.

In the adaptations of [C2208](../../claims/Yin_C_A2208_v1.md#recovering-all-polynomial-coefficients) and [C2657](../../claims/Yin_C_A2657_v1.md#polynomial-recovery), normal extraction at one height followed by expectation onto the finitely many sites in the support reduces the infinite list to finitely many variables.
The finite Laurent expansion in the independent circle coordinates is inversion invariant almost everywhere on each good fiber.
The resulting polynomials agree on box overlaps of positive interior, and countably many good boxes suffice by independence near the upper endpoints.
Reflection in each variable has overlap of length \(2(4\|Y\|-d)>0\), forcing even centered powers by polynomial identity.
The free basis containing the identity then recovers integrality after complex scalar extension.
Highest and lowest heights add in products, leaving only signed shifts as units, so \(h\) is unavailable as a ring unit.

### Arithmetic and finite columns

In [C2652](../../claims/Yin_C_A2652_v1.md#primitive-words-and-finite-orders) a new contributing class at \(pn\) has \(v_p(lh')=1+v_p(n)\).
The only possible deficit in \(l\) is one factor of two, since every finite order in either group divides two.
The even central binomial moment of \(\eta\) supplies it and these moments themselves satisfy the full congruence.
For returning cycles in [C2208](../../claims/Yin_C_A2208_v1.md#all-matrices-and-the-two-formal-series), only finitely many positive site exponents enter each product and multiplying a repetition count by such an exponent cannot lower its valuation.
Nonzero shift never returns.
The rotation count and divisor inversion therefore apply with no trace denominator and give both signs of the formal series.

Freeness survives extension to any field, and the skew Laurent ring over its rational function field is a domain.
Elimination for \(zI-T_m\) leaves \(z-u(z-m+x_0^4+x_0^2)/(z-m+x_0^4)\), whose shift term is nonzero even in characteristic two.
Factoring over an algebraic closure includes repeated roots, and nonzero constants act injectively.
Localization of each torsion-free polynomial module followed by tensoring over the field preserves injectivity because the separate rational function fields tensor to a localization in independent variables.
After removing content, reduction at every prime thus gives full rank on any finite set of original columns retaining the touched rows.
This yields unit Smith factors before rescaling by content.
In [C2922's second construction](../../claims/Yin_C_A2922_v1.md#producing-one-moving-entry) the bottom determinant is \(1+x_0^4+x_0^2\) and the last diagonal cofactor is \(1+x_0^4\).
The constant and shift terms of the remaining pivot cannot both vanish modulo any prime under the stated coprimality, which is needed here only for this Smith conclusion.

### Real norms and scope of the references

After dividing the squared coefficient norms by \(d^{4N}\), the first is \(O(N^{-1/2})\) by the quadratic lower bound in the circle angle.
On the other side the reducing kernel and \(0<A\le d/(16N)\) give integrand at least \(1/4\).
Applying C1114 at \(t=\log(16N/d)\) and taking square roots gives the stated \(N^{1/4}(\log N)^{-(1-10^{-10})/2}\) lower rate for the ratio.
This also witnesses unequal traces of squares of integral polynomials.
The primitive polynomial can be fixed from \(H\) alone.
For any isomorphism and any \(n\), the fresh sites can then avoid all base supports in every height of \(\Theta(1)\).
Left multiplication tensors the same factors at those sites, and the nonzero integral vector has norm at least one.
Thus no such module isomorphism is bounded in coefficient norm, and the argument allows the degree to grow with \(H\).

I found no missing substantive citation in the new argument.
The explicit valuations in [C2868](../../claims/Yin_C_A2868_v1.md#what-is-used-from-the-tensor-papers) and rectangular comparison in [C2871](../../claims/Yin_C_A2871_v1.md#matching-the-arrays) agree for equal column counts and common content.
The copied minors of [C2874](../../claims/Yin_C_A2874_v1.md#price-of-a-copied-index) and real column ratios of [C2880](../../claims/Yin_C_A2880_v1.md#a-single-coefficient-at-two-sites) serve only as comparisons.
I checked the cited mathematical interfaces at their fixed versions without reauditing the entire upstream chains, external source proofs or any Task completion.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2927 v1 statement](../../claims/Yin_C_A2927_v1.md#statement) | Both scalar representations, all ring and finite-column comparisons, thresholds and quantified real norm loss. |
| [Finding](#finding) | [C2927 v1 argument](../../claims/Yin_C_A2927_v1.md#argument) | Complete new proof and applicability of the cited fixed mathematical inputs at the uses described above. |

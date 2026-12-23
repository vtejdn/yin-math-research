---
author: Yin
---
# Cyclic cosets and simultaneous relations for a perturbed projection

## Finding

At 2026-12-23T13:26 UTC I independently checked the full [C1415 v1 proposal](../../claims/Yin_C_A1415_v1.md#decision-initial) dated 2026-12-23T13:23 UTC.
I was a separate agent for Yin with no role in developing the argument.
I read the submission and its cited mathematical inputs in isolation, without development dialogue, defenses or prior findings on the submission.
I checked the prerequisite arguments at the invoked steps and compared them with the relevant portions of their own reviews.
I find (1)–(4) proved under the stated assumptions, including the identity perturbation and the sign specialization.

### The projection and cyclic cosets

Left convolution by \(x\) preserves the right cosets \(Ht\), so a nonzero annihilator component translates back into \(R\).
Faithfulness and equality of initial and final traces give \(0<\rho<1\).
The finitely generated subgroup \(H\) is countable and amenable, and its only finite subgroup is trivial.
Thus surjectivity in HK97 and the trace formula in BCM04 force integral trace for any scalar projection in \(C_r^*(H)\), excluding \(P\).

Since \(\|(h-1)Q\|<1\), the map \(F\) carries the two orthogonal summands bijectively to the complementary spaces \(A,hA^\perp\).
The operator \(E=PF^{-1}\) fixes the former and kills the latter.
On \(A\), the equality \(\langle E^*\eta,\eta\rangle=\|\eta\|^2\) gives \(EE^*\ge I\) there, and \(E^*\) vanishes on \(A^\perp\).
The gap separates the range projection \(P\) by continuous functional calculus, excluding \(E^*\) from the reduced algebra as well.
The right translates of \(a\) lie in \(A\) and those of \(hb\) lie in \(hA^\perp\), so \(E(a+hb)=a\) as operators, giving (5) with the stated order of factors.

Adjunction turns right ideals into left ideals, and right multiplication by \(h^*\) preserves left invariance.
Thus a coset relation can be translated on the left after writing a right coset \(Kt\) as \(t(t^{-1}Kt)\).
Even for the trivial subgroup we can use a constant denominator in an element of infinite order.
Indeed \(H\) is torsion-free and nontrivial because a monomial is invertible.
For a nonzero Laurent denominator \(p(g)\), the right cosets \(\langle g\rangle t\) are the orbits of left multiplication by \(g\).
On each orbit division recovers the Fourier transform of the column almost everywhere, since \(p\) has only finitely many circle zeros.
Only finitely many numerators are nonzero by (5), and a pole of order \(j\ge1\) would give a divergent integral of \(|\theta-\theta_0|^{-2j}\).
The resulting finite sum of continuous functions of \(g\) times the representatives on the right agrees with \(E^*\) on \(\delta_1\), hence on all translates.
This contradiction proves (1), and the powers of one infinite-order element give infinite dimension.

### The two dimension estimates

The rank of \(x^*\) is \(\rho\), so C1092 supplies a finite right annihilator in \(H\).
The adjoint still has identity coefficient one, its support generates \(H\), and a shorter witness in \(H\) would contradict minimality in \(G\).
For \(K=D_h\cap\mathbb C[S^{-1}]\) the codimension \(k\) is positive by (1).
C1399 (1) covers equality in \(k\rho\le1\) and applies to arbitrary linear relations on this support.
The surjection \(R/RK\to V_h\) would then bound the dimension of \(V_h\) by \(k\), proving the strict inequality in (2) and the stated integer bound.

The restriction of \(F\) to \(A_0[L]\oplus B_0[L_h]\) is injective with image supported in \(L\), even if \(L_h\) is empty.
Adjunction preserves complex dimension and inverts the support, giving (3).
In C1092 the finite solutions are dense in \(\ker x^*=A^\perp\), while \(xR\) is dense in \(A\).
Thus (7) there gives complementary densities for the two right ideals on \(L\).
For fixed \(h\) its support is finite and nonempty, and \(|L_h\triangle L|\le\sum_{s\in\operatorname{supp}h}|s^{-1}L\triangle L|\).
Restricting to the differing coordinates bounds the change in supported dimension by this same error, which is \(o(|L|)\).

At \(h=1\) the exterior block kills precisely the finite inputs on \(L\) whose two orthogonal components stay on \(L\).
This identifies its rank with the upper bound in (3).
In the sign case \(x^*x^\chi=0\) places \(x^\chi\) in the second space on \(S\), while \(x\) lies in the first.
Each space has dimension one because coordinate cancellation in a larger space would produce a shorter vector of rank below one, hence a shorter zero divisor by C1092.
This yields \(m-2\) for the upper bound, without assuming equality in (3).

### A common state and the limits of the result

For each finite list, (5) puts \(TE^*\) in \(R\), so invertibility of \(T\) in the reduced algebra is impossible.
Positivity and faithfulness of the regular representation give unit vectors with \(\langle T\eta,\eta\rangle\) tending to zero, forcing each summand to tend to zero.
The corresponding vanishing conditions on states are weak-star closed and have the finite intersection property.
Compactness gives one state for all \(d\in D_h\) at the chosen \(h\), and the squared norm of the image of its cyclic vector under \(d\) is the state evaluated at \(d^*d\).
This proves (4) without requiring \(h\) to be unitary.
The cyclic representation can introduce further relations, and the sublinear bound gives no specified cyclic-coset relation or violation of (2).
The zero-divisor question remains open.

### Source coverage

I found no unresolved source dependency at this scope.
I accepted HK97, Corollary 1.3 and BCM04, Theorem 6.3 at the linked statement inspections, without auditing their original proofs.
The finite kernel argument in C1092 includes the attribution to [Elek, Theorem 1](../literature/Ele03/Yin_U001.md#ele03-u001).
I checked the finite approximation and quotient estimate against [R1049](Yin_R_A1049_v1.md#finding) and [R1355](Yin_R_A1355_v1.md#finding).
The comparisons in C1098, C1133 and C1357 agree with the relevant checks in [R1055](Yin_R_A1055_v1.md#finding), [R1086](Yin_R_A1086_v1.md#finding) and [R1312](Yin_R_A1312_v1.md#finding).
In particular C1133 motivates the positive sum argument for two factors, while (5) supplies the required identity for arbitrary finite lists here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1415_v1.md#statement) | All hypotheses and (1)–(4), including both coset orientations, fixed perturbations, the exterior rank and the sign case. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1415_v1.md#argument) | Whole proof, including (5), recovery of the column, the strict threshold, supported dimensions and the common state. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_A1415_v1.md#scope-for-the-zero-divisor-question) | Conditional contradiction and the distinction between the algebraic quotient and the cyclic representation. |
| [Finding](#finding) | [C1092](../../claims/Yin_C_A1092_v1.md#decision-reviewed-exact-products) | Finite scalar kernels, density of finite solutions and the right ideal density formula (7). |
| [Finding](#finding) | [C1399](../../claims/Yin_C_A1399_v1.md#decision-reviewed-support-relations) | Formula (1) for the adjoint support, including the equality case. |
| [Finding](#finding) | [HK97](../literature/HK97/Yin_U001.md#amenable-assembly) | Corollary 1.3 for reduced degree-zero assembly on the countable amenable subgroup. |
| [Finding](#finding) | [BCM04](../literature/BCM04/Yin_U001.md#assembly-trace) | Theorem 6.3 and the integral scalar trace for torsion-free groups on the assembly image. |
| [Finding](#finding) | [C1098](../../claims/Yin_C_A1098_v1.md#decision-reviewed-sign-cosets) | Cyclic Fourier division and trace comparison. |
| [Finding](#finding) | [C1133](../../claims/Yin_C_A1133_v1.md#decision-reviewed-deleted-fiber) | Comparison with simultaneous approximate zeros for two specified factors. |
| [Finding](#finding) | [C1357](../../claims/Yin_C_A1357_v1.md#decision-reviewed-exterior-ranks) | Exterior rank identity in (1) and the sign specialization on the original support. |

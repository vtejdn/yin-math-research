---
author: Yin
---

# The one-fifth bound for signed trinomials

## Finding

At 2026-12-24T21:15 UTC an isolated agent for Yin independently checked the full statement and argument of [C9 v9 through its initial decision](../../claims/Yin_C_A0009_v9.md#decision-initial).
The agent had no part in developing the proof and received the proposal and its mathematical prerequisites without proposer discussions, defenses or prior findings on the submission.
The [initial statement of C1773](../../claims/Yin_C_A1773_v1.md#statement) was supplied as a proposed input.
I checked its application only, without consulting its proof, computational evidence or review.

The proof is valid given that input.
The two additional common-power conclusions hold independently of C1773.
Adoption of the universal estimate and the resulting rank and fractional-part bounds requires resolution of the invoked C1773 restrictions.

### Reductions and common powers

Repeated labels leave a single unitary up to a nonzero integer multiple, or two terms with absolute coefficients two and one.
The reverse triangle inequality suffices in the latter case.
Left translation, permutation, a common sign and adjunction preserve the singular law in the finite trace.
On the right cosets of the generated subgroup the regular action splits into copies of its own regular action.
For distinct labels the infinite metabelian quotient case therefore satisfies C1495 with integral coefficients, and mass at least \(1/5\) would force a logarithm at most \(\log(243/300)/5<0\).
In the finite quotient case the two markings of C1773 give words \(a^{-3}b^2\) and \(a^{-2}bab\), each with three occurrences of \(a^{\pm1}\) and two of \(b\).
The remaining identity colours have positive sign, so both classes have sign \(\alpha\).

For \((ba)^2=a^3\) and distinct labels, \(ba\) differs from both \(1\) and \(a\).
With \(y=-\beta ba\) the difference of the geometric sums is \(1+a+a^2-(1+y)=Ta\).
The inverse difference in v6 keeps \(y-a\) between the two inverses in the indicated order.
The sign on \(y\) leaves the square unchanged, and the four binomials have distinct group labels and unit modulus coefficients.
The Haar integrals give logarithm zero, so the needed inverses are in the logarithmic ring and multiplicativity gives \(\ell(T)=0\).

For \(a^3=b^2=z\ne1\), the spectral projection \(p\) commutes with the central \(z\).
The Gram difference has norm at most \((2+1)h\), and replacing \(prp\) and its adjoint in the relation \(prp=z(prp)^*\) costs another \(2h\).
Thus \((1+z)A+p\) has norm at most \(5h\).
On the stated central cuts the two errors in \(3pE_kp\) are adjoints with unitary multipliers, each bounded after multiplication by \(\cos(\theta/2)=|1+z|/2\) by \(5h/2\).
The v5 formula for the scalar part gives exactly (4).
For \(\theta\ge\pi/2+4\pi h\) below \(\pi\), the first sine has argument between \(8\pi h/3\) and \(\pi/3\), and the second sine is at least \(1/2\).
The resulting upper bound \(-16h/3\) contradicts positivity on any nonzero part of \(p\) there.
Reflection exchanges indices one and two, and Haar measure removes the branch endpoint.
On the remaining arc, the maximal weight is at least \(1/3\) and its compressed projection has lower bound \((1-10h)/3>0\).
Polar decomposition on the disjoint central pieces bounds their total trace by one third of the normalized arc length, since each root branch has one third of the Haar preimage.
This gives \(1/6+4h/3\le9/50<1/5\) and decreasing spectral projections give the zero endpoint.

### Paths and scalar bounds

The nonbacktracking recurrence removes three initial reversals at length two and two continuations thereafter.
The even blocks expand to \(X-3,\ X^2-7X+6,\ X^3-11X^2+30X-12\).
For a fixed cyclic core string there is one unused colour at its base and two choices for a further tail edge.
Closing at every vertex of either part lets one reconstruct the path at the given root, with the two copies of each tail sign cancelling.
This gives the diagonal sums \(y,x+y,z+x+2y\) from the signed counts of C1773.
At a product junction with both sides surviving there is one choice for the first cancelled edge, then two at each extension.
Exhausting one or both sides gives respectively two or three initial choices.
In particular \(P_6^2\) contributes \(z+x+2y\), \(x+y\), \(2y\) and \(96\) to its diagonal, while \(P_4P_6\) gives \(x+2y\).
The first three diagonal entries of (6) are \(1,6,24+y\), and the \(P_2P_6\) entry is \(y\).
Symmetry and the absence of closed nonbacktracking paths of lengths one through seven determine the remaining entries.

For \(y=-8\) the signed restriction gives \(x\ge0\).
The \(P_1\) terms in \(Dq\) cancel, and the Gram entries \(12,-8,32+x\) on \(P_3,P_5\) give \(15/4+9x/64\) for \(\tau(Xq^2)\).
With \(\tau(q^2)=19/4\) this gives \(\tau(F)\le208/1083\).
For \(y=0\), removing the \(R_2\) component of \(R_3\) gives the displayed \(V\) orthogonal to \(q\), with squared norm \(96+2x+z-x^2/24\).
At girth ten the allowed negative value \(x=-10\) forces \(z\le12\), and otherwise \(z\le36\).
At girth at least twelve, \(x=0\) and the only larger possible signed value is \(z=48\).
I recomputed the five nonexceptional fractions by exact rational arithmetic at \(z=12,36,36,36,36\) in order of increasing \(x\), obtaining the listed values, all below \(0.198\).

At \((x,z)=(0,48)\) the squared norm of \(R_3\) is \(144\), giving \(\tau(Q^2)=1/5\).
Here \(60Q=12-6R_1+3R_2-R_3\) has integral coefficients, and evaluating \(Q\) at \(1,9\) gives \(4/15,-4/5\).
The augmentation of \(60TQ\) has absolute value at least \(16\), so its coefficient square sum is at least \(16\) by \(n^2\ge |n|\) on integers.
This proves (7) with upper bound \(404/2025\).
The expanded polynomials give derivative bounds \(1,7,38\) on \([0,10^{-4}]\).
Substitution gives bounds \(25/38\) for the negative eight-cycle polynomial, at most \(367/273\) for the five ordinary cases and \(13/12\) for the exception.
Each polynomial satisfies \(Q(0)=1\), so the lower bound on \(F\) exceeds \(0.9995\) on that interval.
The difference \(0.9995/5-404/2025=319/810000\) is positive.
Nonnegativity on the rest of \([0,9]\) proves the strict mass estimate including both endpoints, hence also the rank bound.

For either norm and the sufficiently large sizes in C1771 with \(1/6<\alpha\le1/3\), a nonintegral nullity rules out integral rank under the summed trace.
Its fractional part then equals the scalar kernel trace, which is below \(1/5\).

### Sources and limits

The cited interfaces supply the inputs used at their stated scopes.
For multiplicativity I checked the [Haagerup–Schultz source account](../literature/HS07/Yin_U001.md#affiliated-logarithms) for a finite tracial algebra and the determinant counting the kernel.
I found no missing source for the new deductions.
This review covers neither the underlying proofs of the cited results nor completion of either Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0009_v9.md#statement) | All signs and labels, closed interval, rank, two common-power assertions and matrix consequence. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0009_v9.md#argument) | Entire proof and arithmetic, conditional on the specified C1773 input. |
| [Finding](#finding) | [C1773](../../claims/Yin_C_A1773_v1.md#decision-initial) | Statement interface only for the markings, girth, rooted counts and simultaneous signed and unsigned restrictions. |
| [Finding](#finding) | [C1495](../../claims/Yin_C_A1495_v1.md#decision-reviewed-metabelian-quotient) | Infinite metabelian quotient and signed integral coefficients. |
| [Finding](#finding) | [C9 v5](../../claims/Yin_C_A0009_v5.md#decision-reviewed-central-three-translates) | Root projections and scalar trigonometric identities. |
| [Finding](#finding) | [C9 v6](../../claims/Yin_C_A0009_v6.md#decision-reviewed-common-power-quarter) | Ordered common-power identity and its use for a signed square root. |
| [Finding](#finding) | [C1491 v2](../../claims/Yin_C_A1491_v2.md#decision-reviewed-extreme-products) | Haar logarithms of two distinct signed labels. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic units and multiplicativity for the ordinary determinant. |
| [Finding](#finding) | [C1771](../../claims/Yin_C_A1771_v1.md#decision-reviewed-first-exponents) | Exact size, norm, exponent and nullity hypotheses in the first interval. |

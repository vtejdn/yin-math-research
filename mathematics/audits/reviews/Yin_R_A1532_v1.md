---
author: Yin
---
# Independent review of the count of active addresses after cancellation

## Finding

At 2026-12-24T04:14 UTC an isolated agent for Yin reviewed the complete [initial submission](../../claims/Yin_C_A1572_v1.md#decision-initial) dated 2026-12-24T04:11.
The reviewer had no part in developing the proof and received the fixed proposal and its mathematical prerequisites without proposer discussions, defenses or prior findings on the submission.
I found no gap in the argument at the stated interfaces.
The unordered estimate uses (1) of C1571, whose supplied initial decision is open.
I checked that invocation without certifying the separate balancing argument or any Task completion.

### Coefficient support and the two exhaustions

Projection onto the free product detects any reduced word in the labelled generators, including repeated labels.
The subgroup trace therefore gives exactly the tensor representation used by C883, with zero constant coefficient.
For an infinite alphabet the word matrix entries give the claimed commutator even without a uniform operator bound on partial sums.
Indeed prepending a positive letter commutes with minus terminal deletion except at the vacuum for matching indices, where the difference is \(+1\).

Write \(\Phi\) for coefficient expectation.
The vacuum contraction gives \(\Phi(C) A_v E_S\Phi(K_S)=0\).
Faithfulness identifies the least coefficient carriers with the two supports, so the closed coefficient span on \(E_S\) amplifies to the closure of the range of \(T E_S\).
For any competing \(e\) the objective in (5) is at most \(\mathrm t(e\wedge K_S)\), which forces every maximizer to contain \(K_S\).

After the finite alphabet maxima stabilize, each later maximizer maximizes every earlier stabilized objective.
The least maximizers thus increase and eventually coincide by discreteness and faithfulness.
Normality gives the full objective at this common projection, and a full maximizer must also maximize each stabilized finite objective.
Exhausting rows now decreases the actual kernel projections with discrete traces.
The final finite row sets give (6) by taking the supremum of finite ranks.
If there are no nonidentity rows or no letters, then \(E=K=I_n\) directly.

### Both counts

A right translate of the well ordered support supplies a first position for every nonzero column.
Ordering selected positions gives a triangular minor whose successive coordinate quotients contribute at least the diagonal ranks.
Before translation (6) allows at most \(db\) nonidentity positions, and afterwards the common left factor bounds the number of positions by \(da\).
The pair determines the address.
In the example the exponents \((b+1)j-l\) are distinct.
Losing a nonempty set of positions indexed by \(U\) forces the coordinates in \(U\cup(U+1)\) to vanish, costing strictly more dimension than the saved rank.
This proves uniqueness of the full maximizer even at \(n=b+1\), and for \(b=0\) the coefficient rank off the identity is zero throughout.

A common row \(\lambda\) exists for each finite selection by linear subspace avoidance.
For an affiliated relation column \(h\), the right multiplier \((1+h^*h)^{-1/2}\) makes \(h\) bounded and is invertible in the affiliated algebra.
Fourier uniqueness and the stabilized row kernels therefore measure exactly the module dimensions.
The identity row adds at most one to \(b\).
In C1571 take the ordered pair \((Y,X)\), scalar columns, coefficient ring \(\mathcal R\) and shifts \(u_v=v\).
They centralize the coefficients and satisfy the required trace orthogonality.
The entries of \(z_v\) generate a nonzero submodule of \(Y\cap Xv^{-1}\) in the stipulated ring, contributing at least \(\delta/d\) per selected address.
The finite bounds are uniform, proving (3).

The Schur complement calculation gives integer rank for each scalar corner before inversion, hence full rank for a nonzero corner.
The resulting division ring contains the regular closure for \(H\), and Gaussian elimination gives integer matrix ranks there.
For attribution of this known division closure criterion see [LL18, Definition 2.2 and Theorem 2.3(3), arXiv v3, p. 10](https://arxiv.org/pdf/1602.06906v3#page=10) and the [convention check](../literature/LL18/Yin_U001.md#closure-notation-and-the-division-ring-criterion).
Integer ranks exclude torsion by the averaging projection of a finite cyclic subgroup.
I checked the source statement for attribution only, since the local calculation proves the required implication.

### Equation reduction

Every discarded product kills \(E\) since \(wv\) covers all \(u\).
At most \(dn\) strict drops determine the extra kernel, whose coefficient projection annihilates each discarded sum on the right by Fourier uniqueness.
This preserves the common solution space in both directions and the identity row there.
Restricting \(Z\) to the indicated kernel retains its entire nullspace, so \(r(Z)-\rho\le\mathrm t(K)\), proving (4).

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1572_v1.md#statement) | All hypotheses, both bounds, equality range, integer ranks, finite removal and (4). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1572_v1.md#argument) | Whole proof including infinite pencils, both stabilizations, ordered example, module dimensions and both kernel inclusions. |
| [Finding](#finding) | [C883](../../claims/Yin_C_A0883_v1.md#decision-reviewed-largest-tensor-rank) | Finite free Haar pencil formula, smallest maximizer over the discrete ring and terminal deletion convention. |
| [Finding](#finding) | [C1571](../../claims/Yin_C_A1571_v1.md#decision-initial) | Hypotheses, order of modules, shifts and weights in (1) as applied to (3). |

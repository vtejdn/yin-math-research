---
author: Yin
---

# Independent review of the three-period commutator criterion

## Finding

At 2026-12-29T11:39 UTC I found the full statement of [C2317 v1, initial decision](../../claims/Yin_C_A2317_v1.md#decision-initial) supported by its argument.
I reviewed the proposal for Yin in an isolated agent context with no role in developing the proof.
I read the fixed statement and argument, then the relevant dependency texts and the two lower bounds in the [A0006 contract](../../tasks/Yin_T_A0006_v2.md#contract).
I received no prior findings, development discussion or author defense.

The trace of \(M^{-1}V\) is \((\rho^{-1}-\rho)x+\rho y=z\).
In all three cases the eigenvalue ratio has order \(m\), and the \(m\)-th power is \(-I\).
The chosen power-basis coordinates exclude both signs at each smaller power even if the finite quotient ring has zero divisors.
The regular action therefore gives uniform cycle lengths, with its size fixed independently of the solution of (1).
The two face incidences of an edge have opposite signs.
A cut in the dual after deleting \(T_0\) would give a nonzero circulation on a tree, impossible at a leaf of its support.
Dual loops make no contribution to a cut.
The resulting \(T_1\) permits integral elimination of the signed sums, and the sum around each \(r\)-cycle is precisely the sheet displacement.
Projection prevents shorter cycles in the lift, while the edge labelled one connects the copies of \(T_0\).
Thus (4) grows without bound for \(\theta<1\).

I checked both directions of the cyclic word calculation.
Substituting \(e=pU^{-1}\) into the other equation gives \(Up^{-1}V=q\), so the join is reversible.
Skipping the two occurrences preserves the cycle count, including the empty replacement for two singletons.
Adjacent cancellation reduces both counts by one.
For alternating pairs the given substitution expands to \(E[P,Q]D'=xAyBx^{-1}Cy^{-1}D'\), with \(x,y\) recoverable for every \(P,Q\) and fixed remaining letters.
Conjugation preserves the full value set, so moving \(E\) past the end preserves attainability.
The deleted occurrences route the four block ends to the starts in the cyclic order \(D',C,B,A\).
They form a cycle by themselves only when all blocks are empty, exactly the convention \(f=1\) for the residual word.
This verifies the exact count (5), including zero commutators.

For necessity, \(a_{vd}=A a_{rd}\) and \(b_{vd}=B b_d\) give the displayed two-step label with later steps on the left.
Around a face the intermediate labels cancel and the conjugate of \((A^{-1}B)^c\) equals \(\lambda^c\).
Vertex changes preserve that scalar, and joining the \(N/c\) equations multiplies their targets to \(\lambda^N\).
Since \(f\ge1\), the \(h\) remaining variables give at most \(\lfloor h/2\rfloor\) commutators.
The target differs from one, ruling out \(\theta>1\) and forcing one commutator at equality.

The projected relator defines the action of \(\Pi\).
Both associated generators have infinite order by their exponent of \(q_1\), including when \(W=1\).
The HNN normal form excludes torsion in positive cyclically reduced length since no new pinch occurs between copies.
The free base accounts for length zero.
The semidirect product preserves the required group restrictions, with finitely many action relations in the finitely presented case.
Right-coset amplification preserves traces, actual inverses and relative inverses.
Moving the lifted group letters to the right acts on each coefficient as before and leaves precisely the defining relator.
At equality C1328 applies to \((Q,P)\) with \(d=N\log\lambda>0\).
The tree choices and word substitutions use boundedly many factors for the fixed periods.
The product lower bound and the sum upper bound thus give (3) by the arithmetic-geometric mean inequality, whereas integrating two \(O(1/T)\) tails gives only \(O(1+\log T)\).

For sufficiency, reversing the right words gives \(uv^{-1}=u r^{-1}u^{-1}\) on positive occurrences after two steps.
Hence \(f=N/c\), and the vertex joins leave exactly \(h/2\) commutators with target \(q^{-1}\).
Reversing the given product and exchanging each pair realizes its inverse, with identity factors allowed.
In the direct product the contribution at \(d\) starts with \(x_{ud}\) or \(x_{vd}\), a cyclic rotation of the required equation.
The marked vertex contributes the scalar \(q\) exactly \(b\) times.
The factors commute by the tensor decomposition, and the finite direct product preserves all group restrictions.
The nontriviality of \(H\) makes the permutation action faithful, giving all three exact orders.

For (6) the rank cost \(mp_T\) bounds each strict exceptional spectral space separately by intersection with the kernel of the difference from the scalar.
All clipped factors have bounded inverses, as required by the finite tracial determinant formula.
After division by \(m\), the possible excess for the first product is \(aTp_T\) and the deficit for the second is \(b(T+\log\lambda)p_T\).
The inverse product and its reverse bound the opposite tail at \((a-1)T\) by \((a-1)p_T^\pm\), including \(a=2\).
Monotonicity then gives both separate lower bounds.

In the rational closures the upper tail maps into \((0,e^{-2T})\) for the bounded injective \(F\).
C1093 compares positive mass with zero excluded, and passing to the Gram matrix squares the threshold.
In the division case C347 v3 uses only actual inverses and rational block operations for this input.
Its graph comparison and kernel equality apply without the sofic hypothesis of its Brown measure theorem.
Clearing denominators shifts the logarithmic parameter by a constant and preserves injectivity.
These threshold changes preserve a positive multiple of \(1/T\) for all large \(T\).
The negative logarithmic integral diverges while the positive part is bounded for a fixed integral matrix, so a rational solution would violate both lower bounds on that group.

I checked the declared inputs at their uses.
The tree argument is supplied locally, and the Eppstein citation serves as attribution.
I did not audit original sources, certify bibliographic completeness, or review the full chains of the input results.
This finding establishes neither a torsion-free example nor Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2317 v1 statement](../../claims/Yin_C_A2317_v1.md#statement) | All period ranges, group classes, ring choices, scalar quantifiers, exact orders, tails and rational consequences. |
| [Finding](#finding) | [C2317 v1 argument](../../claims/Yin_C_A2317_v1.md#argument) | Whole proof, including both word constructions, the torsion-free lift and all spectral estimates. |
| [Finding](#finding) | [C377 v3](../../claims/Yin_C_A0377_v3.md#normal-form-source) | HNN normal form for the cyclic subgroups of the free base. |
| [Finding](#finding) | [C1328 v1](../../claims/Yin_C_A1328_v1.md#decision-reviewed-complementary-losses) | Equations (1) and (3) for the lifted units with the group trace. |
| [Finding](#finding) | [FK52 U001](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Multiplicativity on bounded invertibles after clipping. |
| [Finding](#finding) | [C1093 v1](../../claims/Yin_C_A1093_v1.md#decision-reviewed-universal-tails) | Punctured comparison (1) and the integral Gram matrix on the same group. |
| [Finding](#finding) | [C347 v3](../../claims/Yin_C_A0347_v3.md#an-actual-linear-system-and-its-spectral-comparison) | Rational realization, bounded output comparison and preservation of zero kernel. |

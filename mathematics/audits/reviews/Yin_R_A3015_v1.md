---
author: Yin
---

# Bounded inverses for two endpoint masses and comparison at every projection occurrence

## Finding

At 2027-01-02T04:37 UTC an isolated agent for Yin who had no part in developing the proof independently checked the full statement and argument of C3021 v1.
The initial inputs were the fixed claim, the A0006 v2 contract and the mathematical passages identified below.
No prior findings, assessments, development discussion or author defenses were used.

**Mathematical conclusion.**
Both classwise equivalences, the simultaneous assertion for countably many masses in the finitely generated case and the uniform comparison (3) follow under the stated hypotheses.
I found no gap in the new argument.
The comparison requires the endpoint condition in (2) on each projection operand in the lift and supplies no such subspace by itself.
It settles neither lower-bound question of A0006 v2.

### Both scalar reductions

For \(e=\mathrm t(E)<1\), C780 (6) with trivial twist and one output of trace one gives the strictly positive lower bound \(\sqrt{N-1}-\sqrt{Ne}\) on \(E\).
Normality of the finite trace allows this cut since the projections decrease to the kernel.
If \(\|T\xi\|,\|V\xi\|\to0\) on unit vectors, then \(a\|(I-E)\xi\|\le\|T\xi\|\) implies \(\|VE\xi\|\to0\) and \(\|E\xi\|\to1\), a contradiction.
Thus \(D\) has a bounded inverse.
The two block congruences in the calculation of C248 v2 (9) now have bounded inverses, and identify the kernel dimensions of \(x\) and \(T^*T\) since the other diagonal blocks are invertible.
Positivity follows from the diagonal form with \(T^*T\), and \(VD^{-1}V^*\ge0\) gives the upper bound.

For \(\theta<1/2\) the trace above \(b\) tends to \(1-\theta>1/2\) as \(b\downarrow0\).
Free product normal form gives freeness with the conjugate, so C1342 (6) applies with total trace \(2p>1\).
Multiplication by \(b^2\) gives the claimed strict bound for \(B\).
Write \(U=(x,x')^{\mathsf T}\), so \(UB^{-1}U^*\) projects onto the closed range of \(U\).
The first compression has quadratic form \(\|B^{-1/2}x^*v\|^2\), with kernel of trace \(\theta\) since \(x=x^*\).
The first compression of \(I-UB^{-1}U^*\) kills \(v\) precisely when \((v,0)\in\operatorname{ran}U\).
These \(v\) form \(x\ker x'\), on which the dimension assertion follows by polar decomposition because \(x\) on \(\ker x'\) inherits the lower bound of \(U\).
This verifies the endpoint calculation of C429 (1) with a bounded inverse.
Neither spectral cut enters the rational expressions.

### Group classes and quantifiers

Regular rank plus nullity is the number of input coordinates with the specified trace.
Thus failure in the finitely generated class selects the nonintegral alternative of C248 v2, including positive integral inputs on one group for each prescribed countable list.
The free conjugates of C773 give enough distinct letters for every finite row inside one free group of rank two.
Right cosets preserve the estimates and traces, and the same third generator is free from the algebra containing all the first reductions.
These free products preserve finite generation and torsion-freeness.

For a finitely presented witness the trivial subgroup satisfies the hypothesis of C1394 at \(k=1\).
Its (2) has just the trivial character, with the original trace and a finitely presented torsion-free group.
The first reduction gives a positive scalar of nullity \(\alpha\in(0,1)\).
On the finite direct product positivity makes the kernel of the sum the intersection of the coordinate kernels, of product trace \(\alpha^l\).
For large \(l\), \(m=\lceil 1/(2\alpha^l)\rceil-1\) is positive and \(0<1/2-m\alpha^l\le\alpha^l\), including exact divisibility.
Diagonal copies add their nullities.
The two reductions take free products with free groups of finite rank, and all products here preserve finite presentation and torsion-freeness.
This yields arbitrarily close masses from below, with the group allowed to vary.
In either converse a single positive mass below \(1/2\) suffices since the full system for \(f\) has that nullity by invertible elimination, unchanged by clearing denominators on the same group.

### Comparison on the lifted subspace

The linear system in C347 v3 works for rectangular outputs.
Parallel sums have diagonal auxiliary pivots, products add a triangular step with an identity pivot, and inversion uses the previous full system, invertible by its pivot and its square invertible Schur complement.
Pushing adjoints inward preserves these hypotheses.
This proves bounded invertibility of each auxiliary pivot and justifies the converse above.
For \(H(p)\), bounded invertible elimination preserves a positive lower bound for the full system at this evaluation.

If \(A\) and \(R\) denote the old rows after substitution and the added rows, respectively, the scalar inequality including \(a=1/2\) gives \(\|(D(p)-A)\xi\|\le2\|R\xi\|\) by spectral calculus on each operand separately.
Consequently \(\|D(p)\xi\|\le\|A\xi\|+2\|R\xi\|\le\sqrt5\|D_1\xi\|\).
This uses neither mutual commutation nor an inverse evaluated in \(H(f)\).
Linearizing just the remaining contraction expressions gives another boundedly invertible auxiliary pivot, so \(D_2\) is bounded below.
The formal denominators fix \(q\) before evaluation, and \(Y=(qD_2)^*(qD_2)\) is integral and boundedly invertible.

On the original lift of \(L\), (2) kills both \(R\) and the difference in the old rows.
Solving the remaining auxiliary equations therefore leaves output \(H(p)u\) and zeros.
The composite lift intertwines right translations and has the coordinate projection onto the original input as a contractive left inverse, hence has closed image of dimension \(\dim_G L\).
On this image \(qD_2\) has norm at most \(qt\).
By C448 (4) the spectral projection of \(|qD_2|\) on \([0,qt]\) has at least this dimension.
Squaring the threshold and omitting the zero kernel gives (3) with \(C=q^2\).
For \(t=0\) the lower bound on \(H(p)\) forces \(L=0\).
Only the template and \(C\) are uniform here, with no uniform inverse norm needed.

### Source scope

The cited fixed passages supply the stated inputs at their uses.
C1396 gives the antecedent construction with affiliated inverses, while the two strict lower bounds above justify the stronger inversion requirement.
Only the system construction of C347 v3 is used, independently of its sofic Brown measure theorem.
I found no missing source for a new substantive step.
I checked the cited mathematical interfaces as given inputs, without reauditing the upstream proof chains or their external literature.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C3021 v1 statement](../../claims/Yin_C_A3021_v1.md#statement) | Both classes, countable choices, all system hypotheses and uniformity. |
| [Finding](#finding) | [C3021 v1 argument](../../claims/Yin_C_A3021_v1.md#argument) | Complete proof including both converses, bounded pivots, the lift and (3). |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace, templates and limits of the implication for the two questions. |
| [Finding](#finding) | [C780 v1](../../claims/Yin_C_A0780_v1.md#comparing-two-subspaces-with-free-letters) | Equation (6) on a spectral cut with one output. |
| [Finding](#finding) | [C248 v2](../../claims/Yin_C_A0248_v2.md#statement) | Alternative (1) and simultaneous positive integral inputs. |
| [Finding](#finding) | [C248 v2 simultaneous choices](../../claims/Yin_C_A0248_v2.md#integer-matrices-and-countable-simultaneous-choices) | Same group for all prescribed targets. |
| [Finding](#finding) | [C248 v2 scalar](../../claims/Yin_C_A0248_v2.md#removing-one-dimension-and-passing-to-a-scalar) | Block identity (9) with the new row. |
| [Finding](#finding) | [C1342 v1](../../claims/Yin_C_A1342_v1.md#the-bottom-of-a-sum-of-free-projections) | Equation (6) for the two free high spectral projections. |
| [Finding](#finding) | [C429 v1](../../claims/Yin_C_A0429_v1.md#halving-an-unknown-nullity) | Equation (1) and both endpoint spaces. |
| [Finding](#finding) | [C773 v1](../../claims/Yin_C_A0773_v1.md#a-lower-norm-estimate-using-free-letters) | Free conjugates and passage to the larger group. |
| [Finding](#finding) | [C1394 v1 hypotheses](../../claims/Yin_C_A1394_v1.md#statement) | Rank failure and finite presentation with trivial normal subgroup. |
| [Finding](#finding) | [C1394 v1](../../claims/Yin_C_A1394_v1.md#common-dimensions-and-group-operations) | Equation (2) at \(k=1\) with the original trace. |
| [Finding](#finding) | [C1396 v1](../../claims/Yin_C_A1396_v1.md#two-atoms-with-almost-all-the-mass) | Antecedent endpoint construction only. |
| [Finding](#finding) | [C347 v3](../../claims/Yin_C_A0347_v3.md#an-actual-linear-system-and-its-spectral-comparison) | System construction specialized to bounded inverse gates. |
| [Finding](#finding) | [C448 v1](../../claims/Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold) | Equation (4) on the composite lift. |

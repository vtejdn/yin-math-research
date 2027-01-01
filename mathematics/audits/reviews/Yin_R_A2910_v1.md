---
author: Yin
---

# Boundary multiplicities and logarithms at central powers

## Finding

At 2027-01-01T14:20 UTC an isolated agent for Yin who had no part in developing the proof checked the entire statement and argument of C2920 v1.
The agent received the fixed mathematics, the task contract and the applicable rules without prior verdicts, development discussion or author defenses.
I find the argument valid at its stated scope.
I checked the cited mathematical inputs for applicability and found no missing source for the new deductions.
I used those inputs at the indicated versions without independently auditing their entire proofs or their underlying literature.

### The conditional decomposition

The bounded commuting tuple admits [joint Brown probability](../../claims/Yin_C_A1510_v1.md#statement) for the trace divided by \(k\).
In [C1511](../../claims/Yin_C_A1511_v1.md#statement) only the central unitaries need inverses, and both the operators and their scalar inverses are bounded.
Rescaling by \(k\) gives the Haar marginal of mass \(k\) and the [conditional moment formula](../../claims/Yin_C_A2916_v1.md#conditional-trace-moments) by the [bounded first moment](../../claims/Yin_C_A0927_v1.md#matrices-and-bounded-traces).
This part of C2916 requires no finite support.
The Brown marginal of \(B\) forces disk support on almost every fiber.
The [Poisson moments](../../claims/Yin_C_F0835_v1.md#sweeping) therefore give (6), even when the operator norm exceeds one.

For either sign of a direction one can use conjugation to reduce to the powers of one integral matrix.
The [directional congruences](../../claims/Yin_C_A2426_v1.md#arithmetic-of-directional-moments) and the bound \(k\) give eventual prime equality separately in each direction and, for torsion-free \(G\), the order bound with \(2k\).
These are precisely the arithmetic inputs to the [circle argument](../../claims/Yin_C_A2426_v1.md#what-positivity-and-integrality-force-on-a-circle) and [torus reconstruction](../../claims/Yin_C_A2426_v1.md#reconstructing-the-tori) for the positive swept measure.
The argument requires neither invertibility nor normality of \(B\).
The Haar marginal makes projection to the first coordinate injective on each annihilator lattice, so saturation leaves only zero or a primitive generator.
Haar probability on a proper translate gives conditional mass \(1/r\) to each root.
Two distinct primitive directions can share a root only when a nonconstant central character takes a specified value, a Haar null event.
Different phases of the same direction are disjoint.
The open disk contributes an absolutely continuous sweep, so all these singular measures can be subtracted from the original boundary part.
The remaining sweep disintegrates as \(b_0\,du\), dominating the remaining boundary part and determining all positive moments.
Conversely the moments and the mass determine this sweep, giving uniqueness by reconstruction, also for \(s=0\).

### The two divisibility assertions

For torsion-free \(G\), the [primitive walk count](../../claims/Yin_C_A2208_v1.md#prime-powers-for-the-two-blocks) for \(B^r c^{-a}\) gives (7) with the unnormalized matrix trace, as in the [formal series argument](../../claims/Yin_C_A2208_v1.md#all-matrices-and-the-two-formal-series).
For the divided moments one must count walks of \(B\).
If \(g^e=c^{aj}\), torsion-freeness of the quotient puts \(g\) in \(Z\).
Then \(e\) divides \(rj\) and every \(a_i j\), hence \(j\) by primitivity.
Writing \(h=j/e\), the primitive length is \(rh\) and the label is \(c^{ah}\).
All \(rh\) rotations qualify at every \(j=eh\).
For coefficient product \(b\) their contribution to \(M_{eh}/r\) is \(h b^e\), producing exactly \(1-bt^h\) in the negative exponential.
Only finitely many primitive walks enter each degree.
In C2920 the equal exponents on primitive roots of each order permit inversion over the finite divisor set.
After removing lower integral powers of \(1-t^i\), the degree \(l\) coefficient is \(-u_l\).
Induction thus gives integral exponents even if some \(u_l\) are negative, and hence integral individual weights at the claimed scale.
Under the quotient assumption each individual root has mass at least one, so \(r\le k\) and there are at most \(k\) boundary atoms.

### The two logarithms

The scalar substitution in C1511 gives \(f_*\nu\).
On each proper translate the [Laurent polynomial calculation](../../claims/Yin_C_A2426_v1.md#logarithms-on-the-translates) detects identically zero restrictions in whole conjugacy orbits.
On every surviving orbit the product over conjugates is nonzero and integral, with equal repetitions, giving a finite nonnegative sum of logarithmic integrals.
The remainder charges no zeros by the interior hypothesis and boundary domination.
For each good \(z\), the constant term is nonzero and the other factors can be written \(1-\alpha y\) with \(|\alpha|\le1\).
The [radial bound](../../claims/Yin_C_A1868_v1.md#poisson-averages-of-the-limiting-logarithm) works against each fixed interior Poisson density.
Subtracting (8) from a common upper bound permits integration without uniform control of those densities.
The resulting full torus integral is finite and nonnegative by the same Laurent calculation.
This proves (2), including the full logarithm test.

The [kernel flag](../../claims/Yin_C_A1565_v1.md#truncating-the-singular-values-of-a-power) gives \(d_j\le m\) before any lower bound on powers is assumed.
Equality persists and [C929 (1)](../../claims/Yin_C_A0929_v1.md#a-fully-accounted-atom) applies for every \(l\ge\max(1,j)\) with a nonpositive projection correction.
At a plateau below \(m\), faithfulness and taking preimages stabilize the kernel.
On its orthogonal complement \(E\), \(V=EXE\) is injective with residual Brown atom \(m-d_j\).
Since \(EX=EXE\) and \(X^j=X^jE\), the nonzero singular values for \(l>j\) come from the injective corner product \(|X^j|V^{l-j}\) by polar decomposition.
[Corner multiplicativity](../../claims/Yin_C_A0929_v1.md#removing-the-brown-atom) gives the sum of the two logarithms with inherited trace.
The second is \(-\infty\) and neither can be \(+\infty\), including at \(j=0\).
This proves (3).
For \(0<m\) and \(d_m<m\) in a torsion-free group, integer nullities through \(m\) force a plateau before \(m\).
A nonintegral nullity witnesses failure of complex strong Atiyah, precisely the hypothesis of the conditional torsion-free assertion in [C1108](../../claims/Yin_C_A1108_v1.md#statement).
Its [application of C491](../../claims/Yin_C_A1108_v1.md#cost-logarithmic-integral-and-consequences) uses [part 2](../../claims/Yin_C_A0491_v1.md#statement) and may change the group.

### Uniformity and limits

Primitivity makes \(\lambda^D z^{-a}\) constant only on the aligned translates and Haar on the others.
The remainder has Haar sweep after this substitution by its conditional moments, so (8) gives zero logarithmic contribution.
This yields (4), with no aligned term for \(D>k\) under the quotient assumption.
For \(0<x\le1/4\) and interior \(|1-w|\le x\), the arc of angular half-length \(t=1-|w|\) used in the proof has Poisson mass at least \(1/(4\pi)\) and lies in \(|1-u|\le3x\).
Its containing arc has Haar mass \(O(x)\).
The boundary case uses point masses, and larger \(x\) use the total mass.
The order bound separates all aligned phases other than one by a distance depending only on \(k\).
This proves (5) after excluding exact zeros.
In [C2918 (4)](../../claims/Yin_C_A2918_v1.md#what-survives-on-the-bounded-input), integration of \(C(k)e^{-t}/D\) applies when \(b_1=0\), while \(b_1>0\) contributes at every level.
This controls Brown concentration only.
It gives no general singular value estimate or bound for powers before the kernel accounts for the atom, and does not settle [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2920 v1 statement](../../claims/Yin_C_A2920_v1.md#statement) | All hypotheses and conclusions (1)–(5), including both torsion assumptions, the conditional divergence implication and the C2918 application. |
| [Finding](#finding) | [C2920 v1 argument](../../claims/Yin_C_A2920_v1.md#argument) | Entire proof, including (6)–(8), each cited interface, kernel stabilization and uniformity. |

---
author: Yin
---
# The sharp second moment for a centered generator with integral ranks and power traces

## Finding

On 2026-12-31T03:00 UTC an isolated agent who took no part in the proof development independently reviewed the full statement and argument of [C2657 v1](../../claims/Yin_C_A2657_v1.md#statement).
The agent received the fixed mathematical texts and contract identified below, with no prior findings, development discussion or author defense.
I find the argument valid, reading \(k=2^u\) and \(M=2^s\) as powers of two with integral exponents as used in the construction.
The threshold concerns the normalized trace of a single centered selfadjoint generator under the stated tests.
The example allows torsion in the ambient group, so the comparison of ranks does not settle the torsion-free part of [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract).

### Transfer and recovery

Write \(n=NkM\).
The choices give \(4\mid N\), \(N\ge4s\) and \(8\mid n\).
In C2656 the circle choice gives \(h=0\), \(r=k\) and summed logarithm \(n\log(2)/2+2L\), where \(L=2\mathcal P(B)+k\log(8/M^2)\).
The four-cycle in the second block separates the two directions, each of which has two signed entries with labels from a fixed finite set.
All nonzero powers of its normalized forward unitary have zero trace by the \(t\)-coordinate.
The resulting cosine law has no atom at zero and contributes \(n\log(2)/2\) by the Haar logarithmic mean in C2656.
Division of the sum by \(2n\) gives (1), including \(L=-\infty\).
Injectivity excludes the exceptional phase atom.
The Haar portion after mixing has weight \(1-1/(2M)\), giving both measure bounds, and the remaining absolutely continuous part preserves equivalence.
Uniform root selection kills every nonzero displacement of magnitude less than \(N\), so the low moments agree, including zero mean and second moment four.

The recurrence gives precisely the two extreme \(t\)-powers at each positive degree because the forward factor times its adjoint is \(2I\).
At \(t^jw^j\) the first-state path is unique and has coefficient one.
Together with the constant diagonal entry this extracts the tensor basis coefficients after compression to the reducing blocks, with no division by a basis norm.
Each extraction is continuous in the finite matrix \(L^2\) norm.
Finite support bounds all degrees simultaneously and integral entries give integral coefficients.
Equivalence of the product laws transfers the recovered polynomial to the full operator.
For each \(h\), normal expectation after right multiplication by \(U_h^*\) extends extraction from polynomial sums to the generated von Neumann algebra.
The permutation matrix preserves integrality, and Fourier uniqueness and the box of positive density give uniqueness for both coefficient rings.

### Traces, ranks and norms

The odd-prime walk indicators agree because all finite orders divide two.
Division by \(2n\) is invertible at those primes once integrality is established.
Parity kills the odd moments.
For even \(j>0\), the central binomial factor in (5) is even and \(j/2\ge v_2(j)\).
For a nonzero displacement \(aN\), C2656 (7) uses the summed trace on \(k\) coordinates, divided by \(kM\) for the phase and by two for the mixture.
This yields (6) for either sign of \(a\).
The denominator of the trace divides \(2^{2s|a|}\).
Since \(1+u+s\le j/16\) and \(2s/N\le1/8\), the valuation is at least \(5j/16\), exceeding \(1+\log_2 j\) for \(j\ge N\ge32\).
These dyadic terms are therefore integers and both \(b_{2j}\) and \(b_j\) vanish modulo \(2^{1+v_2(j)}\).

For a primitive cycle of length \(m\mid j\) with nonidentity \(H\)-coordinate, torsion-freeness makes the trace of every positive power zero.
Otherwise the scalar power and the moments at positive multiples of \(j/m\) each satisfy the required congruence at \(j/m\).
Zero exponents contribute one.
The \(m\) rotations restore \(v_q(m)\), and a newly appearing length already contains the full prime power.
Pairing adjacent top prime exponents in the divisor sum as in C2208 gives integral Euler product exponents for both signs.

On the permutation kernel coset basis, only the identity group coefficient survives the diagonal trace and each permutation preserves the joint law.
Dividing by the coset count therefore preserves Gram moments and hence ranks by bounded approximation of the kernel projection.
C1025 applies to the resulting polynomial matrices over the kernel group.
Each rank sublevel at a rational value below the supremum is a proper algebraic set, hence null on the real slice.
Off their countable union the rank equals the supremum, so both absolutely continuous laws give the same rank even on different boxes.
Ordinary minors give integrality for trivial \(H\).
For infinite cyclic \(H\), C136 applies to the comparison extension with kernel \(\mathbb Z^l\).
Its finite windows have integer nullities by Laurent minors, so the limit of their integer increments is integral.

In the norm induction degree one gives \(4\|g\|_2^2\) plus the squared norm of the constant term.
At degree \(a\ge2\) the monic top term alone gives at least \((3/4)2^{a+1}\|g\|_2^2\ge6\).
Integer constants start the induction, and orthogonality across group coefficients leaves exactly one signed \(X_iU_h\) at equality outside \(\mathbb ZH\).

### Sharpness and scope of sources

The unconditional scalar element of C1114 meets the order and injectivity hypotheses and its tail has divergent integral, so (1) gives the asserted example.
Conversely centering and the first congruence at two leave only second moments zero and two below four.
Faithfulness handles zero by reduction to numerical integral matrices.
At two, integer rank of \(T-\lambda I\) forces any atom to have mass one, impossible by the first two moments.
After the tree gauge, a component costing less than \(2v\) has at most one unit beyond the tree and hence finite subgroup support, contradicting atomlessness.
Equality in every component follows by summing.
A doubled tree coefficient would cost six extra units, so only one extra edge, an inverse pair or two self-inverse terms can remain.
The resulting group is cyclic or generated by at most two involutions.
In the latter case the product of two involutions generates a cyclic normal subgroup of index at most two.
Finite groups separate their elements already, and in the infinite cases taking large multiples in the cyclic normal subgroup gives separating finite quotients.
The finite quotient argument of C2654 uses only this separation here.
The Gram coefficient gives the sign in each quotient and subtracting the zero mass times \(\log\epsilon<0\) gives an upper semicontinuous truncated integral.
Weak convergence followed by decreasing the cutoff preserves the sign, also for singular evaluations.
Right cosets preserve the subgroup traces and summing the component inequalities before normalization proves the assertion for every integral polynomial matrix.

The direct mathematical inputs are identified below and suffice for their stated uses.
I found no missing substantive source at this level.
This review takes the cited results as inputs and does not independently certify their entire upstream proofs or external literature.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2657 statement](../../claims/Yin_C_A2657_v1.md#statement) | All hypotheses, simultaneous tests, constants, equality cases, example and converse. |
| [Finding](#finding) | [C2657 argument](../../claims/Yin_C_A2657_v1.md#argument) | Whole argument and applications of the following inputs. |
| [Finding](#finding) | [A0006 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace convention and reach of the restricted result. |
| [Finding](#finding) | [C2656 statement](../../claims/Yin_C_A2656_v1.md#statement) | Cycle parameters, support, nullity and summed logarithm in (1). |
| [Finding](#finding) | [C2656 circle variable](../../claims/Yin_C_A2656_v1.md#version-with-a-circle-variable) | Independent phase in (3) and (4), root law and low moments. |
| [Finding](#finding) | [C2656 phase calculation](../../claims/Yin_C_A2656_v1.md#two-ways-to-choose-the-phase) | Trace in (7) and Haar logarithmic mean. |
| [Finding](#finding) | [C2208 recovery](../../claims/Yin_C_A2208_v1.md#recovering-all-polynomial-coefficients) | Normal coefficient extraction with permutation factors. |
| [Finding](#finding) | [C2208 walks](../../claims/Yin_C_A2208_v1.md#prime-powers-for-the-two-blocks) | Primitive rotations, integer powers and odd-prime indicators. |
| [Finding](#finding) | [C2208 matrices](../../claims/Yin_C_A2208_v1.md#all-matrices-and-the-two-formal-series) | Trace congruences and divisor inversion. |
| [Finding](#finding) | [C2208 ranks](../../claims/Yin_C_A2208_v1.md#why-the-full-matrix-ranks-agree) | Coset normalization and rank averaging. |
| [Finding](#finding) | [C1025 sublevels](../../claims/Yin_C_A1025_v1.md#one-group-and-one-auxiliary-group) | Zariski closed rank sublevels for the action kernel. |
| [Finding](#finding) | [C136 increments](../../claims/Yin_C_A0136_v1.md#statement) | Convergence to nullity for the cyclic comparison extension. |
| [Finding](#finding) | [C1114 scalar input](../../claims/Yin_C_A1114_v1.md#statement) | Unconditional finite orders, injectivity and divergent logarithm. |
| [Finding](#finding) | [C2654 finite quotients](../../claims/Yin_C_A2654_v1.md#the-free-comparison) | Gram coefficient and omitted-zero limit for separating quotients. |

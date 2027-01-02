---
author: Yin
---

# Weighted logarithmic comparison and the loss of two polar factors

## Finding

At 2027-01-02T08:22 UTC an isolated agent independent of proof development reviewed the entire statement and argument of C3052 v1 for Yin.
The agent received the fixed claim, the A0006 v2 contract and the mathematical inputs listed below, without development material or earlier findings.
The proof establishes all the stated conclusions.

### Cutoffs and the common sequence

For a unit, inversion interchanges the two strict logarithmic tails by polar decomposition.
Applying the low projection argument of C1311 to a product and its inverse therefore counts each sign once.
The substitution \(t=2u\) costs at most a factor two in the weighted integral, giving closure under products.
Adjoints and unitary factors preserve the singular law.
C1681 (2) gives additivity on \(\mathcal G_0\) since all three logarithms are then integrable.

Use the algebra with its given trace as the size-one case of C1192.
There is no kernel term, so integrating (5) there over \([-t,t]\) costs \(2t\) times the rank error.
Its (3) with the right multiplier equal to the identity bounds the change of a clipped trace even for nonintegrable \(L(W)\).
For bounded invertible \(W\), the two Gram inequalities in C3052 bound the displacement of the ordered logarithms by \(s\).
The discarded function \(u-f_t(u)\) is 1-Lipschitz and vanishes on both values whenever the original logarithm lies in \([s-t,t-s]\), including the endpoints.
This yields (5) after subtracting the additive trace identity.
Replacing \(W\) by \(W_v\) costs at most \(4tF_W(v)\) in the two clipped traces at fixed \(s,t\).
For (6), the left multiplier \(R_t R_s^{-1}\) is unitarily conjugate to \(\exp(f_t(L(R))-f_s(L(R)))\), so its cost is exactly the indicated tail integral.

The base term \(sF_{B_i}(t-s)\) is \(O_i((\log t)^{-2})\).
For the finite sum \(F\), Tonelli's theorem in (7) restricts the inner \(t\)-integral to \(u\le t\le 2u(2\log u)^h\) once \(s(t)/2\ge\sqrt t\).
Its logarithmic length is \(O_h(\log\log u)\), leaving an integrable majorant \(C_hF(u)/\log u\) for large \(u\).
The first term also has finite integral by \(\mathcal G_1\).
Every final interval has infinite mass for the measure in (7), so the sum of both errors tends to zero on a common sequence.
The inclusion of \([s/2,s]\) controls \(sF(s)\) even at atoms.
This proves (2) simultaneously for the given list.

### Products and successors

For a fixed word of length \(r\), telescoping bounds the rank error by the sum of the individual tails.
The cutoff \(rs\) contains the entire logarithmic spectrum of the product of truncated factors by the norm bounds on it and its inverse.
Thus each relative factor contributes zero in the limit, including after adjoint or inversion.
Integrability gives both \(sF(s)\to0\) and trace convergence for each inserted factor, and trace convergence for the final product when it belongs to \(\mathcal G_0\).
The argument requires no integrability of intermediate products.

C2980 v2 (7a) applies to the bounded injective setting of C3048 without either ratio test.
Finite loss for the square contraction \(T\) gives a unit in \(\mathcal G_0\).
The identity \(A_a^{-1}XA_a^{-1}=e^d T A_b A_a^{-1}\) puts \(|R_a^{-1}|^2\) in \(\mathcal G_1\).
Halving the absolute logarithm preserves membership, and \(R_b=(A_b A_a^{-1})R_a\).
Trace preservation gives the two equalities of laws, with \(L(A_e)=L(X)/2\).
The order \((R_a^{-1})^* R_b^{-1}=A_a^{-1} X A_b^{-1}\) leaves only the scalar \(e^{-d}\) contributing to \(\ell(T)\) for the normalized trace.
Hence \(\eta=d>0\), excluding the two cases where \(T\) is unitary.
Under the invariant factorization in C2980 v2, the unchanged kernels give unitary left and right changes of \(T\).
One may check the weighted hypotheses on the normalized data and transfer the loss.

### Range of the example and review

The cycle masses are summable by doubling of \(u_k\), and the cyclic permutation preserves each point mass within a cycle.
The two weighted costs per cycle are \(O(k^{-\alpha})\) and \(O(k^{\lambda-\beta})\), summable for every specified pair of exponents with \(0<\lambda<\beta-1\).
At each fixed \(s\ge1\) the trace series converges absolutely by bounded clipping and telescopes to \(-a\).
This defeats (2) for the weakened pair hypothesis alone.

The five fixed references supply the cited estimates and identities at the indicated scopes.
I found no missing substantive input in the new argument.
This review accepts the upstream results as given and checks their applicability without reauditing their full proofs or the reported literature search.
The criterion and the example leave the individual and uniform lower bounds in A0006 v2 undecided.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C3052 v1 statement](../../claims/Yin_C_A3052_v1.md#statement) | All quantifiers, weights, product assertion, example and polar consequence. |
| [Finding](#finding) | [C3052 v1 argument](../../claims/Yin_C_A3052_v1.md#argument) | Entire proof and application of the fixed inputs below. |
| [Finding](#finding) | [C1192 v1](../../claims/Yin_C_A1192_v1.md#a-bound-for-changing-coordinates) | Rearrangement estimate (3) for left multiplication. |
| [Finding](#finding) | [C1192 v1](../../claims/Yin_C_A1192_v1.md#expansion-in-a-positive-direction) | Rank estimate (5) for strict upper tails. |
| [Finding](#finding) | [C1311 v1](../../claims/Yin_C_A1311_v1.md#elementary-comparisons-and-minimality) | Low projections and product tails. |
| [Finding](#finding) | [C1681 v1](../../claims/Yin_C_A1681_v1.md#statement) | Trace identity (2) in the integrable case. |
| [Finding](#finding) | [C3048 v1](../../claims/Yin_C_A3048_v1.md#a-subgroup-defined-by-a-relative-logarithm) | Action, trace convention, widths and polar identity. |
| [Finding](#finding) | [C3048 v1](../../claims/Yin_C_A3048_v1.md#the-comparison-of-successors) | Order of factors in the Gram identity. |
| [Finding](#finding) | [C2980 v2](../../claims/Yin_C_A2980_v2.md#an-exact-identity-and-the-widths-of-its-factors) | Loss bound (7a) without ratio tests. |
| [Finding](#finding) | [C2980 v2](../../claims/Yin_C_A2980_v2.md#applying-the-estimate-to-7) | Invariant normalization and unitary cases. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Comparison with the scope of the lower-bound questions only. |

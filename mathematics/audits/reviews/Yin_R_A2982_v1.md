---
author: Yin
---
# Independent review of the Gram comparison by group differences

## Finding

At 2027-01-02T00:20 UTC an isolated agent for Yin reviewed the entire statement and argument of [C2989 v1](../../claims/Yin_C_A2989_v1.md#statement), including the introductory scope and all consequences.
The reviewer had no role in developing the proof and received the fixed mathematics, the Task contract and instructions identifying the interfaces to check.
The assignment identified C2988 as separately reviewed.
No prior findings, assessments, development discussion or drafts were consulted.
I find the argument valid at its stated scope.

### The orbit and the kernel

The quadratic inequality gives \(aQ,bQ\le Q\), hence equality by trace preservation.
Square summability then puts \(Q\) over \(K\), and bimodularity gives \(YQ=0\).
The opposite kernel inclusion follows from positivity and faithfulness.
Filling with \(Q\) preserves the inequality by Cauchy–Schwarz and \(e^d\ge1\).
The appended columns leave the stabilizer unchanged.
Inverse letters act transitively as a monoid on the finite orbit, so shortest paths have length at most \(b_0-1\).
Uniform summation over the points makes \(R\) invariant even for nonnormal \(H\).

The empty path gives \(R^2\ge m\widehat Y\ge\widehat X\), with \(\widehat Y\) injective.
The contractions obtained by extending \(R\xi\mapsto\widetilde A_i^*\xi\) and taking adjoints are unique and hence fixed by \(H\).
The same construction for the whole matrix gives \(P\le I\).
Dense range transfers the quadratic inequality to \(P\), and compression to right cosets transfers it to \(Y_0\).
Cancelling \(R\) in its defining sum gives the orbit average \(I_k/(m b_0)\) for \(Y_0\).
On each unit vector at least one summand has quadratic form at least \(1/(m b_0)\), so the inverse word inequality gives precisely \(\epsilon\).

C2986 applies with trace \(\mathrm t/k\).
Multiplication by \(k\) and equality of the summed positive spectral measures of \(AA^*\) and \(A^*A\) give (1), including rectangular inputs and infinite losses.
There is no subtraction of two negative infinities.
On \(Q\), \(R\) acts by \(\sqrt{m b_0}\), so both normalized forms act by \(1/(m b_0)\).
Their finite logarithmic contributions there cancel, also when \(Q=I\).
For \(m=1\) the original forms agree.

### The common spectral subspace

The appended column block has adjoint zero on \(I-Q\), also after every selected translation.
Thus \(V^*V=Y_0-Q/(m b_0)\) bounds the squared norm below by \(\epsilon\) on unit vectors of \(F_t\).
In the translated quadratic inequality the other form is bounded by the identity, so the inverse step needs no displacement assumption.
Iterating on the same vector costs at most \(e^{2d}\) with exponent at least \(2^{-l}\).
Left multiplication by \(h_j(g_1)\) produces the row \(h_j(g_1g_i^{-1})\) in the required order.
Summing all \(m\) squared norms and dividing by the lower bound gives \(C\).

At threshold \(s=C\exp(-2^{-l}t)\), the map \((\mathbf1_{[0,s]}(M^*M)\otimes I_w)VF_t\) has initial support \(F_t\) because the complementary spectral subspace has strictly larger Rayleigh quotient on every nonzero vector.
The trace of the final support is at most \(w\) times the summed spectral trace in size \(m\), with no contribution from the added \(k\) columns.
Since \(\|M\|^2\le m^2\le C\), nonnegative integration counts each positive \(\lambda\) for \(2^l\log(C/\lambda)\).
Injectivity excludes a zero atom for \(M\).
The column unitaries and determinant-one scalar operations in C2988 take \(M\) to \(\operatorname{diag}(1,Z)\).
Thus the integrated bound is \(w\,2^l(m\log C-2\mathcal P_D(Z))\) even for a divergent integral.
Restriction of \(AA^*\) gives coefficient sum at most \(c^2\), each occupied coset contributes at least one to \(c\) for integral input, and each entry of \(Z\) has coefficient sum at most two.

### Consequences and source scope

The stabilizer has index \(b_0\), as required by C2988.
Its noninteger alternative gives a rank witness over the generated subgroup by restriction of regular traces.
For torsion-free \(G\), [C1396](../../claims/Yin_C_A1396_v1.md#statement) applies with trivial finite subgroup and without finite presentation.
The divergent example may live on a different finitely generated torsion-free group.
The two alternatives need not be exclusive.
For locally indicable \(D_*\), [C513](../../claims/Yin_C_A0513_v1.md#singular-matrices-and-the-group-consequences) with trivial normal subgroup supplies integer ranks and individual finiteness.

For two positions and torsion-free \(G\), the nontrivial displacement has infinite order and its difference has mean logarithm zero.
In the cyclic representation a singular value at most \(v\) forces \(|e^{i\theta}-1|\le2v\), on a fraction at most \(v\) of the circle.
Counting both singular values at \(v=\sqrt{s}\) gives the claimed exponential tail.
The fixed eigenvalue on \(Q\) contributes only on a bounded interval, so C2986 transfers every positive moment order in both directions.

For (7) of C2980 v2, \(d>0\) and \(Q=0\).
If \(\mathcal P_D(Z)>-\infty\) in the first case, (4) gives an integrable tail for \(P\).
The gap gives this directly for \(m=1\).
Integration on \([t/2,t]\) then gives \(t\,\mathrm t\mathbf1_{[0,e^{-t}]}(P)\to0\), which also proves injectivity.
Invariance gives \(UU^*,VV^*\le R^2\), and removing the injective left factor \(R\) preserves the two kernels.
Thus each polar coisometry changes only by a unitary on the left, preserving the singular law of the polar product.
Applying (7a) to \(P\) forces \(\eta=d\), excluding equal initial projections, in particular square factors.

For the semidirect product, commutation gives the action fixing \(J\).
A finite orbit of a nonempty finite support would give a finite invariant union containing a site.
Hence \(K=J\), and removing the \(J\) component on the left keeps representatives and displacements in \(D_0\).
Rank and logarithm pass to the ambient subgroup by right cosets.
Uniformity in the number of sites retains the quadratic hypothesis and requires the indicated test bounds with the other parameters controlled.

I found no missing source input in the new deductions.
I checked the cited applications, including the bounded factorization in [C2977](../../claims/Yin_C_A2977_v1.md#factoring-out-an-invariant-form) and the cutoff inequality in [C1327](../../claims/Yin_C_A1327_v1.md#two-products-with-given-marginal-laws), taking upstream results as given.
This finding does not re-audit their full proofs or external literature and does not resolve the unrestricted Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2989 statement](../../claims/Yin_C_A2989_v1.md#statement) | All hypotheses, both alternatives, constants, coefficient bounds and consequences. |
| [Finding](#finding) | [C2989 argument](../../claims/Yin_C_A2989_v1.md#argument) | Entire proof and applicability of its inputs. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace, omitted zero, complexity and scope of partial progress. |
| [Finding](#finding) | [C2987 normalization](../../claims/Yin_C_A2987_v1.md#argument) | Common kernel, filling, orbit average and coefficient bounds without the two action tests. |
| [Finding](#finding) | [C2983 inverse step](../../claims/Yin_C_A2983_v1.md#passing-the-spectral-cuts) | Iteration before the displacement assumption. |
| [Finding](#finding) | [C2986 comparison](../../claims/Yin_C_A2986_v1.md#statement) | Extended limit, change of normalization and moment transfer. |
| [Finding](#finding) | [C2988 alternatives](../../claims/Yin_C_A2988_v1.md#statement) | Word lengths, rank, logarithm and special cases. |
| [Finding](#finding) | [C2980 v2 polar loss](../../claims/Yin_C_A2980_v2.md#an-exact-identity-and-the-widths-of-its-factors) | Identity (7), invariant factorization and (7a) without the ratio tests. |

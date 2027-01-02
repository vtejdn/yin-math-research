---
author: Yin
---

# Inverse orbit growth and the lower spectral cut in C3057 v1

## Finding

At 2027-01-02T08:55 UTC a separate agent for Yin independently checked the entire statement and argument of C3057 v1.
The reviewer had no part in development and received the fixed mathematics and the contract listed below, with no development discussion, assessments or prior findings.
The stated estimates and the consequences for the original forms under (2) follow at the claimed scope.
The closing comment on possible growth rates needs a qualification given below.
It plays no role in the proof.

### The array

The first restriction in C3056 preserves the diagonal lower bound, the quadratic inequality and the kernel, with at most \(m\) positions of width \(w'\le mw\).
Every retained position is a ratio central at the discarded sites.
At the remaining sites any noncentral value of such a ratio forces the original test of C2997.
Thus the new ratios are central off \(\Omega_*\), even when some untested sites lie inside \(\Omega_*\).
The shared group can be taken to be the sum of the lamp centers off \(\Omega_*\), and each \(U_j\) the sum of the lamps on the translated parts of \(F\cap\Omega_*\) in block \(j\).
These groups give the required internal product once those translated parts are disjoint across the array.
Within a block the two invariant sets and the two disjointness conditions separate all translates of \(F\), giving the injective product map for the ratio group.
This only uses the base subgroup of the semidirect product.

The action on at most \(2s^3\) stabilizers has a finite image of order at most \(H\).
An inverse word representing any element of the image needs at most \(H-1\) letters by taking a shortest path there.
Transporting a stabilizer to that of a tested site gives at least \(g(N)\) distinct images within length \(N+H\), since equality of two images depends only on the stabilizer.
Selecting a common quotient value and correcting it on the left preserves at least \(g(N)/H\) distinct images within length \(N+2H\).
In the product of these independent choices the suffix of corrected factors fixes the relevant stabilizer.
Conditioning on the lazy suffix and the other factors therefore gives the atom bound \(H/g(N)\) at each site of the first kind.
Conditioning instead on the corrected factors gives the bound \(1/(4b_0s^2L)\) of C2983 (8) on the other infinite orbits.
Allowing all \(b_0\) possible returns of the tuple costs at most \(b_0s^2 nL H/g(N)\le1/4\) and \(b_0s^2 L/(4b_0s^2L)=1/4\) in the two union bounds.
This verifies (3), including the empty first set where the first product is the identity.
Since each infinite orbit gains an image at every step and \(2^N\ge N+1\), the stated lower bound on the floored \(n\) holds uniformly for large \(N\).

### The cut and the trace

Before conditioning, distinct \(x_i\) give entrywise expectation \(I_r/r\) for the projection \(C_0\).
Cross terms of its centered copies vanish entry by entry in the product trace, even though the copies share the matrix index.
The variance of the average is therefore \((r-1)/(Lr^2)\).
The closed cut of \(|M_j|\) through \(u\) is separated in the squared variable from \(1/r\) by at least \(1/(2r)\), giving mass at most \(4(r-1)/L\le1/(8m)\), including \(r=1\).
C3055 (1) applies with \(r\) inputs, at most \(Lr\) frequencies and \(rb=r/(2m)\le1/2\).
This uses only its conditional projection estimate and its direct comparison of cuts.
Neither the scalar test nor a sequence of increasing block sizes from its moment theorem is needed.
Even trivial \(U_j\) and repetitions of the central frequencies across blocks are allowed.

For \(V\) the column of adjoint coefficients of the restriction, each unscaled row on \(V\xi\) is \(h_{jl}(g'_1)(h_{jl}B')^*\xi\), where \(P'=B'(B')^*\).
The order of the factors is preserved.
The inverse steps and the normalization of the stack give the squared upper bound \(r^{-1}\exp(2d-2^{-D_1N-D_2}t)\) on unit vectors in the cut of \(P'\).
Since \(V^*V\ge\kappa I\), the strict comparison with \(\kappa u^2 e^{-2T}\) makes the lower spectral projection injective on their image space.
The input and output trace divisors give the multiplier \(rw'/k\le m^2w/k\).
For the stated \(N,T\), the term \(2^{-D_2}t^{3/4}\) eventually dominates \(2T\) and the fixed constants, while \(n\le g(N)\le t^{1/4}\) gives both the condition of (4) and absorption of \(n e^{-c_0'T}\) into \(C_1 e^{-c_1 g(N)}\).
The lower bound on \(n\) absorbs \(2^{-n}\) as well.

This excludes a kernel of \(P'\) without (2).
The equal kernels and the nonzero cut in C2983 (3) then transfer the closed cut to \(P\).
Uniformly for \(l'\le144s^4\), the argument \(2^{-l'}t-2d\) exceeds \(\sqrt t\) eventually, giving the factor \(1/2\) in \(A\) even after taking floors.
The cap \(2^N\) controls the bounded initial interval.
The rate assertions follow by substitution, and under (2) the tail times \(q t^{q-1}\) is integrable for every fixed \(q>0\), uniformly with common lower growth and the indicated parameters.

### Original forms and sources

The normalization in C3056 fills the invariant kernel at an existing position, with width \(w+k\), unchanged tuple orbit bound and a uniform positive lower bound for the normalized diagonal.
Its moment comparison and loss argument use precisely the injectivity and moment estimates just verified.
The factor \(k\) on the normalized loss and the factor two on the omitted logarithm of the integral matrix are those of C3056 (4).
A bounded relative loss alone leaves open a divergent logarithm over \(K\).
For the injective scaled identity, invariant factorization preserves the initial projections and the singular law of the polar product up to unitary factors.
Integrating the normalized tail on \([t/2,t]\) gives \(t\,\tau\mathbf1_{[0,e^{-t}]}(P)\to0\).
Thus C2980 v2 (7a), which requires neither ratio test, forces \(\eta=d\).
Equal initial projections would give a unitary product and zero loss, and square factors have full initial projections by finiteness.

The fixed project references supply the inputs used by the new proof.
I found no missing external theorem in these deductions.
I checked those inputs for applicability, without recertifying their earlier proofs or their transitive literature.
This is a restricted comparison and gives no completion finding for either part of A0006 v2.

### Qualification on growth

The final sentence of the argument is valid for an arbitrary numerical lower bound such as \(N\log(N+1)\).
If read as an assertion about the actual function \(g\) in (2), it is false.
The finite number of conjugate stabilizers prevents that interpretation.

Indeed fix one tested \(v\) and one point for each of the \(p\le2s^2\) stabilizers on its orbit, including \(v\).
Read words in order of application.
From each chosen point take the shortest and then lexicographically first word for each reachable image, and let \(W\) be the union of these word sets.
Every contiguous subword belongs to \(W\).
Otherwise a better word at the representative of the intermediate stabilizer would give the same image there and hence at the intermediate point, improving the whole word.
Writing \(W_i\) for the words of length \(i\), stabilizer transport from \(v\) gives
\[
 |M_N v|\le\sum_{i=0}^N |W_i|\le p\,|M_{N+H}v|.
\]

If \(|W_j|\le j\) for some \(j\ge1\), consider all two-sided sequences whose length \(j\) blocks belong to \(W_j\).
Every word of \(W\) of length at least \(3j\), with \(j\) letters removed at each end, occurs in such a sequence.
Indeed among the first \(j+1\) length \(j\) blocks two coincide, and likewise among the last \(j+1\).
Repeating the intervening shifts indefinitely at the two ends preserves all allowed blocks and the trimmed middle.
The numbers of different blocks of lengths \(0,\ldots,j\) in these sequences are nondecreasing from one to at most \(j\).
Two successive counts must agree, so at that length each block has a unique right extension.
All longer counts are then at most \(j\).
Restoring the ends gives \(|W_i|\le j\,2^{2j}\) for \(i\ge3j\), contradicting (2) by the left inequality.
Thus \(|W_i|\ge i+1\) for all \(i\), and the right inequality gives \(|M_{N+H}v|\ge(N+1)(N+2)/(2p)\).
This holds at every tested site, and the cap \(2^N\) also eventually dominates a quadratic.
The distinction concerns only the interpretation of the closing comment and leaves every implication in the statement intact.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C3057 v1 statement](../../claims/Yin_C_A3057_v1.md#statement) | All hypotheses, uniform estimates, moment orders and original forms. |
| [Finding](#finding) | [C3057 v1 argument](../../claims/Yin_C_A3057_v1.md#argument) | Whole proof, including both product conditions, trace comparisons and the qualification on the final comment. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Omitted-zero convention and limits of the restricted result. |
| [Finding](#finding) | [C3056 v1 statement](../../claims/Yin_C_A3056_v1.md#statement) | Action, coefficient, normalization and original loss conventions. |
| [Finding](#finding) | [C3056 v1 argument](../../claims/Yin_C_A3056_v1.md#argument) | First restriction, array and product construction, kernel filling and removal of normalization. |
| [Finding](#finding) | [C3055 v1 statement](../../claims/Yin_C_A3055_v1.md#statement) | Conditional projection estimate (1) and group hypotheses. |
| [Finding](#finding) | [C3055 v1 argument](../../claims/Yin_C_A3055_v1.md#argument) | Unconditional law, scaled stack and projection comparison at the new parameters. |
| [Finding](#finding) | [C2997 v1 statement](../../claims/Yin_C_A2997_v1.md#statement) | Original test sites and inverse word convention. |
| [Finding](#finding) | [C2997 v1 argument](../../claims/Yin_C_A2997_v1.md#argument) | First restriction and the distribution after stabilizer correction. |
| [Finding](#finding) | [C2983 v1 statement](../../claims/Yin_C_A2983_v1.md#statement) | Equal kernels, nonzero cut and length bound. |
| [Finding](#finding) | [C2983 v1 argument](../../claims/Yin_C_A2983_v1.md#argument) | Inverse steps and infinite-orbit bound (8). |
| [Finding](#finding) | [C2980 v2 statement](../../claims/Yin_C_A2980_v2.md#statement) | Scaled identity and the two inequalities of (7a). |
| [Finding](#finding) | [C2980 v2 argument](../../claims/Yin_C_A2980_v2.md#argument) | Invariant factorization, polar loss and equal initial projections. |

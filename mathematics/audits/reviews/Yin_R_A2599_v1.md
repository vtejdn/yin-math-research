---
author: Yin
---
# Lamp degrees for the two inputs to a first return

## Finding

At 2026-12-30T22:04 UTC an isolated agent independent of proof development reviewed the entire statement and argument of C2618 v1.
The initial inputs were the fixed mathematics, the direct mathematical interfaces listed below, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and applicable rules.
The reviewer received no development discussion, author defense or prior project review of the claim and used no earlier verdict.

**Mathematical finding.**
The argument establishes (1), the relative tolerance adjustment and the alternative involving (2), including the stated applications and the example separating degrees from occurrence counts.
The estimate concerns one gate tested twice on large parts of the specified input.
It imposes no separate accuracy on the summands of the second input.
A bound on a final residual alone does not impose these two tests.
The uniform and individual lower bounds in the contract remain undecided by this argument.

### The two inputs and the circle comparison

For torsion-free \(K\), any element of finite order in the extension projects to the identity and hence belongs to the torsion-free lamp subgroup.
The product trace on the lamps and \(H\) gives \(a=2^{-h}\beta\) with the matrix trace summed.
Conjugation by \(V\) cycles the \(P_i\) because \(E\) commutes with \(V\).
The translates at steps \(1,\ldots,h-1\) miss \(p_0\) and the last one returns to it.
Thus the geometric sum followed by \(V\) gives \(QP_0\), and the last application of \(p_0\) gives \(V^hP_0\).
These identities and the factor \(\sqrt h\) in the norm of \(Q\) on \(P_0\) use only orthogonality and periodicity.
Infinite order is available for the cited return tests that identify the whole one-mark sector.
For a relative second error one can weaken both tolerances to \(e^{-s}\sqrt h\), with a nonpositive resulting depth automatic.

The countable reduction retains \(V\) and hence the whole rotation image.
Square summability supplies countable Fourier supports, and the subgroup algebra contains the bounded coefficients and \(E\) by Fourier projection.
The kernel projection and the support of its coordinate compression recover the graph there by bounded spectral calculus.
This also gives the fiber graph almost everywhere after expanding the \(h\) cosets and transforming the lamps.
The good projections can stay in the original algebra.
For each sign pattern with exactly one positive cosine, just one block contributes to \(P_i\), and each block is weighted by \(1/h\).
The independent phase with opposite exponents preserves product Haar law.
Changing it to its negative interchanges the two selected patterns up to null sets, with the other \(h-2\) negative signs costing \(4\cdot 2^{-h}\), also for \(h=2\).

Splitting words introduces one moving scalar row per occurrence.
The \(h\) copies of that row have exponent differences \(v_{l+i}-v_l\) up to sign and reindexing.
Including zero in each exponent interval bounds the sum of degrees after the unitary shifts by \(W\le 2\sum_v\|v\|_1\).
The residuals each use the gate once, and the extra equations, including applying \(E_c\) to the input, have degree zero.
This accounts for common lamp exponents and arbitrary coefficients independent of the lamps.

For (4), factoring \(A_t\) and transferring the Gram matrix to the selected coordinates gives \(I+r S_t^{1/2}\operatorname{diag}(I,dI)S_t^{1/2}\).
Factoring the \(d=1\) matrix and transferring the remaining Gram matrix to the output gives the asserted compression of \(rS_t(I+rS_t)^{-1}\).
The transfers preserve the summed trace logarithm since surplus zero singular values contribute \(\log 1=0\).
First \(A_t^{-1}\) tends strongly to the kernel projection, then the second regularization tends to the support of the compressed projection.
The graph isometry identifies its output corner with \(T(I+T^*T)^{-1}T^*\), even with nonunique auxiliary lifts.
A singular value \(x>0\) contributes through \(x^2/(1+x^2)\), so the logarithm has argument \((1+e^{2s}x^2)/(1+x^2)\) as required in \(\Phi_s\).
The traced differences stay between zero and \(s\) times the output dimension, so both successive limits pass through the circle integrals.
Fubini suffices for the exceptional fibers because the rotated tuple has product Haar law.

The stacked polynomial rows have trace one per scalar row and total degree at most \(W\).
The subharmonic mass estimate therefore applies to each regularized logarithm.
For a pole \(w\), the kernel centered by \(\log^+|w|\) has mean zero and upper bound \(\log 2\).
Applying the upper bound also to a subset's complement bounds the absolute integral on that subset by \(\log 2\).
The two restrictions of Haar measure have equal mass, so the disk comparison costs at most \(2W\log 2\) for each logarithm, including the trivial case of empty sets.
Taking the difference, multiplying by the other-sign probability and averaging over the blocks gives exactly \(16\cdot2^{-h}W\log 2\) in (3).

### The dimension loss and the omitted kernel

The spectral space strictly above \(e^{-s}\) misses \(G_b\) in the sense of zero intersection.
The cost at or below that threshold is at most \(\tfrac12\log 2\) per unit.
Above \(t=1/(8\sqrt h(h+1))\) it is at least \(s-L\) for \(L=\log(\sqrt2/t)\), since \(t^2/(1+t^2)\ge t^2/2\).
For \(s>L\), dividing (3) and the initial cost by \(a(s-L)\) gives the claimed relative losses, separately for both errors.
The orthogonal domain sum costs at most \(\sqrt h\) in norm.
The image constraint under \(Q\) costs at most the codimension of \(M_0\) inside \(P_*\) by polar decomposition of \((P_*-M_0)Q P_*\).
On the intersection with \(M_1\), the identity \(R_1-R_0Q=Q-V^h\) and \(\|Q\|\le h\) give the bound \(1/8\).

The diagonal phases on the \(P_i\) rotate the spectral law of \(V\) in \(P_*\).
Multiplying the short sum by \(1-w\) puts \(w^{h-1}\) within \(1/4\) of one, an arc of normalized length at most \(1/8\).
Since \(h-1\) is coprime to \(h\), at most \(h/8+1\) points in each orbit qualify, including endpoints.
The intersection thus has relative dimension at most \(5/8\) by comparison with the strict upper spectral space.
The two losses must total at least \(3/8\).
Subtracting at most \(s/4\) from the resulting \(3s/8\) gives \(s\le 3L+8+256(\log 2)W/\beta\).
For \(s\le L\) this already holds.

The exact graph supplies lifts column by column and forces \(J_y\ker B=0\).
For each difference \(Z_b\), killing the projection of \(BZ_b\) onto the indicated positive low spectrum of \(|B^*|\) costs at most \(b_B(e^{-s/2})\) by polar decomposition.
The inverse on the remaining positive spectrum has norm at most \(e^{s/2}\), and the kernel contributes nothing.
Failure of (2) therefore adds at most \(a/8\) to the combined trace loss and leaves error at most \(e^{-s}+e^{-s/2}\).
This proves the stated alternative, including nonpositive adjusted depth.
For fixed sizes and bounded coefficient sums the positive logarithmic part is bounded, whereas (2) contributes at least \(sa/32\) to the negative part.
Zero padding preserves the positive singular values and a fixed denominator costs at most a fixed rank bound times its logarithm.
This is a conditional obstruction to a uniform bound when \(sa\) diverges.

### Scales and occurrence count

In C2570 the remaining lamps and data lie in the rotation kernel.
The event that row zero alone has all its second markers positive is invariant under the simultaneous column rotation.
The time starts and the address image under \(D_*\) are also fixed by \(V_0\).
Thus the required \(E\) exists before the lower solve, without commutation between the shifts.
The joint marker probability is \(\delta^2(1-\delta)^{m-1}\ge1/(32m^2)\) for \(\delta=2^{-h}\).
The independent time and address contributions are at least \(c_0/T\) and \(15n/(16D_{\rm addr})\), since the cutoff makes the similarity boundedly invertible.
Using \(D_{\rm addr}\le 2nP^{1-9\cdot10^{-10}}\) and the stated time bounds gives the claimed lower bound on \(a\).
For \(s\asymp P\), \(L=o(s)\) and \(s\beta\ge sa\) exceeds every fixed power of \(\log P\).
In C2272 an independent shift fixes the data projection of summed trace at least one.
With \(h\) fixed, \(s\asymp A\) forces \(W\gtrsim A\), and \(A/n\) diverges.

For the two-site example the conditional loss per cosine is at most \(1/32\) by the sine chord bound.
Using the same retained projection twice gives combined loss at most \(1/8\).
At least one squared modulus in the denominator is at least two.
On the retained pattern and its translate the unwanted ratio is at most \((31/33)^d\), so the second error is at most twice this quantity.
Thus \(s=d\log(33/31)-\log 2\) works for large \(N\).
The \(N\) initial powers and Horner steps for \(N+1\) blocks, including the last coefficient of degree \(N^2\), cost \(O(N)\) occurrences and \(O(N^2)\) degree, also for the adjoints and the fixed number of graph compositions.
The binomial coefficient sum and maximum bound follow from \(2^d\) distributed over \(d+1\) coefficients.
This disproves the occurrence replacement with unrestricted coefficients.
For the final one-input example, infinite order gives Haar law and the finite zero set of \(Q\) has measure zero, so \(V^hQ^{-1}\) gives the claimed second output.

**Source completeness.**
The listed interfaces suffice at their indicated scopes.
The bounded invertible product calculation uses FK52 as recorded in U001, with rescaling of the tracial state to the summed matrix trace.
The reviewer checked the recorded adaptation and the relevant project deductions, without reopening the original article or auditing the upstream constructions beyond the interfaces below.
No source gap was found in these uses.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2618 statement](../../claims/Yin_C_A2618_v1.md#statement) | All group, trace, graph and tolerance hypotheses, both bounds and their stated scope. |
| [Finding](#finding) | [C2618 argument](../../claims/Yin_C_A2618_v1.md#argument) | Whole proof, both applications, degree example and limitations. |
| [Finding](#finding) | [C0516 graph](../../claims/Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | Equations (3)–(4), relative inverses and graph support. |
| [Finding](#finding) | [C0134 cosets](../../claims/Yin_C_A0134_v1.md#finite-coset-matrices) | Left coset blocks and normalization of the trace. |
| [Finding](#finding) | [C0468 comparison](../../claims/Yin_C_A0468_v1.md#a-local-logarithmic-comparison) | Polynomial row growth, subharmonicity and Riesz mass. |
| [Finding](#finding) | [C0508 potentials](../../claims/Yin_C_A0508_v1.md#averaging-the-logarithmic-kernel) | Disk formula and circle mean for equal-mass restrictions. |
| [Finding](#finding) | [FK52 U001](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Multiplicativity on bounded invertible factors in finite tracial algebras. |
| [Finding](#finding) | [C0735 period](../../claims/Yin_C_A0735_v1.md#one-position-per-period) | Equations (4)–(5) on the single marked sector. |
| [Finding](#finding) | [C1114 input](../../claims/Yin_C_A1114_v1.md#effective-small-spaces) | Small mass and circuit size at the indicated powers of two. |
| [Finding](#finding) | [C1114 tests](../../claims/Yin_C_A1114_v1.md#an-injective-template) | First return in (4) and dimension before the lift in (5). |
| [Finding](#finding) | [C2570 sites](../../claims/Yin_C_A2570_v1.md#the-measured-equations) | Shift action and size parameters. |
| [Finding](#finding) | [C2570 shifts](../../claims/Yin_C_A2570_v1.md#why-the-combined-shifts-work) | Equation (2), row event and input dimension. |
| [Finding](#finding) | [C0491 cutoff](../../claims/Yin_C_A0491_v1.md#a-bit-and-its-two-directions) | Address trace and bounded similarity on the cutoff. |
| [Finding](#finding) | [C0491 times](../../claims/Yin_C_A0491_v1.md#recording-the-times-by-permutations-of-independent-bits) | Full periods and starting proportion. |
| [Finding](#finding) | [C0491 markers](../../claims/Yin_C_A0491_v1.md#reading-the-addresses-with-two-additional-cyclic-shifts) | Probability in (5). |
| [Finding](#finding) | [C0491 top input](../../claims/Yin_C_A0491_v1.md#an-operator-with-fixed-formulas) | Starting coordinate and Schur complement (7). |
| [Finding](#finding) | [C0491 dimension](../../claims/Yin_C_A0491_v1.md#comparison-of-the-positive-singular-values) | Dimension of the address image used for (8). |
| [Finding](#finding) | [C2272 statement](../../claims/Yin_C_A2272_v1.md#statement) | Summed trace and size in (2). |
| [Finding](#finding) | [C2272 small space](../../claims/Yin_C_A2272_v1.md#connecting-the-outputs-of-a-single-arithmetic-matrix) | Trace-one graph and comparison of \(A\) with \(n\). |

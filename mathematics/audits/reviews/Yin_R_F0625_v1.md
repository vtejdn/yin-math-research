---
author: Yin
---

# The middle inverse and the Moore–Penrose potential comparison

## Finding

At 2026-12-26T14:47 UTC a separate agent for Yin independently checked the full statement and argument of [the candidate dated 2026-12-26T14:40](../../claims/Yin_C_F0621_v1.md#decision-middle-candidate).
The reviewer took no part in development and received the fixed candidate, its indicated inputs and the review questions, without development material, prior findings on the candidate or author defenses.

**Verdict.** The proof establishes (3) at both stated cutoffs, the coordinate formula, the weak convergence criterion and the sufficient condition on constant diagonal tuples.
The simultaneous conclusion is pathwise as in the proof, with the dimension and cutoff conditions imposed on the path under consideration.
The distinction for random sequences is detailed below.
No mathematical gap remains at that scope.
The result gives a criterion for the indicated single affine realization on singular sizes and leaves its general nonconstant case open.

### The two systems and the coordinate loss

In singular bases write \(Q=U_1\Sigma V_1^*\) on its positive part.
Then \(Q^*QQ^*=V_1\Sigma^3U_1^*\).
For a right side \(Q^*b\), projection onto \(K\) kills the cubic and forces \(V^*u=0\) by transversality of \(U\).
The equation fixes \(U_1^*u=\Sigma^{-2}U_1^*b\), and transversality of \(V\) fixes the remaining component in \(L\).
Thus \(Q^*u=V_1\Sigma^{-1}U_1^*b\), including the empty positive part.
An independent Gaussian pair is transverse to any fixed finite list of such pairs of kernels of the prescribed dimension almost surely, by conditioning and the nonzero determinant test.

The augmented elimination gives \(\det H_E=\det A_E\det(R-z)\) with \(\det A_E\ne0\).
For a middle source the first row forces \(V^*u=0\) and \(r\in L\), while the last row requires \(Pc=Q^*u\).
Equivalently, on \((P^*K)^\perp\) the map \(\pi_{(JL)^\perp}M_z\) is invertible onto \((JL)^\perp\) off the spectrum, since its denominator restriction \(Q:K^\perp\to L^\perp\) is bijective and its Schur complement is \(R-z\).
This gives the asserted kernel, range and rank, and the same solution in the bordered \(A_z\) with an auxiliary variable of the opposite sign.
The orthogonal summand added in \(N_z\) has inverse \(P^*F^*J^*\), proving (2).
Jacobi's identity on \(H_E\) deletes just the transposed middle index sets.

For both unbordered lifts the two missing subspaces are exactly the embedded \(K,L\) outside the output spectrum.
In singular bases the only surviving term uses all \(k\) null columns from the border and the positive diagonal from the lift.
In coordinate bases the \(k\) possible border entries must all be used, leaving the indicated signed minor.
This proves (4), also for singular coordinate projections with determinant zero.
For each projection the squared volumes sum to one over its coordinate lists.
Each maximum volume is therefore at least \(\binom{qn}{k}^{-1/2}\), and choosing the two lists separately gives a product at least \(\binom{qn}{k}^{-1}\).
The lists are independent of \(z\) and work for both lifts.
The loss is zero for \(k=0\) and at most \(k\log(eqn/k)=o(n)\) otherwise.
At spectral points only the polynomial identity is needed.

### Counting the inverse singular values

Injectivity and the weak singular limit for \(Q\) give \(k=o(n)\).
The ordinary preparation is common to the finitely many block tests and gives \(|T|=o(n)\).
The input power bound applies with the diagonals set to zero.
Principal compression cannot increase the singular values, and the retained diagonal entries are bounded.
Thus on regular compacts the positive singular logarithms of all upper blocks are uniformly integrable with weight \(1/n\).
Outside the shrinking area exceptions the ordinary estimate places all zeros of a noisy diagonal block among its first \(\lceil400 q_\alpha^2\log n\rceil\) increasing values.
After lifting, the inverse of that block has the required integrable tails.
For sums and products, the two decreasing indices \(2i-1,2i\) are controlled by index \(i\) in each factor, with at most an additive \(\log 2\) for the sum in positive logs.
This propagates the estimate through the finite triangular inverse and bounded changes of basis.

For a principal restriction \(D_0\) of \(D\) of codimension \(r\), decreasing singular values can only decrease, hence \(s_{j+r}^\uparrow(D)\ge s_j^\uparrow(D_0)\).
A rank-\(h\) perturbation costs at most \(h\) indices by intersection with its kernel.
These comparisons cost \(h,p|T|,k\) in succession, with no second charge for the output restrictions.

For the smaller cutoff the deterministic perturbation avoids using unrevealed data in the ordinary correction.
At each size only finitely many perturbations can make either determinant identically zero for a fixed sample.
Fubini and continuity off the finite spectrum permit a deterministic choice with the stated summable area failure probabilities, even though the kernel bases use the whole sample.
Writing \(H=M_{T,T}+\epsilon_n I\), the ordinary corner after elimination in the enlarged system is exactly
\[
             M_{O,O}-M_{O,T}H^{-1}M_{T,O}.
\]
The correction uses only the allowed diagonals and edges touching the initial interval or \(T\), and can be set to zero where \(H\) is singular.
Both ranges lie in the prescribed site space tensored with the channels, by the off-site form of the two factors and Hermitian reflection.
The kernel bases enter only the additional rows and columns.
Thus the ordinary estimate applies before the \(k\)-index comparison, even if this ordinary corner is singular.
A strictly expanding noisy tuple has just one strict block.
For a noiseless strict scalar the ordinary corner is already bounded below on regular compacts.
Compression of the Schur inverse followed by the norm-one error preserves integrable logarithmic tails after \(h+k\).
The inclusions of the \(T\) axes on both sides are essential to this use of the ordinary compression.

### Removing the regularization

Let \(P_0\) denote the padded ordinary restriction of \(M_z\).
In \(N_z-M_z\) the upper right change acts only on \(K\), the lower left change lands in \(L\), and \(F\) does both.
The other difference \(M_z-P_0\) is supported on rows or columns of \(T\).
The prescribed minor hypothesis therefore holds even if the kernel spaces overlap the site spaces.
By (2), \(\pi_{X^\perp}N_z^{-1}|_{Y^\perp}=\pi_{X^\perp}G_z|_{Y^\perp}\).

The minor estimate uses \(a+b=\dim X+\dim Y=o(n)\) independently of the cutoff.
Its entropy and first \(a+b\) reference logarithms are \(o(n)\) by the binomial bound and the positive tails, respectively.
The fixed clip limit follows from weak convergence and Fubini, since the rank cost of padding is at most \(2p|T|\).
Beyond the cutoff, the normalized inverse regularization at height \(t\) is bounded by
\[
  \frac p2\log(1+t^2 e^{2A})
      +\frac1n\sum_{j>d_n}(\log^+s_j^\downarrow-A)^+
\]
for the compressed singular values.
Choose \(A\) large, then \(t\) small and fixed while taking the size limit.
The cost on the first \(d_n\) values is \(o(n)\) before normalization at this fixed \(t\).
The free limit as \(t\downarrow0\) is \(p\,l(M_z(s))=mU_\mu(z)+q\,l(Q(s))\) almost everywhere.

For each choice of spaces the exterior degrees are zero and the entries of \(N_z\) have degree at most one with nonzero determinant polynomial.
If \(b_n\) is the common disk-independent scalar for \(n^{-1}\log B(N_z)\), the scalar in (3) can be taken as
\[
        a_n=b_n+q\,l(Q(s))-n^{-1}\log|\det(Q+F)|.
\]
The centered exponential estimates apply to both \(n^{-1}(\log|\det N_z|+J_{d_n})\) and \(n^{-1}J_{d_n}\).
A scalar shift preserves such estimates.
Convergence in area measure to a finite function bounds the remaining centers on one disk, giving uniform integrability of every finite power on every disk.
This handles even neighborhoods of the excluded levels.
Under weak convergence the centered logarithmic kernel gives convergence of the potential differences modulo constants.
Conversely, vanishing local \(L^1\) oscillation of the normalized sum in (3) gives distributional convergence of the Laplacians, and the limiting probability has mass one.
This proves the equivalence with unit-disk centering and the sufficiency of one admissible choice.

### The common event

For each fixed coupling, realization and preparation, take the common event for the input estimates, finite block tests, deterministic perturbation and countable exhaustions.
On each such path the conclusion holds for every admissible pair of spaces and cutoff whose dimensions and index are sublinear along that path.
Compression decreases singular values, and the extra \(o(n)\) terms beyond the original cutoff contribute \(o(n)\) off the same area exceptions by the tail estimate.
The algebraic bounds are deterministic for each sequence.
The scalar may depend on the spaces and on the sample.

The proof works for a random cutoff on the paths where it is sublinear.
There is no uniform assertion at exceptional paths of arbitrarily many random choices.
For example, on a nonatomic model with measurable singletons let \(m=q=1,\ D=B=C=0,\ Q=1\) and take just the \(T\) axes on both sides.
Changing the cutoff to \(2n\) on a single path preserves almost-sure sublinearity, but on that path the normalized sum is \((1-|T|/n)\log^-|z|\).
When \(|T|=o(n)\) no scalar removes this variation.
Thus one must retain the pathwise qualification when using the simultaneous conclusion.

### The constant diagonal tuples

The fixed diagonal tuples are nonshrunk by the flag and invertible channel changes.
Only the free part of the nonshrinking theorem is needed.
Weak convergence and absence of free mass at zero imply that every sequence \(B_n\to\infty\) discards \(o(n)\) domain directions below \(1/B_n\), by comparison to each fixed small threshold.
Tightness gives the analogous conclusion for high input ranges.
Each site span costs at most a fixed channel multiplicity times the original dimension.

For a block unknown \(v\), the clipped inverse \(T_\alpha\) of \(L_\alpha\) gives the exact decomposition
\[
        v=T_\alpha L_\alpha v+(I-T_\alpha L_\alpha)v .
\]
The second term is in the discarded domain.
In the first term the components of the unknown source from \(JL\) and the ranges of the discarded parts of the inputs enter the initial site span before \(T_\alpha\) acts.
Passing from a previously solved block to the next unknown uses at most one clipped input and one clipped inverse per term, so the stated \(2p+2\) iterations suffice.
The number of site operators and the depth are fixed, yielding dimension \(o(n)\) independently of \(z\).
The remaining part has polynomial norm growth in \(B_n\) on each regular compact.
After enlarging \(X\), the sum divided by \(n\) tends to zero there by \(d_n\log B_n=o(n)\).
The separate exponential bound for the sum promotes this to every stated local power.

### Source scope

The fixed project inputs below supply the substantive results at the indicated interfaces.
The two augmented identities use only finite-dimensional calculations from the fixed-law arguments.
The exact-evaluation theorem serves as a comparison.
I found no missing substantive source for these uses.
This review does not re-audit the underlying literature, the complete proofs of the input Claims or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0621_v1.md#statement) | All-size comparison, pathwise choices, both cutoffs, coordinate loss, equivalence and constant case. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0621_v1.md#argument) | Whole argument including both inverse representations and the smaller border. |
| [Finding](#finding) | [Coordinates](../../claims/Yin_C_F0621_v1.md#coordinates) | Product formula, common maximizing lists and cost. |
| [Finding](#finding) | [Tails](../../claims/Yin_C_F0621_v1.md#tails) | Triangular lifting, deterministic perturbation and both index counts. |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_F0621_v1.md#comparison) | Regularization, powers, simultaneity and weak equivalence. |
| [Finding](#finding) | [Constant flag](../../claims/Yin_C_F0621_v1.md#constant) | Clipped inverses and level-independent site projection. |
| [Finding](#finding) | [Array model](../../tasks/Yin_T_F0013_v2.md#input-model) | Within-size independence, variances, Lindeberg and diagonal conditions. |
| [Finding](#finding) | [Rational question](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Moore–Penrose convention and normalized weak target for one realization. |
| [Finding](#finding) | [Exact evaluations](../../claims/Yin_C_F0592_v1.md#statement) | Comparison on invertible sizes only. |
| [Finding](#finding) | [Ordinary sites](../../claims/Yin_C_F0502_v1.md#ordinary) | Common coefficient-independent preparation. |
| [Finding](#finding) | [Ordinary tails](../../claims/Yin_C_F0502_v1.md#statement) | Zero and revealed corrections, cutoff and area exceptions. |
| [Finding](#finding) | [Free identity and flag](../../claims/Yin_C_F0418_v6.md#generic) | Generic strict blocks, determinant weights and finite free denominator log. |
| [Finding](#finding) | [Ranks](../../claims/Yin_C_F0477_v1.md#arrays) | Nullity of the affine denominator. |
| [Finding](#finding) | [Border](../../claims/Yin_C_F0599_v1.md#border) | Finite eliminations and polynomial identity. |
| [Finding](#finding) | [Kernels](../../claims/Yin_C_F0614_v1.md#argument) | Embedded null spaces of both unbordered systems. |
| [Finding](#finding) | [Input powers](../../claims/Yin_C_F0393_v1.md#paths) | Half-power estimate with diagonals removed. |
| [Finding](#finding) | [Approximation](../../claims/Yin_C_F0509_v1.md#ordinary) | Deterministic perturbation at the omitted sites. |
| [Finding](#finding) | [Clip removal](../../claims/Yin_C_F0509_v1.md#ordinary-limit) | Order of limits and tail inequality. |
| [Finding](#finding) | [Prescribed minors](../../claims/Yin_C_F0508_v1.md#statement) | Support, error and scalar for the padded reference. |
| [Finding](#finding) | [Algebraic estimates](../../claims/Yin_C_F0508_v1.md#algebraic) | Constant exterior data and separate centered bounds. |
| [Finding](#finding) | [Singular laws](../../claims/Yin_C_F0397_v1.md#weak) | Full pencil, inputs and constant diagonal blocks. |
| [Finding](#finding) | [Power transfer](../../claims/Yin_C_F0506_v1.md#limit) | Convergence in area measure and fixed exponential control. |
| [Finding](#finding) | [Centering](../../claims/Yin_C_F0510_v1.md#centering) | Centered kernel and recovery of probabilities by the Laplacian. |
| [Finding](#finding) | [Nonshrinking](../../claims/Yin_C_F0385_v17.md#statement) | Finiteness of the free log on the constant blocks. |

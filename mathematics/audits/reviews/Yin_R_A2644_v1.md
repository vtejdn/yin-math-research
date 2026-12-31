---
author: Yin
---

# Independent review of the word and spectral estimates for approximate transports

## Finding

At 2026-12-31T03:35 UTC, an isolated agent working for Yin checked the entire statement and argument of [C2662 v1](../../claims/Yin_C_A2662_v1.md#statement).
The reviewer had no part in developing the proof and received its mathematical text, the original [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the relevant [C412 v1 argument](../../claims/Yin_C_A0412_v1.md#the-fourier-support-of-a-central-projection), without prior findings or development discussion.
The proof establishes (2)–(5) and the stated consequences under (1).

**Normalization and separation.**
The range projections are orthogonal, so \(0<b=d\tau(p)\le1\).
Multiplication by the inverse group element on the left and the adjoint corner unitary on the right gives the inverse estimate because \(v_ap=v_a\).
Telescoping on one position costs \(l\epsilon\), even for unreduced words.
At a differing position the difference of the ideal outputs has squared modulus \(2p\), so distinct permutations separate group elements whenever the combined error is less than \(\sqrt2\).
In (6) the \(a\)-th trace error is at most \(\tau(p)(2|h|+l)\epsilon\), and conjugating the internal word preserves its corner trace.
The distinct \(k_h^*\) are orthonormal in the group trace.
For a fixed permutation the squared norm in Bessel's inequality is \(b\), while varying the permutation costs at most \(d\sum_{a,c}\|e_{ac}\|_2^2=d^2b\).

**Conjugacy and word bounds.**
The trace difference before weighting is the moved fraction times \(|u|\).
The bound by \(b\) after weighting covers all excluded parameter ranges since \(b\le1\).
For \(d\le R\) the finite conjugacy subgroup of \(H\) is abelian by the first paragraph of the cited C412 argument alone.
Indeed, for two of its elements the subgroup \(J\) they generate has center of finite index \(r\).
The determinant of left multiplication over the commutative center group ring kills every commutator \(c\), while \(c^r\) is central, so \(c^{r^2}=1\).
Torsion-freeness suffices here without any denominator assumption.
Finite conjugacy of \(k\) would therefore force it to commute with every conjugate of \([k,z]\).
The chosen swap fails to commute with \(\sigma\), and a support of size at most four can include a moved point and omit its image after at most four exchanges since \(d\ge5\).
Such a support cannot be invariant under \(\sigma\).
The adjacent swaps for a transposition run out and back, so the two end powers together cost at most \(d\) and the intervening changes and swaps cost at most \(4d\).
The resulting length \(6l+100d\) gives error below one, contradicting the forced commutation.

On the geodesic, a fixed fraction at least \(1/2\) gives (8) directly by (6) and the fixed-permutation bound in (7).
Otherwise the spacing \(22d\) separates the balls of radius \(10d\).
Each greedy choice excludes at most three moved edges, and products of two disjoint swaps on the selected sources are recovered from the conjugated map there because the images stay fixed.
For \(d\ge48\), three pairings per four chosen sources give at least a constant times \(d^4\) choices.
The center alone gives the same order with a smaller absolute constant for \(5\le d<48\).
Two conjugate words together cost at most \(4(R+10d)+2l\) letters, within the separation bound.
The resulting \(N\ge cRd^3\) distinct elements give a Bessel term \(d\sqrt{b/N}\le C\sqrt{b/R}\).

For \(d>R\) the exceptional set has at most \(2l\) points, giving the \(2bl/d\) bound when the cycle power is trivial.
In the other case at least \(\lfloor R/2\rfloor-4l\) swaps survive.
Each pair differs from its translate since \(d>R\ge64\), and the union is the support of the product of the two swaps even when they share one point.
Each support allows at most four starting points, giving order \(R\) distinguishable conjugates of length at most \(2(R+1)+l\).
The overlap with \(\sigma\) is at least \(1-4/d\), as needed for (8).
Rounding \(b^{-1/3}\epsilon^{-2/3}\) up costs at most a factor two, giving both powers of \(b\) in (2).
For a fixed rectangular matrix the input Gram moments are finite linear combinations of word traces with the column trace summed.
Polynomial approximation of \(x\mapsto f(\sqrt{x})\) on their common compact spectral interval proves the asserted uniform weak comparison.

**Scalar and spectral conclusions.**
The three-cycle separates the commutator from the identity, so its cube has Haar law by torsion-freeness.
The trace of the chordal cut is at most \(b/2\) by convexity of \(\arcsin\) on \([0,1]\).
Outside that cut the squared distance is at least \(b^2\), and the trace of the compression of the complement to \(q\) is at least \(b/2\).
Summing the squared errors with weight \(\tau(p)\) per position gives an upper bound of \(144b\epsilon^2\), hence (3).

For \(k=1\) either the separation test forces identical laws or \(l\epsilon\ge1\) makes (4) trivial.
For \(k\ne1\), compressing the spectral projections by \(q\) gives a positive measure bounded by Haar measure, even without commutation.
The \(j\)-th Fourier error for \(V_w\) is at most \(bjl\epsilon\) by (6), and (2) for length \(jl\) gives (9) for \(U_w\).
In (10) the kernel tail is bounded by integrating \(C/((M_0+1)\theta^2)\) outside the stated interval.
Equal mass and complements allow a positive discrepancy arbitrarily close to \(D\).
With kernel probability at least \(3/4\), enlargement and Haar domination preserve that lower bound up to \(O(1/M_0)\), and every other shift gives a signed difference at least \(-D\).
This proves the lower bound on the mean even for singleton cuts.
The finite Fourier expansion cancels the constant term and costs at most \(C/j\) per frequency.
Summing (9) thus costs \(O(\epsilon^{1/3}\log(eM_0)+M_0l\epsilon^{2/3})\), yielding (4) with the stated cutoff.

A nonzero maximal minor of the threshold pencil has at most \(4mn\) zeros after clearing Laurent powers.
Off these zeros the rank is constant, so the nonzero eigenvalues cannot change sign on any component.
The singleton values and complementary components cost at most \(1+8mn\) pieces, each with count at most the unnormalized input dimension \(n\).
This also covers \(m=0\), and an identically zero pencil gives a constant count.
Subtraction of the zero count and integration over the finite interval prove the punctured and truncated bounds, with exponential decay dominating the stated polynomial growth.
Fixed moments alone cannot control moving cuts, as point masses at \(e^{-T}\) and \(2e^{-T}\) illustrate.
The result gives no such general cut estimate for several noncommuting words and settles neither lower-bound question of A0006 v2.

**Source scope.**
The finite conjugacy argument was checked directly at the cited locator.
Equation (10) has the form of the Erdős–Turán discrepancy inequality applied to the probability measure \(\mu+\mathrm{Haar}-\nu\).
The local argument proves the needed version in full.
Bibliographic attribution for this inequality remains to be verified against a precise source outside the supplied review inputs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2662 v1 statement](../../claims/Yin_C_A2662_v1.md#statement) | All hypotheses, quantifiers, normalizations, estimates and consequences. |
| [Finding](#finding) | [C2662 v1 argument](../../claims/Yin_C_A2662_v1.md#argument) | Whole proof, including both size regimes, separation, the scalar case and all spectral cuts. |
| [Finding](#finding) | [C412 v1 finite conjugacy argument](../../claims/Yin_C_A0412_v1.md#the-fourier-support-of-a-central-projection) | The finite-index center and determinant calculation for the torsion-free subgroup used here. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Comparison of scope and omitted-zero normalization only. |

---
author: Yin
---

# Joint spread with a prescribed output space and additional coordinates

## Finding

At 2026-12-15T16:03 UTC an isolated Codex reviewer for Yin checked the complete [F0411 v1 candidate](../../claims/Yin_C_F0411_v1.md#decision-extra-candidate).
I took no part in developing the proof and formed my initial findings from the candidate, the Task and its mathematical inputs without prior findings, development discussion or proposer defenses.
I then compared the applicable earlier reviews of the [array limit](Yin_R_F0401_v1.md#finding), [scalar rows](Yin_R_F0402_v1.md#finding), [several colors](Yin_R_F0403_v1.md#finding), [amplification](Yin_R_F0408_v1.md#finding) and [restoration interface](Yin_R_F0414_v1.md#finding).
The proof establishes (3) for both operators under the stated hypotheses, including the output change.
It supplies item 2 of F0410 when applied at each fixed restriction satisfying these hypotheses.
The compression assumption (2), the other restoration hypotheses and completion of [F0012](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) remain outside this conclusion.

### The exterior and the recurrence

With the tuple and \(\mathcal L\) fixed independently of the edges, each fixed scalar test has at least \(\theta n/(20g)\) coefficients above \(1/(3\sqrt g)\) in one color for large \(n\), allowing for the approximation.
The concentration bound is uniform in the center after fixing the other colors.
The tested rows use disjoint unordered edges and the same translate on both copies.
Varying the translate adds \(2\dim\mathcal L\) real parameters to the hyperplane count, even if its coefficients are unbounded.
Contracting the input and translate together preserves indicators at closed thresholds while moving off the hyperplanes.
For small fixed \(\theta\) the log count including supports is below \(n/32\) by a fixed linear margin.
The clipped leakage spoils at most \(n/8\) of more than \(n/3\) large exterior rows, yielding a lower bound \(c'm\) with \(c'\) independent of \(\theta\).

At the first crossing the final exterior lies in each witness exterior.
Using the same Gaussian column for the translate and all colors of each witness gives expected exterior energy at most \(5c_1m\), with the combined translate still in \(\mathcal L\).
Among \(\lceil m/4\rceil\) designated sites the expected success fraction exceeds \(0.46\), whereas fewer than \(m/10\) successes give a fraction below \(0.4\).
Thus the probability of reaching \(m/10\) successes exceeds \(0.06\), without any independence between site norms.
Taking \(5c_1<0.06c'\) rules out the crossing for every starting set at once.
Continuity in the matrices and basis coefficients at each finite width permits the countable tests for a measurable choice.

Both joint kernels are trivial by irreducibility and the nonzero hypothesis, with uniform lower bounds by compactness.
Off \(T\), the supported terms in the inputs disappear, and the output in (4) subtracts only \(x+Dx+e\) from the ordinary residual.
The top \(b\) sites and the optional site therefore give \(bu_b^2\le C f(b)\).
The tail after deleting the largest \(m\) is bounded by the tail after any permitted deletion.
The product of \(1+C/b\) is at most \(\exp(C(1+\log m))\), and testing the optional site alone controls its missing square.
This proves (5) for a single vector with its own choices in (1).

### The rectangular estimate

In dimension \(p=qd\) the normalized covariance has trace one and mass \(1/d\) under evaluation at each unit vector.
At a gap with the next eigenvalue at most \(1/(4pd)\), the covariance is bounded above by the leading projection plus \(I_p/(4pd)\).
Since evaluation at a unit vector is a coisometry onto \(\mathbb C^q\), the trace contributed by the projection is at least \(1/d-q/(4pd)\).
An invariant proper plane for left multiplication would have a common annihilated vector by the matrix-unit argument of F0404.
This proves the uniform expansion margin on the eligible planes and their net centers, also for adjoints.
For \(p=1\) the normalization suffices directly.

For fixed \(F,J\) with \(F\subset I=J^c\), the columns of \((X_j)_{I,F}\) use only the old square.
The new projection thus kills the two arbitrary terms in (6) without using any cross edge or imposing a bound on the coefficients of those terms.
For tier dimension \(s\) and row tolerance \(\tau_0\) the removed rank is at most
\[
 s|I|+p((2+g)\delta+4\tau_0)n+p\dim\mathcal L+n/100.
\]
The last term uses the high singular counts for the zero-diagonal colors, which satisfy diagonal truncation automatically.
Taking small fractions leaves at least \(|I|/2\) of the expanded directions.
The projection still kills the full old image of the net plane and all high left spaces, so the drift trace is at most \(9g\) times the noise trace.
The projected old operator remains bounded.

For fixed cross centers the independent scaled rows have covariance given by amplified left multiplication.
Adding the quarter-turn conjugate of the projected real covariance gives the realified complex covariance, leaving linearly many real eigenvalues above half the complex threshold even for singular row laws.
The Gaussian lower-tail exponent is independent of the fixed cap.
On the good rows the summand bound \(CK|(X_j)_{il}|\) gives scalar Lindeberg convergence in each direction of positive limiting variance after normalization, and zero limiting variance needs only the second moment.
Independent couplings at fixed accuracy and the union over fixed erasures avoid conditioning on the chosen erasures.
There is no entropy cost for \(\mathcal L\) in this test.
After the small site and erasure fractions are fixed, the group and net log cost \(O(n\log H/H)+O_H(1)\) for \(H\) groups fits the Gaussian exponent.
The tier thresholds and residual tolerance can therefore be fixed before \(K\), with only the onset of the comparison depending on that cap.

### Sources, whitening and probabilities

For each fixed set of other sources, \(T_\gamma(S\cup K)\) is common to all remaining choices of \(i\).
Each failed projection costs at least \(1/4\) in diagonal trace, and the additional coordinates contribute only \(o(n)\) to rank.
Including membership in \(T\) and both adjoints costs \(O_{r,q}(\gamma n^r)+o(n^r)\) lists for \(r>0\).
The empty list requires no exclusions.

If (8) fails, (5) applies since \(|F|\le\lfloor\gamma n\rfloor\).
The complementary projection retains at least \(\sqrt{3}/2\) of the source block before the off-source error.
All additional residual coordinates were already controlled.
The resulting full residual has exponent \(a(1/3-1/100)\) up to polynomial factors, also directly for the empty list.
Since \(|F\setminus T_\theta|\le m\), (5) now applies without a source.
Keeping all additional coordinates in the compression leaves norm \(1-o(1)\) and compressed residual exponent \(a(1/3-2/100)>a/4\), contradicting (2) on the good compression event.
For an empty compression the norm conclusion itself is impossible.

Every competing Gram matrix is therefore positive with smallest eigenvalue at least \(e^{-2an/3}\).
After whitening, the ordinary exterior mass is \(d\) in squared Hilbert–Schmidt norm, and each column error is at most \(e^{-cn+an/3}\).
Testing \(F\setminus T_\theta\) at \(b=|H|\) bounds the smallest squared block norm on \(H\) by \(Cd/b\).
The swapped determinant ratio is at least one and its logarithm is at most the difference of squared block norms, giving the cap simultaneously off \(F\).
Even for column-dependent choices \(D^{(t)}\) in (1), the squared diagonal error is at most \(K^2 n^{-1}\sum_i\max_{t\le d}\|D_i^{(t)}\|^2=o(1)\) since \(d\) is fixed.
Equation (7) now forces at least \(\kappa n/(2K^2)\) sites above \(\sqrt{\kappa/(2n)}\) in each unit direction.
Testing against \(CR^{1/2}\) loses at most the factor \(e^{an/3}\), which leaves (3).

Choose \(\gamma\) for the list tolerance, then \(\theta<\gamma/10\) with \((5/2)\theta<\delta\) and compression failure limsup below \(\epsilon\) at \(v=a/4\).
This fixes the cap and a positive \(\beta\) before taking \(n\) large.
The adjoint compression has the same singular values.
All other failures have vanishing probability on \(\mathcal E_n\), with no conditioning on this event or on \(S\).
The input estimates are uniform under the stated conditional array assumptions.
For a fixed restriction of size \(n-u\), using the same \(a\) only relaxes the residual hypothesis and strengthens the output threshold, and a fixed reduction of \(\beta\) absorbs the size difference.

For the transformed adjoint put \(G=(Z^*AA^*Z)^{1/2}\) and \(W=A^*ZG^{-1}\).
The residual for \(W\) is multiplied by at most \(\|G^{-1}\|\), and the test on \(Z_i\) becomes the test on \(W_i\) against \(A_0^{-1}CG\) for ordinary channel matrix \(A_0\).
Its norm is bounded below uniformly for unit \(C\).
On the right, \(A^{-1}\) preserves source erasure.
Taking half the exponent absorbs all these constants without independence of \(A\).

### Source scope

I found no unresolved source use.
I used the recorded inspections of the scalar concentration and row comparisons in BCH24, the scalar triangular-array theorem in Chi21 and Burnside's theorem over \(\mathbb C\) in CKMYZ26 at the interfaces below, without a fresh audit of the original publications.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0411_v1.md#statement) | Full hypotheses, event and list quantifiers, common compression and both operators. |
| [Finding](#finding) | [Exterior](../../claims/Yin_C_F0411_v1.md#exterior) | Complete translated comparison, leakage, simultaneous starting sets and measurable selection. |
| [Finding](#finding) | [Recurrence](../../claims/Yin_C_F0411_v1.md#recurrence) | Single-vector estimate with and without the extra site. |
| [Finding](#finding) | [Rectangular estimate](../../claims/Yin_C_F0411_v1.md#flat) | Added output projection, rank, conditioning and cap-independent thresholds. |
| [Finding](#finding) | [Spread](../../claims/Yin_C_F0411_v1.md#spread) | All erasures, source projections, whitening, functional counts, adjoints and probability order. |
| [Finding](#finding) | [Transformation](../../claims/Yin_C_F0411_v1.md#transform) | Bounded output changes and the adjoint polar frame. |
| [Finding](#finding) | [Array law](../../tasks/Yin_T_F0013_v2.md#input-model) | Normalization, independence, reflection and averaged off-diagonal tails. |
| [Finding](#finding) | [Single-color limit](../../claims/Yin_C_F0397_v1.md#weak) | High singular counts of the zero-diagonal inputs. |
| [Finding](#finding) | [Rows](../../claims/Yin_C_F0398_v1.md#proof) | Uniform centers in (6) for individual colors. |
| [Finding](#finding) | [Copied rows](../../claims/Yin_C_F0398_v1.md#spread) | Triangular clipping, swaps, threshold margins and hyperplane count. |
| [Finding](#finding) | [Common estimates](../../claims/Yin_C_F0399_v1.md#proof) | Several colors, Gaussian combinations, clipped images and old singular spaces. |
| [Finding](#finding) | [Projection](../../claims/Yin_C_F0399_v1.md#flat) | Tiers, groups, nets and drift estimate. |
| [Finding](#finding) | [Cross comparison](../../claims/Yin_C_F0399_v1.md#cross) | Real covariances, row coupling, erasures and entropy. |
| [Finding](#finding) | [Amplification](../../claims/Yin_C_F0404_v1.md#flat) | Eligible planes, expansion and row erasure for repeated copies. |
| [Finding](#finding) | [Forcing](../../claims/Yin_C_F0404_v1.md#forcing) | Generic lists and two applications of the recurrence. |
| [Finding](#finding) | [Gram minimum](../../claims/Yin_C_F0404_v1.md#choice) | Determinant ratios, cap and recovery of tests. |
| [Finding](#finding) | [Restoration](../../claims/Yin_C_F0410_v1.md#statement) | Match to item 2 at each fixed restriction only. |
| [Finding](#finding) | [BCH24](../literature/BCH24/Yin_U001.md#bch24-u001) | ArXiv v2, (4.8) and Lemma 4.1 at the independent-row interfaces. |
| [Finding](#finding) | [Chi21](../literature/Chi21/Yin_U001.md#lindeberg-array) | ArXiv v1, Theorem 3 on real scalar projections. |
| [Finding](#finding) | [CKMYZ26](../literature/CKMYZ26/Yin_U001.md#v2-support-spectrum-interfaces) | ArXiv v2, Lemma 5.3 for irreducible complex tuples. |

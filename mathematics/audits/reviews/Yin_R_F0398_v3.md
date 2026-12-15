---
author: Yin
---

# Exact and regularized Brown limits with affiliated denominators

## Finding

At 2026-12-15T12:44 UTC I independently checked the entire [fixed-law claim](../../claims/Yin_C_F0394_v3.md#statement) for Yin.
I am a separate Codex reviewer who took no part in developing the proof.
I formed initial findings from the candidate, its mathematical inputs and the applicable Task and rules without prior review conclusions, development discussions or author defenses.
I then checked the final text, including the explicit integer restriction on the regularization indices, the exterior-power calculation and the added triangular example with compact Brown target.
The argument establishes all the stated conclusions for the specified realizations.
This is an intermediate result for [F0012, Axes B and C](../../tasks/Yin_T_F0012_v4.md#axis-b-operators).
The review covers neither the general triangular-array problem nor Task completion.

### Exact dimensions and planar convergence

Injectivity precludes a shrunk subspace by trace dimension, so the affine determinant theorem gives finite free log.
The affiliated Schur identity applies in the logarithmic algebra with normalized corner weights \(m/(m+h)\) and \(h/(m+h)\).
Both shears have determinant one by sign conjugacy to their inverses and multiplicativity.
The finite denominator term makes subtraction legitimate, and the Brown representation makes the numerator log finite for almost every level.

The obstruction forces singularity on every odd size by skew symmetry on an odd-dimensional block.
For a bounded free inverse the auxiliary Gaussian sign choices preserve this obstruction, contradicting the strict bound below one for \(\limsup_N\|I-cQ_N^*Q_N\|\) at small \(c>0\) from the amplified norm comparison.
If all sizes are eligible for \(Q\), an allowed invertible odd sample exists by eventual invertibility.
Its numerator determinant has degree \(mN\) in \(w\) with leading coefficient \((-1)^{mN}\det Q_N\), so any odd obstruction for that pencil is confined to a finite root set.
Otherwise the even sizes already suffice.
The fixed-level determinant limits therefore combine on the required dimensions.
The potentials are jointly measurable, so Fubini yields almost-everywhere planar convergence on one event under each coupling.
Arbitrary finite values assigned at singular sizes affect only finitely many selected terms on that event.

Uniform local bounds for the centered kernel and convergence in measure on the unit disk exclude an unbounded sequence of first positive log moments.
Using a larger exponent then yields every finite local norm limit, and the distributional Laplacian and unit target mass give weak convergence.
Bounded convergence gives the mean weak limit.
For the larger test class, inverse positive logs are the negative logs of the denominator singular values.
The pathwise input bounds and singular-value inequalities for rectangular sums and products give bounded normalized integer moments of the positive logs of the output singular values.
Exterior powers compare leading products even for singular matrices.
Maximizing the corresponding partial sums after subtracting a threshold \(u\ge0\), including the empty sum, compares sums of \((\log^+ x-u)_+\).
The case \(u=0\) gives the first moment and integration with weight \(p(p-1)u^{p-2}\) gives the \(p\)-th moment for \(p>1\).
Higher integer powers ensure uniform integrability for every stated growth order on the same weak-convergence event.

### Regularization and the choice of scale

Eliminating the lower component of the enlarged system gives \((Q^*Q+tI)X=Q^*B\).
The coefficient is boundedly invertible for \(t>0\), and the unique affiliated solution at zero is \(Q^{-1}B\).
For almost every fixed \(w\), the zero-parameter numerator and denominator each admit a finite invertible substitution.
Each witness persists on a small closed interval, which excludes shrinkage there and hence excludes a free kernel by the affine theorem.
Only the free part of the compact semialgebraic estimate is needed, so the finite-sample third-moment condition never enters.
Its \(O(\delta^\beta)\) clipping error and continuity at fixed cutoff give both log limits.
The interval may depend on \(w\).

On the eventual exact even sizes the sorted regularized inverse singular values are dominated by the sorted inverse singular values since \(s/(s^2+t)\le 1/s\) before rearrangement.
All normalized positive log powers are therefore bounded on this tail uniformly in \(t>0\).
For any sequence tending to zero, countable intersection of the fixed-parameter R1 events permits passing those bounds to the free targets by lower semicontinuity on one path.
The resulting truncation argument proves the asserted deterministic free limit along every such sequence.

At fixed integer \(j\) the maximum of the finite list of measurable errors converges almost surely under independent sizes, giving summable marginal probabilities above \(1/j\).
R1 separately controls the required expectations, including every listed power of the disk norms.
The sum over pairs \((j,N)\) with \(N\ge N_j\) of the failure probabilities is at most \(\sum_j2^{-j}\).
Hence only finitely many pairs fail under any coupling, simultaneously for all admissible integer schedules.
For each deterministic schedule, comparison to larger integer disks, exponents and moments gives the claimed mean norm limits, including powers below one.
Bounded tests converge in mean absolute error by bounded convergence, and the higher expected log moments control the cutoff errors of every stated unbounded test.
The argument makes no assertion about a continuum of finite-sample scales or a law-independent rate.

### Counterexamples and scope

The real upper law is centered of variance one, and the signed diagonal mixture is centered, absolutely continuous and square integrable since \(\mathbb E K<\infty\).
Conditional on the uppers the full diagonal monomial excludes an identically zero determinant polynomial.
The positive-probability event fixing the first sign and \(K=N\) and annihilating the uppers leaves \(V\) independent with all positive moments infinite.
The single reciprocal contributes at least \(V^p/N\) to each empirical positive log power and at least \(V/N\) to the scalar part of the potential.
The centered kernel is uniformly bounded in the disk norm, so no positive moment of the norm error is finite.
The corresponding free log powers are finite by local integrability of \((\log^-|x|)^p\) near zero.

For \(x^{-k}\), the positive semicircle density near zero gives divergence at \(kr=1\) as well as above it.
The triangular example independently rules out uniform almost-sure power tests even with compact Brown target.
The direct sum of word chains and \(x-a\) has the claimed denominator type and is eventually exact for the real upper law.
At nonreal levels the free triangular shear has determinant one in the logarithmic class, giving the potential of \(s^k\) almost everywhere.
At finite exact sizes doubling the eigenvalues cancels the doubled normalization.
For \(b=kr>1\) the interval \(2<\alpha<3/(1/2+1/b)\) is nonempty.
For \(C>2\) the entry spikes of the fixed-law example have nonsummable probabilities and recur under independent sizes, forcing the statistic to be at least \(C^b>2^b\) infinitely often.
Finally the scalar imaginary-axis example has the odd obstruction, while the reciprocal test with inverse value zero at the origin has discontinuity set of semicircle measure zero.
This establishes only the stated selfadjoint Moore--Penrose example.

### Source scope

I checked applicability of the bound project inputs, including the [affiliated logarithm rules](../literature/HS07/Yin_U001.md#affiliated-logarithms), the Brown representation and Gaussian comparison identified in the earlier Schur and parity arguments, and the [matrix-substitution equivalence](../literature/GGOW20/Yin_U001.md#ggow20-u001).
I used the established statements at those interfaces without re-auditing their original proofs or the full proofs of the earlier Wigner theorems.
For attribution I checked that [Bhatia, Jain and Lim, arXiv:1807.00978v2, p. 15, (40)–(41)](https://arxiv.org/pdf/1807.00978v2#page=15) state Weyl's product inequality for arbitrary square matrices.
The local triangularization and singular-value decomposition of exterior powers supply the proof here.
I found no unresolved mathematical or source dependency in the inspected argument.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Exact dimensions and tests](../../claims/Yin_C_F0394_v3.md#statement) | All hypotheses, parity, eventual exactness, simultaneous almost-sure limits and weak mean limit. |
| [Finding](#finding) | [Regularized limits](../../claims/Yin_C_F0394_v3.md#regularized) | Free limit, common event over integer schedules and expectation conclusions. |
| [Finding](#finding) | [Limitations](../../claims/Yin_C_F0394_v3.md#limits) | Exact expectation failures and exclusion of uniform power exponents across unrestricted degrees. |
| [Finding](#finding) | [Exact argument](../../claims/Yin_C_F0394_v3.md#proof) | Entire Schur, parity, planar and test-function argument. |
| [Finding](#finding) | [Regularization argument](../../claims/Yin_C_F0394_v3.md#tikhonov) | Full enlarged-pencil, free continuity, moment transfer and deterministic scale argument. |
| [Finding](#finding) | [Examples](../../claims/Yin_C_F0394_v3.md#examples) | Both rare-event constructions, inverse powers, triangular compact-target example and scalar pseudoinverse. |
| [Finding](#finding) | [Determinant theorem](../../claims/Yin_C_F0385_v17.md#statement) | Fullness, obstruction test and almost-sure logarithms on eligible dimensions. |
| [Finding](#finding) | [Affiliated identity](../../claims/Yin_C_F0394_v1.md#proof) | Logarithmic algebra, normalized Schur determinants and Brown representation. |
| [Finding](#finding) | [Parity](../../claims/Yin_C_F0394_v1.md#parity) | Gaussian sign test and odd witness for level compatibility. |
| [Finding](#finding) | [Word chains](../../claims/Yin_C_F0394_v1.md#planar) | Direct sums realizing the polynomial diagonal. |
| [Finding](#finding) | [Centered kernel](../../claims/Yin_C_F0393_v1.md#kernel) | Uniform local norm estimates and decomposition of potentials. |
| [Finding](#finding) | [Exterior powers](../../claims/Yin_C_F0393_v1.md#proof) | Ordered products and comparison above a threshold. |
| [Finding](#finding) | [Input tails](../../claims/Yin_C_F0393_v1.md#paths) | Pathwise first-power control for fixed-law affine inputs. |
| [Finding](#finding) | [Logarithmic powers](../../claims/Yin_C_F0187_v32.md#statement) | General full affine denominator on its eligible sizes. |
| [Finding](#finding) | [Sums and products](../../claims/Yin_C_F0187_v32.md#triangular) | Transfer of positive log powers through the rectangular factors. |
| [Finding](#finding) | [Universal denominators](../../claims/Yin_C_F0394_v2.md#universal) | Fixed positive parameter limits under arbitrary couplings, including expectations. |
| [Finding](#finding) | [Finite substitutions](../../claims/Yin_C_F0385_v12.md#blowup) | Existence of an invertible substitution for a full affine pencil. |
| [Finding](#finding) | [Free uniform estimate](../../claims/Yin_C_F0195_v2.md#argument) | Semialgebraic drift segments and uniform clipping of free logarithms only. |
| [Finding](#finding) | [Full-limit criterion](../../claims/Yin_C_F0190_v1.md#statement) | Fixed-tolerance summability from independent sizes. |
| [Finding](#finding) | [Weak semicircle limit](../../claims/Yin_C_F0186_v4.md#row-concentration) | Identity polynomial with imaginary upper law and zero diagonal. |
| [Finding](#finding) | [Fixed-law sharpness](../../claims/Yin_C_F0393_v1.md#sharp) | Independent-size spikes for \(kr>1\) in both triangular examples. |

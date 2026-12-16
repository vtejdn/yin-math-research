---
author: Yin
---

# Independent review of the arithmetic cost of lifting monomial matrices

## Finding

At 2026-12-16T13:57 UTC I found the entire [C791 v1 proposal](../../claims/Yin_C_A0791_v1.md#decision-initial) at Git blob `46fc423b83e8b7413df35e86b7ac06d9e40937e5` proved.
I worked for Yin as an isolated reviewer with no role in developing the argument.
I received the fixed target and review instructions without development dialogue, defenses or prior conclusions.
I formed my first findings from the proof, the Task contract and the mathematical inputs before inspecting assessments and prior review findings.

The lower bound applies to the given matrix as an input-output map, even if only the indicated block is required.
The argument gives no bound for solving a system with that map as a Schur complement.
It leaves the separate coefficient question of C774 and the completion criteria of A0006 v2 unresolved.

### The lattice and the two supports

The basis of the graph has Gram matrix \(I+M^{\mathsf T}M\), so the logarithm of the covolume is \(H(M)\).
Integrating the translated count over a fundamental cell gives the volume of the cube, since the cells tile the real graph up to null boundaries.
The mean is positive, so the chosen translate contains a point to subtract.
All resulting differences have length at most the cube diameter \(D\).
Their projections to the \(d\) chosen input coordinates are distinct since the graph projection preserves independence and these coordinates separate \(W\).
There are at most \((2\lfloor D\rfloor+1)^d\le(3D)^d\) possibilities, including the case \(d=0\).
Taking logarithms gives (4) with \(d\log 3\) in place of \(N\log 3\), which suffices.
For \(N=1\) the disjointness hypothesis is impossible.

An invertible reduction forces rational invertibility, so the chosen output basis exists.
Each proportional output gives an integer relation vanishing on \(W\).
The matrix of these relations has rank at most \(r\) over every residue field by vanishing of minors.
At a mismatch, clearing denominators in lowest terms ensures that at least one of the two entries survives even when the denominator vanishes.
The chosen proportional outputs are independent, hence their assigned input columns are distinct.
Together with the monomial support this puts at most two nonzero entries in each column of the relation matrix modulo the prime.
A basis chosen from the columns must meet every nonzero row, giving at most \(2r\) mismatches.
Disjointness forces each proportional output to mismatch at one or both selected primes, giving \(t\ge N-5r\).

### The rank of the squares

In the integral short basis, reduction commutes with forming the tensor columns.
Every output column is a scalar multiple of an input column at each prime dividing \(Q\), even if the chosen short vectors become dependent there.
The change to the input forms as a dual basis takes place only over \(\mathbb Q\).
The \(d\) diagonal tensors are independent and vanish in the projection to the two different parts.
The random partition separates at least \(t/2\) outputs for some choice, since two fixed support positions of each such output separate with probability \(1/2\).
The pairs of projected vectors remain independent as pairs, so one side has rank at least \(t/4\).
Dual functionals on that side separate the corresponding tensor products because all opposite factors are nonzero.
This proves the additive lower bound \(d+t/4\) for the original rank.

For \(r\le N/20\) this rank is at least \(91N/80>9N/8\).
In a nonzero minor of size \(a=\lceil9N/8\rceil\), column subtraction using lifts of modular coefficients produces at least \(a-N\) columns divisible by \(p\), preserving the determinant.
This works separately at each prime, so squarefreeness gives the divisor \(Q^{a-N}\).
Since \(a-N\ge a/9\) and every column norm is at most \(\sqrt a\,D^2\), taking \(a\)-th roots yields \(Q^{1/90}\le\sqrt a\).
This contradicts \(Q>(2N)^{45}\) as \(a\le 2N\).
Thus \(r>N/20\), and (4) gives (1).
The difference between \(H(M)\) and the sum of positive singular logarithms is at most \(N\log(2)/2\), negligible on the asserted scale.

### The row cost

After discarding the unused inputs, every free coordinate is zero or a signed translate of a retained coordinate.
Substitution and collection cannot increase the sum of absolute coefficients.
The row norm is bounded by this sum by the triangle inequality for the coordinate projections followed by unitary translations.
For \(A=I+U^*U\), the identity \(A^{-1/2}U^*UA^{-1/2}=I-A^{-1}\) gives the required contraction.
The two factors \(A^{1/2}\) and the middle factor \(I+z^*z\) are bounded and invertible.
Multiplying the normalized trace identity by \(N\) gives the increment in the summed trace.
In the enlarged matrix algebra the polar partial isometry of the off-diagonal row \(z\) identifies \(E=\operatorname{supp}(z^*z)\) with a subprojection of the single output coordinate.
Thus \(\operatorname{Tr} E\le 1\), and \(\log(I+z^*z)\le\log(1+b^2)E\) by the spectral bound on the input support, also for \(z=0\).

Appending the selected rows works even with repetitions and costs at most \(N\log(2)/2\) in height, equal to the initial height.
The final Gram matrix dominates \(Y^*Y\) because all omitted rows contribute positive squares.
The positive sandwich in the monotonicity argument has spectrum in \([1,\infty)\), so the same trace identity proves (2).

### The grid and logarithm

Every grid point \(z\) is active at every chosen prime since \(s<p\).
For the physical sheet \(\sigma\), C786 (5) determines the interpolation sheet as \(X_{p,z}^{-1}\sigma\).
Its grid vector is exactly (6).
The length-two relation excluded in C786 makes the \(X_{p,z}\) distinct as \(p\) varies at fixed \(z\).
Left multiplication on \(\Gamma\) is free, giving disjoint permutation supports, simultaneously on the direct sum of the copies.
The retained dimension is \(N=Ts^3 S=n'/R\) with \(R\) fixed.
C787 (5) and \(\log Q\sim P\) give \(\log(2N)=o(\log Q)\), hence the size hypothesis of (1) eventually.

The last row block and first column block in C787 give \(T_aL\).
Within each copy, fixing \(u\) gives one right multiplier \(\lambda_{j,u}\) per selected column by C786 (3).
Multiplication on that side cancels the inverse edge label without commuting it past \(T_a\).
It preserves height by unitary conjugation of the Gram matrix.
All these steps survive arbitrary integer representatives of the grid vectors.

The free letter \(a\) keeps infinite order in the HNN extensions and in every overgroup.
Its nonzero powers have trace zero, determining Haar measure by density of trigonometric polynomials.
The unitary \(t_a\) on the right preserves the singular distribution.
The logarithm of \(\lvert1-e^{i\theta}\rvert\) is integrable by comparison with \(\log|\theta|\) near zero.
The factorization in C791 gives mean zero since both doubling and translation by \(\pi\) preserve circle measure.
Scalar singular value decomposition therefore reduces the height comparison to integrating the tangent inequality for each singular value, giving \(H(Y)\ge H(M)\).
Equations (1) and (2) now give \(\sum_i\log(1+b_i^2)\ge(1/200-o(1))N\log Q\), and each binary addition contributes at most \(\log 5\).

In C787 the two terms of the last Schur complement are \(Q^{-1}(1-j^{-1})(1-j)\) for \(j=a,b\).
The pivot contributes \(2m'\log Q\), and the sum of the two unscaled terms has spectrum in \([4-2\sqrt3,4+2\sqrt3]\).
Thus \(-\mathcal P(B_P)=(n'-2m')\log Q+O(n')\), with \(n'-2m'>3n'/5\).
This establishes the comparison in (3) for the original \(B_P\).
Only the cost estimate is asserted for changed lifts.

### Sources and scope

I compared the uses above in C786 and C787 at blobs `f75d89589160ddc3e23350db8790eee098efc7eb` and `d6ab9280fa33ac76ea374a1e24e3ffed9bcaa16d` with the independent findings and bindings in [R738](Yin_R_A0738_v1.md#finding) and [R739](Yin_R_A0739_v1.md#finding).
Those findings concern earlier proposal blobs.
Their sheet, lift, direct sum, size, group and determinant arguments agree with the inputs checked here.
I used their coverage of those constructions without re-auditing unrelated later steps of the fixed-pair construction.
C774 and the Task contract at `3d9b2de66f1fcc64e4f7a446c9d15030c9c6f55e` serve only to compare scope.

I checked [Vaughan, Chapter 3, Lemma 3.7, p. 4](../../literature/pdf/VauND.pdf#page=4) for attribution of the translated count proved directly in C791.
The indicator of the cube in orthonormal graph coordinates is nonnegative and integrable, and this lemma gives the full volume-to-covolume count.
I checked and accept [Hadamard's column bound in Meckes, p. 58, immediately before Theorem 6.14](../../literature/pdf/Mec19.pdf#page=58) for the square real minor and [Anantharaman and Popa, pp. 33–34, Proposition 2.2.4](../../literature/pdf/AP18.pdf#page=39) for the polar decomposition in the enlarged algebra.
I accept the [FK52 finite-tracial calculation](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) for the bounded invertible products used here.
For the cyclic subgroup the [Fourier convention in Den09](../literature/Den09/Yin_U001.md#group-fourier-convention) differs by inversion of the circle variable, preserving its law.
The [one-variable Mahler formula](../literature/Den09/Yin_U001.md#mahler-measure) identifies the mean computed directly in C791.
I found no unresolved mathematical dependency and did not re-audit the general external proofs or assess Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Proposal](../../claims/Yin_C_A0791_v1.md#decision-initial) | Fixed statement, full argument and declared references at the specified proposal blob. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0791_v1.md#statement) | All of (1)–(3), arbitrary representatives, free operations, overgroups and limits of the cost bound. |
| [Finding](#finding) | [Graph lattice](../../claims/Yin_C_A0791_v1.md#short-vectors-in-the-graph-lattice) | Gram volume, translated count, projection and (4). |
| [Finding](#finding) | [Supports](../../claims/Yin_C_A0791_v1.md#different-supports-on-a-large-subspace) | Rational rank, coprime row relations, mismatches and (5). |
| [Finding](#finding) | [Squares](../../claims/Yin_C_A0791_v1.md#squares-of-the-restricted-forms) | Modular and rational ranks, projection, divisibility, constants and positive logarithms. |
| [Finding](#finding) | [Circuit](../../claims/Yin_C_A0791_v1.md#the-cost-of-adding-a-row) | Restricted stack, trace normalization, support, row increment and output comparison. |
| [Finding](#finding) | [Grid](../../claims/Yin_C_A0791_v1.md#the-grid-in-the-original-matrix) | All copies, (6), unitary cancellation, circle mean, height, cost and loss. |
| [Finding](#finding) | [C786 blocks](../../claims/Yin_C_A0786_v1.md#statement) | Prime product, dimensions and location of inverse labels in (3). |
| [Finding](#finding) | [C786 sheets](../../claims/Yin_C_A0786_v1.md#permutations-of-the-sheets) | Length-two separation, left regular permutations and matching (5). |
| [Finding](#finding) | [C786 interpolation](../../claims/Yin_C_A0786_v1.md#interpolation-and-the-identity) | Grid residues for all physical sheets and simultaneous integer representatives. |
| [Finding](#finding) | [C787 copies](../../claims/Yin_C_A0787_v1.md#combining-the-two-incidence-constructions) | Direct sums with common prime product and fixed row block. |
| [Finding](#finding) | [C787 sizes](../../claims/Yin_C_A0787_v1.md#sizes-and-effectivity) | Polynomial bound (5) and growth relative to \(\log Q\). |
| [Finding](#finding) | [C787 loss](../../claims/Yin_C_A0787_v1.md#the-loss-before-linearization) | Infinite order, actual block, free pair, pivot and comparison with (6). |
| [Finding](#finding) | [FK52](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Positive invertible sandwiches with the summed matrix trace. |
| [Finding](#finding) | [Vaughan](../../literature/pdf/VauND.pdf#page=4) | Chapter 3, Lemma 3.7 for the cube indicator. |
| [Finding](#finding) | [Meckes](../../literature/pdf/Mec19.pdf#page=58) | Column norm bound preceding Theorem 6.14. |
| [Finding](#finding) | [Anantharaman and Popa](../../literature/pdf/AP18.pdf#page=39) | Proposition 2.2.4 and support conventions on pp. 33–34. |
| [Finding](#finding) | [Den09 Fourier](../literature/Den09/Yin_U001.md#group-fourier-convention) | Haar law on the infinite cyclic subgroup. |
| [Finding](#finding) | [Den09 Mahler](../literature/Den09/Yin_U001.md#mahler-measure) | Identification of the locally computed logarithm for \(1-z\). |
| [Finding](#finding) | [C774](../../claims/Yin_C_A0774_v1.md#the-separate-linear-coefficient-bound) | Comparison with a uniform bound linear in the coefficient count. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Comparison with the determinant questions only. |

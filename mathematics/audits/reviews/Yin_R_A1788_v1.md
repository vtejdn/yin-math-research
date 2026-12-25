---
author: Yin
---

# Uniform logarithmic moments for a free translating letter and two polynomial weights

## Finding

At 2026-12-25T01:36 UTC I independently checked the full statement and argument of [C1825 v1 through its initial decision](../../claims/Yin_C_A1825_v1.md#decision-initial) for Yin.
I had no role in developing the proof.
I read the submission in isolation, then checked its mathematical inputs and comparisons at the uses below, including the applicable coverage of the established inputs.
I received no development discussion, author defense or earlier review of this submission.
I find the proof valid for both ranges of parameters.

### The two normalizations

The cyclic coordinate separates the two coefficient lists even when the action is periodic.
The dual action preserves Haar measure and gives the convention \(UgU^*=g\circ T\) of [C1822](../../claims/Yin_C_A1822_v1.md#statement).
The coefficient fields take values in finite-dimensional spans of words and admit norm approximation by simple fields.
Free reduction gives the required independence from the whole coefficient algebra, including when both weights use the same letters.
Projection to the cyclic quotient reduces torsion in the first factor to torsion in \(H\), and the second factor is free.

After combining terms and scaling one weight, some word coefficient has a character coefficient of modulus one.
Its distinct labels number at most \((2l+1)^r\), so C1790 (4) applies even with relations among the labels.
At each nonzero fiber, linear independence of the words and the free division closure give full affiliated rank.
The compact family with largest word coefficient of modulus one therefore satisfies the constant-rank clause of C1745 (1).
Splitting at \(m(x)=\sqrt s\) gives (3) with exponent \(\min(\gamma,\eta)/2\).
This also handles scalar fibers, and right unitary multiplication preserves the singular law when only the second weight survives.

For two nonzero weights (3) supplies both finite logarithms required by C1824.
For the separately normalized weights the bounded factor in \(B^{-1}C\) has uniformly bounded norm by the support bound.
Truncating \(B^{-1}\) at \(R\) leaves a product of norm at most \(R\|C\|\) with rank error bounded by the discarded mass.
The same estimate applies to \(C^{-1}B\), so the absolute singular logarithm has an exponential tail.
The logistic identity in C1824 now gives (4).
Each translating character contributes only a scalar phase and the two positive scalings add a constant to \(f\).
Thus the centered estimates are uniform even for unbounded ratios of the two coefficient scales.

### Level sets and orbit averages

The trace of \(s(Q^*Q+sI)^{-1}\) is strictly increasing from zero to one on full-rank fibers.
Consequently the strict inequality in the proposed level test has the correct direction.
One can treat \(e^{2u}\) as a positive real parameter throughout elimination.
Padding the Laurent coefficients and free words by zeros gives a single expression for fixed \(r,l,d\), including the rank tests and the null-set convention.
Quantifier elimination before specialization bounds the number and degrees of all sign tests independently of the subgroup, threshold and \(p\).

On the lifted segment the restricted polynomials have a bounded number of frequencies of size \(O(\delta)\).
After collecting equal frequencies, differentiating a nonconstant test removes its constant term.
On the short interval the positive-cosine argument of C1798 bounds the derivative's distinct zeros by \(2k-1\) for \(k\) nonzero frequency pairs, so the test has at most \(2k\) zeros.
Identically zero tests cause no changes.
Only integer sampling points need lie in \(G\), and a zero at a sampling point affects at most two steps.
Haar invariance over \(\lfloor c_0/\delta\rfloor\) steps proves (5) for small positive distances, with zero and larger distances immediate.
Integrating over levels gives the absolute difference of the truncations, and multiplication by \(2D\) bounds its square as in (6).

The normalized kernel of C1801 has mean distance \(O_r(1/M)\) by its ball comparison, including for a trivial image.
Together with (4) and (6) this gives the claimed \(L^2\) error and the same bound on successive dyadic differences.
The pullback support stays inside the box on the original labels even if the group action does not preserve their span.
For the invariant projection one can work at each \(p\), since the averaging action fixes \(p\).
On a finite orbit full cycles cancel after centering, as required by C1790 (7).
Combining that bound with C1800 gives low shells of size \(O(m^{-1/2}M^{(r-2)/2}L(M)^{3/2})\).
The last scale dominates for \(r>2\), and counting scales adds one logarithm for \(r=2\).
With a fixed based lattice C1791 gives low shells of size \(O(m^{-1/2}L(M))\) through \(M=m\).
In both cases the remaining geometric tail costs at most one logarithm, and the contraction bound covers \(m=1\).
The invariant conditional mean of \(S_m f/m\) is \(\bar f\), so conditional Jensen and the unit Lipschitz constant of the positive part give the second estimate of (2).

### Singular tails, endpoint and integral coefficients

After common scaling by \(b\), reversal in C1824 places a weight normalized as in (3) first.
The inverse action has exactly the same orbits, and (2) applies to either ordered pair.
Hence \(V_m\le C m^{2-2\beta}L(m)^{2h}\) and C1824 (4) adds exactly two logarithmic powers at \(\beta=1/2\).
Integration at a slightly higher order below the threshold gives uniform integrability, and scaling back restores \(\log b\) in the lower bound.

The supremum two in the introductory comparison concerns the class as a whole.
In the [Heisenberg example of C1791](../../claims/Yin_C_A1791_v1.md#fourier-shells-for-the-fixed-lists), write \(U=a\) and \(R=a^{-1}b\) in the notation of [C1206 (2)–(3)](../../claims/Yin_C_A1206_v1.md#three-asymptotics).
Replacing \(U\) by \(Uv\) and fixing the abelian kernel is an injective homomorphism by projection to the first factor.
It preserves the trace law of \(1-U(1-R)\), with second weight \(1-URU^{-1}\) in the submitted convention.
One nonzero abelian label suffices, and the positive \(t^{-2}\) asymptotic excludes order two.

For the individual Gaussian integer weights, extending each partial generator permutation respects its inverse on all interior steps.
Distinct words in the ball have distinct images of the identity, so the finite quotient traces eventually agree on each fixed moment.
The common norm bound yields weak convergence and the limiting injectivity forces the finite kernel masses to vanish.
The lowest-degree nonzero coefficient of the Gram matrix's characteristic polynomial is real and Gaussian integral.
Its absolute value is the product of the nonzero squared singular values and is a positive integer, including for the empty product.
The lower bound for the clipped logarithm loses at most \(D\) times the kernel mass.
Passing first to the limit at fixed \(D\), then using monotone convergence from a common upper bound, proves the assertion.
C1824 (1) transfers it to the two weights.

### Source scope

I found no unresolved mathematical or source dependency at the cited interfaces.
The recorded Coste inspection covers elimination over the ordered real field with the scalar inputs left variable.
For attribution, the finite Gram coefficient argument also appears for integral matrices in [Elek and Szabó, Lemma 6.4 and Theorem 5](../literature/ES05/Yin_U001.md#es05-u001).
The Gaussian integer extension and the limiting argument are supplied locally.
I checked the established project inputs and source records at these uses without reauditing the entire predecessor proofs or the original external proofs.
This finding makes no Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1825_v1.md#statement) | Both uniformity regimes, injectivity, (1) and (2), moment ranges and logarithmic lower bounds. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1825_v1.md#argument) | Whole proof, including degenerate weights, level tests, subgroup translations, dyadic sums, reversal and finite quotient passage. |
| [Finding](#finding) | [C1824](../../claims/Yin_C_A1824_v1.md#decision-reviewed-free-quotient) | Field hypotheses, logistic quantiles, logarithm formula, (4) and reversal. |
| [Finding](#finding) | [C833](../../claims/Yin_C_A0833_v1.md#decision-reviewed-free-pair) | Division closure for nonzero free Laurent polynomials. |
| [Finding](#finding) | [C1745](../../claims/Yin_C_A1745_v1.md#decision-reviewed-weighted-powers) | Small singular mass in (1) on the compact full-rank coefficient family. |
| [Finding](#finding) | [C1744](../../claims/Yin_C_A1744_v1.md#decision-reviewed-exact-determinants) | Domain, rank and resolvent trace (1) with affiliated inversion. |
| [Finding](#finding) | [Cos00](../literature/Cos00/readme.md#elimination-with-rational-coefficients) | Uniform elimination before fixing coefficients and thresholds. |
| [Finding](#finding) | [C1790](../../claims/Yin_C_A1790_v1.md#decision-reviewed-uniform-levels) | Sparse sublevel bound (4) and finite and infinite orbit estimate (7). |
| [Finding](#finding) | [C1798](../../claims/Yin_C_A1798_v1.md#decision-reviewed-log-coupling) | Zero count for the short segment and integer-step averaging. |
| [Finding](#finding) | [C1801](../../claims/Yin_C_A1801_v1.md#decision-reviewed-three-per-level) | Kernel degree, ball comparison, first moment and scalar comparison. |
| [Finding](#finding) | [C1800](../../claims/Yin_C_A1800_v1.md#decision-reviewed-uniform-orbits) | Distinct orbit count (1) for the variable list. |
| [Finding](#finding) | [C1791](../../claims/Yin_C_A1791_v1.md#decision-reviewed-orbit-count) | Based lattice bound (1) and the endpoint example in the scalar comparison. |

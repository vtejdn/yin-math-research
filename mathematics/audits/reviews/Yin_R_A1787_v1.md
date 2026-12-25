---
author: Yin
---

# Two operator weights along a free orbit

## Finding

On 2026-12-25T01:32 UTC I independently checked the full statement and argument of [C1824 v1 through its initial decision](../../claims/Yin_C_A1824_v1.md#decision-initial).
I worked in a separate agent context without a role in developing the proof.
I received the fixed proposal, access to the necessary mathematical inputs and the applicable rules, with no development dialogue, defenses or prior findings on the proposal.
The proof establishes (1)–(4) and the interchange assertion.

### The quotient and the cutoff

Finiteness of the two logarithms gives units globally and almost everywhere on the base, since boundedness controls the positive parts.
Writing \(P=B^*B\), the ratio \((P+d'I)(P+dI)^{-1}\) for \(0<d'<d\) is a contraction taking \(A_{d'}\) to \(A_d\) by left multiplication.
Also \(\log H_d=\log P-\log(P+dI)\) is integrable.
Convergence in measure on almost every fiber and globally gives agreement of the integrated and global singular laws by bounded continuous testing.
The resolvent integrand \(r^2/(r^2+s)\) is increasing in \(r\) and bounded.
Its trace decreases strictly from one to zero in \(s\), so the inverse parameters increase to the required measurable limit, even for an unbounded quotient.

For singular logarithm \(Y\) on a fiber and independent logistic \(L\), the tail of \(Y+L\) at \(u\) is this same trace at \(s=e^{2u}\).
Thus \(f+\lambda\) has the smoothed law, giving the mean, integrability and the stated second moment and exponential tail implications by subtraction of \(\lambda\).
In particular \(f_1\le f_d\le f\) with integrable endpoints gives \(L^1\) convergence.

Each \(A_d\) meets the bounded orbit hypotheses with the original free Haar unitary.
In decreasing singular quantile coordinates the regularized log integrands for \(I-A_d(U\otimes v)\) lie between \(-t\) and \(\log(2+\mu_A)\), where \(\mu_A\) denotes the singular quantile of \(A\).
The upper bound follows by restricting to the low singular subspaces of \(A(U\otimes v)\) and is integrable independently of \(d\).
This justifies passage at fixed \(t\).
Concatenation gives the interval limit, and the bound \(\|f_d-f\|_1\) on its change holds uniformly in all nonnegative penalties, including zero.
For \(f_d\), (3) of C1823 at \(t=s,2s\) bounds \(k_s(f_d)\) between \(J_d(2s)-e^{-s}\) and \(J_d(s)\), with \(J_d\) the corresponding regularized logarithm.
The two bounds converge to the same exact logarithm.
Conditional expectation contracts the approximation error, so the penalty limit passes to \(f\).
Decreasing the regularization in (2) now gives a finite logarithm for \(X_0\).
Multiplicativity for \(BX_0\) and \(\mathbb E(\bar f)_+\ge(\mathbb E f)_+\) give (1) and injectivity.

### Fluctuations and transfer

Complementation on the positive drift set subtracts the full orbit sum there up to a penalty error of at most \(s\) per segment.
After averaging and dividing by length the subtracted term is exactly \(\mathbb E(\bar f)_+\).
The sign choice is invariant, so each run has nonpositive drift.
For \(s=t/2\) a cut costs at most \(t/2\), and at most two maximal dyadic pieces per scale give the factor two in weighted Cauchy–Schwarz.
Disjointness permits summing over all aligned pieces, whose expected weighted square sum is \(\sum_i(n/2^i)V_{2^i}/b_i=n\sum_i b_i\), omitting zero weights almost surely.
This yields the coefficient \(4/t\) in (3), including \(n=1\) and vanishing fluctuations.

At cutoff \(s/2\) the regularization excess is at least \(s/2\) on singular values at most \(e^{-s}\).
With \(n\) of order \(s^{1/(1-\beta)}\), both \(1/n\) and \(n^{1-2\beta}/s^2\) have order \(s^{-1/(1-\beta)}\).
Counting scales at \(\beta=1/2\) adds two logarithmic powers after squaring.
Keeping only singular values at most \(e^s-\delta\) in each inverse factor for \(0<\delta<e^s\) leaves a product of norm strictly less than \(e^{2s}\).
The two discarded ranks bound the high spectral mass, and their limits include atoms at \(e^s\).
This transfers the estimate with \(t=2s\), using the trivial probability bound on \(2\le t<4\).
Right multiplication by \(-(U\otimes v)^*\) gives exactly \(C-B(U^*\otimes v^*)\), with the reversed action and a free Haar letter.

### Source scope

The cited inputs cover the uses below.
I checked their mathematical interfaces and the relevant local arguments, accepting the logarithmic ring results from the recorded HS07 author edition, pp. 3–7, Lemmas 2.3–2.4 and Propositions 2.5–2.6.
I found no missing source for these steps.
This review does not re-audit the original source proofs or assess completion of the broader Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1824_v1.md#statement) | All assumptions, transform, mean, injectivity, (1)–(4), constants and reversal. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1824_v1.md#argument) | Whole proof including measurable approximation, both limits, moment and tail implications, dyadic estimate and inverse product. |
| [Finding](#finding) | [C1822](../../claims/Yin_C_A1822_v1.md#decision-reviewed-free-orbit) | Stationary action, trace, free conjugates and bounded orbit logarithm. |
| [Finding](#finding) | [HS07 U001](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Affiliated logarithmic ring, inversion and determinant multiplication. |
| [Finding](#finding) | [C1504](../../claims/Yin_C_A1504_v1.md#decision-reviewed-affiliated-similarity) | Products in measure, rank comparison and weak singular law convergence. |
| [Finding](#finding) | [C1821](../../claims/Yin_C_A1821_v1.md#decision-reviewed-log-quantiles) | Logistic tail identity and quantile normalization. |
| [Finding](#finding) | [C1823](../../claims/Yin_C_A1823_v1.md#decision-reviewed-free-chain) | Bounded finite-chain comparison (3), interval normalization and exact logarithm. |
| [Finding](#finding) | [C1789](../../claims/Yin_C_A1789_v1.md#decision-reviewed-stationary-blocks) | Centered dyadic sums for disjoint runs and endpoint summation. |

---
author: Yin
---

# Translated polynomial bounds in Śniady’s regularization argument

## The translate and the varying cutoff

The main research agent for Yin inspected [arXiv:math/0105109v4](readme.md#yin-on-deterministic-matrix-sequences) on 20 December 2026 UTC, including [Lemma 2, pp. 5–6](../../../literature/pdf/Sni02--arxiv-v4.pdf#page=5), [Lemma 8, p. 11](../../../literature/pdf/Sni02--arxiv-v4.pdf#page=11) and [the polynomial comparison on pp. 13–14](../../../literature/pdf/Sni02--arxiv-v4.pdf#page=13).
The relevant convention is convergence of all star moments in a normalized trace to those of a bounded input, either almost surely or in expectation as specified in Lemma 2.
The local [independent review R905](../../reviews/Yin_R_A0905_v1.md#source-assessment) also noted the translate issue in Lemma 2.

On p. 6 the displayed upper approximation of an even polynomial \(Q(r)\) by \(\tfrac12\log(r^2+\epsilon)\) is required only up to \(\|x\|\) before evaluating at \(|x-\lambda|\).
This interval can be too short, for example for \(x=0\) and \(|\lambda|>0\).
The statement survives by first taking the translated variable and applying the zero-translate argument, or by requiring the interval to contain \([0,\|x-\lambda\|]\).
For the latter choice fix \(R>\|x-\lambda\|^2\).
Approximate \(t\mapsto\tfrac12\log(t+\epsilon/2)\) uniformly by a polynomial \(p(t)\) on \([0,2R]\) with error smaller than a quarter of both gaps to the lower logarithm and the upper regularization there.
The gaps have positive infima by compactness, with the lower logarithm tending to minus infinity at zero.
Choose \(C>0\) and an integer \(m\) with \(C(t/(2R))^m\) dominating \(\tfrac12\log t-p(t)\) for \(t\ge2R\) by polynomial growth.
Increasing \(m\) further keeps this domination and makes the added term arbitrarily small on \([0,R]\).
Use \(Q(r)=p(r^2)+C(r^2/(2R))^m\).
It majorizes the full logarithm on the positive axis and is at most the desired regularization on the translated interval.
Convergence of star moments gives convergence of the polynomial traces in the corresponding sense.
Monotone convergence of the regularized log at the bounded limit gives the claimed upper bound, including a possible value of minus infinity.
This checks the occurrence in the [earlier ledger](../../../ledger/Yin_L_F0062_v1.md) and the scope of the comparison in [C947](../../../claims/Yin_C_A0947_v1.md#statement).

On p. 13 an approximation for fixed \(\lambda,t\) should likewise cover both \(\|x_t-\lambda\|\) and \(\|\sqrt t\,c\|\), by taking a larger interval.
For the continuous regularization there one can majorize and minorize globally by the same polynomial extension argument with the two signs.
The line on p. 14 referring to sending \(\epsilon\) to infinity after the lower estimate must instead decrease \(\epsilon\) to zero.
The error \(2\epsilon\) then tends to zero and the difference \(g_\epsilon(r)=\log r-\frac12\log(r^2+\epsilon)\) increases to zero at \(r>0\), as specified on p. 11.
In that step the fixed comparison variable must have integrable negative logarithm, the role of the circular input there.
These are local interval and limit conventions.
I did not recheck the entire stochastic comparison, almost sure couplings or convergence arguments of Theorems 6 and 7.
The current deterministic rank estimates have their own proof.

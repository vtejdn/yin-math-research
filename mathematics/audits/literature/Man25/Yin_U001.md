---
author: Yin
---
# Yin on Manzoor's separation for invariant random subgroups

<a id="man25-u001"></a>
## Determinant inequalities and the restriction to regular traces

The [local copy](../../../literature/pdf/Man25.pdf#page=2) is the 15-page public preprint [Man25, arXiv:2508.15154v2](https://arxiv.org/abs/2508.15154v2).
The revision adds a computability condition in Lemma 3.5 used for Theorem 3.4.

In Definition 2.1 an invariant random subgroup of a countable discrete group \(F\) is a random subgroup \(H\) whose law is a conjugation-invariant Borel probability measure on the space of subgroups in \(\{0,1\}^F\).
Definitions 2.6 and 2.7 on p. 5 associate to it the trace \(\tau_H(w)=\Pr(w\in H)\) and the von Neumann algebra generated in the corresponding GNS representation.
For a free group, co-hyperlinearity means that this algebra is Connes embeddable.
By Proposition 2.8 and Definition 2.9 on p. 6 this is equivalent to weak-star approximation of the trace by traces with finite-dimensional GNS representations.

In Definitions 2.10 and 2.11 on p. 6 the determinant condition is
\[
  (\tau_H\otimes\operatorname{tr}_n)(f(A^*A))\ge0
  \qquad (n\ge1,\ A\in M_n(\mathbb Z F)),
\]
where \(f(0)=0\), \(f(t)=\log t\) for \(t>0\) and \(\operatorname{tr}_n\) is normalized.
Passing to the image of the integral group ring in the representation leaves these tests unchanged.
Since \(f(t^2)=2f(t)\) also at zero, the left hand side equals \(2/n\) times the [BS15 integral](../BS15/Yin_U001.md#bs15-u001).

Theorem 1.3, p. 2, supplies an invariant random subgroup of a free group satisfying the determinant condition and failing co-hyperlinearity.
This existence statement suffices here.
In particular its trace cannot be a limit of permutation traces, since these have finite-dimensional GNS representations.
The proof on p. 12 compares upper and lower bounds for different classes of strategies for nonlocal games to derive a contradiction to undecidability of the halting problem.
The inspection on 13 December 2026 covered the statement, conventions and final contradiction, without a full verification of the game reduction, the computable hierarchy or the cited inputs.

For a countable \(F\), the additional condition \(\tau_H(F)\subseteq\{0,1\}\) would imply \(H=N\) almost surely for \(N=\{w:\tau_H(w)=1\}\).
Indeed, one may intersect the countably many probability-one events specifying membership or nonmembership of each word.
Invariance then makes \(N\) normal, and \(\tau_H\) is the pullback of the regular trace of \(F/N\).
The cited separation does not impose this extra condition.

<a id="finite-word-tests"></a>
## Finite word tests for the logarithmic integral

Lemma 3.5 on p. 10 supplies decreasing rational polynomial majorants of \(f\) on any fixed interval \([0,M]\) with \(M\) a positive integer.
The polynomials converge pointwise, including at zero.
The proof approximates continuous truncations of \(\log(t)/t\) before multiplying by \(t\).
Only the fixed-interval assertion is used here.

For \(A\in M_n(\mathbb Z F)\) choose \(M\) larger than the square of the sum of the absolute values of all coefficients in \(A\).
This bounds the spectrum of \(A^*A\) in every unitary representation.
For the majorants \(p_j\), the integrals of \(p_j(A^*A)\) decrease to the integral of \(f(A^*A)\), allowing \(-\infty\), by monotone convergence applied to \(p_1-p_j\).
Thus the determinant condition is equivalent to the nonnegativity of all these polynomial traces.
Each is a rational linear combination of trace values on finitely many words, as can be seen by expanding the diagonal entries.

---
author: Yin
---
# Brown splitting and the domains in the two growth tests

<a id="dsz17-u001"></a>
## Splitting in the larger algebra

On 23 December 2026 UTC I read the [preprint](readme.md#yin), pp. 1–2, Definition 2.5.4 on p. 9, the proof outline on p. 11 and Appendix A on pp. 43–45.
I use the statement, questions and conventions for comparison.
I did not audit the proof of Theorem 1.1.

Use a von Neumann algebra \(M\) with faithful normal tracial state \(\tau\).
The class \(L_{\log}\) requires \(\tau\log(1+|T|)<\infty\), equivalent to finiteness of \(\tau\log^+|T|\).
For \(T\) in this class and a Borel set \(B\) in the plane, [Theorem 1.1](../../../literature/pdf/DSZ17--arxiv-v1.pdf#page=2) supplies a projection \(p\) in a larger algebra with extending trace.
It satisfies \(Tp=pTp\) and its trace equals \(\mu_T(B)\) for the Brown probability.
In each nonzero corner the normalized Brown probability is the corresponding normalized restriction, on \(B\) for \(p\) and on its complement for \(1-p\).
The projections can be taken increasing under inclusion of sets.
The specified enlargement is an ultrapower of a free product.
The opening of [Appendix A, p. 43](../../../literature/pdf/DSZ17--arxiv-v1.pdf#page=43) compares this statement to the bounded case where the projections lie in the original algebra, are unique and have a Hilbert space hyperinvariance property.

On 24 December 2026 UTC I also inspected [Theorem 1.2 on p. 2](../../../literature/pdf/DSZ17--arxiv-v1.pdf#page=2) and the [construction and proof opening on pp. 35–36](../../../literature/pdf/DSZ17--arxiv-v1.pdf#page=35).
For separable predual and \(T\in L_{\log}\) the statement gives \(T=N+Q\) in a larger tracial algebra, with \(N,Q\) in its logarithmic ring, \(N\) normal with Brown law \(\mu_T\), and \(\mu_Q=\delta_0\).
The argument uses a second enlargement containing the image of the sequence of diagonal block compressions.
I use this result only for comparison and have not audited its proof.

## Powers on the Hilbert space

For a closed densely defined \(T\) on a Hilbert space \(\mathcal H\), a bounded \(S\) permutes with \(T\) when \(S\operatorname{dom}T\subseteq\operatorname{dom}T\) and \(TS\xi=ST\xi\) there.
[Definition A.4, p. 44](../../../literature/pdf/DSZ17--arxiv-v1.pdf#page=44) requires a hyperinvariant closed subspace to be invariant for every such \(S\).
For \(T\)-invariance itself the intersection with the domain must be dense in the subspace and \(T\) must send this intersection into the subspace.

For \(r>0\) the following are the tests in [Definition A.8 on p. 45](../../../literature/pdf/DSZ17--arxiv-v1.pdf#page=45), using the ordinary iterated domains of \(T^n\) and norm convergence of vectors.

* In \(E(T,r)\), \(\xi_n\to\xi\) with \(\limsup\|T^n\xi_n\|^{1/n}\le r\).
* In \(F(T,r)\), \(T^n\eta_n\to\eta\) with \(\limsup\|\eta_n\|^{1/n}\le 1/r\).

The sequences may depend on the target vector.
Proposition A.9 gives hyperinvariance by commutation on these domains.
[Question A.10](../../../literature/pdf/DSZ17--arxiv-v1.pdf#page=45) asks about invariance under \(T\), including the case of finite \(W^*(T)\).
The test itself imposes no integrability of the positive logarithm.
Question A.6 concerns arbitrary hyperinvariant subspaces, a separate question.

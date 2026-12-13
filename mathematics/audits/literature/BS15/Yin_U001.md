---
author: Yin
---
# Yin on sofic traces and Lück's determinant condition

<a id="bs15-u001"></a>
## Regular traces pulled back to a free group

The public preprint [BS15, arXiv:1501.05753v1](https://arxiv.org/abs/1501.05753v1) names Gül Balci and Georges Skandalis on the title page.
The [local copy](../../../literature/pdf/BS15.pdf#page=4) has 12 pages.
The following statements concern normalized traces on countable discrete groups, a special case of the finite positive traces in the paper.

For a group \(F\), a trace here is a conjugation-invariant positive definite function \(\tau\) on \(F\) with \(\tau(e)=1\), viewed as a tracial state on \(C^*(F)\).
In Definition 2.1, p. 4, Lück's condition on \(\tau\) requires
\[
  (\tau\otimes\operatorname{Tr}_n)(f(|A|))\ge0
  \quad(n\ge1,\ A\in M_n(\mathbb ZF)),
  \qquad f(0)=0,\quad f(t)=\log t\ (t>0).
\]
Here \(\operatorname{Tr}_n\) is unnormalized and the expression is a spectral integral.
Under a surjection \(q:F\to G\), Proposition 2.2 gives equivalence of the condition for \(\tau_G\) and for \(\tau_G\circ q\).
Indeed, applying \(q\) to integral matrices preserves their spectral measures for the corresponding traces, and every integral matrix over \(G\) lifts entrywise.

For a homomorphism \(\sigma:F\to S_k\) the permutation trace is \(\chi_\sigma(w)=|\operatorname{Fix}(\sigma(w))|/k\).
A sofic trace is a pointwise limit of permutation traces with varying \(k\).
Proposition 3.4 and Remark 3.6 on pp. 7–8 characterize soficity of \(G\) by this property of its canonical trace pulled back along a free presentation.
For \(q:F_d\to G\) this pullback is \(\mathbf 1_{\ker q}\).
The finite-rank formulation follows by extending \(q\) to \(F_\infty\) with extra generators mapping to the identity and restricting approximating permutations to \(F_d\).
In the other direction Proposition 3.4(ii) applies with the given surjection from \(F_d\).
The approximating actions are actions of the free group and need not factor through \(G\).

Theorem 3.5 uses integrality on finite permutation models and closedness of the trace condition by upper semicontinuity of the integral of \(f\).
The inspection on 13 December 2026 covered these statements, the pullback argument and the passage from sofic approximations to permutation traces and back.
It did not constitute a full proof audit of the paper.

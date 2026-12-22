---
author: Yin
---
# Yin on the continuous core, homogeneous operators and the trace of a spectral projection

<a id="hia20-u003"></a>
## The trace scaling convention

For Yin I checked Sections 4.1, 10.2 and 11 of the [concise lectures, arXiv v1](https://arxiv.org/abs/2004.02383v1) at the locators below on 22 December 2026 UTC.
These are checks of statements, notation, hypotheses and the indicated steps, without an independent proof of crossed product duality.

Let \(\mathcal M\) be any von Neumann algebra, choose a faithful normal semifinite weight \(\varphi_0\) on it and take
\[
  \mathcal N=\mathcal M\rtimes_{\sigma^{\varphi_0}}\mathbb R,\qquad
  \theta=\widehat{\sigma^{\varphi_0}} .
\]
In [(10.12) and Theorem 10.15(2)–(3), pp. 99–100](../../../literature/pdf/Hia20--arxiv-v1.pdf#page=99), the canonical copy of \(\mathcal M\) is \(\mathcal N^\theta\).
There is a faithful normal semifinite trace \(\tau\) on \(\mathcal N\) such that \(\tau\circ\theta_s=e^{-s}\tau\).
The action is implemented by the strongly continuous modulation group on the crossed product Hilbert space, hence is pointwise ultraweakly continuous.
In the proof, \(\lambda(t)=A^{\mathrm i t}\) for an injective positive self-adjoint operator affiliated with \(\mathcal N\).
The identity \(\theta_s(A^{-1})=e^s A^{-1}\) gives \(\theta_s(A)=e^{-s}A\).
No trace on \(\mathcal M\) is required.
When \(\varphi_0\) is itself a trace, [Remark 10.16, (10.16)](../../../literature/pdf/Hia20--arxiv-v1.pdf#page=100) uses translation \(f(r)\mapsto f(r+s)\) with measure \(e^r\,dr\) on the extra coordinate.
Here and in Section 11 we use Lebesgue measure \(ds\) for the action integral.

### Weights and the reference on page 104

[Lemma 11.2, pp. 102–104](../../../literature/pdf/Hia20--arxiv-v1.pdf#page=102) concerns **semifinite** normal weights, allowing a kernel.
It connects these on \(\mathcal M\) to invariant semifinite normal weights on \(\mathcal N\) by composition with \(T=\int\theta_s\,ds\), then to positive self-adjoint operators \(a\) affiliated with \(\mathcal N\) satisfying \(\theta_s(a)=e^{-s}a\).
In [Lemma 11.3, p. 104](../../../literature/pdf/Hia20--arxiv-v1.pdf#page=104) the trace of \(1_{(1,\infty)}(h_\varphi)\) is \(\varphi(1)\), and \(\tau\)-measurability is equivalent to boundedness of the positive functional.
This correspondence does not include arbitrary nonsemifinite weights.

I checked the displayed page in the retained PDF as well as the text.
The top of p. 104 has an unresolved theorem reference in the surjectivity argument of Lemma 11.2(3).
[Theorem 12.20, p. 131](../../../literature/pdf/Hia20--arxiv-v1.pdf#page=131) is a matching existence statement for strongly* continuous cocycles with (12.24) and (12.25).
In this application the unitary cocycle law at \(s=-t\) gives (12.25).
The two cocycles in the following display with the same reference \(\widetilde\varphi_1\) have first arguments \(\widetilde\varphi\) and \(\psi\).
Thus the conclusion of [Proposition 9.6(4), p. 86](../../../literature/pdf/Hia20--arxiv-v1.pdf#page=86) there is \(\widetilde\varphi=\psi\).
The sentence below the display instead has subscript one on the left.
Also, in the support argument on p. 103 the finite ideal of \(T\) is dense in its source \(\mathcal N\), which suffices to approximate the identity, though the sentence after the ideal inclusion names \(\mathcal M\).
These observations concern this preprint only.
No identification of an intended citation or subsequent correction is assumed.

### The measurable case and the exponent

Use [Definition 4.6 and Proposition 4.7, p. 34](../../../literature/pdf/Hia20--arxiv-v1.pdf#page=34) for a closed densely defined affiliated operator \(x\).
It is \(\tau\)-measurable exactly when \(\tau(1_{(r,\infty)}(|x|))\rightarrow0\) as \(r\rightarrow\infty\).
[Lemma 11.1 and the following paragraph, p. 102](../../../literature/pdf/Hia20--arxiv-v1.pdf#page=102), extend \(\theta\) to measurable operators and describe the action on spectral projections.

[Theorem 11.5 and Definition 11.6, pp. 105–106](../../../literature/pdf/Hia20--arxiv-v1.pdf#page=105), identify the predual with Haagerup \(L^1\) and define \(\operatorname{tr}(h_\varphi)=\varphi(1)\).
This linear functional on \(L^1\) differs from the trace \(\tau\) on the core.
[Definition 11.7, p. 107](../../../literature/pdf/Hia20--arxiv-v1.pdf#page=107), takes the \(\tau\)-measurable \(x\) with \(\theta_s(x)=e^{-s/p}x\) for \(0<p<\infty\).
[Lemma 11.12, p. 108](../../../literature/pdf/Hia20--arxiv-v1.pdf#page=108) states the polar decomposition test for \(1\le p<\infty\).
Uniqueness of the polar part and spectral calculus give the same test for every \(p>0\).
For \(0<p<\infty\), Definition 11.13 and the proof of [Lemma 11.14, pp. 108–109](../../../literature/pdf/Hia20--arxiv-v1.pdf#page=108) use
\[
  \|x\|_p^p=\operatorname{tr}(|x|^p),\qquad
  \tau(1_{(r,\infty)}(|x|))=r^{-p}\|x\|_p^p\quad(r>0).
\]
The second equality also follows by applying [(11.7), p. 106](../../../literature/pdf/Hia20--arxiv-v1.pdf#page=106) at \(r^p\).
It supplies a size formula even below \(p=1\), without asserting the triangle inequality there.

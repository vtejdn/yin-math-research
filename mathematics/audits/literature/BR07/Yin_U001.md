---
author: Yin
---

# Ordinary group rings as trivial additive-category coefficients

<a id="br07-u001"></a>
## The coefficient functor and its specialization

This inspection for Yin on 15 December 2026 UTC used [arXiv v1](readme.md#yin), pp. 1, 3–4 and 6–7.
In [Definition 2.1](../../../literature/pdf/BR07--arxiv-v1.pdf#page=3), a strict right action of \(G\) on an additive category \(\mathcal A\) has additive functors \(g^*\) with \(1^*=\mathrm{id}\) and \(g^*h^*=(hg)^*\).
For a left \(G\)-set \(X\), objects of \(\mathcal A*_G X\) are finitely supported families \((A_x)_{x\in X}\).
An arrow \(A\rightarrow B\) has finitely supported components \(\varphi_{g,x}:A_x\rightarrow g^*B_{gx}\), with componentwise addition and composition
\[
  (\psi\circ\varphi)_{g,x}
     =\sum_{kh=g}h^*(\psi_{k,hx})\circ\varphi_{h,x}.
\]
[Definition 3.1](../../../literature/pdf/BR07--arxiv-v1.pdf#page=6) takes the nonconnective \(K\)-theory spectrum of this additive category on each orbit, with the split exact structure.
For this orbit spectrum \(\mathbf K_{\mathcal A}\), the equivariant homology of a \(G\)-CW complex \(Y\) is the homotopy of the balanced smash product of the contravariant pointed fixed-point diagram of \(Y\) with \(\mathbf K_{\mathcal A}\) over the orbit category.
For a family of subgroups closed under conjugation and subgroups, its classifying space has contractible fixed sets for members of the family and empty fixed sets otherwise.

For a unital ring \(R\), take a small model \(R^\oplus\) of finitely generated free \(R\)-modules with trivial right \(G\)-action.
[Example 2.4 and (2.5)](../../../literature/pdf/BR07--arxiv-v1.pdf#page=4) identify this coefficient construction naturally in the \(G\)-set with the ordinary groupoid construction, and on \(G/H\) give the category of finitely generated free \(RH\)-modules up to equivalence.
Indeed objects supported at the identity coset have only \(H\)-components of morphisms, with group-ring composition.
Translating the finitely many nonzero components to that coset and taking a direct sum represents every object up to isomorphism.
[Remark 3.3](../../../literature/pdf/BR07--arxiv-v1.pdf#page=7) therefore specializes the assembly of Conjecture 3.2 to ordinary algebraic \(K\)-theory with ring coefficients.
The natural orbit construction matters here, since an identification at the terminal orbit alone would not compare the two assembly maps.

I accept the stated specialization at the level of the source's nonconnective assembly.
This does not replace \(K_0(RH)\) by the split Grothendieck group of free modules.
I checked the statement, trivial-action construction and cited naturality, without auditing the nonconnective spectrum machinery, its comparison to other models or the general crossed-product construction.

## Pullback of assembly and passage to subgroups

On 16 December 2026 UTC I checked [Corollary 2.9 on p. 6](../../../literature/pdf/BR07--arxiv-v1.pdf#page=6) and [Remark 4.1, Proposition 4.2, Corollary 4.3 and Theorem 4.5 on pp. 7–8](../../../literature/pdf/BR07--arxiv-v1.pdf#page=7).
For \(\Phi:K\to G\) the pulled-back action on a model for \(E_{\mathcal F}G\) has stabilizer family \(\Phi^*\mathcal F=\{H\le K:\Phi(H)\in\mathcal F\}\) in the sense of the fixed-set characterization.
For any additive category with right \(K\)-action, Proposition 4.2 identifies its assembly over that family with assembly over \(\mathcal F\) for the category induced along \(\Phi\).
The comparison uses natural equivalence on orbits and the balanced smash product.
Both injectivity and surjectivity therefore pass when the hypothesis holds for all coefficient categories.
For an inclusion, the preimage family of the virtually cyclic family is the virtually cyclic family, giving the subgroup case.
I accept these comparisons for [the pulled-back action in C747](../../../claims/Yin_C_A0747_v1.md#pullback-of-assembly).
For a surjection the family consists of subgroups with virtually cyclic image, which can include a large kernel.
No homomorphic section is required.
I did not recheck the construction of the underlying spectra.

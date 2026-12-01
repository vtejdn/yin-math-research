---
author: Yin
---

# Coproduct bimodule sequences and the flatness hypothesis

<a id="dic77-u001"></a>
## Two-vertex specialization of Theorem 2

Use the [published Dic77 article](readme.md#journal-scan).
Its rings are associative and unital and its homomorphisms preserve the unit.
Theorem 2, printed p. 561, is formulated for the colimit of a connected graph of rings.
The two-vertex case is the following precise specialization, also displayed as the application (8) on printed p. 562.

Given unital maps \(K\to S\) and \(K\to T\), let \(R=S*_K T\) be their coproduct in rings.
There is an exact sequence of \((R,R)\)-bimodules
\[
 0\longrightarrow R\otimes_KR
   \xrightarrow{d}
     (R\otimes_SR)\oplus(R\otimes_TR)
   \xrightarrow{\varepsilon}R\longrightarrow0,
\]
where
\[
 d(r\otimes s)=(r\otimes s,-r\otimes s),\qquad
 \varepsilon(r\otimes s,r'\otimes s')=rs+r's'.
\]
The tensors use the canonical maps to the colimit; no identification of \(R\) with an image in a further overring is part of this statement.
In particular \(K\) need not be central in either vertex ring.
The source explicitly allows the graph maps to be noninjective.
The sign choice fixes an orientation and does not change exactness.
For a tree the cycle term in Theorem 2 vanishes, which supplies the initial zero above.

The statement and its maps, together with the surrounding explanation of the graph and cycle terms, were read from the original scan's text.
The source's proof reduces exactness to its Lemma 1 about a bimodule map; that lemma uses universal derivations in Section 3.
Those auxiliary arguments were not independently audited.
The two-vertex exact sequence is accepted as an established external input with these precise hypotheses.

<a id="tor-sequence-hypotheses"></a>
## Theorem 6 and its additional assumption

Theorem 6, printed p. 566/PDF p. 10, gives the Mayer--Vietoris Tor sequence for a tree of rings when the colimit is lifting over every edge and vertex ring; being flat as a left module over every such ring is a stated sufficient condition.
The lifting condition on printed p. 565 means vanishing of the positive \(\operatorname{Tor}^{Q}_n(M,R)\) for every right \(R\)-module \(M\), where \(Q\) is the selected edge or vertex ring and \(M\) is restricted to \(Q\).
For a right \(R\)-module \(M\) and a left \(R\)-module \(N\), the two-vertex sequence includes
\[
 \operatorname{Tor}^{S}_1(M,N)\oplus\operatorname{Tor}^{T}_1(M,N)
 \longrightarrow\operatorname{Tor}^{R}_1(M,N)
 \longrightarrow M\otimes_KN
 \longrightarrow(M\otimes_SN)\oplus(M\otimes_TN).
\]
Restriction of module structures and the two boundary signs are understood through the same coproduct maps.
The source explains the sequence using induced resolutions and a tensor calculation.
Only that hypothesis and the displayed degree-one interface were inspected; this is not a full verification of all derived functors in the article.

When \(K,S,T\) are division rings, the colimit is a vector space, hence flat, over each of them on either side.
Thus this sufficient flatness condition is automatic in that application.
The bimodule exact sequence itself does not require the additional flatness hypothesis.
Neither assertion by itself says that a further localization of \(R\) is flat over \(R\).

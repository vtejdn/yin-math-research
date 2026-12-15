---
author: Yin
---

# From algebraic assembly to finite-subgroup induction in degree zero

<a id="lr05-u001"></a>
## The implication in the Handbook chapter

This inspection of the [Handbook edition](readme.md#yin) for Yin on 15 December 2026 UTC concerns the \(K\)-theory part of [Conjecture 58](../../../literature/pdf/LR05.pdf#page=34), [Proposition 70](../../../literature/pdf/LR05.pdf#page=42), and the passage from [p. 749](../../../literature/pdf/LR05.pdf#page=47) to [Conjecture 79, p. 750](../../../literature/pdf/LR05.pdf#page=48).
The printed pages for the first two are 736 and 744.

Let \(G\) be a discrete group and \(R\) a regular ring in which \(|H|\) is invertible for every finite \(H\le G\).
Here regular means Noetherian with finite projective resolutions in the sense of [p. 708](../../../literature/pdf/LR05.pdf#page=6), which includes all fields.
Suppose the ordinary \(K\)-theory assembly with coefficients in \(R\) from the family of virtually cyclic subgroups is an isomorphism in all degrees.
The chapter gives the implication
\[
  K_{-j}(RG)=0\quad(j>0),\qquad
  \operatorname*{colim}_{H\in\operatorname{Sub}_{\rm FIN}(G)}
       K_0(RH)\xrightarrow{\ \sim\ }K_0(RG).
\]
Here the objects are finite subgroups of \(G\), and the arrows \(H\rightarrow J\) are homomorphisms induced by conjugation in \(G\), taken modulo postcomposition with inner automorphisms of \(J\).
The maps on projective classes are extension of scalars.
The displayed map uses the inclusions into \(G\).
Its surjectivity requires only induction of finitely generated projectives from finite subgroups, with integral linear combinations.

Proposition 70 replaces the virtually cyclic family by the finite family for this coefficient ring.
The explanation on pp. 749–750 identifies the colimit with degree-zero Bredon homology and uses the vanishing of negative \(K\)-groups of the regular rings \(RH\).
In the homological Atiyah–Hirzebruch spectral sequence only bidegree \((0,0)\) can contribute in total degree zero, and each higher incoming differential there has source of negative coefficient degree.
This explains the integral edge map without the rationalization used for subsequent higher-degree statements.
The implication is accepted at this scope, consistently with [BLR08, Theorem 1.5(i)](../BLR08/Yin_U001.md#blr08-u001).
Conjecture 79 by itself does not grant the assembly hypothesis for an arbitrary group.

The inspection checked these statements and the indicated edge-map explanation.
It did not audit the proof of the relative assembly theorem, the negative \(K\)-theory results, or the construction of the spectral sequence.
The pages identify the relevant implication in the published chapter despite the reference to p. 691 in BLR08.

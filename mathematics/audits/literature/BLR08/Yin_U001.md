---
author: Yin
---

# Integral induction of finite-subgroup projective classes

<a id="blr08-u001"></a>
## Theorem 1.5(i)

The inspection for Yin on 15 December 2026 UTC used the [published article](readme.md#yin), especially [p. 60](../../../literature/pdf/BLR08.pdf#page=4) and [p. 75](../../../literature/pdf/BLR08.pdf#page=19).
For any group \(G\) satisfying the algebraic \(K\)-theoretic Farrell–Jones conjecture with coefficients in a regular ring \(R\) in which every finite subgroup order is invertible, the induction map
\[
 \operatorname*{colim}_{G/H\in\operatorname{Or}_{\rm Fin}(G)}
         K_0(RH)\longrightarrow K_0(RG)
\]
is an isomorphism.
In particular, for \(R=\mathbb C\), all finite subgroup orders are units and every module over the coefficient field is free.
The direct sum of the \(K_0(\mathbb CH)\) maps onto the colimit by its presentation as a quotient, so the resulting map to \(K_0(\mathbb CG)\) is surjective integrally.
These are projective class groups.
Theorem 1.5(ii) has different hypotheses and explicitly inverts a prime.

<a id="finite-orbit-category"></a>
## The orbit maps and the cited proof

In Section 4 the finite orbit category has the left homogeneous spaces \(G/H\) for finite \(H\) as objects and \(G\)-equivariant maps as morphisms.
For the map \(gH\mapsto gg_0J\), well-definedness is equivalent to \(g_0^{-1}Hg_0\le J\).
The induced ring map uses \(h\mapsto g_0^{-1}hg_0\).
Replacing \(g_0\) by \(g_0 j\), \(j\in J\), changes this map by an inner automorphism of \(J\), hence gives isomorphic induced modules.
Composing two orbit maps multiplies their representatives in order and composes these conjugations in the required direction.
The resulting relations on the colimit are exactly those for [the finite-subgroup category of LR05](../LR05/Yin_U001.md#lr05-u001).

The paragraph before (4.1) on p. 75 instead prints \(g_0hg_0^{-1}\) for the displayed orbit map, as confirmed visually on the page.
This convention fails, for example, for \(G=S_3\), \(g_0=(123)\), \(H=\langle(12)\rangle\) and \(J=\langle(13)\rangle\).
Then \(g_0^{-1}Hg_0=J\) while \(g_0Hg_0^{-1}=\langle(23)\rangle\).
The correction affects the description of morphisms, leaving the inclusion-induced maps of (4.1) unchanged.

The proof of part (i) refers to reference 45, p. 691, outside the printed range 703–842 of [the listed chapter](../../../literature/pdf/BLR08.pdf#page=29).
Its published pp. 749–750 supply the implication with the compatible conjugation convention, as checked in LR05.
I accept Theorem 1.5(i) for this ordinary group-ring use.
I checked the statement, induction conventions and cited implication, without a full review of the external proof.
Section 3.4 mentions crossed products, but this inspection does not assert an induction theorem for arbitrary twisted coefficients or any conclusion about extension to an affiliated operator ring.

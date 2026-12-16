---
author: Yin
---

# Inheritance of assembly under finite-index overgroups

<a id="weg15-u001"></a>
<a id="finite-wreath-products"></a>
## The hypothesis with finite wreath products

These checks for Yin on 15 December 2026 UTC used [arXiv v3](readme.md#yin), pp. 1–2 and 5–6.
[Definitions 2.1–2.2 and Notation 2.3](../../../literature/pdf/Weg15--arxiv-v3.pdf#page=2) use FJC for the \(K\)- and \(L\)-theory assembly isomorphisms in all degrees and with additive-category coefficients, using an involution for \(L\)-theory.
The default family is the virtually cyclic subgroups.
The [\(K\)-theory assertion](../Weg12/Yin_U001.md#assembly) suffices for the application to ordinary complex group rings.

In [Definition 2.15](../../../literature/pdf/Weg15--arxiv-v3.pdf#page=5) a group \(K\) satisfies FJCw if \(K\wr F\) satisfies FJC for every finite group \(F\).
Here \(K\wr F=(\bigoplus_{h\in F}K)\rtimes F\), with \(f\) sending \((k_h)_h\) to \((k_{hf})_h\).
This includes \(F\) trivial.
Examples 2.14(2) and 2.16(1) give FJCw for CAT(0) groups.
The \(K\)-theory result for the base CAT(0) case is [Weg12, Theorems 1.1 and 3.4](../Weg12/Yin_U001.md#weg12-u001).

## Inheritance

[Proposition 2.17](../../../literature/pdf/Weg15--arxiv-v3.pdf#page=5) gives closure of FJCw under subgroups, direct products of two groups, finite wreath products, finite-index overgroups and directed colimits with arbitrary structure maps.
Its [proof on p. 6](../../../literature/pdf/Weg15--arxiv-v3.pdf#page=6) takes a finite-index normal core \(N\) in the overgroup \(G\), then embeds \(G\) into \(N\wr(G/N)\).
Explicitly choose representatives \(s_h\in G\) for \(h\in G/N\).
Writing \(\bar g\) for the image of \(g\), the map
\[
   g\longmapsto\big((s_h g s_{h\bar g}^{-1})_h,\bar g\big)
\]
has coordinates in \(N\).
The coordinate at \(h\) for a product \(gg'\) factors at \(s_{h\bar g}^{-1}s_{h\bar g}\), giving the stated action convention.
The kernel is trivial since \(\bar g=1\) and a single identity coordinate then imply \(g=1\).
This checks the embedding used for finite-index overgroups.

I accept the inheritance statement and the CAT(0) example at their stated scopes.
I did not audit the cited general inheritance arguments, the \(L\)-theory inputs or the main theorem for virtually solvable groups.
The finite-index conclusion used here starts with FJCw, so it requires more than the ordinary assembly statement for the base group alone.

## Central cyclic extensions

On 16 December 2026 UTC I checked [Example 2.16 on p. 5](../../../literature/pdf/Weg15--arxiv-v3.pdf#page=5), [Example 2.18 on p. 6](../../../literature/pdf/Weg15--arxiv-v3.pdf#page=6) and [Example 2.21 and Proposition 2.22 on p. 8](../../../literature/pdf/Weg15--arxiv-v3.pdf#page=8).
The examples cover CAT(0), abelian and hyperbolic groups, respectively, for the finite wreath product version.
For an extension with kernel \(N\) and quotient \(Q\), the proposition requires that version for \(N\), for \(Q\) and for the preimage of **each infinite cyclic subgroup** of \(Q\).
In a central extension by an infinite cyclic group the last preimage is free abelian of rank two.
Indeed a lift of a generator commutes with the kernel and no nonzero power of the lift lies in the kernel.
Thus the extension assertion covers the [full lift of the compact hyperbolic triangle group](../Mil75/Yin_U001.md#lifted-triangle-presentation).
I accept this statement and checked the start of the proof with the induced map of finite wreath products.
I did not audit the cited transfer machinery or the proof of FJCw for arbitrary hyperbolic groups.

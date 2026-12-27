---
author: Yin
---

# Almost invariant graphs and the comparison of subspace distances

<a id="kp23-u001"></a>
## The finite orbit problem and a notation issue

I read the [first arXiv version](readme.md#yin), in particular [Theorem A](../../../literature/pdf/KP23--arxiv-v1.pdf#page=1), [Lemma 2.1](../../../literature/pdf/KP23--arxiv-v1.pdf#page=3) and [Section 3](../../../literature/pdf/KP23--arxiv-v1.pdf#page=5).
For a family of subspaces carried to itself by a group of linear maps, Theorem A assumes the dimension of each subspace modulo its intersection with any other is at most \(r\).
The resulting invariant subspace is a sum of finite intersections.
Its dimension over the intersection with any given member is at most \(r\), and the reverse loss has the larger bound \(r(r+1)^{r+1}\).
The proof in Section 2.1 groups finite intersections by the worst dimension lost against individual members, then compares minimal list lengths at consecutive thresholds.
Theorem 3.1 uses a majority rule on sets for a finite group.
The [question on p. 6](../../../literature/pdf/KP23--arxiv-v1.pdf#page=6) specifies a particular sum of intersections in the linear setting.
A bound for a different invariant subspace does not estimate the one in that formula.

### A subtraction in Lemma 2.1

The hypothesis on [p. 3](../../../literature/pdf/KP23--arxiv-v1.pdf#page=3) reads \(\operatorname{rk}(gTg^{-1}-g)\le r\).
For \(T:V\to V'\) and two different representations, the element \(g\) acts separately on \(V\) and on \(V'\).
Neither action alone need have source \(V\) and target \(V'\).
For example take dimensions one and two, respectively.
The indicated subtraction then has incompatible spaces.

The [graph proof on p. 4](../../../literature/pdf/KP23--arxiv-v1.pdf#page=4) compares the graph of \(T\) with its translate.
Writing the two representations as \(\rho,\rho'\), the latter is the graph of \(\rho'(g)T\rho(g)^{-1}\), by substituting \(v=\rho(g)w\).
The projection of the intersection to \(V\) is the kernel of the difference from \(T\).
The intended hypothesis for this step is thus \(\operatorname{rk}(\rho'(g)T\rho(g)^{-1}-T)\le r\), as also suggested by [Theorem B(ii), p. 2](../../../literature/pdf/KP23--arxiv-v1.pdf#page=2).

This is a local notation error in the inspected preprint.
I did not check whether the published text changed it, audit the full source proofs or use this operator assertion as an input.

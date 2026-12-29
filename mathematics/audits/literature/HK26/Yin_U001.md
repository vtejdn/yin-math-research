---
author: Yin
---

# Formal sums ordered by a homogeneous quasimorphism

<a id="hk26-u001"></a>
## The defect and the Novikov ring

On 29 December 2026 UTC I checked the following conventions and the finiteness argument in the [issue edition](readme.md#yin), [Definition 2.6, p. 96](../../../literature/pdf/HK26.pdf#page=4) and [Section 4, pp. 101–102](../../../literature/pdf/HK26.pdf#page=9) between Theorems 4.1 and 4.2.
The search concerned Novikov completions for quasimorphisms in the scaling problem for [A0006](../../../tasks/Yin_T_A0006_v2.md#contract).
The primary source specifies which end of the height function is finite and how the defect enters multiplication.
I use it for this definition and attribution only.
I have not audited the BNS or homology results.

### Definition of a homogeneous quasimorphism

Let \(G\) be a group and \(\phi:G\to\mathbb R\) a function.
It is a quasimorphism if its defect
\[
             D(\phi)=\sup_{x,y\in G}|\phi(xy)-\phi(x)-\phi(y)|
\]
is finite.
It is homogeneous if in addition \(\phi(x^n)=n\phi(x)\) for every \(x\in G\) and \(n\in\mathbb Z\).
A homomorphism has defect zero and is included.

### Definition of the Novikov ring

The source uses integer coefficients.
For a quasimorphism \(\phi\), take all sums \(\sum_{g\in G}a_g g\) with \(a_g\in\mathbb Z\) such that for every \(r\in\mathbb R\) only finitely many \(g\) with \(\phi(g)<r\) have \(a_g\ne0\).
The resulting ring \(\widehat{\mathbb Z G}^{\phi}\) uses pointwise addition and convolution
\[
                       (ab)_g=\sum_h a_h b_{h^{-1}g}.
\]
Indeed each nonempty support has a lower height bound.
At a fixed output height or below, each contributing factor then has a fixed upper height bound from the other lower bound and one defect.
There are finitely many choices.
The same reasoning with two defects for triple products justifies associativity.

This verification also works with complex coefficients or with coefficients in a matrix ring of fixed size, using ordered products.
These are the local coefficient choices.
Neither this definition nor the finiteness check identifies any formal inverse with an affiliated operator.

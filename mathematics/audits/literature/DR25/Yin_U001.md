---
author: Yin
---

# An arithmetic test on a Laurent series with algebraic coefficients

<a id="dr25-u001"></a>
## Cartier congruences in the number field criterion

I checked [the conventions on p. 2](../../../literature/pdf/DR25--arxiv-v2.pdf#page=2) and [Definitions 1–2 and Theorem 1 on p. 3](../../../literature/pdf/DR25--arxiv-v2.pdf#page=3) of the [second preprint](readme.md#yin), including the printed distinction between \(\mathbb Q\) and its algebraic closure.
Let \(\eta\in\overline{\mathbb Q}((x))\) be algebraic over \(\overline{\mathbb Q}(x)\).
Write \(x\eta=\sum_{n\in\mathbb Z}a_n x^n\) with coefficients in a Galois number field \(K\).
The implication used here is that \(y'=\eta y\) has a nonzero solution algebraic over \(\overline{\mathbb Q}(x)\) if the following holds for all but finitely many prime ideals \(\mathfrak p\) of \(K\).
For the unramified prime \(\mathfrak p\) over \(p\) and all \(n\in\mathbb Z\), require
\[
                a_{np}-\tau_{\mathfrak p}(a_n)
                          \in p\,\mathcal O_{K,\mathfrak p}.
\]
Here \(\tau_{\mathfrak p}\) acts by the \(p\)-th power after reduction at that prime ideal.
The Frobenius subscript on p. 2 is understood **for the chosen ideal** as in Definition 2 and the proof on [pp. 16–17](../../../literature/pdf/DR25--arxiv-v2.pdf#page=16).
The order of quantifiers in the sentence on p. 2 could suggest a single automorphism for all ideals above a rational prime.
In a nonabelian Galois group the automorphisms for the different ideals can be distinct conjugates.
Our tests use the residue field at one ideal at a time and apply at every ideal above a good prime.
The stronger Gauss congruences of Definition 1 are unnecessary.

Section 4.2 uses the congruence to force vanishing of the reduced curvature in the first-order equation and applies the [Chudnovsky theorem as stated on p. 12](../../../literature/pdf/DR25--arxiv-v2.pdf#page=12).
I accept Theorem 1, (iii) implies (i), at statement and application depth with that proof mechanism checked.
I did not re-audit the underlying curvature theorem, the other implications or the applications.
In the intended use \(x\eta\) has zero constant and negative terms and all coefficients lie in one number field by construction.
Arbitrary complex group coefficients require a further argument outside the scope of this theorem.

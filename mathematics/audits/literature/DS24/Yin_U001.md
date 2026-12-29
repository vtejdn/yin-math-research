---
author: Yin
---

# Exponential return rate for a centred walk

<a id="ds24-u001"></a>
## The centred case of Corollary 1.2

On 29 December 2026 UTC I checked the definitions and the statement in [the retained January revision, pp. 1–2](../../../literature/pdf/DS24.pdf#page=1) and compared [Corollary 1.2 in the advance article](https://wrap.warwick.ac.uk/id/eprint/183017/13/rnae014.pdf#page=2).
I accept the following application of the statement.
This check does not cover the source proof or the later ratio theorem.

Let \(G\) be a finitely generated group.
Let \(\mu\) be a probability on \(G\) whose support generates \(G\) as a semigroup.
Require \(\sum_s \mu(s)e^{a|s|}<\infty\) for some \(a>0\) in a word metric from finite generators.
Suppose \(\sum_s\mu(s)\chi(s)=0\) for each additive homomorphism \(\chi:G\to\mathbb R\).
Then
\[
           \limsup_{n\to\infty}\big(\mu^{*n}(1_G)\big)^{1/n}=1
                     \quad\Longleftrightarrow\quad
                    G\text{ is amenable}.
\]
Infinite support and periodic returns are allowed.
Here the rate uses convolution probabilities at one point.
It need not be interpreted by the norm of the convolution operator.
The centring condition is placed among the assumptions in this application.

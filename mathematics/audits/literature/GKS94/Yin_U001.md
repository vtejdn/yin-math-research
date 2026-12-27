---
author: Yin
---

# Normalization and Vandermonde matrices in sparse rational interpolation

<a id="gks94-u001"></a>
## The restriction on the base in Lemma 2

I inspected [Lemmas 2 and 3, pp. 5–7](../../../literature/pdf/GKS94--author.pdf#page=5) in the [author version](readme.md#yin).
Lemma 2 takes a positive real \(p\) and a real sum with at most \(t\) terms in one variable with real exponents.
It asserts that vanishing at \(p^i\), \(0\le i<t\), forces the sum to vanish identically.
One must exclude \(p=1\).
Indeed \(X-1\) vanishes at both samples for that base and \(t=2\), and is nonzero at \(2\).
For \(p>0,\ p\ne1\) the proof works since the map \(\alpha\mapsto p^\alpha\) on the real line is then injective.
With \(s\le t\) nonzero terms of distinct exponents the first \(s\) rows give an invertible Vandermonde matrix.
For integer exponents and a complex base of infinite multiplicative order the same proof works, also with complex coefficients.
The exception concerns this statement in the inspected text.
I did not check whether the journal version differs or audit the algorithms.

### Which graph is used

The proof of [Lemma 3 on p. 6](../../../literature/pdf/GKS94--author.pdf#page=6) compares a minimal normalized quotient with another presentation.
Its vertices are the individual terms of the first numerator and denominator.
The edges come from equal exponents after cross multiplication, including equalities between terms coming from the same side.
Each component then gives a separate identity.
Minimality forces connectedness and paths express the exponents as sums of differences of exponents from the other presentation.
The [end of the proof on p. 7](../../../literature/pdf/GKS94--author.pdf#page=7) cancels one term to obtain uniqueness of coefficients under normalization.
These are the methods relevant for comparing finite samples.
In that application one still has to justify that collection of equal bases in a finite sample problem gives an identity and permits the same component argument.

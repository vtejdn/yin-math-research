---
author: Yin
---

# Positive solutions for hyperbolic triples and the two logarithmic tails

## Finding

At 2026-12-29T11:44 UTC I independently reviewed the whole [initial proposal of C2318 v1](../../claims/Yin_C_A2318_v1.md#decision-initial) for Yin.
I worked as a separate agent outside proof development, with the fixed proposal and its necessary inputs, without prior findings on the proposal or author discussion.
The statement follows at the declared dependency interfaces.

### Obstructions

The exact orders imply the period identities of C2317, which apply to positive scalar units in all four settings.
That result excludes a sum of reciprocals greater than one.
At equality the two upper bounds would give \(I_T(X)=O(1+\log T)\) by integrating the sum of the tail probabilities, contradicting the positive lower bound for \(I_T(X)/\sqrt T\).
In particular \(a=2,b=3\) requires \(c>6\).

A point mass of size one forces a constant by faithfulness, and no positive constant has both prescribed cyclic products.
An atom of mass \(p\) at \(t\) thus gives \(\operatorname{rk}(X-t)=1-p\) strictly between zero and one.
The rank argument of C2296 applies to every group in the relevant class.
Indeed the [projected graphs in C837](../../claims/Yin_C_A0837_v1.md#the-algebraic-operations) give the range dimension as a difference of two group-ring ranks by [its formula (1)](../../claims/Yin_C_A0837_v1.md#projecting-a-solution-space).
Integrality in A0004 therefore suffices on any finitely presented torsion-free group, even though the construction in C2314 uses a universal one.
The same reasoning applies to A0001 on the finitely generated class, and C2090 identifies precisely the universal deletion assertion.
This direction uses only \(R_{\mathbb C}\), which contains both indicated rational rings, and needs no tail condition.

### Realizations

For \(r=1/\lambda\), the common bits and the two conjugations in C2314 give the exponents \(1,2w\) in either order and a unit \(r^w\) in the required ring in each of the three rational cases.
For the full affiliated case the shift conjugates of the inversion act on separate coordinates, so the stated semidirect product exists.
Shifting the two generators at the origin supplies all lamps.
The successive abelian extensions give amenability and preserve torsion-freeness by projection.
Independent Haar coordinates give independent fair bits, with the zero-index bit complemented by inversion.
In each construction the first success occurs after \(j\) failures with probability \(2^{-j-1}\), exhausting the probability space up to a null set.
Insertion of the complementary bits gives \(s(w)+t(w)-2w=1\).

The enlargement in C2317 makes \(2+|D|(1-1/a-1/b-1/c)\) at least four.
Each edge occurs in opposite signs on its two sides, and each dual tree elimination joins distinct face words with target one.
Two nonalternating pairs cancel after discarding the other letters.
If all pairs alternate, the order of three chosen letters repeats across the first pair with opposite signs.
In \(xyzx^{-1}y^{-1}z^{-1}\), setting \(z=x\) cancels the middle pair and then the other two.
The signs of the first occurrences allow the two actual labels to be \(s,t\), and reversing the eliminations leaves them fixed.
Their exponent contributions sum to the required total one.
All residual tree edges have identity labels and opposite incidence signs, so each leaf determines its incident variable by integer addition or subtraction and the residual total forces the last equation.

The twist from \(e\) to \(d=v^k e\) is conjugation by \(\ell_d^{-1}\ell_e\).
It telescopes around the \(v\)-cycle, while along \(u^{-1}v\) the ordered product is exactly the face word.
The nontrivial factors witness the three exact permutation orders.
The left equations give zero exponents and the right equations give exponent one at exactly the \(b\) factors incident to the chosen vertex.
Finite direct powers preserve the group requirements, and coset inclusion preserves the inverses used in either closure.
All exponentials are finite products of translates of \(r^w\), their inverses and integer powers of the rational scalar \(\lambda\).
The invariant abelian algebra contains every translate, and the same actions work for all the parameters.
The countable set \(\lambda^{\mathbb Z}\) carries full mass, hence contains an atom.

### Tail estimates and bounded factors

The dyadic law gives \(\Pr(w>z)\le 1/z\) for \(z\ge1\).
The finite sum for \(\log X\) gives both upper bounds by the union bound, with no independence requirement on the translates.
C2317 gives a separate lower bound for each sign.
Cycling the two sums in the abelian algebra multiplies them by \(X\) and \((X/\lambda)^{-1}\), respectively, since the full products are one.
The empty terms ensure that their inverses are injective contractions, and the two multiplier identities give both ratios and the product in (3).
The logarithms of the sums are bounded above by the stated finite sums of absolute logarithms plus constants.
Conversely \(X>e^T\) forces \(\alpha(A)<e^{-T}\), and \(X<e^{-T}\) forces \(\beta(B)<e^{-T}/\lambda\).
Trace preservation gives both lower bounds.

I checked the cited project inputs at their uses and found no missing mathematical premise there.
I did not audit the underlying external sources, the complete dependency proofs or Task completion.
The two torsion-free rational constructions remain conditional on their respective rank failures.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2318 statement](../../claims/Yin_C_A2318_v1.md#statement) | Exact orders, unconditional criteria, two equivalences with atoms, simultaneous parameters and bounded positive factors. |
| [Finding](#finding) | [C2318 argument](../../claims/Yin_C_A2318_v1.md#argument) | Whole argument through (3), including both signs of the logarithmic tails. |
| [Finding](#finding) | [C2317](../../claims/Yin_C_A2317_v1.md#decision-reviewed-three-periods) | Period obstruction, tail estimates, enlarged graph, trees, elimination and subgroup inclusions. |
| [Finding](#finding) | [C2314](../../claims/Yin_C_A2314_v1.md#decision-reviewed-two-conjugates) | Common first-success events, actions and rational units in the three applicable group classes. |
| [Finding](#finding) | [C2296](../../claims/Yin_C_A2296_v1.md#decision-reviewed-dyadic-recursion) | Integral ranks for complex regular expressions under the stated group-ring hypotheses. |
| [Finding](#finding) | [C2090](../../claims/Yin_C_A2090_v1.md#decision-reviewed-universal-deletion) | Universal equivalence of A0001 and complete deletion in A0003. |

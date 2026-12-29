---
author: Yin
---

# Comparing determinants of extensions with the same outer action

I obtained this comparison for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#route) on 29 December 2026 UTC.
The prices in [C2453 (4)](Yin_C_A2453_v1.md#statement) can grow with the lengths of paths in a random forest.
If we have a second extension realizing the prescribed action, the paths can instead be absorbed by permutations of copies and corrections by elements of a subgroup.
For two extensions by the same approximately treeable quotient and the same outer action, it suffices to allow corrections by the center of the kernel.
This gives equality of certain infima even at a fixed matrix expression.

## Statement

Let \(N\) be a common normal subgroup of countable discrete groups \(G,B\).
Suppose \(Q=G/N\) admits the sequence of invariant forests in [C2453 (1)](Yin_C_A2453_v1.md#statement).
Let \(Z\lhd B\) centralize \(N\), allowing \(Z\) to be larger than the center of \(N\).
Fix a finite or countable list \(g_i\) generating \(G\) together with \(N\), and elements \(b_i\) of \(B\).
Use the regular trace and its sum over ordinary matrix coordinates, left convolution and the omitted-zero logarithm \(\mathcal P\).

The following are equivalent.

1. For all \(i\) the conjugations by \(g_i,b_i\) agree on \(N\), and there exists a homomorphism
   \[
             \lambda:G\longrightarrow B/Z,\qquad
             n\longmapsto nZ\quad(n\in N),\qquad
             g_i\longmapsto b_iZ .                                    \tag{1}
   \]
2. There are finite models with a common sequence of sizes \(d\) such that each \(n\in N\) is represented by \(nI_d\) and each \(g_i\) by a monomial matrix over \(B\) whose entry in column \(a\) at its unique occupied row is
   \[
                                 z_{i,a} b_i,\qquad z_{i,a}\in Z.       \tag{2}
   \]
   The occupied rows form a permutation for each \(i\).
   The traces divided by \(d\) of all words in these matrices and their adjoints converge to the corresponding group traces in \(G\).
   Each fixed word with nonidentity value in \(G\) can even be required to have eventually zero trace.

In particular, for \(Z=C_B(N)\), equality of the conjugations suffices.
Indeed \(B/Z\) is then the image of \(B\) in \(\operatorname{Aut}(N)\), containing that of \(G\).

### Determinant comparison

Fix a finite rectangular matrix expression \(X\) with entries in the integral noncommutative polynomials in the letters \(g_i,g_i^{-1}\) and elements of \(N\).
Write \(X_G\) for the value in \(G\).
For \(B\) replace the letters by (2) and their inverses, and use \(nI_d\) for each element of \(N\).
Allow arbitrary \(d\ge1\), arbitrary permutations and arbitrary corrections in \(Z\), using the same choice at each occurrence of a letter.
Write \(X_B(U)\) for such a matrix and set
\[
           L_B(X;Z)=\inf_{d,U}\frac1d\mathcal P_B(X_B(U)).
\]
Under condition 1,
\[
                     \boxed{\mathcal P_G(X_G)\ge L_B(X;Z).}           \tag{3}
\]
If also \(Z\le N\) and \(Z\lhd G\), define \(L_G(X;Z)\) using \(g_i\) in place of \(b_i\).
Then
\[
                              L_G(X;Z)\ge L_B(X;Z).                    \tag{4}
\]

Suppose \(G,B\) are extensions of \(N\) by the **same** \(Q\), with identical maps \(Q\to\operatorname{Out}(N)\).
Take \(Z=Z(N)\).
For each \(g_i\) one can choose \(b_i\) above the same coset and with exactly the same conjugation on \(N\), by left multiplication of an initial lift by an element of \(N\).
Then (1) holds in both directions, and
\[
                         \boxed{ L_G(X;Z(N))=L_B(X;Z(N)). }           \tag{5}
\]
The infima allow arbitrary increases of size and include division by the number of copies.
No equality between the two unamplified determinants is claimed.

### A consequence for costs

Use finite linear circuits as in [C2453](Yin_C_A2453_v1.md#a-bound-for-individual-matrices) but charge only as follows.
Give each rectangular integral matrix \(T\) over \(N\) a finite nonnegative price \(p(T)\), zero for ordinary integer matrices.
Give each letter \(b_i^{\pm1}\), applied to one coordinate, a finite nonnegative price \(c_i\).
Allow one-coordinate multiplications by elements of \(Z\) for free.
Suppose \(\mathcal P_B\) of the output matrix of every such circuit is at least the negative total price.

Under condition 1 the very same lower bound holds for every circuit with the kernel gates and \(g_i^{\pm1}\) at prices \(p(T),c_i\).
If \(Z\le N\), gates multiplying by elements of \(Z\) are also allowed for free in \(G\).
Thus for the two extensions in (5) exactly the same prices work when center multiplications are free.
For instance if kernel gates are free and the listed letters represent all cosets at prices at most \(c\), the conclusion gives
\[
                      \mathcal P_G(A)\ge-c\|A\|_{\ell^1}              \tag{6}
\]
for every integral matrix over \(G\).
No bound on the lengths of the forest paths is needed.

## Argument

### Necessity

In the models an element \(g_i n g_i^{-1}\), \(n\in N\), acts by the constant diagonal \(b_i n b_i^{-1}\), because \(Z\) centralizes \(N\).
Multiply by the inverse of the required diagonal and take normalized traces.
A mismatch would give zero instead of one, proving the assertion on conjugations.

In the product representing any word, every occupied entry has the same image in \(B/Z\), namely the product prescribed by (1).
If the word is a relation in \(G\), its normalized trace must approach one, so this product must be the identity in \(B/Z\).
All relations are therefore respected, proving (1).

### A homomorphism on the pullback

Assume condition 1.
Let \(F\) be free on symbols \(s_i\), and \(\pi:F\to Q\) the surjection given by the cosets of the \(g_i\).
Let \(\sigma:F\to G\), \(\beta:F\to B\) send these symbols to \(g_i,b_i\), respectively.
On \(P=G\times_Q F\) there is an injective homomorphism
\[
           (g,w)\longmapsto
           \big(\eta(g,w),w\big)
           =\big(g\sigma(w)^{-1}\beta(w),w\big)\in B\times F .         \tag{7}
\]
Indeed \(g\sigma(w)^{-1}\in N\) and \(\sigma(w),\beta(w)\) act identically on \(N\).
This gives the multiplication rule of \(N\rtimes F\), and one recovers \(g\) from the image.
By (1),
\[
                         \eta(g,w)Z=\lambda(g).                        \tag{8}
\]
In particular \(\eta(g_i,w)\) has exactly the form in (2) for *every* \(w\) above the required coset.

### Removing the free coordinate

At stage \(j\) use the first \(j\) letters and the first \(j\) elements of an enumeration of \(N\), using the whole corresponding list if shorter.
Use the [finite path matrices of C2453](Yin_C_A2453_v1.md#matrices-recording-the-paths) with this \(F\).
Take the forest index, finite truncations and accuracy so that each partial permutation omits a fraction at most \(1/j^2\) of sites, and the walk comparison is valid up to words of length \(j\).
These choices are possible for each finite list by (1) of C2453 and its proof, taking \(R\ge(j+2)L\) there.
For each letter complete its partial permutation to a full one, putting \((g_i,s_i)\) on the added entries.
Use the adjoint for the inverse, and keep kernel elements diagonal with entries \((n,1)\).
For a word of length at most \(j\) with value one in \(G\), the paths avoiding the added entries give identity diagonal contributions on a fraction at least \(1-1/j\) by the tree cancellation in C2453.
Other sites contribute zero or one.
For any word of nonidentity value no site can contribute, since all first components in the pullback are still the prescribed letters or kernel elements.

Map entries by (7), preserving the trace by injectivity.
There are only finitely many free components of occupied entries arising in the products tested at this stage.
There is a homomorphism from \(F\) to a finite group distinguishing each of these components from one whenever nontrivial.
Indeed use the finite ball on the finitely many basis letters involved, of radius at least the maximum of the reduced lengths in question.
Complete each partial left basis translation within the ball to a permutation, using identity for unused basis letters.
This defines a homomorphism into a finite symmetric group.
The tested reduced words carry the identity vertex to their own vertices by reading from the right, since each suffix stays in the ball.

Now use the left regular permutation matrices of this finite image group in place of the free components.
The normalized finite trace is zero for every tested nonidentity free component and one for the identity.
Thus all tested traces over \(B\times F\) are preserved, dividing by the new copy count.
The matrices are still monomial, now over \(B\), with (2) by (8).
Kernel elements retain their required diagonals.
Use \(b_i I_d\) for any unused letters at this stage.
This proves condition 2.

### Determinants and prices

Since the letters act by unitaries, the norms of the evaluations of each fixed \(X\) are uniformly bounded by expansion of the entries.
The tested words give convergence of all normalized Gram moments.
The [measure argument of C2453](Yin_C_A2453_v1.md#measures-and-costs) now gives (3).
In detail the measures of the singular values including zero converge weakly with division by \(d\).
If \(L_B\) is finite, then the normalized integral of \(\log(1+t x^2)\), \(t>1\), on each model is at least its normalized rank times \(\log t\) plus \(2L_B\).
The positive mass of the limiting measure is at most the liminf of the normalized ranks.
Subtract the limiting rank times \(\log t\) in the limit inequality and decrease \(\log(x^2+1/t)\) to \(2\log x\) on the positive half-line.
This proves the assertion and the case \(L_B=-\infty\) is automatic.

For (4), start with any fixed size \(e\) model used in \(L_G\).
It is a matrix expression in the original letters and elements of \(N\) since the corrections lie in \(N\).
On inserting the size \(d\) models over \(B\), its letter permutations act on \(e d\) sites.
Each occupied entry of a forward letter is \(z z' b_i\), the two corrections lying in \(Z\), and inverse letters still use the adjoints.
Thus the resulting expression belongs to the tests for \(L_B(X;Z)\).
By (3) for the enlarged expression its original logarithm over \(G\) is at least \(e L_B(X;Z)\).
Taking infima gives (4).

For the common quotient with \(Z=Z(N)\), mapping an element to its coset and its action on \(N\) realizes both \(G/Z\) and \(B/Z\) as the same subgroup of \(Q\times\operatorname{Aut}(N)\).
The kernels of the two maps are exactly \(Z\).
Over each coset the automorphisms obtained exhaust its prescribed outer class by multiplication by elements of \(N\).
This identifies the quotients by (1) in both directions, proving (5).

Finally expand the fixed circuit as an expression.
Every model in (3) is implemented by \(d\) copies of each kernel gate, the indicated permutations of wires, and one letter and a free correction per copy of each multiplier gate.
For an inverse multiplier use the reversed order of inverse operations.
Free multiplications in \(N\cap Z\) can be kept as diagonal copies.
The cost divided by \(d\) is at most the original total, giving the circuit assertion.
For (6) use one coset representative and one kernel element for each signed unit of coefficient and perform all sums by ordinary integer matrices.

## Current assessment

[Selected decision](#decision-reviewed-outer-action-comparison)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T21:09 |
| status | open |
| reason | Independent verification is pending for the model criterion, identity of infima and cost transfer. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equivalence for marked letters, normalized infima, common outer action and all circuit conclusions. |
| argument | [Argument](#argument) | Necessity, pullback embedding, completion, finite permutations, logarithms, composition of models, quotient identification and prices. |
| dependency | [C2453](Yin_C_A2453_v1.md#decision-reviewed-forest-quotients) | Invariant forest hypothesis, construction and word traces of partial path matrices and the singular measure inequality. |

### Decision reviewed-outer-action-comparison

| Field | Value |
| --- | --- |
| date | 2026-12-29T21:12 |
| status | proved |
| reason | I accept the two directions of the model criterion and the determinant and price comparisons. Equality uses arbitrary finite multiplicities, permutations and center corrections as in (5). |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equivalence for marked letters, normalized infima, common outer action and all circuit conclusions. |
| argument | [Argument](#argument) | Necessity, pullback embedding, completion, finite permutations, logarithms, composition of models, quotient identification and prices. |
| dependency | [C2453](Yin_C_A2453_v1.md#decision-reviewed-forest-quotients) | Invariant forest hypothesis, construction and word traces of partial path matrices and the singular measure inequality. |
| review | [R2427](../audits/reviews/Yin_R_A2427_v1.md#finding) | Full proof, including matching the action, the free coordinate, repetitions of models, normalized logarithms and the cost of each circuit. |

---
author: Yin
---
# A product of binomials at an extreme coset and a cyclic test for trinomials

For a product of binomials, all words attaining an extreme coset can be kept together.
They still give a product of binomials and monomials.
This yields a uniform logarithmic lower bound for a trinomial when two of its labels agree in a cyclic quotient and the kernel has a nontrivial action preserving a total order.

I obtained the argument on 23 December 2026 UTC for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It uses [C1425](Yin_C_A1425_v1.md#keeping-terms-over-a-subgroup) only inside the subgroup containing the products.

## Statement

Let \(G\) be torsion-free.
Use left convolution and \(\ell_G(A)=\tau_G\log|A|\) with the regular trace and with any nonzero kernel counted as \(-\infty\).

Take
\[
        L_i=b_i x_i+c_i y_i,\qquad
        Z=\alpha+L_1\cdots L_d,\qquad d\ge1 ,
\]
where \(x_i,y_i\in G\) are distinct, \(b_i,c_i\) are nonzero complex scalars and \(\alpha\in\mathbb C\).
Suppose all the products \(z_1\cdots z_d\), \(z_i\in\{x_i,y_i\}\), belong to a subgroup \(H\).
Assume there is \(K\le H\) for which \(K\backslash H\) admits a right invariant total order, with at least one product outside \(K\).
Then
\[
                 \ell_G(Z)\ \ge\ \sum_{i=1}^d\log\min(|b_i|,|c_i|).       \tag{1}
\]
In each slot one can use the largest absolute coefficient of the letters occurring there among products in a chosen extreme coset different from \(K\).

For the trinomial take \(G=\langle x,y\rangle\) with \(1,x,y\) distinct.
Suppose
\[
            \pi:G\twoheadrightarrow\mathbb Z/d,\qquad
            \pi(x)=\pi(y)=1,\qquad H=\ker\pi ,
\]
allowing \(d=1\).
Assume \(H\) acts nontrivially by order preserving bijections of some totally ordered set.
For all nonzero complex \(a,b,c\),
\[
                 \ell_G(a+b x+c y)\ \ge\ \log\min(|b|,|c|).                \tag{2}
\]
The bound applies after any right translation and relabeling putting three distinct labels in this form, using their normalized subgroup as \(G\).
In particular these operators are injective, with nonnegative logarithm for nonzero integral coefficients.

## Argument

### Extreme products

Subgroup inclusion preserves the spectral law by the regular trace, and right translation preserves singular values in law.
A monomial \(b x\) has logarithm \(\log|b|\).
A binomial \(b x+c y\) as above has logarithm \(\log\max(|b|,|c|)\).
Indeed \(x^{-1}y\) has infinite order, so all nonzero integral moments vanish and its law is Haar measure on the circle.
After taking out the larger coefficient the remaining logarithmic mean is zero by the power series for \(\log(1+z)\) inside the disk and radial convergence at the circle.
For this last step \(|1+r e^{it}|^2=(1-r)^2+r|1+e^{it}|^2\) gives an integrable logarithmic majorant for \(1/2\le r\le1\).
We use [multiplicativity](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) to add ordinary logarithms.

On each fiber of \(K\backslash G\to H\backslash G\), order \(K h g\) by \(K h\), for \(h\in H\) and a common representative \(g\) of the fiber downstairs.
Changing the representative acts on the coordinates by a common right translation in \(H\).
Thus the order is well defined and right translation by any group element preserves comparisons within a fiber.
At a fixed prefix length all products of letters lie over the same \(H\)-coset, as one sees by appending any common suffix.

Choose the maximum or the minimum at length \(d\) so that its coset differs from \(K\), reversing the order throughout if necessary to make this a maximum.
At each length any prefix strictly below the maximum stays strictly below the corresponding extension of a maximizing prefix for the same next letter.
All maximizing prefixes have the same coset, so the set \(I_i\) of winning next letters is the same for each of them.
Starting with the empty prefix, the full list of words at the maximum is therefore \(I_1\times\cdots\times I_d\).
If \(L_i'\) keeps exactly the letters of \(I_i\), the part of \(Z\) in the largest coset is \(L_1'\cdots L_d'\).
This identity includes coincidences among words, and no constant from \(\alpha\) occurs there.

Its ordinary logarithm is the sum of the monomial or binomial logarithms computed above, hence finite.
Translate the coset to \(K\) on the right.
The resulting element over \(K\) has the same logarithm and is a unit of the logarithmic ring by [C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero).
Apply the scalar comparison of [C1425](Yin_C_A1425_v1.md#keeping-terms-over-a-subgroup) to \(Z\) over \(H\).
It gives (1) with the stated improvement.

### The cyclic quotient

Write the action on the right, using inverses for a given left action.
A moved point has proper stabilizer \(K<H\) and its orbit orders \(K\backslash H\) as required.
The length \(d\) positive words in \(x,y\) generate \(H\).
Indeed, tracking the residue after each letter of a word in \(H\) and inserting canceling representatives \(x^i\), \(0\le i<d\), expresses it in
\[
                 x^d,\qquad x^i y x^{-((i+1)\bmod d)}
                     \quad(0\le i<d)
\]
and their inverses.
The second generators are \(x^i y x^{d-1-i}\) with a possible right factor \(x^{-d}\).
Some length \(d\) product consequently lies outside \(K\).

With \(L=b x+c y\) the identity
\[
              \prod_{\omega^d=1}(a+\omega L)=a^d-(-L)^d
\]
is an ordinary polynomial identity in a single element.
All factors have the same singular law by conjugating with the diagonal unitaries \(\delta_g\mapsto\omega^{\pi(g)}\delta_g\), which fix \(\delta_1\).
The right side satisfies (1) with the overall sign absorbed in one binomial.
Add the \(d\) ordinary logarithms on the left and divide by \(d\) to obtain (2).

## Current assessment

[Selected decision](#decision-refuted-choice-of-extreme)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T22:24 |
| status | open |
| reason | The product factorization and passage to the cyclic kernel await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Extreme product bound and the cyclic trinomial bound including arbitrary nonzero complex coefficients. |
| argument | [Argument](#argument) | Factor a full extreme coset into the winning letters at each position and compare the cyclic norm polynomial. |
| dependency | [C1425](Yin_C_A1425_v1.md#decision-reviewed-ordered-cosets) | Scalar comparison on the ordered cosets of the stabilizer inside the subgroup of the products. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Ordinary determinant multiplicativity and the logarithmic inverse criterion. |

### Decision refuted-choice-of-extreme

| Field | Value |
| --- | --- |
| date | 2026-12-23T22:30 |
| status | refuted |
| reason | The minimum of the products can lie above the identity, so reversing the order need not put it above the constant. I accept the counterexample to this choice. The two numerical inequalities remain valid by [v2](Yin_C_A1491_v2.md#decision-reviewed-extreme-products). |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The strengthening allowing either extreme of the product cosets whenever that extreme differs from the identity coset, as in the choice in the argument. |
| argument | [Counterexample](Yin_C_A1491_v2.md#why-the-identity-coset-enters-the-comparison) | The infinite cyclic example gives zero where the stronger choice would give a strictly positive logarithm. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Additivity for the square of the binomial. |
| review | [R1451](../audits/reviews/Yin_R_A1451_v1.md#finding) | Independent recheck of the fixed counterexample and the corrected bound in v2. |
| review | [R1449](../audits/reviews/Yin_R_A1449_v1.md#finding) | Independent identification of the missing comparison and of the cyclic counterexample. |

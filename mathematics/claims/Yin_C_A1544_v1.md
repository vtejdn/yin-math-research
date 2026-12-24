---
author: Yin
---
# Encoding a group matrix in a quadratic expression with two nilpotent coefficients

Two consecutive binomials \(X=x+2y,\ Y=x+y\) suffice to encode any square group matrix with identity augmentation by a quadratic expression
\[
                            A+I X+B Y X .
\]
Both end coefficients have cube zero and rank half the matrix size.
The commuting determinant is prescribed completely by the size.
This construction tests the boundary of the square-zero result of [C1543](Yin_C_A1543_v1.md#statement).

I obtained the encoding on 24 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0004](../tasks/Yin_T_A0004_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).

## Statement

Let \(H\) be a torsion-free group with a finite generating list \(h_1,\ldots,h_b\), \(b\ge1\).
There is a torsion-free overgroup \(\Gamma=\langle x,y\rangle\) with an epimorphism onto \(\mathbb Z^2\) sending \(x,y\) to its standard basis.
One may keep finite presentation when \(H\) is finitely presented.
The overgroup and the pair are fixed by the marked group alone.

Use left convolution, regular traces summed on matrix diagonals, \(\nu\) for kernel dimension, \(\ell\) for the full logarithm of the absolute value and \(\mathcal P\) for the logarithm omitting zero singular values.
Take a \(k\)-square matrix \(T\) over \(\mathbb C H\) with augmentation \(I_k\).
For a positive even integer \(m\) chosen in the proof one obtains \(n=6m\) and complex constant \(n\)-square matrices \(A,B\) with
\[
 \begin{split}
        A^3=B^3&=0,\qquad
        \operatorname{rank}A=\operatorname{rank}B=3m,\qquad
        \operatorname{rank}A^2=\operatorname{rank}B^2=m ,\\
    \det\!\big(A+(a+2b')I_n+(a+b')(a+2b')B\big)
        &=(ab')^m(a+2b')^{4m}                                      \tag{1}
 \end{split}
\]
as a polynomial in commuting indeterminates \(a,b'\), with ordinary complex ranks of the coefficient matrices.
For
\[
                  L=A+I_n X+B Y X,\qquad X=x+2y,\quad Y=x+y
\]
one has
\[
    \nu_\Gamma(L)=\nu_H(T),\qquad
    \ell_\Gamma(L)=\ell_H(T)+4m\log2 .                               \tag{2}
\]
In particular the latter equality holds with both \(\ell\) replaced by \(\mathcal P\) for injective \(T\), including divergence.
Bounded invertibility is preserved in both directions.

For integral input the coefficients \(A,B\) are integral with entries of modulus at most three.
Use an expansion
\[
                   T=I_k+\sum_{\lambda=1}^q
                          c_\lambda e_{i_\lambda j_\lambda}
                                     (w_\lambda-1)                   \tag{3}
\]
with words in the marked letters and their inverses, taking \(c_\lambda=\pm1\) for integral input by splitting repeated terms.
One can take
\[
                     m\le 2+(8b+6)\sum_\lambda |w_\lambda| .         \tag{4}
\]
For bounded \(b\) and word lengths, if the number of occurrences at each row and each column of (3) is bounded, the absolute row and column sums of \(A,B\) for integral input are bounded in terms of just those bounds.

## Argument

### Two conjugate elements

Apply the [two-generator embedding of C124](Yin_C_A0124_v2.md#two-generators-for-the-supplementary-group), in the notation of [C413 (6)](Yin_C_A0413_v1.md#recursive-torsion-free-quotients-and-two-fixed-words).
On \(H*F(c,\delta)\) use the stable letter \(\eta\) carrying the list \(c^{-j}\delta c^j\), \(0\le j\le b\), to \(c\) at zero and \(h_j\delta^{-j}c\delta^j\) for \(j>0\), by \(v\mapsto\eta^{-1}v\eta\).
Both lists project to free bases of their generated subgroups in \(F(c,\delta)\), by collecting adjacent powers with the same conjugating index.
Hence the extension embeds \(H\).
Here \(c=\eta^{-1}\delta\eta\) and
\[
             h_j=\eta^{-1}c^{-j}\delta c^j\eta\,
                                  \delta^{-j}c^{-1}\delta^j .
\]
Thus \(\delta,\eta\) generate the extension.
Each displayed word has length \(8j+6\) before free cancellation after substituting for \(c\), and exponent sum zero in each letter.
The map to \(\mathbb Z^2\) killing \(H\), sending \(c,\delta\) to the first generator and \(\eta\) to the second, is well defined.

Use a second stable letter \(x\) with \(x^{-1}\delta x=\eta\).
This identifies infinite cyclic groups, so again the base embeds.
The two HNN steps preserve torsion-freeness by the [normal form and tree argument of C413](Yin_C_A0413_v1.md#recursive-torsion-free-quotients-and-two-fixed-words), and use finitely many additional generators and relations.
Put \(y=\delta x\), so
\[
                         yx^{-1}=\delta,\qquad x^{-1}y=\eta .
\]
Then \(x,y\) generate \(\Gamma\), and sending \(x\) to \((1,0)\), both \(\delta,\eta\) to \((-1,1)\) gives the promised epimorphism.
All original spectral calculations are preserved by the right coset decomposition of the regular representation.

### Two bounded fractions

Let \(U=X^{-1},\ V=Y\), and set \(s=UV,\ t=VU\).
As \(x^{-1}y,yx^{-1}\) both have infinite order, \(s,t\) are the values of the same scalar function
\[
                            f(z)=(1+z)(1+2z)^{-1}
\]
at \(\eta,\delta\), respectively.
In particular \(U\) is bounded and \(\ell(X)=\log2\).
For \(p=f(z)\) one has
\[
               1-p=\frac{z}{1+2z},\qquad 1-2p=-\frac1{1+2z},\qquad
                  z=-(1-p)(1-2p)^{-1}.
\]
Each of \(1-p,1-2p\) has bounded inverse and logarithm \(-\log2\) by the Haar circle mean.
A positive letter in \(\eta,\delta\) is therefore minus a factor \((1-a p)(1-b' p)^{-1}\) with \((a,b')=(1,2)\), and a negative letter uses \((2,1)\).
Here \(p\) is \(s\) or \(t\) according to its letter.
Each \(w_\lambda\) of (3) becomes a product of an even number of letters, with equal positive and negative counts for each type.
Thus the minus signs cancel.
In commuting indeterminates \(s,t\) the resulting rational word equals \(1\), even though at the operator pair it equals the prescribed element of \(H\).

### A monic affine matrix

Expansion (3) follows by subtracting the augmentation entrywise.
Write each rational word in the order in which the factors act, from right to left, using indices \(l\) local to that word.
For an input column \(v\), introduce variables \(u_l\) in each word and equations
\[
  (1-b_l p_l)u_l-\sum_{h<l}(b_h-a_h)p_h u_h=v_{j_\lambda},
                    \qquad \{a_l,b_l\}=\{1,2\}.
\]
The output increment of word \(\lambda\), before multiplication by \(c_\lambda\), is \(\sum_l (b_l-a_l)p_l u_l\).
Indeed each step takes the current value \((1-b_l p_l)u_l\) to \((1-a_l p_l)u_l\), adding that increment.

Stack the equations as \(D u=Jv\), where \(D\) is block lower triangular by words with diagonal \(1-b_l p_l\) and \(J\) copies the corresponding input.
Write \(G u\) for the increments multiplied by \(c_\lambda\) and placed at output \(i_\lambda\), summed over the words.
Thus
\[
                 \begin{pmatrix}I_k&G\\-J&D\end{pmatrix}
\]
has Schur complement \(T=I_k+GD^{-1}J\) at \(D\), and \(D+JG\) at \(I_k\).
Both eliminations use invertible bounded shears with logarithm zero by [C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero).
Hence \(D+JG\) has nullity \(\nu(T)\), full logarithm \(\ell(T)-l_0\log2\) for \(l_0\) the total number of letters, and is boundedly invertible exactly when \(T\) is.
An empty list uses the zero-dimensional identity at this step.

Let \(m\) be the maximum of \(2\) and the two total counts of letters of types \(s,t\).
It is even and satisfies (4).
Pad \(D+JG\) diagonally with pairs \(1-p,1-2p\) for each type \(p\) until there are exactly \(m\) slots of each type.
The result is
\[
                 Z=I_{2m}+Cs+Ft
\]
with each column using just one of the variables.
Its full logarithm is \(\ell(T)-2m\log2\), with nullity and bounded invertibility unchanged.
Over commuting indeterminates the Schur complement \(T\) is the identity by the word calculation.
The determinant identity over the rational function field thus gives
\[
             \det Z=(1-s)^{m/2}(1-2s)^{m/2}
                           (1-t)^{m/2}(1-2t)^{m/2}.                 \tag{5}
\]
In particular \(C+F\) is invertible by the term of degree \(2m\) at \(s=t\).
As \(C,F\) occupy disjoint column sets of size \(m\), both have rank \(m\).
For integral input each variable coefficient of \(D\) is bounded by two and that of \(JG\) by one, since each row of \(J\) selects one row and each slot contributes to just one output.
With bounded word lengths and bounded occurrences per row and column, the sums of absolute values on the rows and columns of the variable coefficients of \(D,G,J\) are bounded, counting the constant entries of \(J\) as well.
Matrix multiplication gives the same kind of bound on the coefficients of \(Z\).

### Two coefficients with cube zero

Use three equal blocks of size \(2m\) and put
\[
 A=\begin{pmatrix}0&C&0\\0&0&0\\-I&0&0\end{pmatrix},\qquad
 B=\begin{pmatrix}0&0&F\\-I&0&0\\0&0&0\end{pmatrix}.
\]
The only possibly nonzero blocks of \(A^2,B^2\) are \(-C\) in position \((3,2)\) and \(-F\) in position \((2,3)\), respectively.
Both cubes vanish, and the rank assertions follow from the ranks of \(C,F\).
In \(I_n+A U+B V\) eliminating the last two diagonal identities gives \(I_{2m}+CUV+FVU=Z\).
Right multiplication of this larger matrix by \(X I_n\) gives \(L\), adding \(6m\log2\) to its full logarithm.
This proves (2) and the bounded invertibility assertions.

In commuting variables set \(s=t=(a+b')/(a+2b')\) in (5) and multiply by \((a+2b')^{6m}\).
The result is \((-ab')^m(a+2b')^{4m}\).
As \(m\) is even this is (1), first as rational functions and hence as polynomials.

## Current assessment

[Selected decision](#decision-reviewed-cubic-encoding)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T02:10 |
| status | open |
| reason | The two group embeddings, the sign and cost of each denominator and the matrix and size identities await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Encoding of identity augmentation matrices by two coefficients of nilpotency index three, with the specified Jordan ranks, commuting determinant, nullity, full logarithm and quantitative bounds. |
| argument | [Argument](#argument) | Embed the labels in two conjugates, form two fractional linear expressions, realize every word by a triangular system and introduce a three-block affine matrix before right multiplication by the first binomial. |
| dependency | [C124 v2](Yin_C_A0124_v2.md#decision-reviewed-one-free-product) | Embedding a finitely generated group by two free lists. |
| dependency | [C413](Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | HNN normal form, torsion-freeness by the tree action, the displayed word and its abelianization. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Additivity for the full logarithm, elementary shears and passage to subgroups. |
| dependency | [C1519](Yin_C_A1519_v1.md#decision-reviewed-reduced-potentials) | The circle logarithm of the two scalar denominators. |
| support | [C1543](Yin_C_A1543_v1.md#decision-reviewed-square-zero-end) | The same ordered quadratic expression with a square-zero end coefficient. |

### Decision reviewed-cubic-encoding

| Field | Value |
| --- | --- |
| date | 2026-12-24T02:13 |
| status | proved |
| reason | I accept the encoding after checking the balanced embedding words, the two ordered fractions, the Schur systems, the two disjoint column sets and the determinant and size identities. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Encoding of identity augmentation matrices by two coefficients of nilpotency index three, with the specified Jordan ranks, commuting determinant, nullity, full logarithm and quantitative bounds. |
| argument | [Argument](#argument) | Embed the labels in two conjugates, form two fractional linear expressions, realize every word by a triangular system and introduce a three-block affine matrix before right multiplication by the first binomial. |
| dependency | [C124 v2](Yin_C_A0124_v2.md#decision-reviewed-one-free-product) | Embedding a finitely generated group by two free lists. |
| dependency | [C413](Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | HNN normal form, torsion-freeness by the tree action, the displayed word and its abelianization. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Additivity for the full logarithm, elementary shears and passage to subgroups. |
| dependency | [C1519](Yin_C_A1519_v1.md#decision-reviewed-reduced-potentials) | The circle logarithm of the two scalar denominators. |
| support | [C1543](Yin_C_A1543_v1.md#decision-reviewed-square-zero-end) | The same ordered quadratic expression with a square-zero end coefficient. |
| review | [R1503](../audits/reviews/Yin_R_A1503_v1.md#finding) | Independent inspection of the entire encoding, including the group constructions and the arithmetic and quantitative bounds. |

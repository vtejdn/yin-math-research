---
author: Yin
---

# A Chebyshev polynomial that is diagonal in the original coordinates

On 29 December 2026 UTC I continued [S49](../strategies/Yin_S_A0049.md#route) for Yin on [A0006](../tasks/Yin_T_A0006_v2.md#contract) and the ranks of [A0004](../tasks/Yin_T_A0004_v2.md#contract).
The interval hypothesis of [C2426](Yin_C_A2426_v1.md#statement) gives sparse observed powers for a two by two companion matrix.
The expansion of [C2040](Yin_C_A2040_v1.md#statement) then gives powers of group elements with fixed matrix coefficients.
The cosine identity at zero and the trace of its square leave just one direction on each coordinate.

## Statement

Write \(C_j(z+z^{-1})=z^j+z^{-j}\) for the integral polynomials with \(C_0=2,\ C_1(t)=t\) and \(C_{j+2}(t)=tC_{j+1}(t)-C_j(t)\), using \(C_{-j}=C_j\).
For every \(k\ge1\) there is a computable positive integer \(p(k)\) such that for every discrete group \(G\),
\[
 \begin{split}
   X=X^*\in M_k(\mathbb ZG),\quad\|X\|\le2
   \quad\Longrightarrow\quad
   C_{p(k)n}(X)=\operatorname{diag}_{1\le j\le k}
                    (g_j^n+g_j^{-n})\quad(n\in\mathbb Z)               \tag{1}
 \end{split}
\]
for some \(g_j\in G\).
The norm is in the left regular representation.
For a given \(X\) one can take a further multiple of the index to make every direction trivial or of infinite order.
The projection onto the sum of all eigenspaces of \(X\) is a coordinate projection.
It selects precisely the indices with \(g_j\) of finite order in (1).

There is also a simultaneous form.
Take commuting \(X_1,\ldots,X_s\) as in (1), and any finite family of matrices \(A\in M_k(\mathbb CG)\) commuting with all of them.
One can include the \(X_i\) in this family.
After replacing \(p(k)\) by a common multiple \(p\), write \(g_{ij}\) for the resulting direction of \(X_i\) at coordinate \(j\).
Then

* the \(g_{ij}\) at each \(j\) commute with each other and are trivial or of infinite order,
* for every label \(x\) of \(A_{jl}\), and every \(i\),
  \[
                          x^{-1}g_{ij}x=g_{il}^{\pm1}.                  \tag{2}
  \]

For torsion-free \(G\) a common \(p\) can be computed from \(k\) and an upper bound for the number of labels per entry in the family, independently of \(s\) and the number of matrices.

Partition the coordinates into connected components by joining \(j,l\) whenever such a label occurs, with the \(X_i\) included.
On each block, after conjugation by a diagonal matrix of group labels, the family is over \(\mathbb CK\) for a subgroup \(K\le G\) with a finitely generated abelian normal subgroup \(H=\langle h_1,\ldots,h_s\rangle\).
Conjugation on \(H\) acts by signs on the given list and each \(C_p(X_i)\) on that block is
\[
                        (h_i+h_i^{-1}) I.                              \tag{3}
\]
In particular these matrices are scalar over the center of \(\mathbb CK\).

## Argument

### Sparse observations of a companion

First treat a single \(X\), allowing the period to depend on the input.
Put
\[
                     V=\begin{pmatrix}X&-I\\I&0\end{pmatrix}.
\]
It is integrally invertible and \(V+V^{-1}=\operatorname{diag}(X,X)\).
For \(n\ge1\),
\[
 (V^2-I)V^{n-1}=V^{n+1}-V^{n-1}
             =\begin{pmatrix}
                  C_{n+1}(X)&-C_n(X)\\
                  C_n(X)&-C_{n-1}(X)
               \end{pmatrix}.                                        \tag{4}
\]
Check the first two indices and use the recurrence.
All four blocks have norm at most two by selfadjoint spectral calculus.
The sum of squared absolute group coefficients of each block is at most \(4k\) by the summed regular trace.
All coefficients are integers, so the support size in (4) is at most \(16k\).

Apply [C2040 (2), polynomial multiplier case](Yin_C_A2040_v1.md#statement) with \(V^2-I\), without an injectivity assumption on the multiplier.
Using the lower left block on the residue \(n-1\equiv-1\) modulo the period gives, on a tail,
\[
                  C_{pm}(X)=\sum_{g\in S} g^m B_g(m)                   \tag{5}
\]
for a finite list of directions, with each \(B_g(m)\) supported on a fixed finite set and having exponential polynomial coefficients with nonzero bases.
By passing to a multiple of \(p\) one can arrange that all finite-order directions become \(1\), and any directions in \(S\cup S^{-1}\) having equal powers at a common positive exponent become equal.
Indeed take a common multiple of the finite orders and one witnessing exponent for each such pair.
Combine equal directions.
Distinct directions now have distinct powers at every common positive exponent.

For different \(g,h\) the translated supports separate for all large \(m\), since \(g^m a=h^m b\) at two different indices for fixed \(a,b\) would give equal powers.
Consequently all coefficient sequences of the \(B_g(m)\) are eventually in a finite set of integers, by (5) and the bound on squared coefficients.
Each satisfies a constant coefficient recurrence, by applying enough factors of the forward shift minus each exponential base.
Hence it is eventually periodic, since two sufficiently long consecutive strings recur and determine all subsequent values.
Restrict to multiples of a common period and replace \(p\) and the directions accordingly.
Now (5) holds on a tail with fixed matrices \(B_g\in M_k(\mathbb ZG)\).

### The norm identity determines every coefficient

Write \(S_m=C_{pm}(X)\).
Substitute the new expansion into \(S_{m+1}+S_{m-1}=S_m S_1\) for large \(m\).
Separation, now including all the fixed products of labels in this equation, gives
\[
                        (g+g^{-1})B_g=B_g S_1.
\]
Thus the right side of (5) with constant coefficients satisfies the same recurrence for all integers \(m\).
Backward recurrence proves equality for all \(m\).
From \(S_m=S_{-m}\) and separation on \(S\cup S^{-1}\) we get \(B_g=B_{g^{-1}}\), allowing missing coefficients to be zero.
Let \(J\) contain one direction from each nontrivial inverse pair.
At \(m=0\) the identity gives
\[
              P=B_1/2=I-\sum_{g\in J} B_g\in M_k(\mathbb ZG).          \tag{6}
\]

The Cesàro means of \(S_m\) converge strongly to twice the spectral projection for \(S_1=2\), by spectral calculus on \([-2,2]\) and the geometric sum on the circle.
On the expansion side every nonidentity direction has infinite order, so its powers tend weakly to zero by testing first on finitely supported vectors.
Thus \(P\) is that orthogonal projection.
Every integral orthogonal projection is coordinate.
Each diagonal identity coefficient is an integer between zero and one and equals the squared norm of the projection of the corresponding coordinate basis vector at the group identity.
That vector is fixed or killed, and the same holds at every group label by right translation.

For the summed regular trace \(\mathrm t\) write \(\|B\|_2^2=\mathrm t(B^*B)\).
For all sufficiently large \(m\), separation and the identity \(S_m^2=2I+S_{2m}\) give
\[
           4\mathrm t(P)+2\sum_{g\in J}\|B_g\|_2^2
               =\mathrm t(S_m^2)=2k+2\mathrm t(P).
\]
Here the trace of each nontrivial moving term in \(S_{2m}\) eventually vanishes by finite support.
By (6) the integral coefficients of the \(B_g\) sum to \(I-P\), and their squared sum is exactly \(k-\mathrm t(P)\).
At each diagonal identity position of \(I-P\) carrying a one the squared sum must be at least one.
Equality forces just one coefficient there, equal to one, and zero coefficients at all other positions.
Consequently \(S_m\) has form (1), with direction \(1\) on \(P\).

The projection onto the sum of eigenspaces, taking the closed span, is the same for \(X\) and for \(C_p(X)\) since \(C_p\) has finite fibers.
The latter projection is coordinate by (1).
An infinite-order label has Haar spectral law and its sum with its inverse has no atoms, while a finite-order label gives only point spectrum.
This argument applies to every period satisfying (1), before or after taking multiples.

### Computing a uniform index

There are finitely many integral templates to test for each \(k\).
Indeed the sum of the squares of all coefficients of \(X\) is at most \(4k\), so its coefficient sum in absolute value is at most \(4k\).
Use at most \(4k\) independent symbols for group labels and finite lists of signed matrix units times these symbols.
Each actual input is obtained in a quotient of the free group on these symbols.
Passing to the subgroup they generate preserves the norm by the decomposition over right cosets.

Here are details of a terminating search which needs no word problem oracle.
Encode a marked quotient by the binary answers to membership of all words in its normal subgroup, in an effective enumeration.
Enumerate finite forbidden patterns for these answers.
First exclude every witnessed failure of identity membership, closure under products and inverses, and normality.
Next exclude patterns certifying \(X\ne X^*\) or \(\|X\|>2\).
A violation of the norm bound is witnessed on a finitely supported vector with rational real and imaginary parts by density.
All these tests, including collection of equal group labels for the norms of the vector and its image, use only finitely many word decisions.
Finally enumerate as exclusions every pattern witnessing
\[
                   C_p(X)=\operatorname{diag}_j(g_j+g_j^{-1})
\]
for a positive \(p\) and a tuple of words.
This suffices for (1) by polynomial composition.
All these exclusions are enumerable by finite calculations on words and the binary answers.
Every full binary sequence is excluded by one of the patterns, by the result just proved applied in the marked quotient itself.

A finite list covering all binary sequences can be recognized by testing all assignments on the finitely many positions mentioned.
Such a list must occur, since otherwise a diagonal subsequence of assignments avoiding longer and longer initial lists would give an unexcluded sequence.
Take for \(p(k)\) a common positive multiple of all successful polynomial indices in the finite covers of the templates.
The identity \(C_a(C_p(t))=C_{ap}(t)\) proves the uniform assertion.
This computation does not bound the orders of torsion labels across groups.

### Transport of the directions

Start with that uniform index for all \(X_i\).
Take a common multiple killing all the finite-order directions of the given tuple, a step vacuous in a torsion-free group.
For \(a=A_{jl}\) and the two directions \(g,h\) of \(X_i\) at \(j,l\), commutation gives
\[
             (g^n+g^{-n})a=a(h^n+h^{-n})\qquad(n\ge1).
\]
Fix a label \(x\) of \(a\), and bound the number of labels in \(a\) by \(b\ge1\).
If \(g\) has infinite order the term at \(g^n x\) survives on the left except at most \(b\) indices, since a collision would require \(g^{2n}x\) to be in the support of \(a\).
If \(g=1\) it always survives.
Among \(1\le n\le3b+1\) we therefore have more than \(2b\) equalities \(g^n x=y h^{\pm n}\) for labels \(y\) of \(a\).
Two use the same \(y\) and sign.
Subtracting the exponents gives \(x^{-1}g^r x=h^{\pm r}\) for some \(1\le r\le3b\).

Use \(b\ge2\) large enough for the family including the \(X_i\), and apply the same argument also with \(a\) a diagonal entry of each current \(C_p(X_i)\).
Here \(p\) denotes the index after killing the finite orders.
Taking \(q=\operatorname{lcm}(1,\ldots,3b)\) gives the transport identity for all \(q\)-th powers.
At any coordinate, each original direction conjugates every other \(q\)-th power to itself or its inverse, so its square commutes with that power.
Replacing the directions by their \(2q\)-th powers proves both requirements.

Finally in each connected component choose a base coordinate and a word \(w_j\) along a path from the base to \(j\), using inverse labels for reversed edges and \(1\) at the base.
Then \(w_j g_{ij}w_j^{-1}=h_i^{\pm1}\), with \(h_i\) the base direction.
Conjugate by \(\operatorname{diag}_j w_j\) on the left and its inverse on the right.
The new labels \(w_j x w_l^{-1}\) normalize the abelian subgroup \(H\) and act by signs by (2).
Together with \(H\) they generate a subgroup \(K\) with all the asserted properties.

## Current assessment

[Selected decision](#decision-reviewed-cosine-coordinates)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T19:57 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform diagonal form, atomic coordinates and simultaneous transport, including the dependence on torsion. |
| argument | [Argument](#argument) | Companion observations, separation, the norm identity, finite covers and the simultaneous coordinate change. |
| dependency | [C2040](Yin_C_A2040_v1.md#decision-reviewed-commuting-multiplier) | Expansion with the original polynomial multiplier in (4), including singular multipliers. |
| support | [C2426](Yin_C_A2426_v1.md#decision-reviewed-torus-laws) | Interval law motivating a formula in the original group coordinates. |

### Decision reviewed-cosine-coordinates

| Field | Value |
| --- | --- |
| date | 2026-12-29T20:01 |
| status | proved |
| reason | Separation makes the moving coefficients periodic, and the cosine norm identity forces the original coordinate form. I accept the entire statement after R2406, with a uniform index for the first formula and the stated hypotheses for uniform transport. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform diagonal form, atomic coordinates and simultaneous transport, including the dependence on torsion. |
| argument | [Argument](#argument) | Companion observations, separation, the norm identity, finite covers and the simultaneous coordinate change. |
| dependency | [C2040](Yin_C_A2040_v1.md#decision-reviewed-commuting-multiplier) | Expansion with the original polynomial multiplier in (4), including singular multipliers. |
| support | [C2426](Yin_C_A2426_v1.md#decision-reviewed-torus-laws) | Interval law motivating a formula in the original group coordinates. |
| review | [R2406](../audits/reviews/Yin_R_A2406_v1.md#finding) | Independent inspection of the three formulas, the atomic projection and both uniformity claims. |

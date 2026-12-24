---
author: Yin
---
# An ordered matrix on a fixed square of exponents

Every group matrix with identity augmentation on a finitely generated torsion-free group admits an exact encoding by a matrix on the ordered products \(u^i v^j\), with \(-2\le i,j\le2\).
The two generators have independent heights, and no nonzero powers commute.
Even the commuting determinant is one and both coordinate restrictions of the polynomial matrix are identities.
Only the matrix size and the coefficients need grow.

I obtained the construction on 24 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0004](../tasks/Yin_T_A0004_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).
It changes the two-generator embedding in [C1544](Yin_C_A1544_v1.md#two-conjugate-elements) to control every prefix of every word.

## Statement

Take a torsion-free group \(H\) with a finite generating list \(h_1,\ldots,h_b\), \(b\ge1\).
There is a torsion-free overgroup \(G=\langle u,v\rangle\) fixed by this marked group, finitely presented if \(H\) is, with
\[
  G\twoheadrightarrow\mathbb Z^2,\quad u\mapsto(1,0),\quad v\mapsto(0,1),
              \qquad [u^k,v^j]\ne1\quad(kj\ne0).
\]
Use regular traces summed on matrix diagonals, \(\nu\) for kernel dimension and \(\ell\) for the full logarithmic determinant.
For every square matrix of identity augmentation
\[
 T=I+\sum_{\lambda=1}^q c_\lambda e_{i_\lambda j_\lambda}(w_\lambda-1)
                         \quad\text{over }\mathbb C H
\]
with words in the marked letters and their inverses there is a square Laurent polynomial matrix
\[
  W(a,d)=\sum_{-2\le i,j\le2} W_{ij}a^i d^j,\qquad
          W(a,1)=W(1,d)=I,\qquad \det W(a,d)=1                       \tag{1}
\]
over commuting variables.
Put \(Z=\sum W_{ij}u^i v^j\).
Then
\[
               \nu_G(Z)=\nu_H(T),\qquad \ell_G(Z)=\ell_H(T).         \tag{2}
\]
Bounded invertibility is equivalent, and for injective inputs the logarithms omitting zero agree as well.

Let
\[
                       N=\max\{1,(16b+6)\sum_\lambda |w_\lambda|\}.
\]
The size of \(W\) is at most \(N\).
For integral input take each \(c_\lambda=\pm1\), splitting repetitions.
Then \(W\) has integral coefficients with total absolute coefficient sum at most \(N+16N^3\).
The same bound works for Gaussian integers with unit coefficients in the expansion.

## Argument

### Bounded coordinate ranges

Start with \(H*F(c,v)\) and set \(f=c^{-1}v\).
Use the stable letter \(u\) carrying the first list below to the second by \(x\mapsto u^{-1}xu\),
\[
   v,\quad f^{-i}v f^i\ (1\le i\le b),
       \qquad\longmapsto\qquad
   c,\quad h_i f^{-i}c f^i\ (1\le i\le b).
\]
Both lists project to free bases of their generated subgroups in \(F(c,v)\).
Indeed \(f,v\) and \(f,c\) are each free bases of that free group, and collecting consecutive powers at the same conjugating index proves the assertion.
Thus \(H\) embeds by HNN normal form, torsion-freeness follows by the tree fixed point argument and finite presentation is preserved, as in [C413](Yin_C_A0413_v1.md#recursive-torsion-free-quotients-and-two-fixed-words).
The relations give
\[
  c=u^{-1}v u,\qquad
  h_i=u^{-1}f^{-i}v f^i u\, f^{-i} c^{-1} f^i .                      \tag{3}
\]
They also give the specified height map by sending \(c\) to the image of \(v\) and killing \(H\).
For \(j\ne0\), \(u^{-1}v^j u=c^j\ne v^j\).
The element \(c^j\) is outside the first associated subgroup, as seen by killing \(H,v\) and mapping \(f\) to \(1\) in \(\mathbb Z\).
Thus for \(k\ge2\) the word \(u^{-(k-1)}c^j u^{k-1}\) is reduced and cannot equal \(v^j\).
This also excludes commuting for negative \(k\).

After substituting for \(c,f\), (3) has length \(16i+6\) before any cancellation and total height zero.
Each prefix has first coordinate in \([-2,0]\) and second coordinate in \([-1,1]\).
Indeed \(c^{\pm1}\) temporarily lowers the first coordinate by one, and each \(f\) or \(f^{-1}\) lowers the second coordinate by one before restoring it.
The four runs of powers of \(f\) start at second coordinates \(0,1,1,0\).
The same boxes hold on reversing and inverting a loop and on concatenating loops.
Reading a word in action order, from right to left, therefore puts the two partial sums in \([0,2]\) and \([-1,1]\) respectively, uniformly over all words.

### Equations for increments

Expand each word as above, indexing the occurrences within that word from right to left.
If all words are empty use \(W=(1)\), so assume at least one is nonempty.
Let \(F\) be diagonal on these occurrences, with entry \(u^{\pm1}-1\) or \(v^{\pm1}-1\) as prescribed by the letter.
Let \(L\) have a one in position \((p,r)\) when \(r\) is strictly earlier than \(p\) in the same word and zero otherwise.
Let \(J\) copy input \(j_\lambda\) to each occurrence of word \(\lambda\), and \(C\) sum its increments at output \(i_\lambda\) with coefficient \(c_\lambda\), adding over all words.
Then
\[
                        T=I+C F(I-L F)^{-1}J .
\]
In fact the input to each letter is its initial value plus the preceding increments, and \(F\) produces the next increment.
Subgroup traces agree by the decomposition over right cosets.
In the block matrix
\[
                    \begin{pmatrix} I&CF\\ -J&I-LF\end{pmatrix}
\]
the two Schur complements are \(T\) and \(I-K F\) with \(K=L-JC\).
Since \(I-LF\) is unit triangular, both complements have the same nullity, full logarithm and bounded invertibility status, using the [shear rule of C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero).
The identity also holds for ordinary determinants in commuting variables, where every word becomes one, so \(\det(I-K F)=1\).

Partition the occurrences into the two sets \(U,V\) according to their letters.
In each diagonal block let \(F_A(z)\) denote the one-variable diagonal of increments for \(A=U,V\), putting \(z=a,d\) respectively.
Set
\[
    D_A=I-L_{AA}F_A,\qquad M_A=I-K_{AA}F_A,\qquad
    B_A(z)=F_A M_A^{-1}K_{AB}\quad(\{A,B\}=\{U,V\}).
\]
Here \(J_A\) denotes the rows of \(J\) in \(A\), and \(C_A\) the columns of \(C\) in \(A\).
Since every word is balanced in each type,
\[
   C_A F_A D_A^{-1}J_A=0,\qquad
        M_A^{-1}=D_A^{-1}-D_A^{-1}J_A C_A F_A D_A^{-1}.
\]
Indeed the first identity is the increment calculation restricted to that type, and multiplying by \(M_A=D_A+J_A C_A F_A\) gives the second.
Thus both inverses are Laurent polynomial matrices.
The determinant of \(M_A\) is one by specializing the other variable at one in the determinant of \(I-KF\).
Consequently both \(M_U(u)\) and \(M_V(v)\) are boundedly invertible with full logarithm zero by their cyclic subgroup representations.

Factoring \(M_V\) and \(M_U\) in block elimination leaves the matrix
\(
 I-M_U^{-1}K_{UV} F_V M_V^{-1}K_{VU} F_U
\)
on the first block.
Moving the last \(F_U\) to the front gives
\[
                           W(a,d)=I-B_U(a)B_V(d).                     \tag{4}
\]
This move preserves nullity, full logarithm and bounded invertibility by the two identity pivots giving \(I-XY\) and \(I-YX\).
The same operations in commuting variables prove \(\det W=1\).
Each \(B_A(1)=0\), and the operator order in (4) gives exactly the ordered evaluation in (2).

### The exponents in each factor

For each type \(A\), let \(S_p\) be the partial exponent of that type just after occurrence \(p\) of either type in its word, and \(S_{p-}\) the sum just before it.
For \(p\in A,\ r\in B\) we claim
\[
            (B_A(z))_{pr}=K_{pr}(z^{S_p}-z^{S_{p-}})z^{-S_r}.        \tag{5}
\]
Indeed expanding the inverse gives
\[
 B_A=F_A D_A^{-1}L_{AB}
      -F_A D_A^{-1}J_A\big(C_B+C_A F_A D_A^{-1} L_{AB}\big).
\]
In the first term the input at \(r\) is carried only to later occurrences in the same word.
The increments after \(r\) start at partial sum \(S_r\), giving the two powers in (5) with multiplier \(L_{pr}\).
In the parentheses their sum is \(z^{-S_r}-1\) before the output weighting, since the total exponent is zero.
Adding \(C_B\) leaves the column of \(C_B\) at \(r\) times \(z^{-S_r}\).
The row of \(F_A D_A^{-1}J_A\) at \(p\) is the corresponding row of \(J_A\) times \(z^{S_p}-z^{S_{p-}}\).
This proves (5).

Each exponent is a difference of two partial sums in a common interval of length two, even for different words.
This proves the support bound in (1).
The total number of occurrences is at most \(N\).
For unit coefficients each \(K_{pr}\) has modulus at most two, and each entry in (5) has absolute coefficient sum at most four.
The product in (4) uses at most \(N^3\) entry products, proving the bound.

## Current assessment

[Selected decision](#decision-reviewed-fixed-exponents)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T02:37 |
| status | open |
| reason | The two-generator construction, operator equalities and fixed exponent and coefficient bounds await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | An exact ordered encoding on a fixed square of exponents with independent heights, no commuting powers, identity coordinate restrictions, determinant one and explicit arithmetic bounds. |
| argument | [Argument](#argument) | Use balanced conjugators in an HNN extension, form equations for the increments of words and eliminate each type of letter separately by partial exponent sums. |
| dependency | [C413](Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | HNN normal form and torsion-freeness by the tree argument. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Block shears, logarithms and subgroup compatibility. |
| support | [C1544](Yin_C_A1544_v1.md#decision-reviewed-cubic-encoding) | Earlier embedding and ordered increments for comparison. |

### Decision reviewed-fixed-exponents

| Field | Value |
| --- | --- |
| date | 2026-12-24T02:40 |
| status | proved |
| reason | I accept the proof after checking the HNN lists, the common prefix ranges in action order and formula (5) for distinct words against R1510. For the arithmetic bound the occurrence count includes the repetitions of unit weights. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | An exact ordered encoding on a fixed square of exponents with independent heights, no commuting powers, identity coordinate restrictions, determinant one and explicit arithmetic bounds. |
| argument | [Argument](#argument) | Use balanced conjugators in an HNN extension, form equations for the increments of words and eliminate each type of letter separately by partial exponent sums. |
| dependency | [C413](Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | HNN normal form and torsion-freeness by the tree argument. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Block shears, logarithms and subgroup compatibility. |
| support | [C1544](Yin_C_A1544_v1.md#decision-reviewed-cubic-encoding) | Earlier embedding and ordered increments for comparison. |
| review | [R1510](../audits/reviews/Yin_R_A1510_v1.md#finding) | Independent review of the full construction, determinant and rank comparisons, both coordinate bounds and coefficient estimates. |

---
author: Yin
---

# Relations on a cyclic quotient and rows after division

For A0006 v2 along S49 take \(Y A=d I,\ d=1-z\) as in C2804 (1).
First suppose that \(Z=\langle z\rangle\) is normal in \(C\).
Stack horizontally the right-coset blocks \(Y_i\) reduced modulo \(Z\), writing \(X=[\bar Y_i]\) over \(\mathbb Q[C/Z]\).
A row relation \(\bar T X=0\) lifts to \(T Y=d V_T\).
If \(Y,T\) are integral then so is \(V_T\).
The stack of \(Y\) and these \(V_T\) for any module generators of the relations of \(X\) has a left inverse over the rational group algebra.

Indeed \(d c d^{-1}=\sigma(c)\), with \(\sigma(c)=c\) for positive orientation and \(-z c\) for negative orientation.
This is an automorphism of the group algebra of \(C\), with inverse using \(d^{-1}\) on the left.
Write \(A=\sum_s x_s A_s\) by left cosets of \(C\).
Then \(A_s d^{-1}Y_i\) is finite by C2804, using the left cosets also within the finite \(A d^{-1}Y_i\).
Thus the rows of \(\sigma(A_s)\) reduce to relations, and
\[
          I=A d^{-1}Y=\sum_s x_s V_{\sigma(A_s)} .
\]
Changing a lift by \(d U\) changes the divided row by \(U Y\).
Left coefficients \(c\) commute through the division via \(\sigma^{-1}\).
Conversely every relation lifts to a row with \(V_T A=d^{-1} T d\).
Projecting onto \(C\) and reducing proves that the rows from the \(A_s\) already generate all relations after applying the twist.

## Without normality

For \(p\ge1\) set \(d_p=1-z^p,\ Z_p=\langle z^p\rangle\).
Take the row kernel of \(Y\) on the permutation module \(\mathbb Q[Z_p\backslash G]\).
All such finite relations are invariant under right multiplication by \(z\), since \(Y A=d I\).
Therefore they live entirely on \(Z_p\backslash C\).
For \(p\) a common multiple of the needed numerators of the commensurator scales on all \(A_s\), one has \(T_s=d_p A_s d^{-1}\) finite.
Then \(T_s Y=d_p V_s\) is finite after division with \(V_s=A_s d^{-1}Y\), by the right blocks of C2804 and then the left cosets.
Thus a spanning set of finite row relations on this permutation module again suffices for the left inverse.
No normality is used.
The size of \(p\) does not enter the orbit estimates of C2807 or the word length test of C2806.

## Counting short relations

For the estimates only the support size \(s\) of relations on \(Z_p\backslash G\) need be charged.
Group the vertices of a relation by connected components of collisions of terms after multiplication by \(Y\).
For a connected support with at most \(s\) vertices lift representatives along the tree by multiplying by the ratio of actual labels of \(Y\), as prescribed by the collision.
After normalization at the root the tree, labels and collision partition have at most \(\exp(C_B s\log(2+s))\) possibilities when \(\|Y\|_{\ell^1}\le B\).
All scalar constraints then have an integer basis bounded by \(B^s\) in absolute value by the minor formula and Hadamard.
The nontrivial differences of the normalized products in the same part generate a cyclic subgroup inside the conjugate of \(Z_p\) at the root.
Use its own generator \(h\) to divide the normalized row by \(1-h\).
This only strengthens the stack since \(1-h\) is a multiple of the original conjugated difference.
If the differences are all trivial the normalized combination of rows vanishes before division.

Take \(K=Bs\) as support bound in each lifted row before division and \(D=Bs B^s\) as coefficient sum bound.
Use the proof of C2807 with at most \(M\) rows in the selected minor, normalizing the replacements by \((D+2N+1)K![2(N+1)]^K\).
The selected rows each have \(N\le K M T\) when the cyclic sections at a site have at most \(T\) terms, and the sum of their \(N\)'s is at most \(K^2 R M T\) with \(R\) the number of row types.
Use concavity of the logarithm.
The logarithmic price divided by \(M\) is bounded by
\[
         C_B s\big(\log(2+sT)+\min\{\log(2+M),s\log(2+s)\}\big).
\]
The remaining column sums and residuals after scaling cost no more in logarithmic terms since one can bound the number of incidences at a site by \(RK\) or use \(M\) rows and the entry bound directly.
This gives a polynomial lower bound on the support required by any generating set when the gain is a power and the sizes are polynomial.

## Measuring how many relations remain

For each private coordinate \(d_j=(b_j,w_jH)\) split \(w_j^{-1}e_{b_j}^*A\) by left cosets of \(C\).
Write the representative of each such coset as \(h x\) for \(h\in H\) and a representative \(x\) of \(H\backslash G/C\).
Call the rows of coefficients in \(\mathbb QC\) for these cosets \(U_{j,x,h}\).
Then \(U_{j,x,h}d^{-1}Y\) has finite support by the same separation.
Take \(p\) admissible for all those rows together.
Put \(U_{j,x}=\sum_h U_{j,x,h}\), and take the class of \(d_p U_{j,x}d^{-1}\) in the space of relations modulo relations spanned by at most \(s\) terms.
Use one component per double coset with \(H\cap x Z x^{-1}\ne1\).

For every vector \(v\) on the input sites killed by \(Y\) and by each short divided relation, evaluation of \(v\) at \(d_j\) is the sum of the evaluations of \(U_{j,x}d^{-1}Y v\) at \(x^{-1}H\), always interpreting the matrix product before acting on the vector.
Indeed \(A d^{-1}Y=I\) and \(h\in H\) leaves the output coefficient at \(H\) unchanged.
The omitted double cosets have infinite \(Z_p\)-orbit at \(x^{-1}H\), and the row image is a finitely supported vector constant on that orbit.
Each of these evaluations factors through its class because changing by \(d_p\) times a row adds a multiple of \(Y\).
Hence the rank of the resulting list of class vectors over \(\mathbb Q\) bounds the projection of the surviving kernel on the private coordinates.
The defect \(q\) in C2807 is bounded by precisely this rank, with equality not asserted.
Under normality in \(C\), \(p=1\) works and the short relation span can be computed in \(\mathbb Q[C/Z]\).

---
author: Yin
---

# An orbit of reversible column operations for the omitted-zero determinant

One can test a fixed integral matrix by acting on its columns with a fixed finite set of rational transformations.
The transformations are individual translations, plane rotations and scalings of pairs by two and one half.
At determinant zero one infinite word takes the corrected matrix to zero in operator norm along **all** its prefixes.
The convergence must be subexponential in the number of scalings.

I developed this test on 22 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It uses the kernel correction of [C1203](Yin_C_A1203_v1.md#compression-of-the-squared-norm).
Compare the determinant-constrained minimization of [Blecher and Labuschagne, Lemma 3.1](../audits/literature/BL07/readme.md#unaudited-discovery-overview).
Here the trials are words, with an explicit bound along the way to each approximation.
No hypothesis about torsion, ranks or finiteness of logarithmic moments is needed.

## Statement

### Two norms and a finite list

Fix a discrete group \(G\) with finite marking \(S\).
Use the regular representation, group trace \(\tau\), summed matrix trace \(\mathrm t\), operator norm \(\|\cdot\|\) and root mean square
\[
                        |X|_2^2=\mathrm t(X^*X)/n
\]
for a matrix with \(n\) inputs.
For group ring entries the square \(|X|_2^2\) is the sum of squares of all coefficients in absolute value divided by \(n\).
Let \(A\in M_{m,n}(\mathbb ZG)\) with \(n\ge2\).
A single column can be treated by taking two copies in direct sum, without changing \(\mathcal P(A)/n\).
Use
\[
 \widehat G=G*\mathbb F(u,v),\qquad \pi=\pi_{\ker A},\qquad
                  F=\binom{A}{\pi},\qquad T=F^* F=A^*A+\pi .
\]
Thus \(F\) is injective.
Its use over \(\widehat G\) is by the subgroup inclusion.
For \(s\in\mathbb R\) put
\[
        d(s)=\exp\left(\frac1{2n}\mathrm t\log(T+e^{-2s})\right),
       \qquad d(\infty)=\exp(\mathcal P_G(A)/n).
\]
Here \(\mathcal P\) omits zero and \(\exp(-\infty)=0\), so \(d(s)\downarrow d(\infty)\) as \(s\to\infty\).

Take words acting on the right, with letters and their inverses as follows.

* Multiply one column on the right by a single element of \(S\cup\{u,v\}\).
* On any pair of columns act by either matrix
  \[
                 R=\tfrac15\begin{pmatrix}3&4\\-4&3\end{pmatrix},
                \qquad D=\begin{pmatrix}2&0\\0&1/2\end{pmatrix}.
  \]

Write \(U\) for the resulting \(n\)-square matrix and \(U_j\) for its prefixes, including the identity.
Use \(\nu\) for either of the two norms above.
In the following infima the word can have arbitrary length.

### Infima and paths

For all \(s\in\mathbb R\cup\{\infty\}\) we have
\[
 \boxed{
    d(s)=\inf_U \nu\begin{pmatrix}F U\\ e^{-s}U\end{pmatrix}
         =\inf_{U,W} \nu\begin{pmatrix}A U\\ U-A^* W\\ e^{-s}U\end{pmatrix}.}
                                                                    \tag{1}
\]
Use \(e^{-\infty}=0\) and \(W\in M_{m,n}(\mathbb Q\widehat G)\).
When \(A\) is injective one can just use \(A\) in place of \(F\) in the first infimum.
In particular the root mean square test for an injective \(A\) at infinity needs only the coefficients of the columns under the three operations.
In the general root mean square test \(W\) can be restricted to \(\mathbb Z[1/2]\widehat G\).

More precisely, given any starting word \(U_0'\), write \(V=U_0'\).
Append a finite word with prefixes \(U_j\) starting at the identity, and put \(U=U_{\rm end}\).
For \(s\in\mathbb R\), \(\epsilon>0\), this can be done with some rational \(W\) so that
\[
 \begin{split}
 \left\|\begin{pmatrix}A VU\\ VU-A^*W\\ e^{-s}VU\end{pmatrix}\right\|
             &\le d(s)+\epsilon ,\\
 \|F V U_j\| &\le 2\max\{\|F V\|,d(s)\}+\epsilon ,\\
 \|V U_j\| &\le 2\max\{\|V\|,e^s d(s)\}+\epsilon .                    \tag{2}
 \end{split}
\]
These bounds are simultaneous over all the new prefixes.

At \(s=\infty\) the vanishing of (1) is equivalent to existence of one infinite word such that \(\|F U_j\|\to0\).
Equivalently one can ask for \(|F U_j|_2\to0\).
For the latter condition the squared norm equals the infimum over \(W\) of the squared root mean square in (1) for the individual prefix.
If \(k_j\) counts the letters \(D^{\pm1}\) in a prefix, a word with convergence to zero must have \(k_j\to\infty\), and on **any** word with \(k_j\to\infty\),
\[
             \limsup_j\frac{-\log |F U_j|_2}{k_j}\le0 .             \tag{3}
\]
Thus convergence to zero cannot be exponential even in the number of these letters.
For injective matrices all the assertions about convergence can be read on \(A U_j\) itself, using spectral invariance in the overgroup.

## Argument

### Infinitesimal operations

We first show that for every real matrix \(H\) in the norm closure of \(M_n(\mathbb R\widehat G)\) with \(\mathrm t H=0\), there are words tending to \(\exp H\) in operator norm for which **every prefix** is of the form
\[
                  (\exp(tH)+E)L,\qquad
             0\le t\le1,\quad \|L\|\le 2+\eta,\quad\|E\|\le\eta ,     \tag{4}
\]
as \(\eta\downarrow0\).
Here real means preserving the real subspace in the group basis.

For a real group ring matrix \(Z\), consider the possibility of producing, for all sufficiently small \(h>0\), a word
\[
                    W(h)=I+h Z+o(h)
\]
in operator norm, with all prefix norms at most \(2+o(1)\).
These \(Z\) form a real Lie algebra.
Indeed the inverse word has the required prefix bound, since a reversed inverse prefix is \(W(h)^{-1}\) times an original prefix.
Use inverses and rescaling of \(h\) for scalar multiples and concatenation for sums.
In either case complete factors have norm \(1+o(1)\).
For a commutator take the two words \(B,C\) at \(\sqrt h\) and use
\[
        B C B^{-1} C^{-1}-I=(B C-C B)B^{-1} C^{-1}.
\]
The right side equals \(h[Z_1,Z_2]+o(h)\) by multiplying the two differences from \(I\) in each order.
Again the prefix bound survives.
The algebra is invariant under conjugation by individual group translations on coordinates since these and all their prefixes are unitary.

On coordinates \(i,j\) the algebra contains \(J=E_{ij}-E_{ji}\), with \(E_{ij}\) denoting the scalar matrix units.
Indeed powers of \(R\) are dense in the rotation group.
The eigenvalue with positive imaginary part is not a root of unity, since the sum with its reciprocal would be a rational algebraic integer equal to \(6/5\).
For a direct verification the sums of powers of orders \(r\) and \(-r\) are monic integral polynomials in \(6/5\) for \(r\ge1\) by the two-term recurrence, so none can equal two.
Infinitely many distinct powers give nonzero angles arbitrarily close to zero by taking differences, and multiples of such angles approximate every angle.
Use powers approximating \(e^{hJ}\) to within \(h^2\).
Conjugating those same powers by \(D\) on this pair also gives \(D J D^{-1}\) in the Lie algebra since the prefixes between \(D\) and \(D^{-1}\) have norm two.
As \(4D J D^{-1}-J=15 E_{ij}\), the algebra contains \(E_{ij}\), hence \(E_{ij}g\) for all \(g\in\widehat G\), \(i\ne j\).

Brackets give \(E_{ii}ab-E_{jj}ba\) for any two group elements \(a,b\).
Taking \(b=e\) gives the difference between the two diagonal positions.
Subtracting a difference of this kind also gives \(E_{ii}(ab-ba)\).
In particular \(E_{ii}(g-wgw^{-1})\) is available for every \(w\).

### Averaging the conjugates

For \(g\ne e\) in \(\widehat G\), averages of conjugates of \(g\) have operator norm arbitrarily small.
Here is the normal form argument, which allows the marking of \(G\) to have arbitrary relations.
Conjugate \(g\) first to a cyclically reduced word in \(G*\mathbb F(u,v)\), with free letters read individually.
For example one can cyclically shorten whenever the first and last free letters are inverse or both ends are in \(G\) in a word of length at least two.
Choose two distinct signed free letters \(b,c\) avoiding the first letter of this word and the inverse of the last whenever these are free letters.
Put \(w=bc^{-1}\).
Nonidentity powers of the cyclically reduced element have the same possible free boundary letters as the word and its inverse.
Thus alternating nonzero powers of \(w\) and nonidentity powers of the element have no cancellation at the joins.
This proves the free product of the two cyclic subgroups, also when the first given element is conjugate into \(G\) and has finite order.

It follows that conjugating the cyclic subgroup by \(w^j\), \(1\le j\le l\), gives their free product, by expanding a reduced word.
Let \(g_j\) be the resulting conjugate elements and \(Q_j\) the projection in the regular space of that product onto words starting in its \(j\)-th factor.
The operators \(g_j(1-Q_j)\) have mutually orthogonal ranges inside the corresponding \(Q_j\).
Thus the norm of their sum is at most \(\sqrt l\), and the sum of the \(g_j Q_j\) has norm at most \(\sqrt l\) by Cauchy–Schwarz and orthogonality of the initial spaces.
Extending all these operators in identical blocks over the right cosets preserves their norms and extends each group element to its regular action by [the subgroup decomposition](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients).
The mean of the \(g_j\) therefore has norm at most \(2/\sqrt l\).

Taking the corresponding mean of the differences on a diagonal entry puts \(E_{ii}g\) in the norm closure of the Lie algebra for \(g\ne e\).
Together with the scalar diagonal differences and all off-diagonal entries this gives all real group ring matrices with vanishing summed trace in the closure.
Real norm limits of trace zero are covered by subtracting the normalized trace of each approximant.

For \(Z\) in the Lie algebra, repeat \(W(1/k)\) exactly \(k\) times.
The endpoints of the repetitions are uniformly \(o(1)\) from \(e^{jZ/k}\), \(0\le j\le k\), by telescoping the errors \(o(1/k)\) and using \(\|W(1/k)\|\le1+O(1/k)\).
The intervening prefixes cost at most \(2+o(1)\) on the right.
Approximation of \(H\) by \(Z\) in norm, hence of \(e^{tH}\) uniformly on the unit interval, proves (4).

### Matching the determinant

Each letter is a bounded invertible matrix with logarithmic determinant zero.
This follows by unitarity or the two reciprocal scales.
Thus every word also has this property by [Fuglede–Kadison multiplicativity](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation).
We use [tracial spectral calculus](../audits/literature/AP18/readme.md#central-spectral-variables) throughout, dividing the summed trace by \(n\) for scalar Jensen inequalities.

For finite \(s\) the Gram matrix of the first stack in (1) is \(U^*(T+e^{-2s})U\).
Its normalized trace is at least the exponential of its normalized logarithmic trace, which is \(d(s)^2\).
The operator norm dominates the root mean square.
In the second stack the Gram matrix can only increase since \(\pi A^*=0\).
This gives all lower bounds including the limit for each fixed word and \(W\).

Write \(X=A^*A\), and choose an integer \(a>\max\{\|X\|,1\}\).
Use
\[
  Y_l=(I-X/a)^l,\qquad
  W_l=\tfrac1a A\sum_{j=0}^{l-1}(I-X/a)^j,\qquad
             T_l=X+Y_l^2,\qquad I-A^*W_l=Y_l .                   \tag{5}
\]
Then \(T_l\downarrow T\) strongly by the spectral theorem.
For finite \(s\) define
\[
  Z_l=V^*(T_l+e^{-2s})V,\qquad d_l=\exp(\mathrm t\log Z_l/(2n)),
        \qquad B_l=d_l Z_l^{-1/2}.
\]
Multiplicativity removes the word \(V\) from \(d_l\), so \(d_l\downarrow d(s)\) by bounded convergence in the spectral law of \(X\).
The positive invertible \(B_l\) has \(\mathrm t\log B_l=0\).
By polynomial approximation of the logarithm on the compact spectral interval separated from zero, \(\log B_l\) belongs to the real norm closure used in (4).
Taking \(U=B_l\) temporarily and \(W=W_l V B_l\) gives Gram matrix \(d_l^2 I\) in the first line of (2).
It follows also that
\[
                    \|F V B_l\|\le d_l,\qquad
                           \|V B_l\|\le e^s d_l .
\]

For any bounded rectangular \(C\) and \(0\le t\le1\),
\[
             \|C B_l^t\|\le\|C\|^{1-t}\|C B_l\|^t .
\]
Indeed apply the scalar power mean inequality to the spectral measure of \(B_l^2\) read on \(C^*\xi\) for each unit vector \(\xi\).
This controls both paths \(C=F V\) and \(C=V\).
First choose \(l\) large and then take the approximating word from (4) for \(H=\log B_l\), setting \(W=W_l V U\) with the actual final product.
The endpoint converges in norm to \(B_l\) at fixed \(l\), and (4) controls all intermediate products by the path bounds times \(2+\eta\) plus errors tending to zero.
This proves (2), and also the upper bounds in (1) at finite \(s\) by using the empty starting word.
Letting \(s\to\infty\) gives the upper bounds there by dropping the last row.
Every finite \(W\) in the construction can be approximated in operator norm by approximating its finitely many coefficients by dyadic rationals.

For a fixed prefix, \(Y_l U_j\to\pi U_j\) in trace \(L^2\) by (5) and bounded spectral convergence.
This proves the individual infimum assertion for the root mean square using \(W=W_l U_j\).
Operator norm convergence of these residuals is not needed.

### The infinite word and its rate

Suppose \(d(\infty)=0\).
Starting at any word \(V\), put \(r=\|F V\|>0\).
Use \(d(s)<r/4\) and \(\epsilon<r/4\) in (2).
The lower comparison of the two stacks gives \(\|F V U\|\le r/2\), and every new prefix has norm after \(F V\) at most \(3r\).
The segment is nonempty.
Indefinite concatenation gives the required infinite word.
The converse, even with just root mean square convergence, follows from (1).

If \(k_j\) stays bounded then \(U_j^{-1}\) has norm at most \(2^{k_j}\), excluding convergence even in root mean square.
In general (1) gives
\[
           |F U_j|_2^2\ge d(s)^2-e^{-2s}4^{k_j} .
\]
Since \(T\) is bounded injective, \(\log d(s)=o(s)\) as \(s\to\infty\) by integrating \(\log(t+e^{-2s})/s\) over its spectral measure, which has no atom at zero.
Take \(s=2 k_j\log 2\) when \(k_j\to\infty\).
The subtracted term is then exponentially small relative to \(d(s)^2\), giving (3).

A bounded search on norm minimization over elementary matrices, determinant characters, products of commutators and variational formulae supplied no additional input for the restriction to these three operations and the prefix estimates.
The free extension is used for averaging.
The result makes no assertion about which integral matrices admit the infinite word.

## Current assessment

[Selected decision](#decision-reviewed-reversible-orbit)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T22:19 |
| status | open |
| reason | The finite alphabet, orbit infima, prefix estimates and convergence criterion await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both norms, all regularizations, (1)–(3), the residual and one infinite word. |
| argument | [Argument](#argument) | Lie algebra generation, norm averaging, kernel correction and all estimates. |
| dependency | [C1203](Yin_C_A1203_v1.md#compression-of-the-squared-norm) | Equations (8)–(9) for the kernel correction. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Subgroup representations as sums of regular representations. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Multiplicativity on bounded invertible matrices in the finite tracial algebra. |
| dependency | [AP18](../audits/literature/AP18/readme.md#central-spectral-variables) | Functional calculus, spectral measures, support projections and normal trace. |

### Decision reviewed-reversible-orbit

| Field | Value |
| --- | --- |
| date | 2026-12-22T22:25 |
| status | proved |
| reason | All elementary directions follow with bounded intermediate norms. R1272 confirms the averaging, the two stacks and the concatenation, including the clarification of the squared norm. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both norms, all regularizations, (1)–(3), the residual and one infinite word. |
| argument | [Argument](#argument) | Lie algebra generation, norm averaging, kernel correction and all estimates. |
| dependency | [C1203](Yin_C_A1203_v1.md#compression-of-the-squared-norm) | Equations (8)–(9) for the kernel correction. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Subgroup representations as sums of regular representations. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Multiplicativity on bounded invertible matrices in the finite tracial algebra. |
| dependency | [AP18](../audits/literature/AP18/readme.md#central-spectral-variables) | Functional calculus, spectral measures, support projections and normal trace. |
| review | [R1272](../audits/reviews/Yin_R_A1272_v1.md#finding) | Independent review of all quantifiers and estimates in (1)–(3), with the wording clarification in the norm convention. |

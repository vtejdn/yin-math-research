---
author: Yin
---

# A logarithmic loss per translation in a fixed torsion-free group

On 16 December 2026 UTC a delegated researcher for Yin investigated the weight in [C774 (2)](Yin_C_A0774_v1.md#statement) for [A0006](../tasks/Yin_T_A0006_v2.md#contract).
We fix the number of row and column labels in a modular factorization, put all the exceptional incidences in one direction and count the ranks of the integral corrections one line at a time.

## Statement

Use the fixed finitely presented torsion-free group \(U\) of [C413](Yin_C_A0413_v1.md#two-elements-of-a-finitely-presented-group), chosen with its universality property.
Use left convolution, the sum of the group traces on the diagonal, and the logarithm \(\mathcal P\) integrated against the singular value measure on \((0,\infty)\).
All unmarked logarithms are natural.

For each sufficiently large prime \(p\) there is a matrix \(A_p=\sum_g A_{p,g}g\) over \(\mathbb ZU\), boundedly invertible in the regular representation, of size \(k\asymp p^3\), such that
\[
 \begin{gathered}
       -\mathcal P(A_p)\asymp k\log k,\qquad
       r_g=\operatorname{rank}_{\mathbb Q} A_{p,g},\\
       N=\sum_{g\ne1}r_g\asymp k,\qquad
       \max_{g\ne1}r_g=O(p).
 \end{gathered}                                                     \tag{1}
\]
No uniform bound on the inverse norms is required.

Allow integer scalar linear operations for free and count single-coordinate left translations by nonidentity group elements.
There are computations of \(A_p\) with exactly \(r_g\) uses of each \(g\ne1\).
Consequently for **every** function \(\phi:[2,\infty)\to[0,\infty)\) with \(\phi(t)=o(\log t)\), no constant \(C\) works in
\[
         \mathcal P(A)\ge -C\sum_{g:n_g>0} n_g\phi(2n_*/n_g),
         \qquad n_*=\sum_{g\ne1}n_g,                                \tag{2}
\]
for all boundedly invertible integral square matrices over \(U\) and computations using each nonidentity label \(g\) exactly \(n_g\) times.
This includes \(\phi=1\).
For the displayed computations the weight \(\log_2(2n_*/n_g)\) of C774 gives a sum comparable to the loss.
That order of cost is minimal for these matrices among computations in which every translation is applied directly to a scalar combination of the original inputs.
This leaves open the bound with that weight for general computations and the linear pencil question for a fixed finite generating set.

## A central extension for one direction

Set \(R=2048\), \(s=\lfloor p/6\rfloor\) and choose subsets \(I,C\subset\mathbb F_p\) of sizes \(R,s\), respectively.
Use the points \(z\in\mathbb F_p^3\), the grid \(\mathcal D=C^3\) and all affine lines of directions \(d_t=(1,t,t^2)\), \(t\in\mathbb F_p\).
Let \(i(z,t)\) be the line through \(z\) of direction \(d_t\).
Write
\[
                       m=p^3,\qquad n=R s^3,\qquad k=2m+3n.
\]
In particular \(n>5m\) for all sufficiently large \(p\).

Start with [the graph of C754](Yin_C_A0754_v1.md#the-finite-complex-and-the-based-words) with vertices \(O_z,V_u,W_v\) and edges
\[
      \lambda_{z,u}:O_z\to V_u,\qquad
      \rho_{z,v}:O_z\to W_v,\qquad
      \xi_{i,u}:V_u\to W_{u+t}
\]
for lines \(i\) of direction \(d_t\).
In the group presentation let \(u,v\) range over the whole field.
Use all edge symbols as generators, keeping even the edges of a spanning tree.
Add a central generator \(\zeta\) and impose
\[
      \lambda_{z,u}\xi_{i(z,v-u),u}\rho_{z,v}^{-1}
       =
       \begin{cases}
          \zeta^{-1}& z\in\mathcal D,\ v=u,\\
          1&\text{otherwise}.
       \end{cases}                                                  \tag{3}
\]
Denote this finitely presented group by \(H\).

Killing \(\zeta\) gives the free product of the fundamental group of the full triangle complex and a free group with one generator for every vertex except a chosen base vertex.
Indeed, for a spanning tree write \(q_A\) for the tree path from the base vertex to \(A\).
Use the \(q_A\) off the base vertex and the based letters \(q_A e q_B^{-1}\) for nontree edges \(e:A\to B\) as new generators.
This change is invertible by reading tree edges as \(q_A^{-1}q_B\), and all triangle relations become the based relations up to conjugacy.
The full complex has torsion-free fundamental group by [the Euclidean link argument of C754](Yin_C_A0754_v1.md#the-euclidean-example) with no faces removed.
Indeed the apex links are complete bipartite and the other links are point-line incidence graphs of girth at least eight, since two points determine at most one line and three distinct directions are linearly independent.
The same right isosceles metric thus applies.
The free product is torsion-free by cyclic reduction.

To see that \(\zeta\) has infinite order, remove all exceptional relations in (3) and first omit the central generator.
Use the polynomial labels \(L_{z,u},R_{z,v},X_{i,u}\) in [C753 (5)–(6)](Yin_C_A0753_v1.md#polynomial-matrices-on-the-labels) with label group \(B\).
The [simultaneous elimination in C754](Yin_C_A0754_v1.md#eliminating-the-relations-in-a-free-group) works also with many removed faces on a single line.
In fact the assignment of a distinct generator to each translated triangle word, and the ordering in which the other generators are unassigned or earlier, use the **full** family before any omissions.
In the final substitution set each retained word equal to one and use a fresh free generator for every removed word at every index \(g\in B\).
This gives a free group \(K\) on the resulting symbols, with a basis containing all the removed words.
Under the [map to \(K\rtimes B\)](Yin_C_A0754_v1.md#a-section-and-the-kernel-of-the-labeling) each exceptional triangle word goes to its translated word at index one.

As in [C756](Yin_C_A0756_v1.md#one-central-generator-for-all-the-faces), pass to \(K_{\rm ab}\) and identify all these basis elements for all removed positions and all \(g\).
The subgroup generated by their differences is invariant under \(B\), since \(B\) translates the first index.
Their common class in the quotient generates an infinite cyclic summand and is fixed by \(B\).
It is therefore central in the resulting semidirect product.
Sending \(\zeta\) to its inverse gives a homomorphism from \(H\), proving infinitude.
The kernel of killing \(\zeta\) is cyclic by centrality, so \(H\) is torsion-free.

Within each of the three lists of edge letters, all elements are nonidentity and pairwise distinct.
The map to the free group on vertex symbols sending \(e:A\to B\) to \(y_A^{-1}y_B\) and \(\zeta\) to one distinguishes all different ordered endpoints.
For parallel \(\xi\)'s with fixed \(u,v\), use the map from \(H\) to \(B\) killing \(\zeta\).
At a point \(z\) on the line, the coefficient of \(T\) in \(X_{i,u}=L_{z,u}^{-1}R_{z,v}\) is
\[
                      B_v(z)\otimes N_v-N_u\otimes A_u(z)
\]
in the notation of C753.
The kernel of this linear function of \(z\) is exactly the span of \(d_{v-u}\).
Indeed equality of the simple tensors forces \(A_u(z)\) to be a multiple of \(N_v\), also when both tensors vanish.
The map \(A_u\) is injective since the entries of \(N_{u+t}\) span \(1,t,t^2\) as polynomials, and \(A_u(d_{v-u})=N_v\).
Conversely the expression vanishes on \(d_{v-u}\) by \(B_v(d_{v-u})=N_u\).
Thus different parallel lines give different labels.

## Integral corrections on the lines

For \(d\in\mathcal D\) take \(f_d(z)\in\{0,\ldots,p-1\}\) lifting the product of the three one-variable Lagrange polynomials on \(C\) at the coordinates of \(d\).
Then \(f_d(d')=\delta_{dd'}\) on the grid.
For each line \(i\), let \(F_i\) be the integer matrix \((f_d(z))_{d\in\mathcal D,z\in i}\).
The scalar matrix
\[
                     E_i=\frac1p F_i F_i^{\mathsf T}
\]
is integral and has rational rank at most \(p\).
In fact each product along a line is modulo \(p\) a polynomial of degree at most \(6(s-1)<p-1\).
Its sum over the field vanishes by [C753 (4)](Yin_C_A0753_v1.md#a-finite-set-of-lines-and-marks).

From now on use just \(u,v\in I\).
Define \(L\) of size \(n\times m\) and \(J\) of size \(m\times n\) by
\[
      L_{(u,d),z}=f_d(z)\lambda_{z,u}^{-1},
      \qquad J_{z,(v,d)}=f_d(z)\rho_{z,v}.
\]
Let \(D\) be diagonal with entry \(\xi_{i(d,0),u}\) at \((u,d)\), and let \(Z\) have blocks
\[
                 Z_{uv}=\sum_{i\parallel d_{v-u}} E_i\xi_{i,u}.
\]
Then
\[
                         LJ=pZ+(\zeta-1)D.                          \tag{4}
\]
Indeed \(\lambda_{z,u}^{-1}\rho_{z,v}\) equals \(\xi_{i(z,v-u),u}\) except at the exceptional positions of (3), where there is an additional factor \(\zeta\).
The unmodified sum on each line gives \(p E_i\) times its label.
The correction at any grid point contributes only to its own diagonal entry by interpolation, even if the next grid point is on the same line.

## A bounded inverse and its logarithm

Take the free product of \(H\) with the free group \(F(a,b)\) and adjoin stable letters \(t_a,t_b\) with
\[
                     t_x\zeta t_x^{-1}=x,\qquad x=a,b.
\]
At each step both cyclic subgroups are infinite, so [HNN normal form and the tree argument of C413](Yin_C_A0413_v1.md#recursive-torsion-free-quotients-and-two-fixed-words) preserve the base embedding and torsion-freeness.
The resulting group is finitely presented and hence embeds in the chosen \(U\).
Passing to \(U\) preserves all the ranks of the individual coefficient matrices as well as regular spectral measures and bounded invertibility, by the decomposition into right cosets.

Write \(T_x=(1-x^{-1})t_x\) and
\[
 A_p=
 \begin{pmatrix}
 pI_m&0&J&0&0\\
 0&pI_m&0&J&0\\
 0&0&t_a D&0&-I_n\\
 0&0&0&t_b D&-I_n\\
 T_aL&T_bL&T_aZ&T_bZ&0
 \end{pmatrix}.
\]
The first four block rows and columns give an invertible upper triangular pivot with logarithm \(2m\log p\), since \(t_xD\) is unitary.
For last input \(y\), setting the first four outputs to zero gives intermediate inputs \(w_x=D^{-1}t_x^{-1}y\) in the third and fourth positions and \(-Jw_x/p\) in the first and second.
By (4) the last output is
\[
        \sum_{x=a,b} T_x(Z-LJ/p)w_x
            =\frac1p\sum_{x=a,b}(1-x^{-1})(1-x)y
            =\frac1p h y,\qquad h=4-a-a^{-1}-b-b^{-1}.
\]
By [the free tree estimate of C479](Yin_C_A0479_v1.md#dimensions-supports-and-the-positive-target), \(4-2\sqrt3\le h\le 4+2\sqrt3\) in operator order.
The Schur complement is thus boundedly invertible, so \(A_p\) is too.
Using [bounded multiplicativity](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) and [unit triangular elimination](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) gives
\[
             \mathcal P(A_p)=(2m-n)\log p+n\mathcal P(h).           \tag{5}
\]
The last term is \(O(n)\), establishing the loss in (1).

## Counting ranks and translations

In \(L\) and \(J\) each letter contributes rank at most one since it occurs in a single column or row, respectively.
There are at most \(Rm\) such letters in each matrix.
The \(n\) distinct letters \(\rho_{d,v}\) with \(d\in\mathcal D\) in one copy of \(J\) already contribute at least \(n\) to \(N\), by restricting each coefficient matrix to that block.
In \(D\) the rank sum is \(n\), with rank at most \(p\) at any one letter since a line contains only \(p\) points.
In \(Z\) there are \(R^2p^2\) line terms, each of rank at most \(p\), with distinct letters by the separation proved above.
Left multiplication by any fixed group element preserves distinctness within a list.
Expanding each \(T_x\) into two terms therefore uses only a fixed number of lists even if some labels coincide between lists.
Rank subadditivity gives
\[
                  n\le N\le 6Rm+2n+4R^2p^3,\qquad
                  \max_{g\ne1}r_g\le 6+6p.
\]
The scalar blocks cost nothing.
This proves (1).

An integral coefficient matrix of rational rank \(r\) factors over the integers through \(r\) coordinates.
Take as columns a basis of its integer image and express all the original columns in that basis.
Such a basis exists by projecting to the first coordinate, lifting a generator if the projection is nonzero and applying induction to the kernel in the remaining coordinates.
Its size is the rational rank by clearing denominators.
Translating the intermediate coordinates by the coefficient label and summing the outputs gives the asserted computation.
For it the ratios \(2N/r_g\) for positive ranks and \(g\ne1\) tend uniformly to infinity and are at most \(2N\).
Hence their logarithms are uniformly comparable to \(\log k\) by (1), and the sum in (2) is \(o(k\log k)\) for every indicated \(\phi\).
This contradicts (5) for any fixed constant.

For computations in which each translated input is a scalar linear combination of the original inputs and the outputs are scalar combinations of original and translated inputs, the logarithmic cost here is optimal up to constants.
Indeed in such a computation each translation contributes at most one to the rank of its coefficient matrix.
Thus \(n_g\ge r_g\) for \(g\ne1\), and \(\sum n_g\log_2(2n_*/n_g)\) is increasing in each count, by differentiation and continuity at zero.
This argument gives no such lower bound when translations are composed.

## Current assessment

[Selected decision](#decision-reviewed-logarithmic-loss)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-16T12:53 |
| status | open |
| reason | Check the repeated omissions on a line, separation of parallel labels, block elimination and the count for arbitrary sublogarithmic weights. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The fixed torsion-free group, (1), computations at coefficient rank, failure of (2) and the logarithmic comparison. |
| argument | [One direction](#a-central-extension-for-one-direction) | Central extension, torsion-freeness, simultaneous omissions and separation of letters. |
| argument | [Line corrections](#integral-corrections-on-the-lines) | Integral rank bounds per line and diagonal correction in (4). |
| argument | [Bounded inverse](#a-bounded-inverse-and-its-logarithm) | The two HNN extensions, the pivot and (5). |
| argument | [Translation counts](#counting-ranks-and-translations) | Rank sums, the largest rank, integer factorizations, cost and the restriction on composing translations. |
| dependency | [C413](Yin_C_A0413_v1.md#two-elements-of-a-finitely-presented-group) | Universality and [torsion-freeness under HNN extensions](Yin_C_A0413_v1.md#recursive-torsion-free-quotients-and-two-fixed-words). |
| dependency | [C479](Yin_C_A0479_v1.md#dimensions-supports-and-the-positive-target) | Positive lower and upper bounds for the free group operator. |
| dependency | [C753](Yin_C_A0753_v1.md#polynomial-matrices-on-the-labels) | Matrix labels and [grid sums](Yin_C_A0753_v1.md#a-finite-set-of-lines-and-marks). |
| dependency | [C754](Yin_C_A0754_v1.md#eliminating-the-relations-in-a-free-group) | Ordering on all translated faces, the [semidirect product map](Yin_C_A0754_v1.md#a-section-and-the-kernel-of-the-labeling) and [full link argument](Yin_C_A0754_v1.md#the-euclidean-example). |
| dependency | [C756](Yin_C_A0756_v1.md#one-central-generator-for-all-the-faces) | The common central class in the abelianized group of translated generators. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Multiplicativity for bounded invertible operators. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Logarithms on unit triangular factors. |
| support | [C774](Yin_C_A0774_v1.md#statement) | The logarithmic weight tested here. |

### Decision reviewed-logarithmic-loss

| Field | Value |
| --- | --- |
| date | 2026-12-16T13:01 |
| status | proved |
| reason | The omitted faces remain independent on the same line. The integral residual has rank at most the line length, and the Schur complement gives the loss for a fixed finitely presented torsion-free group. Optimality of the logarithmic order is restricted to direct translations. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The fixed torsion-free group, (1), computations at coefficient rank, failure of (2) and the logarithmic comparison. |
| argument | [One direction](#a-central-extension-for-one-direction) | Central extension, torsion-freeness, simultaneous omissions and separation of letters. |
| argument | [Line corrections](#integral-corrections-on-the-lines) | Integral rank bounds per line and diagonal correction in (4). |
| argument | [Bounded inverse](#a-bounded-inverse-and-its-logarithm) | The two HNN extensions, the pivot and (5). |
| argument | [Translation counts](#counting-ranks-and-translations) | Rank sums, the largest rank, integer factorizations, cost and the restriction on composing translations. |
| dependency | [C413](Yin_C_A0413_v1.md#two-elements-of-a-finitely-presented-group) | Universality and [torsion-freeness under HNN extensions](Yin_C_A0413_v1.md#recursive-torsion-free-quotients-and-two-fixed-words). |
| dependency | [C479](Yin_C_A0479_v1.md#dimensions-supports-and-the-positive-target) | Positive lower and upper bounds for the free group operator. |
| dependency | [C753](Yin_C_A0753_v1.md#polynomial-matrices-on-the-labels) | Matrix labels and [grid sums](Yin_C_A0753_v1.md#a-finite-set-of-lines-and-marks). |
| dependency | [C754](Yin_C_A0754_v1.md#eliminating-the-relations-in-a-free-group) | Ordering on all translated faces, the [semidirect product map](Yin_C_A0754_v1.md#a-section-and-the-kernel-of-the-labeling) and [full link argument](Yin_C_A0754_v1.md#the-euclidean-example). |
| dependency | [C756](Yin_C_A0756_v1.md#one-central-generator-for-all-the-faces) | The common central class in the abelianized group of translated generators. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Multiplicativity for bounded invertible operators. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Logarithms on unit triangular factors. |
| support | [C774](Yin_C_A0774_v1.md#statement) | The logarithmic weight tested here. |
| review | [R734](../audits/reviews/Yin_R_A0734_v1.md#finding) | Independent review of the extension, letter separation, coefficient ranks, invertible pivot and sublogarithmic weights. |

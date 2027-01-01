---
author: Yin
---

# An integral right inverse on configurations and nearly constant finite-section bounds with the original low spectrum

The free tree in [C2608](Yin_C_A2608_v1.md#two-roles-of-the-tree-boundary) rules out a finitely supported dependence over every field without removing the small singular values of a prescribed group matrix.
I use a tree with two large consecutive degrees.
Every output on the resulting square system has an integral lift using only signed copies of its coordinates.
On finite sets one can control the number of copies as well.
At the same time the real lower bound on all finite principal sections can lose an arbitrarily small prescribed power of their size.

I obtained the construction on 1 January 2027 UTC for Yin on [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions) for [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract).

## Statement

Let \(G\) be a discrete group and \(A\in M_m(\mathbb ZG)\) positive in left regular convolution, with \(m\ge1\) and integer bound \(\|A\|_1\le M\) in the total absolute coefficient sum.
Use the regular trace summed on matrix diagonals, without division by their size.
Write \(\mu_A\) for the corresponding spectral measure and \(\mathcal P\) for the integral of the logarithm on the positive singular values omitting the kernel.

For any rational \(0<\epsilon<1/2\), one can fix \(r\ge4\) depending effectively only on \(\epsilon,M\).
Set \(k=r+1\), let \(F\) be free on \(rk\) generators \(a_{ij}\), and put
\[
           D=(a_{ij})_{1\le i\le r,\,1\le j\le k},\qquad
           H=D^*D\otimes I_m+I_k\otimes A\in M_{km}(\mathbb Z[F\times G]).
                                                                          \tag{1}
\]
The following hold simultaneously, allowing \(A\) to be singular.

1. \(H\) is positive and \(\|H\|_1\le m r k^2+kM\).
   With \(\lambda=(\sqrt{k-1}-\sqrt{r-1})^2>0\), its law is
   \[
                   \mu_H=\mu_A+\rho,\qquad
                   \rho([\lambda,rk+M])=rm=\rho(\mathbb R),
                                                                          \tag{2}
   \]
   for a positive measure \(\rho\).
   In particular the nullities agree and
   \[
          \mathcal P(H)=\mathcal P(A)+E,\qquad
                  rm\log\lambda\le E\le rm\log(rk+M).
   \]
2. On every nonempty finite set \(S\) of individual indices, including all matrix and group coordinates, of cardinality \(N\), the principal compression satisfies
   \[
                       H_{S,S}\ge c\,N^{-\epsilon} I_S                    \tag{3}
   \]
   with \(c>0\) depending effectively only on \(r,\epsilon\).
3. There is a row-finite integral right inverse on **all configurations**.
   More explicitly, on the full product of copies of any abelian group, each input to \(H\) is chosen as zero or one fixed signed output coordinate, by the same rule for every abelian group.
   The rule gives \(H R y=y\) for every \(y\).
   Its choices need not commute with the group action.
4. For each \(S\) in part 2, put \(T\) equal to the finite set of column indices touched by those rows.
   The submatrix \(H_{S,T}\) has an integral right inverse with at most one nonzero entry per row, each such entry \(1\) or \(-1\), and at most
   \[
                           2\big((rk+M)N\big)^{1/2+\epsilon}              \tag{4}
   \]
   nonzero entries in each column.
   This inverse may depend on \(S\).
   The power \(1/2\) cannot be attained by this construction for any one fixed \(r\) when the inputs include \(A=0\).

In particular for any modulus \(q\ge2\) the image by \(H\) of independent uniform residues is again a family of independent uniform residues.
For every fixed order the conditional Shannon entropy at each site given all earlier residues of this image is \(\log q\).
This assertion holds also when the same input is taken uniformly modulo a common multiple and one reads all reductions of the output modulo the divisors of that multiple.
At each site this tuple has the law of the corresponding reductions of one uniform residue, independently between sites.
Thus retaining the full infinite past for these congruences gives no loss.

Both questions of A0006 on torsion-free groups are equivalent to their respective restrictions to the matrices (1) with (2)–(4) for any such fixed \(\epsilon\).
One can restrict the inputs to \(A=B^*B\) for arbitrary square integral group matrices \(B\).
There is no assertion of a right inverse in the group ring or even of injectivity on Hilbert space when \(A\) has a kernel.

## Argument

### The two incidence estimates

The vertices of the bipartite graph of \(D\) are the columns \((j,f)\) and rows \((i,h)\) with \(f,h\in F\), joined when \(h=a_{ij} f\).
The degrees on the column and row sides are \(r,k\), respectively.
The graph is a forest since a closed walk without immediate reversals would give a nonempty reduced word in the distinct free letters and their inverses equal to the identity.
Use the entries of each vertex as an entire vector on \(G\) with \(m\) types when working with (1).
The operator \(A\) acts at a fixed tree column and commutes with the maps on the tree coordinates.

Put \(d=r-1,\ e=k-1\).
In each component choose an end and give each vertex one parent toward that end.
For instance fix an infinite simple ray and move toward it, and along it toward infinity.
Each column has \(d\) child rows, each row \(e\) child columns.
Split \(D^*\) at each column into the value of its parent row and the sum of the values of its child rows.
The former has two-norm \(\sqrt e\) times the norm of the row field and the latter has two-norm at most \(\sqrt d\) times that norm by Cauchy–Schwarz and disjointness of the child sets.
Thus \(DD^*\ge\lambda I\), and \(\|D\|\le\sqrt{rk}\) also follows directly by Cauchy–Schwarz at each row.
The kernel of \(D\) on the column side has summed trace \(k-r=1\) by polar decomposition.
On the orthogonal complement the spectrum of \(D^*D\) is in \([\lambda,rk]\).
Exactly as in [C1417](Yin_C_A1417_v1.md#statement), use the two spectral summands in the product with the independent coefficient algebra.
The first contributes \(\mu_A\), and the other has mass \(rm\) and spectrum in \([\lambda,rk+M]\), proving (2).
The coefficient estimate follows by counting \(r\) signed occurrences in each of \(k^2\) entries of \(D^*D\) before collection.

On the column side the following opposite comparison holds on finite vectors for \(1<p<2\).
Separate a row of \(D\) into the value of the parent column and the sum over its child columns.
In the \(p\)-norm the parent term has norm \(d^{1/p}\|f\|_p\), and the child sum has norm at most \(e^{1-1/p}\|f\|_p\) by Hölder's inequality and disjointness.
Thus
\[
             \|Df\|_p\ge (d^{1/p}-e^{1-1/p})\|f\|_p .                     \tag{5}
\]
The bound holds also with the \(G\) and matrix coordinates, by doing the sums over all of them.
Take \(p=2/(1+\epsilon)\), and \(r\) sufficiently large that the coefficient in parentheses is strictly positive.
If \(f\) has at most \(N\) nonzero scalar entries then \(Df\) has at most \(rN\).
Hence
\[
 \langle H f,f\rangle\ge\|Df\|_2^2
       \ge (rN)^{1-2/p}(d^{1/p}-e^{1-1/p})^2\|f\|_2^2 .
\]
This proves (3), with no lower bound required on the spectrum of \(A\).

For attribution, [Banks, Garza-Vargas and Mukherjee, §3.1, p. 10](../literature/pdf/BGVM20--arxiv-v2.pdf#page=10) give the zero atom on the universal cover of the complete bipartite graph with zero vertex potential.
Here their two sizes are \(r,k\) and their normalized mass is \((k-r)/(k+r)\) for the full bipartite adjacency.
The direct comparison above gives the required kernel and gap without invoking their spectral theorem.

### Lifting by signed copies

We now choose a root column in each component and use parents toward this root.
For a prescribed output field \(y\) on the columns, write \(f_v\) for the desired input at column \(v\) and \(z_u\) for the intermediate field at row \(u\).
Use the identities
\[
  \sum_{u\text{ child of }v} z_u=y_v-A f_v-z_{\rm parent\ of\ }v,\qquad
  \sum_{v\text{ child of }u} f_v=z_u-f_{\rm parent\ of\ }u .               \tag{6}
\]
The parent row term is absent at a root, where \(f_v=0\) is prescribed.
Solving (6) is sufficient, since the second equation gives \(z=D f\), and then the first gives \(H f=y\).

For each original type and at each tree column, distribute the individual terms of the first right side of (6) to distinct child rows, putting zero at the remaining child rows of that type.
Split each entry of \(A\) into its signed group elements with multiplicity.
Thus this needs at most \(M+2\) rows per type, and they are available when \(d\ge\lceil M\rceil+2\).
The assignment of terms to children is fixed independently of \(y\), with each translation acting on all \(G\) sites.
At a tree row distribute the two terms in its equation to distinct child columns for each type.
Proceed away from the roots.
By induction every entry is zero or a signed copy of one prescribed coordinate.
No addition is used in making those copies.
The sums in (6) are finite and the two identities hold on every abelian group, proving part 3.

### Controlling the number of copies

Give weight one to each tree column occurring somewhere in \(T\) and zero elsewhere.
Write \(N_v\) or \(N_u\) for the total weight at and below a vertex.
There are at most \((rk+M)N\) weighted columns, by the number of entries touched in one row of (1).
In (6) use the children with the smallest total weights whenever distributing a list of terms.
Put
\[
               \alpha=1/2+\epsilon,\qquad a=d-M-1,\qquad b=e-1 .
\]
Below a column, every child used has total weight at most \(N_v/a\).
Indeed even the last chosen child has at least \(d-(M+2)+1=a\) positions of no smaller weight in the same list of children, including its own position.
Below a row the corresponding bound is \(N_u/b\).
Take \(r\) large enough for \(a,b>0\) and
\[
             M a^{-\alpha}+d^{1-\alpha}b^{-\alpha}\le1/2,\qquad
             b^{-\alpha}+e^{1-\alpha}a^{-\alpha}\le1/2 .                \tag{7}
\]
They hold eventually since \(2\alpha>1\).
All choices are effective by strict comparison for large \(r\).

Follow one scalar copy at a vertex through all its uses in (6), counting the input copies occurring at weighted tree columns.
The translated terms cause no extra multiplicity beyond their signed occurrences, because each group translation is a permutation.
We claim that the count starting at any nonroot vertex \(w\) is at most \(2N_w^\alpha\), including the current copy if counted.
For zero weight throughout the subtree there is nothing to prove.
For positive weight use induction on the maximum distance down to a weighted column.

* At a column \(v\), a copy in \(f_v\) contributes via \(A\) to at most \(M\) row children.
  As the subtracted parent value in the second equation of (6), it also contributes to one column grandchild via each row child \(u\).
  The sum of the powers of the weights at these destinations is at most
  \[
                 M(N_v/a)^\alpha+\sum_{u}(N_u/b)^\alpha
                      \le (M a^{-\alpha}+d^{1-\alpha}b^{-\alpha})N_v^\alpha
  \]
  by concavity.
* At a row \(u\), a copy in \(z_u\) contributes to one column child and to one row grandchild via each of its \(e\) column children.
  The corresponding upper bound is
  \((b^{-\alpha}+e^{1-\alpha}a^{-\alpha})N_u^\alpha\).

By (7) the induction costs at most \(N_w^\alpha\) below the vertex, leaving room for the current copy.
A prescribed \(y\)-coordinate first enters one row child, also at a root.
This proves (4) by setting \(y\) to zero outside \(S\) and discarding the values of \(f\) outside \(T\).
The resulting map is a right inverse since these discarded values are never read by the rows in \(S\).
No two prescribed coordinates can ever occupy the same entry of this inverse.

### A lower bound for the number of copies

Take \(A=0\), \(m=1\).
In one component rooted at a column \(o\), take all columns through generation \(l\), where a generation is two edge steps, giving a set \(S\) of size
\[
                        N=1+r e\sum_{j=0}^{l-1}(de)^j .
\]
Use the identity position in \(G\).
Take \(x\) supported there with value \((-1/e)^j\) in generation \(j\).
Then \(Dx\) vanishes inside the ball because each parent value is cancelled by its \(e\) children.
Only rows immediately beyond the ball contribute, with absolute value \(e^{-l}\).
Thus \(\|Hx\|_\infty\le r e^{-l}\).
For any right inverse of \(H_{S,T}\) its column solving for the unit vector at \(o\) must have absolute sum at least \(e^l/r\), by pairing with \(x\) and using selfadjointness.
This is of order at least \(N^{\log e/\log(de)}\) with exponent strictly greater than \(1/2\).
For a signed inverse this is a bound on the number of copies.

### Residues and transfer of lower bounds

Each finite output selection modulo \(q\) is the image of the uniform law on the corresponding finite input group by a surjective homomorphism, so it is uniform by equality of the fiber sizes.
This proves independence and the entropy assertion, including conditioning on an infinite past by finite-set limits.
The assertion with all divisors follows by taking the common multiple first.

For \(A=B^*B\), positivity is automatic and
\[
                  \mathcal P(A)=2\mathcal P(B),\qquad
                  \|A\|_1\le\|B\|_1^2 .
\]
Take \(M\) to be the latter square.
The direct product of the given torsion-free group with the free group is again torsion-free.
The additive correction in (2) is bounded at these fixed size and coefficient bounds, which gives both implications back to arbitrary integral \(B\), including explicit bounds when provided on the tests.
The forward implications are by inclusion.
This proves the two equivalences with the quantifiers over torsion-free groups.
It also preserves individual divergence and gives a comparison of bounded-complexity families on a single group \(G\) with such families on a single enlargement \(F\times G\).

In particular, on \(N\) rows the distance of any one row from the span of the others is at least \(cN^{-\epsilon}\).
Indeed the norm of the full row combination is at least the norm after restriction to the same columns, and the coefficient vector has norm at least one.
Neither (3) nor exact congruence independence supplies a bound independent of \(N\) for real prediction in [C2858](Yin_C_A2858_v1.md#conditional-entropies-and-linear-prediction).
The [finite lattices of C1203, (7)](Yin_C_A1203_v1.md#the-rank-losses-at-the-primes) use Gram pairings of arbitrary columns under a frame identity.
They are not restricted to these coordinate rows.

## Current assessment

[Selected decision](#decision-reviewed-signed-lifts)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-01T03:40 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Low spectrum with its original trace mass, a finite-section bound of arbitrarily small exponent, a signed section for all configurations, simultaneous congruences, and the two torsion-free equivalences. |
| argument | [Argument](#argument) | Two inequalities on a biregular tree, recursive distribution of signed terms using subtree weights, a radial lower estimate and the logarithmic comparison. |
| support | [C2608](Yin_C_A2608_v1.md#decision-reviewed-translated-columns) | Tree incidence with two distinct roles in the finite and Hilbert settings. |
| support | [C1417](Yin_C_A1417_v1.md#decision-reviewed-tree-erasure) | Earlier tree boundary sum with an independent group operator. |
| support | [BGVM20](../literature/pdf/BGVM20--arxiv-v2.pdf#page=10) | Section 3.1 for the zero atom of the bipartite tree, proved here by an elementary estimate. |
| support | [C2858](Yin_C_A2858_v1.md#decision-reviewed-rounded-entropy) | Real prediction distances and the order of the two limits. |
| support | [C1203](Yin_C_A1203_v1.md#decision-reviewed-integral-frames) | Different congruence data on Gram pairings of finite column lattices. |

### Decision reviewed-signed-lifts

| Field | Value |
| --- | --- |
| date | 2027-01-01T03:48 |
| status | proved |
| reason | The finite sections and integral lifts coexist with the original law plus a gapped summand. The reduction preserves both lower-bound questions without an equivariance requirement on the lifts. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Low spectrum with its original trace mass, a finite-section bound of arbitrarily small exponent, a signed section for all configurations, simultaneous congruences, and the two torsion-free equivalences. |
| argument | [Argument](#argument) | Two inequalities on a biregular tree, recursive distribution of signed terms using subtree weights, a radial lower estimate and the logarithmic comparison. |
| support | [C2608](Yin_C_A2608_v1.md#decision-reviewed-translated-columns) | Tree incidence with two distinct roles in the finite and Hilbert settings. |
| support | [C1417](Yin_C_A1417_v1.md#decision-reviewed-tree-erasure) | Earlier tree boundary sum with an independent group operator. |
| support | [BGVM20](../literature/pdf/BGVM20--arxiv-v2.pdf#page=10) | Section 3.1 for the zero atom of the bipartite tree, proved here by an elementary estimate. |
| support | [C2858](Yin_C_A2858_v1.md#decision-reviewed-rounded-entropy) | Real prediction distances and the order of the two limits. |
| support | [C1203](Yin_C_A1203_v1.md#decision-reviewed-integral-frames) | Different congruence data on Gram pairings of finite column lattices. |
| review | [R2854](../audits/reviews/Yin_R_A2854_v1.md#finding) | The full proof, effective constants, modular statement, transfer and comparison with the bipartite cover. |

---
author: Yin
---

# Large Smith factors in random maximal minors of a tensor square

On 29 December 2026 UTC I continued [S10](../strategies/Yin_S_A0010.md#route) for Yin on [A0002](../tasks/Yin_T_A0002_v2.md#contract).
[C2225](Yin_C_A2225_v1.md#statement) found a linear loss modulo two on typical bases of a hypothetical scalar zero divisor.
Here the tensor square forces loss at every prime and every depth.
The estimate depends polynomially on the prime power because each binary digit of a cross ratio costs a bounded number of columns.

## Statement

Let \(G\) be countable torsion-free amenable and let \(0\ne x\in\mathbb C[G]\) have a nonzero right annihilator in \(\mathbb C[G]\).
Put \(X=x\otimes x\), \(S=\operatorname{supp}X\).
Use the columns of left multiplication by \(X\) on \(G^2\).

### Four columns

For each integer \(Q\ge2\) there is an independent set \(K\) of columns and four more distinct columns giving, modulo the span of \(K\), the configuration
\[
           (1,0),\quad (0,1),\quad (1,1),\quad (1,Q+1)                \tag{1}
\]
up to isomorphism of spans and rescaling of individual columns.
All labels used, including \(K\), lie in
\[
              \bigcup_{0\le j\le C\log Q} D_0\eta^j                 \tag{2}
\]
for a fixed finite \(D_0\subset G^2\), \(\eta=(1,h)\) of infinite order and a fixed \(C\).
For algebraic coefficients at least \(c\log Q\) columns are necessary even without the location requirement, for some \(c>0\).

### Sampling

Use any left Følner sequence \(F\) in \(G^2\), \(n=|F|\), and
\[
 T=T_F:\mathbb C[F]\longrightarrow\mathbb C[SF],\qquad f\longmapsto Xf,
 \qquad d=\operatorname{rank}T .
\]
Choose \(d\) rows \(I\) and \(d\) columns \(J\) with \(\Delta_{IJ}=\det T_{I,J}\ne0\) with probability proportional to \(|\Delta_{IJ}|^t\), \(0\le t\le2\).
All probability bounds hold for each such \(t\), uniformly for sufficiently late \(F\).
Constants can depend on \(x,G\) and the coefficient field.
The [dispersion conclusions (1) and (2) of C2225](Yin_C_A2225_v1.md#dispersion) hold for \(X\) with arbitrary complex coefficients.
These include a lower bound proportional to \(n\) for the variance of the logarithm, an exponential upper bound on the probability of being within a sufficiently small exponential factor of the minimum absolute minor, and a gap bounded below by a positive constant times \(n\) between the log count and the Shannon entropy for squared volume.
For algebraic integer coefficients its inequality (3) for the mean logarithmic determinant also holds for \(X\) over any number field containing the coefficients.

Suppose now that \(x\) has algebraic integer coefficients in a number field \(k\subset\mathbb C\).
There are a finite \(D\subset G^2\), constants \(c,\epsilon>0\) and an integer \(C\ge2\) as follows.
Write
\[
     \delta_F=\max_{a\in D}\frac{|aF\setminus F|}{n},\qquad
     B_F=\min\{n^\epsilon,\exp(c/\delta_F)\},                       \tag{3}
\]
using \(+\infty\) for the second bound if \(\delta_F=0\).
At a nonzero prime ideal \(\mathfrak p\) of the integers of \(k\) work over the local discrete valuation ring, writing \(v_{\mathfrak p}\) for its valuation with value one on a uniformizer.
The primitive lattice of a subspace over \(k\) is its intersection with the coordinate lattice.
Use the following three square matrices of size \(d\).

* \(T_{I,J}\).
* \(R_J\), obtained by restricting a row basis of the primitive lattice of the row space to \(J\).
* \(L_I\), obtained by restricting a column basis of the primitive lattice of the column space to \(I\).

Order the Smith exponents of each matrix from smallest to largest.
With probability at least \(1-\exp(-\sqrt n)\), **simultaneously** for all rational prime powers \(q=p^a\le B_F\), \(a\ge1\), and all \(\mathfrak p\) above \(p\), each of the three matrices has
\[
       \text{at least } c n q^{-C}\text{ exponents at least }
                              a v_{\mathfrak p}(p).                  \tag{4}
\]
Also
\[
 v_{\mathfrak p}(\Delta_{IJ})-\min_{\Delta_{I'J'}\ne0} v_{\mathfrak p}(\Delta_{I'J'})
          \ \ge\ 2 c n q^{-C}a v_{\mathfrak p}(p).                 \tag{5}
\]
For a fixed finite set of prime powers the exceptional probability can be taken exponentially small in \(n\), with a rate depending on the set.

On the same event, for every integer \(2\le u\le B_F\), each matrix has at least \(c n u^{-C}\) singular values at most \(C/u\), where for this assertion the bases defining \(R,L\) are **orthonormal** complex bases of the respective spaces.
Here and below constants can be adjusted jointly.

### Integer consequences and A0002

For \(k=\mathbb Q\) take the two primitive lattices over \(\mathbb Z\).
On the event above, for every integer \(2\le B\le B_F\), the largest \(\lceil c n B^{-C}\rceil\) Smith factors of **each** of the three integer matrices are divisible by
\[
                            \operatorname{lcm}(1,\ldots,B).          \tag{6}
\]
Writing \(s_i\) for the positive Smith factors of any one of them gives
\[
            \frac1n\sum_{i=1}^d \log s_i=O(1),\qquad
            \frac1n\sum_{i=1}^d (\log s_i)^{C+1}
                   \ \ge\ c'\lfloor B_F\rfloor                       \tag{7}
\]
for a constant \(c'>0\).
The first bound holds for every sample.
By (3) the lower bound tends to infinity along **every** Følner sequence.
The statements concern sampled restrictions and do not give a rank loss modulo \(p\) for the whole rectangular matrix.

Consequently A0002 is equivalent to the following test.
For every finitely generated torsion-free amenable \(G\) and every nonzero \(x\) with coefficients in \(\{0,1,-1\}\), there is a left Følner sequence in \(G^2\) along which, for uniform sampling of nonzero maximal minors of the tensor square, the medians of
\[
                       n^{-1}\sum_i(\log s_i)^m
\]
for the **primitive row lattice restricted to \(J\)** stay bounded for each positive integer \(m\).
The bounds may depend on \(m\).
The same equivalence holds for squared volume.

## Argument

### Restricting many functionals at once

Use [C2461](Yin_C_A2461_v1.md#decision-reviewed-tensor-square), identifying the projection columns there with \(y_g=xg\).
In its choice of separation increase the distance so that the columns \(y_g\) at the periodic sites
\[
            \mathcal T=\{t_i h^j:1\le i\le3,\ j\in\mathbb Z\}
\]
have disjoint supports.
Indeed in the finitely generated subgroup used to measure distances we need only exceed the lengths of its elements in \(S_x^{-1}S_x\), where \(S_x=\operatorname{supp}x\).
All three sites and the power \(h\) can be chosen after this increase.
On the sites \(T_0\) of a finite interval of addresses beginning at zero the following rows of values of functionals are available up to individual nonzero factors, with \(e_{i,j}\) coordinate vectors.
\[
 e_{i,j},\qquad b_1e_{1,j}+b_2 e_{2,j}+b_3 e_{3,j},\qquad
                 e_{i,j}-c_{ir,l-j}e_{r,l}.                          \tag{8}
\]
Pair endpoints are distinct and all the displayed coefficients \(b_i,c_{ir,l-j}\) are nonzero.

We will request a bounded number of rows per address and use only a fixed finite set of offsets \(l-j\).
The proof in [C2461 on the periodic set](Yin_C_A2461_v1.md#functionals-on-a-periodic-set) gives the following local data for each request.
Call its sites with nonzero entries the endpoints.
There is a finite list of additional columns to contract so that, also contracting all the other sites of \(T_0\), the endpoints become nonzero on one line, in the proportions (8).
Moreover the proportionality already holds modulo the additional columns alone.
For coordinates the additional list is empty.
For triples use the columns off the circuit support in the translated finite hyperplane calculation of [C2461](Yin_C_A2461_v1.md#two-connected-lists).
The circuit functional vanishes at all other periodic sites.
For pairs take the remaining circuit members in the quotient by the other periodic sites and include the finitely many other sites used in lifting the circuit relation.
The two endpoints stay nonzero even on additionally contracting every other periodic site.
Take fixed translated choices for each type and offset, including any needed sites beyond the interval.

Let \(E\) consist of \(T_0\) and all the additional labels and put \(V=\operatorname{span}\{y_g:g\in E\}\).
Each request together with its additional labels lies in \(F_0 h^j\) for a fixed finite \(F_0\), where \(j\) is its starting address.
We show that the list of rows in (8) can be obtained, up to scale, as a minor on the functional side of [C2461 (1)](Yin_C_A2461_v1.md#argument) using a **fixed** first circuit, independently of the interval length.

Partition the requests by their number at the starting address and the residue of that address modulo a large fixed integer.
In one class the supports of different requests, including all their additional columns, are disjoint, and no column at a site of \(T_0\) meets two of those supports.
Indeed the supports lie in \(S_x F_0h^j\).
Even the sets \(S_x^{-1}S_x F_0 h^j\) are disjoint for distinct starting addresses in a class once the modulus is large enough, since \(h\) has infinite order.

For one class contract all its additional columns and the columns at sites of \(T_0\) outside its endpoint sets.
Each request still gives its nonzero line, and the lines are independent.
To see this group each request with the contracted sites of \(T_0\) whose columns meet its supports.
The groups have disjoint supports since all the site columns are themselves disjoint.
The remaining site columns are disjoint from all groups.
Thus the quotient decomposes on the span in question, and within each group nonvanishing follows from the individual calculation.
Choose the first endpoint for each line, extend these to a basis of the quotient of \(V\) from \(E\), and contract the extension columns.
This gives a map \(V\to\mathbb C^b\) for the \(b\) requests of the class with kernel spanned by columns of \(E\).
It sends the first endpoints to the coordinate vectors and its rows restrict on \(T_0\) to exactly the requested rows up to scale.

Use one more map, the quotient by the span of the \(T_0\) columns, taking a basis of the image from \(E\).
Its rows span the annihilator of that span.
For \(r\) maps in total choose a circuit of \(x\)-columns of length at least \(r+1\), possible by C2461, fixing it for the maximum number of classes.
As there, shorten the circuit if necessary by contracting unused basis columns tensored with \(V\).
After rescaling, the last column is the sum of the \(r\) independent ones.
In their separate copies of \(V\) perform the indicated contractions, retaining the chosen image bases, and contract the last column tensored with \(V\).
This gives the coordinate list modulo the joint image of \(V\) under the maps.
It is dual to their combined row list by the same bilinear annihilator calculation as C2461 (1).
On the row side contract the rows of the extra map, which restricts the other rows to \(T_0\) since the site columns are independent.
Thus any minor of the requested list gives the dual minor on the tensor side.
We can combine contractions by lifting bases and discard redundant contraction columns.
All tensor labels are from the fixed first circuit times \(E\).

### A bounded number of operations per digit

Write \(A\) for the last two columns in (1).
We make \([I_2\mid -A^{\mathsf T}]\) on the row side, viewing the rows of values as vectors listed as columns.
Its four vectors are
\[
                        e,\ f,\ -e-f,\ -e-(Q+1)f
\]
for a basis \(e,f\).
The dual gives \([A\mid I_2]\), which we reorder.
Use one stage per binary digit of \(Q+1\) from most significant to least.
Carry \(e,f,z\) between stages, starting with \(z=0\) and replacing \(z\) by \(2z+\xi f\) for digit \(\xi\).
At the end form the two indicated negative sums.
There are boundedly many variable occurrences per stage in this presentation by additions, equalities and setting variables to zero.
Relations define each new variable uniquely from the old ones.
Keep one occurrence for each of the four distinguished vectors.

To implement this with (8), reserve \(P=2^b\) addresses per stage for a sufficiently large **constant** \(b\).
For \(j=aP+i\), \(0\le i<P\), stage \(a\) starting at zero, put
\[
              w_j=c_{11,P}^{\,a}\prod_{k:\,i_k=1}c_{11,2^k}\ e_{1,j}
\]
using binary bits \(i_k\) starting at bit zero.
The pair rows on cube edges in one stage are proportional to differences of the two \(w\)'s.
The same is true of edges between the same positions of successive stages.
At \(j\) divisible by four use pair rows to identify \(e_{2,j},e_{3,j}\) with fixed multiples of \(e_{1,j+1},e_{1,j+2}\), respectively.
As in [C2461 (3)](Yin_C_A2461_v1.md#removing-the-coefficients-from-the-connections) the triple gives \(w_j+\alpha w_{j+1}+\beta w_{j+2}\) with fixed nonzero \(\alpha,\beta\).
The stage factor cancels.
For a relation \(x'=y'+z'\) impose
\[
       x'+\alpha v+\beta w=0,\qquad y'+\alpha v=0,\qquad z'+\beta w=0
\]
with fresh variables \(v,w\), setting the unused terms to zero by coordinate rows.
This also gives subtraction.

Here are explicit choices to connect equal occurrences.
Use sufficiently many low bits for separate blocks of four for triples and for single slots, with all higher bits zero.
Use two disjoint sets of slots for transfers of \(e,f,z\), switching the input and output sets on alternate stages.
Connect each output slot to the corresponding input of the next stage by one interstage edge.
Within a stage allocate one extra high bit per symbol whose occurrences are to be identified, using a fixed upper bound on the number of symbols.
Join each occurrence to its copy with just that extra bit set.
For this symbol connect the copies by a tree in the cube of low bits with that extra bit set and all other extra bits zero.
Such trees for different symbols are disjoint and avoid the original slots.
This fixes \(b\) independently of the digits.
Contracting the difference rows identifies exactly the required occurrences.
Contracting the triple and zero relations then leaves the stated four vectors up to scale, with possible unused free variables that do not affect their span.

All operations use a bounded number of requests per address with a fixed set of offsets.
The interval has length \(O(\log Q)\).
The previous construction gives (2) by including the fixed first labels and the finite set of second prefactors in \(D_0\).

### Ratios of basis determinants

Set \(A_0=K\sqcup\{1,2,3,4\}\) using the numbers to label the four retained columns.
Write \(l=|K|+2\) and \(h_{ij}\) for the signed determinant on \(K,i,j\) in order in coordinates on the \(l\)-dimensional span.
All six determinants are nonzero.
Rescaling cancels in
\[
                        \frac{h_{12}h_{34}}{h_{13}h_{24}}=-Q .        \tag{9}
\]
Indeed in (1) the four determinants in this order are \(1,Q,1,-1\).
Even if the realization was made over \(\mathbb C\), this identity holds in coordinates over the original coefficient field.

For algebraic coefficients clear a common denominator of \(X\) without changing the ratio.
Choose coordinates by selecting \(l\) independent rows on \(A_0\).
Every nonzero determinant of order \(l\) of this convolution has absolute value between \(H^{-(d_k-1)l}\) and \(H^l\) in the given embedding.
Here \(d_k\) is the degree of a number field of definition and \(H\ge2\) bounds the column norms at all embeddings.
The upper bound follows from the volume inequality for the columns, and the lower bound follows by taking the nonzero integral norm.
Thus \(Q\le H^{2d_k l}\), proving the lower bound on cost.

The only place the field exclusion in the proof of [C2225](Yin_C_A2225_v1.md#two-basis-choices-and-a-fixed-set-of-columns) enters is to ensure the six absolute values are not all equal.
Take \(Q=2\) in (9).
It gives this inequality, at every embedding when applicable.
The tensor square is nonzero with a nonzero right annihilator.
For its transpose we can apply the same proof to \(x^\vee=\sum_g x_g g^{-1}\), which has such an annihilator by the rank and finite kernel argument in that same section of C2225.
Thus the dispersion proof there applies throughout, including its passage to the mean logarithmic determinant with the rank and the minimum minor norm taken for \(X\).

### Local relations to a prescribed depth

Use now the algebraic integer hypothesis.
We work with the list \(Y=T\) and then \(Y=T^{\mathsf T}\), using the corresponding infinite convolution at sites where its columns are present in full.
Fix \(q=p^a\) and \(\mathfrak p\) as in (4), set \(Q=q^2\) and take (1) for the indicated list.
Write \(\mathcal O,\pi,v\) for the local ring, a uniformizer and its valuation.
Use as coordinates for the \(h_{ij}\) a row basis matrix \(M\) of the primitive lattice of the row space on \(A_0\).
Putting \(b=a v(p)\), we have
\[
               v(h_{12})-v(h_{13})+v(h_{34})-v(h_{24})=2b .
\]
One difference is at least \(b\).
For its first determinant let \(J_0\) be the corresponding basis of \(A_0\).
The second determinant replaces one column.
By the formula for a coordinate via column replacement, \(M_{J_0}^{-1}\) takes an integral column to a vector having some entry of valuation at most \(-b\).
Multiply this vector by a power of \(\pi\) so its minimum entry valuation is zero.
The result \(u_0\) has a unit entry and \(M_{J_0}u_0\in\pi^b\mathcal O^l\).

Every member of the full primitive row lattice of \(Y\) restricts to the local primitive lattice on a complete translated copy of \(A_0\).
If the sampled column basis contains \(J_0\) there, the translated vector \(u_0\) extended by zero on the remaining sampled columns therefore maps into \(\pi^b\) times the coordinate lattice under the restricted primitive basis matrix.
The same is true under the sampled square submatrix of \(Y\), since its rows come from integral rows.
Disjoint copies give linearly independent reductions of these vectors modulo \(\pi\).
For a nonsingular integral square matrix the dimension modulo \(\pi\) of reductions of vectors mapping into \(\pi^b\) times the lattice is exactly the number of Smith exponents at least \(b\), by diagonal reduction.
This gives the desired counts from successes on disjoint copies, using invariance of Smith factors under transpose.
Also [C2225 on primitive lattices](Yin_C_A2225_v1.md#primitive-lattices-and-lost-dimensions) gives
\[
             v(\Delta_{IJ})-\min_{\Delta_{I'J'}\ne0} v(\Delta_{I'J'})
                        =v(\det L_I)+v(\det R_J).
\]
Thus both counts contribute to (5).

For the complex estimate use \(Q=u^2\).
By (9) one of the two ratios of absolute determinants is at most \(1/u\), taking the smaller products over the larger.
More precisely one of \(|h_{13}/h_{12}|,|h_{24}/h_{34}|\) is at most \(1/u\).
Use the basis \(J_0\) from this numerator and express the replacing column from the denominator in that basis.
Its coordinate vector has norm at least \(u\).
After normalization the resulting unit vector on \(J_0\) maps to that one additional column divided by a scalar of modulus at least \(u\).
This identity holds also under every row combination on the full list.
On disjoint successful copies the normalized vectors are orthonormal, and the additional columns have distinct labels.
Thus on their span the restricted orthonormal row basis matrix has norm at most \(1/u\), by comparison with the full orthonormal matrix on the additional labels.
For the sampled square the corresponding bound is \(\|X\|_1/u\), using the sum of absolute coefficients to bound the norm of the full convolution and its transpose.
The variational characterization of singular values gives the asserted count.

### Uniform probability over growing ranges

We verify the number of successes quantitatively.
In either orientation write \(S_0=S\) or \(S^{-1}\) for the corresponding propagation set.
As in [C2225](Yin_C_A2225_v1.md#two-basis-choices-and-a-fixed-set-of-columns), take \(B=A_0\cup S_0^{-1}S_0 A_0\) and a finite \(E\) containing \(1\) such that \(Eg\subset F\) puts \(Bg\) in the column domain and \((S_0A_0)g\) in the row domain.
For the coordinate domain \(SF\) it suffices to test membership in \(F\) after multiplication by \(s_0^{-1}\) for any fixed \(s_0\in S\).
For a scale \(w=q\) or \(u\) both \(B,E\) therefore lie in a union as in (2) with fixed prefactors and \(0\le j\le C_1\log w\).
Include those prefactors and \(\eta\) in \(D\) for each orientation.

At most \(C_2 n\delta_F\log w\) anchors \(g\in F\) fail the test.
Indeed first follow \(\eta^j g\) until the first exit from \(F\).
At each step at most \(n\delta_F\) can exit for the first time, by injectivity of translation.
On paths staying inside, each prefactor test at each step loses at most \(n\delta_F\) more.
Hence at least \(n/2\) anchors pass for \(w\le B_F\) if \(c\) in (3) is small enough.
Greedy packing gives at least \(c_1 n/(\log w)^2\) disjoint \(Bg\), since each choice removes at most \(|B|^2\) candidates including itself.

Given all basis choices outside \(Bg\), the probability of containing \(J_0g\) is at least
\[
  2^{-|B|}\min(1,\gamma^2),\qquad
  \gamma^{-1}=\sum_{\substack{B'\subseteq B\\ |B'|=l}}|\det Z_{:,B'}|
\]
by [the conditional estimate in C2225](Yin_C_A2225_v1.md#a-uniform-conditional-probability).
Here \(Z\) consists of row combinations supported on \(B\) giving the identity on \(J_0\), suppressing translations.
Choose \(l\) rows meeting \(A_0\) invertible on \(J_0\) and multiply them on the left by the inverse of that square.
The required rows are complete with support in \(B\).
Each determinant in the sum is a ratio of two determinants of order \(l\) of the original convolution.
By the field norm estimate above it is bounded in absolute value by \(H^{d_k l}\).
As \(l,|B|=O(\log w)\), the probability is at least \(w^{-C_3}\) for a fixed \(C_3\).

For \(N\) disjoint trials and \(M_0\) successes, iterating this conditional estimate gives
\[
            \mathbb E e^{-M_0}\le
            \exp\big(-(1-e^{-1})Nw^{-C_3}\big)
\]
as the unrevealed exterior choices can be averaged out.
Thus at least \(c_2 n w^{-C}\) successes occur except with probability at most \(\exp(-c_2 n w^{-C})\) by Markov's inequality, taking \(C\) sufficiently large and \(c_2>0\) sufficiently small.
Use the separate column and row basis laws of C2225, whose product gives the sampling law in the statement.
Taking \(\epsilon<1/(4C)\), a union over the two lists, the integer scales and at most \(d_k\) primes of \(k\) over each rational prime costs at most \(\exp(-\sqrt n)\) in total for large \(n\).
For a fixed finite set each rate is positive.
Enlarge \(C\) and decrease \(c,\epsilon\) as needed for all the conclusions.

### Combining primes

In the integer case the primitive lattices localize to the ones used above, by clearing denominators prime to \(p\).
The \(p\)-valuations of the positive Smith factors in divisibility order are the ordered local exponents.
Consequently (4) for all prime powers up to \(B\) holds on the same last \(\lceil c n B^{-C}\rceil\) indices, proving (6).
The logarithm of the least common multiple is bounded below by an absolute positive constant times \(B\).
Indeed each \(\binom Bi\) divides it, since counting multiples of each \(p^j\) in the factorials gives a difference of floors equal to zero or one, zero for \(p^j>B\).
The largest binomial coefficient is at least \(2^B/(B+1)\).
This proves the second estimate of (7) with \(B=\lfloor B_F\rfloor\).
The first follows from the volume bound on \(|\Delta_{IJ}|\) and the fact that both primitive basis determinants divide it by integer Smith reduction.

Under A0002 the nonzero \(x\) in the test has independent translates.
Their tensor products are independent, so the primitive row lattice is the full coordinate lattice, and all its factors are one.
Conversely any failure gives a signed witness in a finitely generated torsion-free amenable group by restricting the group and applying [C96](Yin_C_A0096_v1.md#decision-alternating-coefficients) on a finite direct power.
For that witness (7) forces divergence of the medians for \(m=C+1\) along every sequence, for either stated sampling law.
This proves both equivalences.

## Current assessment

[Selected decision](#decision-reviewed-smith-tails)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T21:42 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Location and cost of four columns, determinant dispersion, simultaneous Smith and singular value tails, consequences for integer matrices and A0002. |
| argument | [Argument](#argument) | Simultaneous restriction of functionals, binary construction, basis exchange, field norm estimates, sampling and the common tail in divisibility order. |
| dependency | [C2461](Yin_C_A2461_v1.md#decision-reviewed-tensor-square) | Periodic sites and finite witnesses, tensor realization of a dual list and the three-term relation. |
| dependency | [C2225](Yin_C_A2225_v1.md#decision-reviewed-minor-dispersion) | Transpose annihilator, dispersion after replacing the field step, conditional sampling of local bases, primitive lattices and minimum valuation. |
| dependency | [C96](Yin_C_A0096_v1.md#decision-alternating-coefficients) | Equivalence of complex and signed counterexamples allowing finite direct powers. |

### Decision reviewed-smith-tails

| Field | Value |
| --- | --- |
| date | 2026-12-29T21:45 |
| status | proved |
| reason | The repeated finite operations share one first circuit because disjoint local spans survive each simultaneous quotient. The resulting determinant ratios force independent relations to the specified valuation depths. R2435 verifies both orientations, the growing range and the median tests. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Location and cost of four columns, determinant dispersion, simultaneous Smith and singular value tails, consequences for integer matrices and A0002. |
| argument | [Argument](#argument) | Simultaneous restriction of functionals, binary construction, basis exchange, field norm estimates, sampling and the common tail in divisibility order. |
| dependency | [C2461](Yin_C_A2461_v1.md#decision-reviewed-tensor-square) | Periodic sites and finite witnesses, tensor realization of a dual list and the three-term relation. |
| dependency | [C2225](Yin_C_A2225_v1.md#decision-reviewed-minor-dispersion) | Transpose annihilator, dispersion after replacing the field step, conditional sampling of local bases, primitive lattices and minimum valuation. |
| dependency | [C96](Yin_C_A0096_v1.md#decision-alternating-coefficients) | Equivalence of complex and signed counterexamples allowing finite direct powers. |
| review | [R2435](../audits/reviews/Yin_R_A2435_v1.md#finding) | Independent inspection of the full statement and proof, including all three matrices, field and probability estimates, and the declared interfaces. |

---
author: Yin
---

# Exact transfer of omitted logarithms to four signed terms at every vertex

For [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md), a weighted shift around a cycle gives a selfadjoint matrix over the original group.
Each step is a signed permutation with group labels composed with a normalized Hadamard matrix on pairs.
The singular values of the original input determine the logarithm at the center of the resulting spectrum.
With one independent infinite cyclic phase there is also a formula for the whole spectral law.

## Statement

Let \(\Gamma\) be any discrete group and \(B\in M_k(\mathbb Z\Gamma)\) with \(k\ge1\).
Use left convolution, regular trace summed on matrix diagonals, \(\operatorname{rk}\) for the trace dimension of the closed image, and
\[
          \mathcal P(B)=\int_{(0,\infty)}\log t\,d\mu_{|B|}(t)
\]
for the omitted logarithm.
Set \(r=\operatorname{rk}B,\ \nu=k-r\).
Let \(d\) be the maximum of the sums of absolute coefficients in any one row or column of \(B\).
Use integers
\[
           M=2^s>2d,\qquad s\ge1,\qquad
           m=kM,\qquad N\ge4s,\quad 4\mid N,\qquad D=Nm.
\]

There is a selfadjoint \(D\)-square matrix \(Y\) over \(\mathbb Z\Gamma\) in the following class.
It is supported between successive layers of a cycle of length \(N\), each of size \(m\), with the adjoint labels on reverse edges.
Every row has four nonzero entries in distinct columns, each a signed group element.
The underlying finite graph is simple and bipartite.
One has \(\|Y\|\le 2\sqrt2\) and
\[
 \begin{split}
      \nu(Y)&=2h,\\
      \mathcal P(Y)&=\tfrac12(D-2h)\log 2+2L+2h\log(N/2),
 \end{split}                                                         \tag{1}
\]
where \(\nu(Y)\) denotes the trace of the kernel projection, and
\[
           h=2\nu,\qquad
           L=(m-2\nu)\log2+2\mathcal P(B)+2r\log(2/M).                \tag{2}
\]
In particular injectivity is preserved, and (1) holds also at negative infinity.
For matrices with all labels in a fixed finite set, the output labels can likewise be taken in a fixed finite set, regardless of the sizes and \(N\).

Consequently, over any fixed group or any class of groups, both of the following tests can be restricted to these selfadjoint four-term matrices.

* Individual finiteness of the omitted logarithm.
* A finite lower bound in terms of order and absolute coefficient sum, with only the order needed on this restricted family.

Explicit bounds transfer in both directions.

### Version with a circle variable

Over \(\Gamma\times\mathbb Z\) there is a second choice with all the same structural conclusions, using (1) with
\[
                     h=\nu,\qquad
             L=2\mathcal P(B)+r\log(8/M^2).                           \tag{3}
\]
Here is its law.
Write \(\mu_C\) for the spectral measure of \(C=4B^*B/M^2\) with mass \(k\), supported in \([0,1)\).
On the unit circle let \(\rho\) be Haar probability, \(\rho_u\) the Poisson probability with real parameter \(-1<u<1\), and \(\rho_1\) the mass at one.
Thus \(d\rho_u(\lambda)=(1-u^2)|\lambda-u|^{-2}d\rho(\lambda)\) in the open interval.
Use the probability
\[
             \sigma=\frac1m\left((m-k)\rho+
                             \int\rho_{1-2c}\,d\mu_C(c)\right).       \tag{4}
\]
Sample a phase with law \(\sigma\), choose uniformly among its \(N\)-th roots \(\zeta\), and return \(\sqrt2(\zeta+\bar\zeta)\).
This is the spectral law of \(Y\) **divided by \(D\)**.
Its part from the atom at one of \(\sigma\) has mass \(\nu/m\).
The remaining part is equivalent to Lebesgue measure on \([-2\sqrt2,2\sqrt2]\).

Write \(\rho_{\rm ar}\) for the law of \(2\sqrt2\cos\theta\) at uniform angle.
The probability law just obtained has total variation distance at most \(1/M\) from \(\rho_{\rm ar}\), using the supremum over measurable sets.
All moments of orders less than \(N\) agree exactly with this arcsine law.

## Argument

### A compression of signed group permutations

Construct \(M\) unitary monomial matrices \(D_1,\ldots,D_M\) of size \(k\), with signed group entries at the permutation positions, such that
\[
                                \sum_j D_j=2B.                         \tag{5}
\]
View the individual signed occurrences including multiplicity as edges of a bipartite multigraph on the row and column coordinates.
Fill the degree deficits on both sides by arbitrary extra edges to obtain degree \(d\).
There are equally many deficits on both sides.
A positive regular degree allows a perfect matching, since every subset on either side has at least as many neighbors by counting incident edges.
This is the case of the free matroid on the neighbors in [Rado's criterion as stated in ABHJ21, Theorem 2.5](../literature/pdf/ABHJ21--arxiv-v3.pdf#page=4), also seen directly here.
Indeed if a maximum matching missed a vertex, following alternating paths from unmatched vertices on its side would either give an augmentation or reach fewer neighbors than vertices on that side.
Removing the matching and repeating yields \(d\) perfect matchings.
For each use two monomial matrices, agreeing with the signed occurrences on the actual edges and taking opposite scalar units on the fillers.
Pad with opposite pairs of identities.
This proves (5), also for \(d=0\).
In particular \(\|B\|\le d\) by using only the first \(2d\) matrices.

Let \(D_0\) denote the block diagonal with entries \(D_j\).
Let \(J\) insert the normalized uniform vector on the \(M\) indices tensored with a vector on the \(k\) coordinates.
Take the projections
\[
                   P=JJ^*,\qquad Q=D_0^*P D_0 .
\]
They have summed trace \(k\).
By (5),
\[
         J^*D_0J=2B/M,\qquad
         J^*QJ=C=4B^*B/M^2,\qquad \|C\|<1.                            \tag{6}
\]
This is the equal-weight compression in [Low and Chuang, (9)–(10) and Lemma 5](../literature/pdf/LC19.pdf#page=8).
The calculation is direct here, so no finite-dimensional assumption on the group operators is needed.

### Two ways to choose the phase

Form the unitary
\[
                       U=(P+z(I-P))(I-2Q).
\]
Use either \(z=-1\) in the original group algebra or the independent generator of \(\mathbb Z\) in the direct product.
We compute \(h=\nu(I-U)\) and \(L=\mathcal P(I-U)\).

For \(z=-1\),
\[
             (I-U)/2=PQ+(I-P)(I-Q).
\]
Multiplying by the adjoint on the right gives two diagonal blocks, \(PQP\) on \(P\) and \((I-P)(I-Q)(I-P)\) on \(I-P\).
The first has the law of \(C\).
To compute the second, the two Gram products of \((I-P)Q\) between \(Q\) and \(I-P\) have the same positive law by polar decomposition.
Their domain sizes are \(k\) and \(m-k\).
On \(Q\), \(QPQ\) has the same law as \(PQP\) on \(P\), by the two Gram products of \(PQ\) and equality of the sizes.
It follows by taking complements on the respective subspaces that the second block has the law of \(C\) plus \(m-2k\) times the unit mass at one.
Thus \(h=2\nu\) and
\[
              L=(m-2\nu)\log2+\mathcal P(C).
\]
Using (6) on the positive singular values gives (2).

For the independent phase, the trace of \(U^j\) for \(j\ge1\) uses only terms of total \(z\)-degree zero.
All degrees are nonnegative, so by cyclicity and \(P^2=P\),
\[
             \operatorname{Tr}(U^j)=
                 \operatorname{Tr}\big((P(I-2Q))^j\big)
                   =\operatorname{Tr}_k\big((I_k-2C)^j\big),           \tag{7}
\]
where the traces include the group traces.
For the planar Poisson kernel see [Axler, Bourdon and Ramey, (1.15)–(1.16)](../literature/pdf/ABR01.pdf#page=20).
Expanding the two geometric series in the density of \(\rho_u\) gives moment \(u^j\), also true at \(u=1\) by definition.
Thus (7), conjugation for the negative powers and the mass \(m\) identify the normalized law of \(U\) as (4) by trigonometric approximation.

For \(-1<u<1\) the mean of \(\log|1-\lambda|\) against \(\rho_u\) is \(\log(1-u)\).
Indeed expand \(\log|1-a\lambda|\) for \(0<a<1\) and integrate to obtain \(\log(1-au)\).
Pass to \(a\uparrow1\) by boundedness of the fixed Poisson density and convergence of the circle series in \(L^2\), using square summability of the coefficients.
The limit is identified pointwise off one.
For \(c=0\) the point mass contributes one unit of nullity per unit of mass and zero omitted logarithm.
For \(c>0\) the log mean is \(\log(2c)\).
The Haar part has log mean zero.
These integrations over \(c\) are valid even at negative infinity by boundedness of the positive part.
This proves (3).

### The integral matrix on a cycle

Write
\[
                    H=\frac1{\sqrt2}\begin{pmatrix}1&1\\1&-1\end{pmatrix}.
\]
The tensor product of \(s\) such matrices, acting on the auxiliary indices, sends the first coordinate vector to the normalized uniform vector.
It is a product of \(s\) layers, each acting by \(H\) on disjoint pairs covering all coordinates.
It follows that \(P+z(I-P)\) is a product of \(2s\) such layers and a diagonal monomial matrix with entries one and \(z\).
The second factor \(I-2Q\) uses \(2s\) further layers, signs and \(D_0,D_0^*\).
Absorb the monomial factors in the adjacent layers and insert pairs of inverse Hadamard layers to write
\[
                             U=V_{N-1}\cdots V_0
\]
with each \(V_j\) unitary having exactly two nonzero entries per row and per column, signed group elements divided by \(\sqrt2\).
The number of monomial factors absorbed over the entire product is bounded independently of \(s,k,N\).
Their labels use only those of \(B\), their inverses, the identity and the specified phase.
This gives the finite support assertion.

On \(N\) layers of size \(m\), let \(V\) act from layer \(j\) to \(j+1\) modulo \(N\) by \(V_j\), and set
\[
                              Y=\sqrt2(V+V^*).
\]
Compare the cyclic unitary in [Janzing and Wocjan, (6.1)](../literature/pdf/JW07.pdf#page=12), their [selfadjoint part (6.3)](../literature/pdf/JW07.pdf#page=13) and their [choice of gates on p. 75](../literature/pdf/JW07.pdf#page=15).
Here the cycle length is divisible by four, its product can be an arbitrary \(U\) as above, and the normalization clears every square root.
The adjacent layers on the two sides are distinct because \(N\ge4\), so there are exactly four entries per row.
The graph is simple and bipartite by layer parity.
Unitarity gives the norm bound.

Every power of \(V\) with exponent not divisible by \(N\) has zero trace since it changes layers.
On layer \(j\), \(V^N\) is the cyclic product with precisely \(N\) factors, the leftmost \(V_{j+N-1}\) and the rightmost \(V_j\), taking indices modulo \(N\).
This follows by direct iteration, with the indexing point recorded in the [source comparison](../audits/literature/JW07/readme.md#yin).
These products are unitarily conjugate to \(U\).
Thus the normalized law of \(V\) is given by uniform choice of a root as in the statement, for either law of \(U\), by the same moment argument.
In the independent-phase case the strictly positive densities in (4) and the Haar summand give equivalence to Haar measure for the part without atoms.
Uniform root selection preserves that equivalence and the cosine map gives the asserted equivalence on the interval.
The Haar summand alone has mass \(1-1/M\), giving the total variation bound.
Moments of \(Y\) through degree \(N-1\) use only exponent zero after the trace of the powers of \(V\), proving the claim about arcsine moments.

### The two zero roots

For \(\lambda\ne1\),
\[
              \prod_{\zeta^N=\lambda}|\zeta+\bar\zeta|
                =\prod_{\zeta^N=\lambda}|\zeta-i|\,|\zeta+i|
                =|1-\lambda|^2
\]
by evaluating the monic polynomial at \(i,-i\).
At \(\lambda=1\) these two roots give zeros.
Omitting them, the product is \(N^2/4\), since for each root the derivative of \(z^N-1\) has modulus \(N\), and the other omitted root is at distance two.
Passing to the summed traces therefore gives nullity \(2h\), a scaling contribution \((D-2h)\log\sqrt2\) and the two terms from those products in (1).
The positive parts are bounded and \(h\) is finite, so this computation also applies at negative infinity.

### Returning to the original questions

Take \(z=-1\).
The shift construction has remained over the original group.
Equations (1) and (2) give finiteness of either omitted logarithm exactly when the other is finite.
For a nonnegative nondecreasing cost \(J(D)\) on the restricted class, \(r,\nu\le k\), \(h=2\nu\) and \(2/M\le1\) give the explicit bound
\[
             \mathcal P(B)\ge-\frac14\left(
                    J(D)+\tfrac D2\log2+2m\log2+4k\log(N/2)\right).
\]
Use the first allowed \(M\) with \(M>2\|B\|_{\ell^1}\) and \(N=4s\).
Conversely \(\|Y\|_{\ell^1}=4D\), so any original complexity bound applies.
Finite maxima give nondecreasing costs if needed.
All logarithms in this comparison use the summed trace.

The independent phase gives the additional law in (4).
In particular it allows a diffuse selfadjoint output when \(B\) is injective, including an input with divergent logarithm.
This latter choice uses the extra infinite cyclic factor.

## Current assessment

[Selected decision](#decision-reviewed-four-entry-transfer)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T02:53 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Four signed entries per row in the same group, both phase choices, exact kernel and omitted logarithm formulas, spectral law and the two comparisons for the original questions. |
| argument | [Argument](#argument) | Regular matching decomposition, compression, unitary dilation, scalar Poisson moments, cyclic shift, product at the two zero roots and explicit bounds. |
| support | [ABHJ21, Theorem 2.5](../literature/pdf/ABHJ21--arxiv-v3.pdf#page=4) | Independent representatives in a free matroid. The matching argument is included. |
| support | [LC19, Lemma 5](../audits/literature/LC19/readme.md#yin) | Equal-weight unitary compression, computed directly here. |
| support | [JW07, §6](../audits/literature/JW07/readme.md#yin) | Cyclic shift with gates and selfadjoint part, with the direct iteration and different scaling used here. |
| support | [ABR01, pp. 12–13](../literature/pdf/ABR01.pdf#page=20) | Planar Poisson kernel, with the required identities proved by series. |

### Decision reviewed-four-entry-transfer

| Field | Value |
| --- | --- |
| date | 2026-12-31T02:58 |
| status | proved |
| reason | Both phase choices give the stated kernel masses and exact logarithms. The constant phase gives the two reductions on the original group, while the independent generator gives the Poisson law and the comparison with the arcsine law. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Four signed entries per row in the same group, both phase choices, exact kernel and omitted logarithm formulas, spectral law and the two comparisons for the original questions. |
| argument | [Argument](#argument) | Regular matching decomposition, compression, unitary dilation, scalar Poisson moments, cyclic shift, product at the two zero roots and explicit bounds. |
| support | [ABHJ21, Theorem 2.5](../literature/pdf/ABHJ21--arxiv-v3.pdf#page=4) | Independent representatives in a free matroid. The matching argument is included. |
| support | [LC19, Lemma 5](../audits/literature/LC19/readme.md#yin) | Equal-weight unitary compression, computed directly here. |
| support | [JW07, §6](../audits/literature/JW07/readme.md#yin) | Cyclic shift with gates and selfadjoint part, with the direct iteration and different scaling used here. |
| support | [ABR01, pp. 12–13](../literature/pdf/ABR01.pdf#page=20) | Planar Poisson kernel, with the required identities proved by series. |
| review | [R2638](../audits/reviews/Yin_R_A2638_v1.md#finding) | Independent review of both constructions, the root products, all normalizations and transfers, and the four source comparisons including the cyclic index. |

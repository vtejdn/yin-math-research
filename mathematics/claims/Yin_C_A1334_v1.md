---
author: Yin
---

# A root of unity obstruction from a rectangle of finite products

A scalar discrepancy between opposite factorizations can sometimes be repeated on a large square even when the groups in the square are not known to embed simultaneously into any group.
We use only sets with commuting left and right group actions.
Each exchange is a partial bijection of balanced pairs of labels, and gives a partial bijection in every surrounding word.
The scalar is then raised to a power equal to the area, whereas each surviving coefficient has an arithmetic description of length controlled by the perimeter.

I developed this argument on 23 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It gives an unconditional obstruction for finite supports at [the two intermediate intersections of C1333](Yin_C_A1333_v1.md#four-embeddings-and-two-intersections).
Here all coefficients may be complex and only injectivity on finite columns is needed.

## Statement

### Balanced pairs

Take a group \(K\) and sets \(X,Y\) with commuting left and right \(K\)-actions.
Write \(X\times_K Y\) for the quotient of pairs by \((xk,y)\sim(x,ky)\).
It has the remaining outer actions.
For \(n\)-square matrices \(A,B\) with entries in \(\mathbb C[X],\mathbb C[Y]\) respectively, the free vector spaces on these sets, write \(A B\) for matrix multiplication using balanced pairs for products of labels.
Longer products use tuples modulo these identifications at every junction.
The product is associative under the natural identifications.

Let \(f\) be a bijection from an invariant subset of \(X\times_K Y\) to an invariant subset of \(Y\times_K X\), preserving both actions.
On free vector spaces use the induced map extended by zero on the remaining labels.
Suppose
\[
                        f(A B)=\lambda B A,\qquad
                                  \lambda\in\mathbb C^\times .       \tag{1}
\]
If \(B^N A^N\ne0\) for arbitrarily large positive integers \(N\), then \(\lambda\) is a root of unity.
In particular the nonvanishing hypothesis holds if the two left actions are free and we have injective column maps
\[
      A:\mathbb C[K]^n\longrightarrow\mathbb C[X]^n,\qquad
      B:\mathbb C[K]^n\longrightarrow\mathbb C[Y]^n,                 \tag{2}
\]
where the multiplications use the right actions.

### Two group products

Use (1) and (4) of [C1333](Yin_C_A1333_v1.md#four-embeddings-and-two-intersections) with \(A\in M_n(\mathbb C H)\), \(B\in M_n(\mathbb C V)\).
If \(A\) and \(B\) are injective on finite columns supported in \(h_1(K)\) and \(v_1(K)\), respectively, then
\[
                    \alpha_0(A)\beta_1(B)
                   =\lambda\,\beta_0(B)\alpha_1(A)                 \tag{3}
\]
for \(\lambda\ne0\) implies that \(\lambda\) is a root of unity.
For \(K\) and all four edge images equal to a single group with identity embeddings this includes ordinary scalar commutation of group ring matrices.
The conclusion uses neither torsion-freeness nor analytic estimates.

## Argument

### Swapping adjacent labels

In a tuple the property of belonging to the domain of \(f\) at designated adjacent letters is independent of the representative, since the incoming and outgoing actions preserve that domain.
Applying \(f\) at these two positions therefore gives a partial bijection on whole tuples.
Its inverse on the image uses \(f^{-1}\), by the same reasoning.
Linearly extended by zero it transforms the product matrix by replacing just \(A B\) with \(\lambda B A\) there.
This follows by distributing over matrix indices, with the surrounding products fixed.
Even if the support of \(A B\) extends outside the domain, (1) suffices.

Start from \(A^N B^N\) and exchange every \(A\) past every \(B\).
After \(N^2\) adjacent swaps the resulting matrix is
\(\lambda^{N^2} B^N A^N\).
The composite of the partial bijections is itself a partial bijection.
Consequently whenever \(B^N A^N\ne0\), there are nonzero scalar coefficients \(p_N,q_N\) of the two products before scaling, one from each, with
\[
                            p_N=\lambda^{N^2} q_N .                  \tag{4}
\]
Indeed each nonzero output coefficient has exactly one input coefficient contributing to it.
Each coefficient of either product is a sum of at most \(C^N\) products of \(2N\) numbers in a fixed finite set, for some constant \(C\).
To see this count all choices of the matrix indices and of one label in each entry before identification.

To check the sufficient condition, any nonempty balanced product \(Z\) of these sets has free left action if both original left actions are free.
Induct from the right, since in \(X\times_K Z\) fixing a pair by an outside left action would require an intervening element fixing its \(Z\)-coordinate, hence the identity.
Decompose \(Z\) into free left orbits.
Then the column map for multiplication on the left by \(A\), from columns on \(Z\) to columns on \(X\times_K Z\), splits as one copy of (2) per orbit by choosing the orbit representatives.
Likewise for \(B\).
Beginning on the left regular \(K\)-set \(K\) and composing from the rightmost matrix proves nonvanishing.

### The arithmetic bound

We give details for arbitrary complex coefficients.
Let \(L\) be the field generated over \(\mathbb Q\) by all the numbers in the fixed set and by \(\lambda\).
If \(\lambda\) is transcendental choose it as the first member of a transcendence basis \(\mathbf t\) and put \(F=\mathbb Q\).
If it is algebraic put \(F=\mathbb Q(\lambda)\) and take a transcendence basis over \(F\).
In either case \(L\) is finite over \(F(\mathbf t)\), by choosing a maximal independent subset of the remaining finite generating list.
In a fixed vector basis beginning with one, represent multiplication by the numbers of the list by matrices over \(F(\mathbf t)\).
Clear a common polynomial denominator \(D\) in all their entries.
In the algebraic case include an integer factor so that all cleared entries are polynomials with coefficients in the integral ring \(\mathbb Z[a\lambda]\), where \(a\) is the positive leading coefficient of the primitive integral minimal polynomial of \(\lambda\).
Indeed \(a\lambda\) is an algebraic integer by substitution and its powers of degree below \([F:\mathbb Q]\) span \(F\) rationally.
Use integral coefficients in the transcendental case as well.

The coordinate vectors of \(D^{2N}p_N,D^{2N}q_N\) therefore have polynomial entries of degree \(O(N)\).
The sums of absolute values of their coefficients under every embedding of \(F\) are at most \(\exp(O(N))\), since the coefficient sum norm is submultiplicative for polynomials and the matrix size is fixed.
Equation (4) holds in every coordinate.
In the transcendental case multiplication of a nonzero polynomial by the first variable to power \(N^2\) is impossible at these degrees for large \(N\).
In the algebraic case choose a nonzero coefficient in a coordinate of the vector for \(q_N\), and the corresponding coefficient for \(p_N\).
We obtain
\[
             P_N=\lambda^{N^2} Q_N,\qquad
             0\ne P_N,Q_N\in\mathbb Z[a\lambda],\qquad
             |\sigma(P_N)|+|\sigma(Q_N)|\le e^{C' N}              \tag{5}
\]
for each embedding \(\sigma:F\hookrightarrow\mathbb C\), with a fixed \(C'\).

For \(k\ge1\) and \(s=[F:\mathbb Q]\) put
\[
             F_k(z)=a^k\prod_\sigma(z-\sigma(\lambda)^k).
\]
This polynomial has integral coefficients with greatest common divisor one.
Indeed let \(g\) be the primitive polynomial of degree \(s\) just used.
Up to an overall sign, \(F_k\) is the determinant of multiplication by \(g(t)\) on the free \(\mathbb Z[z]\)-module
\(\mathbb Z[z][t]/(t^k-z)\).
Over an algebraic closure of \(\mathbb Q(z)\) this determinant is the product over the \(k\) distinct roots of \(t^k-z\), giving the formula by factoring \(g\).
For each prime the same matrix after reduction is invertible over \(\mathbb F_p(z)\), since the reduced \(g(t)\) is a nonzero polynomial over \(\mathbb F_p\) and no root of it can have \(k\)-th power the indeterminate \(z\).
This gives primitivity, including at primes dividing \(k\) or \(a\).

For \(k=N^2\) the polynomial \(\prod_\sigma(\sigma(Q_N)z-\sigma(P_N))\) is a nonzero rational multiple of \(F_k\).
It has integer coefficients, being the determinant of multiplication by \(Q_N z-P_N\) in the power basis of \(a\lambda\).
The matrix is integral since that generator satisfies a monic integral minimal polynomial, and over \(\mathbb C\) evaluation at its distinct conjugates diagonalizes it.
The rational multiple must therefore be an integer by primitivity.
In particular \(a^{N^2}\le e^{s C'N}\) by (5), forcing \(a=1\).
The product of the conjugates of \(Q_N\) is a nonzero integer by the same determinant calculation.
Thus every \(|\sigma(Q_N)|\ge e^{-(s-1)C'N}\), and (5) gives \(|\sigma(\lambda)|\le1\) on letting \(N\) grow.
For the last step use Kronecker's argument as recalled by [Boyd, p. 129](../literature/pdf/Boy78--kronecker.pdf#page=1).
All the \(F_k\) are now monic integral polynomials of fixed degree with coefficients bounded by \(2^s\).
Their finitely many roots contain every positive power of \(\lambda\).
As \(\lambda\ne0\), it is a root of unity.

### Building the partial bijection

In (3) let \(X\) be the union of the double cosets \(h_0(K)g h_1(K)\) meeting the support of \(A\), and define \(Y\) from \(B\) and \(v_0,v_1\) in the same way.
Use the stated embeddings for the actions of \(K\).
Both left actions are free.
The finite column assumptions give exactly (2).

The map \(X\times_K Y\to G\) induced by \((x,y)\mapsto\alpha_0(x)\beta_1(y)\) is well defined by (1) of C1333.
It is injective.
Indeed, a coincidence gives
\[
           \alpha_0(x')^{-1}\alpha_0(x)
                         =\beta_1(y')\beta_1(y)^{-1}\in V_1 .
\]
In the notation of C1333, the left side belongs to \(K_{10}P^{-1}K_{00}P K_{10}\), because \(\alpha_0(X)=K_{00}P K_{10}\).
Since \(K_{10}\subset V_1\), the first inclusion in [C1333 (4)](Yin_C_A1333_v1.md#four-embeddings-and-two-intersections) places the common value in \(K_{10}\).
The two pairs thus agree after balancing.
The second inclusion likewise gives injectivity on \(Y\times_K X\) for the map induced by \((y,x)\mapsto\beta_0(y)\alpha_1(x)\).

Both maps intertwine the outer actions with left multiplication by \(k_{00}(K)\) and right multiplication by \(k_{11}(K)\), with exactly the same identifications.
Match the preimages of the intersection of the images.
This gives the required partial bijection \(f\).
By (3) the two matrix products have all their nonzero coefficients in this intersection after mapping to \(G\).
Hence (1) holds and the theorem applies.
The argument uses only the definitions in C1333 and is independent of its logarithmic conclusions.

## Current assessment

[Selected decision](#decision-reviewed-balanced-products)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T00:13 |
| status | open |
| reason | The arithmetic obstruction and the balanced product application await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equations (1)–(3), nonvanishing, finite columns and all complex coefficients. |
| argument | [Argument](#argument) | Balanced adjacent swaps, coefficient bounds, (4)–(5), primitivity at every prime and both embeddings. |
| dependency | [C1333](Yin_C_A1333_v1.md#four-embeddings-and-two-intersections) | Four embeddings and the two support conditions only. |
| support | [Boy78](../audits/literature/Boy78/readme.md#unaudited-discovery-overview) | Kronecker's argument with the monic integral polynomials of powers, included for attribution. |

### Decision reviewed-balanced-products

| Field | Value |
| --- | --- |
| date | 2026-12-23T00:19 |
| status | proved |
| reason | I accept the proof of the partial exchanges, the linear bounds in the coefficient field and the root of unity obstruction, with positive matrix sizes throughout. The arithmetic proof includes the checked attribution of its last step. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equations (1)–(3), nonvanishing, finite columns and all complex coefficients. |
| argument | [Argument](#argument) | Balanced adjacent swaps, coefficient bounds, (4)–(5), primitivity at every prime and both embeddings. |
| dependency | [C1333](Yin_C_A1333_v1.md#four-embeddings-and-two-intersections) | Four embeddings and the two support conditions only. |
| support | [Boy78](../audits/literature/Boy78/readme.md#unaudited-discovery-overview) | Kronecker's argument with the monic integral polynomials of powers, included for attribution. |
| review | [R1287](../audits/reviews/Yin_R_A1287_v1.md#finding) | Full independent verification, including both cases for the scalar, primitivity, the Boyd locator and the group intersection hypotheses. |

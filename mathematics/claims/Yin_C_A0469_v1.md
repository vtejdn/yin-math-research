---
author: Yin
---
# The determinant bound forces Galois invariance of algebraic ranks and integrality of eigenvalues

The main agent developed this argument for Yin on 13 December 2026 UTC for the algebraic rank question in [S20](../strategies/Yin_S_A0020.md#route) and the original determinant bound in [A0007](../tasks/Yin_T_A0007_v1.md#contract).
It uses an off-diagonal power as in the [central Fourier calculation](Yin_C_A0451_v1.md#the-determinant-identity), now acting on the kernel of an integral matrix on the group itself.

## Statement

Let \(G\) be any discrete group satisfying \(D(G)\).
Thus for every square matrix over \(\mathbb ZG\), the logarithmic Fuglede–Kadison determinant \(\mathcal P\) with zero singular values omitted is nonnegative, with the canonical group trace summed on the diagonal.
Use left convolution and write \(\nu\) for the corresponding kernel dimension.

1. For a finite rectangular matrix \(A\) over a number field \(K\) with group labels in \(G\), \(\nu(\sigma A)\) is independent of the embedding \(\sigma:K\to\mathbb C\).
   There is no restriction on the operator norm or on the continuous part of the spectrum.
2. Every eigenvalue of any \(T\in M_k(\mathbb ZG)\) is an algebraic integer.
   For an eigenvalue \(\lambda\), all its conjugates have equal nullities of every power of \(T-\lambda I\), with the corresponding conjugate substituted.
   In particular the dimension of each eigenspace is at most \(k/[\mathbb Q(\lambda):\mathbb Q]\).
   Selfadjointness is unnecessary.
3. If an integral group-ring matrix \(A\) has a left inverse after reduction modulo an integer \(q>1\), then its regular operator is injective.
   A right inverse after reduction implies dense image.

The statement concerns the single group \(G\).
No determinant hypothesis on higher direct powers, group approximation, or torsion condition is needed.
Part 3 does not assert that a one-sided inverse modulo \(q\) is a two-sided inverse in that coefficient ring.

## Argument

### An integral test confined to a kernel

Let \(B\) be a rectangular integer group-ring matrix with \(l\) columns, \(Y=B^*B\) and \(E=\ker Y\).
Write \(e\) for the projection onto \(E\).
Let \(V\in M_l(\mathbb ZG)\) preserve \(E\) and suppose that \(V_E=V|_E\) is boundedly invertible there.
Then
\[
                  \operatorname{tr}_E\log|V_E|\ge0,                 \tag{1}
\]
where \(\operatorname{tr}_E\) is the restricted trace, without normalizing the corner.
Indeed, for \(j\ge1\) set
\[
             T_j=\begin{pmatrix}Y&V^j\\0&Y\end{pmatrix}.
\]
Its kernel is \(E\oplus0\).
The lower equation forces the second input into \(E\), and the two terms in the upper equation then belong to orthogonal subspaces \(E^\perp\) and \(E\).
The restriction to the orthogonal complement of this kernel takes values in \(\ell^2(G)^l\oplus E^\perp\) and has dense range there.
Ordering both the effective inputs and outputs as \(E^\perp,E,E^\perp\), it has the form
\[
  \begin{pmatrix}
        Y|_{E^\perp}&0&(1-e)V^j(1-e)\\
        0&V_E^j&eV^j(1-e)\\
        0&0&Y|_{E^\perp}
  \end{pmatrix}.
\]
Dense range follows also by taking the adjoint, since each diagonal block has dense range.
This rearrangement identifies the two copies of \(E\) by the identity and preserves the trace on the support of the absolute value.
By the [bounded triangular formula](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) and [multiplicativity](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation),
\[
          0\le\mathcal P(T_j)
              =2\mathcal P(Y)+j\operatorname{tr}_E\log|V_E|.        \tag{2}
\]
Zero corners can be dropped, and the zero matrix has omitted-zero logarithm zero.
The first term on the right is fixed and finite by \(D(G)\).
Let \(j\) tend to infinity to obtain (1).
In particular there is no contribution growing with \(j\) from small positive spectrum of \(Y\).

### Weights at the embeddings of a number field

Let \(\theta\) generate a number field \(K\) of degree \(b\).
Suppose \(w_\sigma\ge0\), indexed by the complex embeddings of \(K\), have positive sum, satisfy \(w_{\bar\sigma}=w_\sigma\), and obey
\[
             \sum_\sigma w_\sigma\log|\sigma(x)|\ge0
                     \qquad(0\ne x\in\mathbb Z[\theta]).              \tag{3}
\]
Then \(\theta\) is an algebraic integer and all the weights agree.

Use the real embeddings and one complex coordinate from each pair, in the real vector space of dimension \(b\) given by these coordinates.
The additive group spanned by \(1,\theta,\ldots,\theta^{b-1}\) is a full lattice \(\Lambda\) there by the Vandermonde determinant on the distinct conjugates.
If the image of \(\mathbb Z[\theta]\) is not discrete it has a nonzero element arbitrarily close to zero in all coordinates, contradicting (3).
Otherwise it contains \(\Lambda\) with finite index, by reduction into a bounded fundamental domain.
It is a free abelian group of rank \(b\) on which multiplication by \(\theta\) is integral.
Its characteristic polynomial annihilates \(\theta\) by applying the identity to \(1\).

For equality of the weights write \(\bar w=b^{-1}\sum_\sigma w_\sigma\), \(r_\sigma=\bar w-w_\sigma\).
For \(s>0\) take the box whose real coordinates have bounds \(C\exp(sr_\sigma)\), using this bound for both real coordinates of a complex pair.
Its volume is independent of \(s\) since \(\sum_\sigma r_\sigma=0\).
Choose \(C\) so large that the box of half these side lengths has volume greater than the covolume of \(\Lambda\).
Two points in that smaller box then differ by a nonzero lattice vector, by integrating the lattice count on a fundamental domain.
Thus some \(0\ne x\in\Lambda\) satisfies \(|\sigma(x)|\le \sqrt2 C\exp(sr_\sigma)\) for every embedding.
Inserting it in (3) gives
\[
     0\le \log(\sqrt2 C)\sum_\sigma w_\sigma
                 -s\sum_\sigma(w_\sigma-\bar w)^2 .
\]
Taking \(s\) arbitrarily large proves equality.

### Applying the kernel test to scalar restriction

Choose a primitive element \(\theta\) of \(K\), multiplying by a positive integer so that it is integral.
Use the power basis and the rational matrix representation \(\rho\) of multiplication on \(K\).
Then \(\rho(x)\) is integral for \(x\in\mathbb Z[\theta]\).
A positive integer multiple \(B\) of \(\rho(A)\) has entries in \(\mathbb ZG\).
For \(0\ne x\in\mathbb Z[\theta]\) take \(V\) equal to \(\rho(x)\) on each group of \(b\) input coordinates.
This preserves \(\ker B\) and is invertible there since the inverse also preserves the kernel.
An invertible constant change of coordinates identifies \(\ker B\) with \(\bigoplus_\sigma\ker(\sigma A)\), intertwining \(V\) with the diagonal multipliers \(\sigma(x)\).

Although this change of coordinates need not be unitary, it preserves dimensions by polar decomposition.
It also preserves the logarithmic determinant on the kernel.
Indeed its polar part identifies the corners by a unitary between their ranges, and the remaining positive invertible similarity contributes opposite logarithms from the multiplier and its inverse.
Thus (1) gives (3) with \(w_\sigma=\nu(\sigma A)\).
Conjugating all coordinates on the regular Hilbert space intertwines the kernels for conjugate embeddings and preserves their dimensions.
If all weights vanish there is nothing to show, and otherwise the lattice argument proves part 1.

### The eigenvalue and modular consequences

By the [intrinsic algebraicity result C347 v7](Yin_C_A0347_v7.md#statement), eigenvalues of \(T\) under \(D(G)\) are algebraic.
Indeed an eigenvalue of positive kernel dimension has positive Brown mass by the formula there, and a nonzero kernel projection has positive trace.
Let \(p\in\mathbb Z[x]\) be a nonzero integral multiple of the minimal polynomial of \(\lambda\) with the same degree, and put \(B=p(T)\).
On \(E=\ker B\) the operator \(T\) is annihilated by a polynomial with simple roots.
The Lagrange interpolation idempotents give a bounded direct sum of the eigenspaces for the conjugates \(\sigma(\lambda)\), allowing zero spaces.
The sum map from the orthogonal external sum onto \(E\) has bounded inverse given by these idempotents.
Each \(V=h(T)\), \(h\in\mathbb Z[x]\) with \(h(\lambda)\ne0\), is invertible on \(E\).
The same similarity argument gives (3) for \(\theta=\lambda\) with the dimensions of these eigenspaces as weights.
Their sum is positive, and complex conjugation again preserves dimensions.
This proves integrality, equality of the weights and the bound in part 2.
Part 1 applied to \((T-\lambda I)^j\) gives the assertion for all powers.

Finally let \(CA=I-qT\) for an integral lift \(C\) of the modular left inverse.
Any nonzero kernel of \(A\) would give an eigenvalue \(1/q\) of \(T\), which is impossible by part 2.
Taking adjoints gives the other assertion.
In particular the nonintegral rational eigenvalue in [C465](Yin_C_A0465_v1.md#statement) detects failure of the original determinant bound even without a separate determinant witness.

## Scope and comparison

The sofic case of part 1 is [Balci–Skandalis, BS15, arXiv v1, Proposition 4.5 and Corollary 4.6, p. 11](../literature/pdf/BS15.pdf#page=11).
The present argument uses the trace being real on group elements to pair conjugate weights.
It does not assert that an arbitrary complex determinant trace is invariant under coefficient conjugation.
No conclusion about sofic approximation or general transcendental coefficient embeddings follows from the preceding proof alone.

## Current assessment

[Selected decision](#decision-reviewed-kernel-arithmetic)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-13T17:22 |
| status | open |
| reason | The single-group kernel test and its arithmetic applications await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Algebraic rank invariance, eigenvalue integrality, the power multiplicities and the two modular implications. |
| argument | [Argument](#argument) | Kernel restriction, the lattice argument, similarity, scalar restriction and the modular test. |
| dependency | [C347 v7](Yin_C_A0347_v7.md#decision-intrinsic-complementary-determinants-on-the-time-chains) | Algebraicity for integral matrices from the Brown atom theorem under the single group bound. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Bounded triangular formula on the effective supports with inherited trace. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Determinant multiplicativity on bounded invertible corners and trace scaling. |
| support | [C451](Yin_C_A0451_v1.md#the-determinant-identity) | Precedent for the growing off-diagonal power, with a different diagonal and kernel calculation here. |
| support | [BS15](../literature/pdf/BS15.pdf#page=11) | Proposition 4.5 and Corollary 4.6 as the comparison over sofic groups. |

### Decision reviewed-kernel-arithmetic

| Field | Value |
| --- | --- |
| date | 2026-12-13T17:43 |
| status | proved |
| reason | The triangular power test on an integral kernel gives the claimed arithmetic restrictions. The number-field rank assertion also has the earlier proof in [C352](Yin_C_A0352_v1.md#decision-regular-ranks-across-number-field-embeddings). |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Algebraic rank invariance, eigenvalue integrality, the power multiplicities and the two modular implications. |
| argument | [Argument](#argument) | Kernel restriction, the lattice argument, similarity, scalar restriction and the modular test. |
| dependency | [C347 v7](Yin_C_A0347_v7.md#decision-intrinsic-complementary-determinants-on-the-time-chains) | Algebraicity for integral matrices from the Brown atom theorem under the single group bound. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Bounded triangular formula on the effective supports with inherited trace. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Determinant multiplicativity on bounded invertible corners and trace scaling. |
| support | [C451](Yin_C_A0451_v1.md#the-determinant-identity) | Precedent for the growing off-diagonal power, with a different diagonal and kernel calculation here. |
| support | [BS15](../literature/pdf/BS15.pdf#page=11) | Proposition 4.5 and Corollary 4.6 as the comparison over sofic groups. |
| review | [Independent finding R411](../audits/reviews/Yin_R_A0411_v1.md#kernel-determinants-and-arithmetic) | Full argument, including the eigenvalue and modular statements and comparison with C352. |

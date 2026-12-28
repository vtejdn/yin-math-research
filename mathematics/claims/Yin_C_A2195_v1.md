---
author: Yin
---

# Summable rank losses along a free family of conjugates

I obtained this project deduction for Yin on 28 December 2026 UTC on [S3](../strategies/Yin_S_A0003.md#route) for [A0004](../tasks/Yin_T_A0004_v2.md#contract) and [A0001](../tasks/Yin_T_A0001_v1.md#contract).
For many enlargements of a commuting subgroup, [C2188](Yin_C_A2188_v1.md#statement) bounds the sum of the **squares** of the nullity increases.
When the subgroups are conjugates of one free factor we can sum the increases themselves.
The bound counts just the occurrences from that factor.
For conjugation by powers we can instead charge a stronger sum to the occurrences of the conjugating letter.

## Statement

### Conjugates of a free factor

Let \(J,\Gamma,X\) be countable groups and put \(L=\Gamma*X,\ G=J\times L\).
Start with
\[
             G_* = J\times(L*\langle y\rangle)
\]
where \(y\) has infinite order.
For \(g\in\Gamma\), let \(G_g\) be the quotient obtained by making \(y\) commute with \(g X g^{-1}\).
In particular its second factor is the free product of \(\Gamma\) with \(X\times\mathbb Z\), using \(g^{-1}y g\) for the new cyclic generator.
Consider a fixed rectangular matrix over \(\mathbb C G_*\), given by finite expressions using sums, products and the following letters.

* Coefficients from \(\mathbb C[J\times\Gamma]\) are unrestricted.
* Count \(a\) occurrences of nonidentity elements of \(X\) and \(b\) of \(y^{\pm1}\).

Write \(\nu\) for regular kernel dimension with the ordinary matrix trace summed over the input coordinates.
For the same expression in each group set \(d_g=\nu_{G_g}-\nu_{G_*}\).
Then
\[
                          d_g\ge0,\qquad
                   \boxed{\quad\sum_{g\in\Gamma} d_g\le a/2 .\quad}   \tag{1}
\]
The bound does not depend on \(b\).
For \(a=b=1\) the constant is sharp.

### Powers

Suppose now \(\Gamma=\langle v\rangle\) is infinite cyclic.
Expand all coefficients as well and count \(c\) occurrences of \(v^{\pm1}\).
Use \(d_n=d_{v^n}\), \(n\in\mathbb Z\).
Then
\[
   \boxed{\quad
     \sum_{j\ge0}\left(
             \sqrt{\sum_{n>j}d_n^2}
                   +\sqrt{\sum_{n>j}d_{-n}^2}\right)\le c/4 .\quad} \tag{2}
\]
In particular \(|n|d_n\to0\) as \(|n|\to\infty\), and
\[
                 \sum_{n\ge1}\sqrt n (d_n+d_{-n})\le c/2 .           \tag{3}
\]
These estimates allow infinite tails.
They apply even with no integrality hypothesis on ranks over the base.
The coefficient \(1/4\) in (2) is also sharp.

## Argument

### One projection for all the comparisons

Use \(B=L(J)\) for the group von Neumann algebra of \(J\), \(M=L(G)\), and \(D_g=L(J\times gXg^{-1})\).
Use the normalized group trace on \(B,M\), summed on matrix diagonals, denoted by \(\mathrm t\).
If \(b=0\) the groups share the original subgroup \(G\) and there is nothing to prove.
For \(b\ge1\) use the [individual occurrence reduction of C2188](Yin_C_A2188_v1.md#groups-and-individual-occurrences).
Give each counted multiplication on a scalar variable its own input and output using equality rows as needed.
Use a forward equation also for an inverse, interchanging the two variables.
This leaves just \(b\) distinct columns carrying \(y\).
In doing this one may expand all scalar expressions as circuits applied to the unknowns, with the input to each sum copied and each product evaluated in succession.
The extra variables are uniquely determined and all three counts are preserved or reduced, allowing unused dummy gates if necessary.

Thus the linearized system has column blocks
\[
                        [\,A\quad A_0+A_1 y\,]
\]
with \(A,A_i\) over the base \(G\), and the \(X\) and \(v\) counts are respected in \([A\ A_0\ A_1]\).
Here and below the \(v\) count is used only in the cyclic case.
Write \(Q\) for the range projection of \(A\), \(Y=(1-Q)[A_0\ A_1]\).
The contribution of \(A\) to rank is common.
For an invertible \(s\in M_b(B)\), set \(S=\operatorname{diag}(s,s)\), and let \(P\) be the range projection of \(S Y^*\).
Write \(Z=P_{00}+P_{11}\) for the sum of its diagonal blocks of size \(b\).
For every \(\epsilon>0\) one can choose such an \(s\) with
\[
              0\le d_g\le\epsilon+
                      \tfrac12\|(E_{D_g}-E_B)Z\|_1
                                   \qquad(g\in\Gamma),               \tag{4}
\]
where \(\|W\|_1=\mathrm t(|W|)\).
Indeed \(G_*\) and \(G_g\) give the stable letter over \(J\) and over \(J\times gXg^{-1}\), respectively, by their presentations.
Use [C2188 (5) and the estimate before Fourier truncation](Yin_C_A2188_v1.md#groups-and-individual-occurrences) with two blocks and the summed trace.
Its rescaled projection is precisely \(P\) since \(Y^*\) has dense range on the initial projection of \(Y\).
We use the same \(P\) for every \(g\).

### The cost of cutting the set of words

Realize convolution using \(\ell^2(L)\) with entries over \(B\).
Use the semifinite trace \(\mathcal T\) which sums the \(B\)-traces over all word and matrix coordinates.
All dimensions and trace norms in this paragraph use \(\mathcal T\).
In particular \(\operatorname{rk}_{\mathcal T}\) is the trace of the projection onto the **closed** range.
Rectangular operators have the same dimension of initial and final spaces by polar decomposition.

Let \(\Pi\) be the diagonal projection onto any subset of \(L\), repeated in all coordinates.
Take
\[
                   F=[\,A\quad [A_0\ A_1]S^*\,],\qquad
                   R=\operatorname{rk}_{\mathcal T}(\Pi F-F\Pi).
\]
We claim
\[
                    \|\Pi P(1-\Pi)\|_{1,\mathcal T}\le R/2 .         \tag{5}
\]
Let \(K\) be the kernel projection of \(F\) and \(U\) the coordinate map onto the last \(2b\) coordinates.
Then
\[
                             \overline{\operatorname{im} UK}
                                       =\operatorname{im}(1-P).
\]
The inclusion follows by applying \(1-Q\).
Conversely an input \(w\) with \(YS^*w=0\) can be completed using
\(-A^\dagger[A_0\ A_1]S^*w\) in affiliated columns over the **finite** algebra \(M\), where \(A^\dagger\) is the relative inverse.
Thus \(1-P\) factors through \(UK\) over the affiliated ring and has range contained in its closed range.
Indeed multiplication by the complement of the latter range projection annihilates this factorization.

Now \(F\Pi K\) has rank at most \(R\).
The operator \((1-K)\Pi K\) has the same rank since its image lies in the orthogonal complement of the kernel of \(F\).
This follows also by equality of the two kernels and polar decomposition, with no bounded inverse needed.
Since \(U\) commutes with the cuts and \(PUK=0\),
\[
             P\Pi UK=PU(1-K)\Pi K,\qquad
               \operatorname{rk}_{\mathcal T}(P\Pi(1-P))\le R
\]
by the preceding density.
Compute the rank of the commutator of \(P,\Pi\) in the two decompositions given by these projections.
In either case it is twice the rank of one off-diagonal block since the other is its negative adjoint.
For finite \(R\) this gives \(\operatorname{rk}_{\mathcal T}(\Pi P(1-\Pi))\le R\).
Its norm is at most \(1/2\), since for \(D=\Pi P\Pi\) the product with its adjoint is \(D-D^2\).
This proves (5), which is vacuous for infinite \(R\).
In counting \(R\), the changes of coordinates \(S\) cost nothing since they commute with the cut.

### Reading a Fourier column

Write \(P(h)\in M_{2b}(B)\) for the Fourier coefficient at \(h\in L\).
For \(g\in\Gamma\) let \(C_g\) be the column with blocks
\[
                    P(g u g^{-1})\qquad(u\in X\setminus\{1\}).
\]
Put \(z_g=\|C_g\|_{1,\mathcal T}\), finite since the input has \(2b\) coordinates and the column is a compression of \(P\).
Then
\[
                           d_g\le\epsilon+z_g/2 .                     \tag{6}
\]
Indeed summing diagonal blocks to form \(Z\) contracts the trace norm, by testing against the repeated diagonal contraction in the trace dual pairing.
Set \(W=(E_{D_g}-E_B)P\).
By Fourier orthogonality \(E_B(W^*W)=C_g^*C_g\).
For the polar part \(V\) of \(W\) its corresponding full Fourier column is a contraction because \(E_B(V^*V)\le1\).
Pairing the two columns, padding \(C_g\) by zeros, gives
\[
               \|W\|_1=\mathrm t(V^*W)\le z_g .
\]
This proves (6) by (4).

We recall two elementary trace norm facts in the form needed below.
For a family of submatrices of one operator, if the input sets are disjoint and the output sets are disjoint, the sum of their trace norms is at most the trace norm of the operator.
Indeed the direct sum of the polar parts of any finite selection is a contraction for the trace pairing.
For a column of operators \(C_i\) with a common input and disjoint output blocks,
\[
              \left\|\begin{pmatrix} C_1\\ C_2\\ \vdots\end{pmatrix}
              \right\|_{1,\mathcal T}
               \ge \left(\sum_i\|C_i\|_{1,\mathcal T}^2\right)^{1/2}. \tag{7}
\]
Use the column of polar parts multiplied by nonnegative scalars of squared sum one, again first on a finite subfamily.
The same bound holds for a row of adjoints.

### Two choices of the cut

First take the words ending in a nontrivial \(X\)-syllable, in reduced free product form.
Left multiplication by \(\Gamma\) preserves the cut.
For \(u\in X\setminus\{1\}\) the only crossings under left multiplication by \(u\) are the inputs \(1,u^{-1}\).
Thus \(R\le 2a\) by adding the ranks of the separate occurrences.
The matrix entry of \(P\) at output \(h\) and input \(l\) is \(P(hl^{-1})\).
For each \(g\in\Gamma\), the input \(g\) outside and the outputs \(gu\) inside give exactly \(C_g\).
Both the input and the output sets are disjoint across \(g\), including \(g=1\).
Thus \(\sum_g z_g\le a\) by (5).
Sum (6) on a finite set and send \(\epsilon\) to zero to prove (1).

In the cyclic case take the words ending in a strictly negative power of \(v\), in the same reduced form.
Now \(X\) preserves the cut, and each left multiplication by \(v\) or \(v^{-1}\) crosses it at just one input, \(v^{-1}\) or \(1\), respectively.
Hence \(R\le c\).
For each \(j\ge0\), use the following blocks of \(\Pi P(1-\Pi)\), allowing \(n>j\) and \(1\ne u\in X\).

* At input \(v^j\) take the outputs \(v^n u v^{j-n}\).
  This column stacks the \(C_{v^n}\) for \(n>j\).
* At output \(v^{-j-1}\) take the inputs \(v^{-n}u v^{n-j-1}\).
  By selfadjointness this row stacks the adjoints of the \(C_{v^{-n}}\) for \(n>j\).

All displayed outputs are inside the cut and all inputs outside.
On either side the pure powers are disjoint from the words with a nontrivial \(X\)-syllable, and these words determine \(j,n,u\) uniquely.
The trace norm facts and (5) now give
\[
             \sum_{j\ge0}\left(
             \sqrt{\sum_{n>j} z_{v^n}^2}
                   +\sqrt{\sum_{n>j} z_{v^{-n}}^2}\right)\le c/2 .
\]
Use (6) first for finite subsums with \(\epsilon\) tending to zero, proving (2).
For either sign the tail norms in (2) are decreasing and summable, so multiplying the \(j\)-th term by \(j\) gives a sequence tending to zero by summing from \(\lfloor j/2\rfloor\) to \(j\).
This gives the pointwise assertion.
For (3) apply Cauchy–Schwarz to
\[
                \sum_{j<n\le2j+1} \frac{d_{\pm n}}{\sqrt n}
                              \le\sqrt{\sum_{n>j} d_{\pm n}^2}
\]
using \(\sum_{j<n\le2j+1}1/n\le1\).
Each \(n\ge1\) occurs for at least \(n/2\) values of \(j\).

### Sharpness

Let \(J\) be the infinite dihedral group with rotation \(r\) of infinite order and involution \(t\) inverting \(r\).
The element
\[
                           V=(r-r^{-1})(1+t)
\]
has square zero by anticommutation of \(t\) with \(r-r^{-1}\).
It has rank \(1/2\) since \(r-r^{-1}\) is injective by the bilateral shift on each coset, and \((1+t)/2\) is a projection of trace \(1/2\).
Use the integral test of [C2189 (2)–(3)](Yin_C_A2189_v1.md#a-test-on-one-group) with \(X=\langle x\rangle\) infinite cyclic and replace the single \(x\) by \(v^m x v^{-m}\), \(m\ge1\).
The two tested letters freely generate in the initial second factor and generate a free abelian pair at \(g=v^m\) by the presentations.
Thus \(d_m=1/2\) by restriction to the generated subgroups, with \(a=b=1,\ c=2m\).
This attains both (1) and (2).

## Current assessment

[Selected decision](#decision-reviewed-summed-losses)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-28T12:37 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Absolute summation, weighted tail bound over the powers, consequences and sharpness. |
| argument | [Argument](#argument) | Uniform rescaling, dimension of a cut after projection, trace norm of Fourier columns, disjoint rows and columns and the example. |
| dependency | [C2188](Yin_C_A2188_v1.md#decision-reviewed-commutation-losses) | Individual occurrence reduction, stable-letter realization and simultaneous rescaling estimate before truncation. |
| dependency | [C2189](Yin_C_A2189_v1.md#decision-reviewed-two-letters) | Test realizing a given square-zero rank as the loss for two commuting letters. |

### Decision reviewed-summed-losses

| Field | Value |
| --- | --- |
| date | 2026-12-28T12:41 |
| status | proved |
| reason | The finite trace of the boundary controls the projected relation even when its range is not closed. Both families of submatrices have disjoint input and output sets in the required directions. I accept the inequalities and their sharpness on the indicated class. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Absolute summation, weighted tail bound over the powers, consequences and sharpness. |
| argument | [Argument](#argument) | Uniform rescaling, dimension of a cut after projection, trace norm of Fourier columns, disjoint rows and columns and the example. |
| dependency | [C2188](Yin_C_A2188_v1.md#decision-reviewed-commutation-losses) | Individual occurrence reduction, stable-letter realization and simultaneous rescaling estimate before truncation. |
| dependency | [C2189](Yin_C_A2189_v1.md#decision-reviewed-two-letters) | Test realizing a given square-zero rank as the loss for two commuting letters. |
| review | [R2160](../audits/reviews/Yin_R_A2160_v1.md#finding) | All bounds, both limiting arguments, the example and the two input interfaces. |

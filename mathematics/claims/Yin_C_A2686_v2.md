---
author: Yin
---

# Finite kernels and logarithmic costs from the off-diagonal Fourier coefficients

For A0006 v2 on S49, [C2682](Yin_C_A2682_v1.md#promotion-from-shrinking-thresholds) uses a projection in a limit argument and [C2685](Yin_C_A2685_v1.md#a-partition-estimate) uses a partition with controlled cuts.
Here we count repetitions of short products at a **single** site and retain the mass on sites with distinct outgoing cosets.
There is no partition or projection assumption.
The comparison works simultaneously in every image of the coefficient group.
Its two main consequences are an exact finite numerical kernel and a bound on the actual scalar logarithm.

## Statement

### Setup

Use discrete groups \(H\le G\), a nonzero \(Y\in\mathbb ZG\) with collected support \(S=\operatorname{supp}Y\) and \(\|Y\|_{\ell^1}\le K\), \(K\ge1\), and \(W=(w_x)_{x=1}^N\) with \(N\ge1\) and distinct left cosets \(w_x H\).
Let \(T\) over \(\mathbb Z H\) be the matrix of \(Y W\) in all reached output cosets.
In a row with representative \(z_y\) use
\[
             T_{yx}=\sum_{s\in S:\ s w_x H=z_yH}
                                Y_s\, z_y^{-1}s w_x .
\]
For a homomorphism \(\rho:H\to J\) put \(T_\rho=\rho(T)\) entrywise.
Write \(T_0\) for the numerical matrix from the trivial homomorphism.
No extension of \(\rho\) to \(G\) is assumed.

Use left convolution, regular traces \(\tau\) summed on matrix diagonals as \(\mathrm t\), \(\|B\|_2^2=\mathrm t(B^*B)\), and \(\mathcal P\) for the logarithmic integral over positive singular values with that trace.
For \(V\) with \(N\) rows and finitely many columns over \(\mathcal N(H)\) put
\[
 \begin{split}
 R&=VV^*,\qquad D=\mathrm t R>0,\qquad
 M=\sum_{x\ne y}\sup_{h\in H}|\tau_H(h^{-1}R_{xy})|^2,\qquad
 \Delta=NM/D^2,\\
 \epsilon&=\|Y W V\|_2^2/D,\qquad
 \eta=\|Y\|_2^2/K^2 .
 \end{split}
\]
Say \(x\) is separated when the \(s w_x H\), \(s\in S\), are distinct.
Put
\[
                  \alpha=\frac1D\sum_{x\ {\rm separated}}\tau_H(R_{xx}) .
\]
For \(j\ge2\) an integer let \(a_j\) be the fraction of sites \(x\) where \(w_x H w_x^{-1}\) contains some nonidentity product of at most \(4j\) letters in \(S\cup S^{-1}\).
Since integrality gives \(|S|\le K\), counting words gives \(a_j\le b(2K)^{4j+1}/N\) if each such product occurs at at most \(b\ge0\) sites.
Let \(\kappa_\rho\) be the kernel trace of \(T_\rho\) divided by \(N\).

### Estimates

For every such \(j,\rho\),
\[
 \begin{split}
   (\alpha\eta-j\epsilon/K^2)_+^2
   &\le \Delta\left(4^j a_j+
       \frac1N\mathrm t(I-T_\rho^*T_\rho/K^2)^{2j}\right),              \tag{1}\\
   \frac1N\mathrm t(I-T_\rho^*T_\rho/K^2)^{2j}
   &\le\kappa_\rho+e^{-2\sqrt j}
            +\frac4{\log j}\left(\log K-\frac{\mathcal P(T_\rho)}N\right).
                                                                         \tag{2}
 \end{split}
\]
For the identity map, if \(Y\) is injective, \(\kappa_{\rm id}=0\) and
\[
                          \mathcal P_G(Y)\le \mathcal P_H(T)/N .       \tag{3}
\]
In particular, for \(\Delta>0\) and injective \(Y\),
\[
   \mathcal P_G(Y)
     \le \log K-\frac{\log j}4
      \left(\frac{(\alpha\eta-j\epsilon/K^2)_+^2}{\Delta}
                                     -4^j a_j-e^{-2\sqrt j}\right).    \tag{4}
\]

### Simultaneous tests

For fixed \(Y,H,G,W,K\), allow a different \(V\) at each \(j\), with no common bound on its width.
Let
\[
  \beta_j=\sup_{V:\ D>0,\ \Delta>0}
         \frac{(\alpha\eta-j\epsilon/K^2)_+^2}{\Delta}
\]
with value zero for an empty class.
For \(l\ge2\) one has
\[
 \sum_{j=2}^l\frac{\beta_j-\kappa_\rho}{j}
   \ \le\ \sum_{j=2}^l\frac{4^j a_j}{j}
                +2\left(\log K-\frac{\mathcal P(T_\rho)}N\right).      \tag{6}
\]
Put \(t_0=\|Y\|_2^2\), let \(T_s\) keep only separated input columns of \(T\), and use the unnormalized summed trace on those inputs.
For every \(j\ge2\),
\[
         \beta_j\ \ge\ \frac{\eta^2}{N}
                        \mathrm t(I-j T_s^*T_s/t_0)_+^2 .             \tag{7}
\]
The right side is zero on an empty input list.
Thus the simultaneous comparison sees small positive singular values and the actual kernel on separated inputs, including when there is no a priori choice of trial vectors.

### Consequences

Allow every datum to vary, with fixed \(K\), \(N\to\infty\), \(\epsilon\to0\), \(\alpha\to1\) and \(a_j\to0\) for every fixed \(j\).
The last condition holds at independent coordinates as in C2682.
Every site is separated if a projection killing \(H\) keeps the elements of \(S\) distinct.
For projections \(R\), it suffices for \(\alpha\to1\) that the number of unseparated sites be \(o(D)\).

* Suppose \(\Delta\le C\) for some fixed \(C>0\).
  Then
  \[
                 \liminf \kappa_\rho\ \ge\ 1/(C K^4)                 \tag{5}
  \]
  for every sequence of images with \(\mathcal P(T_\rho)/N\) bounded below.
  This includes \(T_0\) and every sofic image group, uniformly for those choices.
  In particular \(T_0\) has an exact rational kernel of dimension at least \(N/(2 C K^4)\) for all sufficiently late terms.
* Under the same bound on \(\Delta\), if there is a homomorphism \(\pi:G\to P\) killing \(H\), with distinct \(\pi(w_x)\) and \(\pi(Y)\ne0\), that numerical kernel supplies a scalar rational zero product in \(P\).
  This applies to the actual scalar sections of C2575 with at least two inputs.
  More generally if \(\rho\) is the restriction of a map \(\pi:G\to P\) with distinct \(\pi(w_x)\rho(H)\), the image group \(\rho(H)\) is sofic and \(\pi(Y)\ne0\), (5) gives a nonzero kernel of \(\pi(Y)\) in the regular representation for all sufficiently late terms.
  In the independent coordinate setting a map on the coefficient group can be applied at every coordinate while keeping the position group.
  For torsion-free \(P\), either scalar kernel conclusion implies individual divergence in the torsion-free class by C1114.
* Even with unbounded \(\Delta\), if \(Y\) is injective and one can choose \(j\to\infty\) with
  \[
       j\epsilon\to0,\qquad 4^j a_j\log j\to0,\qquad
                              \Delta=o(\log j),
  \]
  then \(\mathcal P_G(Y)\to-\infty\).
  This would refute uniformity for a torsion-free sequence.
  If the group and scalar are fixed, it forces the individual value \(-\infty\).
  No sequence meeting these conditions is supplied here.

The mass hypothesis on separated sites cannot simply be dropped, even for an injective scalar on a fixed torsion-free group at independent coordinates.

## Argument

### Comparing the powers entry by entry

The absolute sums of every row and column of \(T\) are at most \(K\).
In a row, each \(s\) can occur at most once by distinctness of the input cosets.
The bounds persist under \(\rho\), so all these matrices have operator norm at most \(K\).
Collecting by the output cosets gives \(\|TV\|_2^2=\|Y W V\|_2^2\).
Use the positive contraction
\[
                        P_j=(I-T^*T/K^2)^j .
\]
Since \((1-u)^j\ge1-ju\) on \([0,1]\),
\[
                          \mathrm t(P_j R)\ge D-jD\epsilon/K^2 .
\]
Also \(P_j\le I-T^*T/K^2\).
At a separated site \((T^*T)_{xx}\) is the scalar \(\|Y\|_2^2\), because the translated terms occupy distinct cosets.
At the other sites use just \((P_j)_{xx}\le I\).
The total diagonal contribution to \(\mathrm t(P_j R)\) is therefore at most \(D(1-\alpha\eta)\).

In an entry \((x,y)\), every group element of \(P_j\) comes from an alternating walk of length at most \(2j\) from \(y\) to \(x\) through the output cosets, including the empty walks.
Its label is \(w_x^{-1}u w_y\in H\), where \(u\) is the walk product, acting on the left with inverses on reverse traversals.
This follows by cancellation of the successive representatives in the matrix products.
Two different products \(u,v\) in such an entry give a nonidentity \(uv^{-1}\in w_x H w_x^{-1}\) of length at most \(4j\).
Consequently outside the rows counted by \(a_j\) every entry is a scalar times at most one label.
Its coefficient sum norm is exactly its trace Hilbert norm after applying \(\rho\).
Since taking the adjoint here just inverts the labels and conjugates scalar coefficients, the image of \(P_j\) is \((I-T_\rho^*T_\rho/K^2)^j\).
In an exceptional row the total coefficient sum norm is at most \(2^j\), by the row and column bounds on \(T\).

An off-diagonal term of \(\mathrm t(P_j R)\) is bounded by the coefficient sum norm of the entry of \(P_j\) times the largest Fourier coefficient in modulus of the reversed entry of \(R\).
Cauchy–Schwarz and the preceding two estimates give
\[
  D(\alpha\eta-j\epsilon/K^2)_+
        \le \sqrt M\left(4^j N a_j+
                         \mathrm t(I-T_\rho^*T_\rho/K^2)^{2j}\right)^{1/2}.
\]
This proves (1).

### What the trace detects

For the squared singular variable \(u\) of \(T_\rho\), the integrand \((1-u/K^2)^{2j}\) is at most \(e^{-2\sqrt j}\) when \(u\ge K^2/\sqrt j\).
On \(0<u<K^2/\sqrt j\) one has \(\log K-\log\sqrt u\ge(\log j)/4\).
The integral of this nonnegative deficit over all positive values, divided by \(N\), is at most \(\log K-\mathcal P(T_\rho)/N\).
The kernel contributes \(\kappa_\rho\).
This gives (2), allowing an infinite deficit.

When \(Y\) is injective, so is \(T\) since it acts by the same convolution on inputs supported on the distinct cosets.
Use the whole row section of \(Y^*\) in C1474 (1), with the right cosets \(H w_x^{-1}\) as rows.
Take the inverse output representatives on the other side.
The entry from \(s^{-1}\) is \(Y_s w_x^{-1}s^{-1} z_y\).
Thus the section is \(T^*\) up to possible extra zero columns from adjoining the identity displacement and unitary changes of representatives.
In the first inequality of C1477 (1) take mass \(N\), since the full scalar has rank one and the section has rank \(N\), with finite positive log parts by boundedness.
The correction vanishes and polar decomposition gives (3).
Equations (1)–(3) give (4).

For (5), fix \(j\) first.
Use \(\eta\ge1/K^2\), (1) and (2) with the uniform lower bound on \(\mathcal P(T_\rho)/N\), take a lower limit and then let \(j\to\infty\).
For \(T_0\) the product of the positive Gram eigenvalues is at least one, since it is in modulus the lowest nonzero coefficient of an integral characteristic polynomial.
For sofic image groups apply the integral determinant bound in C451 to \(T_\rho^*T_\rho\), whose logarithm is \(2\mathcal P(T_\rho)\).
Passing from the image to \(J\) leaves regular measures unchanged by the right coset decomposition.
Thus both uses have a uniform lower bound of zero.
The numerical kernel has a rational basis by elimination.

For the last implication of (4), eventually \(\Delta>0\) by (1).
The negative term has magnitude at least \((\log j)/(16 K^4\Delta)\) for sufficiently late terms, while the two positive errors tend to zero.
This proves the claimed divergence.

### Varying the trial columns

The right side of (1) after division by \(\Delta>0\) is independent of \(V\).
For \(0<u\le K^2\) one has
\[
 \sum_{j=2}^l \frac{(1-u/K^2)^{2j}}j
       \le -\log(1-(1-u/K^2)^2)\le\log(K^2/u).
\]
Removing the exact contribution of the kernel of \(T_\rho\) and integrating over its positive squared singular values proves (6).

To see (7), write \(F=(I-j T_s^*T_s/t_0)_+\).
If \(F\ne0\), use \(V\) with \(R=VV^*\) equal to \(F\) extended by zeros at the other sites, by the positive square root.
Then \(\alpha=1\) and
\[
       D(\alpha\eta-j\epsilon/K^2)=
                   \eta\,\mathrm t\big((I-jT_s^*T_s/t_0)F\big)
                          =\eta\,\mathrm t F^2>0 .
\]
Thus (1) forces \(\Delta>0\).
Also \(M\le\mathrm t F^2\) by summing the squares of all Fourier coefficients.
The quotient in the definition of \(\beta_j\) is at least \(\eta^2\mathrm t F^2/N\) as required.

### Passing to an actual group

When \(\pi\) kills \(H\), an integral vector \(f\ne0\) in the numerical kernel yields
\[
                \pi(Y)\sum_x f_x\pi(w_x)=
                         \sum_y\pi(z_y)(T_0 f)_y=0 .
\]
The right factor is nonzero by distinctness.
In the section of C2575 the position projection separates the input sites and the collected colors by C2680, since parallel edges at every nonidentity translate force equality of their labels everywhere.
Independent coordinates also give multiplicity at most one for every nonidentity stabilizing product, as the conjugated coordinate groups meet only at the identity.
These are the asserted projection and counting conditions.

More generally take \(J=\rho(H)\le P\) and a nonzero square summable kernel vector \(f\) of \(T_\rho\).
Then \(\sum_x\pi(w_x)f_x\in\ell^2(P)\) is nonzero by disjoint cosets.
Its image by left convolution with \(\pi(Y)\) is \(\sum_y\pi(z_y)(T_\rho f)_y=0\), without any separation required on outputs.
A coordinatewise homomorphism in a shift product commutes with the shift and hence defines the indicated map.
A nonzero scalar with nonzero kernel has kernel trace strictly between zero and one by faithfulness, so C1114 gives the torsion-free determinant implication.

### Concentration on an exceptional input

Take \(G=(\bigoplus_{\mathbb Z}\mathbb Z)\rtimes\mathbb Z\) with the regular shift, \(H\) the identity coordinate, \(g\) its generator and \(Y=1-g\).
The group is torsion-free by projection to the shift group, and \(Y\) is injective on the infinite translation orbits.
Use the pure shifts from zero to \(N-1\) as representatives.
For each \(j\), \(a_j\le1/N\).
Use one column \(V\) equal to \(1+g+\cdots+g^{N-1}\) at the identity site and zero elsewhere.
Then \(D=N\), \(\Delta=0\), \(\epsilon=2/N\) and \(\alpha=0\).
The first numerical column of \(T_0\) vanishes, and all other columns have two distinct entries on disjoint pairs of rows, by projection to the different shifts and by distinctness of the coordinate groups.
Thus the numerical nullity is one, with vanishing density.
This shows the need to keep track of the separated mass.

## Current assessment

[Selected decision](#decision-reviewed-simultaneous-filters)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T06:24 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equations (1) through (7), the simultaneous tests and the applications with the actual collected support. |
| argument | [Argument](#argument) | Power comparison, compression, varying test columns, kernel subtraction and lower estimate, coset maps, limits and the example. |
| dependency | [C1474](Yin_C_A1474_v1.md#decision-reviewed-scaled-sections) | Right coset formula for the section of the adjoint. |
| dependency | [C1477](Yin_C_A1477_v1.md#decision-reviewed-sharp-sections) | First inequality of (1) at full input mass for an injective scalar. |
| dependency | [C451](Yin_C_A0451_v1.md#decision-reviewed-determinants-and-center) | Integral determinant bound for a sofic group, applied to the Gram. |
| dependency | [C2575](Yin_C_A2575_v1.md#decision-reviewed-independent-outputs) | Position and coefficient groups of the actual section. |
| dependency | [C2680](Yin_C_A2680_v1.md#decision-reviewed-orbit-cancellation) | Separation of collected colors by the position projection in that setting. |
| dependency | [C2682](Yin_C_A2682_v1.md#decision-reviewed-compression) | Independent coordinate incidence count and comparison with spectral promotion. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Torsion-free individual divergence from nonintegral scalar kernel dimension. |
| support | [C2685](Yin_C_A2685_v1.md#decision-reviewed-short-loops) | Comparison only with the bounded partition argument. |

### Decision reviewed-simultaneous-filters

| Field | Value |
| --- | --- |
| date | 2026-12-31T06:29 |
| status | proved |
| reason | With the collected support specified, the power comparison controls all coefficient images and the simultaneous estimate charges the positive spectrum once after kernel subtraction. The example verifies the need for the separated mass hypothesis. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equations (1) through (7), the simultaneous tests and the applications with the actual collected support. |
| argument | [Argument](#argument) | Power comparison, compression, varying test columns, kernel subtraction and lower estimate, coset maps, limits and the example. |
| dependency | [C1474](Yin_C_A1474_v1.md#decision-reviewed-scaled-sections) | Right coset formula for the section of the adjoint. |
| dependency | [C1477](Yin_C_A1477_v1.md#decision-reviewed-sharp-sections) | First inequality of (1) at full input mass for an injective scalar. |
| dependency | [C451](Yin_C_A0451_v1.md#decision-reviewed-determinants-and-center) | Integral determinant bound for a sofic group, applied to the Gram. |
| dependency | [C2575](Yin_C_A2575_v1.md#decision-reviewed-independent-outputs) | Position and coefficient groups of the actual section. |
| dependency | [C2680](Yin_C_A2680_v1.md#decision-reviewed-orbit-cancellation) | Separation of collected colors by the position projection in that setting. |
| dependency | [C2682](Yin_C_A2682_v1.md#decision-reviewed-compression) | Independent coordinate incidence count and comparison with spectral promotion. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Torsion-free individual divergence from nonintegral scalar kernel dimension. |
| support | [C2685](Yin_C_A2685_v1.md#decision-reviewed-short-loops) | Comparison only with the bounded partition argument. |
| review | [R2670](../audits/reviews/Yin_R_A2670_v1.md#finding) | Independent review of the full statement, both simultaneous inequalities, quantitative constants, limits and applications including the concentrated example. |

---
author: Yin
---

# Testing lower bounds on a fixed group with spectral laws close to the arcsine law

For [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md), the uniform question on all torsion-free groups can be asked at a single point of the spectrum on one group.
The tests below have many prescribed moments and satisfy the rank and trace conclusions of [C2657](Yin_C_A2657_v1.md#the-full-integral-part-and-its-tests).
Even on this group the discrepancy in the logarithms can grow as a positive power of the matrix size while the laws converge in total variation at a power rate.

## Statement

Let \(\rho\) be the law of \(2\sqrt2\cos\theta\) at uniform angle.
Write \(\mathcal P\) for the integral of the logarithm on positive singular values in the group trace summed on matrix diagonals.
For an integral selfadjoint matrix \(X\) of order \(D\) over a discrete group \(\Lambda\) use the probability trace \(\tau=D^{-1}\operatorname{Tr}_\Lambda\), law \(\mu_X\) and potential
\[
              U_X(E)=D^{-1}\mathcal P(X-EI).
\]
Here \(E\) is real.
All our tests are atomless, so there is no kernel at any \(E\).

### The tests

Fix any rational \(0<\alpha<1\) and any computable positive integer function \(a(D)\to\infty\).
Impose all the following requirements.

* The order \(D\) is a power of two.
  The support graph is simple and bipartite, with four nonzero entries in each row, each a signed group element.
* The law is equivalent to \(\rho\), has the same moments through degree \(\lfloor D^\alpha\rfloor\) and at least through degree two, and
  \[
    \mu_X\ge(1-a(D)D^{\alpha-1})\rho,\qquad
    \|\mu_X-\rho\|_{\rm TV}\le a(D)D^{\alpha-1}.                     \tag{1}
  \]
  Total variation uses the supremum over sets.
  There is a coupling of the two laws with distance at most \(a(D)/D\) almost surely.
  In particular \(\|X\|=2\sqrt2\), \(\tau(X)=0\) and \(\tau(X^2)=4\).
* Require the entire section [The full integral part and its tests](Yin_C_A2657_v1.md#the-full-integral-part-and-its-tests) of C2657, with this \(\Lambda\).
  In particular \(W^*(X)\cap M_D(\mathbb Z\Lambda)=\mathbb Z[X]\), all complex polynomial matrix ranks are integral in sums of \(\tau\), and all integral polynomial matrices pass the prime power trace congruences and formal determinant tests there.
  Include the versions for products with permutations, with precisely the rank comparison there.
* For some power of two \(N>D^\alpha\) divisible by four, the set of global minima of \(U_X\) is exactly
  \[
              E_j=2\sqrt2\cos(2\pi j/N),\qquad 0\le j\le N/2.          \tag{2}
  \]
  In particular zero is a minimum.
  Away from this set the potential is finite.

### Reductions

Use the fixed two-generator finitely presented torsion-free group \(V_0\) of [C2590 (2)](Yin_C_A2590_v1.md#consequences-for-the-logarithm), with only trivial homomorphisms to sofic groups.

1. A finite uniform lower bound for \(\mathcal P\) in terms of order and total absolute coefficient sum over **all torsion-free groups** is equivalent to a finite lower bound for \(U_X(0)\) in terms of \(D\) on the tests over **\(V_0\) alone**.
   Explicit bounds transfer in both directions.
   For existence of bounds this includes the question of a finite uniform lower bound for each integral word matrix under all torsion-free substitutions.
2. Individual finiteness over all torsion-free groups is equivalent to \(U_X(0)>-\infty\) for every test over two-generator torsion-free groups admitting only trivial homomorphisms to sofic groups.
   The group here may vary.
   With finite presentation imposed on the input groups, individual finiteness is equivalent to this test over \(V_0\) alone.

### Size of the loss

There is a rational \(\epsilon>0\) such that for \(\alpha=\epsilon\) and \(a(D)=\lceil D^{1-2\epsilon}\rceil\) there are tests of arbitrarily large orders over \(V_0\) with all their labels in one finite set and
\[
     \mu_X\ge(1-D^{-\epsilon})\rho,\qquad
     \|\mu_X-\rho\|_{\rm TV}\le D^{-\epsilon},\qquad
     -\infty<U_X(E_j)\le-D^\epsilon\quad(0\le j\le N/2).             \tag{3}
\]
The density with respect to \(\rho\) is strictly positive and real analytic on a neighborhood of the closed interval, by extension from the interval for each matrix separately.

Allowing a group with torsion of order two and no other nonidentity finite orders, for **every** choice of \(\alpha,a\) in the tests one may have \(U_X(E_j)=-\infty\) at all the indicated points simultaneously, at arbitrarily large orders on one group.

## Argument

### Distribution and potential

Take any injective integral \(k\)-square matrix \(B\) over \(\Gamma\), padding by an identity so that \(k=2^u\).
Assume every finite order in \(\Gamma\) divides two.
Let \(d\) bound the absolute coefficient sum of every row and column, including the padding.
Use [C2657](Yin_C_A2657_v1.md#a-construction-from-any-injective-input) with
\[
         M=2^s>4d,\qquad N\ge16(1+u+s),\qquad D=2NkM,
\]
where \(s\) is a positive integer and \(N\) a power of two.
Both summands in its construction are supported between consecutive layers of even cycles of length at least four.
This gives the required graph and all the algebraic tests over \(\Gamma\times\mathbb Z^3\).
Put \(C=4B^*B/M^2\) and use its spectral measure \(\mu_C\) of mass \(k\).
The row and column bounds give \(\|B\|\le d\) by Cauchy–Schwarz with the absolute coefficients and unitarity of the labels.
Thus \(c>0\) and \(1/2<1-2c<1\) almost everywhere for \(\mu_C\), using injectivity.

By [C2656 (4)](Yin_C_A2656_v1.md#version-with-a-circle-variable) and the equal mixture in C2657, the law is the cosine image, scaled by \(2\sqrt2\), of a uniform choice of an \(N\)-th root of \(\lambda\).
The law of \(\lambda\) is Haar probability with weight \(1-1/(2M)\) and the average of the Poisson probabilities of parameters \(1-2c\) with weight \(1/(2M)\), averaging against \(\mu_C/k\).
Consequently the mass and total variation bounds hold with error \(1/(2M)\), and the moments agree through degree \(N-1\).
In each of the \(N\) equal half-open angular sectors starting at angle zero the conditional distribution function differs from the uniform one by at most \(1/(2M)\).
Couple by choosing the same sector and the same conditional quantile.
Since the uniform quantile is linear of slope \(2\pi/N\), the angles differ by at most \(\pi/(MN)\).
The scaled cosine image has distance at most \(2\sqrt2\pi/(MN)<20k/D\).

For \(E=2\sqrt2\cos\psi\) the potential is
\[
       U_X(E)=\tfrac12\log2+
          \frac1{NkM}\int\log|1-(1-2c)e^{iN\psi}|\,d\mu_C(c).        \tag{4}
\]
Indeed each root \(\zeta\) contributes the logarithm of \(\sqrt2|\zeta-e^{i\psi}|\,|\zeta-e^{-i\psi}|\).
Multiplying over the roots gives the two factors \(|\lambda-e^{\pm iN\psi}|\) apart from the scaling.
Their logarithms have Haar mean zero and the same Poisson mean \(\log|1-(1-2c)e^{iN\psi}|\) by the rotated series calculation of [C2656](Yin_C_A2656_v1.md#argument).
The positive parts are bounded, so the mixture also gives (4) at negative infinity.
Off (2) the logarithm in (4) is bounded for the full range of parameters, and for each parameter it is strictly greater than at (2).
For real \(E\) outside the interval the distances to spectral points are strictly larger than at the nearest endpoint, which belongs to (2).
This proves the assertion about the minima, and at zero gives
\[
       U_X(0)=\tfrac12\log2+
                   \frac{2\mathcal P(B)+k\log(8/M^2)}{NkM}.          \tag{5}
\]
If \(B\) is boundedly invertible, the parameters stay in a compact subinterval of \((0,1)\).
Relative to \(\rho\) the density of each Poisson contribution at \(x=2\sqrt2\cos\psi\) is
\[
            \frac{1-v^2}{1-2v\cos(N\psi)+v^2},\qquad v=1-2c .
\]
This follows by the equal choice of root and the evenness in \(\psi\).
The cosine at \(N\psi\) is a polynomial in \(x\).
The denominators stay uniformly away from zero in a complex neighborhood of the interval for this fixed input, giving the asserted analytic extension by integration and positivity on the interval and a real neighborhood.

### Choosing the parameters and the group

For fixed \(k,d\) take
\[
           D=2^h,\qquad N=2^{\lfloor\alpha h\rfloor+1},
           \qquad M=D/(2Nk).
\]
Increase the integer \(h\) until \(M,N\) satisfy the construction and \(a(D)\ge20k\).
This search terminates since both \(M,N\) grow exponentially in \(h\), while \(s=\log_2 M\) grows at most linearly.
Then \(1/(2M)=kN/D\le2kD^{\alpha-1}\), giving (1) and the desired coupling.
These choices work uniformly for given upper bounds on order and total cost by first padding to a common \(k\) and using the cost plus one for \(d\).

Passing to a larger group preserves these tests.
All spectral measures are unchanged by decomposition over right cosets, including on the permutation extensions by the induced embeddings.
The von Neumann algebra generated by the indicated elements lies in the original matrix von Neumann algebra under its normal inclusion.
Any element of the larger complex group ring lying in the smaller von Neumann algebra has zero Fourier coefficients off the subgroup.
This proves both intersection assertions in the larger group, also for the integral coefficients, and applies to the permutation extensions as well.

Every input can first be restricted to the subgroup generated by its finitely many labels.
For the individual question with varying torsion-free groups, embed the resulting product with \(\mathbb Z^3\) by [C2590](Yin_C_A2590_v1.md#embedding).
For a finitely presented torsion-free input use its full group in the product and embed this product in \(V_0\).
Indeed \(V_0\) contains \(V_*\) of [C561](Yin_C_A0561_v1.md#the-two-universal-groups), which contains every finitely presented torsion-free group, by the [choice of \(V_0\)](Yin_C_A2590_v1.md#keeping-the-determinant-and-generating-the-group).
This applies in particular to \(V_0\times\mathbb Z^3\).

### Including all kernels

Individual finiteness of the tests gives it for every injective input in the corresponding class by (5).
For either class the case of trivial finite subgroup in [C1396](Yin_C_A1396_v1.md#statement) then implies complex strong Atiyah throughout that class.
Indeed any failure would give an injective integral Gram matrix with divergent logarithm in the same class, preserving finite presentation in that case.
This uses the reduction to finitely generated support for the unrestricted torsion-free class.

As in [C2541](Yin_C_A2541_v1.md#consequences-for-the-original-questions), an arbitrary input of positive integer rank \(r\) now has an injective \(r\)-square submatrix with no larger omitted logarithm.
Keep the columns which increase the rank, then use the same procedure on the adjoint to keep rows.
Each increase is one by integrality and the single coordinate bound.
Coordinate compression contracts upper singular counts, and the total positive masses are equal, so integration of truncated increasing logarithms gives the comparison.
Rank zero gives zero directly.
For a finitely presented input these operations stay in the original group.
This proves both individual equivalences, the other directions following by inclusion.

A uniform bound on the tests in \(V_0\) implies their individual finiteness, so the preceding argument includes all kernels there.
For a nonnegative cost \(J(D)\) bounding \(-U_X(0)\), (5) gives for padded injective inputs
\[
           \mathcal P(B)\ge-\tfrac D4(J(D)+\tfrac12\log2),
\]
since \(8/M^2<1\).
The bound includes the unpadded input and applies with the same parameters to the smaller selected squares.
Only **after** this step do we use C2590 (2), on all square matrices on \(V_0\).
It gives the identical infimum at each order and coefficient budget over the whole torsion-free class.
This avoids any assumption that changing a substitution preserves the test conditions.
Conversely the original bound at \((D,4D)\) divided by \(D\) suffices on the tests.
For the assertion about templates, each order and cost budget needs only finitely many templates by naming each distinct label separately, and substitution in a fixed template never increases its cost.

### Large losses

Take the boundedly invertible inputs of [C1222 (4)](Yin_C_A1222_v1.md#consequences) on one fixed finitely presented torsion-free group with a fixed finite set of labels.
They have at most three terms per row and column and supply arbitrarily large orders \(m\) with \(\mathcal P(B)\le-m^{1+\gamma}\) for a fixed \(\gamma>0\).
Pad by identities to \(m\le k<2m\), choose rational \(0<2\delta<\gamma\) and take
\[
                       N=M=2^{\lceil\delta\log_2 k\rceil}.
\]
All construction conditions hold for large \(m\) since \(d\le3\).
Now \(D\) is comparable to \(k^{1+2\delta}\) and (5) gives \(U_X(0)\le-c_0 k^{\gamma-2\delta}\) with some \(c_0>0\) for large \(m\).
Choose rational
\[
           0<\epsilon<
             \frac{\min(\delta,\gamma-2\delta)}{1+2\delta}.
\]
Then \(N>D^\epsilon\), the mass error is at most \(D^{-\epsilon}\), and \(20k/D\le D^{-2\epsilon}\) eventually.
These are sufficient for (1) and the coupling with the stated \(a\).
This proves (3) and the density claim.
Use one embedding of the fixed product into \(V_0\) for the entire sequence, which retains a common finite set of labels by C2657.

Finally the injective scalar input used for [sharpness in C2657](Yin_C_A2657_v1.md#sharpness-of-the-second-moment) has divergent logarithm and the specified restriction on finite orders.
Keeping its product group fixed, the choice by increasing \(h\) works at every sufficiently large \(h\).
Equations (4) and (5) prove the simultaneous divergence.

## Current assessment

[Selected decision](#decision-reviewed-arcsine-tests)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T03:07 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Individual and uniform torsion-free tests with moment, coupling, mass, grid and algebraic conditions, the fixed-group versions, growing finite losses and simultaneous divergence allowing torsion. |
| argument | [Argument](#argument) | Rotated Poisson means, sector coupling, two parameter choices, subgroup intersections, recovery of all kernels before the fixed infimum comparison, and sparse inputs. |
| dependency | [C2657](Yin_C_A2657_v1.md#decision-reviewed-threshold) | Construction, two summands, algebraic tests with permutations, common labels, logarithm and the scalar input for sharpness. |
| dependency | [C2656](Yin_C_A2656_v1.md#decision-reviewed-four-entry-transfer) | Distribution and Poisson series computation for the independent phase. |
| dependency | [C2590](Yin_C_A2590_v1.md#decision-reviewed-two-letters) | Embedding, choice of the fixed group and equality of infima for all matrices. |
| dependency | [C561](Yin_C_A0561_v1.md#decision-reviewed-linear-representations) | Universal subgroup of the fixed group. |
| dependency | [C1396](Yin_C_A1396_v1.md#decision-reviewed-endpoint-circuits) | Injective divergence from failure of rank integrality, preserving finite presentation when given. |
| dependency | [C2541](Yin_C_A2541_v1.md#decision-reviewed-finite-tuples) | Selection of an injective submatrix under rank integrality and comparison by upper singular counts. |
| dependency | [C1222](Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | Sparse boundedly invertible inputs over one finitely presented torsion-free group with a power loss per coordinate. |

### Decision reviewed-arcsine-tests

| Field | Value |
| --- | --- |
| date | 2026-12-31T03:12 |
| status | proved |
| reason | R2640 checks both reductions, in particular the recovery of all kernels on the fixed group before taking infima. The common finite labels give growing finite losses at growing orders. Simultaneous divergence uses torsion. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Individual and uniform torsion-free tests with moment, coupling, mass, grid and algebraic conditions, the fixed-group versions, growing finite losses and simultaneous divergence allowing torsion. |
| argument | [Argument](#argument) | Rotated Poisson means, sector coupling, two parameter choices, subgroup intersections, recovery of all kernels before the fixed infimum comparison, and sparse inputs. |
| dependency | [C2657](Yin_C_A2657_v1.md#decision-reviewed-threshold) | Construction, two summands, algebraic tests with permutations, common labels, logarithm and the scalar input for sharpness. |
| dependency | [C2656](Yin_C_A2656_v1.md#decision-reviewed-four-entry-transfer) | Distribution and Poisson series computation for the independent phase. |
| dependency | [C2590](Yin_C_A2590_v1.md#decision-reviewed-two-letters) | Embedding, choice of the fixed group and equality of infima for all matrices. |
| dependency | [C561](Yin_C_A0561_v1.md#decision-reviewed-linear-representations) | Universal subgroup of the fixed group. |
| dependency | [C1396](Yin_C_A1396_v1.md#decision-reviewed-endpoint-circuits) | Injective divergence from failure of rank integrality, preserving finite presentation when given. |
| dependency | [C2541](Yin_C_A2541_v1.md#decision-reviewed-finite-tuples) | Selection of an injective submatrix under rank integrality and comparison by upper singular counts. |
| dependency | [C1222](Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | Sparse boundedly invertible inputs over one finitely presented torsion-free group with a power loss per coordinate. |
| review | [R2640](../audits/reviews/Yin_R_A2640_v1.md#finding) | Independent review of every parameter choice, the spectral formulas and coupling, both subgroup and rank steps, the two lower-bound equivalences and the examples. |

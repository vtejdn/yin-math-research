---
author: Yin
---

# Partial sums with one singular law and the diagonal of a group mapping onto the limit

At a rank loss, the first nonzero term of a relation might come from varying one of two group coordinates at a time.
The two terms need not commute, since the unused coordinate still carries the group in the limit.
I rule out the required addition law for affiliated operators with integrable positive logarithm.
There is no independence hypothesis and no moment of positive order is required.

I developed this argument on 22 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S3](../strategies/Yin_S_A0003.md#route).
It extends the method of [C1241 (1)](Yin_C_A1241_v1.md#the-diagonal-and-the-two-copies) to a diagonal with a shared quotient.

## Statement

### Partial sums

Use a finite von Neumann algebra with a faithful normal tracial state, allowing the algebra to depend on \(n\), and its ring of affiliated operators.
Let \(\mu\) be a probability measure on \([0,\infty)\) with
\[
                        \int\log(1+s)\,d\mu(s)<\infty .
\]
Suppose for arbitrarily large \(n\) there exist \(a_1,\ldots,a_n\) for which
\[
              \left|\sum_{i\in S}a_i\right|\ \text{has law }\mu
                      \qquad(\varnothing\ne S\subseteq\{1,\ldots,n\}).
                                                                     \tag{1}
\]
Then \(\mu=\delta_0\).

### A shared quotient

Let \(H_j\) be marked groups converging along a nonprincipal ultrafilter to \(G\).
Assume there are homomorphisms \(\pi_j:H_j\to G\) taking the marking to the marking.
Use group von Neumann algebras and group traces.
Denote by \(M_n\) the tracial ultraproduct for \(H_j^n\), write \(M=M_1\) and put \(N=\mathcal N(G)\).
The marked words embed \(N\) normally in \(M\).
We use the normal product inclusions into the ultraproducts with the corresponding separate coordinates, in particular \(M\bar\otimes M\subseteq M_2\).
A constant extra copy of \(G\) gives the inclusion of \(M_n\bar\otimes N\) into the tracial ultraproduct for \(H_j^n\times G\).

Use \(\Delta\) and \(\eta\) on \(M\) induced respectively by
\[
                   h\mapsto(h,h),\qquad h\mapsto(h,\pi_j h).
\]
The ranges are in \(M_2\) and in the ultraproduct with one constant extra copy of \(G\), respectively.
All these maps also act on affiliated operators.
Take \(a\in L^0(M)\) with \(\tau\log(1+|a|)<\infty\).
Suppose \(A=\eta a\) belongs to \(L^0(M\bar\otimes N)\).
Use \(A_{1,2}\) in \(M_2\) by including the second factor by the marking, and \(A_{2,1}\) by interchanging the positions, with affiliated operators understood.
Then
\[
                  \Delta a=A_{1,2}+A_{2,1}
                         \quad\Longrightarrow\quad a=0.              \tag{2}
\]
In particular the sum in (2) cannot give the diagonal of a nonzero leading coefficient with these hypotheses.

## Argument

### Bounded linear combinations in measure

Write \(F(t)=\mu((t,\infty))\).
All \(\sum_i z_i a_i\) with \(|z_i|\le1\) are uniformly tight in singular law over the sizes in (1).
Indeed write each real and imaginary component as a difference of numbers in \([0,1]\), then use binary expansions starting at \(2^{-1}\), using all ones for the endpoint \(1\).
Each level \(l\ge1\) gives at most four subset sums with multipliers of modulus \(2^{-l}\).
For \(R\ge1\), restrict each sum before multiplication to the right spectral subspace of its modulus on \([0,R2^{l/2}]\).
Intersecting these spaces costs at most
\[
                4\sum_{l\ge1}F(R2^{l/2})
\]
in trace and gives the norm bound \(4R\sum_{l\ge1}2^{-l/2}\).
Here and below the trace cost of an intersection follows by subadditivity of the trace of the complementary join.
The series of costs tends to zero as \(R\to\infty\) by integrating the tail of \(\log(1+s)\).
On the intersection the binary sums converge in norm after right restriction.
They give the claimed combination there, since for fixed \(n\) the coefficients converge and the original operators restricted there can equivalently be handled by first cutting all \(n\) moduli at an arbitrarily high bound and then letting the bound tend to infinity.
This proves tightness by comparison with the strict upper spectral subspaces.

Suppose \(\mu\ne\delta_0\).
Choose \(d>0\) and \(0<\rho<1/8\) with \(F(d)>4\rho\).
Fix a bound \(K\) so the combinations above have mass less than \(\rho/2\) above \(K\).
At each size replace \(a_i\) by \(b_i=a_i\mathbf1_{[0,L]}(|a_i|)\) for \(L>d\) with \(nF(L)<\rho/2\).
The \(b_i\) are bounded, each has mass more than \(3\rho\) above \(d\), and for all \(|z_i|\le1\),
\[
                \tau\mathbf1_{(K,\infty)}
                             \left(\left|\sum_i z_i b_i\right|\right)
                          <\rho.                                    \tag{3}
\]
Indeed on the common cut the combinations agree, at trace cost at most \(nF(L)\).

### Averaging one complex coefficient

For bounded \(T\) write \(f(T)=\tau\log(1+T^*T)\).
Fix the other coefficients in their closed disks and vary \(z_i=z\), writing \(T=X+z b_i\).
In the open disk
\[
             \partial_{\bar z}\partial_z f(T)=
                 \left\|(1+TT^*)^{-1/2} b_i(1+T^*T)^{-1/2}
                                                      \right\|_2^2 . \tag{4}
\]
Indeed the trace derivative of the logarithm at \(P>0\) boundedly invertible is \(\tau(P^{-1}dP)\), by differentiating the power series after dividing \(P\) by a sufficiently large scalar and using cyclicity.
The first derivative in \(z\) is \(\tau((1+T^*T)^{-1}T^*b_i)\).
Differentiating in \(\bar z\) uses \(1-T(1+T^*T)^{-1}T^*=(1+TT^*)^{-1}\), giving (4).

Take \(p,q\) the right and left spectral cuts of \(T\) at \(K\), each of trace at least \(1-\rho\) by (3) and polar decomposition.
The right side of (4) is at least \((1+K^2)^{-2}\|q b_i p\|_2^2\), by restricting to those cuts and using the bounds on the two inverse factors there.
On the intersection of \(p\), the strict upper subspace for \(|b_i|\) at \(d\), and \(\ker((1-q)b_i)\), the compression still has lower bound \(d\).
The last kernel has codimension at most \(\rho\) by polar decomposition, so the intersection has trace at least \(\rho\).
Thus (4) is at least \(c=\rho d^2/(1+K^2)^2\).
The circle average of \(f(X+z b_i)\) on \(|z|=1\) exceeds or equals \(f(X)+c\), by the mean inequality applied after subtracting \(c|z|^2\).
Equivalently the circular mean of the difference has nonnegative radial derivative by integrating its nonnegative Laplacian over the disk.
Starting from all coefficients zero, add independent uniform phases one by one.
The expected final value is at least \(cn\).

### The sublinear upper bound

On the entire polydisk \(T^*T\le n\sum_i b_i^* b_i\) by Cauchy–Schwarz on input vectors.
Consequently
\[
 \begin{split}
 f(T)&\le 2\log n+\tau\log\left(1+n^{-1}\sum_i b_i^*b_i\right)\\
     &\le 2\log n+\sum_i\tau\log(1+n^{-1} b_i^*b_i)\\
     &\le 2\log n+n\int\log(1+s^2/n)\,d\mu(s)=o(n).
 \end{split}
\]
Trace monotonicity follows from the trace derivative along positive directions.
For the second inequality compare \(\tau\log(1+B+tC)\) with \(\tau\log(1+tC)\) for \(B,C\ge0\).
The first derivative in \(t\) of the former is no larger by inverse order and positivity of the trace on \(C^{1/2}(\cdot)C^{1/2}\).
Integrate from zero to one and iterate.
The last limit uses domination by \(2\log(1+s)\).
This contradicts the phase average and proves the assertion about (1).

### Inclusions and a repeated diagonal

We spell out the inclusions used for (2).
One can use the tracial Hilbert space of the bounded sequences with the ultralimit trace, taking the generated von Neumann algebra.
The trace vector separates that algebra since the right actions commute with the left ones and are cyclic.
A trace preserving map on the generating star algebras gives a normal inclusion of the von Neumann algebras by identifying the two tracial Hilbert spaces, using on the target side the cyclic subspace of the image.
Restriction to this subspace is faithful by separation and normal, and its range is the von Neumann algebra generated there by the image.
The same reasoning on algebraic tensors gives the stated product inclusions, since separate coordinates have factored trace on all bounded sequences in their respective factors.
Word traces for the standard copy use marked convergence.
Injections of groups preserve the canonical trace and their normal inclusions therefore act coordinatewise.
Normal trace preserving inclusions extend to affiliated operators by spectral cuts and polar decomposition, preserving sums and products by convergence in measure on the cuts.

Let \(\delta:N\to N\bar\otimes N\) be the group diagonal of \(G\).
On \(N\) the map \(\eta\) is \(\delta\) with the first copy included in \(M\), since this holds on the marked generators.
Also
\[
                        (\eta\otimes{\rm id})A
                            =({\rm id}\otimes\delta)A.                \tag{5}
\]
To see this, work first in the ultraproduct for \(H_j\times G\times G\).
The two ways of extending \(\eta\) there, applying \(\pi_j\) once more to the first coordinate or duplicating the second, agree on its image because they send \(h\) to \((h,\pi_j h,\pi_j h)\).
On the product subalgebra these extensions have the indicated tensor formulas by their actions on the separate factors.
In particular the right side is in the affiliated algebra for \(M\bar\otimes N\bar\otimes N\), even though the entire range of \(\eta\) was not assumed to be in the product.

Apply to the equality in (2) the map induced by
\[
                      (h,k)\longmapsto(h,k,\pi_j h).
\]
On the left we get \((\Delta\otimes{\rm id})A\).
On \(A_{1,2}\) we get (5) with the standard slots placed at positions two and three, since it is the active first slot that is extended.
On \(A_{2,1}\) it is the standard slot that is extended, so we get \(({\rm id}\otimes\delta)A\) with the active slot at position two.
These identifications take place inside \(L^0(M_2\bar\otimes N)\) by the inclusions above.

For \(n\ge1\) and a nonempty subset \(S\) of the \(n\) positions, place the first slot of \(A\) diagonally on \(S\) by repeating the moving group coordinate.
Place the second slot diagonally by standard copies on the complement **and on one extra constant position**, so it always has at least one position.
Denote the result by \(a_S\) in \(L^0(M_n\bar\otimes N)\).
The two disjoint placements have product trace, and \(|a_S|\) has the law of \(|a|\).
For nonempty disjoint \(S,T\) the preceding three-slot equality gives
\[
                             a_{S\cup T}=a_S+a_T .
\]
Indeed repeat the first two moving positions over \(S,T\), respectively, and the extra position over all the remaining positions including the extra one.
The latter map uses the group diagonal on \(N\) and the standard inclusions.
Repeating a standard slot by the moving diagonal also acts by the group diagonal on the standard copies, as checked on words.
This verifies every term of the equality with the same placement.
Induction now yields (1) for the singleton operators with \(\mu\) the law of \(|a|\), proving (2).

## Current assessment

[Selected decision](#decision-reviewed-shared-quotient)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T16:05 |
| status | open |
| reason | The phase estimate for unbounded variables and its use on a diagonal with a shared quotient await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both (1) and (2) with the stated logarithmic assumption and the product inclusion of the shared term. |
| argument | [Argument](#argument) | Uniform tightness, phase averaging, sublinear logarithmic growth and the repetition of the quotient coaction. |

### Decision reviewed-shared-quotient

| Field | Value |
| --- | --- |
| date | 2026-12-22T16:08 |
| status | proved |
| reason | The uniform cut and phase argument excludes every nonzero common law in (1). R1230 checks the full proof including the two different product placements in (5), which yield the repeated addition law without a section of the quotient map. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both (1) and (2) with the stated logarithmic assumption and the product inclusion of the shared term. |
| argument | [Argument](#argument) | Uniform tightness, phase averaging, sublinear logarithmic growth and the repetition of the quotient coaction. |
| review | [R1230](../audits/reviews/Yin_R_A1230_v1.md#finding) | Both implications, including the logarithmic hypothesis, the product inclusion on the one coefficient and the repeated moving coordinates. |

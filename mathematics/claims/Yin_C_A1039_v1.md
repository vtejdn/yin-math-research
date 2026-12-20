---
author: Yin
---

# A curve with the same points as its normalization and arbitrarily large excess rank

The probability of [C1034](Yin_C_A1034_v1.md#a-spectral-measure) is unchanged by normalization in the example below.
The extra rank at a singular point can nevertheless exceed the generic rank by an arbitrarily large factor.
It already occurs on a module of length two.
An alternating matrix argument gives the exact maximum even over arbitrary Sylvester ranks.

## Statement

Let \(K\) be any field and \(E\) a simple unital von Neumann regular ring complete for a faithful normalized Sylvester rank, with center \(K\).
One can take \(E=K\).
For \(n\ge3\), \(d\ge 2n-1\), put
\[
 A=K+t^d K[t]\subset K[t],\qquad \mathfrak m=t^d K[t],\qquad
 S=E\otimes_K A,\qquad
                        X=(t^{d+i+j})_{0\le i,j<n}.
\]
The domain \(A\) has dimension one with a singular point at \(\mathfrak m\).
Its finite normalization induces a homeomorphism of prime spectra for both the Zariski and constructible topologies and isomorphisms on the corresponding residue fields.
Restriction gives an affine homeomorphism between the closed faces of ranks satisfying the square identities on \(K[t]\) and \(A\), respectively, with \(E\) as coefficients in both cases.

Fix **any** regular probability \(\mu\) on the constructible spectrum of \(A\) and let \(w=\mu(\{\mathfrak m\})\).
The values of \(\rho(X)\) over all normalized Sylvester ranks on \(S\) with \(\mu_\rho=\mu\) form exactly the interval
\[
                  \boxed{\quad [\,1-w,\ 1-w+wn/2\,].\quad}        \tag{1}
\]
Among the ranks that extend to \(E[t]\) with this same restricted measure, the values form
\[
                  \{1\}\quad(w=0),\qquad [\,1-w,1\,)\quad(w>0).
                                                                    \tag{2}
\]
The generic rank of \(X\) is one.
There is no greatest rank on \(S\).
The maximum \(n/2\) is attained even by an extreme rank on \(S\), and every maximizer is primary at \(\mathfrak m\).
In particular such a rank is outside the closed convex hull of all restrictions from \(E[t]\).

## Argument

### Points of the curve

The ring \(A\) is generated over \(K\) by the monomials of degrees from \(d\) through \(2d-1\), by successively subtracting \(d\) from larger degrees.
It is Noetherian, also directly as a finite module over the principal ideal domain \(K[t^d]\), using the residues of the exponents modulo \(d\).
Its fraction field contains \(t=t^{d+1}/t^d\), so is \(K(t)\).
Adjoining \(t\) is finite since \(t^d\in A\).
As \(K[t]\) is integrally closed, this extension is the normalization.
Indeed a reduced fraction integral over \(K[t]\) has denominator dividing a power of its relatively prime numerator by the monic equation.

Inverting \(t^d\) gives \(K[t,t^{-1}]\) on both sides.
Any prime of \(A\) containing \(t^d\) contains each \(t^{d+i}\) by taking its \(d\)-th power, so is \(\mathfrak m\).
The only prime above it is \((t)\) and both residues are \(K\).
This gives a bijection and the claimed residue isomorphisms.
It is a homeomorphism for the constructible topologies by compactness, since preimages of principal opens and their complements have the same form.
For the Zariski topologies the nonzero primes are maximal.
Indeed away from \(\mathfrak m\) a nonzero prime is the contraction of an irreducible polynomial prime in \(K[t]\), and the quotient embeds as a \(K\)-subalgebra of a finite field extension of \(K\), hence is a field.
Every nonzero element lies in only finitely many of the maximal ideals by polynomial factorization.
Thus the proper closed sets on both sides are precisely the finite sets of closed points, including the empty set.
This proves the topological assertion and dimension one.
The dimension of \(\mathfrak m/\mathfrak m^2\) over \(K\) is \(d\), with basis the listed generators, so the local ring at that point is singular.

By [C1034](Yin_C_A1034_v1.md#statement) the closed faces in the statement are the regular probabilities on these two compact constructible spectra.
Restriction takes one measure to its pushforward by the prime map since it preserves the power values of each function in \(A\).
This proves the affine homeomorphism.

### A bound for the symmetric matrix

All two-row two-column minors of \(X\) vanish by the exponents and \(X\) is symmetric.
For every alternating matrix \(J\) over \(K\) of size \(n\), including in characteristic two,
\[
                              X J X=0 .
\]
Indeed each pair of opposite entries gives a multiple of a vanishing minor.
For even \(n\) take invertible \(J\) given by the usual alternating planes.
For odd \(n\) we give another version that works without a parity restriction on the field.

For \(n=3\) take \(2\)-by-\(2\) matrix entries, writing \(P=e_{12}\), \(Q=e_{21}\), and use
\[
                      J=\begin{pmatrix}
                           0&I&P\\
                           -I&0&Q\\
                           -P&-Q&0
                        \end{pmatrix}.
\]
This is invertible.
Indeed the first two equations on a kernel vector give \(v_2=-P v_3,\ v_1=Q v_3\).
The third gives \((QP-PQ)v_3=0\) with invertible diagonal coefficient, so all components vanish.
Extend this example for larger odd \(n\) by alternating planes with entries multiples of \(I_2\).
In this case put \(s=2\), and for even \(n\) put \(s=1\).
In both cases
\[
                  Y=(X_{ij}I_s)_{i,j},\qquad Y J Y=0,
\]
because the opposite **blocks** cancel against each other by the same minors.
A permutation identifies \(Y\) with a direct sum of \(s\) copies of \(X\).
The Sylvester product inequality applied to \(YJ\) and \(Y\) yields
\[
                          2s\rho(X)\le sn .
\]
No invariance of the rank under transposition is used.

### The interval at fixed measure

By [C1036](Yin_C_A1036_v1.md#the-primary-ranks) split a rank into primary ranks.
Away from \(\mathfrak m\) the entry \(t^d\) has full rank in each such summand.
In the localization the matrix factors as
\[
                    X=t^d v v^{\mathsf T},\qquad
                      v=(1,t,\ldots,t^{n-1})^{\mathsf T}.
\]
This gives rank at most one by the product bound and at least one by extracting its first entry.
The same is true at the generic point.
At \(\mathfrak m\) the residue rank gives zero.
The bound just proved gives \(n/2\) as an upper bound there.

To attain the upper bound map \(A\) to \(K[\epsilon]/(\epsilon^2)\) by the residue map plus \(\epsilon\) times the coefficient of \(t^{d+n-1}\).
This is multiplicative since \(d+n-1<2d\) and a product of two elements in \(\mathfrak m\) has order at least \(2d\).
Use the regular representation of the dual numbers on their two-dimensional space and diagonal coefficients from \(E\), dividing expanded ranks by two.
The measure is concentrated at \(\mathfrak m\) because its elements square to zero in this representation and the others act invertibly.
The matrix becomes \(\epsilon\) times the reverse identity matrix, giving rank \(n/2\).
Taking all mixtures with the residue rank at that point and using the original residue ranks everywhere else gives (1).

The maximizing ranks for the global upper bound form a nonempty compact face.
It contains an extreme point by [the compact face argument](Yin_C_A1031_v1.md#the-average-and-restriction).
Every maximizer has \(w=1\) by (1) since \(n>2\).
A greatest rank would dominate the generic rank and hence have value one on each nonzero function of \(A\).
It would therefore give one on \(X\) by the localization calculation, a contradiction.

### What extends across the normalization

On \(E[t]\) the factorization with \(v\) holds everywhere.
Extracting the first entry and using the factorization give rank exactly equal to the rank of \(t^d\).
The mass off \((t)\) contributes \(1-w\).
A primary rank at \((t)\) must give \(t^d\) strictly less than one, since full rank would give full rank to all its powers by the product inequality.
Every value in \([0,1)\) occurs in this primary set.
Indeed the nilpotent Jordan block of order \(b\) with diagonal \(E\)-action gives \(\max(0,1-d/b)\) after normalization by \(b\), and mixtures fill the interval.
This proves (2).
Restriction of the compact convex rank space on \(E[t]\) has compact convex image, which also proves the closed convex hull assertion.

## Current assessment

[Selected decision](#decision-reviewed-curve)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T21:41 |
| status | open |
| reason | Check the entire interval on a singular curve, including the normalization, the maximum in odd size and characteristic two, and the extension test. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The two prime topologies and square faces, exact intervals (1) and (2) at every probability, the extreme maximum and failure of greatestness. |
| argument | [Argument](#argument) | Elementary normalization, alternating blocks, primary decomposition, the first infinitesimal neighborhood, Jordan blocks and compact faces. |
| dependency | [C1034](Yin_C_A1034_v1.md#statement) | Measures, scalar powers and both closed faces. |
| dependency | [C1036](Yin_C_A1036_v1.md#statement) | Primary decomposition and localization. |
| dependency | [C1031](Yin_C_A1031_v1.md#the-average-and-restriction) | Extreme point in a nonempty compact face. |

### Decision reviewed-curve

| Field | Value |
| --- | --- |
| date | 2026-12-20T21:46 |
| status | proved |
| reason | The two spectra agree on points, residue fields and measure ranks. The alternating block argument bounds every rank and the dual numbers as an A-module give equality. Extension through the normalization has the smaller interval in (2). |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The two prime topologies and square faces, exact intervals (1) and (2) at every probability, the extreme maximum and failure of greatestness. |
| argument | [Argument](#argument) | Elementary normalization, alternating blocks, primary decomposition, the first infinitesimal neighborhood, Jordan blocks and compact faces. |
| dependency | [C1034](Yin_C_A1034_v1.md#statement) | Measures, scalar powers and both closed faces. |
| dependency | [C1036](Yin_C_A1036_v1.md#statement) | Primary decomposition and localization. |
| dependency | [C1031](Yin_C_A1031_v1.md#the-average-and-restriction) | Extreme point in a nonempty compact face. |
| support | [GGOW20](../audits/literature/GGOW20/readme.md#yin-on-an-alternating-pencil) | The three by three alternating pencil of Example 1.3, with the substitution checked in the local proof. |
| review | [R998](../audits/reviews/Yin_R_A0998_v1.md#finding) | The entire statement and argument. The reviewer asked for and received the alternating pencil references after an initial check, and verified the example independently. |

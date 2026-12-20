---
author: Yin
---

# All matrix ranks on a regular curve from the scalar ideals

[Jaikin-Zapirain and López-Álvarez, Theorem 3.5](../audits/literature/JL20/readme.md#dedekind-domains) give the ranks on a Dedekind domain.
Here the same parameter space and order persist with a simple complete regular coefficient ring over its center.
Each matrix has nonnegative multiplicities at the ideal powers which compute its rank at every point of the rank space.
These multiplicities may be real.

## Statement

### Ranks on the curve

Let \(E\) be a simple unital von Neumann regular ring complete for a faithful normalized Sylvester rank, \(K=Z(E)\).
Let \(A\) be a commutative Noetherian normal domain of dimension one over \(K\).
Assume \(\kappa(\mathfrak p)/K\) separable for every maximal ideal \(\mathfrak p\), including the possibly transcendental case in [C1038](Yin_C_A1038_v1.md#statement).
Put \(S=E\otimes_K A\).
All ranks are normalized Sylvester matrix ranks except for explicit scalings.

Restriction from \(S\) to \(A\) is an affine homeomorphism for pointwise convergence, preserving and reflecting pointwise order on all matrices.
The extreme ranks are as follows.

- The rank \(r_0\) over the fraction field, using [C1023](Yin_C_A1023_v1.md#statement).
- One rank \(r_{\mathfrak p,n}\) for each maximal ideal and positive integer \(n\).
  In the completion of \(A_{\mathfrak p}\) choose a coefficient field over \(K\) and a uniformizer \(u\), so the completion is \(L[[u]]\) with \(L=\kappa(\mathfrak p)\).
  Expand the matrix modulo \(u^n\) on the power basis, take rank over \(E\otimes_K L\) by C1023 and divide by \(n\).
  This is independent of the choices.

Every rank is a unique mixture of at most countably many of these points.
For each \(\mathfrak p\) and \(j\ge1\), write \(V_{\mathfrak p,j}\) for one row generating the ideal \(\mathfrak p^j\) in \(A\).
For a rank \(\rho\) put \(b_{\mathfrak p,0}=0\) and
\[
 b_{\mathfrak p,j}(\rho)=1-\rho(V_{\mathfrak p,j}),\qquad
 w_{\mathfrak p,n}
       =n(2b_{\mathfrak p,n}-b_{\mathfrak p,n-1}-b_{\mathfrak p,n+1}). \tag{1}
\]
The right side gives the weight of \(r_{\mathfrak p,n}\).
The weight of \(r_0\) is the remaining mass.
In particular no choice of global generator of a prime is required.

### The rank formula

For a fixed matrix \(X\) over \(S\) put
\[
 \begin{split}
       a_{\mathfrak p,n}&=n r_{\mathfrak p,n}(X),\qquad a_{\mathfrak p,0}=0,\\
       d_{\mathfrak p,n}&=a_{\mathfrak p,n}-a_{\mathfrak p,n-1},\\
       h_{\mathfrak p,j}&=d_{\mathfrak p,j+1}-d_{\mathfrak p,j}.
 \end{split}
\]
Then \(h_{\mathfrak p,j}\ge0\), \(\sum_{j\ge1}h_{\mathfrak p,j}=r_0(X)-r_{\mathfrak p,1}(X)\), and
\[
      \boxed{\quad \rho(X)=r_0(X)-
             \sum_{\mathfrak p}\sum_{j\ge1}
                         h_{\mathfrak p,j}\, b_{\mathfrak p,j}(\rho).\quad}  \tag{2}
\]
Only countably many coefficients \(h_{\mathfrak p,j}\) are nonzero for fixed \(X\).
The sum converges uniformly in \(\rho\) over finite subsets of the indices.
Consequently rank comparison on just the rows \(V_{\mathfrak p,j}\) is equivalent to rank comparison on all matrices over \(S\).
For scalar matrices the \(h_{\mathfrak p,j}\) are the usual numbers of nonzero elementary divisors with valuation exactly \(j\) at \(\mathfrak p\).

## Argument

### Recovering all primary parts

By the [discrete valuation criterion](../audits/literature/The26b/Yin_U001.md#local-valuation-interface) the local ring \(A_{\mathfrak p}\) is a discrete valuation ring.
The formal smoothness and graded parameter argument of [C1038](Yin_C_A1038_v1.md#regular-parameters) identifies its completion with \(L[[u]]\) over the original \(K\).
In particular the quotient modulo the \(n\)-th power of the maximal ideal is \(L[u]/(u^n)\).
Under pure scalar multiplication on this quotient, expansion and division by \(n\) give the usual normalized length rank.
The scalar extension of \(E\) sees the same rank for such scalar matrices by elimination.
Thus the listed ranks exist with the required scalar restrictions.

Use the [primary decomposition of C1036](Yin_C_A1036_v1.md#statement).
The scalar restriction determines the measure by the central powers.
Moreover it determines the scalar ranks of each positive mass primary summand.
Indeed the cylinder operations in [C1036](Yin_C_A1036_v1.md#atoms-and-components-of-the-rank) on a scalar matrix use only scalar matrices \(a^j T\), differences and limits.
The summand at zero is unique after clearing denominators by C1023.

For a summand at \(\mathfrak p\), its scalar restriction determines the scalar rank on the localization by clearing denominators.
It determines in turn the unnormalized rank of each **scalar** matrix on the submodule killed by \(u^n\).
Indeed the projected equation dimension in C1036, (3), uses only these localized scalar matrices when the input matrix is scalar, since annihilation by \(u^n\) is also a scalar equation.
This gives the mass and the entire scalar restriction of the unnormalized rank on
\[
                    (E\otimes_K L)[u]/(u^n).
\]
For a positive mass divide by that mass and pull back to \((E\otimes_K L)[u]\).
By the first paragraph of [C1049 on nilpotent blocks](Yin_C_A1049_v1.md#uniqueness-at-a-nilpotent-block) this rank is determined by its values on \(L[u]\), even if \(E\otimes_K L\) is not regular.
At mass zero the rank is zero.
Thus the scalar restriction determines every full rank at every finite level.
The limit in C1036 determines the primary summand itself.
This proves injectivity and independence of the choices made in the displayed construction.

All scalar ranks are countable mixtures of the indicated scalar restrictions and these are exactly their extreme points, by [the commutative Dedekind theorem](../audits/literature/JL20/readme.md#dedekind-domains).
The local length description agrees with the global quotient by \(\mathfrak p^n\).
Indeed its only maximal ideal is induced by \(\mathfrak p\), so all denominators outside \(\mathfrak p\) are units there.
Mixtures lift by applying the same weights to the constructed ranks.
Hence restriction is a continuous affine bijection between compact Hausdorff rank spaces, proving the topological and extreme point assertions.

Two generating rows of the same ideal factor through one another by the coefficient matrices, so have equal rank.
At a different prime and at the generic point such a row has full rank by a unit entry.
At \((\mathfrak p,n)\), the image of the row generating \(\mathfrak p^j\) is the ideal generated by \(u^j\) modulo \(u^n\).
Thus
\[
        b_{\mathfrak p,j}(\rho)
                   =\sum_{n\ge1}w_{\mathfrak p,n}\min(1,j/n).
\]
Taking the difference of consecutive increments at \(j=n\) gives (1).

### Recovering all matrix values

Embed \(A\) into \(L[[u]]\) by the chosen local expansion.
The coefficients of any fixed \(X\) then use only a finite \(L\)-span in \(E\otimes_K L\).
Apply [C1046](Yin_C_A1046_v1.md#statement) there with scalar field \(L\).
The limiting rank on the tensor product with \(L((u))\) is the unique rank of C1023 on \(E\otimes_K L((u))\).
Its restriction by the fraction field embedding is \(r_0\), again by uniqueness.
Consequently the \(d_{\mathfrak p,n}\) increase to \(r_0(X)\).
Their first term is \(r_{\mathfrak p,1}(X)\), giving the nonnegativity and total mass at a prime.
Summing the tails of these increments yields
\[
           r_0(X)-r_{\mathfrak p,n}(X)
              =\frac1n\sum_{i=1}^n\sum_{j\ge i} h_{\mathfrak p,j}
              =\sum_{j\ge1}h_{\mathfrak p,j}\min(1,j/n).
\]
Taking the countable mixture and rearranging nonnegative terms gives (2).
It proves the order assertion since every \(b_{\mathfrak p,j}\) decreases when the corresponding row rank increases.

By [C1035](Yin_C_A1035_v1.md#statement) the value \(r_{\mathfrak p,1}(X)\) has Zariski closed sublevels.
A sublevel at \(r_0(X)-\epsilon\) for any \(\epsilon>0\) misses the generic point, hence is finite.
For example choose a nonzero function vanishing on that sublevel.
There are only finitely many primes containing it.
To see this directly, if some ideal containing it lay in infinitely many primes, choose one maximal with this property by Noetherianity.
It cannot itself be prime since every such prime is maximal.
Two elements outside it with product inside then give two strictly larger ideals whose finite sets of containing primes cover its primes, a contradiction.
Using \(\epsilon=1/l\) proves countable support.

The contribution of all but the finitely many primes with loss at least \(\epsilon\) is at most \(\epsilon\), uniformly in \(\rho\), since \(b_{\mathfrak p,j}\le\sum_n w_{\mathfrak p,n}\) and the weights sum to at most one.
On the remaining finite list the tails in \(j\) have uniformly small sums by the total mass identity and \(b_{\mathfrak p,j}\le1\).
This gives uniform convergence over finite subsets.
Finally over a discrete valuation ring a scalar matrix can be diagonalized by clearing the row and column of a nonzero entry of smallest valuation and iterating, since the pivot divides all entries.
A nonzero diagonal entry of valuation \(l\) contributes \(\max(0,n-l)\) to the expanded rank \(a_{\mathfrak p,n}\), so contributes one to \(h_{\mathfrak p,l}\) when \(l>0\) and zero at all other positive orders.
This proves the elementary divisor interpretation.

## Current assessment

[Selected decision](#decision-reviewed-curve-orders)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T22:33 |
| status | open |
| reason | Check the recovery of ranks on a curve and the nonnegative matrix expansion, in particular the local scalar restriction and the use of nonprincipal ideals. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Affine homeomorphism and order, all weights and extreme points, nonnegative coefficients, uniform convergence over all ranks and the elementary divisor case. |
| argument | [Argument](#argument) | Local expansions and primary ranks, the rank problem on the truncated quotients after a field extension, the Dedekind classification and the Laurent limit. |
| dependency | [JL20](../audits/literature/JL20/readme.md#dedekind-domains) | Theorem 3.5 for the scalar Dedekind domain. |
| dependency | [The26b](../audits/literature/The26b/Yin_U001.md#local-valuation-interface) | The one-dimensional normal local domain criterion. |
| dependency | [C1038](Yin_C_A1038_v1.md#regular-parameters) | Local series coordinates over the prescribed field under separability. |
| dependency | [C1036](Yin_C_A1036_v1.md#statement) | Countable decomposition, scalar projections and the ranks on every annihilator. |
| dependency | [C1049](Yin_C_A1049_v1.md#uniqueness-at-a-nilpotent-block) | Central polynomial restriction over the tensor product with a residue field. |
| dependency | [C1046](Yin_C_A1046_v1.md#statement) | Terminal increments and limiting rank after local expansion. |
| dependency | [C1023](Yin_C_A1023_v1.md#statement) | Rank on the three field extensions. |
| dependency | [C1035](Yin_C_A1035_v1.md#statement) | Closed Zariski sublevels for the residue rank. |

### Decision reviewed-curve-orders

| Field | Value |
| --- | --- |
| date | 2026-12-20T22:38 |
| status | proved |
| reason | All annihilator ranks are determined on the scalar quotients. The increasing terminal increments then give a uniform positive expansion of each matrix loss by the ideal powers, including nonprincipal ones. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Affine homeomorphism and order, all weights and extreme points, nonnegative coefficients, uniform convergence over all ranks and the elementary divisor case. |
| argument | [Argument](#argument) | Local expansions and primary ranks, the rank problem on the truncated quotients after a field extension, the Dedekind classification and the Laurent limit. |
| dependency | [JL20](../audits/literature/JL20/readme.md#dedekind-domains) | Theorem 3.5 for the scalar Dedekind domain. |
| dependency | [The26b](../audits/literature/The26b/Yin_U001.md#local-valuation-interface) | The one-dimensional normal local domain criterion. |
| dependency | [C1038](Yin_C_A1038_v1.md#regular-parameters) | Local series coordinates over the prescribed field under separability. |
| dependency | [C1036](Yin_C_A1036_v1.md#statement) | Countable decomposition, scalar projections and the ranks on every annihilator. |
| dependency | [C1049](Yin_C_A1049_v1.md#uniqueness-at-a-nilpotent-block) | Central polynomial restriction over the tensor product with a residue field. |
| dependency | [C1046](Yin_C_A1046_v1.md#statement) | Terminal increments and limiting rank after local expansion. |
| dependency | [C1023](Yin_C_A1023_v1.md#statement) | Rank on the three field extensions. |
| dependency | [C1035](Yin_C_A1035_v1.md#statement) | Closed Zariski sublevels for the residue rank. |
| support | [JL20 matrix convention](../audits/literature/JL20/readme.md#matrix-convention-and-bounds-for-the-curve-calculation) | Sizes and equality case in the applied rank convention. |
| review | [R1009](../audits/reviews/Yin_R_A1009_v1.md#finding) | The full proof, regular parameters, all weights and the scalar Dedekind input, including matrix orientation and the non-strict bound. |

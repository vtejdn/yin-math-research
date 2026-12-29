---
author: Yin
---

# Computable bounds for approximate scaling and a finite list for moving cyclic fractions

I obtained this result for Yin on 29 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
[C2282](Yin_C_A2282_v1.md#statement) bounds the number of approximate multipliers for fixed systems, with no effectiveness assertion.
For two factors the two paths around a square of side \(m\) have length \(2m\), while interchanging adjacent letters contributes \(m^2\) copies of the multiplier.
This gives a finite interpolation test.
Combined with [C2293](Yin_C_A2293_v1.md#statement) it also treats changing group labels in the test of [C2285](Yin_C_A2285_v1.md#testing-short-relations).

## Statement

### Two fixed systems

Let \(U\) be the affiliated ring of a finite von Neumann algebra with a faithful normal tracial state.
Use summed trace rank and the associated dimension \(d\) of right modules.
For two polynomial matrices \(Z_i(z)\) over \(U\) in commuting complex parameters define
\[
             \Gamma_i=\{(x,y)\in U^n\oplus U^n:
                    \exists w,\quad Z_i(z)(x,y,w)^{\mathsf T}=0\},
                    \qquad i=1,2,\qquad n\ge1,                      \tag{1}
\]
using block columns.
Let \(\varphi,\psi\) be commuting trace-preserving star automorphisms, acting entrywise on coefficients.
Compose relations from right to left, using reversal for the inverse, and put
\[
 \begin{split}
        W&=\Gamma_1\Gamma_2\,\psi(\Gamma_1)^{-1}
                                     \varphi(\Gamma_2)^{-1},\\
        E&=\sum_{i,a=1}^2
             \left[n-d(\pi_a\Gamma_i)+d(\Gamma_i)-d(\pi_a\Gamma_i)\right]
                  +d\{y-\lambda x:(x,y)\in W\},                    \tag{2}
 \end{split}
\]
where \(\pi_a\) denotes a coordinate projection.
For graphs of matrices \(P,Q\) this is
\[
        2\nu(P)+2\nu(Q)+\operatorname{rk}(PQ-\lambda\varphi(Q)\psi(P)),
                \qquad \nu(T)=n-\operatorname{rk}T .                \tag{3}
\]
Indeed \(W\) then consists of pairs
\((\varphi(Q)\psi(P)x,PQx)\), even for singular matrices.

There are **computable** \(K\in\mathbb N\) and rational \(\eta>0\), depending only on the sizes, number of parameters and degree bounds in (1), such that
\[
                   \#\{\lambda\ne0:\exists z,\ E<\eta\}\le K.        \tag{4}
\]
In this count the operator coefficients and automorphisms are fixed.

### Moving cyclic fractions

Fix \(n,B\ge1\).
Allow any countable torsion-free group \(G\), its left regular affiliated algebra, and commuting automorphisms induced by group automorphisms.
Take \(P,Q\) with rows
\[
       P_{i*}=(1-\alpha_i g_i)^{-1}b_{i*},\qquad
       Q_{i*}=(1-\beta_i h_i)^{-1}c_{i*},                            \tag{5}
\]
where all \(g_i,h_i\ne1\), all phases have modulus one and the two matrices \(b,c\in M_n(\mathbb C G)\) have at most \(B\) group terms per entry.
All labels, coefficients, phases and automorphisms may vary with the group.

From \(n,B\) one can compute a rational \(\rho>0\) and a nonzero polynomial \(f\in\mathbb Z[t]\) such that, for every \(\lambda\ne0\),
\[
         E<\rho\quad\Longrightarrow\quad
         PQ=\lambda\varphi(Q)\psi(P),\qquad f(\lambda)=0.            \tag{6}
\]
Here \(E\) is (3).
Thus even with small errors and small nullities, only a finite set of algebraic numbers can occur.
The polynomial is a containing bound and may have extraneous roots.

In particular suppose \(P_0,Q_0\in M_n(U)\) are units with \(P_0 Q_0=\lambda_0 Q_0 P_0\), and \(\lambda_0\) has infinite multiplicative order.
If two matrices of the form (5) approximate
\[
            \gamma P_0^a Q_0^b,\qquad \gamma' P_0^c Q_0^d,
          \qquad a,b,c,d\in\mathbb Z,\qquad \gamma\gamma'\ne0,
\]
with sum of the two rank distances less than \(\rho/4\), then \(f(\lambda_0^{ad-bc})=0\).
At most \(\deg f\) integer determinants \(ad-bc\) can occur, even as the group and the original pair vary with \(\lambda_0\) fixed.
No exclusion of the single multiplier \(1/64\) is inferred.

## Argument

### Selecting evaluations

Use points \((z,t)\in\mathbb C^s\times\mathbb C^\times\).
On any finite nonempty set of points write \(V_N\) for the space of scalar evaluation vectors of polynomials of total degree at most \(N\) in all coordinates, and \(H_N=\dim V_N\).
For integers \(D,r\ge1\) there is a computable \(M\ge2\) such that from any \(M\) points with distinct \(t\) one can select a nonempty subset and \(1\le m,N\le M\) with
\[
           V_N\cap t^{m^2}V_N=0,\qquad
           H_{N+D}-H_N<\frac{H_N}{64mr} .                           \tag{7}
\]
Here powers of \(t\) act diagonally on the chosen subset.

First consider an infinite sequence of such points over any field \(k\) of characteristic zero.
In a nonprincipal ultrapower of \(k\) on this sequence take the elements represented by the coordinate sequences.
The element \(t\) is transcendental over the constant copy of \(k\), since a nonzero polynomial has only finitely many roots.
Use the \(k\)-spaces of polynomials in the represented coordinates of degree at most \(N\) inside this field, provisionally writing \(V_N,H_N\) for them.

In the field generated by those coordinates over \(k\), complete \(t\) to a transcendence basis \(t,u\).
Over \(k(u)(t)\) this generated field is finite dimensional.
Choose a basis containing one.
Represent multiplication by each of the coordinates by a matrix of rational functions in \(t\) over \(k(u)\).
With a common denominator \(h(t)\) their numerator degrees and the degree of \(h\) are bounded by some \(C\).
Every vector of \(V_N\) then has denominator \(h^N\) and numerator degrees at most \(CN\), by applying products of the matrices to one.
Consequently \(m^2>CN\) implies the first assertion of (7).

For all large \(m\) there is an \(N\) between \(m\) and \(m^{3/2}\) satisfying the second assertion.
Otherwise advancing in steps of \(D\) would give growth by a factor at least
\((1+1/(64mr))^{\lfloor(m^{3/2}-m)/D\rfloor}\), contradicting \(H_j\le(j+1)^{s+1}\) and \(H_m\ge1\).
Both assertions thus hold together.
All relations among the finite lists of monomials used in the three spaces, including the combined list for the first assertion, have finite bases and hold simultaneously on a set in the ultrafilter.
On this set no additional relation holds identically, since it would also hold in the ultrapower.
Finitely many evaluations therefore recover the same ranks, by taking a basis of row evaluations for each list and their union.
This proves the assertion with a finite subset of the sequence.

If no finite uniform \(M\) existed, take counterexamples for increasing \(M\).
In another nonprincipal ultrapower of the complex field, use as the \(j\)-th point the sequence of \(j\)-th points of these counterexamples, ignoring finitely many initial terms.
The \(t\)'s are still distinct.
The resulting finite witness from the preceding argument transfers to some sufficiently large counterexample, since all its ranks are determined by finitely many minors and equality in the ultrapower is equality on a set in the ultrafilter.
This is impossible.

To compute \(M\), search in parallel for a certificate for each proposed bound.
Failure for \(M\) is a finite Boolean combination of polynomial equalities in the coordinates of the \(M\) points over \(\mathbb Q\), by the same rank tests.
Convert it to a finite disjunction of systems, using inverse variables for inequations.
For each system look for a polynomial combination of its equations equal to one, enumerating degree bounds and solving linear equations over \(\mathbb Q\).
Infeasibility over \(\mathbb C\) gives such a combination by the weak Nullstellensatz and consistency of rational linear systems over field extensions.
Thus the search terminates.

### Relations on the evaluation spaces

Use \(D\) at least one and at least the degree bound of the matrices in (1), and \(r\) at least one and at least their row counts.
Take \(M\) from (7), set \(\eta=1/(128 M^2)\), and put \(K=M(64Mr+1)^2\).
Suppose (4) fails.
Select one point \(z\) for each of \(K+1\) distinct \(t=\lambda\) with \(E<\eta\).
Group these points by the two integer parts \(\lfloor64M\operatorname{rk} Z_i\rfloor\).
Both ranks lie in \([0,r]\), so one class contains at least \(M\) points.
Apply (7) there and write \(S\) for the subset, \(H=H_N,\ H'=H_{N+D}\).

We use finite matrix images and kernels over \(U\).
They split, have additive dimensions and retain these properties under projections and composition of relations, as in [C2282](Yin_C_A2282_v1.md#polynomial-columns-of-finite-codimension).
In particular for a coordinate selector \(J\), the dimension of \(J\ker Z\) is the rank of the stack of \(Z,J\) minus the rank of \(Z\).
In both relations of (1) require the input, output and witnesses to be in \(V_N\otimes_{\mathbb C}U\) in each coordinate, and impose the equations on all of \(S\).
Call the resulting relations \(\widehat\Gamma_i\).
The input and output spaces have dimension \(nH\).
Use the same construction for any transforms by \(\varphi,\psi\) and their powers.

For any of these relations the dimension of each projection is at least
\[
                            nH-\frac{H}{16m}.                        \tag{8}
\]
Indeed let \(p_-,p_+\) be the smallest and largest ranks on \(S\) of the corresponding \(Z_i\).
The restricted equation matrix has rank at most \(H'p_+\) because its outputs lie in \(V_{N+D}\) with module coefficients, detected by \(H'\) independent evaluations.
Stacking either selector gives rank at least \(H(p_-+n-\eta)\) by evaluation at \(H\) points interpolating \(V_N\).
At these points all input, output and witness coordinates can be prescribed independently before imposing the equations, and each pointwise projected dimension is at least \(n-\eta\) by (2).
This proves (8), since
\[
              \eta + (p_+-p_-) + r(H'-H)/H < 1/(16m).
\]
Also the dimension of the kernel of either projection on the relation is at most \(H\eta\).
Indeed \(H\) independent evaluations inject that kernel into the sum of the pointwise kernels.
These bounds hold for every transform since automorphisms preserve ranks and scalar parameters.

### Interchanging two strings of letters

At a point of \(S\), choose maps \(P,Q\) by selecting outputs linearly over \(U\) on the domains of \(\Gamma_1,\Gamma_2\) and extending by zero on complements.
For each relation, the difference between any actual output and the selected output belongs to the vertical part of dimension at most \(\eta\).
Use the transformed maps for transformed relations.
On inputs where both two-step paths \(PQ,\varphi(Q)\psi(P)\) follow the chosen relations, the output pair in reverse order belongs to \(W\).
These inputs include a submodule of codimension at most \(4\eta\), since every step requires membership in a domain of codimension at most \(\eta\), and taking a preimage cannot increase codimension.
Hence
\[
                   \operatorname{rk}(PQ-t\varphi(Q)\psi(P))\le5\eta.  \tag{9}
\]

Start with \(m\) letters \(P\) followed by \(m\) letters \(Q\), with matrix products written in their usual left-to-right order.
Index the first letters by \(i=m-1,\ldots,0\) and the second by \(j=0,\ldots,m-1\).
Initially use \(\varphi^i(P)\) and \(\psi^j(Q)\).
Interchange adjacent letters of types \(P,Q\) until the two strings have exchanged places.
At the crossing of \(i,j\), the letters have already crossed \(j\) and \(i\) letters respectively.
Both therefore have transform \(\varphi^i\psi^j\) if we apply one additional \(\varphi\) to the \(Q\) and one additional \(\psi\) to the \(P\) at each crossing.
Here commutation of the two automorphisms is used.
Apply the corresponding transform of (9).
The initial and final products \(T_1,T_2\) satisfy
\[
                        \operatorname{rk}(T_1-t^{m^2}T_2)
                                      \le 5m^2\eta                   \tag{10}
\]
by rank subadditivity, since multiplication cannot increase rank.

Now use the **two boundary paths only**, with each letter replaced by its transformed relation on \(V_N\).
There is a right module of common initial inputs of dimension at least
\[
                         nH-4m H/(16m)=nH-H/4.
\]
To see this, start with the whole input space and follow the two paths from right to left, restricting to the preimage of the next domain and making a linear choice of outputs at each step.
Use (8) at each restriction and keep all previous choices on the smaller submodule.
Denote the two final output maps there by \(Y_1,Y_2\).

At each point of \(S\) these outputs differ from the products of chosen pointwise maps on the evaluated input by images of dimension at most \(2m\eta\) each.
This follows by propagating the vertical errors along the remaining factors.
Hence the evaluation of \(Y_1-t^{m^2}Y_2\) has rank at most \((5m^2+4m)\eta\) by (10).
By (7) the output pair is recovered by \(2H\) evaluations of this difference, because the two scalar spaces have zero intersection and each has dimension \(H\).
Thus the pair has rank at most \(2H(5m^2+4m)\eta\).
Its kernel has dimension at most \(2mH\eta\), by tracing the first path back from zero and using the kernel bound for the output projection at each step.
Indeed the preimage of a submodule under that projection has dimension at most its dimension plus the kernel dimension, and taking the input projection cannot increase dimension.
We conclude
\[
                 nH-H/4\le H(10m^2+10m)\eta < H/4,
\]
a contradiction proving (4).

### An effective exceptional polynomial

We use a simple algebraic observation.
Given any finite system of polynomial equations over \(\mathbb Q\) with distinguished variable \(t\), one can compute a nonzero \(f(t)\in\mathbb Z[t]\) vanishing at every value of \(t\) constant on an irreducible component of its complex zero set.

Indeed use a monomial order in the other variables over \(\mathbb Q(t)\) and compute a monic Gröbner basis.
Invert a single nonzero integer polynomial \(f(t)\) clearing the denominators of the basis, its expressions in the original generators, the reductions of those generators, and the reductions to zero of the pair polynomials of the basis.
For clarity, the computation adjoins monic nonzero remainders of pair polynomials until none remain.
It terminates by strict increase of the leading monomial ideals in a Noetherian ring.
After localization the same monic divisions work over \(\mathbb C[t,1/f]\).
Monomials outside the leading ideal span the quotient and are independent there.
For independence one can pass to \(\mathbb C(t)\), where the pair reductions still prove the basis criterion.
Indeed a cancellation among highest monomials in a representation by multiples of the monic basis is a sum of monomial multiples of pair cancellations, which their reductions replace by terms with strictly smaller highest monomial.
This proves the leading term criterion by choosing the smallest possible highest monomial in a representation of a nonzero element.
It includes the cases of the zero ideal and the unit ideal.

The localized quotient is therefore free over \(\mathbb C[t,1/f]\).
If a component has constant \(t=t_0\) with \(f(t_0)\ne0\), take a polynomial vanishing on all the other components but nonzero somewhere on this one, by multiplying separators.
Its product with \(t-t_0\) vanishes everywhere on the original zero set.
A power of this product belongs to the defining ideal by the Nullstellensatz.
Freeness after localization forces the same power of the separator to vanish there, impossible by evaluation on that component.
This proves the observation.

### From a rank error to the list across groups

For (5), the graph equations for each factor are ordinary polynomial systems in the coefficients and phases with fixed operator coefficients once the labels are fixed.
Use all the slots with zeros for padding.
Take \(\eta\) from (4).
For each entry of the difference in (3), take the two outer labels \(g_i,\varphi(h_i)\) and the corresponding phases \(\alpha_i,\beta_i\).
The right sides after the two outer differences are entries of \(bQ\) and \(t\varphi(c)\psi(P)\).
They have the form [C2293 (1)](Yin_C_A2293_v1.md#statement), by moving each right label through the inner inverse by conjugation.
Include the images under the automorphisms among the marks.
The list lengths, powers and words are bounded by the format and the right coefficients are polynomials in the scalar slots and \(t\).
All cyclic labels have infinite order and the subgroup of the outer pair is torsion-free.

Choose \(\rho\) as the minimum of \(\eta\) and the finitely many computable rank bounds of C2293.
Then a value of (3) below \(\rho\) forces exact equality by that result and compression to an entry.
For every such equality at unit phases there are simultaneous polynomial witnesses for all entries, from a finite collection of systems over \(\mathbb Q\) depending only on \(n,B\).
Impose nonzero phases and \(t\ne0\) by inverse variables.
For the given marking the witnessing system implies the exact equality at **every** complex point of the system by the sufficiency in C2293.
This uses invertibility of each cyclic denominator for every nonzero phase parameter.

Take an irreducible component through the witness.
On a nonempty Zariski open subset of it we have \(2\nu(P)+2\nu(Q)<\eta\).
Indeed the ranks are those of \(b,c\), and each can be required to exceed a bound slightly below its observed value by [C128](Yin_C_A0128_v1.md#statement).
On this subset (4) applies with the original fixed labels and automorphisms, giving finitely many values of \(t\).
By irreducibility \(t\) is constant on the component.
Multiplying the exceptional polynomials for all the systems now proves (6).

Finally, the two monomials in the statement are units and commute up to \(\lambda_0^{ad-bc}\) in the indicated order, by moving integer powers across each other.
Use identity automorphisms.
Each nullity in (3) is bounded by the corresponding rank distance.
Subtracting the two exact products bounds the last term by twice the sum of those distances.
This proves the last assertion by (6) and distinctness of the powers of \(\lambda_0\).

## Current assessment

[Selected decision](#decision-reviewed-effective-scaling)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T09:12 |
| status | open |
| reason | Independent verification is pending for the scalar selection, the two paths with rank errors and the effective list for moving fractions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Computable bounds for two projected systems, the uniform polynomial and tolerance for moving rows, and the application to pairs of monomials. |
| argument | [Argument](#argument) | Selection of finite evaluations, dimension estimates, twisted interchanges, exceptional polynomial and the passage to varying groups. |
| dependency | [C128](Yin_C_A0128_v1.md#decision-rank-strata-at-fixed-support) | Zariski open lower bounds on the ranks of the numerator matrices. |
| dependency | [C2282](Yin_C_A2282_v1.md#decision-reviewed-projected-multipliers) | Split modules, dimensions of projections and ranks in the projected formulation. |
| dependency | [C2293](Yin_C_A2293_v1.md#decision-reviewed-cyclic-rank-gap) | Effective rank gaps and finite sufficient polynomial systems for simultaneous differences. |

### Decision reviewed-effective-scaling

| Field | Value |
| --- | --- |
| date | 2026-12-29T09:17 |
| status | proved |
| reason | Independent review verified the finite interpolation test, the rank losses on both paths and the computation of a containing polynomial. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Computable bounds for two projected systems, the uniform polynomial and tolerance for moving rows, and the application to pairs of monomials. |
| argument | [Argument](#argument) | Selection of finite evaluations, dimension estimates, twisted interchanges, exceptional polynomial and the passage to varying groups. |
| dependency | [C128](Yin_C_A0128_v1.md#decision-rank-strata-at-fixed-support) | Zariski open lower bounds on the ranks of the numerator matrices. |
| dependency | [C2282](Yin_C_A2282_v1.md#decision-reviewed-projected-multipliers) | Split modules, dimensions of projections and ranks in the projected formulation. |
| dependency | [C2293](Yin_C_A2293_v1.md#decision-reviewed-cyclic-rank-gap) | Effective rank gaps and finite sufficient polynomial systems for simultaneous differences. |
| review | [R2263](../audits/reviews/Yin_R_A2263_v1.md#finding) | Both bounds, the determinant test, the needed algebraic facts and the three declared inputs. |

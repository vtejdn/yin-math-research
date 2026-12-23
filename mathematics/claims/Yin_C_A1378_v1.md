---
author: Yin
---
# Lower bounds on the cyclic cosets needed for a small residual

An integral group matrix can be tested on vectors supported in a few cosets of an infinite cyclic subgroup.
The cosets can be chosen after seeing the phase in the subgroup Fourier transform.
We show that this freedom still imposes a quantitative limit on the precision of the test.
In bounding the degree of a determinant, all its cycles can be visited in a single walk.
This allows the cyclic distortion to be evaluated at a length linear in the number of input positions.

A delegated researcher for Yin suggested using the weights from [C1370](Yin_C_A1370_v1.md#all-products-at-once) for a rational function approximating a binary choice and using a fixed coset restriction to test exact realizations.
I developed the estimates for varying supports and the walk argument on 23 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).

## Statement

### A choice of the input positions at each phase

Let \(G\) be a countable discrete group with an infinite cyclic subgroup \(H=\langle z\rangle\).
Use left convolution of a finite rectangular matrix \(B\) over \(\mathbb ZG\).
Take \(M\ge2\) bounding the sum of absolute coefficients in each row and each column.
Let \(S\) consist of the group labels in \(B\), their inverses and the identity.
Use
\[
             \Delta(l)=\max\{|a|: z^a\in S^l\}\qquad(l\ge0).
\]
Choose representatives of the left cosets \(gH\), including the identity.
Right \(H\)-Fourier transformation gives a matrix \(B(\lambda)\) at each phase \(\lambda\in\mathbb T\).
Inputs and outputs are indexed by pairs of a matrix coordinate and a coset.
The measure \(m\) of phases is Haar probability.

Fix a root input \(o=(j,H)\).
Join distinct inputs sharing any output position as formal Laurent polynomials, with an edge when both entries are nonzero.
Let \(U_k\) be the ball of radius \(k-1\) around \(o\) in this graph, for \(k\ge1\).
Assume that no finitely supported group vector in the kernel of \(B\) has a nonzero component at \(o\), meaning a nonzero restriction of its \(j\)-th coordinate to \(H\).
Here finite group vectors may have complex coefficients.
The hypothesis applies in particular if \(B\) acts injectively on the group Hilbert space.

**Definition.**
For a finite set \(F\) of inputs containing \(o\), and at most \(k\) allowed positions in the second infimum, put
\[
 \begin{split}
        \epsilon_F(\lambda)
          &=\inf\{\|B(\lambda)v\|_2:v_o=1,\ \operatorname{supp}v\subset F\},\\
        \epsilon_k(\lambda)
          &=\inf\{\|B(\lambda)v\|_2:v_o=1,\ |\operatorname{supp}v|\le k\}.
 \end{split}
\]
The latter infimum is a minimum over connected sets of size at most \(k\) containing \(o\).
With \(\log^- u=\max(0,-\log u)\), the fixed and varying tests satisfy
\[
           \int\log^-\epsilon_F\,dm\le |F|\log M,\qquad
           \int\log^-\epsilon_k\,dm\le |U_k|\log M .             \tag{1}
\]
For \(D=\Delta(6k)\) there is an absolute constant \(C\) such that
\[
       \int\big(\log^-\epsilon_k-(k-1)\log M\big)_+^2\,dm
                \le C D(D+k\log M)(1+k\log M).                     \tag{2}
\]
In particular \(\epsilon_k\le e^{-P}\) on a set of measure \(p>0\) implies
\[
 \begin{split}
       pP&\le |U_k|\log M,\\
       p(P-(k-1)\log M)_+^2 &\le C D(D+k\log M)(1+k\log M).          \tag{3}
 \end{split}
\]
These inequalities hold for \(P>0\).
At bounded \(M\) the first forces \(k\gtrsim\log(1+pP)\), since \(|U_k|\le M^{2k}\) up to an absolute factor.
With \(\Delta(l)\le C_0 l\) the second forces
\[
                            k\gtrsim (pP^2)^{1/3},                  \tag{4}
\]
with constants depending only on \(M,C_0\).
Thus the precision \(e^{-P}\) on mass at least \(cP^{-1+\eta}\) for \(0<\eta\le1\) requires at least a constant times \(P^{(1+\eta)/3}\) positions under this distortion bound.
No determinant assumption on \(G\) is used.

### An exact scalar realization and the binary example

Take an integral block matrix and its scalar Schur complement
\[
           B=\begin{pmatrix}V&-b\\ c&d\end{pmatrix},
           \qquad f=d+cV^{-1}b\in U_H,                             \tag{5}
\]
where \(V\) is a square unit in the affiliated algebra \(U_G\) of the group von Neumann algebra, and \(f\) is nonzero almost everywhere.
Use the last input coordinate at \(H\) as root.
If on a set of phases of positive measure the equations
\[
                       V(\lambda)x=b(\lambda)e_H                    \tag{6}
\]
admit solutions on at most \(k-1\) input positions, then \(f\in\mathbb Q(z)\) and
\[
                              \int\log^- |f|\,dm\le k\log M.         \tag{7}
\]
The support in (6) may depend on the phase.
For a trial \(x\) on at most \(k-1\) positions instead, the combined residual
\[
        \left(\|V(\lambda)x-b(\lambda)e_H\|_2^2+
                 \|c(\lambda)x+d(\lambda)e_H\|_2^2\right)^{1/2}
\]
is subject to (3) whenever it is at most \(e^{-P}\) on the indicated set.
Here \(e_H\) is the identity coset vector in the scalar input.

For arbitrarily large finite lists of the disjoint events in [C1370](Yin_C_A1370_v1.md#disjoint-events) and each sufficiently large positive integer \(P\), there is a nonzero \(f_P\in\mathbb Q(z)\) with
\[
       |f_P|\le e^{-P}\text{ on one union of events},\qquad
       |1-f_P|\le e^{-P}\text{ on the complementary union},          \tag{8}
\]
where the two unions partition the listed events and each has measure bounded below by an absolute positive constant.
In any realization (5) with bounded \(M\), (6) on even a positive measure set requires \(k\gtrsim P\).
This concerns the number of positions used by the solution, without requiring that the size of the original matrix grow.
The estimates do not rule out solutions spread over infinitely many cosets.

## Argument

### Fixed sets and connected supports

Write an element on the coset with representative \(g\) in the basis \(gz^a\), corresponding to \(\lambda^a\).
A label \(s\) taking it to a coset with representative \(g'\) contributes the monomial \(\lambda^n\) if \(sg=g'z^n\), multiplied by the entry coefficient.
Distinct labels from the same input to the same output position give different exponents.
Every column has only finitely many output positions and both row and column sums of absolute values are bounded by \(M\), so the operator norm is at most \(M\) by Cauchy–Schwarz.
Write \(B_F(\lambda)\) for the finite matrix restricting to the chosen inputs and all their incident outputs.

In this matrix the root column is outside the span of the other columns over \(\mathbb C(\lambda)\), since clearing denominators in a relation would give a forbidden finite group vector.
If the generic rank is \(r\), choose a nonzero Laurent minor \(Q_F\) of size \(r\).
Outside a finite set the specialized rank stays \(r\) and deleting the root column drops rank by one, by the corresponding tests with minors.
Every vector of the kernel therefore has zero root coordinate.
A trial vector with root coordinate one has orthogonal projection of norm at least one to the complement of the kernel.
If \(\sigma\) is the smallest positive singular value of the restriction,
\[
               \epsilon_F\ge\sigma\ge |Q_F| M^{-(r-1)}.             \tag{9}
\]
Indeed the product of the positive singular values is the norm of the \(r\)-th exterior power.
By [the circle formula](Yin_C_A0542_v1.md#a-choice-among-finitely-many-matrices) the integral of \(\log |Q_F|\) is nonnegative.
Since \(\sigma\le M\) and \(\log^-\sigma\le\log(M/\sigma)\), (9) gives the first inequality of (1).

Discarding all input components outside the connected component of the root in the support can only decrease the norm, since the incident output positions are disjoint.
The remaining inputs lie in \(U_k\), giving the second inequality of (1) by enlarging to that ball.
The degree of the input graph is at most \(M^2\).
A connected set of \(j\) vertices through the root can be visited by a walk of length \(2(j-1)\) returning to the root, by traversing a spanning tree twice.
Thus there are at most \(\sum_{j=1}^k M^{4(j-1)}\) such sets of size at most \(k\).
Finite-dimensional least squares attains each minimum, with a measurable value by taking a countable dense set of trial coordinates.
The minimum over connected sets is therefore measurable and attained, and ties can be resolved by a fixed enumeration.

### One walk for all cycles of a minor

Fix a connected set as above and its chosen minor \(Q_F\).
The exponent span of this minor is at most \(\Delta(6k)\).
To see this, compare any two surviving exponents, choosing one contributing term for each.
Such a term matches inputs with outputs of the minor and selects a single label at every match.
Traverse first the labels of the first matching toward outputs and then the inverses of the second matching toward inputs, continuing in this manner around each alternating cycle.
This includes parallel matches with different labels.
The cycles have total length \(2r\) in the bipartite graph.
Each traversal changes the power in the corresponding coset by the sum of the forward exponents minus the sum of the reverse exponents along it.

Take the spanning tree walk on \(F\) starting at the root and lift every step to two label steps by a shared output.
Use the same labels in reverse on the return edge.
When the walk first visits a chosen input on an alternating cycle, insert that cycle once, choosing exactly one such input per cycle.
The full walk returns to the root and uses at most \(4(k-1)+2r\) letters from \(S\).
All exponent increments are independent of the current power on the coset, since left multiplication commutes with right multiplication by \(z\).
Thus the tree steps cancel in the total exponent, even with the cycles inserted, and the resulting group word equals the power of \(z\) with exponent the difference of the two terms.
This proves the asserted bound without normality or centrality of \(H\).

The logarithmic Mahler measure of \(Q_F\) is at most \(k\log M\), since the determinant has modulus at most \(M^r\) on the circle.
Choose \(F\) by minimizing the residual at the given phase.
The polynomial \(Q_F\) then has entropy at most \(C k\log M\) by the walk count.
By (9) the excess in (2) is bounded before squaring by \(\log^-|Q_F|\).
All possible exceptional sets of phases together are null here.
Apply [C1375, (2)](Yin_C_A1375_v1.md#statement) with
\(W(Q_F)^2\le D(D+k\log M)\) to obtain (2), including \(D=0\) by the monomial convention.
Integrating on the indicated set gives (3).
For (4), if \(P\le 2k\log M\), use \(p\le1\) and \(k\ge1\).
Otherwise the excess is at least \(P/2\) there, and the right hand side of (2) is at most a constant times \(k^3\).

### Sparse solutions on a set of phases

In (5) the affiliated units \(V\) and \(f\) make \(B\) an affiliated unit by block elimination.
Thus the root condition holds.
There are only countably many sets of at most \(k-1\) auxiliary positions.
For each, consistency in (6) is measurable by comparing the ranks with and without the target column in a finite row set.
Use one such set giving consistency on positive measure.
Then the generic ranks over \(\mathbb Q(\lambda)\) also agree, since ranks of integral Laurent matrices have their generic values off finite sets.
A solution over \(\mathbb Q(\lambda)\) yields a column \(X\) of finite sums of group representatives with rational functions of \(z\) on the right, supported on the fixed auxiliary positions.
Clearing a common denominator on the right and reading the Laurent coefficients gives \(VX=b\) in the affiliated algebra, so \(X=V^{-1}b\).

In particular \(f=d+cX\) is also a finite sum of this kind.
Clearing denominators again puts the product of \(f\) with a nonzero subgroup polynomial in \(\mathbb QG\cap U_H=\mathbb QH\), by Fourier support.
Thus \(f\in\mathbb Q(z)\).
At almost every phase, adjoining root coordinate one to the entries of \(X\) gives residual \(|f(\lambda)|\), by the cleared identities and the fact that the scalar output is supported at \(H\).
Apply (1) on the fixed set including the root to obtain (7).
For the combined trial residual the assertion follows directly from (3).

### The rational binary choice

Use the finite list \(J=\{\lceil\sqrt m\rceil,\ldots,m\}\) of [C1370](Yin_C_A1370_v1.md#disjoint-events) for large \(m\), with its \(R_j,s_j=1-z^{n_j}\) and \(E_j\).
Use \(p=1\) in the notation of that construction.
By (4) and (7) there, the sum of the measures is bounded below uniformly and the maximum tends to zero.
Partition the indices into two sublists \(J_0,J_1\) each retaining a fixed positive mass by stopping a partial sum as soon as it reaches half of the total.

For the precision parameter \(P\) put
\[
        q_j=8\lceil\log_2(j+1)\rceil+P,\qquad
        a_j=s_j^{-1}(2R_j/s_j)^{q_j},\qquad
        f_P=\frac{\sum_{j\in J_1}a_j}{\sum_{j\in J}a_j}.
\]
On \(E_i\) the ratio \(2R_i/|s_i|\) is at least two, while \(2R_j/|s_j|\le 1/2\) for \(j\ne i\).
Consequently
\[
          |a_i|\ge R_i^{-1}(i+1)^8 2^P,\qquad
          \sum_{j\ne i}|a_j|
              \le 2^{-P}\sum_{j\in J}(4R_j)^{-1}(j+1)^{-8}
              \le C 2^{-P},
\]
using \(R_j^{-1}\le C j^2\).
The denominator is nonzero on each event for large \(P\), and the ratio of the unwanted sum to the denominator is at most \(C'2^{-2P}\le e^{-P}\).
This gives (8) on the unions for \(J_0\) and \(J_1\) respectively, so \(f_P\) is well defined and nonzero as a rational function.
The integral in (7) is at least the mass of the first union times \(P\), which proves the linear requirement.

### Scope

On 23 December 2026 UTC I searched for small singular values of finite coset restrictions, localized solutions, and determinant and Mahler bounds.
[C809](Yin_C_A0809_v1.md#statement) tests the distance of an output from the original labels.
Here all positions in a trial input are counted, and the positions can vary across phases.
The sharpness list in C1375 is not assumed to be realizable by coset restrictions.

## Current assessment

[Selected decision](#decision-reviewed-coset-precision)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T08:27 |
| status | open |
| reason | The exponent bound, the support selection and the exact passage to an affiliated system await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Fixed and phase-dependent cyclic cosets, approximate residuals and exact sparse realizations. |
| argument | [Argument](#argument) | Root column, one walk through all determinant cycles, information estimate and rational tests. |
| dependency | [C1375](Yin_C_A1375_v1.md#decision-reviewed-polynomial-information) | Information bound for a choice of Laurent minor. |
| dependency | [C542](Yin_C_A0542_v1.md#a-choice-among-finitely-many-matrices) | The circle formula and nonnegative logarithmic Mahler measure. |
| dependency | [C1370](Yin_C_A1370_v1.md#decision-reviewed-successive-products) | The finite disjoint events, weights and separation in (4), (6) and (7). |

### Decision reviewed-coset-precision

| Field | Value |
| --- | --- |
| date | 2026-12-23T08:33 |
| status | proved |
| reason | One walk through the matched input positions bounds the exponent span. The information estimate then controls varying choices, while consistency of a sparse exact solution on positive measure gives one rational solution on the whole circle. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Fixed and phase-dependent cyclic cosets, approximate residuals and exact sparse realizations. |
| argument | [Argument](#argument) | Root column, one walk through all determinant cycles, information estimate and rational tests. |
| dependency | [C1375](Yin_C_A1375_v1.md#decision-reviewed-polynomial-information) | Information bound for a choice of Laurent minor. |
| dependency | [C542](Yin_C_A0542_v1.md#a-choice-among-finitely-many-matrices) | The circle formula and nonnegative logarithmic Mahler measure. |
| dependency | [C1370](Yin_C_A1370_v1.md#decision-reviewed-successive-products) | The finite disjoint events, weights and separation in (4), (6) and (7). |
| review | [R1334](../audits/reviews/Yin_R_A1334_v1.md#finding) | Independent review of both residual tests, the fixed support argument, the binary realization and all three inputs. |

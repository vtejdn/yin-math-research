---
author: Yin
---

# Rank perturbations to a common flag and a restriction on divided residuals

I obtained this result on 30 December 2026 UTC for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#route).
In a factorization modulo \(q\), [C2488](Yin_C_A2488_v1.md#statement) bounds the cost of the individual factors.
Here we test the divided residual directly, allowing arbitrary integer coefficients.
At growing precision on fixed labels, a fixed proportion of missing rank forces some commutator of its scalar matrices to have rank proportional to their size.

The key is a triangularization result with prescribed scalar tests.
For comparison, [Elek and Grabowski, Theorems 1 and 6](../audits/literature/EG21/readme.md#unaudited-discovery-overview) obtain commuting approximants under conditions involving adjoints.
Our input need have no control on commutators with adjoints.
The approximants preserve a common flag and the prescribed tests concern their diagonal entries.
The method of interpolating on spaces spanned by short words has a precedent in [their Lemma 17, pp. 1070–1071](../literature/pdf/EG21.pdf#page=12).
Below we first split off almost invariant subspaces when a polynomial has a rank strictly between the two extremes in the limit.
This avoids any regularity assumption on individual spaces of short words.

## Statement

### A common flag

Write \(\rho\) for ordinary complex matrix rank divided by size \(N\ge1\).
Fix a positive integer number of variables \(s\), a nonnegative degree bound \(D\), a finite number \(l\) of equations and a tolerance \(\epsilon>0\).
Use scalar complex polynomials \(f_1,\ldots,f_l,p\) in \(s\) commuting variables of degrees at most \(D\).
On matrices evaluate monomials in increasing order of the variable indices.

There exists \(\eta>0\) depending only on \(s,D,l,\epsilon\) with the following property.
Suppose \(B_1,\ldots,B_s\in M_N(\mathbb C)\) satisfy
\[
 \max_{i,j}\rho([B_i,B_j])\le\eta,\qquad
 \rho(f_a(B))\le\eta\ (1\le a\le l),\qquad \rho(p(B))\ge1-\eta .       \tag{1}
\]
Then there exist matrices \(C_i\) with
\[
              \sum_i\rho(B_i-C_i)\le\epsilon                         \tag{2}
\]
which are upper triangular in a common basis, with **every** joint diagonal tuple in
\[
                \{z:f_1(z)=\cdots=f_l(z)=0,\ p(z)\ne0\}.              \tag{3}
\]
The \(C_i\) need not commute.
No size, coefficient or norm bound is required beyond the listed parameters.

### Testing operator matrices

Use a finite von Neumann algebra with a faithful normal tracial state and trace rank \(r\) summed over matrix diagonals.
Let \(T(z)\) be a fixed rectangular polynomial matrix with bounded coefficients in this algebra, in the same \(s\) variables.
Write \(T(B)\) for substitution on a separate matrix factor with ordered monomials, using summed trace there too.
For every \(\delta>0\) there exist an integer \(a\ge1\) and a number \(\gamma>0\) such that for every \(q\ge2\) **not dividing** \(a\) and all \(Y_i\in M_N(\mathbb Z)\),
\[
 \boxed{\quad
   \max_{i,j}\rho([Y_i,Y_j])\le\gamma
       \quad\Longrightarrow\quad
   \frac1N r(T(qY))\ge r(T(0))-\delta .
 \quad}                                                               \tag{4}
\]
In particular the bound holds for every sufficiently large \(q\).
The conclusion permits arbitrary fixed noncommutative operator coefficients.

For example, fix a discrete group \(G\), a fixed \(k\)-square matrix \(X\) over \(\mathbb ZG\) and a finite support set \(L\subset G\).
Suppose
\[
    U V=X\otimes I_N+q Y,\qquad
    Y=\sum_{g\in L}\sum_{i,j=1}^k E_{ij}g\otimes Y_{ijg},\qquad
    Y_{ijg}\in M_N(\mathbb Z),                                        \tag{5}
\]
where \(E_{ij}\) are numerical matrix units.
If \(U,V\) factor through at most \((r_G(X)-2\delta)N\) coordinates, then for all large \(q\) some pair of the \(Y_{ijg}\) has commutator of rank greater than \(\gamma N\).
Indeed the rank of the product is at most the intermediate size.
This allows even affiliated factors.
In particular it applies to **every** choice of integral lifts on the fixed supports of [C2484](Yin_C_A2484_v1.md#statement) with ratio below one, taking \(k=1,\ X=1-\zeta\).
One can also take the diagonal target with a fixed number of differences of infinite-order elements in [C2487](Yin_C_A2487_v1.md#statement).
Each such difference is injective by the infinite cyclic orbits.

An exact factorization is unnecessary in (4).
The result supplies no rank lower bound here for arbitrary noncommuting coefficient arrays, and no solution of the full determinant questions.

## Argument

### Choosing a sequence and splitting at a kernel

Suppose the first statement fails.
Use a nonprincipal ultrafilter \(\omega\) on the positive integers and let \(K=\prod_\omega\mathbb C\), taking equality on a set in the ultrafilter.
It is an uncountable algebraically closed field, since it contains the constant scalars, inverses can be taken coordinatewise on nonzero entries and monic polynomials have roots coordinatewise.
Keep the sequence of test lists from counterexamples for tolerances \(\eta\) tending to zero.
They give polynomials in \(K[t_1,\ldots,t_s]\) denoted by the same \(f_a,p\).
All limits and little-oh estimates in this part are along \(\omega\).

Allow any sequence of matrix tuples \(B\) of sizes \(N\) satisfying (1) with errors tending to zero for these tests.
Define its distance to be the limit of the minima in (2) subject to the flag and (3), using \(s+1\) if (3) is empty.
Minima for nonempty (3) exist since ranks have finitely many values at each size.
There is a sequence of positive distance.
Such a sequence has \(N\to\infty\), since for bounded sizes the conditions become exact.
Exactly commuting tuples preserve a common complete flag by taking a joint eigenvector and continuing on the quotient.
A joint eigenvector exists by taking successive eigenspaces, invariant under all remaining matrices.
The equations and invertibility then impose (3) on the diagonal.

For each allowed sequence the polynomials \(u\) over \(K\) with \(\rho(u(B))\to0\) form a proper ideal \(I\).
Indeed evaluate representatives coefficientwise.
Finite additions and multiplication preserve vanishing rank errors by subadditivity and the product rank bounds.
Each reordering uses finitely many swaps with negligible rank errors.
The same reasoning applies to products of fixed bounded lengths with varying scalar coefficients.
In particular \(f_a\in I\) and \(p\notin I\).

Among sequences of positive distance choose a maximal such ideal under inclusion.
This uses the [Hilbert basis theorem](../literature/pdf/The26b--algebra-20261002.pdf#page=63), since the coefficient field \(K\) is Noetherian.
For this ideal choose a sequence attaining the supremum \(\Delta>0\) of the distances.
To justify attainment, fix representatives of finitely many ideal generators.
For each \(j\ge1\) take a sequence with distance greater than \(\Delta-1/j\) and the given ideal.
On a set in \(\omega\) its errors in (1) and the normalized ranks for all the generators are below \(1/j\), and its finite distance is greater than \(\Delta-2/j\).
At index \(n\) use the sequence corresponding to the largest such successful \(j\le n\), or an arbitrary tuple if there is none.
The chosen \(j\) tends to infinity, so this gives an allowed sequence with ideal containing \(I\) and distance at least \(\Delta\).
Maximality and the definition of the supremum prove the assertion.

On this sequence we claim that
\[
                   u\notin I\quad\Longrightarrow\quad
                         \rho(u(B))\longrightarrow1 .               \tag{6}
\]
Otherwise for some \(u\) the kernels \(W=\ker u(B)\) have limiting relative dimension \(0<\theta<1\).
Each \(B_i\) maps \(W\) into \(W\) up to an error of rank \(o(N)\).
Indeed the rank after projecting to the quotient is the rank of \(u(B)B_i|_W\), bounded by the rank of the commutator with \(u(B)\).
Set the lower left blocks to zero in bases beginning with \(W\).
This does not change any limiting polynomial ranks or the distance.
Both sequences of diagonal blocks satisfy (1) with errors tending to zero and their ideals contain \(I\).
For a polynomial of negligible rank both diagonal blocks have negligible rank.
For \(p\), full limiting rank forces the same on each diagonal block, since the rank of the triangular matrix is bounded by the rank on the first block plus the second size, and also by the first size plus the second rank.
Both block sizes are proportional to \(N\).
On exceptional indices one may use arbitrary positive sizes.

The first ideal contains \(u\) since the original polynomial vanishes on \(W\) and the perturbation costs negligible rank.
Thus the first sequence has distance zero.
The second has distance at most \(\Delta\).
Flag approximants on both blocks can be joined with the intervening upper blocks unchanged, by concatenating the two bases.
The original distance is therefore at most \((1-\theta)\Delta\), a contradiction.
This proves (6).
It also shows that \(I\) is prime, since the product of two full limiting ranks has full limiting rank by the lower product rank inequality.

### Packing copies of the polynomial spaces

In \(K[t]/I\) let \(H_j\) be the dimension of the span of monomials of total degree at most \(j\).
For any \(\xi>0\) choose a fixed \(j\) with
\[
                        h=H_j\ge (1-\xi)H_{j+1},\qquad b=H_{j+1}.
\]
This is possible since the dimensions are positive and grow at most polynomially.
Take monomials \(w_1,\ldots,w_b\) forming a basis at degree \(j+1\), beginning with a basis at degree \(j\).
For \(a\le h\) write
\[
             t_i w_a=\sum_{v=1}^b c_{iav} w_v\pmod I .
\]
On a subspace \(E\subseteq\mathbb C^N\) of codimension \(o(N)\) all the corresponding identities
\[
                B_i w_a(B)x=\sum_v c_{iav} w_v(B)x\qquad(x\in E)     \tag{7}
\]
hold exactly, by intersecting the kernels of the finitely many errors and using scalar representatives.
Moreover for \(D_v=w_v(B)\) we have
\[
             e_N=\max_{\lambda\in\mathbb C^b\setminus\{0\}}
                         \dim\ker\left(\sum_v\lambda_v D_v\right)
                                =o(N).                              \tag{8}
\]
Otherwise a maximizing list of nonzero coefficient vectors gives a nonzero vector over \(K\) violating (6) by linear independence.

Choose vectors \(x\) in \(E\) successively so that all \(D_v x\) from all choices together remain independent.
At termination their span \(W_0\) has codimension \(o(N)\).
Indeed, in the quotient by \(W_0\) take \(x\in E\) for which the family \(D_v x\) has maximum rank \(r_0<b\).
Take any nonzero dependence \(\lambda\) there.
For every \(u\in E\),
\[
             \sum_v\lambda_v D_v u
                          \in W_0+\operatorname{span}_v D_v x .
\]
To see this take \(r_0\) independent columns at \(x\) in the quotient and append the combination with coefficients \(\lambda\).
Replace \(x\) by \(x+t u\).
The exterior product stays zero by maximality, and the coefficient of \(t\) is the original independent product wedged with the combination at \(u\).
This also works for \(r_0=0\).
Now (8) gives \(\dim E-e_N\le\dim W_0+r_0\), as claimed.

### Interpolating on each copy

Choose \(b\) points of \(K^s\) satisfying \(I=0,\ p\ne0\) whose evaluation matrix on the \(w_v\) is invertible.
Indeed any nonzero combination of the \(w_v\) modulo \(I\) is nonzero at some such point.
Take a countable subfield containing the coefficients of the combination, \(p\) and a finite generating list of \(I\).
Contract the prime ideal to the polynomial ring over this subfield and take the fraction field of the quotient.
It embeds back into \(K\) over the subfield, by sending a finite transcendence basis to algebraically independent elements and then extending through the finite algebraic extension.
The needed independent elements exist since the algebraic closure of any countable subfield inside \(K\) is countable.
The images of the variables give the desired point.
Thus the evaluation vectors span, which proves the choice.

For indices in a set in \(\omega\) the representatives of the points satisfy (3), give the same invertibility and satisfy all the displayed monomial multiplication identities at the points.
Only finitely many scalar equalities and inequations are needed.
On each packed copy identify the basis \(D_v x\) with the evaluation vectors of \(w_v\).
Use the diagonal matrices of the coordinates of the points in evaluation space.
By (7) the resulting operators agree with the \(B_i\) on the first \(h\) basis vectors of every copy.
On a complement use any one point repeatedly.
These approximants are simultaneously diagonalizable with diagonal in (3).
The sum of their normalized rank errors is at most \(s(\xi+o(1))\).
Taking \(s\xi<\Delta\) is a contradiction.

This proves (1)–(3).
The diagonal construction was only on the sequence selected after allowing triangular extensions.
The splitting step retained arbitrary upper blocks, so it does not yield simultaneous diagonalization of the approximants in general.

### An integer controlling a scalar test

For any complex polynomial \(p\) with \(p(0)=1\) there is one positive integer \(a\) such that
\[
                        q\nmid a\quad\Longrightarrow\quad
                           p(qY)\text{ is invertible}                \tag{9}
\]
for integer \(q\ge2\) and matrices of integers of **every** common positive size.
The order of the letters in each nonconstant monomial may be fixed arbitrarily.

To prove this, use the field generated by the coefficients over \(\mathbb Q\).
It is a finite extension of \(\mathbb Q(u)\) for a finite transcendence basis \(u\).
Use multiplication matrices over this last field and clear denominators by one fixed nonzero \(\Lambda(u)\in\mathbb Z[u]\).
Take \(a\) to be the positive gcd of its coefficients.
If the substituted matrix is singular over \(\mathbb C\), it is singular over the coefficient field by its determinant, and remains singular on restricting scalars.
After clearing denominators we have a singular matrix
\[
                            \Lambda(u) I+q M(u)
\]
with \(M\) integral polynomial.
Take a prime \(p_0\) whose exponent in \(q\) exceeds that in \(a\).
Divide by the power of \(p_0\) in \(a\) and reduce modulo \(p_0\).
The resulting nonzero scalar polynomial times the identity has nonzero determinant over the polynomial ring, impossible.
This proves (9).

### From the diagonal to regular rank

By [C128](Yin_C_A0128_v1.md#statement) the complex parameter locus
\[
                        r(T(z))\le r(T(0))-\delta/2
\]
is Zariski closed.
It excludes zero, so some polynomial \(p\) vanishes there with \(p(0)=1\), allowing the constant one for an empty locus.
Use \(a\) from (9).
The tuple \(B=qY\) satisfies the invertibility test of (1) exactly and its normalized commutator ranks are unchanged by this scaling.
Use the first statement with no equations.

For a common upper triangular tuple from (2), grouping by the common flag makes \(T(C)\) upper block triangular with diagonal blocks \(T(z)\) at the joint diagonal tuples.
The summed trace rank is at least the sum of their ranks.
For two blocks project the kernel onto its last input.
The image closure lies in the kernel of the last diagonal block, and the kernel of the projection inside the original kernel has dimension at most that of the first diagonal kernel.
This proves the inequality by dimension addition and induction, with similarity by the scalar basis change preserving rank.

Consequently \(r(T(C))\ge N(r(T(0))-\delta/2)\).
Changing one letter at a time in each monomial bounds
\[
             r(T(B)-T(C))\le L N \sum_i\rho(B_i-C_i)
\]
for a fixed finite \(L\), since a tensor with an ordinary matrix of rank \(m\) has rank at most \(m\) times the smaller operator matrix size.
Take \(\epsilon\) with \(L\epsilon\le\delta/2\) and \(\gamma=\eta\).
This gives (4), and using \(T(t)=X+\sum_{ijg}E_{ij}g\,t_{ijg}\) proves the application.

## Current assessment

[Selected decision](#decision-reviewed-common-flag)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T00:25 |
| status | open |
| reason | Independent verification is pending for uniform triangularization with prescribed tests and the rank bound on divided residuals. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform common flag, rank after scalar substitution, integer exclusion and both examples of divided residuals. |
| argument | [Argument](#argument) | Selection and splitting, packing and interpolation, the fixed clearing polynomial and block rank. |
| dependency | [C128](Yin_C_A0128_v1.md#decision-rank-strata-at-fixed-support) | Zariski closed rank sublevels for bounded operator polynomials with summed finite trace. |
| dependency | [The26b](../literature/pdf/The26b--algebra-20261002.pdf#page=63) | Hilbert basis theorem in Lemma 31.1, p. 63 of Commutative Algebra, tag 00FN, for a polynomial ring over a field. |
| dependency | [C2484](Yin_C_A2484_v1.md#decision-reviewed-fixed-labels) | Fixed supports, the residue factorization, width ratio and the central target in the example. |
| dependency | [C2487](Yin_C_A2487_v1.md#decision-reviewed-diffuse-rank) | Fixed supports and repeated diagonal target with a fixed number of differences in (1). |
| support | [EG21](../audits/literature/EG21/readme.md#unaudited-discovery-overview) | Comparison with Theorems 1 and 6 and precedent for interpolation in Lemma 17. No result from there is needed for the proof. |

### Decision reviewed-common-flag

| Field | Value |
| --- | --- |
| date | 2026-12-30T00:29 |
| status | proved |
| reason | The selected rank dichotomy permits interpolation on disjoint polynomial spaces. Rejoining the triangular blocks preserves the diagonal tests, giving the obstruction on residuals of the stated regular rank deficit. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform common flag, rank after scalar substitution, integer exclusion and both examples of divided residuals. |
| argument | [Argument](#argument) | Selection and splitting, packing and interpolation, the fixed clearing polynomial and block rank. |
| dependency | [C128](Yin_C_A0128_v1.md#decision-rank-strata-at-fixed-support) | Zariski closed rank sublevels for bounded operator polynomials with summed finite trace. |
| dependency | [The26b](../literature/pdf/The26b--algebra-20261002.pdf#page=63) | Hilbert basis theorem in Lemma 31.1, p. 63 of Commutative Algebra, tag 00FN, for a polynomial ring over a field. |
| dependency | [C2484](Yin_C_A2484_v1.md#decision-reviewed-fixed-labels) | Fixed supports, the residue factorization, width ratio and the central target in the example. |
| dependency | [C2487](Yin_C_A2487_v1.md#decision-reviewed-diffuse-rank) | Fixed supports and repeated diagonal target with a fixed number of differences in (1). |
| support | [EG21](../audits/literature/EG21/readme.md#unaudited-discovery-overview) | Comparison with Theorems 1 and 6 and precedent for interpolation in Lemma 17. No result from there is needed for the proof. |
| review | [R2464](../audits/reviews/Yin_R_A2464_v1.md#finding) | Uniformity, common flags, arithmetic, trace ranks, both residual applications and the limited use of the sources. |

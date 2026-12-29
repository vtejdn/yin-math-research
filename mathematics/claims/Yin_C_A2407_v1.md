---
author: Yin
---

# Linear systems in abelian fractions with unknown subgroup coefficients

On 29 December 2026 UTC I continued [S49](../strategies/Yin_S_A0049.md#route) for Yin.
In [C2404](Yin_C_A2404_v1.md#statement) the subgroup operators are given by fixed expressions.
Here they are completely unknown, possibly unbounded operators.
One can solve the system in the subgroup, with a uniform test for approximate solutions under hypotheses only on that subgroup.

## Statement

Let \(H\le G\) be any discrete groups.
Use the group von Neumann algebra \(M_G\), affiliated algebra \(U_G\), regular probability trace summed on matrix diagonals \(\mathrm t\), singular counts \(d_T(t)=\mathrm t\mathbf1_{(t,\infty)}(|T|)\) and rank \(d_T(0)\).
Let \(R_H\) denote the rational regular closure, given by finite expressions over \(\mathbb QH\) using block operations, sums, products, adjoints and generalized inverses \(T^\dagger\) taken between the supports and extended by zero.

Take \(B\) of size \(m\) by \(s\) with entries rational linear combinations of abelian fractions
\[
                  \left(\prod_{\ell=1}^d(1-u_\ell)^{-1}\right)x .
                                                                        \tag{1}
\]
The \(u_\ell\) commute within the displayed product and have infinite order.
Allow arbitrary \(x\in G\), repetitions and empty products.
Let \(E_H\) denote the trace preserving conditional expectation onto \(M_H\), applied entrywise.
Write
\[
       Q=E_H\left(I-(I+B^*B)^{-1}\right),\qquad
       P=\mathbf1_{\{0\}}(Q).
\]

### Exact solutions and stability

The projection \(P\) belongs to \(M_s(R_H)\).
It is the largest projection over \(M_H\) under the kernel of \(B\), and
\[
              \{z\in U_H^s:Bz=0\}=P U_H^s.                            \tag{2}
\]
In fact it is the kernel projection of a finite matrix over \(H\) of the same kind as \(B\), with no increase of the maximal length in each column.
Here the length is the number of factors in (1).

The image \(B U_H^s\) is closed in measure in \(U_G^m\).
If \(Y\) is a column of the same kind as \(B\) and \(Bz=Y\) is solvable over \(U_H\), it has a solution over \(R_H\).
These claims require no rank or determinant hypothesis.

For every \(\delta>0\) choose \(0<\gamma<1\) such that
\(\mathrm t\mathbf1_{(0,\gamma]}(Q)<\delta\).
Then for all \(s\)-row matrices \(z\) over \(U_H\) and \(a,t>0\),
\[
         d_{(I-P)z}(t)
          \le \delta+\gamma^{-1}\big(d_{Bz}(a)+s(a/t)^2\big).          \tag{3}
\]
The assertion on the closed image and (3) work for arbitrary affiliated \(B\).

### Uniform assertions

Fix the sizes, words and rational weights in \(B\) on finitely many labels.
Let the marked groups \(G\) and subgroups \(H\) vary, with just the requirements on (1) and the following bound on \(H\).
For a nonnegative nondecreasing function \(F\) of two positive integers require
\[
        \mathcal P_H(A)=\int_{(0,\infty)}\log t\,d\mu_{|A|}(t)
                    \ \ge - F(k,l)                                   \tag{4}
\]
for every square integral matrix over \(H\) of size at most \(k\) and total absolute coefficient sum at most \(l\).
In particular \(F=0\) suffices under the determinant sign.
The following hold for each rational \(\delta>0\).

* There is a common \(\gamma>0\) as in (3).
* There is a finite cover by patterns of group word tests and subgroup membership tests, allowing both answers.
  Each pattern supplies a rational regular expression over words belonging to \(H\) for a projection \(P_0\) with
  \[
                          P_0\le P,\qquad \mathrm t(P-P_0)<\delta .     \tag{5}
  \]
  In particular \(\mathrm t(P)\) is continuous in the two sets of word answers.

If, in addition, all rational group-ring matrices over \(H\) have rank in \(b^{-1}\mathbb Z\) for a specified positive integer \(b\), the patterns can give \(P\) exactly.
For a fixed additional format \(Y\) as above, one can test solvability of \(Bz=Y\) over \(U_H\) by finitely many word and membership tests and supply a rational regular solution on each affirmative pattern.
There is a uniform rational \(\rho>0\) such that
\[
       \boxed{\quad d_{Bz-Y}(\rho)<\rho \quad\text{for some }z\in U_H^s
               \quad\Longrightarrow\quad Y\in B R_H^s.\quad}           \tag{6}
\]

All these uniform constants and finite tests are computable given a computable rational-valued \(F\) and the other indicated data.
This produces the questions and corresponding expressions without having to decide the word or membership problems.

## Argument

### Recovering a subgroup column

Put \(J=B(I+B^*B)^{-1/2}=(I+BB^*)^{-1/2}B\), a contraction by polar decomposition.
For any projection \(e\in M_s(M_H)\) we have
\[
           \|Je\|_2^2=\mathrm t(eQ),\qquad
           Je=0\iff Be=0\iff e\le P.
\]
Indeed \(Q=E_H(J^*J)\), and a positive operator of trace zero vanishes.
The range projection of a matrix \(z\) over \(U_H\) is \(zz^\dagger\), so this gives (2) also for several columns.

For \(\zeta=(I-P)z\) put \(e=\mathbf1_{(t,\infty)}(|\zeta^*|)\le I-P\).
Then
\[
       Je=Jz\zeta^\dagger e,\qquad \|\zeta^\dagger e\|\le1/t,\qquad
       \mathrm t(eQ)\ge\gamma\big(\mathrm t(e)-\delta\big).
\]
For the last inequality bound \(Q\) below by \(\gamma\) on the spectral subspace above \(\gamma\), losing trace less than \(\delta\) in \(I-P\).
Since \(Je\) is a contraction, its squared Hilbert norm is at most
\[
             d_{Je}(a/t)+s(a/t)^2\le d_{Bz}(a)+s(a/t)^2 .
\]
Indeed one can remove a piece of \(Bz\) of rank \(d_{Bz}(a)\) and have norm at most \(a\) on the remainder.
Multiplication by the two bounded factors of norms at most \(1,1/t\) gives the count by restriction to the kernel of the removed piece after multiplication.
This proves (3), since \(\mathrm t(e)=d_\zeta(t)\).

If \(Bz_j\) converges in measure, (3) on differences makes \((I-P)z_j\) Cauchy in measure.
For given \(t\) take \(\delta\) small, then \(a\) small for that \(\gamma\), then both indices large.
The topology here is given by the counts at positive thresholds, equivalently by norm bounds on projections of small trace loss, by spectral truncation and the same restriction argument.
By [FK86, Sections 1.2 and 1.4–1.5](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) in finite matrix algebras and their corners the limit exists over \(U_H\).
Inclusion preserves the counts by right coset decomposition, and multiplication by \(B\) is continuous in measure.
This proves the assertion about the image.

### Simultaneous equations

At the fixed pair start with \(BP=0\).
Reduce one row at a time by [C2333](Yin_C_A2333_v1.md#removing-intersections-with-the-right-subgroup), using the rows of \(P\) as right coefficients.
We explain why this produces one finite system valid for all solutions, and how to keep sufficient equations when the pair varies.

Use formal right columns \(z\), with each current term written as a left fraction times \(D_i z\) for a row \(D_i\) over \(R_H\).
Initially \(D_i\) is a rational multiple of a coordinate.
At the fixed pair the right coefficients for the reduction are the row vectors \(D_iP\).
Split to free abelian groups of directions by taking powers and expanding geometric sums.
To absorb an intersection, use \(b=x h x^{-1}\ne1\) in the current group of directions with \(h\in H\).
There \(b\) has infinite order.
Replace \(xD_i z\) by
\[
                  (1-b)x(1-h)^\dagger D_i z .
\]
Expand \(1-b\) by telescoping in the directions, cancel one inverse difference in each term and continue.
On each branch the absorbed \(h\)'s commute by [C2333](Yin_C_A2333_v1.md#removing-intersections-with-the-right-subgroup).
This leaves transverse terms, whose groups of directions have trivial intersection with the corresponding \(xHx^{-1}\).

At the highest remaining positive rank split and collect as in [C2332](Yin_C_A2332_v1.md#setting-up-the-induction), translating right coefficients on the left by elements of \(H\).
For a collected group of directions \(L\) with common endpoint \(x\), the vector
\[
                     \sum_i f_i\otimes D_iP
\]
lies in \(\mathcal L_{<}(L)\otimes V\), where \(V\) is the complex span of these rows and the first factor consists of sums from lower ranks as in [C2332 (3)](Yin_C_A2332_v1.md#statement).
Indeed that result applies separately to every column in the equality for the full row of \(BP\).
The coordinate maps on \(V\) jointly embed it in \(U_H^{1\times s}\), also after tensoring by the quotient by \(\mathcal L_{<}(L)\).
Apply [C2333 (1)](Yin_C_A2333_v1.md#lattice-directions) to that one vector.
Each replacement term uses an integer multiple of an existing row and powers of directions from its corresponding term.
This reduces the rank with no increase of the number of factors.
Transversality persists by the same collection argument in C2333.
One can always keep separate copies for sums of rows.

For each replacement clear the denominators on the abelian side and compare all Laurent coefficients with the old vector in the chosen lattice basis.
For every resulting row identity \(DP=0\) record the equation \(Dz=0\).
Finish at rank zero by collecting over the cosets \(xH\) and recording the analogous rows, which vanish on \(P\) by [C2332](Yin_C_A2332_v1.md#statement).
At the fixed pair all these rows together give a matrix \(D\) with \(DP=0\).
Conversely, their vanishing on \(z\) suffices for the reduction followed by the final cancellations, so \(\ker D=P\) as projections over \(M_H\).
Each entry of \(D\) is a sum of rational multiples of translates of products of the absorbed commuting inverse differences at this pair.
Conjugate by the translates to obtain (1) with the asserted column lengths.
In particular \(P=I-D^\dagger D\) is over \(R_H\).

For solvability use the projection \(P^+\) obtained in the same way for \([B,-Y]\).
Let \(L\) be the last coordinate row.
Solvability is equivalent to \(LP^+\) having rank one, since this is precisely when \(LP^+(LP^+)^\dagger=1\).
In this case the first \(s\) rows of \(P^+(LP^+)^\dagger\) give the asserted solution.

### Certificates for inclusion

The construction yields finite sufficient conditions on a varying pair.
Use words in the original labels also for every element of \(H\) used in the reduction.
Indeed all groups, their intersections and the returned elements \(h\) used above can be taken in the subgroup generated by the labels, as can all changes of representatives.
For each such word in \(H\) require membership.
Keep the finite group word equalities used in the reduction.

In a new pair each inverse on the left of the endpoint is on a nonzero power of a promised direction, as witnessed by the equalities.
The cleared Laurent identities can still be evaluated because all required commutations and monomial identifications in each basis have been kept.
This is the [substitution argument of C2333](Yin_C_A2333_v1.md#transferring-the-relation) with the recorded row equations.
It works even if the new lattice labels satisfy further relations.
For each absorption add the row equation
\[
           \big[1-(1-h)(1-h)^\dagger\big]D_i z=0.                    \tag{7}
\]
It is void at the original pair.
It guarantees exactly the substitution used at that step even when \(h\) acquires finite order.
Thus the combined rows \(\widetilde D\) in rational regular expressions give
\[
         P_0=I-\widetilde D^\dagger\widetilde D\le P
          \quad\text{throughout the pattern},\qquad
         P_0=P\quad\text{at its original pair}.                       \tag{8}
\]

Such certificates can be enumerated.
Guess finite sequences of rewrites, keeping their required word equalities and memberships.
Use geometric expansions, changes of endpoints by monomials and subgroup words, telescoping with (7), replacements in commuting labels, and final collection into zero.
A replacement need only specify the old and new lists at a common endpoint, the commuting coordinates with monomial descriptions, and witnesses that all denominator directions are nonzero powers of promised directions.
Form the row equations directly by formal Laurent multiplication after clearing the denominators.
Right coefficients throughout are formal rational regular rows on the recorded subgroup words.
For final collection record the summed row in each chosen coset after the indicated translations.
There is no need to test transversality, finite index, distinctness of the final cosets or any word problem.
Sufficiency follows by evaluating the rewrites on a column satisfying the equations, and existence at each pair follows by the reduction just proved.

### Two continuous tests

Write a marked pair on the given labels as a normal subgroup of the free group and a subgroup containing it.
The two sets of membership bits give the word tests for \(G\) and for \(H\) respectively.
Indeed we may restrict \(G\) to the subgroup generated by the labels and \(H\) to its intersection with that subgroup.
The conditional expectation of an operator in the smaller group algebra is unchanged by this restriction, by Fourier projection.
This also gives the same \(P\) under inclusion, even when the unknowns range over the full \(U_H\).
Both (4) and the rank lattice assumption pass to subgroups.

The pair conditions and promises on (1) are closed in the compact bit space.
For (4), use [C466 (2)](Yin_C_A0466_v1.md#a-rational-logarithm-approximation) on \(A^*A\), dividing the trace of the polynomials by two.
These continuous rational word tests decrease to \(\mathcal P_H(A)\).
Use each formal list of words for coefficients conditional on membership in \(H\), with its uncollected absolute coefficient sum and with \(l\) at least one.
Monotonicity and the availability of the collected list at each pair give exactly (4).
All these closed conditions are effective when \(F\) is computable as stated, by enumeration of finite patterns witnessing a violation.

First, the rank of each fixed rational regular expression over the indicated subgroup words is continuous under (4) on the clopen membership condition.
For an integral matrix with fixed bounds the positive logarithm is bounded in integral by a constant from its norm and size, and the negative logarithm off zero by this constant plus \(F(k,l)\) after square padding.
The small positive singular mass is therefore at most \(C/\log(1/t)\) up to \(0<t<1\).
As in [C2404](Yin_C_A2404_v1.md#what-can-be-tested-on-a-subgroup), approximate the rank by the trace of
\(1-(1-A^*A/M)^n\) for \(M\ge1\) bounding the squared norm.
The error above \(t\) is at most \(k(1-t^2/M)^n\), giving uniform effective approximations in the computable case.
Clear fixed scalar denominators and use [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns) to express regular ranks as differences of ordinary rational matrix ranks.
Thus the lattice restriction when imposed is also closed with effective tests, and carries over to every such expression.

Second, every moment of \(Q\) is continuous and effectively approximable, even without (4).
Approximate each inverse difference in (1) by the [bounded circle replacements in C2399](Yin_C_A2399_v1.md#compactness-and-effectiveness).
For example use \((1-u)^*/\max(|1-u|^2,t^2)\) for rational \(t>0\).
The rank loss is bounded by the Haar mass of \(|1-u|\le t\), at most \(t\) for \(t\le1\) by the chord bound.
Rank errors add for sums and products, giving a bounded matrix \(B'\) with arbitrarily small prescribed rank error \(r\).
The difference of \((I+B^*B)^{-1}\) and \((I+B'^*B')^{-1}\) has rank at most \(2r\) by the inverse difference identity in the affiliated algebra and norm at most two.
Thus the Hilbert norm error is at most \(2\sqrt{2r}\).
Conditional expectation contracts this norm and preserves positive contractions.
Telescoping and trace Cauchy–Schwarz bound the error of the \(n\)-th trace moment by \(2n\sqrt{2sr}\).

For the bounded replacements approximate all continuous functions on the known norm intervals by rational polynomials as in [C2404](Yin_C_A2404_v1.md#uniform-lower-tests-for-the-spectral-mass).
This applies also to \(1/(1+v)\) on the positive spectral interval.
One can use Bernstein polynomials with the known Lipschitz bounds, taking the outer approximation first and using telescoping for errors in its argument.
On finite word polynomials \(E_H\) simply drops words outside \(H\), and its contraction in operator norm controls this step.
The remaining moments use just ordinary finite word tests.
This proves the second assertion.

### Compactness and the gap for inhomogeneous equations

On a pattern with (8) use the additional strict test for some integer \(n\ge1\)
\[
                     \mathrm t((I-Q)^n)-\mathrm t(P_0)<\delta/2.       \tag{9}
\]
It holds at the original pair for large \(n\) by bounded convergence.
By the two continuity assertions it holds on a neighborhood.
Take a finite subcover by finite word and membership patterns.
This gives (5) and continuity of \(\mathrm t(P)\), since on each such neighborhood it differs by less than \(\delta\) from a continuous function.
Choose rational \(0<\gamma<1\) small enough that \((1-\gamma)^n>1/2\) for the finitely many exponents.
Then (9) gives the desired bound on the positive spectral mass up to \(\gamma\), since the zero atom contributes \(\mathrm t(P)\ge\mathrm t(P_0)\).

In the effective case enumerate finite bit patterns verifying the certificates and the strict test with errors included.
Together with the enumerated exclusions for inadmissible pairs, they cover the whole bit space.
Finite coverage can be checked on the finitely many bits in a proposed subcover.
This finds the required data.

With the rank lattice take \(\delta<1/b\).
Both \(P\) and \(P_0\) have traces in that lattice by (2), its rational construction and C837.
Equality follows from (5) and faithfulness.
Do this also for \(P^+\) and determine \(\operatorname{rk}LP^+\) by the first continuity test to within \(1/(3b)\).
This gives the exact answer by the lattice and the expression for a solution above.
The approximations use finitely many bits and can be taken uniformly on each of the finitely many patterns.

Finally if no solution exists, \(f=1-(LP^+)(LP^+)^\dagger\) is a projection of trace at least \(1/b\).
For \(w=(z,1)^{\mathsf T}\), written as a block column, we have
\(fL(I-P^+)w=f\), so \(d_{(I-P^+)w}(1/2)\ge1/b\).
Use (3) for \([B,-Y]\) with \(\delta=1/(2b)\) and its uniform \(\gamma\).
Choosing rational \(\rho>0\) with
\[
                        \rho+4(s+1)\rho^2<\gamma/(2b)
\]
proves (6).

## Current assessment

[Selected decision](#decision-reviewed-module-recovery)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T18:30 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact subgroup systems, stability in measure, uniform recovery and solvability tests. |
| argument | [Argument](#argument) | Simultaneous reduction on the kernel projection, conditional expectation and strict compact tests. |
| dependency | [FK86](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) | Completeness and continuous multiplication for the measure topology in finite matrix algebras. |
| dependency | [C2332](Yin_C_A2332_v1.md#decision-reviewed-abelian-separation) | Separation at the highest rank and collection at rank zero. |
| dependency | [C2333](Yin_C_A2333_v1.md#decision-reviewed-retained-directions) | Integral rank reduction with retained directions and absorption of subgroup differences. |
| dependency | [C466](Yin_C_A0466_v1.md#decision-reviewed-finite-tests) | The decreasing logarithm approximants with zero omitted. |
| dependency | [C837](Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Rank differences for regular expressions. |
| dependency | [C2399](Yin_C_A2399_v1.md#decision-reviewed-relative-tails) | Circle replacements of inverse differences. |
| dependency | [C2404](Yin_C_A2404_v1.md#decision-reviewed-varying-subgroups) | Rank and continuous functional calculus approximations by finite word tests. |

### Decision reviewed-module-recovery

| Field | Value |
| --- | --- |
| date | 2026-12-29T18:33 |
| status | proved |
| reason | The equations obtained on the kernel projection characterize every subgroup solution. The extra rows keep each absorption valid when the subgroup changes. R2380 confirms the reduction, the quantitative stability estimate and both compactness assertions at the cited interfaces. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact subgroup systems, stability in measure, uniform recovery and solvability tests. |
| argument | [Argument](#argument) | Simultaneous reduction on the kernel projection, conditional expectation and strict compact tests. |
| dependency | [FK86](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) | Completeness and continuous multiplication for the measure topology in finite matrix algebras. |
| dependency | [C2332](Yin_C_A2332_v1.md#decision-reviewed-abelian-separation) | Separation at the highest rank and collection at rank zero. |
| dependency | [C2333](Yin_C_A2333_v1.md#decision-reviewed-retained-directions) | Integral rank reduction with retained directions and absorption of subgroup differences. |
| dependency | [C466](Yin_C_A0466_v1.md#decision-reviewed-finite-tests) | The decreasing logarithm approximants with zero omitted. |
| dependency | [C837](Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Rank differences for regular expressions. |
| dependency | [C2399](Yin_C_A2399_v1.md#decision-reviewed-relative-tails) | Circle replacements of inverse differences. |
| dependency | [C2404](Yin_C_A2404_v1.md#decision-reviewed-varying-subgroups) | Rank and continuous functional calculus approximations by finite word tests. |
| review | [R2380](../audits/reviews/Yin_R_A2380_v1.md#finding) | Independent inspection of the whole statement and argument, including the dependency interfaces. |

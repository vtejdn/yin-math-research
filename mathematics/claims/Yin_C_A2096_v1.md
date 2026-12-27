---
author: Yin
---

# Realizing locally increasing analytic functions of ranks by finite matrices

Suppose a rank is given by a rational matrix, without supplying a rational projection of that trace.
Only the positive support of a bounded scalar will be used to represent each input rank.
A single interval of random length can then charge the product of arbitrarily many such supports.
A second interval calculation subtracts exactly the same product from a fixed affine function of their traces.
It uses only four columns per site, independently of the length.

I obtained the result for Yin on 27 December 2026 UTC for [A0003 v3](../tasks/Yin_T_A0003_v3.md#contract) along [S13](../strategies/Yin_S_A0013.md#next-discriminating-step-and-decision-conditions).
It extends the polynomial construction of [C2011](Yin_C_A2011_v1.md#making-the-linear-terms-dominate) and uses the idea of reading words along intervals in [C2024](Yin_C_A2024_v1.md#using-an-independent-word-at-each-length).
The constant groups can be fixed before the input ranks are specified.
This order will matter when testing whether the negative of a rank is missing.

## Statement

For a countable group \(G\) use the left regular representation, group trace summed on matrix diagonals, affiliated algebra \(U_G\) and actual division closure \(D_G\) of \(\mathbb CG\) therein.
Write \([r]=r+\mathbb Z\), and \(\mathcal S_G\) for the additive monoid of residues of ranks of finite matrices over \(\mathbb CG\).
A matrix is called rational if it has entries in the indicated division closure.

Let \(\mathscr F\) be any countable family of real analytic functions, each on an open set in some finite real coordinate space.
There are a countable set \(L\subseteq[0,1]\) and a countable list of finitely generated torsion-free **solvable** groups, depending only on \(\mathscr F\), with the following property.

Use any list \(\mathscr G\) of countable groups containing these solvable groups and a group \(T\) for which \(D_T\) contains projections of all traces in \(L\).
Require the list to be closed up to isomorphism under finite direct products, free product with \(\mathbb Z\), and restricted wreath product by \(\mathbb Z\).
Put \(\mathcal S=\bigcup_{G\in\mathscr G}\mathcal S_G\).
Then for any \(f\in\mathscr F\) in \(s\) variables and any \(r\) in its domain,
\[
 \boxed{
       [r_i]\in\mathcal S,\quad
       \partial_i f(r)>0\quad(1\le i\le s)
                    \quad\Longrightarrow\quad [f(r)]\in\mathcal S .}    \tag{1}
\]
Variables on which the function is locally independent may be ignored.
Only finitely many groups and operations are needed for each realization.
This includes locally constant functions on a small box by the choice of \(L\).
If complex strong Atiyah for torsion-free groups fails anywhere, [C248 v2, part 2](Yin_C_A0248_v2.md#statement) supplies such a finitely generated torsion-free \(T\).
The three operations preserve torsion-freeness and finite generation.
No effectivity of the choice of \(T\) or the word problems on the list is asserted.

## Argument

By actual subgroup inclusion and block sums the set \(\mathcal S\) is a monoid.
By [C1985](Yin_C_A1985_v1.md#linear-operations-and-rank-arithmetic), Schur realization changes rank by an integer, so we may use rational matrices.
Every available residue is represented in \([0,1)\) by a positive contractive rational scalar on a group in the list.
Indeed use the free cyclic extension as in [C2011](Yin_C_A2011_v1.md#a-finite-construction), then replace the resulting scalar \(x\) by \(1-(1+x^*x)^{-1}\), which has the same kernel.
We include all rational numbers of \([0,1]\) in \(L\).
Thus finitely many prescribed rational probabilities summing to one can be realized by a partition into rational projections on a finite direct power of \(T\).
Use independent factors and choose each next part on the remaining event by a projection whose trace is the desired mass divided by the remaining mass, stopping when the remainder is zero.
An independent projection of trace \(t\) also multiplies any **actual** matrix rank by \(t\) on tensoring, by the product trace.

### Recording any set of words with a solvable group

Fix \(s\ge1\) and an alphabet \(\{0,\ldots,s\}\).
For any set \(\Lambda\) of finite words, including a possible empty word, we need elements \(g_0,\ldots,g_s,y,z,d\) such that \(d\) is central of infinite order and
\[
 [g_w y g_w^{-1},z]=d^{\mathbf1_\Lambda(w)},\qquad
       g_w=g_{i_l}\cdots g_{i_1}\quad(w=i_1\cdots i_l),             \tag{2}
\]
where the commutator is \(aba^{-1}b^{-1}\).
Here is a version of [C2090 (2)](Yin_C_A2090_v1.md#a-family-of-solvable-factors) with two arrays.

In \(B=\mathbb Z\wr\mathbb Z\) use \(g_i\) written as the product of the \(i\)-th lamp power at the origin with the shift on the right.
The positive words are distinct by the final shift and the successive array entries, including the zero letters.
Take two integer arrays \(v,w'\) of finite support on \(B\) and an integer central coordinate.
Multiply by adding all three coordinates and, for left array \(v\) of the first factor and right array \(w''\) of the second, adding also the central term
\[
                \sum_{a,b\in B} v_a w''_b\,
                       \mathbf1_{\{g_w:w\in\Lambda\}}(b^{-1}a).
\]
Bilinearity gives associativity and the inverse by negating the arrays and correcting the central coordinate.
The resulting torsion-free group has nilpotency class at most two and admits simultaneous left translation of the arrays by \(B\) as automorphisms.
Take its semidirect product by \(B\).
Use \(d\) for the unit central coordinate and \(y,z\) for the two origin entries.
The commutator is (2) by subtraction of the reversed central term, which vanishes.
The group is torsion-free and solvable by the extension, and finitely generated by generators of \(B\), these two origin entries and \(d\).

### An interval with two possible rank contributions

Take positive contractive rational scalars \(Y_i\) of ranks \(u_i\in[0,1]\), \(1\le i\le s\), on independent listed groups.
Use one lamp consisting of their direct product with a separate product of copies of \(T\) giving the following mutually exclusive choices.
A closed edge has probability \(\gamma=1/4\), the letter zero has probability \(\rho=1/2\), and each of the other \(s\) letters has probability \(p=1/(4s)\).
Write \(c_*,c_0,\ldots,c_s\) for the corresponding projections.
Use the restricted wreath product of this lamp by the integers with shift \(t\), and put the group of (2) on an independent direct factor.
At the origin define
\[
       Y=c_*+c_0+\sum_{i=1}^s c_i Y_i,\qquad
       V=\sum_{i=0}^s c_i g_i,\qquad S=tV,\qquad
       E=c_*,\qquad B_0=t c_*t^{-1}.
\]
The commutative observations of the chosen lamp variables at the sites have the independent joint spectral representation, with \(t\) moving each site to its successor.
The group of (2) acts by its regular representation at every site.
Indeed the separate lamps have product trace, and a word with nonzero total shift has trace zero even after multiplying by lamp coefficients and the independent group coefficients.
This gives equality with the expected summed diagonal trace at the origin on all star moments and hence on kernel projections of bounded matrices, by the spectral calculus, as in [C2024](Yin_C_A2024_v1.md#a-variable-probability-of-closing-an-interval).

A letter is an open edge to the next site.
Almost surely the intervals between closed edges are finite.
Their starts and ends are indicated by \(B_0,E\), respectively.
Conditionally on an interval whose successive letters give a word \(w\), put \(n_i(w)\) for its counts and use
\[
     \mu(w)=\gamma^2\rho^{n_0(w)}p^{\sum_{i=1}^s n_i(w)},\qquad
                    u(w)=\prod_{i=1}^s u_i^{n_i(w)} .
\]
An empty product is one, also when a zero base has exponent zero.
The probability of that interval at a prescribed start is \(\mu(w)\).
All its \(Y\)-values are nonzero with conditional probability \(u(w)\), since the terminal site has value one.
For any bounded finite block system on these intervals, stationarity sums the possible positions of the origin into the full expected block rank times the probability of the interval at a prescribed start.
This follows by translating each origin position back to the same start and summing the nonnegative root diagonals of the range projection, as in [C2090 (5)–(6)](Yin_C_A2090_v1.md#a-strictly-increasing-rank).

First we realize a rational matrix whose **actual rank** is
\[
                            \sum_{w\in\Lambda}\mu(w) u(w).            \tag{3}
\]
Use the two elements
\[
         U=E(1-S)^{-1}B_0,\qquad U_Y=E(1-SY)^{-1}B_0 .
\]
Both inverses exist in the affiliated algebra.
On each finite interval the shifts are nilpotent, so the two differences from the identity are injective in the sampled picture.
Their zero kernel traces transfer by spectral calculus, giving invertibility in the finite affiliated algebra.
The same representation computes the inverses by finite triangular inversion, for example by applying the faithful trace representation of the generated von Neumann algebra to the polar decompositions and the spectral truncations of the reciprocals.
Equivalently the identical trace on the bounded star algebra identifies its trace Hilbert space completions, intertwining left multiplication and hence the generated von Neumann algebras.
The outputs \(U,U_Y\) are bounded since they carry the start to the end by \(g_w\) and by \(g_w\) times the product of weights, respectively, and vanish on the other inputs.
The rational scalar
\[
                 \big((U y U^*)z-z(U y U^*)\big)U_Y
\]
thus has interval rank one just when \(w\in\Lambda\) and the weights are all nonzero.
Indeed the nonzero commutator difference is a product of \(d-1\) with group elements and is injective by the infinite order of \(d\).
This gives (3).

For the second construction take the group of (2) for the **complement** of \(\Lambda\).
We realize the actual rank
\[
                 3+\gamma+\rho+p\sum_{i=1}^s u_i
                         -\sum_{w\in\Lambda}\mu(w)u(w).              \tag{4}
\]
First apply the diagonal \(\operatorname{diag}(Y,1,1,1)\) to the four inputs.
Call the resulting columns \(A_1,B_1,A_2,B_2\).
On each of these columns \(v\) the next matrix has output \((1-B_0)(1-S)v\).
Include also the four outputs
\[
        B_0(B_1-y A_1),\quad B_0(B_2-y A_2),\quad
                      E(A_2-z A_1),\quad E(B_2-z B_1).
\]
These are fixed rational matrix operations.
On each interval, vanishing of the propagation outputs requires each entry to be the preceding one translated by the corresponding letter.
Transport to the terminal site changes \(y\) into \(g_w y g_w^{-1}\).
As in C2090 the terminal \(A_1\) determines the other three values there, with the single consistency condition
\[
            \big((g_w y g_w^{-1})z-z(g_w y g_w^{-1})\big)A_1=0 .
\]
This leaves one free column precisely for \(w\in\Lambda\), by the complement choice.
All the intermediate \(A_1\) values are unitary translates of the terminal value.
If any \(Y\) on this interval is zero, the propagated entry must vanish there, leaving no kernel inside the image of the initial diagonal.
If all are nonzero the diagonal is onto there.
Thus the dimension lost from the initial image on the interval is exactly one for a word in \(\Lambda\) with all \(Y\)-values nonzero, and zero otherwise, including the length-zero check by the same two endpoint equations.
The initial rank per site is \(3+\gamma+\rho+p\sum_i u_i\) by independence.
Subtracting the loss gives (4).
No common lower bound on the positive \(Y\)-values was used.

### The higher coefficients

For a multi-index \(\alpha\in\mathbb N_0^s\) write \(|\alpha|=\sum_i\alpha_i\).
Consider an arbitrary real sequence \(h_\alpha\) for \(|\alpha|\ge2\) satisfying
\[
                          |h_\alpha|\le 2\gamma^2 p^{|\alpha|}.        \tag{5}
\]
For each \(\alpha\) take the word of sorted positive letters with these counts and append \(j\ge0\) zero letters.
These words are distinct over all \(\alpha,j\), and their weights are \(\gamma^2 p^{|\alpha|}2^{-j}\).
Every number in \([0,2]\) is a sum of a subset of the \(2^{-j}\), including the full sum for two.
Use one such binary choice to assign a subset of these words to \(\Lambda_+\) if \(h_\alpha>0\), to \(\Lambda_-\) if negative, and no words if zero, with total weight \(|h_\alpha|\).
On using (3) for \(\Lambda_+\) and (4) for \(\Lambda_-\), the block sum over the direct product has rank
\[
                 3+\gamma+\rho+p\sum_i u_i
                       +\sum_{|\alpha|\ge2}h_\alpha u^\alpha.         \tag{6}
\]
The series is absolutely convergent since \(p<1\) and there are only \(s\) variables.
This uses just two groups of the form (2) for the entire sequence.

### Choosing the constants before the ranks

Restrict each function first to any open box of rational endpoints contained in its domain.
For the assertion about ignored variables include all restrictions obtained by fixing a subset of the coordinates at rational points of a box.
If the function is locally independent of that subset, choose a box inside the neighborhood of independence and apply the result to such a restriction.
For constant functions include their fractional parts in \(L\).
All these choices are countable.

For each resulting \(s\)-variable function \(f\), \(s\ge1\), use all integers \(N,L_0\ge1\) with \(\lambda=L_0/N^2\le1\) and all \(b\in\mathbb Z^s\) with \(b/N\) in its box.
Write \(c_\alpha(x)\) for the Taylor coefficients of \(f\) at \(x\), including the factorial denominators.
Add the following numbers to \(L\), the last ones only when they belong to \([0,1]\),
\[
          \lambda,\qquad
          \{f(b/N)-\lambda(3+\gamma+\rho)\},\qquad
                 \frac{\partial_i f(b/N)}{N}-\lambda p\quad(1\le i\le s).
                                                                         \tag{7}
\]
Braces denote fractional part.
Whenever
\[
                  h_\alpha=\frac{c_\alpha(b/N)}{\lambda N^{|\alpha|}}
                              \quad(|\alpha|\ge2)
\]
satisfies (5), include the two solvable groups used in (6).
This completes the countable choices without any specified ranks.

To apply them at \(r\), take a box around \(r\) on which the partial derivatives are bounded below by a common positive number.
For \(x\) near \(r\) there are constants \(C,R>0\) with
\[
                          |c_\alpha(x)|\le C R^{-|\alpha|}.
\]
Indeed use the absolutely convergent power series at \(r\) on a smaller closed polydisk of radius \(2R\).
Translate its center by at most \(R\) in each coordinate.
The binomial expansion bounds the sum of absolute coefficients weighted by \(R^{|\alpha|}\) by the original sum at \(2R\), and gives the Taylor expansion throughout the translated open polydisk.

Choose \(L_0\) so large that \(C/(L_0(Rp)^2)\le2\gamma^2\), and let \(N\) be sufficiently large with \(b_i=\lfloor Nr_i\rfloor\).
For \(NRp\ge1\) we have
\[
           |h_\alpha|/p^{|\alpha|}
                  \le\frac{C}{L_0(Rp)^2}(NRp)^{2-|\alpha|},
\]
so (5) holds.
The last numbers of (7) are positive and less than one for all sufficiently large \(N\), by the derivative bounds.
Now take \(u_i=Nr_i-b_i\), available as actual ranks of rational scalars since \([u_i]=N[r_i]\).
Multiply the **actual rank** (6) by \(\lambda\) using an independent projection.
Add the constant projection rank in (7) and the ranks \(u_i\) each multiplied by the corresponding last number in (7), again by independent projections.
By the converging Taylor series at \(b/N\), the resulting value agrees with \(f(r)\) modulo the integers.
Only at this last step do we replace the rational matrix by a group-ring matrix via Schur realization.
This proves (1).

## Current assessment

[Selected decision](#decision-reviewed-analytic-ranks)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T15:07 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Realization (1) with countably many groups and traces fixed before the input ranks, including local independence, the operations used, and the conditional supply of projections. |
| argument | [Argument](#argument) | Independent scalar ranks, solvable word detector (2), actual interval ranks (3) and (4), signs and padding in (5)–(6), preselection (7), Taylor estimates and final multiplication by independent projections. |
| dependency | [C248 v2](Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) | Simultaneous projection traces in the division closure of a finitely generated torsion-free group under failure of complex strong Atiyah. |
| dependency | [C1985](Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Schur realization of rational ranks and free product rank comparison. |
| dependency | [C2011](Yin_C_A2011_v1.md#decision-reviewed-opposite-derivatives) | Scalar realization of the fractional representative in a free cyclic extension and the scaling idea. |
| dependency | [C2090](Yin_C_A2090_v1.md#decision-reviewed-universal-deletion) | Bilinear central group construction, transport and interval trace as modified here. |
| dependency | [C2024](Yin_C_A2024_v1.md#decision-reviewed-many-changes) | Independent lamp observations and interval inversion argument adapted here to weighted letters. |

### Decision reviewed-analytic-ranks

| Field | Value |
| --- | --- |
| date | 2026-12-27T15:13 |
| status | proved |
| reason | I accept (1) after R2064. The two interval ranks have the required signs before applying the outer projection. Choosing all the auxiliary groups and constant traces before the rank tuple is essential. The theorem concerns the union over the indicated list. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Realization (1) with countably many groups and traces fixed before the input ranks, including local independence, the operations used, and the conditional supply of projections. |
| argument | [Argument](#argument) | Independent scalar ranks, solvable word detector (2), actual interval ranks (3) and (4), signs and padding in (5)–(6), preselection (7), Taylor estimates and final multiplication by independent projections. |
| dependency | [C248 v2](Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) | Simultaneous projection traces in the division closure of a finitely generated torsion-free group under failure of complex strong Atiyah. |
| dependency | [C1985](Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Schur realization of rational ranks and free product rank comparison. |
| dependency | [C2011](Yin_C_A2011_v1.md#decision-reviewed-opposite-derivatives) | Scalar realization of the fractional representative in a free cyclic extension and the scaling idea. |
| dependency | [C2090](Yin_C_A2090_v1.md#decision-reviewed-universal-deletion) | Bilinear central group construction, transport and interval trace as modified here. |
| dependency | [C2024](Yin_C_A2024_v1.md#decision-reviewed-many-changes) | Independent lamp observations and interval inversion argument adapted here to weighted letters. |
| review | [R2064](../audits/reviews/Yin_R_A2064_v1.md#finding) | Independent review of the entire statement and proof, including both signs, the countable choices, the actual ranks before scaling and the five direct dependencies. |

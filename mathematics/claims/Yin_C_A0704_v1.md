---
author: Yin
---

# Modular rank comparisons on coset spaces from the determinant bound

On 15 December 2026 UTC I investigated [the converse in A0008](../tasks/Yin_T_A0008_v2.md#original-question) and the [finite subgroup problem of S40](../strategies/Yin_S_A0040.md#the-remaining-test-on-finite-subgroups).
A group for which all powers have stably finite group algebras can be extended by permutation modules on **all** its coset spaces without changing that condition, by [C701](Yin_C_A0701_v1.md#decision-reviewed-finite-sets-of-sites).
If the extension has the integral determinant bound, the [compatible ranks of C663](Yin_C_A0663_v1.md#statement) have a further property on the original group.
A Vandermonde change of coordinates compares their values on a group matrix and on the matrix of its action between finite sets of cosets, retaining coefficients in the stabilizer.
The same calculation improves the estimate with one finite cyclic lamp in [C587 (4)](Yin_C_A0587_v1.md#quantitative-comparison-and-consequences).

## Statement

For any group \(G\) write \(D(G)\) for the integral determinant bound of [A0008](../tasks/Yin_T_A0008_v2.md#original-question), with left convolution, regular trace summed on matrix diagonals and zero omitted in the singular logarithmic integral.
Let \(\Lambda_{p,a}=\mathbb Z/p^a\mathbb Z\) for each prime \(p\) and \(a\ge1\).
Use the Sylvester rank axioms and the family of ranks of C663.
In particular the same ranks work on all matrix sizes at each precision, respect the adjoint, satisfy [C663 (1)–(2)](Yin_C_A0663_v1.md#statement) and give the rank limit for completed rational evaluations there.

Take \(L\le H\le G\) and \(A=\sum_{g\in T} A_g g\) over \(\Lambda_{p,a} H\), of size \(m\) by \(n\), with finite support \(T\).
For a finite nonempty \(F\subset H/L\) and finite \(E\subset H/L\) containing \(T F\), choose representatives \(h_x\in x\) and form the \(m|E|\) by \(n|F|\) matrix over \(\Lambda_{p,a} L\) with blocks
\[
           A_{E,F}(y,x)=
              \sum_{\substack{g\in T\\g x=y}}
                             A_g h_y^{-1}g h_x
                    \qquad(y\in E,\ x\in F).
\]
Changing representatives just multiplies on the two sides by invertible matrices.
For one family \(r_{p,a}\) on \(G\) consider the comparisons
\[
     |F| r_{p,a}(A)\ \le\ r_{p,a}(A_{E,F})\
                             \le\ |E| r_{p,a}(A).                    \tag{1}
\]
On every subgroup use the restriction of the same rank.

### Hypotheses giving the comparisons

1. Form a \(G\)-set \(X\) as a disjoint union of any collection of orbits \(G/L\).
   If \(D(\mathbb Z^{(X)}\rtimes G)\) holds, with the restricted direct sum and the left action on sites, then there is one family as above satisfying (1) for every listed \(L\) and all \(H\) containing it, at all primes and precisions.
   In particular the list can include every subgroup of \(G\).
2. If \(D(\mathbb Z\wr G)\) holds, we may impose (1) for every **locally finite** \(L\).
   If \(D(C_b\wr G)\) for one finite cyclic group of order \(b>1\), we may impose the same comparisons simultaneously at every prime \(p\) for which \(b\) has a prime divisor different from \(p\).
   The wreath products here are restricted with the regular left action.
3. Suppose just \(D(G)\), and let \(\pi:G\to Q\) be any homomorphism to a sofic group.
   Then one family satisfies (1) whenever \(L\) contains \(\ker\pi\cap H\) and \(\pi(L)\) is locally finite.
   This includes taking \(\ker\pi\) equal to the intersection of kernels of all homomorphisms to sofic groups.
   We also give a [test inside the original group](#local-comparisons-inside-the-original-group) for an individual finite set of blocks.

### Consequences at a prime where the comparisons hold

For any of the indicated pairs, if \(F\) ranges over a net of finite nonempty sets in \(H/L\) with \(|gF\mathbin{\triangle} F|/|F|\to0\) for every \(g\in H\), then
\[
               r_{p,a}(A)=
                 \lim_F \frac{r_{p,a}(A_{T F\cup F,F})}{|F|}.       \tag{2}
\]
For finite index use \(F=H/L\) to obtain equality without a limit.
For \(L=1\), the rank in the numerator on the right is \(a^{-1}\log_p|\operatorname{im}A_{T F\cup F,F}|\) on the finite coefficient modules.
Thus (1) for all trivial \(L\) determines the values on every matrix supported on an amenable subgroup.
This includes the normalized regular values on every finite subgroup at every precision, even at primes dividing its order.
In particular at precision one this fixes the values on all the Sylow sums of [C661](Yin_C_A0661_v1.md#statement).

Let \(x\) be a scalar completed rational evaluation over \(G\) at \(p\), with analytic image \(\theta_p(x)\) as in [C663](Yin_C_A0663_v1.md#completed-rational-evaluations).
Suppose the reduction \(f\) modulo \(p\) has nonempty support \(T\) of size \(s\).
Under (1) for \(H=G,L=1\),
\[
                     \operatorname{rk}_G\theta_p(x)\ \ge\ 1/s .      \tag{3}
\]
Under \(D(G)\) alone, if some fiber of \(\pi:T\to Q\) is a singleton, the lower bound is \(1/|\pi(T)|\).
These estimates improve the denominator \(2s-1\) of C587 in its stated cases.
In (3) the constant is sharp, already with \(G\) cyclic of order \(s\).
Under (1) for \(H=G,L=1\) the ranks are faithful at all the indicated precisions, and \(G\) has \(\mathrm{EF}_p\).

If (1) holds for all pairs with \(L\triangleleft H,\ H/L\cong\mathbb Z\), then a square matrix with a leading coefficient of full rank in such a cyclic direction has full rank.
The precise assertion includes matrices after row and column multiplication by group elements, and works at each precision.
In particular for \(H\le G\) locally indicable, every nonzero scalar \(u\in\Lambda_{p,a}H\) has
\[
                   r_{p,a}(u)=1-\frac{\nu_p(u)}a,                   \tag{4}
\]
where \(\nu_p(u)\) is the smallest valuation of its nonzero coefficients.
We make no claim of a division ring realizing these ranks at positive characteristic.

By part 1 with all subgroups listed and [C701 (9)](Yin_C_A0701_v1.md#examples-and-products), if the proposed implication \(\mathrm{SF}_+^\infty\Rightarrow D\) holds throughout all groups, each group with that stable finiteness hypothesis must admit **one** family on the group satisfying all the comparisons, (2)–(4) and C663 (1)–(2).
The corresponding conditional assertion also holds entirely within torsion-free groups.
Even impossibility of (1) alone for Sylvester ranks at a single prime and precision would thus give a separation on the extension in part 1, provided the stable finiteness hypothesis holds on the base.

## Argument

### A change of basis using commuting group elements

Fix a group \(U\) containing \(G\) with \(D(U)\).
Choose the ranks of C663 on \(U\) and restrict them to \(G\).
The trace, spectral measures, regular rank and rational evaluations on subgroups are preserved by coset decomposition, so C663 applies on restriction with its full conclusions.
In this section fix \(p,a\) and abbreviate \(r_{p,a}=r\).
We use the elementary inequalities for Sylvester ranks in [C673](Yin_C_A0673_v1.md#elementary-matrix-comparisons), including
\[
             r(MN)\ge r(M)+r(N)-k
\]
for inner size \(k\).
In particular multiplication by a full rank square matrix does not change rank, also when the other factor is rectangular.

For the given \(E,F,T\) suppose we have commuting elements \(u_x\) of \(\Lambda_{p,a} U\) for \(x\in E\cup F\), with
\[
            g u_x g^{-1}=u_{gx}\qquad(g\in T,\ x\in F),
              \qquad r(u_y-u_x)\ge1-\delta\quad(x\ne y) .           \tag{5}
\]
It suffices that we can do this for arbitrarily small \(\delta>0\), for each finite comparison with the same rank.
For \(P=E\) or \(F\) write \(V_{d,P}\) for the \(d\) by \(|P|\) matrix with column \((u_x^i)_{0\le i<d}\) at \(x\).
The square \(V_{|P|,P}\) has rank at least
\[
                            |P|-|P|\binom{|P|}{2}\delta .            \tag{6}
\]
Indeed the determinant in the commuting subring is the product of the pairwise differences up to sign, by the Vandermonde identity.
For example it is divisible as a polynomial over the integers by all differences, and comparison of the increasing powers gives the coefficient one.
Its scalar rank is at least \(1-\binom{|P|}{2}\delta\) by the product bound.
Multiply by the adjugate on one side to obtain this determinant on the diagonal and use block additivity.

First use the matrix \(C\) having blocks \(\sum_{g\in T,\ gx=y}A_g g\), of the same rank as \(A_{E,F}\) by multiplication by the representative units.
By (5), using repeated block coordinates and the indicated scalar matrices on their site indices,
\[
   \operatorname{diag}(A,\ldots,A)(V_{d,F}\otimes I_n)
                               =(V_{d,E}\otimes I_m)C,              \tag{7}
\]
with \(d\) copies of \(A\).
Here each entry of the displayed \(V\)'s is repeated on a scalar diagonal, with no change of the coefficient group.
For \(d=|F|\) the left side has rank at least \(|F|r(A)-n|F|\binom{|F|}{2}\delta\), and the right side at most \(r(C)\).
For \(d=|E|\) the right side has rank at least \(r(C)-m|E|\binom{|E|}{2}\delta\), and the left side at most \(|E|r(A)\).
If \(E\) is empty then \(T\) is empty and (1) is automatic.
Letting \(\delta\) decrease gives (1).

In part 1 take \(U=\mathbb Z^{(X)}\rtimes G\) and take for \(u_x\) the generator at the corresponding site in the indicated orbit.
Use the inclusion \(H/L\subseteq G/L\).
Each ratio \(u_yu_x^{-1}\) for different sites has infinite order.
For an infinite-order element \(w\), the integral operator \(1-w\) has full regular rank and logarithm zero by the Haar circle integral as used in [C591 v2](Yin_C_A0591_v2.md#products-of-differences-in-separate-coordinates).
Hence \(r(1-w)=1\) by C663 (2), even at every precision.
This proves part 1.

### Local comparisons inside the original group

In particular (5) with \(U=G\) is a sufficient test under \(D(G)\) alone.
It suffices at all primes and precisions to find commuting group elements permuted as there, with orders of all ratios tending to infinity, counting infinite order as well.
Indeed for \(w\) of finite order \(l\) the rank of \(1-w\) over the complex group is \(1-1/l\), and its omitted-zero logarithmic determinant is \((\log l)/l\) by the product of the nonzero differences of one from the \(l\)-th roots of unity.
Consequently by C663 (2)
\[
                     1-r(1-w)\le\frac1l+\frac{\log l}{a l\log p}.
\]
This follows by summing just the first \(a\) deficiencies at \(p\).
No invariance of the rank under changing the chosen elements is needed.

### Regular actions and finite sets of cosets

For \(G\) infinite and \(L\) locally finite, fix the finite test in (5).
Take the finite subgroup \(L_0\le L\) generated by
\[
                     h_{gx}^{-1}g h_x\qquad(g\in T,\ x\in F).
\]
For any \(k\ge1\) choose \(t_1,\ldots,t_k\in G\) so that
\[
                   h_x L_0 t_j\qquad(x\in E\cup F,\ 1\le j\le k)
\]
are pairwise disjoint.
For each fixed \(j\) use distinct cosets of \(L\), and for each successive \(t_j\) avoid the finitely many right translates creating a collision with earlier choices.
For each input coset these sets are transported to those of the corresponding output as required by the tested \(g\)'s.
Let \(w_{x,j}\) be the lamp with value a fixed generator on \(h_x L_0 t_j\) and identity elsewhere.
For infinite cyclic lamps take \(u_x=w_{x,1}\).
This gives (5) with zero loss.

When \(G\) is finite we can use part 1 on all its subgroups directly.
Indeed for the finite disjoint union of the orbits there the group with infinite cyclic lamps is residually finite, by reducing every coordinate modulo a common large integer and keeping the action.
Thus it satisfies \(D\) by [the sofic theorem](../audits/literature/ES05/Yin_U001.md#es05-u001).

### Finite lamps with an order prime to the residue characteristic

Suppose now \(G\) is infinite and \(D(C_b\wr G)\) holds.
Take \(U=(C_b\wr G)\times\langle z\rangle\) with an extra infinite cyclic central element \(z\).
This group satisfies \(D\) by [C559](Yin_C_A0559_v1.md#polynomial-tests-for-the-two-assertions), since an infinite cyclic group is sofic by finite cyclic quotients.
Choose the C663 ranks on this single \(U\).
For a given \(p\) use the subgroup of the lamp of order \(l\), where \(l\mid b\) is a prime different from \(p\).
Construct \(w_{x,j}\) as above with a generator of that subgroup.
They generate a direct product of groups of order \(l\) by disjointness.
Use
\[
                            u_x=\sum_{j=1}^k z^j w_{x,j}.
\]
The transport condition of (5) holds.
For \(x\ne y\) let \(B\) be the group on the \(2k\) lamps used for these two sites, and put
\[
        B_0=\langle w_{x,j}w_{y,j}^{-1}:1\le j\le k\rangle,\qquad
        e=|B_0|^{-1}\sum_{h\in B_0}h\quad\text{over }\Lambda_{p,a}.
\]
The order of \(B_0\) is \(l^k\).
The idempotent \(e\) kills \(P(z)=u_x-u_y\).
The integral sum before dividing has regular rank \(1/|B_0|\) by averaging over the finite group.
By the upper bounds in C663 (2) on every increment, \(r(e)\le l^{-k}\).

We claim that \((1-e)(z^N-1)^a\) lies in the ideal generated by \(P(z)\) in the commutative Laurent ring \(\Lambda_{p,a}[B][z,z^{-1}]\) for some positive integer \(N\).
To check this first reduce modulo \(p\) and extend scalars to a finite field containing the \(l\)-th roots of unity.
The usual Fourier change is invertible there, since \(p\) does not divide \(|B|\).
Indeed the characters are all the independent choices of roots on these generators and the geometric sums give the inverse with denominator \(|B|\).
Choose one finite extension further splitting all nonzero component polynomials.
Where \(e=1\) the required multiple is zero.
Where \(e=0\) at least one pair of lamp values differs, and the component of \(P\) is a nonzero polynomial.
Any power of \(z\) in that polynomial is a unit in this ring.
Every nonzero root has finite multiplicative order.
Choose \(N\) divisible by all these orders and increase its \(p\)-part until all their multiplicities are covered, using the power identity in characteristic \(p\).
This proves the claim at precision one.
The divisibility descends by applying a linear functional to the scalar extension fixing one, for example projection to the first coordinate in a basis starting with one.
Lifting the equality of Laurent polynomials to \(\Lambda_{p,a}\) and working modulo the ideal of \(P\), the class of \((1-e)(z^N-1)\) is a multiple of \(p\), so its \(a\)-th power vanishes.
This proves the asserted Laurent divisibility.
Since \(z\) is already a group unit, this is the divisibility needed in the group ring.

The factor \(z^N-1\) has rank one.
Thus \(r(P)\ge r(1-e)\ge1-l^{-k}\), by the product bound and subadditivity on \(1=e+(1-e)\).
As \(k\) is arbitrary, this proves part 2 for finite lamps.

### A sofic quotient

In part 3 use the group
\[
                U=G\times(\mathbb Z\wr (Q\times\mathbb Z)),\qquad
                g\longmapsto (g,(\pi(g),0))
\]
where the second coordinate on the right is in the top of the wreath product.
The extra infinite cyclic factor in this top ensures that there are infinitely many available sites.
The wreath product is sofic by the [construction of C587](Yin_C_A0587_v1.md#finite-cyclic-coordinates), reducing the finitely many integer lamp values, differences and required products in each test modulo a sufficiently large integer.
Thus \(D(U)\) follows from C559.
For each pair \(L\le H\), the hypotheses give
\[
                      H/L\simeq \pi(H)/\pi(L).
\]
Use the preceding construction with \(L_0\) inside the locally finite group \(\pi(L)\), using \((\pi(h_x),0)\) for representatives.
This gives (5) for the actual elements of the displayed copy of \(G\), so the conclusion again uses the original coefficients in \(L\).
For the universal choice take the quotient by the intersection of kernels.
It embeds into a product of sofic groups by choosing a detecting homomorphism for each element outside that intersection.
A finite list can be separated on finitely many coordinates, and their permutation tests act on the product of the finite sets.
This proves soficity of the product and of that quotient.

### Ranks on the stabilizers and leading coefficients

Equation (2) follows from (1), since \(|T F\cup F|/|F|\to1\).
Here one can use the Følner condition as the definition of an amenable action.
For the trivial stabilizer and a scalar matrix over \(\Lambda_{p,a}\), choose an entry of smallest valuation as pivot.
It divides all entries, so invertible row and column operations split it off and give a diagonal form by induction.
The rank of a scalar entry of valuation \(j<a\) is \(1-j/a\) by C663 (1), applied with precisions \(a-j,a\) and the unit entry.
This equals \(a^{-1}\log_p\) of the size of its image on \(\Lambda_{p,a}\).
Both quantities are additive on block diagonals and invariant under those operations, proving the formula.
In particular for a finite group the matrix with \(F=H\) is ordinary left convolution on the finite module.

For \(H=G,\ L=1,\ F=\{1\},\ E=T\) and a scalar with nonzero residue, the tested column has an entry which is a unit.
Thus (1) gives rank at least \(1/s\).
At positive valuation \(j<a\) the same test gives rank at least \((1-j/a)/s\) using the support at the tested precision.
Each nonzero matrix has a nonzero entry and hence positive rank.
With \(L=\ker\pi\) take just the identity coset as input and the distinct image cosets as outputs.
A singleton fiber of the nonzero residue gives a unit in the resulting column at precision one.
This gives the lower bound \(1/|\pi(T)|\).
In both tests [C663 for completed evaluations](Yin_C_A0663_v1.md#completed-rational-evaluations) gives the analytic image rank at least the first rank.
This proves (3), the singleton version of (3) and \(\mathrm{EF}_p\) where claimed.
For sharpness take \(G=C_s\), \(x=\sum_{g\in G}g\) with the identity pivot, so the analytic rank equals \(1/s\).
This group satisfies the lamp hypothesis by the finite test above.

Now let \(\phi:H\to\mathbb Z\) be onto with kernel \(L\), and choose \(t\in H\) with \(\phi(t)=1\).
For a square matrix \(A=\sum_{j=u}^v A_j t^j\), \(A_j\) over \(\Lambda_{p,a}L\), use \(F=\{0,\ldots,N-1\}\) and \(E=\{u,\ldots,N-1+v\}\) under the coset identification by \(\phi\).
If \(A_v\) has full rank, the rows with indices \(v,\ldots,N-1+v\) give a block triangular matrix with diagonal blocks
\[
                            t^{-(v+i)} A_v t^{v+i}
                                      \quad(0\le i<N).
\]
The blocks have the same rank as \(A_v\).
The triangular axiom gives \(r(A_{E,F})\ge N r(A_v)\).
It follows by (1) that \(r(A)\ge r(A_v)\), proving the full rank assertion.
The same proof in reversed order works for the lowest exponent, and multiplying rows or columns by group elements preserves rank.

For (4) first take valuation zero.
Induct on support size, with a single unit term immediate.
Multiply by the inverse of one group label on the right and take the subgroup generated by the remaining support.
If nontrivial, it has an epimorphism to \(\mathbb Z\) by local indicability.
At precision one the leading coefficient has smaller support and nonzero residue, since the support contains the identity and generates this group.
It therefore has rank one by induction and so does the input.
This proves the result at precision one.
At higher precision any scalar with a nonzero residue again has rank one, since its integral lift has all the increments of C663 (2) at least the first, which equals one.
There is no need to have a unit coefficient at the largest exponent for the original higher precision matrix.
For valuation \(j>0\) use C663 (1) with precisions \(a-j,a\) on the coefficientwise quotient by \(p^j\).
This proves (4) and all the assertions.

## Current assessment

[Selected decision](#decision-reviewed-coset-comparisons)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-15T23:13 |
| status | open |
| reason | The same ranks see the matrix of coefficients in the stabilizer on every finite test. The uniformity over the subgroups, the comparisons at finite precision and the sharp estimate for rational evaluations require review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All coset matrix comparisons, choice of compatible ranks, leading and finite subgroup values, estimates of analytic image ranks and the conditional test for the converse. |
| argument | [Argument](#argument) | Intertwining by two Vandermonde matrices, local sufficient condition, all three choices of ambient group and the rank comparisons. |
| argument | [Finite lamps](#finite-lamps-with-an-order-prime-to-the-residue-characteristic) | Arbitrarily many independent positions on a finite test, Laurent divisibility after extension of the residue field and lifting at all precisions. |
| argument | [Consequences](#ranks-on-the-stabilizers-and-leading-coefficients) | Exact and limiting identities, sharpness, faithfulness and the cyclic leading coefficient argument. |
| dependency | [C701](Yin_C_A0701_v1.md#examples-and-products) | Equation (9), only for the implication from a proposed universal converse. |
| dependency | [C663](Yin_C_A0663_v1.md#statement) | Compatible ranks, normalization, zero logarithm, rank deficiencies and [completed rational evaluations](Yin_C_A0663_v1.md#completed-rational-evaluations). |
| dependency | [C673](Yin_C_A0673_v1.md#elementary-matrix-comparisons) | Product lower bound and subadditivity of ranks. |
| dependency | [C591 v2](Yin_C_A0591_v2.md#products-of-differences-in-separate-coordinates) | The circle integral of the difference from an element of infinite order. |
| dependency | [C559](Yin_C_A0559_v1.md#polynomial-tests-for-the-two-assertions) | Direct product with a sofic group. |
| dependency | [Elek and Szabó](../audits/literature/ES05/Yin_U001.md#es05-u001) | Determinant bound on residually finite groups. |
| dependency | [C587](Yin_C_A0587_v1.md#finite-cyclic-coordinates) | Soficity of the finite lamp construction and comparison with the earlier bound (4). |
| support | [C661](Yin_C_A0661_v1.md#statement) | The role of the norms of the Sylow subgroups, independent of the idempotent ranks. |

### Decision reviewed-coset-comparisons

| Field | Value |
| --- | --- |
| date | 2026-12-15T23:26 |
| status | proved |
| reason | One compatible family gives both inequalities at all the indicated precisions. The hypotheses on the ambient group determine which stabilizers can be used. The lower bound for scalar images is sharp for a fixed support size. No failure of the conditional criterion has been exhibited. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All coset matrix comparisons, choice of compatible ranks, leading and finite subgroup values, estimates of analytic image ranks and the conditional test for the converse. |
| argument | [Argument](#argument) | Intertwining by two Vandermonde matrices, local sufficient condition, all three choices of ambient group and the rank comparisons. |
| argument | [Finite lamps](#finite-lamps-with-an-order-prime-to-the-residue-characteristic) | Arbitrarily many independent positions on a finite test, Laurent divisibility after extension of the residue field and lifting at all precisions. |
| argument | [Consequences](#ranks-on-the-stabilizers-and-leading-coefficients) | Exact and limiting identities, sharpness, faithfulness and the cyclic leading coefficient argument. |
| dependency | [C701](Yin_C_A0701_v1.md#examples-and-products) | Equation (9), only for the implication from a proposed universal converse. |
| dependency | [C663](Yin_C_A0663_v1.md#statement) | Compatible ranks, normalization, zero logarithm, rank deficiencies and [completed rational evaluations](Yin_C_A0663_v1.md#completed-rational-evaluations). |
| dependency | [C673](Yin_C_A0673_v1.md#elementary-matrix-comparisons) | Product lower bound and subadditivity of ranks. |
| dependency | [C591 v2](Yin_C_A0591_v2.md#products-of-differences-in-separate-coordinates) | The circle integral of the difference from an element of infinite order. |
| dependency | [C559](Yin_C_A0559_v1.md#polynomial-tests-for-the-two-assertions) | Direct product with a sofic group. |
| dependency | [Elek and Szabó](../audits/literature/ES05/Yin_U001.md#es05-u001) | Determinant bound on residually finite groups. |
| dependency | [C587](Yin_C_A0587_v1.md#finite-cyclic-coordinates) | Soficity of the finite lamp construction and comparison with the earlier bound (4). |
| support | [C661](Yin_C_A0661_v1.md#statement) | The role of the norms of the Sylow subgroups, independent of the idempotent ranks. |
| support | [Bostan and Dumas](../literature/pdf/BD10--arxiv.pdf#page=2) | Vandermonde identity displayed before Lemma 1, applied as an integer polynomial identity in the commuting entries in (7). |
| support | [Hungerford](../literature/pdf/Hun74.pdf#page=379) | Proposition VII.3.7 on adjugates in the commutative subring. |
| support | [Splitting fields](../literature/pdf/Hun74.pdf#page=284) | Hungerford, Theorem V.3.2, for the finite list of roots of unity. |
| review | [R655](../audits/reviews/Yin_R_A0655_v1.md#finding) | Independent check of all three hypotheses, the local criterion, both inequalities and their consequences, including the precise scope of the comparison with C587. |

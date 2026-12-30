---
author: Yin
---

# Uniform rank comparisons for growing matrices and a finite set of exceptional parameters

I developed this application of [C2578](Yin_C_A2578_v1.md#statement) for Yin on 30 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#route).
In a pencil \(X+qY\) the rank can fall below that of \(X\) at a large integer \(q\) even for a fixed alphabet of group labels.
For the marked families below a prescribed proportional loss confines \(q\) to one finite set, under a bound on mean logarithmic volume.
The size can vary in **both** coefficients of the pencil.
We also allow arbitrary complex parameters in the comparison between nearby markings, including parameters chosen after the integral matrices and the groups.

## Statement

### Measurements

Use finite von Neumann algebras with faithful normal tracial states, and left convolution and the regular trace for groups.
On affiliated operators use sums and products with closure.
For rectangular matrices use the trace \(\mathrm t\) summed over matrix indices, the trace rank \(r\), and
\[
      h_t(D)=\mathrm t(I+tD^*D)^{-1}\quad(t>0),\qquad
      \Phi(D)=\mathrm t\log(I+D^*D).
\]
In each \(N\)-square scalar model always use the state \(\operatorname{Tr}_N/N\) on this factor.
Thus \(\Phi(Y)=N^{-1}\log\det(I+Y^*Y)\) for a single scalar matrix \(Y\) of this order.
Additional block sizes are not divided out.

Fix a finite list of any of the following measurements on a tuple and its adjoints.

* Take \(r(D)\) or \(h_t(D)\) for an expression of fixed form made with scalar slots, blocks, arithmetic, adjoints and relative inverses, the last meaning inversion between supports and zero on the complement.
* Take the trace of a word in entries of the orthogonal projections onto projected solutions of fixed finite linear systems over the tuple, with polynomial coefficients and scalar slots.
  Equivalently take systems \(Bv+Cw=0\) on affiliated columns, retaining \(v\).

All block shapes and the number of tuple entries are fixed.
The discrepancy between two tuples takes the maximum absolute difference in the list and the supremum over **all** complex scalar slots and positive \(t\), using the same values on the two sides.

### Integral coefficient matrices

For each \(j\ge1\) allow a family \(\mathcal G_j\) of marked groups on \(d\) letters.
Use the topology of agreement on all finite word tests.
Assume every marked limit along indices \(j\to\infty\) is in \(\mathcal F\) of C2578.
This includes the constant family of a single marking in that class.
In each member with marked tuple \(g\) use the tuple
\[
        \big(g_1\otimes I_N,\ldots,g_d\otimes I_N,\quad
                       1\otimes Y_1,\ldots,1\otimes Y_s\big),
        \qquad
        Y_i\in M_N(\mathbb Z),\qquad \sum_i\Phi(Y_i)\le C,            \tag{1}
\]
where \(s,C\) are fixed and \(N\ge1\) is arbitrary.
The group can be replaced by an overgroup of the marked subgroup.

For every \(\varepsilon>0\) there exist a radius \(R\) and a threshold \(j_0\) such that at \(j\ge j_0\) the discrepancy to **any** marking in any group with the same word identities through radius \(R\), using the same matrices in (1), is at most \(\varepsilon\).
No hypothesis on the comparison group beyond that agreement is needed.

At any fixed expression \(D\) with fixed slots, including relative inverses, there is also uniform vanishing of the positive mass at zero in the following sense:
\[
       \lim_{\delta\downarrow0}\ \limsup_{j\to\infty}\
          \sup_{(1)}\mathrm t\mathbf1_{(0,\delta]}(|D|)=0.            \tag{2}
\]
Here and below use zero for an empty supremum of nonnegative quantities.

### Polynomial rank tests

Let \(D(z)\) be a matrix polynomial in finitely many commuting scalar variables \(z\), with coefficients given by fixed expressions on (1).
The variables enter polynomially, without their conjugates, and the coefficient expressions have fixed slots.
For each \(\varepsilon>0\) there is one finite list of complex polynomial zero tests on \(z\) such that for every sufficiently late \(j\) and every tuple (1)
\[
 \left|r(D(z))-r(D(z'))\right|\le\varepsilon                           \tag{3}
\]
whenever all tests have the same truth value at \(z,z'\).
In one variable, outside one fixed finite set,
\[
                     r(D(z))\ge\sup_w r(D(w))-\varepsilon.             \tag{4}
\]
The supremum here is for the same tuple as on the left.
No algorithm for the tests is asserted.

In particular take integral matrices \(X,Y\) over the marked groups, of order \(N\) with the normalization in (1).
Require only that their group labels lie among a fixed finite list of words in the marks and that \(\Phi(X)+\Phi(Y)\le C\).
Then for all sufficiently late \(j\),
\[
             r(X+qY)\le r(X)-\varepsilon
                  \quad\Longrightarrow\quad q\in E_\varepsilon        \tag{5}
\]
for a fixed finite \(E_\varepsilon\subset\mathbb C\), independent of \(N,X,Y\) and the group.
For instance, on any such sequence of supports with \(\Phi(X)\) bounded and \(|q|\to\infty\), a fixed positive rank loss forces \(\Phi(Y)\to\infty\).
Even an exact computation of \(Y\) in \(O(N)\) signed binary additions with arbitrary unitary multipliers as in C2488 is impossible.
These estimates apply also to rectangular shapes of fixed multiples of \(N\) with the same normalization.
For a fixed group they do not address alphabets varying without a restriction on marked limits.

There is a second way to exclude the rank loss.
Let \(B\) be any fixed finite tracial von Neumann algebra, \(X,A_1,\ldots,A_s\) fixed bounded matrices over it of the same shape, and take \(Y_i\) as in (1).
Suppose the coefficient tuple converges in tracial law to \(y\).
For affiliated tuples, tracial convergence here means joint star moment convergence after the separate transformations \(x\mapsto x(I+x^*x)^{-1/2}\).
If the bounded unitaries of a group \(H\in\mathcal F\) with the regular law are in \(E(y)\), the rank closure of the star-regular closure of the tuple, and the \(y_i\) are in the rank closure of the star-regular closure of those unitaries, then for every \(\varepsilon>0\),
\[
         r\left(X\otimes I_N+q\sum_i A_i\otimes Y_i\right)
                             > r(X)-\varepsilon                     \tag{6}
\]
eventually along any \(|q|\to\infty\).
It suffices here to have a tracial crossed product as specified in the proof.
There is no group assumption on \(B\).
Neither exclusion covers every possible coefficient limit for a general fixed group.
In particular the argument does not place the groups of C2484 or C2487 in \(\mathcal F\).

## Argument

### Passing to a crossed product in the limit

We first give the continuity statement underlying (1)–(5).
Suppose that joint tracial laws of bounded tuples \(a_j\) and unitaries \(v_{1,j},\ldots,v_{d,j}\) converge in moments, with uniform norm bounds, to bounded coefficients \(a\) and the marked unitaries of a crossed product over \(A=\mathbb C\langle a,a^*\rangle\) as in C2578 for a group in \(\mathcal F\).
Assume ranks of all fixed complex star-polynomial matrices in \(a_j\) alone converge to the ranks at \(a\).
Require that each star polynomial in the whole tuple vanishing in the limit have rank tending to zero.
It suffices to check a generating set for the ideal of relations, by the rank inequalities.

Then the discrepancy of the joint tuples to the limiting tuple tends to zero.
Indeed use the cluster argument of [C1128](Yin_C_A1128_v1.md#limiting-ranks-and-projections).
Along any nonprincipal ultrafilter the pointwise rank limit gives a normalized Sylvester rank on the algebraic crossed product, by the closed axioms and the relations of rank tending to zero.
The limiting analytic rank is a lower bound, by lower semicontinuity of the mass off zero under moment convergence, applied to each fixed polynomial matrix.
The two ranks agree on \(A\).
Now [C2578 (1)](Yin_C_A2578_v1.md#groups-and-crossed-products) implies equality on the whole crossed product.
Only comparison **above** the analytic rank was needed.
This proves ordinary convergence of all the fixed ranks.
Moment convergence supplies the fixed slopes by uniform polynomial approximation on a bounded interval.
Thus [C972 (1)–(2)](Yin_C_A0972_v1.md#a-pointwise-criterion) and [C958](Yin_C_A0958_v1.md#a-uniform-test) give the asserted uniform discrepancy, with \(t\) absorbed by a scalar slot.

In particular take spatial tensor products of \(a_j\) with the group markings converging to a marked group in \(\mathcal F\).
The joint moments converge because traces split and word equalities eventually agree.
Unitary relations, group relators, commutations with the coefficients and the polynomial relations of \(a\) generate the necessary ideal.
Indeed after moving all coefficient letters to the left the distinct group degrees are independent by the trace.
The relators hold eventually one at a time, the commutations are exact and the coefficient relations hold in limiting rank.
Thus the criterion applies.

### Compactness on the scalar side

For any sequence of the integral coefficient matrices in (1), [C2499](Yin_C_A2499_v1.md#integral-models) gives a subsequence converging in tracial law to an affiliated tuple \(y\), with convergence of ranks for all fixed expressions using relative inverses.
Take the uniformly bounded coefficient tuples
\[
           U_i=(I+Y_i^*Y_i)^{-1},\qquad V_i=Y_i U_i .
\]
They converge in joint star moments with the corresponding formulas at \(y\).
Indeed in terms of \(b_i=Y_i(I+Y_i^*Y_i)^{-1/2}\) they are \(I-b_i^*b_i\) and \(b_i(I-b_i^*b_i)^{1/2}\).
Their fixed matrix ranks converge as well by the same result.
Each original coefficient is \(V_i U_i^\dagger\) both in the models and at the limit because \(U_i\) has zero kernel.
Here the dagger denotes relative inverse.
Thus for a converging sequence of markings with limit in \(\mathcal F\), the preceding argument gives vanishing discrepancy to the limiting mixed tuple for the full list of measurements on this subsequence.
The expressions recovering the original coefficients can be inserted also into the projected systems, using their finite graph equations as in C1128.

If the uniform radius assertion failed, take indices tending to infinity and pairs of markings agreeing to radii tending to infinity for which the discrepancies exceed a fixed positive number.
By diagonal extraction on words the first markings have a subsequence with a marked limit.
The limiting identity words form a normal subgroup of the free group by testing each multiplication, inverse and conjugation, and the second markings have the same limit.
Using the same subsequence of coefficients on both sides gives the same limiting mixed tuple.
The triangle inequality contradicts the prescribed discrepancy.
The same reasoning applies to overgroups because the trace laws on the marked subgroups do not change.

For (2), a violating sequence with \(\delta\to0\) has a subsequence with this same kind of limit.
For any \(D\) with \(n\) block columns and any \(\delta>0\),
\[
             \mathrm t\mathbf1_{(0,\delta]}(|D|)
                   \le 2\big(h_{\delta^{-2}}(D)-(n-r(D))\big).
\]
The right side differs by \(o(1)\) from that for the fixed limiting expression at the same scales.
There it tends to zero by spectral integration.
This proves (2).

### One set of tests

Consider the functions \(z\mapsto r(D(z))\) for the stated fixed polynomial.
At every tolerance \(\eta>0\) the functions at all sufficiently late indices have a common finite \(\eta\)-net in supremum norm, with centers taken from the family.
Otherwise one could take a sequence with indices tending to infinity at pairwise distances at least \(\eta\), against the subsequence convergence just proved.
The use of the supremum here is justified by including all the scalar monomials of \(z\) in the coefficient slots.

For each of the finitely many centers use the rank sublevels at a grid of spacing at most \(\eta\) from zero to the number of columns.
They are Zariski closed by [C1022 (2)](Yin_C_A1022_v1.md#polynomial-sublevels), so finitely many ordinary polynomial equalities suffice.
Within each resulting part the oscillation of any function in the family is at most \(3\eta\).
This gives (3).
In one variable, for each center with supremum \(b\) the sublevel at \(b-\eta\) is a proper closed set, hence finite.
Off the union of these sets each function is within \(3\eta\) of its supremum.
This proves (4), without any restriction on the magnitudes of the parameters.

To apply (4) to \(D(z)=X+zY\), collect the labels in each group first and use one word per distinct element, filling unused slots with zeros.
Each scalar coefficient matrix has \(\Phi\) at most the number of labels times that of the original matrix.
This follows from the one-site Gram estimate in [C2488 (2)](Yin_C_A2488_v1.md#two-lower-bounds-on-coset-sets), or the calculation for (3) in [C2577](Yin_C_A2577_v1.md#from-group-coefficients-to-cost).
Divide both sides by \(N\) and compress the scalar coefficients to the individual \(N\)-square blocks if necessary.
Thus the coefficient tuple satisfies an estimate of the form (1) with a changed constant.
Use (4) with tolerance \(\varepsilon/2\) and compare to \(z=0\) to obtain (5).
A bounded subsequence of \(\Phi(Y)\) is therefore impossible under the stated rank loss with \(|q|\to\infty\).
[C2488 (9)](Yin_C_A2488_v1.md#size-of-the-two-factors) gives the circuit consequence after dividing by \(N\).

### When the coefficient limit is a crossed product

For (6) write \(x\) for the finite list of all entries of the fixed matrices over \(B\).
Use \(E(x)\) with the same closure convention as \(E(y)\).
The following condition suffices.
Inside the bounded part of \(E(y)\) take a unital commutative complex star subalgebra \(D_0\) and a system of unitaries as in C2578 over \(D_0\) for a group in \(\mathcal F\).
Assume the \(y_i\) belong to the rank closure of the star-regular closure of the resulting crossed product algebra \(D_1\).
The stated group case takes \(D_0=\mathbb C\).

Take any nonprincipal ultrafilter on the sequence.
The fixed tuple \(x\) and the integral models of \(y\) meet the separate convergence requirements of [C2499 (2)](Yin_C_A2499_v1.md#comparing-the-mixed-ranks).
Thus on \(E(x)\otimes E(y)\) the mixed ultralimit rank dominates spatial rank, with equality on \(E(x)\otimes D_0\).
Let \(A\) be the bounded complex star algebra generated by \(x\).
On \(A\otimes D_1\) the spatial system is a tracial crossed product over \(A\otimes D_0\) by using the unitaries in the second factor.
The trace rule follows on elementary tensors and then by linearity.
Consequently C2578 gives equality on \(A\otimes D_1\), and part 2 of the comparison in C2499 gives equality on the two rank closures of the regular closures tensored together.
This covers every mixed star-polynomial matrix in \(x,y\), with the ultralimit evaluation rule of C2499.
Since the ultrafilter is arbitrary, all these ranks converge.
Tracial law convergence holds by the spatial tensor products and separate convergence of the transformed tuples.
The fixed pencil slopes converge by [C1077](Yin_C_A1077_v1.md#coordinates-on-the-generators) and [C1074](Yin_C_A1074_v1.md#spectral-measures-and-inverse-operations).
Apply C972 and C958 again, this time directly to the joint affiliated tuples.
Hence the rank at any varying \(q\) in (6) differs by \(o(1)\) from the rank at that same \(q\) with \(y_i\) in place of \(Y_i\).
The limiting pencil has rank \(r(X)\) at zero.
By C1022 its rank sublevel at \(r(X)-\varepsilon/2\) is finite.
This proves (6).

In this application the induction of C2578 is on the second factor.
In (5) it is on the first, which may change along with the matrix order.
The comparisons prohibit bounded mean costs in the stated cases but yield no rate of growth and no uniform logarithmic lower bound by themselves.

## Current assessment

[Selected decision](#decision-reviewed-uniform-mixed)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T17:22 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform comparison through fixed local word tests at unrestricted internal order, vanishing positive mass, polynomial rank tests and two rank loss exclusions. |
| argument | [Argument](#argument) | Dominating cluster ranks, transformed integral models, compactness of the functions and crossed products on the second factor. |
| dependency | [C2578](Yin_C_A2578_v1.md#decision-reviewed-crossed-products) | Relative maximality over an arbitrary tracial coefficient algebra. |
| dependency | [C2499](Yin_C_A2499_v1.md#decision-reviewed-mixed-rank-limits) | Compactness and ranks for integral tuples, mixed ultralimit rank, equality on commutative subalgebras and passage to the two rank closures. |
| dependency | [C972](Yin_C_A0972_v1.md#decision-reviewed-pointwise-uniformity) | Passage from fixed ranks and slopes to uniform tests for affiliate tuples. |
| dependency | [C958](Yin_C_A0958_v1.md#decision-reviewed-uniform-slopes) | Projection measurements, arbitrary scalar slots and relative inverse expressions. |
| dependency | [C1022](Yin_C_A1022_v1.md#decision-reviewed-generic-center) | Polynomial rank sublevels over the complex numbers. |
| dependency | [C2488](Yin_C_A2488_v1.md#decision-reviewed-factor-cost) | One-site coefficient bound and cost of a circuit in signed additions. |
| dependency | [C1077](Yin_C_A1077_v1.md#decision-reviewed-bounded-transforms) | Convergence of affiliated laws using transformed entries. |
| dependency | [C1074](Yin_C_A1074_v1.md#decision-reviewed-affiliated-laws) | Spectral convergence and fixed slopes at affiliated laws. |
| dependency | [C1128](Yin_C_A1128_v1.md#decision-reviewed-relative-continuity) | Cluster ranks and projected systems for graphs. |
| support | [C2577](Yin_C_A2577_v1.md#decision-reviewed-opposite-products) | Alternative proof of the one-site estimate. |

### Decision reviewed-uniform-mixed

| Field | Value |
| --- | --- |
| date | 2026-12-30T17:28 |
| status | proved |
| reason | The crossed product comparison controls any cluster rank. The uniform scalar slots then give a single finite parameter test for the full tail of the family, and the two applications use the comparison on different factors. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform comparison through fixed local word tests at unrestricted internal order, vanishing positive mass, polynomial rank tests and two rank loss exclusions. |
| argument | [Argument](#argument) | Dominating cluster ranks, transformed integral models, compactness of the functions and crossed products on the second factor. |
| dependency | [C2578](Yin_C_A2578_v1.md#decision-reviewed-crossed-products) | Relative maximality over an arbitrary tracial coefficient algebra. |
| dependency | [C2499](Yin_C_A2499_v1.md#decision-reviewed-mixed-rank-limits) | Compactness and ranks for integral tuples, mixed ultralimit rank, equality on commutative subalgebras and passage to the two rank closures. |
| dependency | [C972](Yin_C_A0972_v1.md#decision-reviewed-pointwise-uniformity) | Passage from fixed ranks and slopes to uniform tests for affiliate tuples. |
| dependency | [C958](Yin_C_A0958_v1.md#decision-reviewed-uniform-slopes) | Projection measurements, arbitrary scalar slots and relative inverse expressions. |
| dependency | [C1022](Yin_C_A1022_v1.md#decision-reviewed-generic-center) | Polynomial rank sublevels over the complex numbers. |
| dependency | [C2488](Yin_C_A2488_v1.md#decision-reviewed-factor-cost) | One-site coefficient bound and cost of a circuit in signed additions. |
| dependency | [C1077](Yin_C_A1077_v1.md#decision-reviewed-bounded-transforms) | Convergence of affiliated laws using transformed entries. |
| dependency | [C1074](Yin_C_A1074_v1.md#decision-reviewed-affiliated-laws) | Spectral convergence and fixed slopes at affiliated laws. |
| dependency | [C1128](Yin_C_A1128_v1.md#decision-reviewed-relative-continuity) | Cluster ranks and projected systems for graphs. |
| support | [C2577](Yin_C_A2577_v1.md#decision-reviewed-opposite-products) | Alternative proof of the one-site estimate. |
| review | [R2558](../audits/reviews/Yin_R_A2558_v1.md#finding) | Independent review of all measurements, the finite radius and exceptional tests, both cost consequences and the crossed product criterion. |

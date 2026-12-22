---
author: Yin
---
# One solvable group for exact determinant values and prescribed mixtures of periods

A fixed integral word on solvable groups with only elementary abelian finite subgroups gives a full interval of logarithmic determinants.
In one group with decidable word problem its values include a copy of every computably enumerable set, with the binary digits read directly from the logarithm.
In a second use of the same construction, one can mix the periods giving small singular values while keeping the determinant constant.

I developed this construction for Yin on 22 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S25](../strategies/Yin_S_A0025.md#route).
It uses [C1234](Yin_C_A1234_v1.md#statement) for the return and [C1228](Yin_C_A1228_v1.md#decision-reviewed-prescribed-tails) for the interval.
The idea to encode halting by changing an order from infinite to finite arose in the delegated investigation [C1233](Yin_C_A1233_v1.md#statement).
Here the periods are orders of actions on binary lamps.
All translating elements have infinite order, also when the action has a finite period.
C1233 obtains residual finiteness with abelian finite subgroups of unbounded exponent.

## Statement

### Binary digits of a determinant

There are a fixed integral word \(x\), a nonnegative integer \(d\) and a positive dyadic rational \(c\) with the following property.
Here a word is an element of the integral group ring of a finitely generated free group, evaluated on a marking.
For every subset \(S\) of the nonnegative integers there is a finitely generated solvable marked group \(G\) such that \(B=x^*x\) is injective and
\[
             \frac{\mathcal P_G(B)}{\log 2}
                =d+c\left(1-\sum_{n\in S}2^{-n-1}\right),            \tag{1}
\]
where \(\mathcal P_G(B)=\tau_G\log B\) and \(\tau_G\) is the group trace.
The group has derived length at most six and all finite subgroups lie in a single normal elementary abelian \(2\)-subgroup.
Thus the full closed interval \([d,d+c]\) occurs.
The constants can be read from the fixed matrix construction below.

Any countable list of such requests can be met in one group, allowing the marking to vary.
In particular, one group with decidable word problem works simultaneously for **all** computably enumerable \(S\).
One can give the evaluated word effectively from an enumeration program.
The sum of absolute coefficients is bounded by the fixed formal sum.
The logarithmic determinants include a number of each computably enumerable Turing degree.

### Mixtures with a constant determinant

There is also a version with two periods.
Choose a dyadic number \(0<q<1\).
For a finite binary string \(\omega\), including the empty string, set
\[
               w_\omega=(1-q)^2 (q/2)^{|\omega|}.
\]
Assign to each string **any** two periods \(m_1(\omega),m_2(\omega)\) in \(\{1,2,\ldots,\infty\}\).
Use the probabilities \(\delta_\omega\) and means \(\mu_\omega\) of [C1234](Yin_C_A1234_v1.md#statement) for that pair.
Define for \(s>0\)
\[
                 D(s)=\sum_{\delta_\omega>0}
                       w_\omega\,\delta_\omega
                             (1-\delta_\omega)^{s/\mu_\omega}.        \tag{2}
\]
For a new integral word fixed once \(q\) is chosen, there is a group with the same structural bounds and an injective \(B=x^*x\) with
\[
             \mathcal P_G(B)= 2\log b_0+
                     2^{1-l}\sum_{\delta_\omega=0}
                                      w_\omega\mu_\omega               \tag{3}
\]
for fixed positive integers \(l,b_0\).
Here \(b_0\) is a power of two.
In particular the value is constant over all choices of finite periods.
For \(F_B(t)=\tau_G\mathbf1_{(0,e^{-t})}(B)\), there are constants \(C,c_0>0\) independent of the assignment such that, for all sufficiently large \(t\),
\[
 \begin{split}
 2^{-l}D(t/2+C t^{2/3})-C e^{-c_0 t^{1/3}}
      &\le F_B(t)\\
      &\le 2^{-l}D(t/2-C t^{2/3})+C e^{-c_0 t^{1/3}} .               \tag{4}
 \end{split}
\]
The word and constants can be chosen by the prescription below before choosing any periods.
Again a countable list can be realized in the same group.
For a list indexed by positive integers the group can have decidable word problem whenever equality of each assigned period to any given **finite** positive integer is decidable uniformly in the index, string, coordinate and integer.
This hypothesis does not ask for a decision on whether a period is infinite.

## Argument

### Specifying one period for each string

We first construct a torsion-free solvable group that can express the two translating labels \(V,C\) used for a single coordinate in [C1234 (1)](Yin_C_A1234_v1.md#statement).
The required relation at a finite period \(m\) is \(C=V^m\).
At an infinite period these labels are independent commuting elements.

Use the indexing group
\[
             P=(\mathbb Z[1/2]\rtimes\mathbb Z)\times\mathbb Z ,
 \qquad
             (x,n,r)(y,k,s)=(x+2^n y,n+k,r+s).
\]
It is torsion-free metabelian and generated by \((1,0,0),(0,1,0),h=(0,0,1)\).
For \(\epsilon=0,1\) put \(g_\epsilon=(\epsilon,1,0)\).
A string of bits \(\omega_1,\ldots,\omega_n\), in order of observation, and a list index \(r\ge1\) determine
\[
              g=h^r g_{\omega_n}\cdots g_{\omega_1}
                =(\omega_n+2\omega_{n-1}+\cdots+2^{n-1}\omega_1,n,r).
                                                                        \tag{5}
\]
For the empty string use \(h^r\).
These indices are distinct with decidable range and computable decoding.
Write \(m(g)\) for the required period, set to one outside the range.

For each pair \(j,k\in P\) take the additive abelian group on \(v_{jk},c_{jk}\), freely generated except for the single relation
\[
           c_{jk}=m(j^{-1}k)v_{jk}
                    \quad\text{if }m(j^{-1}k)<\infty .
\]
Let \(Z\) be the direct sum of these groups.
Take two copies of the direct sum of integer pairs indexed by \(P\), writing the entries as \((A_j,A'_j)\) and \((B_k,B'_k)\).
On the product of these two groups with \(Z\), add coordinates and include in the last coordinate of the product of \((A,B,z)\) and \((\widetilde A,\widetilde B,\widetilde z)\) the extra term
\[
                   \sum_{j,k}
                \big(A_j\widetilde B_k v_{jk}
                          + A'_j\widetilde B'_k c_{jk}\big).
\]
This gives a two-step nilpotent group \(N\) by bilinearity, with associativity obtained by expanding the extra terms.
It is torsion-free by projection to the two arrays and then restriction to \(Z\).
Write \(a_j,a'_j,b_k,b'_k\) for the generators of the arrays.
For \([u,v]=u v u^{-1}v^{-1}\) the commutators \([a_j,b_k]\) and \([a'_j,b'_k]\) give respectively \(v_{jk},c_{jk}\).

Simultaneous left translation by \(P\) preserves the relative index and the group law.
In \(F=N\rtimes P\), with identity index \(o\), the four array generators at \(o\) and generators of \(P\) generate the whole group.
It is torsion-free of derived length at most four.
For the label \(g\) use
\[
          V=[a_o,g b_o g^{-1}]=v_{og},\qquad
          C=[a'_o,g b'_o g^{-1}]=c_{og},                             \tag{6}
\]
writing elements of \(Z\) multiplicatively from here on.

Let \(J\subseteq Z\) be generated by all \(c_{ok}\), and for the \(i\)-th choice of lamps form
\[
              L_i=\left(\bigoplus_{F/J} E_i\right)\rtimes F,
                         \qquad E_i=(C_2)^i .
\]
Use the action by left translation on left cosets.
The standard lamps at \(J\) and the displayed generators of \(F\) generate \(L_i\).
The orbit of \(J\) under \(V\) has length \(m(g)\), including the infinite case, because \(V^s\in J\) exactly for multiples of the finite period or for \(s=0\) in the infinite case.
The element \(C\) fixes this entire orbit since \(C\in J\) and commutes with \(V\).
The subgroup generated by these two elements and the lamps at \(J\) is exactly the marked \(K_i(m(g))\) of C1234.
Indeed the distinct sites give independent copies of \(E_i\), and the acting subgroup is the cyclic or free abelian group just constructed.
Restriction to this subgroup preserves group traces by the right coset decomposition of the regular representation.

### Effective tests

The computational point is that the group operations in \(Z\) need no canonical choice of a basis for its summands.
Leave formal pairs \((u,v)\) denoting \(v_{jk}^u c_{jk}^v\).
If \(v=0\) they vanish precisely when \(u=0\).
Otherwise vanishing requires the finite period to equal the positive integer \(-u/v\), with a negative answer when this is not a positive integer.
Thus zero tests for words in \(N\) and \(F\) need only the finite equality tests.
The operations in \(P\) are exact dyadic arithmetic.

To test membership in \(J\), first require the element to lie in the central array of \(N\) and vanishing in all entries with \(j\ne o\).
At \((o,k)\) the condition is that \(u\) be divisible by the period when it is finite and \(u=0\) when it is infinite.
For \(u=0\) it always holds.
For \(u\ne0\) test the positive divisors of \(|u|\) for equality with the period.
This also decides equality of cosets in \(F/J\).
The finite lamp lists in \(L_i\) can therefore be multiplied, combined at equal cosets and tested for the identity.
Together with the finite word calculations in the remaining factors below this proves the promised word problem statement.

### Selecting an index

Use two independent groups \(L_i\) built with their respective assignments.
Take the direct product
\[
           G=\big((L_1\times L_2)\wr\mathbb Z\big)
                       \times(C_2\wr\mathbb Z^2)\times(C_2\wr\mathbb Z).
                                                                        \tag{7}
\]
The inner coordinates at site zero in the first factor express (6) and provide the \(E_i\) lamps.
Use the diagonal copy of \(P\) in these two coordinates for (5).
The element \(w\) is the shift of the first factor.
For any selected index the two marked subgroups at zero and this shift generate the full corresponding \(G_{\mathbf m}\) of C1234.
Each \(L_i\) has derived length at most five, so (7) has derived length at most six.
Quotienting by the normal direct sum of all the elementary abelian lamp groups leaves a torsion-free group, as seen successively from the semidirect products.
This proves the finite subgroup assertion.
Finite generation follows since one set of lamps at the identity suffices in each wreath product, and the same was proved for the coset actions.

In the second factor of (7) take the [independent rows of C1228](Yin_C_A1228_v1.md#intervals-with-independent-bits).
Along the first coordinate use one selection of rows for the start projection \(e\) of probability \(1-q\) and a disjoint row for one fair bit at each site.
Use the forward shift \(S_0\), \(L=(1-e)S_0\), \(f=1-L^*L\).
The projection \(f\) marks the last site of each interval starting at a start and ending before the next start.
For \(n\) nonstarts after a start, condition also on the string \(\omega\) of their successive bits.
The weight of this case for **summed** interval traces is
\((1-q)^2 q^n 2^{-n}=w_\omega\) by [C1228 (8)](Yin_C_A1228_v1.md#intervals-with-independent-bits).
In particular \(\sum_\omega (|\omega|+1)w_\omega=1\).

Write \(\pi_0,\pi_1\) for the bit projections.
As an operator from the start corner to itself use
\[
       T=e(1-L^*)^{-1}f(1-U L)^{-1}e,\qquad
                   U=\pi_0 g_0+\pi_1 g_1 .
\]
All inverses in this expression are finite triangular inverses on an interval.
By [the first transfer of C1228](Yin_C_A1228_v1.md#the-three-transfers) the start entry of \(T\) is \(g_{\omega_n}\cdots g_{\omega_1}\), equal to the identity for the empty string.
Thus \(h^r T\) gives \(g\) in (5), and its adjoint gives the inverse on the start corner.
All fixed coefficients from the first factor in (7) act on that corner by compression with \(e\), which commutes with them.
Use the words (6) and the matrix (1) of C1234 there.
On the other sites use the identity of size seven.
Denote the resulting matrix by \(W\).

### From the selected matrix to an element

Apply the [elimination of C1228 (10)](Yin_C_A1228_v1.md#elimination-and-the-price-in-singular-values) to the fixed expressions just given, with seven inputs and outputs.
Specifically expand each entry of \(W\) into signed terms consisting of products of bounded coefficients and the indicated triangular inverses or their adjoints.
Scalars can be included in the coefficients.
For each successive factor applied to an input coordinate from right to left, introduce a register and a residual equation.
Use \(y-bx\) for a bounded factor \(b\) and \(Qy-x\) for an inverse \(Q^{-1}\), where \(x\) is the preceding value and \(y\) the new one.
The final outputs add the completed terms by row.
The residual rows and register columns in order of computation, followed by the final outputs and original inputs, give a square matrix \(M_0\) of fixed size \(l\) over the rational group ring.
The diagonal in the triangular register block consists of identities and the unit triangular interval matrices for the inverses.
On an interval of length \(n+1\) each such diagonal block has inverse norm at most \(n+1\).
Thus the inverse register block and all shears and their inverses in the reduction to that block and \(W\) have norms bounded by \(C(n+2)^C\).
All constants and the size \(l\) can be fixed using the same unreduced formal expressions for every marking.

On this interval the register block has logarithmic determinant zero.
Indeed the unit triangular matrices have this logarithm and the triangular register block can be reduced to them by bounded unit shears.
By [bounded multiplicativity](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) and the [shear and block formulas](../audits/literature/HS07/Yin_U001.md#block-trace-weights), the logarithmic determinant of the entire interval matrix is exactly that of the start entry of \(W\).
By [C1234 (1)–(3)](Yin_C_A1234_v1.md#statement) this matrix is injective and its logarithm is zero or \(\mu_\omega\), according as both periods are finite or at least one is infinite.
Passing to the weighted sum is legitimate.
The positive logarithmic integral on each interval is bounded by \(C(n+1)\) since \(M_0\) has a common norm bound.
The negative one is no larger by the nonnegative logarithmic determinant just computed.
There is no kernel by the trace decomposition.

Use [C1228 (11)](Yin_C_A1228_v1.md#one-integral-group-ring-element) in the last factor of (7).
Its rational matrix units have diagonal trace \(2^{-l}\).
Place \(M_0\) in the units, add the complementary identity, and multiply by a fixed power of two \(b_0\) clearing the formal dyadic denominators.
Call the resulting integral element \(x\).
These choices give (3) for \(B=x^*x\).
The same trace comparison gives \(F_B(t)=2^{-l} F_{M_0}(t/2+\log b_0)\), using the small singular count of \(M_0\) with summed trace.
For \(n\le t\), eliminating the register block shifts the two comparison arguments by at most \(C\log(t+2)\) in either direction by C1228.
That block contributes no count at such depths.
The intervals with \(n>t\) contribute at most \(C\sum_{n>t}(n+1) q^n=O(e^{-c_1 t})\) in total dimension for some \(c_1>0\).
Equations (2) and (3) of C1234 on the remaining intervals give (4) after absorbing the logarithmic shifts into \(C t^{2/3}\).
Restoring all the terms of (2) in the lower estimate costs at most the same discarded dimension.

For a countable list, (5) uses \(h^r\) as one label and the original generators can also be retained in the marking.
The same group and word thus serve all the assignments indexed there.
In particular the sum of absolute coefficients is bounded independently of the size of the powers used for the labels.

### Reading one binary digit at each length

For the version (1), specialize (7) to just \(L_1\) and use only the first row of the column \(W\) in [C1234 (6)](Yin_C_A1234_v1.md#group-and-projection-calculations).
More explicitly, keep the seven by seven formula (1) there with the second lamps and both second translating labels replaced by the identity.
Then \(p_2=1,\ D_2=1,\ W_2=0\).
The proof in C1234 applies with \(H_2=0\) identically.
Here are the changes in the estimates.
At finite period the probability of a zero is \(2^{-m_1}\le1/2\).
The negative quarter moment bound uses at most two in the numerator before multiplying by \(M^{-1/4}\), and at least \(1/2\) in the conditioning denominator.
It is still less than \(1/2\).
The conditional mean of the logarithm is \(\log M=20\log2\), since the only extra law off zero besides the point one is that of \(|1-z|^2\), whose logarithm has [mean zero](Yin_C_A1216_v1.md#an-independent-weight-with-small-drift).
The proof by triangular intervals at finite period and the limiting calculation of the lost logarithm thus give exactly zero at finite period and \(20\log 2\) at infinite period.
The constant second coordinate does not affect the convergence of markings used in that calculation.

Take \(q=1/2\) and assign a finite period at length \(n\) exactly when \(n\in S\), ignoring the bits.
The sum of the weights at that length is \(2^{-n-2}\).
Using (3) in this specialization gives (1) with
\[
                        d=2\log_2 b_0,\qquad c=20\cdot 2^{-l}.
\]
The register count \(l\) and clearing factor \(b_0\) here refer to this specialized fixed word.
Ordinary binary expansions give every value claimed.

Enumerate programs listing sets of nonnegative integers, using positive indices \(r\).
Assign to a length \(n\) and index \(r\) the first positive stage at which its program lists \(n\), and infinity if there is no such stage.
For any finite proposed period one need only simulate that many stages to test equality.
The effective tests above therefore give a single group with decidable word problem.
The value in (1) is computable with the membership oracle of the listed set by summing the digits.
Conversely for every noncomputable listed set this binary value is not dyadic, since a binary expansion of a dyadic number is eventually constant.
From arbitrarily precise rational enclosures for the determinant logarithm recover the digits by strict comparisons to successive dyadic cut points after the fixed rescaling.
The computable degree is attained by the empty set.
This proves the degree assertion.

## Current assessment

[Selected decision](#decision-reviewed-coded-periods)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T05:07 |
| status | open |
| reason | The equality tests on the coset action, the interval representation, the common markings and the exact binary formula need inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Binary values (1), simultaneous realization with decidable word problem, group structure, weighted estimates and determinant formulas (2)–(4). |
| argument | [Argument](#argument) | Relative indices and stabilizers, finite equality tests, the transfer for the index, elimination, trace comparison and coding the digits by periods. |
| dependency | [C1234](Yin_C_A1234_v1.md#statement) | The fixed matrix and its uniform estimates, finite and infinite determinant values, and the argument with a constant zero second row of the column in (6). |
| dependency | [C1228](Yin_C_A1228_v1.md#decision-reviewed-prescribed-tails) | Summed interval trace, transfer by varying letters, triangular residuals, determinant comparisons by shears and rational matrix units in a lamplighter group. |
| dependency | [C1216](Yin_C_A1216_v1.md#an-independent-weight-with-small-drift) | The zero integral of the logarithm of the circle distance from one. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Multiplicativity for bounded operators under a finite trace on each interval. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#block-trace-weights) | Unit shears and the summed diagonal block formula. |
| support | [C1233](Yin_C_A1233_v1.md#statement) | Origin of the choice of a finite order on halting, comparison with the residual finiteness and torsion conclusions. |

### Decision reviewed-coded-periods

| Field | Value |
| --- | --- |
| date | 2026-12-22T05:14 |
| status | proved |
| reason | The interval weights, transfer and finite tests give (1)–(4) with the asserted groups and algorithms. Digit recovery in the introductory description is subject to the two binary expansions at dyadic values. Both such expansions are computable and the degree calculation already treats this case separately. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Binary values (1), simultaneous realization with decidable word problem, group structure, weighted estimates and determinant formulas (2)–(4). |
| argument | [Argument](#argument) | Relative indices and stabilizers, finite equality tests, the transfer for the index, elimination, trace comparison and coding the digits by periods. |
| dependency | [C1234](Yin_C_A1234_v1.md#statement) | The fixed matrix and its uniform estimates, finite and infinite determinant values, and the argument with a constant zero second row of the column in (6). |
| dependency | [C1228](Yin_C_A1228_v1.md#decision-reviewed-prescribed-tails) | Summed interval trace, transfer by varying letters, triangular residuals, determinant comparisons by shears and rational matrix units in a lamplighter group. |
| dependency | [C1216](Yin_C_A1216_v1.md#an-independent-weight-with-small-drift) | The zero integral of the logarithm of the circle distance from one. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Multiplicativity for bounded operators under a finite trace on each interval. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#block-trace-weights) | Unit shears and the summed diagonal block formula. |
| support | [C1233](Yin_C_A1233_v1.md#statement) | Origin of the choice of a finite order on halting, comparison with the residual finiteness and torsion conclusions. |
| review | [R1186](../audits/reviews/Yin_R_A1186_v1.md#finding) | All assertions, including the single active coordinate, integer scaling and uniform comparisons. The review identifies the binary expansion qualification. |

---
author: Yin
---

# Uniform tests with one distinguished generator in the comparison construction

For Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions), I applied [C3033](Yin_C_A3033_v1.md#statement) on 2 January 2027 UTC to a change in [C2619](Yin_C_A2619_v1.md#statement) proposed by agent-S.
Replace each unsigned group entry by a product of \(R\) labels and keep the lists for their positions separate.
I use disjoint sets of conjugates in both lists and schedule all stable letters of the first list through one parameter of the second.
The length estimate then charges only visits to one generator.
The matrix with comparisons still has an unbounded loss.

## Statement

### A finite system

Use \(P=2^l\) with \(l\) a sufficiently large multiple of \(2000\) and an arbitrary integer \(R\ge2\).
Use the regular trace \(\mathrm t\) summed over matrix diagonals and
\[
  a_X(t)=\mathrm t\mathbf1_{[0,t]}(|X|),\qquad
  b_X(t)=\mathrm t\mathbf1_{(0,t]}(|X|).
\]
In each instance take any additional group \(D_*\) with a fixed number of marked generators, torsion-free but otherwise arbitrary.
It may be trivial or vary with the instance.

There is a finitely generated torsion-free group
\[
               \Gamma=\mathbb Z^{(I)}\rtimes K
\]
with \(K\) acting by permutations of the countable basis and with bounded numbers of generators and basis orbits.
It contains \(D_*\) in \(K\).
On it there is a bounded injective selfadjoint matrix \(Y\) of the fixed form in C2619.
Its entries are integral linear combinations of ordinary group labels in \(K\) and comparisons
\[
             r(x,y)=\mathbf1_{(0,\infty)}(x+x^{-1}-y-y^{-1})
\]
between distinct basis elements.
All translates by conjugation of the comparisons commute and the comparisons used can be conjugates of one such projection.
Their support is infinite.
There are uniform positive constants \(c,c',C,\gamma\) with \(\|Y\|\le C\) and
\[
 \begin{split}
      b_Y(e^{-cP}) &\ge
          \frac{c' P^{-1+10^{-9}}}{((1+\log P)(R+1+\log P))^3},\\
      a_Y(t)&\le \frac{32}{(2m-1)(2m+1)}+ C t^\gamma\qquad(0<t\le1), \tag{1}
 \end{split}
\]
where the time length \(m\asymp(1+\log P)(R+1+\log P)\).
In particular with \(R=\lceil P^{10^{-10}}\rceil\) the first bound gives
\[
            b_Y(e^{-cP})\ \ge\
                 c''P^{-1+7\cdot10^{-10}}(1+\log P)^{-3}.             \tag{2}
\]
Thus the logarithms tend to \(-\infty\) in this choice.

### The group letters

There is a length \(\ell\) on \(\Gamma\) satisfying [C3033 (1)](Yin_C_A3033_v1.md#a-condition-on-finite-sets) at \(h=2\) and the given \(R\).
The generating tuple for \(K\) includes every ordinary group label of the matrix up to inversion and has the following properties.

* There is one distinguished generator \(t\).
  The remaining generators and all the lamps have length zero.
  The subgroup of length zero is locally indicable.
* Every word in the stable letters of the time lists, including \(t\), has length at most one.
  In particular one may use any powers of \(t\) separated by arbitrary words of length zero, paying at most one per power.
* Every nonidentity element of the embedded \(D_*\) has length **exactly** \(R\).
  Its indicated generators can be written with at most \(4R\) occurrences of \(t^{\pm1}\) and other letters from the remaining generating tuple.

Consequently any fixed rational expression on marks of length at most \(c_X R\), for some \(c_X>0\) depending on the expression, satisfies the integral rank and both logarithmic estimates of [C3033 (2)](Yin_C_A3033_v1.md#a-condition-on-finite-sets), even with complex parameters as there.
All marked limits using a fixed number of elements of length \(o(R)\) as \(R\to\infty\) are locally indicable.
At length \(R\), the class of possible markings already contains arbitrary finitely generated torsion-free groups on the specified number of generators.
In particular a uniform estimate on arbitrary templates at that length would apply to the original torsion-free templates.

For (2), a fixed expression \(X\) as above with integer parameters \(n\) can be tested against the **whole** \(Y\).
For a fixed sufficiently small \(s>0\), suppose \(a_X(s)\le a_Y(s)+1/2\).
Then \(X\) is injective for all large \(P\).
If \(X\) has norm at most \(e^{-c_1P}\) on a closed right invariant subspace of its domain of dimension at least \(c_2 P^{-1+7\cdot10^{-10}}(1+\log P)^{-3}\) for fixed \(c_1,c_2>0\), then under this test
\[
                \log(2+\|n\|_\infty)
                       \ge c_3 P^{7\cdot10^{-10}}(1+\log P)^{-3}.    \tag{3}
\]
Here \(c_3>0\) may depend on \(X,c_1,c_2\), and an empty parameter tuple has norm zero.
This excludes fixed rational substitutions retaining the small space and the coarse test, within the given lengths.
The comparison projection itself is outside these rational tests as an input letter.
The construction gives no integral counterexample.

## Argument

### Factoring the unsigned entries

Use exactly the arithmetic family [C1114 (2)](Yin_C_A1114_v1.md#effective-small-spaces), before any relaxation in a search over certificates.
For its injective circuit \(X_0\) of size \(k\) with \(s_0\) gates we have
\[
     b_{X_0}(2^{-P/4})\ge n_0,\qquad
     N=2k+3s_0=O(n_0 P^{1-10^{-9}}),\qquad n_0\le P^{O(1)} .
\]
Here \(n_0\) denotes the total outer count in that estimate.
Take \(d=\lceil\log_2 N\rceil\) and \(M=2^d\), so \(M\le2N\) and \(d\asymp1+\log P\) by [C2795](Yin_C_A2795_v1.md#word-cost-in-a-finite-system).
The padded \(M\)-square \(A'\) and its five matchings are those of [C482](Yin_C_A0482_v1.md#reduction-to-three-terms-in-each-row-and-column).
The matrix is injective and \(b_{A'}(u)\ge b_{X_0}(u)\).
Let \(G\) be the subgroup generated by its unsigned labels, taking identity at unused edges.
Right cosets preserve the regular laws on restriction and on every subsequent embedding.

Use \(D=G*D_*\) and take as \(g_i\) in [C3033 (6)](Yin_C_A3033_v1.md#starting-with-arbitrary-data) the five lists of \(M\) unsigned entries and one additional list containing the indicated generators of \(D_*\), padded to \(M\) with identities.
The extra list fits for large \(P\) and is unused in the circuit.
Use separate letters even for repeated entries.
Write \(J_0\) for the group \(J\) there with its cyclic factor \(\langle z\rangle\).
It is torsion-free and has that length at \(h=0\).
Every element of \(D\) costs at most \(R\) since all its generators are recovered by (6).
A nonidentity element costs exactly \(R\) since omitting one position leaves a subgroup meeting \(D\) trivially, by the free change of generators there.

### The address lists

Use the address and flip group \(K_0=\mathbb Z^d\rtimes\mathbb Z\) and the \(d\) independent pairs of abelian lamps of [C2619](Yin_C_A2619_v1.md#putting-all-comparisons-in-one-abelian-normal-subgroup).
First form the address lists over \(J_0\) with fixed subgroup \(\langle z\rangle\), before taking the direct product with \(K_0\).

For each of the six lists and each position \(1\le i\le R\) use a separate list of the corresponding factors \(v_{\nu,i}\) in C3033 (6), where \(\nu\) indexes the original entries.
Keep the separate Boolean lists for signs and for the permutation layers, which use only \(z\) and the identity.
Index all these lists by \(e\).
Use common free letters \(a_0,a_1\) and a different free letter \(x_e\) for each list.
If \(w_u\) is the binary address word of length \(d\), use \(c_{u,e}=w_u x_e w_u^{-1}\).
The new stable letter \(h_e\) satisfies
\[
                  h_e c_{u,e} h_e^{-1}c_{u,e}^{-1}=g_{u,e}
\]
for the assigned list value, and fixes \(z\).
All maps are defined since the conjugates are free and the values centralize \(z\).
By [C3033 (5)](Yin_C_A3033_v1.md#a-list-and-its-cost) the disjointness of the indices holds.
Each list image lies in one position subgroup or in \(\langle z\rangle\), and has length at most one throughout.
Call the resulting group \(U_1\), with length (3) there.
Then the entire free address group \(F_1\) costs zero, and every element of the subgroup \(T_1\) generated by all \(h_e\) costs at most one.
Take the direct product \(J_1=U_1\times K_0\) with length from \(U_1\).
The kernel of this projection is locally indicable by the cyclic image or the free abelian base.
Thus the condition of C3033 holds on \(J_1\) at \(h=1\).

At each address apply the \(R\) unsigned lists for its color in the order giving left multiplication by \(v_{\nu,1}\cdots v_{\nu,R}\), so the last factor acts first.
Each use takes \(4d+4\) steps by [C491](Yin_C_A0491_v1.md#a-sequence-of-instructions).
The address operators commute with \(J_0\) and the first list group acts trivially on the original lamps.
The product gives exactly the unsigned diagonal by (6) of C3033.
Apply the two signed indicators just once after that product.
Use the \(2d-1\) routing layers and exact flips of C2619 with the same three registers per color.
The extra list of the sixth color is not evaluated here.
There are \(O(Rd+d^2)\) steps.
With \(h_z=(z-1)/2\), the final product summed over the five colors is still \(h_z^{2d}\Phi(A')\) after inclusion and compression at the first register, as in C2619 (4).
The matrix units have diagonal trace \(1/M\).

### One time list for the stable letters

Subdivide the program to carry out at most one first-list stable multiplication at any time across all five colors, using identity operations for the other colors.
There are a bounded number of colors and registers, and a diagonal list already uses a stable letter or its inverse as a single step.
Thus this serialization costs only a constant factor.
All parameters at each time may be supplied by a fixed number of lists as follows.

* One list supplies the letter from \(T_1\) or its inverse when needed.
* All remaining lists individually take values only in one of \(F_1,K_0,\langle z\rangle\).

Indeed the two choices of an address letter are selected by a bit.
The rotations used to obtain this bit and the flip are in \(K_0\).
The letters \(x_e^{\pm1}\) used in the addresses are in \(F_1\).
Formula selectors and the first-time selector use \(z\) and the identity.
Use separate slots for the different kinds and identity values for unused parameters.
As in [C2619](Yin_C_A2619_v1.md#group-labels-at-the-different-times), supply inverse values explicitly whenever needed.
In the single stable slot the forward or inverse choice is specified by the datum at that time.

Keep a bounded number of spare slots to include every generator of \(F_1,T_1,K_0,\langle z\rangle\) among the values, using idle times for any missing generators of \(T_1\) in its **same** slot.
At those times the formula choice is the identity operation.
There are \(O(R+d)\) first lists, since signs and routing use \(O(d)\) lists, so this is possible by padding to \(m\asymp d(R+d)\).
In particular no nonidentity element of \(D\) is used as a time datum.

Index the time slots by \(\lambda\).
Use \(F_2\) free on \(a\) and \(b_\lambda\) for the slots, with stable letters \(t_\lambda\) and
\[
           C_\lambda=\langle a^j b_\lambda a^{-j}:0\le j<m\rangle .
\]
This is the list operation of C3033 over \(J_1\) with trivial fixed subgroup.
Map the displayed free generators to the time parameters.
By the slot types, each entire image has length at most one and only the slot for \(T_1\) can have nonzero length.
The conjugates have disjoint index sets as in C3033 (5).
Write \(U_2\) for the new group and \(t\) for the stable letter of that one slot.
Its length from C3033 has the condition at \(h=2\), with \(F_2\) of length zero, all words on the time stable letters of length at most one, and cost zero for the subgroup on those other than \(t\).
Both length extensions agree with the old lengths on the embedded groups.

The generators of \(F_2\) and the \(t_\lambda\) generate \(U_2\).
Indeed the time commutators recover the generators of the four groups just listed.
The inner commutators then recover all the position factors, which generate the free letters adjoined to \(D\) and also \(D\) by (6) of C3033.
Each \(h_e\) is read by a commutator with \(t\) and an element of \(F_2\).
The entire \(F_1\) can be read using only the other slots.
Thus each position factor in the additional list costs at most four occurrences of \(t^{\pm1}\) in these generators.
This proves the \(4R\) assertion and the length on \(D_*\) remains exactly \(R\) off the identity.

### The two actions on the address lamps

Use the induced set \(U_2\times_{J_1} I_0\) for the original address pairs \(I_0\) as in C2619.
There is also a second choice that gives all the same conclusions.
In the two successive list presentations first kill \(D\) at the input, retaining the adjoined free letters and \(z\), and use the images of every datum at each step.
The list definitions give quotient maps \(J_1\to\bar J_1\) and \(U_2\to\bar U_2\) with \(\bar J_1\) still embedded by the list normal form.
The \(K_0\)-action of \(J_1\) on \(I_0\) factors through \(\bar J_1\).
Use the induced set \(\bar U_2\times_{\bar J_1} I_0\) with action pulled back to \(U_2\).

In either choice \(I_0\) embeds with exactly its prescribed \(J_1\)-action.
Only the site action is changed in the second choice.
The acting group is still \(U_2\) before adjoining the clock, so the lengths and the embedded data group are unchanged.
Take the independent clock of [C2619 (1)–(3)](Yin_C_A2619_v1.md#reading-the-position-by-two-finite-sums), with acting group \(\mathbb Z^2\) generated by \(V,S\).
The address and clock actions use disjoint sets.
If desired, use the additional free permutation generators of C2619 for the finitely many ordered pairs appearing in the fixed formulas.
Only a reference address pair is needed since all other address bits use rotations.
The number of basis orbits is bounded since \(K_0\) acts transitively on the original address sites, the full group acts on the induced set and the clock has the two cyclic arrays and its fixed coordinate.
These constructions are torsion-free by projection to the acting groups, HNN and free product normal form.
The lamp group is generated by a bounded number of orbit representatives under the action.

Write \(K\) for the resulting acting group.
Retract it to \(U_2\) by dropping the extra free generators and the clock shifts.
The kernel is locally indicable, first by the free kernel of the free product retraction and then by the free abelian shifts, as in [C2795](Yin_C_A2795_v1.md#word-cost-in-a-finite-system).
The abelian lamp kernel also has this property.
Pull back the length on \(U_2\) to \(K\) and to \(\Gamma\).
This gives the claimed condition by C3033.
In particular the length-zero subgroup is locally indicable.
Its intersection with the terminal kernel has this property by the finite set condition at cost zero, and each higher quotient embeds in a product of free groups.
Use closure under extensions up the chain.

### Reading the times and the spectral bounds

With \(W(a)\) as in C2619 (2), read each slot by
\[
       t_\lambda W(a)b_\lambda W(a^{-1})t_\lambda^{-1}
                               W(a)b_\lambda^{-1}W(a^{-1}).
\]
On the clock event \(\Pi_j\) this gives the assigned datum by the defining relation.
The geometric sums use group elements of infinite order by the clock coordinate, and the formula for a Boolean time selector again uses \((z-1)^{-1}\).
All comparisons remain in the common abelian lamp algebra and have infinite support as in C2619.
In particular both choices of the induced set give the required matrix units, and every evaluated time instruction on the clock events has the prescribed action.

Use [the stack of C2619](Yin_C_A2619_v1.md#the-ordered-product-and-its-actual-positive-trace) with its sixteen original input coordinates, the clock equation on each, the signed output and the auxiliary variables.
Split all products into individual operations.
Besides the bounded generating tuple above, only a bounded number of ordinary parameters are needed, all of length zero.
They include the rotation and flip parameters used directly from \(K_0\), \(z\), the shifts and the geometric powers such as \((Va)^m\), with \(a\in F_2\).
The occurrences of the distinguished time letter in its read are \(t,t^{-1}\), which we keep as individual letters.
Thus the generating tuple assertion holds and the coefficient sums counting each comparison once are bounded independently of \(P,R\).

The guard equation forces every original input of a kernel vector into the selected clock events.
The lower system cut at the last time there is nilpotent in the propagation part.
Its elimination gives the identity away from time zero and the negative of \(h_z^{2d}\Phi(A')\) there, which is injective.
The auxiliary triangular equations have unique affiliated solutions by the infinite orders just checked.
The selfadjoint matrix from the rectangular stack \(B\) is \(Y=\left(\begin{smallmatrix}I&B\\ B^*&0\end{smallmatrix}\right)\), injective by the same elimination.

The [graph lift giving C2619 (5)](Yin_C_A2619_v1.md#the-ordered-product-and-its-actual-positive-trace) therefore applies with the new time length.
The small subspace on the addresses has trace at least \(n_0/M\) and norm bound \(2^{-P/4}\) before the contraction \(h_z^{2d}\).
The weight of its initial clock event is \(2/((2m-1)(2m)(2m+1))\).
The lift retains the original coordinates and loses only a fixed norm factor in the residual, using cutoffs of unbounded auxiliary solves as there.
This proves the lower estimate of (1).
The upper bound follows from [C2793 (2)–(3)](Yin_C_A2793_v1.md#adding-auxiliary-equations) as in [C2795](Yin_C_A2795_v1.md#ruling-out-an-additional-kernel), since the auxiliary order and norms are bounded, the same clock row is retained on each original input and the triangular pivots use only identities or differences of infinite-order group labels from the identity.
No uniform inverse bound on those differences is used.

For the specified \(R\), (1) gives (2) and the powers of \(P\) imply divergence of the logarithmic loss.
By C3033 the estimates on rational expressions and the marked limits hold with the stated length.
For (3) take \(s\) small and then \(P\) large so that \(a_Y(s)\le1/4\).
The upper comparison gives nullity at most \(3/4\) for \(X\), hence zero by integral rank.
The spectral subspace comparison of [C448 (4)](Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold) then bounds \(b_X(e^{-c_1P})\) below by the indicated dimension.
Multiplying by \(c_1P\) and applying the upper bound for \(L_-(X)\) gives (3).

## Current assessment

[Selected decision](#decision-reviewed-single-generator)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-02T06:11 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite comparison systems with two choices of action, fixed ordinary marking size, a length charging visits to one generator, spectral lower and upper estimates, rational tests and arbitrary data visible at length R. |
| argument | [Argument](#argument) | Separate position factors and time slots, serialization of the stable letter operations, two induced actions, recovery of the original circuit and comparison of the full spectral counts. |
| dependency | [C3033](Yin_C_A3033_v1.md#decision-reviewed-total-length) | Lengths and entire stable letter subgroups, the initial factorization, marked limits and uniform integral ranks and logarithms. |
| dependency | [C2619](Yin_C_A2619_v1.md#decision-reviewed-geometric-clock) | Clock, address and routing comparison, group action, finite stack and trace of the lifted space. |
| dependency | [C2795](Yin_C_A2795_v1.md#decision-reviewed-whole-replacements) | Address depth, pullbacks from the acting group and the coarse test strategy. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Original signed circuit estimates in (2) and the polynomial outer count. |
| dependency | [C482](Yin_C_A0482_v1.md#decision-reviewed-fixed-template) | Padded matrix, five matchings and their group labels. |
| dependency | [C491](Yin_C_A0491_v1.md#decision-reviewed-torsion-free-circuit) | Address instructions, Boolean lists and the three registers. |
| dependency | [C2793](Yin_C_A2793_v1.md#decision-reviewed-clock-spectrum) | The upper bound from the clock equation and triangular auxiliary pivot. |
| dependency | [C448](Yin_C_A0448_v1.md#decision-reviewed-injective-determinants) | Spectral subspace comparison. |

### Decision reviewed-single-generator

| Field | Value |
| --- | --- |
| date | 2027-01-02T06:17 |
| status | proved |
| reason | R3028 checks both list operations, the single stable slot, both site actions and the spectral bounds. I have made the identity padding explicit. For the affiliated expression the argument of C448 (4) applies on the given domain subspace, where projection to the lower spectral interval is injective as detailed in R3028. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite comparison systems with two choices of action, fixed ordinary marking size, a length charging visits to one generator, spectral lower and upper estimates, rational tests and arbitrary data visible at length R. |
| argument | [Argument](#argument) | Separate position factors and time slots, serialization of the stable letter operations, two induced actions, recovery of the original circuit and comparison of the full spectral counts. |
| dependency | [C3033](Yin_C_A3033_v1.md#decision-reviewed-total-length) | Lengths and entire stable letter subgroups, the initial factorization, marked limits and uniform integral ranks and logarithms. |
| dependency | [C2619](Yin_C_A2619_v1.md#decision-reviewed-geometric-clock) | Clock, address and routing comparison, group action, finite stack and trace of the lifted space. |
| dependency | [C2795](Yin_C_A2795_v1.md#decision-reviewed-whole-replacements) | Address depth, pullbacks from the acting group and the coarse test strategy. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Original signed circuit estimates in (2) and the polynomial outer count. |
| dependency | [C482](Yin_C_A0482_v1.md#decision-reviewed-fixed-template) | Padded matrix, five matchings and their group labels. |
| dependency | [C491](Yin_C_A0491_v1.md#decision-reviewed-torsion-free-circuit) | Address instructions, Boolean lists and the three registers. |
| dependency | [C2793](Yin_C_A2793_v1.md#decision-reviewed-clock-spectrum) | The upper bound from the clock equation and triangular auxiliary pivot. |
| dependency | [C448](Yin_C_A0448_v1.md#decision-reviewed-injective-determinants) | Spectral subspace comparison. |
| review | [R3028](../audits/reviews/Yin_R_A3028_v1.md#finding) | Independent review of the entire statement and argument, including all cost and uniformity assertions and the application of the bounded spectral comparison to a subspace in the domain. |

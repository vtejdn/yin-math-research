---
author: Yin
---

# All scales with one distinguished generator and uniform rational tests

For Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions), I applied the [separate time lists](Yin_C_A3034_v1.md#one-time-list-for-the-stable-letters) to [C2620](Yin_C_A2620_v1.md#statement) on 2 January 2027 UTC.
Using a separate free letter for each list of scales keeps the costs of whole subgroups under control.
This works for both site actions in C3034 and also for the [smooth diagonal coefficient of C2622](Yin_C_A2622_v1.md#statement).

## Statement

### Two forms of divergence

Use the regular trace \(\mathrm t\) summed over matrix diagonals and let \(b_Z(u)\) denote the trace of the positive singular values in \((0,u]\).
Fix any sufficiently large integer \(j_0\) and put
\[
           P_j=2^{10^{10}(j+j_0)},\qquad R_j=2^{j+j_0},\qquad j\ge0 .
\]
At the different \(j\) allow arbitrary additional torsion-free groups \(D_{*,j}\) with a fixed bound on the number of generators as in C3034, including the trivial choice.

There is a finitely generated torsion-free group with a free abelian normal subgroup and a permutation action on its basis, and an injective selfadjoint matrix \(Z\) with entries integral linear combinations of group elements and a single comparison
\[
                      p=\mathbf1_{(0,\infty)}(u+u^{-1}-v-v^{-1})
\]
of two distinct basis elements.
All its conjugates commute.
The matrix can be chosen to have \(p\) up to sign as an individual entry.
On a further finitely generated torsion-free group one can instead use a selfadjoint matrix \(Y=A+D I_k\) with \(A\) integral and \(D\) the single smooth dyadic coefficient of C2622.
It is injective, and the same is true of \(D\).
In both assertions the number of generators, the matrix format and the norm bounds can be fixed independently of \(j_0\) and the additional groups.
For \(W=Z\) or \(Y\) there is a uniform \(c>0\) with
\[
             b_W(e^{-t})\ge c t^{-1+6\cdot10^{-10}}(1+\log t)^{-3}
                       \qquad(t\ge C P_0)                            \tag{1}
\]
for a fixed \(C>0\).
Thus the omitted-zero logarithm is \(-\infty\).

The other properties [C2622 (1)–(3)](Yin_C_A2622_v1.md#statement) hold.
In particular \(D\) is absolutely summable on six independent integer lamp coordinates, has infinite support and logarithm zero, and each polynomial matrix in \(D\) with coefficients in the complex group ring of the abelian normal subgroup has its generic rank and a power bound for the positive singular mass near zero.
The group word length for the weighted summability in C2622 (3) uses an ordinary finite generating set.
Neither system is an integral group-ring counterexample.

### The lengths and the tests

In each case there is a length \(\ell\) satisfying [C3033 (1)](Yin_C_A3033_v1.md#a-condition-on-finite-sets) at \(h=3,\ R=2^{j_0}\).
The ordinary labels in the formulas are words of bounded length in a bounded generating tuple.
Just **one** generator \(t_*\) need have positive length.
All words in the stable letters of the lists of scales, including \(t_*\), have length at most one.
The subgroup of length zero is locally indicable.
All lamps, the group letters for the sign changes and permutations of the smooth construction, and the dilation in that construction have length zero.
For each \(j\), a copy of \(D_{*,j}\) is embedded with length \(R_j\) on every nonidentity element.
Its indicated generators can be written with at most \(8R_j\) occurrences of \(t_*^{\pm1}\), using otherwise only the remaining generators.

Thus for each fixed matrix expression \(X\) as in C3033, involving group marks, arithmetic, adjoints, blocks and relative inverses, there is a \(c_X>0\) such that at marks of length at most \(c_X2^{j_0}\) the rank is integral and both logarithmic parts off zero satisfy C3033 (2).
For integer parameters \(n\) the bound is \(C_X\log(2+\|n\|_\infty)\), with a constant for fixed rational formulas without parameters.
In particular this applies to arbitrary substitutions of that type for \(p\) or \(D\) in the entire system at sufficiently large \(j_0\).
The threshold for \(j_0\) may depend on the expression.
A fixed number of marks of length \(o(2^{j_0})\) has only locally indicable marked limits as \(j_0\to\infty\).

### The choice of action

Both systems may use the induced actions in the original constructions.
One may also form all the indicated induced sets using acting groups with the original input data groups \(G_j*D_{*,j}\) of C3034 killed, and pull the actions back.
In this latter case the **full** lamp action factors through the corresponding quotient of the acting group, with the additional free permutation letters retained.
The acting group of the semidirect product itself still contains the original data groups.

## Argument

### Separate slots in the last list

Use [C3034 (2)](Yin_C_A3034_v1.md#a-finite-system) at \(P_j,R_j\) with either of its two actions.
Let \(K_j\) be its acting group, \(I_j\) its basis and \(Y_j\) its finite square.
Use a bounded list \(q_{ji}\) of generators of \(K_j\) containing all ordinary group labels used there up to inversion, padding by identities.
Use just one fixed slot \(i_*\) for the distinguished time letter, taking the inverse in the formula when needed.
The layout may be chosen common to all stages by the time slots and formula selectors of C3034.
Thus
\[
 \ell_j(q_{ji}^n)=0\quad(i\ne i_*),\qquad
 \ell_j(q_{ji_*}^n)\le1\qquad(n\in\mathbb Z).
\]
Here \(\ell_j\) is the restricted length on \(K_j\).
Let \(J=*_{j\ge0}K_j\) with the supremum of the lengths of its retractions onto the \(K_j\)'s.
It has C3033 (1) at \(h=2\) and the common lower threshold \(R=R_0\).

Over \(J\) use the list construction of [C3033 (5)](Yin_C_A3033_v1.md#a-list-and-its-cost) with trivial fixed subgroup, on \(F\) free on \(a\) and one \(b_i\) for each slot.
The stable letters \(h_i\) satisfy
\[
       h_i c_{ji}h_i^{-1}=q_{ji}c_{ji},\qquad
                   c_{ji}=a^j b_i a^{-j},\quad j\ge0 .
\]
Call the resulting group \(B\).
Every element of the image of the \(i\)-th list projects in \(K_j\) to a power of the **one** \(q_{ji}\).
Therefore the entire image has length at most one, and has length zero if \(i\ne i_*\).
The disjointness in C3033 (5) holds by the choice of the \(b_i\)'s.
It follows that \(B\) has the required length at \(h=3\) and the whole subgroup on the \(h_i\)'s has length at most one, with only \(t_*=h_{i_*}\) needed outside the length-zero subgroup.
The length on every \(K_j\) is unchanged because both the earlier supremum and C3033 (3) restrict to its given length.
In particular the lengths on the \(D_{*,j}\)'s are as asserted.
The generators \(a,b_i,h_i\) suffice since they recover all \(q_{ji}\) by commutators.
Each occurrence of a distinguished time generator or its inverse costs two occurrences of \(t_*^{\pm1}\) in these words, giving the \(8R_j\) estimate from C3034.
The map \(a\mapsto1\) killing every other generator gives a homomorphism to \(\mathbb Z\).

### Extending the site actions

In the first case use \(B\times_{K_j}I_j\) for each \(j\), as in [C2620](Yin_C_A2620_v1.md#common-positions-for-two-kinds-of-labels).
In the quotient case, start at each finite stage with the maps to \(\bar K_j\) of C3034, retaining the clock and any free permutation generators.
The action on \(I_j\) factors through this map since it does on the address and clock pieces and the optional added letters are free.
Use the same construction of \(\bar B\) on the images of the \(q_{ji}\) in \(*_j\bar K_j\).
The group \(B\) maps onto \(\bar B\), each \(\bar K_j\) embeds there by the free product and HNN normal forms, and the map to \(\mathbb Z\) still exists.
Use \(\bar B\times_{\bar K_j} I_j\) with the pulled-back action in this case.
The copy of \(I_j\) embeds equivariantly for \(K_j\) in either construction.

Use the disjoint union of these sets, two additional lines shifted by the homomorphism to \(\mathbb Z\), and countably many spare points.
Let \(u,v\) be the respective origins of the lines and \(u_{jl},v_{jl}\) the ordered pairs in comparison slot \(l\) of the finite stage.
As in C2620 choose free permutation generators \(d_l\) with
\[
           d_l(a^{-j}u,a^{-j}v)
                         =(a^{-j}u_{jl},a^{-j}v_{jl})\qquad(j\ge0).
\]
Distinct sources and disjoint target sets allow the extensions by the spare points.
Only finitely many slots are used, and one keeps just the orbit union of \(u,v\).
In the quotient case all permutations used for these free generators can be assigned on the quotient side, since no other relations on these generators are required.
Hence the whole action factors through the asserted quotient.
On the original side each copy of \(K_j\) is retained, and the subgroup generated by that copy and the lamp coordinates required by \(Y_j\) has the prescribed law.
This last assertion uses the embedding on the selected sites and their \(K_j\)-orbits, without needing any of the discarded orbits of spare sites.

### The interval matrix and its counts

The substitutions for the two kinds of symbols are
\[
 \begin{split}
       q_{ji}&=h_i (a^j b_i a^{-j})h_i^{-1}(a^j b_i^{-1}a^{-j}),\\
       r(u_{jl},v_{jl})&=(a^j d_l a^{-j})p(a^j d_l^{-1}a^{-j}).
 \end{split}
\]
The only change from [C2620 (2)](Yin_C_A2620_v1.md#common-positions-for-two-kinds-of-labels) is using the slot's own \(b_i\).
The transfer of the law uses ordinary right cosets for the original group inclusions.
Thus the [interval equations of C2620](Yin_C_A2620_v1.md#one-operator-on-the-intervals) apply with propagation by the same \(a\) at every position.
Indeed each varying operation is \(a^j b_i^{\pm1}a^{-j}\) or \(a^j d_l^{\pm1}a^{-j}\).
Separate variables for the operations give \(M_j=A_0+a^j D_0 a^{-j}\) with \(A_0,D_0\) fixed across \(j\), injectivity and \(b_{M_j}(s)\ge b_{Y_j}(s)\).
The comparison on two new independent lamp lines, with an infinite cyclic shift, cuts this system into finite intervals.
On an interval of \(j+1\) vertices elimination gives \(M_j\) on the final coordinate, also at \(j=0\).
The bounded graph retains that coordinate.
Summing the origin trace over the possible positions of the origin gives
\[
                        b_Z(s)\ge \sum_{j\ge0}2^{-j-2}b_{Y_j}(s).
\]
Here one can again make the new comparison conjugate to \(p\) by [a further free permutation](Yin_C_A2620_v1.md#returning-to-one-comparison), separate the variables and use the square with zero diagonal and the system and its adjoint off the diagonal.
These operations preserve injectivity and the lower estimate.
Use a separate variable on a comparison multiplication, so its defining equation contains \(-p\) on the input coordinate alone.
The coefficient sizes, numbers of operations and operator norms are bounded since the formal system is fixed.

Let \(c_0\) be the threshold constant in C3034 (2).
For \(t\ge c_0P_0\) take the least \(j\) with \(c_0P_j\ge t\).
Then \(P_j\) is between fixed positive multiples of \(t\) and \(2^{-j}=2^{j_0}P_j^{-10^{-10}}\).
This proves (1), even discarding the factor \(2^{j_0}\).
Integration in \(t\) proves the logarithmic assertion.

### Smooth input and remaining group operations

All the extra free permutations, the product with the independent line shift and the lamp groups have a projection to the earlier acting group with locally indicable kernel, by the retractions and extension argument of [C2795](Yin_C_A2795_v1.md#all-scales-at-once).
Thus the length at \(h=3\) pulls back by C3033.
The same reasoning applies to the signed permutations, the direct product with the infinite cyclic dilation group and the dyadic lamp group in [C2622](Yin_C_A2622_v1.md#operations-on-the-lamps).
At each added free group the quotient version of the action uses the very same signed or unsigned permutations.
The dilation commutes with them and the earlier quotient action.
The kernel of the projection to the acting group is abelian and torsion-free in each case.
The group generation and torsion assertions follow as in C2620 and C2622, using the bounded number of basis orbits and the dilation for dyadic coordinates.
The subgroup of length zero is locally indicable by (1) of C3033 on finite subsets in the terminal group and by extensions up the chain.

The [diagonal construction of C2622](Yin_C_A2622_v1.md#inserting-the-comparison-and-obtaining-a-single-diagonal-coefficient) only requires the injective system with the single comparison \(p\) between two independent basis elements.
All the hypotheses hold for either action.
Its bounded graph lifts give the same lower count even with the strengthened exponent in (1).
The coefficient and the individual abelian tests are unchanged, since they use the same six independent lamps and any further finite set of basis elements with their dyadic roots.
The new integral part \(A\) uses only a bounded number of products in the old ordinary labels and the added zero-length letters.
Use the bounded generating tuple above, spelling out any such products as words.
In particular the six lamps and the dilation can be included for the ordinary length in the weighted summability assertion.

Finally apply C3033 (2) and its marked limit assertion at \(h=3\).
For a substitution into the full matrix take the entire resulting expression, including its fixed finite words, before choosing \(c_X\).
The generators in those words have length at most one, so they meet the bound once \(j_0\) is sufficiently large.
This proves the stated scope for arbitrary rational substitutions.

## Current assessment

[Selected decision](#decision-reviewed-all-scales)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-02T06:15 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All scales on one group with a single charged generator, a divergent tail with one comparison or one smooth diagonal coefficient, rational tests, embedded data and both choices of the lamp action. |
| argument | [Argument](#argument) | The supremum of the retraction lengths, different free letters for the parameter slots, the two induced sets, the interval transfer and the smooth diagonal realization. |
| dependency | [C3034](Yin_C_A3034_v1.md#statement) | The finite systems, both actions, one distinguished time generator and recovery of optional data. |
| dependency | [C3033](Yin_C_A3033_v1.md#decision-reviewed-total-length) | List extension for disjoint slots, products and homomorphisms, the logarithmic estimates and the marked limits. |
| dependency | [C2620](Yin_C_A2620_v1.md#decision-reviewed-common-permutation-action) | Induced sites, the two substitutions, the interval system and a single comparison. |
| dependency | [C2622](Yin_C_A2622_v1.md#decision-reviewed-single-dyadic-coefficient) | The six lamps, polynomial tests, dyadic decay and the single diagonal coefficient. |
| dependency | [C2795](Yin_C_A2795_v1.md#decision-reviewed-whole-replacements) | The retractions of the acting groups, lamp and dilation extensions. |

### Decision reviewed-all-scales

| Field | Value |
| --- | --- |
| date | 2027-01-02T06:21 |
| status | proved |
| reason | R3029 checks the powers seen under each retraction, the embedding of the required site sets in both actions, the count at every large threshold and the two diagonal lifts. The comparison and smooth coefficient retain infinite support. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All scales on one group with a single charged generator, a divergent tail with one comparison or one smooth diagonal coefficient, rational tests, embedded data and both choices of the lamp action. |
| argument | [Argument](#argument) | The supremum of the retraction lengths, different free letters for the parameter slots, the two induced sets, the interval transfer and the smooth diagonal realization. |
| dependency | [C3034](Yin_C_A3034_v1.md#decision-reviewed-single-generator) | The finite systems, both actions, one distinguished time generator and recovery of optional data. |
| dependency | [C3033](Yin_C_A3033_v1.md#decision-reviewed-total-length) | List extension for disjoint slots, products and homomorphisms, the logarithmic estimates and the marked limits. |
| dependency | [C2620](Yin_C_A2620_v1.md#decision-reviewed-common-permutation-action) | Induced sites, the two substitutions, the interval system and a single comparison. |
| dependency | [C2622](Yin_C_A2622_v1.md#decision-reviewed-single-dyadic-coefficient) | The six lamps, polynomial tests, dyadic decay and the single diagonal coefficient. |
| dependency | [C2795](Yin_C_A2795_v1.md#decision-reviewed-whole-replacements) | The retractions of the acting groups, lamp and dilation extensions. |
| review | [R3029](../audits/reviews/Yin_R_A3029_v1.md#finding) | Independent review of the entire construction and its stated hypotheses, quantifiers and uniform estimates. |

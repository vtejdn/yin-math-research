---
author: Yin
---

# Almost invariant actions of a wreath product and the commutators at one site

For a permutational wreath product consider an action in which no point is fixed by all commutators of one lamp.
We bound the probability of return to a point by exposing the switches in one order and in the reverse order.
For shifts on a nonabelian free group this gives a uniform spectral gap, with no restriction on the relations between lamps in a point stabilizer beyond the indicated exclusion.

I obtained the estimate on 31 December 2026 UTC for Yin on S49 for A0006 v2 to test the use of [C2831](Yin_C_A2831_v1.md#cosets) on the [recursive group](Yin_C_A2833_v1.md#statement).
For the binary configuration calculation and the inverted orbit compare [Juschenko, Matte Bon, Monod and de la Salle, arXiv v1, Proposition 4.1, pp. 14–15](../literature/pdf/JMBMdlS18--arxiv-v1.pdf#page=14).
[Theorem 3.14 on p. 13](../literature/pdf/JMBMdlS18--arxiv-v1.pdf#page=13) treats actions formed from an action on finite subsets and compatible data on them.
Here the necessary condition will hold for arbitrary actions with the specified stabilizers.
We give the argument in full.

## Statement

### Actions and probabilities

Let a finitely generated group \(A\) act transitively on a nonempty set \(I\) on the left.
Take \(o\in I\), a finitely generated nonabelian group \(K\), and
\[
                            W=K^{(I)}\rtimes A .
\]
Here the base is the restricted direct sum with factors \(K_i\), and \(A\) acts by permuting the factors.
Consider any nonempty \(W\)-set \(X\) satisfying
\[
                 K_i'\not\subseteq\operatorname{Stab}_W(x)
                             \quad (i\in I,\ x\in X),                 \tag{1}
\]
where the prime is the commutator subgroup.

Take a finite symmetric generating set \(T\) of \(K\) containing the identity and write \(d=|T|\), \(\theta=(1-1/d)^{1/2}\).
Let \(\mu\) be a symmetric finitely supported generating probability on \(A\).
Let \(\lambda\) be uniform on \(T\) at \(o\), and write \(\nu=\lambda*\mu*\lambda\).
Write \(P\) for the corresponding average of the permutation operators on \(\ell^2(X)\).
With independent \(h_j\) of law \(\mu\) use
\[
         I_n=\{o,h_1o,h_1 h_2 o,\ldots,h_1\cdots h_n o\}.
\]
Then for \(n\ge1\)
\[
 \Pr_{\nu^{*n}}(g x=x)\ \le\ \mathbb E\,\theta^{|I_n|},
 \qquad
 \|P\|\ \le\ \limsup_{n\to\infty}
                \big(\mathbb E\,\theta^{|I_{2n}|}\big)^{1/(2n)}.      \tag{2}
\]
For \(A=\mathbb F(a,b)\) acting on itself and \(\mu\) uniform on the four standard generators and inverses,
\[
                     \|P\|\le (3\theta+\theta^{-1})/4<1 .            \tag{3}
\]

### Existence

Call an action amenable if there are finitely supported probability distributions on its set arbitrarily invariant in \(\ell^1\) for any prescribed finite set of group elements.
For extensive amenability of \(A\) on \(I\), require such distributions on finite subsets of \(I\), also giving probability arbitrarily close to one to containing any prescribed finite subset.
Equivalently in each definition one can ask for an invariant mean with the corresponding full mass constraints.

There exists an amenable \(W\)-action satisfying (1) if and only if

* the action of \(A\) on \(I\) is extensively amenable, and
* \(K\) admits an amenable action with no point fixed by \(K'\).

For the second condition it suffices to have a nonabelian finite quotient of \(K\).
The actions in this equivalence need not be transitive, except for the given action on \(I\).

## Argument

### Two orders on a product of lamp groups

Fix the moves \(h_1,\ldots,h_n\) in the product of \(n\) independent steps written from left to right.
Moving their permutation factors to the right leaves an element of the base supported on \(I_n\), followed by \(h_1\cdots h_n\).
Each visited site has at least one switch.
Condition also on every switch except one at each visited site.
The remaining base coordinates are independent, each uniform on \(a_i T b_i\) for some fixed \(a_i,b_i\in K\).

Let \(U\) be the product of the lamp groups indexed by \(I_n\).
To return to \(x\), the base tuple must belong to an empty set or a right coset \(H u\), with \(H=U\cap\operatorname{Stab}_W(x)\).
Indeed the ratio of two solutions, multiplying the first by the inverse of the second, fixes \(x\).
Order the visited sites.
Let \(B_i^+\) be the projection to \(i\) of the subgroup of \(H\) trivial at all earlier coordinates.
Let \(B_i^-\) use all later coordinates instead.
Elements from the two defining subgroups have commutators supported at most at \(i\).
If \(B_i^+=B_i^-=K\), such commutators would generate the whole \(K_i'\) inside \(H\), violating (1).

Consequently in one of the two orders at least \(|I_n|/2\) of the successive subgroups are proper.
Expose in that order.
For any prescribed prefix extendible to \(H u\), the possible next coordinates lie in a right coset of the corresponding subgroup, by taking the same ratio of two extensions.
A right coset of a proper subgroup cannot contain \(a_i T b_i\).
Indeed the ratios to \(a_i b_i\) generate \(K\).
Thus at each of the indicated coordinates the conditional probability of preserving extendibility is at most \(1-1/d\).
Multiplication of these bounds and averaging prove the first inequality of (2).

### From returns to actions

The operator \(P\) is self-adjoint by symmetry.
For each basis vector \(\delta_x\) its spectral measure has even moments equal to the return probabilities at the corresponding even times.
The bound in (2) forces this measure to be supported inside the indicated interval symmetric about zero, since positive mass at larger absolute values would violate the moment bound.
The outside spectral projection kills the entire basis, giving the norm assertion.

For the free group the prefix products form a walk from the identity on the four-regular tree, of final distance \(R_n\) from the identity.
Thus \(|I_n|\ge R_n+1\).
Off the identity the conditional expected multiplier of \(\theta^{R_n}\) is \((3\theta+\theta^{-1})/4\), and at the identity it is \(\theta\), which is smaller.
Iterating proves (3), since \(1/3<\theta<1\).

For completeness, the mean and probability formulations agree.
Almost invariant probabilities, directed by the finite tests and accuracy, give the desired mean by an ultralimit.
Conversely for any finite list of group elements take the convex set of lists of translation differences of finitely supported probabilities in \(\ell^1\), appending the probabilities of failing the finitely many containment tests if present.
If zero is outside the norm closure, strict separation gives a finite list of bounded real functions and real coefficients whose pairing with the lists is bounded below by a strictly positive constant.
Apply this to point masses and then take the hypothesized mean of that bounded function of the point.
Invariance and the full mass conditions give zero, a contradiction.

If \(X\) is amenable then \(\|P\|=1\).
Indeed the square roots of the probabilities are almost invariant unit vectors by \((\sqrt a-\sqrt b)^2\le |a-b|\) for nonnegative reals.
Conversely, for a symmetric finitely supported generating probability, norm one on the permutation representation implies amenability.
Taking absolute values of unit vectors can only increase the absolute value of the quadratic form, by nonnegativity of the matrix entries.
Thus there are nonnegative unit vectors with quadratic forms tending to one.
They may be taken finitely supported by approximation.
The weighted sum of squared displacements is twice the deficit of the form from one, so each generator in the support has displacement tending to zero.
Products give all group elements by the triangle inequality.
Squaring the vectors gives almost invariant probabilities by Cauchy–Schwarz.

### A binary comparison and the converse construction

Suppose \(X\) is amenable.
Restriction to \(K_o\) already gives the second condition by (1).
By (2) the even-time upper exponential rate there is one.
Choose an integer \(a\ge1\) with \(\theta^a\le1/2\).
Jensen's inequality gives
\[
           \mathbb E\,2^{-|I_n|}
                 \ \ge\ \mathbb E\,\theta^{a|I_n|}
                 \ \ge\ \big(\mathbb E\,\theta^{|I_n|}\big)^a .
\]
Thus the same upper exponential rate holds for the left side.

Use now \((\mathbb Z/2)^{(I)}\rtimes A\) acting on the finite subsets of \(I\) by toggling and translating.
Take the binary uniform switch at \(o\) and the same moves as before.
Its support after forming the switch-walk-switch probability generates the binary wreath product, since it includes each move, and comparing a switched and unswitched move gives the toggle at \(o\).
Transitivity gives the other toggles.
Conditional on the moves the final configuration from the empty set is independently uniform at every visited site and zero elsewhere.
Indeed the final permutation factor fixes the empty configuration and one uniform switch left per visited site suffices.
Hence the return probability is the left side of the last display.
The even moments on the empty configuration force norm one and therefore amenability.

In the resulting approximately invariant distributions on finite subsets, a specified site belongs to the random subset with probability arbitrarily close to \(1/2\), by testing its toggle.
Take the union of \(b\) independent samples.
For a fixed finite set of sites the probability of missing any one of them is at most the set size times \((3/4)^b\) if the initial approximation is accurate enough.
The \(\ell^1\) displacement under a group element of \(A\) increases by at most a factor \(b\), by a telescoping difference of product probabilities followed by the equivariant union map.
Choosing \(b\) and then the accuracy gives extensive amenability.

Conversely take an amenable \(K\)-set \(Z\) with no point fixed by \(K'\), and a default point of \(Z\).
Use the \(W\)-set of configurations in \(Z^I\) differing from that point at only finitely many sites, with \(A\) permuting and the lamps acting coordinatewise.
It satisfies (1) at every configuration.
For a finite test choose a random finite subset by extensive amenability, almost invariant under the required permutations and containing every required switch site with high probability.
At its sites sample independently from one finitely supported almost invariant probability on \(Z\) for the finite list of required lamp values, leaving the default elsewhere.
The sampling rule commutes with the permutations, so their displacements are bounded by those of the subset distribution.
For a lamp element the displacement on the event of containing its support is at most the sum of the individual displacements there by telescoping, and the complementary event costs at most twice its probability.
These bounds can be made arbitrarily small, and a permutation followed by lamps is handled by the triangle inequality.
This proves sufficiency.
A nonabelian finite quotient gives the required \(K\)-set by its regular action with the uniform distribution.

## Current assessment

[Selected decision](#decision-reviewed-wreath-action-test)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T22:35 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform return bound, spectral estimate for free shifts and characterization of the existence of an amenable action under the commutator exclusions. |
| argument | [Argument](#argument) | Forward and reverse conditioning on a product coset, even moments and passage between approximate invariance on arbitrary sets and on finite subsets. |
| support | [JMBMdlS18](../audits/literature/JMBMdlS18/readme.md#yin) | The binary return and inverted orbit comparison in Proposition 4.1 and the related induced action in Theorem 3.14. The proof here is self-contained. |
| support | [C2831](Yin_C_A2831_v1.md#decision-reviewed-almost-invariant-spans) | The purpose of testing almost invariant cosets. |
| support | [C2833](Yin_C_A2833_v1.md#decision-reviewed-recursive-tower) | The recursive wreath subgroup motivating the free group case. |

### Decision reviewed-wreath-action-test

| Field | Value |
| --- | --- |
| date | 2026-12-31T22:38 |
| status | proved |
| reason | I accept the proof. A coset constraint on the coordinates makes at least one of the opposite conditional projections proper at every site. One exposure order supplies the uniform bound. The comparison with binary switches and the construction of approximately invariant distributions establish the equivalence for arbitrary actions under the commutator exclusions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform return bound, spectral estimate for free shifts and characterization of the existence of an amenable action under the commutator exclusions. |
| argument | [Argument](#argument) | Forward and reverse conditioning on a product coset, even moments and passage between approximate invariance on arbitrary sets and on finite subsets. |
| support | [JMBMdlS18](../audits/literature/JMBMdlS18/readme.md#yin) | The binary return and inverted orbit comparison in Proposition 4.1 and the related induced action in Theorem 3.14. The proof here is self-contained. |
| support | [C2831](Yin_C_A2831_v1.md#decision-reviewed-almost-invariant-spans) | The purpose of testing almost invariant cosets. |
| support | [C2833](Yin_C_A2833_v1.md#decision-reviewed-recursive-tower) | The recursive wreath subgroup motivating the free group case. |
| review | [R2823](../audits/reviews/Yin_R_A2823_v1.md#finding) | Independent review of the finite product estimate, spectral bound and both directions, with background source comparisons outside the finding. |

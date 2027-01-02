---
author: Yin
---

# Linear inverse images come from translations on finitely many lines

For Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S117](../strategies/Yin_S_A0117.md#route), I followed the observation about shortest representatives in R3052 on 2 January 2027 UTC.
For a site with finitely many conjugates of its stabilizer, short inverse returns give a group quotient in which the image count can be tested.
This identifies the linear case and supplies a uniform quadratic lower bound in the other case.

## Statement

### A site with an infinite orbit

Let \(\Gamma=\langle a,b\rangle\) permute a set \(\Omega\), with \(M_N\) the set of words of length through \(N\) in \(a^{-1},b^{-1}\), including the identity.
For an infinite-orbit site \(v\), suppose its stabilizer \(\Gamma_v\) has \(p<\infty\) conjugates.
Let \(\Lambda\) be the kernel of the conjugation action on these \(p\) subgroups.
Set
\[
           b_0=[\Gamma:\Lambda]\le p!,\qquad
           Q_v=\Lambda/(\Lambda\cap\Gamma_v),\qquad
           d_0=2b_0-1 .
\]
This is an infinite group quotient since \(\Lambda\) normalizes \(\Gamma_v\).

If \(Q_v\) is virtually cyclic then
\[
                       N+1\le |M_N v|\le C_v(N+1).
\]
Otherwise for every integer \(N\ge0\), with \(n=\lfloor N/d_0\rfloor\), one has
\[
                        |M_N v|\ge (n+1)(n+2)/2 .                    \tag{1}
\]
In particular unboundedness of \(|M_N v|/(N+1)\) suffices for (1).

For any finite list of sites of the first kind, one common finite-index normal subgroup \(L\) of \(\Gamma\) acts on the union of their orbits by translations on finitely many copies of \(\mathbb Z\).
More precisely each \(L\)-orbit can be identified with \(\mathbb Z\) so \(g\in L\) acts by addition of \(\chi(g)\) for an epimorphism \(\chi:L\to\mathbb Z\) depending on the orbit.
The image of \(L\) on this union embeds into a product of at most \(\sum_v p_v\) infinite cyclic groups, using the conjugate counts of the listed sites.
For a nonempty list there exists a single inverse word in \(L\) acting by a nonzero translation on every one of these lines.

### A uniform logarithmic consequence

Apply this to the tested sites in C3057.
For its positive contraction, under just the hypotheses there and assuming that no tested site has virtually cyclic \(Q_v\), one has
\[
                \tau\mathbf1_{[0,e^{-t}]}(P)
                         \le C\exp(-c(\log t)^2)\qquad(t\ge1) .       \tag{2}
\]
The constants can depend only on \(s,m,k,w,b_0',d,\kappa\) of C3057, where \(b_0'\) denotes its coefficient tuple orbit bound.
There is no need to specify a lower growth function for the family.
In particular (2) and the uniform original conclusions of C3057 apply if no subgroup of index at most \(2(2s^2)!\) in \(\Gamma\) maps onto \(\mathbb Z\).

## Argument

### Positive products in a group quotient

Use the generating list in the proof of C2988 for \(\Lambda\) of index \(b_0\).
Its elements are inverse words of length through \(d_0\) lying in \(\Lambda\), and they generate \(\Lambda\) as a group.
Their images \(S\) generate \(Q_v\) as a group.
The action of \(Q_v\) on \(\Lambda v\) is regular because the point stabilizer within \(\Lambda\) is normal there.
In particular, writing \(S^{\le n}\) for all products of at most \(n\) letters of \(S\), we have
\[
                        |M_{d_0n}v|\ge |S^{\le n}| .                 \tag{3}
\]
The right hand side counts products without adding inverse letters to \(S\).

We prove that for any infinite group \(Q\) generated as a group by a finite set \(S\), either \(Q\) is virtually cyclic or \(|S^{\le n}|\ge(n+1)(n+2)/2\) for every \(n\).
The positive monoid is infinite, since a finite submonoid in a group is already a subgroup by taking powers.
Choose one shortest and then lexicographically first word for each element of this monoid, in a fixed order on \(S\).
Their language \(W\) is closed under contiguous factors.
Indeed replacing any factor by a shorter representative, or a lexicographically earlier one of the same length, would improve the whole representative.

Use [factor complexity in CN09, arXiv v5, Section 1](../audits/literature/CN09/Yin_U001.md#factor-count).
Since \(W\) is closed under factors, its complexity \(p_W(i)\) is precisely the number of chosen representatives of length \(i\).
I use the [Ehrenfeucht–Rozenberg gap as proved in CN09, Theorem 1, p. 2](../audits/literature/CN09/Yin_U001.md#the-gap-and-the-proof-on-the-factor-sets), with the factor-set reading of Lemma 2 checked there.
This is the finite alphabet case for an arbitrary language, and the proof applies to our factorial \(W\).
If \(p_W\) is unbounded, its value at every \(i\) is at least \(i+1\).
Summing through \(n\) proves the required bound.

Suppose \(p_W\) is bounded.
Then \(|S^{\le n}|=O(n+1)\).
Build a one-sided infinite word with all prefixes in \(W\), starting with the empty word and repeatedly extending by one letter that leaves extensions of unbounded length possible.
The finite alphabet ensures such a choice at each step.
Its factors belong to \(W\), so its complexity is bounded and it is eventually periodic by the one-sided criterion in the same source check.
Let \(y\in Q\) be the value of one nonempty period word of length \(l\).
It has infinite order, since sufficiently long prefixes include arbitrarily many copies of that period and are shortest.
A power equal to the identity could be deleted.

If \(\langle y\rangle\) had infinite index in \(Q\), products in \(S^{\le k}\) would reach at least \(k+1\) different left cosets of \(\langle y\rangle\).
Indeed stagnation at one step would give a finite set of cosets invariant under left multiplication by \(S\), hence by the group, contradicting transitivity on an infinite set.
Take one such representative \(x\) on each of \(k+1\) cosets.
Then all \(x y^j\) for these \(x\) and \(0\le j\le k\) are different.
They can be written with at most \((1+l)k\) positive letters, contradicting linear growth.
Thus \(Q\) is virtually cyclic.
Together with (3), this proves (1).

The [observation in R3052](../audits/reviews/Yin_R_A3052_v1.md#qualification-on-growth) used the union of the representative languages of points with different stabilizers.
Here working first on the quotient gives a single language and an actual cyclic subgroup.
The [two covering functions of GMT24](../audits/literature/GMT24/Yin_U001.md#coset-covering-functions) concern symmetric balls.
Neither a change to a symmetric generating set in (3) nor a lower bound for covers by arbitrary cosets is needed.

### Finitely many lines

Now let \(Q_v\) be virtually cyclic.
For every point \(w\in\Gamma v\), the subgroup \(\Lambda\) is the same and \(Q_w\) is isomorphic to \(Q_v\) by conjugation.
In each \(Q_w\) choose an infinite cyclic subgroup of finite index.
Only \(p\) choices are needed, one for each distinct stabilizer.
The preimages in \(\Lambda\) are of finite index in \(\Gamma\).
For a finite list of sites of this kind, take the intersection of all such preimages and then its normal core \(L\) in \(\Gamma\).
The index is finite, by the finite permutation action on the cosets.
At each point \(w\), the image of \(L\) in \(Q_w\) is a finite-index subgroup contained in the chosen cyclic group.
It is therefore infinite cyclic.
The kernel of this action at \(w\) is \(L\cap\Gamma_w\), normal in \(L\).
Identifying the \(L\)-orbit with this cyclic quotient yields the asserted epimorphism and translation action.
Each \(\Gamma\)-orbit splits into only finitely many \(L\)-orbits by finite index.
On all orbits with the same stabilizer in \(\Gamma\) one may choose the same map to \(\mathbb Z\).
The common kernel of the maps is exactly the kernel of the action of \(L\) on the union, proving the product assertion.

Choose a finite list of inverse words generating \(L\) as a group, again by C2988.
Take their product in a fixed order with nonnegative integer exponents.
Every displacement is a nonzero linear form in these exponents, since its values on the generators cannot all be zero.
If there are \(r\) forms in \(k\) variables, each one vanishes on at most \((r+1)^{k-1}\) points of \(\{0,\ldots,r\}^k\) by fixing all but one variable.
The union does not cover this box, giving the single inverse word.

For the upper bound on the number of images, take the construction with one initial site \(v\).
Choose representatives \(r_x\) of the left cosets of \(L\), using the identity at \(L\).
Read the inverse letters in application order.
Multiplication on the left by a letter \(s\) changes \(r_x u\) with \(u\in L\) to \(r_{sx}(r_{sx}^{-1}s r_x)u\).
The displacement at the initial \(L\)-orbit is therefore the sum of at most \(N\) displacements from a fixed finite set, before applying the final representative.
Each representative contributes at most \(O_v(N+1)\) possible images.
The lower bound \(N+1\) follows as in the coset argument above from transitivity and infinitude.

### The index and the uniform bound

For an infinite virtually cyclic \(Q_v\), take a normal infinite cyclic subgroup \(C=\langle t\rangle\) of finite index by the core argument in C289.
The centralizer \(Q'\) of \(t\) has index at most two, by the action on \(C\).
To see that \(Q'\) maps onto \(\mathbb Z\), take representatives \(r_x\) for \(Q'/C\) and define integers \(e(g,x)\) by
\[
                        g r_x=r_{gx}t^{e(g,x)} .
\]
Then \(e(gh,x)=e(g,hx)+e(h,x)\).
Thus \(g\mapsto\sum_x e(g,x)\) is a homomorphism, nonzero since at \(t\) each summand is one.
Its image is infinite cyclic.
Pulling \(Q'\) back to \(\Lambda\) gives a subgroup of index at most \(2b_0\) in \(\Gamma\) mapping onto \(\mathbb Z\).

For every tested site of C3057, \(p\le2s^2\).
Consequently \(d_0\le2(2s^2)!-1\).
In the absence of the virtually cyclic case, (1) gives a uniform positive multiple of \(N^2\) in the minimum defining \(g(N)\) there, since the cap \(2^N\) also has such a bound.
The same is true with no tested sites.
Substituting in C3057 (1) proves (2), enlarging the constant over a bounded initial interval.
The hypotheses for all its conclusions on the original Gram then hold with one lower function depending only on \(s\).
The index bound just proved excludes every virtually cyclic case under the last condition.

## Current assessment

[Selected decision](#decision-reviewed-lines)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-02T09:09 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A quadratic lower bound from inverse letters unless the stabilizer quotient is virtually cyclic, a simultaneous description by translations in the linear case, and the uniform consequence for the logarithmic cut. |
| argument | [Argument](#argument) | Short returns for the permutation kernel, the gap for a language of representatives, counting powers in cosets, the common finite-index subgroup and a displacement homomorphism. |
| dependency | [C2988](Yin_C_A2988_v1.md#decision-reviewed-orbit-rows) | Generating the subgroup by inverse words at a bounded return length. |
| dependency | [CN09, Theorem 1 and one-sided criterion](../audits/literature/CN09/Yin_U001.md#the-gap-and-the-proof-on-the-factor-sets) | Factor complexity dichotomy, arXiv v5 pp. 2–3 and proof checked on pp. 4–7, and eventual periodicity for a one-sided word with bounded complexity. |
| dependency | [C3057](Yin_C_A3057_v1.md#decision-reviewed-superlinear) | Tested sites, count of inverse images, logarithmic estimate (1) and consequences for original matrices. |
| support | [C289](Yin_C_A0289_v1.md#decision-peripheral-fillings-and-survival-of-a-sixth-power) | Normal infinite cyclic subgroup by taking the finite-index core. |
| support | [R3052](../audits/reviews/Yin_R_A3052_v1.md#qualification-on-growth) | Observation on the words of shortest representatives at the finitely many stabilizers. |
| support | [GMT24, Section 1](../audits/literature/GMT24/Yin_U001.md#coset-covering-functions) | Difference from the coset covering functions on symmetric balls. |

### Decision reviewed-lines

| Field | Value |
| --- | --- |
| date | 2027-01-02T09:14 |
| status | proved |
| reason | Short returns identify a genuine group quotient at each site. Its positive representatives have either bounded complexity with a periodic ray or enough factors for the quadratic bound. R3055 verifies the language argument, the joint translation description and the uniform estimate, including the case of no tested sites. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A quadratic lower bound from inverse letters unless the stabilizer quotient is virtually cyclic, a simultaneous description by translations in the linear case, and the uniform consequence for the logarithmic cut. |
| argument | [Argument](#argument) | Short returns for the permutation kernel, the gap for a language of representatives, counting powers in cosets, the common finite-index subgroup and a displacement homomorphism. |
| dependency | [C2988](Yin_C_A2988_v1.md#decision-reviewed-orbit-rows) | Generating the subgroup by inverse words at a bounded return length. |
| dependency | [CN09, Theorem 1 and one-sided criterion](../audits/literature/CN09/Yin_U001.md#the-gap-and-the-proof-on-the-factor-sets) | Factor complexity dichotomy, arXiv v5 pp. 2–3 and proof checked on pp. 4–7, and eventual periodicity for a one-sided word with bounded complexity. |
| dependency | [C3057](Yin_C_A3057_v1.md#decision-reviewed-superlinear) | Tested sites, count of inverse images, logarithmic estimate (1) and consequences for original matrices. |
| support | [C289](Yin_C_A0289_v1.md#decision-peripheral-fillings-and-survival-of-a-sixth-power) | Normal infinite cyclic subgroup by taking the finite-index core. |
| support | [R3052](../audits/reviews/Yin_R_A3052_v1.md#qualification-on-growth) | Observation on the words of shortest representatives at the finitely many stabilizers. |
| support | [GMT24, Section 1](../audits/literature/GMT24/Yin_U001.md#coset-covering-functions) | Difference from the coset covering functions on symmetric balls. |
| review | [R3055](../audits/reviews/Yin_R_A3055_v1.md#finding) | Independent review of the directed growth dichotomy, finite-index conclusions, spectral application and factor complexity source. |

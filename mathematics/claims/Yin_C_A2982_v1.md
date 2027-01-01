---
author: Yin
---

# Moving coordinates on permutation sets with infinite stabilizers

On 1 January 2027 UTC for Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S117](../strategies/Yin_S_A0117.md#next-discriminating-step-and-decision-conditions), I replaced the regular shifts of [C2979](Yin_C_A2979_v1.md#moving-coordinates) by arbitrary permutations of sites.
When a few sites determine an image up to finitely many choices, one can count high moments by selecting a different site for each translated function.

## Statement

### Singular mass on one orbit

Let \(\Gamma\) act on a set \(\Omega\) by permutations.
Let \(B_0\) be a group with a finite-valued symmetric subadditive length \(\ell\), zero exactly at the identity.
Take any \(\Gamma\)-invariant subgroup
\[
           D\le\{f:\Omega\to B_0:\ell(f(u))\to0
                                           \text{ off finite sets}\}
\]
under pointwise multiplication, with \((\gamma f)(u)=f(\gamma^{-1}u)\).
Let a group \(J\) act on \(D\) by automorphisms commuting with \(\Gamma\).
On the discrete group \(G=D\rtimes J\) let \(\Gamma\) act as above on \(D\) and fix \(J\).

Fix \(x=(f,j)\) of infinite orbit.
Assume there is a finite set \(E\subseteq\{u:f(u)\ne e\}\) such that the pointwise stabilizer \(\Gamma_E\) has finite orbit on \(f\).
For \(n\) distinct \(y_i\in\Gamma x\), phases \(|z_i|=1\) and \(Z=n^{-1}\sum_i z_i y_i\), for each \(\delta>0\) and \(A>0\) we have
\[
             \tau_G\mathbf1_{(\delta,\infty)}(|Z|)
                                      \le C_{x,\delta,A} n^{-A}.      \tag{1}
\]
If also \(\#\{u:\ell(f(u))\ge v\}\le C v^{-p}\) for \(0<v\le1\) and some \(p\ge0\), the right hand side can be replaced by \(C'\exp(-c n^\epsilon)\) with \(C',c,\epsilon>0\) independent of the images and phases.
No condition on indices of stabilizers is needed for either estimate.

### Application to moving Gram matrices

Now suppose \(\Gamma=\langle a,b\rangle\) and for each finite \(E\subseteq\Omega\) the pointwise stabilizer \(H=\Gamma_E\) satisfies
\[
       [H:H\cap H']<\infty\quad\Longrightarrow\quad
          [H':H\cap H']=[H:H\cap H']\qquad(H'=\gamma H\gamma^{-1}).   \tag{2}
\]
Use [C2980 v2's subgroup \(K\), positions \(g_i\), coefficients and ratios \(S\)](Yin_C_A2980_v2.md#two-tests-on-the-ratios) in this \(G\).
Require the finite set condition on \(f\) just for the ratios \(x=(f,j)\in S\).

* For the normalized contraction satisfying [C2980 v2 (3)–(4)](Yin_C_A2980_v2.md#the-spectral-estimate), \(P\) is injective and every positive moment of \(-\log P\) is finite.
  If the level set bound above also holds for each such \(f\), one has the stretched exponential estimate in C2980 v2 (6).
* In the [injective product identity C2980 v2 (7)](Yin_C_A2980_v2.md#an-exact-identity-and-the-widths-of-its-factors), necessarily \(\eta=d\), where \(\eta\) is the loss of the product of polar partial isometries \(W_UW_V^*\).
  Thus the identity is impossible for \(k\)-square factors \(U,V\), or for rectangular factors with common initial projection.
  The presentation \(A\) can be rectangular.

For a restricted direct sum of lamps the finite set and level set conditions hold automatically.
No torsion hypothesis is needed, and \(G\) is torsion-free if \(B_0\) and \(J\) are torsion-free.

### Examples of site actions

The application includes the following actions and groups of functions, with any commuting \(J\) as above.

1. Use a disjoint union of regular actions on quotients \(\Gamma/N_i\) by normal subgroups, with functions supported on finitely many components and decaying off finite sets.
   The kernels may differ and may have infinite index and infinite order.
2. On the left cosets of \(\langle a\rangle\) in the free group \(\Gamma=\langle a,b\rangle\), use all functions of finite support.
3. There is a two-generator action on an infinite transitive set with infinite stabilizers where the common finite index in (2) for singleton sets is unbounded.
   In this example one can even use all functions decaying off finite sets that have finite orbit under a fixed point stabilizer.

## Argument

### Choosing a site for each image

The group of functions in the statement is closed under products and inverses by the length assumptions.
The torsion assertion follows by projection to \(J\) and then by evaluation at each site.
Use \(0<\delta<1\), since \(\|Z\|\le1\).
Choose \(\gamma_i\in\Gamma\) with \(y_i=(\gamma_i f,j)\).
Write \(q=|E|\), which is positive since \(f\) has infinite orbit.
For any prescribed tuple \((\gamma_i u)_{u\in E}\) there are at most \(b_0=|\Gamma_E f|\) possible indices \(i\), since two elements with the same tuple differ on the right by an element of \(\Gamma_E\).

Put \(\alpha=1/(2q)\).
For a given \(u\in E\) there are at most \(n^\alpha\) sites occurring more than \(n^{1-\alpha}\) times as \(\gamma_i u\).
Thus at most \(b_0 n^{1/2}\) indices have this high multiplicity for **every** \(u\in E\).
Discard those indices, and for each remaining \(i\) choose a site \(u_i\in E\) where the multiplicity is at most \(n^{1-\alpha}\).
For each \(v\in\Omega\) we have
\[
                \#\{i:\gamma_i u_i=v\}\le q n^{1-\alpha}.           \tag{3}
\]
Denote by \(Z_1\) the remaining sum, still divided by \(n\).
For large \(n\), \(\|Z-Z_1\|\le b_0 n^{-1/2}\le\delta/2\), whence
\[
         \tau_G\mathbf1_{(\delta,\infty)}(|Z|)
                     \le \tau_G\mathbf1_{(\delta/2,\infty)}(|Z_1|).
\]
Indeed the projection on the right is injective on the range of the projection on the left by the norm estimate.
Apply the trace to the initial and final projections of the polar part of their product.

### Counting a high moment

Let \(\lambda=\min_{u\in E}\ell(f(u))>0\).
For an integer \(h\ge1\) put \(A_h=\{u:\ell(f(u))\ge\lambda/(4h)\}\).
It is finite and contains \(E\).
In \(\tau_G((Z_1^*Z_1)^h)\), a contributing tuple of \(2h\) indices requires the alternating product of the corresponding functions, starting with an inverse, to be the identity.
Indeed each adjacent pair in the group product gives that pair of functions acted upon by \(j^{-1}\), which factors out of the entire product.
Each scalar phase product has modulus one.

At every position with index \(i\), some other position with index \(l\) must satisfy
\[
                         \gamma_i u_i\in\gamma_l A_h .               \tag{4}
\]
Otherwise at \(\gamma_i u_i\) the length of the entry from this position is at least \(\lambda\), while the sum of the lengths from the other positions is less than \((2h-1)\lambda/(4h)\).
Solving the identity for this one entry contradicts symmetry and subadditivity.
This works for repeated indices as well, since it is the positions that must be different.

Choose one arrow from each position to a different position witnessing (4).
There are at most \((2h)^{2h}\) choices of arrows.
Following the unique outgoing arrow in a finite component enters a cycle, and adjacent vertices enter the same cycle.
Thus deleting one predetermined arrow per cycle gives directed trees pointing to their roots.
There are at most \(h\) roots because cycles have length at least two.
Given a parent's index \(l\), a child's index \(i\) has at most \(q|A_h|n^{1-\alpha}\) choices by (3)–(4).
Each root has at most \(n\) choices.
Consequently whenever \(q|A_h|n^{-\alpha}\le1\),
\[
 \tau_G\mathbf1_{(\delta/2,\infty)}(|Z_1|)
   \le (2/\delta)^{2h}\tau_G((Z_1^* Z_1)^h)
   \le \left(16\delta^{-2}h^2 q|A_h| n^{-\alpha}\right)^h .          \tag{5}
\]
Indeed after division by \(n^{2h}\) at least \(h\) nonroot choices contribute the saving \(q|A_h|n^{-\alpha}\).
For any \(A\) fix \(h>A/\alpha\) and enlarge the constant for small \(n\).
This gives (1).
Under the extra level set bound, \(|A_h|\le C_0 h^p\), after allowing for the finitely many initial \(h\).
Choose \(h=\lfloor n^{\alpha/(2(p+2))}\rfloor\).
The base in (5) tends to zero, giving the stretched exponential estimate.

### Applying the two stabilizer tests

For \(x=(f,j)\) as above, \(\operatorname{Stab}(x)\) is commensurable with \(\Gamma_E\).
One direction is exactly the finite orbit condition on \(f\).
For the other, any element fixing \(f\) maps \(E\) into the finite set where \(\ell(f)\ge\lambda\).
Its orbit on the ordered tuple of sites in \(E\) is therefore finite.
Finite intersections preserve commensurability since the index of the intersection of several finite-index subgroups is at most the product of their indices.
Thus for any subset of \(S\) its pointwise stabilizer is commensurable with the pointwise stabilizer of the union of the associated finite sets of sites.
By [C2980 v2's index calculation](Yin_C_A2980_v2.md#subgroups-and-the-order-for-the-induction), (2) passes to all these stabilizers.

Now apply [C2981 v2 (1)–(2)](Yin_C_A2981_v2.md#bound-in-terms-of-the-size-of-a-set-of-images) with arbitrarily large powers, taking the maximum constant over the finite list.
This gives the normalized assertion, including the gap case of rank zero.
For the extra level set hypothesis apply C2980 v2 directly, using a common positive exponent for the finite list.
In the exact identity, [C2980 v2 (7a)](Yin_C_A2980_v2.md#loss-from-two-rectangular-factors) gives \(\eta\le d\).
If \(\eta<d\), (1) at threshold \(\delta/2\) for the value of \(\delta\) in C2980 v2 contradicts [C2981 v2 (3)](Yin_C_A2981_v2.md#a-necessary-condition-at-every-size).
For empty \(S\) the rank zero case already excludes \(\eta<d\).

### Checking the actions

For finite support take \(E\) to be the support itself, with \(p=0\) in the level set bound.
In example 1 all pointwise stabilizers are normal.
For each nonzero component of \(f\) choose a single site in its support.
The pointwise stabilizer of the resulting finite set acts trivially on every such component.
In example 2 two different sites have stabilizers with trivial intersection.
Indeed for \(w\notin\langle a\rangle\), removing initial and terminal powers of \(a\) from \(w\) leaves a reduced word starting and ending with a letter \(b^{\pm1}\).
Thus \(w a^h w^{-1}\notin\langle a\rangle\) for \(h\ne0\).
The pointwise stabilizer of a finite set is the whole group, an infinite cyclic conjugate or the trivial group, and (2) follows.

For example 3 take
\[
  \Gamma=\left(\bigoplus_{i\in\mathbb Z} S_3\right)\rtimes\langle t\rangle,
    \qquad t:i\mapsto i+1 ,
  \qquad
  H=\bigoplus_{i<0}\langle(12)\rangle
                    \ \oplus\!\bigoplus_{i\ge0}\langle(23)\rangle .
\]
Use the left action on \(\Gamma/H\).
The group \(\Gamma\) is generated by \(t\) and the element having \((12)\) at zero, \((123)\) at one and identity elsewhere.
Cubing the latter isolates \((12)\) and taking its fourth power isolates \((123)\).
Shifts give both generators of \(S_3\) at each site.
Every conjugate of \(H\) is the direct sum of groups of order two differing from the original groups at only finitely many sites, by the form of the shift and finite support in the base.
For each changed group the intersection at that site is trivial, giving a factor two to each index.
Thus (2) holds for \(H\), with both indices \(2^n\) for \(t^nHt^{-n}\), \(n\ge1\).
Every nonempty finite set of sites has pointwise stabilizer commensurable with \(H\), so (2) follows for all finite sets as above.
The action is transitive and has infinitely many sites since the powers of \(t\) represent different cosets.

All functions decaying off finite sets and having finite \(H\)-orbit form a subgroup.
It is \(\Gamma\)-invariant since conjugates of \(H\) are commensurable with \(H\), and a finite orbit remains finite on replacing the acting subgroup by a commensurable one.
Every such nonidentity function admits a singleton \(E\) chosen at any site of its support, again by commensurability.
This supplies the last assertion.

## Current assessment

[Selected decision](#decision-reviewed-permutations)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-01T23:31 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Singular mass for averages over arbitrary distinct images of functions on permutation sets, application to moving Gram matrices and examples including unbounded common indices. |
| argument | [Argument](#argument) | Choose a site of low multiplicity for each retained translate, count directed forests in all even moments, and transfer the stabilizer test by commensurability. |
| dependency | [C2980 v2](Yin_C_A2980_v2.md#statement) | Index transfer, the stretched exponential spectral estimate and the polar loss in (7a). |
| dependency | [C2981 v2](Yin_C_A2981_v2.md#statement) | The inverse estimate, all moment consequences and necessity of a detectable singular mass under a positive remaining loss. |
| support | [C2979](Yin_C_A2979_v1.md#decision-reviewed-actual-action) | Preceding four-term estimate for the regular shift. |

### Decision reviewed-permutations

| Field | Value |
| --- | --- |
| date | 2027-01-01T23:35 |
| status | proved |
| reason | An individually chosen site bounds the number of repeated entries at each position in a directed forest. Finite level sets suffice for every fixed moment. Commensurability gives the required index condition even when the common indices are unbounded. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Singular mass for averages over arbitrary distinct images of functions on permutation sets, application to moving Gram matrices and examples including unbounded common indices. |
| argument | [Argument](#argument) | Choose a site of low multiplicity for each retained translate, count directed forests in all even moments, and transfer the stabilizer test by commensurability. |
| dependency | [C2980 v2](Yin_C_A2980_v2.md#decision-reviewed-coset-count) | Index transfer, the stretched exponential spectral estimate and the polar loss in (7a). |
| dependency | [C2981 v2](Yin_C_A2981_v2.md#decision-reviewed-inverse-mass) | The inverse estimate, all moment consequences and necessity of a detectable singular mass under a positive remaining loss. |
| support | [C2979](Yin_C_A2979_v1.md#decision-reviewed-actual-action) | Preceding four-term estimate for the regular shift. |
| review | [R2973](../audits/reviews/Yin_R_A2973_v1.md#finding) | Independent review of all statements and proofs, both rates, the spectral and product applications and all three examples. |

The scope of [R2973](../audits/reviews/Yin_R_A2973_v1.md#examples-and-source-scope) concerns the present obstruction only.
The [unrestricted class already has a negative answer](../tasks/Yin_T_A0006_v2.md#individual-divergence-on-general-groups).

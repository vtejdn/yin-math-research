---
author: Yin
---

# Uniform tails from growth at the sites with few conjugate stabilizers

On 2 January 2027 UTC along [S117](../strategies/Yin_S_A0117.md#next-discriminating-step-and-decision-conditions) for Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract), I tested [C2996](Yin_C_A2996_v1.md#two-cuts-and-a-distribution-on-words) on the noncentral coordinates remaining after displacement.
This gives a bound for varying actions without assuming that every acting element is an inverse word.

## Statement

### A condition on the original positions

Use [C2995's setting](Yin_C_A2995_v1.md#shifts-and-the-normalized-matrix), **dropping** the hypothesis that the inverse letters generate \(\Gamma\) as a monoid.
Thus \(\Gamma=\langle a,b\rangle\) permutes \(\Omega\), acts by shifting the factors of \(\bigoplus_\Omega B_0\) and fixes \(J\) in
\[
                  G=\left(\bigoplus_\Omega B_0\right)\rtimes J .
\]
The action of \(J\) on the base commutes with the shifts and \(Z(B_0)\) is torsion-free.
No other restrictions on the lamps or the additional action are imposed.
Take \(m\) distinct positions \(g_i\) supported on the sites \(\Omega_i\) of infinite orbit, and \(s\ge1\) bounding the size of the union \(F\) of their supports.
Write \(M_n\) for the set of elements represented by words of length at most \(n\) in \(a^{-1},b^{-1}\), including the empty word.

Only test those \(v\in F\) with both properties below.

* For some \(i,j\), the value of \(g_i g_j^{-1}\) at \(v\) is noncentral in \(B_0\).
* The number of conjugates of the stabilizer \(\Gamma_v\) is at most \(2s^2\).

Assume that for fixed \(c_0>0,\ n_0\ge1\), one of the following bounds holds at all tested sites for all integers \(n\ge n_0\),
\[
 \begin{array}{ll}
  |M_n v|\ge c_0 n^\lambda, & \lambda>8s(m-1),                       \\[2pt]
  |M_n v|\ge c_0 e^{\lambda n}, & \lambda>0.
 \end{array}                                                         \tag{1}
\]
When there are no tested sites one may use the second line.

### The bounds

Let \(K\) be the finite-orbit subgroup of \(G\).
Take the same normalized hypotheses as in C2995, with
\[
           P=BB^*\le I_k,\qquad B=\sum_i B_i g_i,\qquad
                  B_i\in M_{k,w}(\mathcal N(K)).
\]
These include the finite tuple orbit, the quadratic inequality with \(d\ge0\), and the inverse word average with lower bound \(\beta>0\).
With normalized regular trace \(\tau=\mathrm t/k\), \(P\) is injective and
\[
                      \tau((-\log P)^q)\le C_q
                                    \quad\text{for every }q>0.        \tag{2}
\]
Under the second line of (1) we have in addition
\[
          \tau\mathbf1_{[0,e^{-t}]}(P)\le C e^{-c t^\epsilon}
                    \quad(t\ge1),\qquad C,c,\epsilon>0.               \tag{3}
\]
These estimates are uniform for the parameters in (1), \(s,m,k,w,d,\beta\), the order in (2), and upper bounds on the tuple orbit size and the maximum length in the average.
In particular the sites and the marked action can vary.

For the [original forms of C2995](Yin_C_A2995_v1.md#original-matrices), take the same positions and either line of (1), finite tuple orbit and the quadratic inequality for \(X=AA^*\).
Then the conclusions there about kernels, moments, the relative loss and the scaled identity all hold, with a bound on the loss independent of the action at the same parameters, omitting \(\beta\), the length and the moment order.
In particular if all site orbits are infinite and \(J\) is sofic, for square integral \(A\) we obtain a finite lower bound on \(\mathcal P_G(A)\) at fixed \(s,k,d\), a bound on the coefficient sum and common data in (1) for the occupied positions.
There is no assertion that the number of sites or the growth assumptions follow from the coefficient sum.

## Argument

### Displacement before testing growth

As in the [first restriction in C2995](Yin_C_A2995_v1.md#keeping-the-centers-on-the-sites-with-infinitely-many-conjugate-stabilizers), record for a group element the stabilizers at sites of noncentral values.
This time record **only** those on \(\Omega_i\).
The resulting map still has the product, inverse and equivariance properties in [C2983 (7)](Yin_C_A2983_v1.md#how-to-choose-the-word), by intersection with an invariant set.
Every element of \(K\) has empty record.

First restrict to the subgroup whose recorded stabilizers all have at most \(2s^2\) conjugates.
There are at most \(s\) exceptional stabilizers from the support of \(P\), since the coefficient factors are over \(K\).
Apply the second orbit size bound in C2983 after (7), with the number of exceptional stabilizers at most \(s\) and every exceptional orbit of size greater than \(2s^2\).
The word length is at most \(144s^4\).
The restricted operator has the same kernel and quadratic inequality.
The [two-cut comparison of C2983](Yin_C_A2983_v1.md#two-cuts-and-the-kernel) transfers both (2) and (3) from the restriction with uniform changes of constants.

Use [C2995's block construction](Yin_C_A2995_v1.md#keeping-the-centers-on-the-sites-with-infinitely-many-conjugate-stabilizers) with this subgroup.
Every new position is a ratio of two original positions and the same diagonal \(E_K P\) gives the same inverse word average.
The new positions are supported on \(F\), and their values can be noncentral only at tested sites.
In particular this last property holds for the ratios of the new positions, since a product of central values is central.
There are \(m'\le m\) new positions with coefficients of width \(w'\le mw\), and the new tuple orbit size is bounded by the old one.
Write \(P\) for the restriction for the rest of the normalized proof and \(g'_i\) for its positions.

### The part with central entries on all infinite orbits

Let \(G_c\) be the subgroup with empty record.
It contains \(K\) and is invariant under \(\Gamma\).
Group the \(g'_i\) by right \(G_c\)-cosets, giving a partition \(\Pi\).
Then \(Y=E_{G_c}P=P_\Pi\) in the notation of C2996.
By common compression it satisfies the quadratic inequality, and \(E_K Y=E_K P\).
The block construction gives positions \(q_i\) for \(Y\) which are distinct functions with values in \(Z(B_0)\), supported on \(F\).
Write
\[
           Y=\left(\sum_{i=1}^{r_0} D_i q_i\right)
             \left(\sum_{i=1}^{r_0} D_i q_i\right)^* ,
               \qquad r_0\le m,\quad w_0\le m^2 w
\]
with \(w_0\) the width of the coefficients.
The coefficient tuple orbit is still bounded by the initial one.
By the [initial inverse word estimate of C2980 v2](Yin_C_A2980_v2.md#the-induction-and-its-first-step), or its unit vector version in [C2987 (6)](Yin_C_A2987_v1.md#a-positive-lower-bound-after-normalization),
\[
                \sum_i D_i D_i^*=E_K Y\ge
                  \beta_* I_k,\qquad
       \beta_*=\exp(-2^l(\log(1/\beta)+2d)),                           \tag{4}
\]
where \(l\) bounds the lengths in the average.

We claim even an exponential bound in \(t\) for the cut of \(Y\).
First choose \(r_0\) inverse words \(h_j\) fixing the tuple of \(D_i\), with pairwise disjoint \(h_j F\), allowing empty sets.
Let \(b_*\) bound the tuple orbit size.
From each tuple value choose one correcting inverse word of length at most \(b_*-1\) returning to the original tuple.
They exist by the finite permutation action, and we may use the empty word at the original tuple.
Let \(\mathcal R\) be their list.

Start with \(h_1=e\).
At step \(j\) choose an inverse word \(u\) with
\[
                    u F\cap\bigcup_{z\in\mathcal R,\,i<j}
                                              z^{-1}h_i F=\varnothing .
\]
This avoids at most \(b_*m s^2\) left cosets of infinite-index stabilizers, since all sites in \(F\) have infinite orbit.
The [inverse word avoidance argument of C2983](Yin_C_A2983_v1.md#an-inverse-word-avoiding-finitely-many-cosets) gives length at most \(36(b_*m s^2)^2\).
Use \(h_j=zu\) with the appropriate correcting word.
Thus all lengths are bounded by \(l_0=36(b_*m s^2)^2+b_*-1\).

For
\[
                    M=(h_j(q_i^{-1}))_{j,i}
\]
the argument of [C2995 (5)](Yin_C_A2995_v1.md#rows-over-the-center-of-the-base) applies directly.
Two different determinant terms differ on one of the disjoint sets \(h_jF\) since the \(q_i\) are distinct.
The entries lie in a torsion-free abelian subgroup.
Thus for \(0<\delta\le1\) the summed trace of the lower cut of \(|M|\) is at most \(A_0\delta^\nu\), with positive constants depending only on the number of positions.
This includes a unitary single entry.

For \(Q=\mathbf1_{[0,e^{-t}]}(Y)\), stack \(D_i^*Q\) in a column \(V\).
As in [C2995 (6)–(7)](Yin_C_A2995_v1.md#testing-all-rows-on-a-single-cut),
\[
 \beta_* \tau Q\le\|V\|_2^2,\qquad
 \|(M\otimes I_{w_0})V\|_2^2
       \le r_0\exp(2d-2^{-l_0}t)\tau Q,\qquad \|V\|\le1 .
\]
Here (4) gives the first bound, the inverse step gives the second, and \(E_K Y\le I_k\) gives the third.
The norm squared with subscript 2 uses the summed trace divided by \(k\).
The cut at \(\delta=\exp(-2^{-l_0}t/4)\) gives
\[
       \beta_* \tau Q
          \le w_0 A_0\delta^\nu/k+
                         \delta^{-2} r_0\exp(2d-2^{-l_0}t).
\]
This is the asserted exponential bound, uniform without needing general returns into any infinite-index subgroup.

### Simultaneous distributions at the remaining sites

If \(\Pi\) has just one part, \(P=Y\) and the proof of the normalized bounds is complete.
Otherwise let \(v_1,\ldots,v_D\) be the tested sites, so \(1\le D\le s\).
There are at most \(2s^3\) conjugates altogether of the corresponding stabilizers.
Let \(\Lambda\) be the kernel of the permutation action of \(\Gamma\) by conjugation on this collection.
Its index is at most \(b=\lfloor 2s^3\rfloor!\).
In particular for \(z\in\Lambda\) and any tested \(v\),
\[
                              \Gamma_{zv}=\Gamma_v.                  \tag{5}
\]

For each tested \(v\) and \(j\ge n_0\), choose one inverse word from \(M_j\) for each of the \(|M_j v|\) images.
At least \(|M_j v|/b\) of these have the same image in \(\Gamma/\Lambda\).
Extend these on the left by the same correcting inverse word of length at most \(b-1\).
The extended words are in \(\Lambda\), and their images of \(v\) are still distinct.

Independently choose one extended word uniformly at each site and multiply the chosen words in a fixed order.
The resulting inverse word \(g\) has length at most \(D(j+b-1)\).
For a particular tested \(v\), condition on all the choices except its own, so \(g=u h z\) with \(h\) its own random word.
By (5) distinct images of \(v\) under \(h\) are also distinct images of \(zv\), and the fixed left multiplier \(u\) preserves distinctness.
Hence for every site \(v'\),
\[
                       \Pr\{g v=v'\}\le b/|M_j v| .
\]
For each ratio across \(\Pi\) take a tested site \(v\) of noncentral value.
Any one prescribed image of the ratio forces \(gv\) into its support of size at most \(s\).
The maximal probability \(\theta\) in C2996 is therefore at most \(s b/\min_v |M_j v|\).
For large \(n\) we may take \(j=\lfloor n/D\rfloor-b+1\), at least \(n/(2s)\) and at least \(n_0\).
The rates in (1) give respectively a power bound of order \(\lambda\) or an exponential bound in \(n\), with uniform constants.

For all ratios among the new positions, the [moment computation for finitely supported lamps in C2985](Yin_C_A2985_v1.md#uniformity-in-the-lamp-entries) gives the orbit estimate of [C2996](Yin_C_A2996_v1.md#consequences-for-logarithmic-tails) with exponent \(1/(8s)\) and uniform constants, using \(\delta=1/(4m^2)\).
This is sufficient also at the larger threshold for \(m'\le m\).
In C2996 we have \(h=m'-|\Pi|+1\le m-1\).
The power in (1) is strictly above \(8s h\).
Since \(Y\) has every positive logarithmic moment, we can start at order \(q+1\) to obtain the desired order \(q\).
The exponential alternative gives (3).
Passing through the first displacement completes the normalized claim.

### Original forms

Use the [normalization of C2987](Yin_C_A2987_v1.md#a-positive-lower-bound-after-normalization), including the addition of kernel columns.
It preserves the original positions and therefore preserves (1).
The width becomes \(w+k\), while the average parameters are bounded as in the [last part of C2995](Yin_C_A2995_v1.md#uniformity-and-the-original-loss) using just \(m\) and the index of the tuple permutation kernel, at most the factorial of the orbit size.
The [loss argument of C2987](Yin_C_A2987_v1.md#the-loss-and-the-original-size) needs precisely the normalized injectivity and finite first moment to bound the relative loss, and all positive moments to transfer the specified orders.
For the scaled identity the first moment already gives \(t\,p_P(t)\to0\) by integrating on \([t/2,t]\), so the polar argument of C2995 again gives \(\eta=d\).
For sofic \(J=K\) use the integral bound there and take the maximum over the finitely many possible occupied position counts up to the coefficient budget, treating the zero input separately.

### An action with a slow orbit and a strict inclusion

Take the free group \(\Gamma=\langle a,b\rangle\) with the disjoint union of its regular left action and its action on the left cosets of
\[
                        H=\langle a^i b a^{-i}:i\ge0\rangle .
\]
Then \(aHa^{-1}\subsetneq H\) with infinite index.
Indeed map \(a\) to the unit shift and \(b\) to the lamp at zero in \((\bigoplus_{\mathbb Z}\mathbb Z)\rtimes\mathbb Z\).
The image of \(H\) uses the nonnegative coordinates and that of \(aHa^{-1}\) only the strictly positive ones.
The shifts also show that all \(a^{-j}H\) for \(j\ge0\) are distinct.
The letter \(b^{-1}\) fixes each of these cosets, so
\[
                         |M_n H|=n+1
\]
where the orbit point is \(H\).
All stabilizers on this orbit have infinitely many conjugates by the strict inclusion.
Thus the only possible tests in (1) are on the regular part, where even the words of length exactly \(n\) have \(2^n\) distinct images at any point.
The second line of (1) applies at every finite support.
The inverse letters do not generate the group as a monoid, by mapping both original letters to one in the additive group of integers.

For example take \(B_0=B_1\times\mathbb Z\) with \(B_1\) any nonabelian torsion-free group.
There is a commuting action of \(J=\mathbb Z\) whose generator adds to the integer coordinate at each coset the sum of the integer coordinates on the regular sites in that coset and leaves everything else unchanged.
This is a homomorphism by centrality, has inverse given by subtraction, and preserves finite support.
Left translation permutes the cosets and their summation sets together.
This extra action mixes sites of different stabilizers, violating [C2985 (1)](Yin_C_A2985_v1.md#permutation-actions-and-an-additional-group-of-automorphisms).
Choosing a ratio supported on the single site \(H\) also violates the stabilizer tests of [C2980 v2](Yin_C_A2980_v2.md#two-tests-on-the-ratios) and [C2984](Yin_C_A2984_v1.md#a-condition-on-the-pointwise-stabilizers) with \(\Gamma_0=\Gamma\).
The conclusion above still requires the stated quadratic inequality.

## Current assessment

[Selected decision](#decision-reviewed-site-growth)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-02T01:33 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform bounds with arbitrary commuting lamp actions from growth at the tested sites, including the two rates, original forms and the mixed example. |
| argument | [Argument](#argument) | Displace stabilizers with large conjugacy classes, bound the part supported centrally by disjoint inverse translates and use a product of distributions with the same stabilizers on the remaining sites. |
| dependency | [C2996](Yin_C_A2996_v1.md#decision-reviewed-across-parts) | Pass from a coarser partition to the full Gram at both rates. |
| dependency | [C2995](Yin_C_A2995_v1.md#decision-reviewed-central-returns) | Noncentral coordinates, block presentation, abelian square cut and the polar and integral applications. |
| dependency | [C2985](Yin_C_A2985_v1.md#decision-reviewed-site-tail) | Uniform orbit estimate at bounded support size. |
| dependency | [C2983](Yin_C_A2983_v1.md#decision-reviewed-inverse-word) | Displacement for sufficiently large conjugacy classes and inverse word avoidance. |
| dependency | [C2980 v2](Yin_C_A2980_v2.md#decision-reviewed-coset-count) | Initial bound for the diagonal, as well as comparison of subgroup assumptions. |
| dependency | [C2987](Yin_C_A2987_v1.md#decision-reviewed-orbit-loss) | Kernel, normalization, moment and original loss formulas. |
| support | [C2984](Yin_C_A2984_v1.md#decision-reviewed-exact-stabilizers) | Strict inclusion test in the comparison. |

### Decision reviewed-site-growth

| Field | Value |
| --- | --- |
| date | 2027-01-02T01:38 |
| status | proved |
| reason | The two restrictions leave only the specified sites for the distribution bound. The common finite permutation kernel preserves their stabilizers and gives the required simultaneous rates. I wrote the factorial with the integer part of the bound as in R2990. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform bounds with arbitrary commuting lamp actions from growth at the tested sites, including the two rates, original forms and the mixed example. |
| argument | [Argument](#argument) | Displace stabilizers with large conjugacy classes, bound the part supported centrally by disjoint inverse translates and use a product of distributions with the same stabilizers on the remaining sites. |
| dependency | [C2996](Yin_C_A2996_v1.md#decision-reviewed-across-parts) | Pass from a coarser partition to the full Gram at both rates. |
| dependency | [C2995](Yin_C_A2995_v1.md#decision-reviewed-central-returns) | Noncentral coordinates, block presentation, abelian square cut and the polar and integral applications. |
| dependency | [C2985](Yin_C_A2985_v1.md#decision-reviewed-site-tail) | Uniform orbit estimate at bounded support size. |
| dependency | [C2983](Yin_C_A2983_v1.md#decision-reviewed-inverse-word) | Displacement for sufficiently large conjugacy classes and inverse word avoidance. |
| dependency | [C2980 v2](Yin_C_A2980_v2.md#decision-reviewed-coset-count) | Initial bound for the diagonal, as well as comparison of subgroup assumptions. |
| dependency | [C2987](Yin_C_A2987_v1.md#decision-reviewed-orbit-loss) | Kernel, normalization, moment and original loss formulas. |
| support | [C2984](Yin_C_A2984_v1.md#decision-reviewed-exact-stabilizers) | Strict inclusion test in the comparison. |
| review | [R2990](../audits/reviews/Yin_R_A2990_v1.md#finding) | Independent check of both rates, the original determinant comparison, the example and all assumptions used from earlier arguments. |

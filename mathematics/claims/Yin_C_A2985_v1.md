---
author: Yin
---

# Uniform logarithmic tails for arbitrary permutations of finitely occupied sites

On 1 January 2027 UTC for Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S117](../strategies/Yin_S_A0117.md#next-discriminating-step-and-decision-conditions), I grouped sites by their actual stabilizers.
An inverse word can remove from the estimate all stabilizers with infinitely many conjugates.
The remaining estimate can be made independent of the number of those conjugates.

## Statement

### Permutation actions and an additional group of automorphisms

Let \(\Gamma=\langle a,b\rangle\) act on any set \(\Omega\) by permutations and put \(D=\bigoplus_{\Omega} B_0\) for any group of lamps \(B_0\).
Use the shifts \((\gamma f)(u)=f(\gamma^{-1}u)\).
Let \(J\) act on \(D\) by automorphisms commuting with \(\Gamma\), with \(\Gamma\) acting trivially on \(J\) in \(G=D\rtimes J\).
For \(u\in\Omega\) write \(\Gamma_u\) for the stabilizer in \(\Gamma\).
Assume
\[
  \pi_v j\iota_u:B_0\to B_0\ \text{is trivial if }\Gamma_u\ne\Gamma_v
                               \qquad(j\in J),                       \tag{1}
\]
where \(\iota_u\) puts a lamp at \(u\) and \(\pi_v\) evaluates at \(v\).
There are **no restrictions on the site stabilizers themselves**.

Condition (1) holds when \(J\) acts by permutations of the factors commuting with the given permutations, allowing automorphisms on the individual lamps.
It holds for every commuting \(J\)-action if every homomorphism \(B_0\to Z(B_0)\) is trivial, in particular for centerless groups or perfect groups of lamps.

Let \(\Omega_f\) be the sites of finite \(\Gamma\)-orbit and \(\Omega_i=\Omega\setminus\Omega_f\).
The finite-orbit subgroup in \(G\) is \(K=(\bigoplus_{\Omega_f} B_0)\rtimes J\).
Use [C2980 v2's Gram presentation](Yin_C_A2980_v2.md#two-tests-on-the-ratios)
\[
             P=BB^*,\qquad B=\sum_{i=1}^m B_i g_i,
       \qquad B_i\in M_{k,w}(\mathcal N(K)),\quad m\ge1 ,
\]
using distinct right cosets with representatives \(g_i\) in \(\bigoplus_{\Omega_i} B_0\).
Each right coset has a unique such representative.
Assume the tuple of \(B_i\) is fixed as operators by a normal subgroup \(\Gamma_0\triangleleft\Gamma\) of finite index \(b_0\).
Suppose \(P\) is a contraction and satisfies the [quadratic inequality and inverse word average of C2980 v2 (3)–(4)](Yin_C_A2980_v2.md#the-spectral-estimate) with parameters \(d,\beta\).
Use \(l\) for the maximum length in that list.
Choose an integer \(s\ge1\) bounding the number of sites in the union of the supports of the \(g_i\).

### The bound

With \(\tau=\mathrm t/k\) the normalized regular matrix trace, \(P\) is injective and
\[
    \tau\mathbf1_{[0,e^{-t}]}(P)\le
           \exp\big(1-(t/C)^{1/L}\big)\quad(t\ge0),\qquad
                   -\tau\log P\le e C L! .                           \tag{2}
\]
One may use the following constants.
In [C2984's recursion](Yin_C_A2984_v1.md#uniform-bound-from-one-orbit) use the present \(m,b_0,d,\beta,l,k\), with width \(mw\) in place of \(w\), and run it through \(r_*=m^m-1\).
Write \(C_*,D_*,\kappa_*\) for the three outputs at that rank.
Set
\[
 \begin{split}
 \delta&=1/(4m^2),\qquad n_0=(32\delta^{-2}s^2)^{4s},\\
 M&=\max\{n_0,\ ((2/\log2)(1+\log^+(1/\kappa_*)))^{8s}\},\\
 C&=2^{36s^4}(2d+C_* M^{D_*}),\qquad L=\max(1,8s D_*).
 \end{split}                                                         \tag{3}
\]
In particular these bounds need no information on the sites' orbits, on the number of conjugates of their stabilizers or on the sizes of the lamp entries.
They do depend on a bound on the number of occupied sites.

For the [exact identity C2980 v2 (7)](Yin_C_A2980_v2.md#an-exact-identity-and-the-widths-of-its-factors), take the same form of presentation coefficients \(A_i\) with finite tuple orbit, including arbitrary finite group-ring presentations.
Then necessarily \(\eta=d\), for \(\eta\) the loss of \(W_U W_V^*\).
In particular no square product factors or factors with common initial projection can give this identity for \(d>0\).

## Argument

### Which coordinates can mix

For any commuting automorphism \(j\), put \(\phi_{vu}=\pi_v j\iota_u\).
For fixed \(v\) the images for distinct \(u\) commute with one another and generate \(B_0\), by surjectivity of \(j\) and finite support in the domain.
We have \(\phi_{hv,hu}=\phi_{vu}\) for \(h\in\Gamma\).
If \(h\) fixes \(v\) and moves \(u\), two distinct source sites give the same image in \(B_0\).
It commutes with itself as well as all other images and so is central.

If \(h\) fixes \(u\) and moves \(v\), the two target maps from \(u\) agree.
For arbitrary \(z\in B_0\) take the preimage of \(\iota_v z\) under \(j\).
Write its value at \(u\) as \(x\).
At \(hv\) the product of \(\phi_{hv,u}(x)=\phi_{vu}(x)\) with the contributions of the other sites is the identity.
Those other contributions commute with \(\phi_{vu}(B_0)\).
Thus \(\phi_{vu}(x)\) commutes with this entire image.
At \(v\) the remaining contributions also commute with that image, so \(z\) does too.
This proves centrality whenever \(\Gamma_u\ne\Gamma_v\).
It gives the homomorphism criterion for (1).
For a commuting permutation of factors the corresponding sites have equal stabilizers, proving the other case.

Under (1), \(j\) preserves the set of occupied stabilizers
\[
                       \{\Gamma_u:f(u)\ne e\}.
\]
Inclusion follows by multiplying the contributions of the finitely many occupied sites, and the inverse automorphism gives equality.
In particular \(j\) preserves each part of the splitting into \(\Omega_f,\Omega_i\), since orbit size is the stabilizer index.
A function has finite orbit exactly when it is supported on \(\Omega_f\), by taking the finite union of the supports in a finite orbit and conversely using finite support.
This gives \(K\).
To represent the coset of \((f,j)\) first multiply by \((e,j^{-1})\) on the left and then remove the finite-orbit coordinates.
Two representatives on \(\Omega_i\) in the same coset agree, since their ratio belongs to \(K\).

### Discarding stabilizers with infinite conjugacy orbit

Use as a \(\Gamma\)-set the collection of site stabilizers with conjugation.
Define
\[
                   \sigma(f,j)=\{\Gamma_u:f(u)\ne e\}.
\]
This satisfies [C2983 (7)](Yin_C_A2983_v1.md#how-to-choose-the-word).
Indeed the extra action preserves the set, so a semidirect product can only use the union and inversion preserves the set.
Equivariance follows from \(\Gamma_{\gamma u}=\gamma\Gamma_u\gamma^{-1}\).
Let \(G_*\) be the subgroup using just stabilizers with finitely many conjugates.
It contains \(K\), since finite-index subgroups have only finitely many conjugates.
Every term of \(P\) is supported on \(K g_i g_j^{-1}K\) for some pair of positions, so at most \(s\) distinct stabilizers outside the permitted set occur, even for infinite coefficient supports.
For \(Y=E_{G_*}P\), [C2983](Yin_C_A2983_v1.md#two-cuts-and-the-kernel) gives the same kernel as \(P\), the same quadratic inequality and
\[
          p_P(t)\le p_Y(2^{-l'}t-2d),\qquad l'\le36s^4,              \tag{4}
\]
using nonzero cuts.
This is the only displacement needed.

Group the positions in blocks \(C'\) of equal right \(G_*\)-cosets.
Choose \(i_{C'}\) in each block.
For each block make one group of \(w\) columns in a new presentation, using
\[
                       \sum_{i\in C'} B_i q_i,\qquad
                            q_i=g_i g_{i_{C'}}^{-1}.
\]
The Gram of the juxtaposed groups is \(Y\), since exactly the pairs within a block survive.
Pad by zero columns to width \(mw\), and merge identical \(q_i\) by adding their padded coefficients.
This gives at most \(m\) positions in distinct \(K\)-cosets because the \(q_i\) are supported on \(\Omega_i\).
Their supports and all ratio supports lie in the same original union of at most \(s\) sites, now using only stabilizers with finitely many conjugates.
The new coefficients remain fixed by \(\Gamma_0\).
The diagonal sum for this presentation is \(E_K Y=E_K P\), so the average hypothesis is unchanged.

### Counting cosets with operator coefficients on the finite-orbit sites

For any subset of the new ratios, let \(W\) be its pointwise stabilizer intersected with \(\Gamma_0\).
It contains the intersection \(W_0\) of \(\Gamma_0\) with the pointwise stabilizer of the union of their supports.
This inclusion has finite index because \(W\) permutes that finite union.
The group \(W_0\) has only finitely many conjugates, being an intersection of finitely many subgroups each with that property.
If \(gWg^{-1}\subseteq W\), some positive power \(g^v\) normalizes \(W_0\).
Then \(g^v Wg^{-v}\subseteq W\) with both groups containing \(W_0\) with the same finite index.
Thus the inclusion for \(g^v\) is equality, and the nested inclusions give \(gWg^{-1}=W\).
This verifies [C2984 (1)](Yin_C_A2984_v1.md#a-condition-on-the-pointwise-stabilizers).

We need the bound in C2984 with the coefficients fixed as operators, since their individual labels on \(\Omega_f\) need not be fixed by \(\Gamma_0\).
For \(H\le\Gamma_0\) use the subgroup
\[
           L_H=\{(f,j):f|_{\Omega_i}\text{ is fixed by }H\}
\]
in place of \(G^H\).
It is a subgroup because the splitting is preserved by \(J\) and its action on the infinite-orbit part commutes with \(\Gamma\).
It contains \(K\), and \(H\subseteq W\) gives \(L_W\subseteq L_H\).
Here are the changes in the proof of [C2984 (2)](Yin_C_A2984_v1.md#fixed-labels-and-strict-inclusions).

* For \(gY\) the translated coefficients belong to \(\mathcal N(K)\) and are fixed as operators by \(\Gamma_0\) by normality.
  Every translated ratio uses only \(\Omega_i\), hence belongs to \(L_H\) exactly when fixed pointwise as a group element by \(H\).
  Thus \(E_{L_H}(gY)\) retains precisely the same pairs as in that proof and is \(H\)-invariant.
  The subgroup \(L_H\) is \(H\)-invariant as well.
  The function \(F_H\) using this restriction is therefore defined on the right cosets, and the common block compression of the three forms gives C2984 (4).
  At \(\Gamma_0\) the surviving terms are precisely the diagonal ones since the ratios have infinite orbit.
* On \(Wg_0\) the block factors are constant since the coefficients and the retained ratios are fixed by \(W\).
  Moving to \(H\subseteq W\) still joins whole blocks.
  An extra retained ratio is fixed by \(H\) and moved by \(W\), so the new subgroup is exactly the intersection of \(W\) with its stabilizer, with a strict inclusion.
  All projection and trace calculations and the number of pieces in [C2984's induction](Yin_C_A2984_v1.md#counting-without-splitting-finite-orbits) are unchanged.
  The last subgroup fixes all translated ratios, hence retains the whole translated matrix.

This proves (2) of C2984 for \(Y\) in the required operator setting.
In its constants we can increase the actual number of positions to \(m\) and the actual depth to \(r_*\).
Indeed the \(h_j,D_j,C_j\) are nondecreasing under these changes, \(\kappa_j\) can only decrease, and the threshold for the orbit mass can likewise be decreased to \(\delta\).

### Uniformity in the lamp entries

For any of the ratios of the new positions, apply the [directed forest estimate of C2982 (5)](Yin_C_A2982_v1.md#counting-a-high-moment) with the discrete length and the full support as the chosen set of sites.
Its size \(q\) is between 1 and \(s\), the tuple determines the function exactly, and \(|A_h|=q\) for every \(h\).
For \(n\ge n_0\) take \(h=\lfloor n^{1/(8s)}\rfloor\).
The discarded terms there have norm at most \(n^{-1/2}\le\delta/2\), and \(q^2 n^{-1/(2q)}\le1\).
The base on the right of that estimate is bounded by
\[
            16\delta^{-2}s^2 n^{-1/(4s)}\le1/2 .
\]
Thus every such \(n\)-term average has mass at most \(2^{-n^{1/(8s)}/2}\) above \(\delta\).
In particular \(N(\kappa_* p)\le M(1+\log(1/p))^{8s}\) for \(0<p\le1\), also for an empty list.
For \(n\ge n_0\) this follows by solving the mass bound for \(n\), and smaller sizes are covered by \(M\).

The adjusted C2984 estimate proves injectivity of \(Y\), hence of \(P\).
For \(p=p_P(t)>0\) the cut of \(Y\) in (4) has trace at least \(p\).
Use it as the projection in C2984 (2).
This gives
\[
        2^{-l'}t-2d\le C_* M^{D_*}(1+\log(1/p))^{8sD_*}.
\]
It implies (2) with (3), including \(D_*=0\).
Integrating the tail uses \(\int_0^\infty \exp(-(t/C)^{1/L})\,dt=C L!\).

For the exact identity use the [normalization of C2980 v2](Yin_C_A2980_v2.md#applying-the-estimate-to-7).
Invariance and uniqueness keep the tuple orbit finite, so its permutation kernel supplies \(\Gamma_0\).
This produces a normalized Gram satisfying the quadratic form and average assumptions.
Its injectivity and tail now follow from (2).
The polar loss is unchanged, and [C2980 v2 (7a)](Yin_C_A2980_v2.md#loss-from-two-rectangular-factors) gives the equality and obstruction in the statement.

I compared the local shift and permutation estimates and searched the local source records and external literature on automorphisms of direct sums and permutational wreath products.
The direct coordinate argument above uses only the commuting action on the prescribed base group and surjectivity of each of its automorphisms.
It makes no assertion that a particular subgroup is characteristic in an abstract wreath product.

## Current assessment

[Selected decision](#decision-reviewed-site-tail)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-01T23:50 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform logarithmic tails and exclusion of the scaled identity for arbitrary permutations with an additional group preserving stabilizer classes, including all commuting actions on centerless lamps. |
| argument | [Argument](#argument) | Centrality of contributions between sites of different stabilizers, one displacement, compression to fixed infinite-orbit coordinates, and a uniform bound from directed forests. |
| dependency | [C2983](Yin_C_A2983_v1.md#decision-reviewed-inverse-word) | Support map on site stabilizers, kernel equality and comparison of cuts after a displacement. |
| dependency | [C2984](Yin_C_A2984_v1.md#statement) | Counting using exact inclusions, with the subgroup modified on finite-orbit coordinates. |
| dependency | [C2982](Yin_C_A2982_v1.md#decision-reviewed-permutations) | High moment bound for finite supports on arbitrary permutation sets. |
| dependency | [C2980 v2](Yin_C_A2980_v2.md#decision-reviewed-coset-count) | Invariant normalization, comparison of the polar factors and the lower limit in (7a). |

### Decision reviewed-site-tail

| Field | Value |
| --- | --- |
| date | 2027-01-01T23:56 |
| status | proved |
| reason | After grouping sites by their stabilizers, one inverse word removes all the stabilizers with infinite conjugacy orbit from the spectral estimate. The rest admit the exact subgroup count. The explicit estimate uses the number of occupied sites and permits an arbitrary permutation action of the two generators. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform logarithmic tails and exclusion of the scaled identity for arbitrary permutations with an additional group preserving stabilizer classes, including all commuting actions on centerless lamps. |
| argument | [Argument](#argument) | Centrality of contributions between sites of different stabilizers, one displacement, compression to fixed infinite-orbit coordinates, and a uniform bound from directed forests. |
| dependency | [C2983](Yin_C_A2983_v1.md#decision-reviewed-inverse-word) | Support map on site stabilizers, kernel equality and comparison of cuts after a displacement. |
| dependency | [C2984](Yin_C_A2984_v1.md#decision-reviewed-exact-stabilizers) | Counting using exact inclusions, with the subgroup modified on finite-orbit coordinates. |
| dependency | [C2982](Yin_C_A2982_v1.md#decision-reviewed-permutations) | High moment bound for finite supports on arbitrary permutation sets. |
| dependency | [C2980 v2](Yin_C_A2980_v2.md#decision-reviewed-coset-count) | Invariant normalization, comparison of the polar factors and the lower limit in (7a). |
| review | [R2978](../audits/reviews/Yin_R_A2978_v1.md#finding) | Independent review of both centrality arguments, the common displacement, the modification of the compression subgroups for operator coefficients, all uniform bounds and the product application. |

The tail concerns normalized Gram matrices and the [torsion-free part of the Task](../tasks/Yin_T_A0006_v2.md#upgraded-lower-bound-questions) remains open.

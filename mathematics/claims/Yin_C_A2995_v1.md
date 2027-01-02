---
author: Yin
---

# Allowing arbitrary commuting automorphisms of the lamps for periodic shifts

On 2 January 2027 UTC along [S117](../strategies/Yin_S_A0117.md#next-discriminating-step-and-decision-conditions) for Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract), I tested the role of the centers in [C2985](Yin_C_A2985_v1.md#which-coordinates-can-mix).
The central entries can move between very different site stabilizers.
After one restriction the positions on such sites can be handled by rows over a torsion-free abelian subgroup, even when the remaining lamps admit no known rank bound.

## Statement

### Shifts and the normalized matrix

Let \(\Gamma=\langle a,b\rangle\) permute a set \(\Omega\), with the shifts acting on
\[
           D=\bigoplus_{\Omega} B_0,\qquad
                   (\gamma f)(v)=f(\gamma^{-1}v).
\]
Assume the center of the group \(B_0\) is torsion-free.
Let \(J\) act on \(D\) by **any** automorphisms commuting with \(\Gamma\).
Use \(G=D\rtimes J\) with \(\Gamma\) acting trivially on \(J\).
Assume every element of \(\Gamma\) is a word in \(a^{-1},b^{-1}\), allowing the empty word.
This holds in particular when both generators have finite order, with no bound on the order of the group.

Use \(\Omega_f\) for the sites of finite \(\Gamma\)-orbit and \(\Omega_i\) for the rest.
The finite-orbit subgroup is \(K=(\bigoplus_{\Omega_f} B_0)\rtimes J\).
Take the [normalized data of C2985](Yin_C_A2985_v1.md#permutation-actions-and-an-additional-group-of-automorphisms) without condition (1) there.
Thus
\[
    B=\sum_{i=1}^m B_i g_i,\qquad B_i\in M_{k,w}(\mathcal N(K)),
     \quad g_i\in\bigoplus_{\Omega_i}B_0,\qquad 0\le P=BB^*\le I_k
\]
with distinct positions \(g_i\), and the operator tuple \((B_i)\) has finite \(\Gamma\)-orbit.
Assume the [quadratic inequality and inverse word average of C2980 v2 (3)–(4)](Yin_C_A2980_v2.md#the-spectral-estimate) at \(d\ge0,\ \beta>0\).

Then for \(\tau=\mathrm t/k\), the regular matrix trace divided by \(k\), there are \(C,c,\epsilon>0\) such that
\[
           \tau\mathbf1_{[0,e^{-t}]}(P)
                             \le C\exp(-c t^\epsilon)\qquad(t\ge1).   \tag{1}
\]
In particular \(P\) is injective and all positive moments of \(-\log P\) are finite.
One can keep the constants uniform with the following fixed data.

* Fix the marked action of \(\Gamma\) on the sites, a finite set \(F\) containing all supports of the \(g_i\), and \(m,k,w,d,\beta\).
* Bound the size of the tuple orbit and the maximum length in the inverse word average.

The lamp entries, the groups \(B_0,J\) and the extra action may vary.
We give no bound here independent of the marked action on the sites in the orbits of \(F\).

### Original matrices

For
\[
    A=\sum_i A_i g_i,\quad A_i\in M_{k,w}(\mathcal N(K)),\qquad
              X=AA^*,\qquad Y=E_K X
\]
assume the same positions, finite tuple orbit and the quadratic inequality for \(X\).
There is no contraction, average or injectivity assumption here.
The kernels of \(X,Y\) agree and their negative logarithms off zero have the same finite positive moment orders.
The [relative loss formula of C2987 (2)](Yin_C_A2987_v1.md#original-forms-and-the-comparison) holds with finite loss \(D_0\), uniformly bounded with the marked action, \(F,m,k,w,d\) and a bound on the tuple orbit size fixed.
In particular for \(A\in M_k(\mathbb ZG)\),
\[
          2\mathcal P_G(A)=\mathcal P_K(Y)-kD_0,\qquad
             0\le D_0<\infty,\qquad \|Y\|_{\ell^1}\le\|A\|_{\ell^1}^2. \tag{2}
\]
This allows either original logarithm to be \(-\infty\), in which case both are.
If all sites have infinite orbit, then \(K=J\) and the tuple is fixed.
If in addition \(J\) is sofic, we get a finite lower bound in (2), uniform with the marked action, \(F,k,d\) and a bound on \(\|A\|_{\ell^1}\) fixed.

In the [exact scaled identity of C2980 v2 (7)](Yin_C_A2980_v2.md#an-exact-identity-and-the-widths-of-its-factors), including injectivity of \(X\) and \(d>0\), the polar loss \(\eta\) equals \(d\).
In particular the identity cannot hold with square product factors or with equal initial projections of the polar factors.

## Argument

### Keeping the centers on the sites with infinitely many conjugate stabilizers

A finitely supported lamp function has finite orbit exactly when its support consists of sites in \(\Omega_f\), by taking the union of supports in an orbit.
This proves the formula for \(K\), and the representatives in the statement are unique for their right \(K\)-cosets.
Indeed multiplication on the left first removes the \(J\) component and then the coordinates in \(\Omega_f\).
Two representatives on \(\Omega_i\) with ratio in \(K\) coincide.
We need no invariance of the subgroup on \(\Omega_i\) under \(J\).

Let \(\Omega_0\) be the sites \(v\) whose stabilizer \(\Gamma_v\) has finitely many conjugates in \(\Gamma\), and put \(\Omega_1=\Omega\setminus\Omega_0\).
The first set contains \(\Omega_f\).
For \(x=(f,j)\) use the set
\[
                      \sigma(x)=\{\Gamma_v:f(v)\notin Z(B_0)\}.
\]
It is unchanged by applying any member of \(J\) to \(f\).
Indeed the [coordinate argument of C2985](Yin_C_A2985_v1.md#which-coordinates-can-mix), before the use of (1) there, shows that a single site's contribution to a site with a different stabilizer is central.
A central element at any single site is in \(Z(D)\) and its image still belongs to \(Z(D)\).
Thus only a noncentral value with the same stabilizer can contribute noncentrally.
The inverse automorphism gives the opposite inclusion.

Consequently \(\sigma\) satisfies [C2983 (7)](Yin_C_A2983_v1.md#how-to-choose-the-word).
It is equivariant for conjugation on the stabilizers, is preserved by inversion and takes a product into the union.
For the subset of stabilizers with finite conjugacy orbit the corresponding subgroup is
\[
     G_*=\left(\bigoplus_{\Omega_0}B_0\ \oplus
                     \bigoplus_{\Omega_1}Z(B_0)\right)\rtimes J .
\]
It contains \(K\).
The terms of \(P\) have support in the sets \(K g_i g_j^{-1}K\), so all the stabilizers outside the chosen subset occurring in their \(\sigma\) come from \(F\).
By [C2983 (3)](Yin_C_A2983_v1.md#two-cuts-and-the-kernel), \(P_*=E_{G_*}P\) has the same kernel and quadratic inequality.
The nonzero tail of \(P\) is bounded by that of \(P_*\) with \(t\) replaced by \(2^{-l'}t-2d\) for \(l'\le36|F|^4\).
This passes (1) from \(P_*\) back to \(P\) after enlarging the constants.

As in [C2985's block construction](Yin_C_A2985_v1.md#discarding-stabilizers-with-infinite-conjugacy-orbit), group the positions with equal right \(G_*\)-cosets.
In each block right multiply all positions by the inverse of its chosen first position and give the block a separate group of \(w\) columns.
The Gram of these column groups is \(P_*\), since exactly the pairs in a common block survive.
Merge equal positions by adding their padded coefficients.
This gives at most \(m\) positions in \(G_*\) supported on \(F\cap\Omega_i\), width at most \(mw\), and the same diagonal \(E_K P\).
The kernel of the permutation action on the original tuple orbit still fixes the coefficients.
Thus it suffices to prove (1) with these new data, now written \(P,B_i,g_i,m,w\), working in \(G_*\) with its regular trace.
All estimates pass between subgroup and ambient group by the right coset decomposition.

### Two restrictions of the same matrix

Apply [C2994](Yin_C_A2994_v1.md#a-finite-family-of-subgroups).
For every ratio in \(S=\{g_i g_j^{-1}:i\ne j\}\) the required orbit estimate follows from [C2982](Yin_C_A2982_v1.md#singular-mass-on-one-orbit) with the discrete length and the full support.
One can work in the original semidirect product since all the ratios lie in \(G_*\).
Uniform constants at bounded support size follow from the [moment computation in C2985](Yin_C_A2985_v1.md#uniformity-in-the-lamp-entries).

Choose a finite-index normal subgroup \(\Gamma_0\) fixing the tuple and normalizing the stabilizers of all sites in \(\Gamma(F\cap\Omega_0)\).
Indeed the latter stabilizers form a finite set on which \(\Gamma\) acts by conjugation.
Intersect the kernel of this permutation action with the kernel from the tuple.
Use as \(\mathcal L\) all intersections of \(\Gamma_0\) with any subcollection of those stabilizers, including the empty subcollection.
This is a finite family closed under conjugation by \(\Gamma\).

For \(T\subseteq S\) put \(W=J_T=\Gamma_0\cap\operatorname{Stab}_{\rm pt}(T)\).
Take
\[
  F_W=\{v\in F\cap\Omega_0:|Wv|<\infty\},\qquad
  L=L_T=\Gamma_0\cap\bigcap_{v\in F_W}\Gamma_v .
\]
Then \([W:W\cap L]<\infty\), by fixing finitely many points of finite \(W\)-orbit.
For \(H\le\Gamma\) use \(K_H\) for the finite \(H\)-orbit subgroup of \(G_*\).
Write
\[
                 Y_W=E_{K_W}P,\qquad Y_L=E_{K_L}P .
\]
We will show for some positive \(C_1,c_1\) and \(t\ge1\) that
\[
   \tau\mathbf1_{[0,e^{-t}]}(Y_W)
      \le \tau\mathbf1_{[0,e^{-c_1t}]}(Y_L)+C_1 e^{-c_1t}.             \tag{3}
\]
This gives precisely the implication needed in C2994.

Partition the positions into blocks \(A'\) according to equality of their functions on \((F\cap\Omega_0)\setminus F_W\).
If \(i,j\) lie in different blocks, \(h(g_i g_j^{-1})\notin K_W\) for every \(h\in\Gamma_0\).
Indeed the ratio has a site \(v\) with infinite \(W\)-orbit in this difference set, and \(\Gamma_{hv}=\Gamma_v\), so \(hv\) has infinite \(W\)-orbit too.
A function of finite \(W\)-orbit cannot have such a site in its support.

The partition into right \(K_L\)-cosets of positions refines these blocks, since \(K_L\subseteq K_W\).
In a block \(A'\) write \(C\) for its subblocks from this finer partition.
Choose representatives \(i_C\in C,\ i_{A'}\in A'\), using one of the \(i_C\) for \(i_{A'}\).
Put
\[
 D_C=\sum_{i\in C} B_i(g_i g_{i_C}^{-1}),\qquad
 p_C=g_{i_C}g_{i_{A'}}^{-1}=u_C z_C ,
\]
where \(u_C\) is the part on \(\Omega_0\) and \(z_C\) that on \(\Omega_1\).
Thus \(L\) fixes \(u_C\) since it is supported on \(F_W\).
The \(z_C\) belong to the \(\Gamma\)-invariant torsion-free abelian group
\[
                         Z_1=\bigoplus_{\Omega_1}Z(B_0).
\]
In each \(A'\), \(z_C z_{C'}^{-1}\) has infinite \(L\)-orbit for distinct \(C,C'\), since the ratio \(p_Cp_{C'}^{-1}\) does and its part on \(\Omega_0\) is fixed.
All ratios inside individual \(C\)'s have finite \(L\)-orbit.
There is a finite-index subgroup \(L'\le L\) fixing them all, so it fixes every \(D_C\).
The indicated infinite orbits remain infinite for \(L'\).
We have
\[
                      Y_L=\sum_{A'}\sum_{C\subseteq A'}D_C D_C^* ,
                                                                    \tag{4}
\]
where the inner sums run over the subblocks.
In particular \(\|D_C\|\le1\).

### Rows over the center of the base

Fix one \(A'\) with \(r\) subblocks.
There exist \(h_1,\ldots,h_r\in L'\) for which
\[
                        M=(h_j(z_C^{-1}))_{j,C}
\]
is an injective square over \(Z_1\).
In fact all terms of its determinant can be made distinct as group elements.
Let
\[
                        E=\{v\in F\cap\Omega_1:|L'v|=\infty\}.
\]
Each pair \(z_C,z_{C'}\) of distinct subblocks differs somewhere on \(E\), since a function supported on finitely many finite-orbit sites has finite orbit.

Take \(h_1=e\) and successively choose \(h_j\in L'\) so that
\[
                         h_j E\ \cap\ \bigcup_{i<j} h_i F=\varnothing .
\]
This is the infinite-index case of [Neumann's covering lemma, as recorded by Lettl and Sun, p. 341, Theorem 1.1](../literature/pdf/LS08.pdf#page=1).
Here each forbidden equality is either impossible or specifies a left coset in \(L'\) of the stabilizer of a point of \(E\).
For a direct verification take the closed convex hull of the translates of \(\mathbf1_E\) in \(\ell^2(\Omega)\).
Its unique vector of least norm is invariant, as in [C2980 v2](Yin_C_A2980_v2.md#averaging-over-a-subgroup).
This vector is supported on infinite orbits, so it is zero.
An inner product with the indicator of the finite forbidden set can therefore be made less than one by a single translate, proving the disjointness.
This argument needs no finite generation of \(L'\).

For two distinct permutations in the determinant take the last row where their column choices differ.
At a site of \(h_j E\) exhibiting that difference, earlier rows contribute only the identity and later rows agree in both products.
Thus these products differ.
The determinant is a nonzero Laurent polynomial with exactly \(r!\) distinct terms and coefficients of modulus one on the torus of the finitely generated torsion-free abelian subgroup generated by the entries.
This includes \(r=1\).

For \(\mathrm t\) the summed trace there exist \(A_0,\nu>0\) depending only on \(r\) with
\[
           \mathrm t\,\mathbf1_{[0,\delta]}(|M|)\le A_0\delta^\nu
                                              \quad(0<\delta\le1).    \tag{5}
\]
Indeed every singular value on the torus is at most \(r\).
Wherever one is at most \(\delta\), the absolute determinant is at most \(r^{r-1}\delta\).
Apply the [Laurent polynomial estimate of C2037](Yin_C_A2037_v1.md#uniform-bounds-on-the-abelian-fractions) to the determinant and multiply the probability bound by \(r\).
Fourier transformation and right cosets give (5) in the full group.
This proves injectivity as well, without any dependence of the cut estimate on the exponents.

### Testing all rows on a single cut

Fix \(t\ge1\) and put \(Q=\mathbf1_{[0,e^{-t}]}(Y_W)\), \(p=\tau Q\).
If \(p=0\) the claim (3) is immediate.
Otherwise \(Q\) lies over \(K_W\), and \(\tau(QP)=\tau(QY_W)\le p e^{-t}\).
Represent each selected \(h_j\) in each block by an inverse word, and let \(l\) bound these lengths.
This is where we use the generation as a monoid.
By the [inverse step of C2983](Yin_C_A2983_v1.md#passing-the-spectral-cuts), applied to the state \(\tau(Q\,\cdot)/p\) by Cauchy–Schwarz as in [C2980 v2 (10)](Yin_C_A2980_v2.md#averaging-over-a-subgroup),
\[
                   \tau(Q(h_jP))\le p\exp(2d-2^{-l}t).                \tag{6}
\]
Indeed each inverse letter takes the current upper bound on the state value to at most \(e^d\) times its square root, since the other form is a contraction.

In this trace all terms between different \(A'\) vanish by the observation about \(K_W\).
Each block contributes a squared norm and is bounded separately by (6).
In a block, right multiplication of the translated sum by \(h_j(g_{i_{A'}}^{-1})\) preserves the Gram.
It gives \(\sum_C D_C\,u_C h_j(z_C)\).
Thus, putting \(V_C=u_C^{-1} D_C^*Q\) and stacking these maps in a column \(V\), we have
\[
  \|(M\otimes I_w)V\|_2^2
       =\sum_{j=1}^r\left\|\sum_C h_j(z_C^{-1}) V_C\right\|_2^2
       \le r p\exp(2d-2^{-l}t),\qquad \|V\|^2\le1.                    \tag{7}
\]
Here \(\|U\|_2^2=\mathrm t(U^*U)/k\), and the operator norm bound follows from (4).
The order of the factors in the adjoint places the translating labels on the left.
No label has to commute through a coefficient in \(\mathcal N(K)\).

Split the output space of \(V\) by the cut at \(\delta\) in (5) with \(w\) copies.
The upper part in squared trace norm costs at most \(\delta^{-2}\) times the squared norm in (7) and the lower part costs at most \(w A_0\delta^\nu/k\).
For \(\delta=\exp(-2^{-l}t/4)\) their sum is bounded by \(C_2 e^{-c_2 t}\) with positive constants.
Summing over \(A'\) and using (4) gives
\[
                       \tau(QY_L)\le C_3 e^{-c_3 t}
\]
with positive constants.
On the spectral interval above \(e^{-c_3t/2}\) the trace of \(Q\) against the corresponding projection is therefore at most \(C_3 e^{-c_3t/2}\).
Bounding the remaining contribution by the trace of the lower projection gives (3) with \(c_1=c_3/2\) and \(C_1=C_3\).

### Uniformity and the original loss

This verifies all hypotheses of C2994.
For uniformity, the possible kernels of the tuple actions form a finite list since the images of two generators in bounded permutation groups have only finitely many choices.
The marked action and \(F\) then give finitely many choices of \(\Gamma_0\) and of \(\mathcal L\).
For a ratio its support and the partition of that support by equality of its values determine exactly which permutations fix it.
These are finite data on \(F\), even after forming the new positions.
Consequently all \(W,L\), and the \(L'\) chosen as joint stabilizers inside \(L\), belong to finite lists.
The orbit sizes in C2994 are indices of intersections with stabilizers from these lists of possibilities, so their finite values are bounded.
The same is true of the other required finite indices.
For each choice of \(L'\) the selections of \(h_j\) use only the site sets, this subgroup and the bound on the number of rows.
Thus finitely many inverse word lists suffice and their lengths have a common bound.
Equations (5)–(7) now give (3) uniformly and the last part of C2994 gives (1).
The initial restriction also had bounded word length.
This verifies the claimed dependence.

For the original \(X,Y\) apply the [common kernel argument](Yin_C_A2987_v1.md#filling-the-common-kernel) and [normalization of C2987](Yin_C_A2987_v1.md#a-positive-lower-bound-after-normalization).
They require only the quadratic inequality and finite tuple orbit at this stage.
The position set stays unchanged, the width becomes \(w+k\), and the normalizing operator is invariant.
If the permutation kernel of the tuple has index \(b_0\), the inverse word average has lower bound \(1/(m b_0)\) and uses lengths at most \(b_0-1\).
Thus (1) holds for the normalized form and its negative logarithm has bounded trace with the stated dependence.
The [loss argument of C2987](Yin_C_A2987_v1.md#the-loss-and-the-original-size) now gives the relative formula, (2) and the moment assertions.
For finite integral inputs the tuple orbit is finite by grouping labels into \(K\)-cosets.
When \(K=J\) and \(J\) is sofic use the [nonnegative omitted logarithm of C451](Yin_C_A0451_v1.md#sofic-groups-and-arbitrary-conjugacy-classes) for the integral \(Y\), and \(m\le\|A\|_{\ell^1}\) for nonzero inputs with only occupied positions.
The zero input has zero logarithm.

In the injective scaled identity, [C2980 v2's polar comparison](Yin_C_A2980_v2.md#applying-the-estimate-to-7) preserves \(\eta\) under this normalization, with no appended kernel columns needed.
The normalized tail times \(t\) tends to zero by (1).
The two inequalities [C2980 v2 (7a)](Yin_C_A2980_v2.md#loss-from-two-rectangular-factors) force \(\eta=d\), giving the final exclusion.

## Current assessment

[Selected decision](#decision-reviewed-central-returns)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-02T01:12 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Arbitrary commuting action with torsion-free lamp center and inverse words generating the acting group. Normalized tails, fixed-action uniformity, relative determinant comparison and rectangular obstruction. |
| argument | [Argument](#argument) | Displace noncentral coordinates first. For the other coordinates choose returns, separate determinant terms on new sites and test their rows on the same restricted spectral cut. Apply the finite family induction and undo the normalization. |
| dependency | [C2994](Yin_C_A2994_v1.md#decision-reviewed-comparison-count) | Implication (2) for the two restrictions and its uniform conclusion. |
| dependency | [C2985](Yin_C_A2985_v1.md#decision-reviewed-site-tail) | Centrality for unequal stabilizers, block presentation and uniform high-moment bound. |
| dependency | [C2983](Yin_C_A2983_v1.md#decision-reviewed-inverse-word) | Displacement using the noncentral coordinates and spectral comparison. |
| dependency | [C2982](Yin_C_A2982_v1.md#decision-reviewed-permutations) | Orbit estimate for a finite set of lamp sites. |
| dependency | [C2037](Yin_C_A2037_v1.md#decision-reviewed-finite-polynomial-test) | Power estimate for sparse Laurent polynomials used in (5). |
| dependency | [C2980 v2](Yin_C_A2980_v2.md#decision-reviewed-coset-count) | Inverse step on states, least-norm argument and polar comparison including (7a). |
| dependency | [C2987](Yin_C_A2987_v1.md#decision-reviewed-orbit-loss) | Kernel, normalization, relative logarithm and transfer of moments. |
| dependency | [C451](Yin_C_A0451_v1.md#decision-reviewed-determinants-and-center) | Nonnegative logarithm for an integral matrix on a sofic group. |
| support | [LS08, Theorem 1.1](../literature/pdf/LS08.pdf#page=1) | Attribution for Neumann's qualitative coset avoidance used in selecting the rows. |

### Decision reviewed-central-returns

| Field | Value |
| --- | --- |
| date | 2027-01-02T01:18 |
| status | proved |
| reason | After displacement the noncentral coordinates in each retained block can be kept fixed. New sites distinguish the products in the central determinant, and the same cut of the first restriction tests all its rows. The comparison gives the tail and the finite relative loss with the stated action dependence. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Arbitrary commuting action with torsion-free lamp center and inverse words generating the acting group. Normalized tails, fixed-action uniformity, relative determinant comparison and rectangular obstruction. |
| argument | [Argument](#argument) | Displace noncentral coordinates first. For the other coordinates choose returns, separate determinant terms on new sites and test their rows on the same restricted spectral cut. Apply the finite family induction and undo the normalization. |
| dependency | [C2994](Yin_C_A2994_v1.md#decision-reviewed-comparison-count) | Implication (2) for the two restrictions and its uniform conclusion. |
| dependency | [C2985](Yin_C_A2985_v1.md#decision-reviewed-site-tail) | Centrality for unequal stabilizers, block presentation and uniform high-moment bound. |
| dependency | [C2983](Yin_C_A2983_v1.md#decision-reviewed-inverse-word) | Displacement using the noncentral coordinates and spectral comparison. |
| dependency | [C2982](Yin_C_A2982_v1.md#decision-reviewed-permutations) | Orbit estimate for a finite set of lamp sites. |
| dependency | [C2037](Yin_C_A2037_v1.md#decision-reviewed-finite-polynomial-test) | Power estimate for sparse Laurent polynomials used in (5). |
| dependency | [C2980 v2](Yin_C_A2980_v2.md#decision-reviewed-coset-count) | Inverse step on states, least-norm argument and polar comparison including (7a). |
| dependency | [C2987](Yin_C_A2987_v1.md#decision-reviewed-orbit-loss) | Kernel, normalization, relative logarithm and transfer of moments. |
| dependency | [C451](Yin_C_A0451_v1.md#decision-reviewed-determinants-and-center) | Nonnegative logarithm for an integral matrix on a sofic group. |
| support | [LS08, Theorem 1.1](../literature/pdf/LS08.pdf#page=1) | Attribution for Neumann's qualitative coset avoidance used in selecting the rows. |
| review | [R2988](../audits/reviews/Yin_R_A2988_v1.md#finding) | Independent review of both restrictions, the determinant and trace estimates, all conclusions, their uniformity and the actual source uses. |

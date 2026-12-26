---
author: Yin
---

# Observing an affine pencil through the smallest pair of row spaces

<a id="statement"></a>
## A scalar observation with additional channels

Let \(F\) be a finite extension of \(\mathbb C(z)\), with the [regular sheet convention](Yin_C_F0423_v1.md#curve).
Use \(A_0,\ldots,A_g\in M_D(F)\), \(g\ge1\), and assume
\[
                     U=\sum_{j=0}^g A_j\otimes U_j
\]
is invertible over \(F\) for some fixed complex matrices of a common order \(a_0\) with \(U_0=I\).
Fix a nonzero row \(a\in F^{1\times D}\).
For row spaces \(W,V\) over \(F\), take a pair of smallest equal dimension with \(WA_j\subset V\) for \(0\le j\le g\) and \(a\in V\).
Use row bases \(W_*,V_*\), of length \(l=\dim W=\dim V\), and write
\[
                         W_* A_j=L_j V_*,\qquad a=b V_* .
\]
This construction includes the [trace observation](Yin_C_F0493_v1.md#statement) when applied to copies of a pencil.
The tuple need not be strictly expanding.
It can include constant blocks and a common kernel of the noise maps.

Use the [independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) under (L-off), (D-trunc) with any coupling across sizes.
For an omitted set \(T_*\subset[n]\) let \(O=T_*^c\),
\[
 M=I_O\otimes A_0+\sum_{j=1}^g W_{j,O,O}\otimes A_j,\qquad
               \mathcal J=\sum_j\operatorname{ran}W_{j,O,T_*}.
\]
Write \(\mathcal J^d\) for \(d\) channel copies, and apply channel maps at every site.
Take \(0<\eta<1,\ \alpha>0\) and a dimension allowance \(\epsilon>0\).
On compact sets of regular sheets outside a fixed finite set of base points, there are constants \(C,\delta>0\) such that almost surely eventually the following holds simultaneously for every \(T_*\) of size at most \(\delta n\) containing all sites with some diagonal modulus above one.

There is a subspace \(\mathcal S\subset(\mathbb C^l)^O\) of dimension at most \(\epsilon n\).
For every \(I\subset O\) of at least \(\eta n\) sites and every \(Z\subseteq\mathbb C^I\) a subspace, there is a further space \(\mathcal V\subset(\mathbb C^l)^O\) of dimension at most \(C n^\alpha\dim Z\) with
\[
 \operatorname{dist}(V_*x,\mathcal S+\mathcal V)
  \le e^{C(\log n)^2}
       \big(\operatorname{dist}(Mx,\mathcal J^D)
                   +\operatorname{dist}((a x)|_I,Z)\big)               \tag{1}
\]
for every input \(x\) on \(O\).
The spaces can depend on the sample and \(T_*\), and are independent of level and sheet.
The space \(\mathcal S\) is common to all \(I,Z\).
The exceptional base points can depend on the tuple, the fixed row \(a\), the chosen pair and bases, the substitution and \(\eta\).
There is no bound required on the size of \(x\).
The purpose is recovery in the [singular evaluation question](../tasks/Yin_T_F0012_v4.md#axis-b-operators).

<a id="argument"></a>
## Finite row spaces over the base field

The full pair gives existence, and any pair with the inclusions has \(\dim W\le\dim V\) by tensoring with the substitution.
Thus \(\sum L_j\otimes U_j\) is invertible, by restriction of that same multiplication to the two equal spaces.
There is no proper equal pair for the \(L_j\) with \(b\) on its target side, by lifting in the two row bases.
The same dimension inequality works for subspaces of rows over the smaller field \(k=\mathbb C(z)\), using dimensions over \(k\), since the auxiliary matrices are complex.

For finite complex row spaces \(Q\subset F^{1\times l}\) put
\[
 R(Q)=\{w:w L_j\in Q\ \text{for all }0\le j\le g\},\qquad
                  \partial Q=\dim_{\mathbb C} Q-\dim_{\mathbb C}R(Q).
\]
Use the [minimum construction](Yin_C_F0493_v1.md#minimum) and [saturation argument](Yin_C_F0493_v1.md#saturation) with the tuple \(L_j\) and row \(b\).
Those proofs through [equation (6)](Yin_C_F0493_v1.md#noise) use only the fixed invertible substitution, the scalar row, and finiteness of the field extension.
We specify their choices, including the enlargement used here.
Take \(b_*\) the largest minimum boundary over finite spaces containing \(U_* b\) as \(U_*\) varies over finite complex subspaces of \(F\).
Such a largest value exists by clearing denominators over \(k\) as in the minimum construction.
Enlarge a maximizing \(U_*\) to contain one and a basis of \(F\) over \(k\).
This cannot lower the minimum or exceed its largest value.
Set \(U'=U_*+zU_*\), take \(Q_*\) of least complex dimension \(h_*\) among spaces containing \(U'b\) of boundary \(b_*\), and put
\[
          Q_m=\sum_{i=0}^m z^i Q_*,\qquad S_m=\sum_{i=0}^m z^i U'b .
\]
The cited proof gives \(\partial Q_m=b_*\), and for \(S_m\subseteq H\subseteq Q_m\)
\[
                 \partial H-b_*\ge\dim_{\mathbb C}(Q_m/H)/h_* .     \tag{2}
\]
Here the saturation argument uses only dimensions, intersections and the minimum dimension choice.
In particular it allows the row \(b\) to have entries in \(F\).

The limiting \(k\)-spans of \(R(Q_m),Q_m\) are an equal pair by the dimension count (6) cited above, and the second contains \(F b\).
In fact both are the full row spaces.
To see this intersect their simultaneous scalar translates by all \(f\in F^\times\).
Each translate is an equal pair over \(k\).
The coordinatewise sum and intersection of two such pairs are again pairs with the inclusions, and the dimension formula forces equality for both since both dimension differences have the same weak sign.
The intersection over all translates reduces to a finite intersection by finite dimension over \(k\).
It is an equal pair invariant under scalar multiplication by \(F\) with \(b\) in its target, so by minimality over \(F\) it is full.
This proves the assertion.

<a id="noise"></a>
## The finite drift on the common noise kernel

Put
\[
  N_m=\sum_{j>0} R(Q_m)L_j,\qquad
  N_\infty=\sum_{j>0}F^{1\times l}L_j,\qquad
  K_\infty=\bigcap_{j>0}\ker L_j .
\]
The **\(k\)-span** of \(N_m\) is \(N_\infty\) for all large \(m\), by the preceding full spans and finiteness.
The functional \(b\) is injective on \(K_\infty\).
Indeed a nonzero \(v\in K_\infty\cap\ker b\) would give the proper equal pair of rows annihilating \(L_0v\) and \(v\), since \(L_0v\ne0\) by the substitution.
Thus \(\dim_F K_\infty\le1\).

For any fixed \(t\), and all sufficiently large \(m\), we have
\[
          H\subset N_m,\quad \dim_{\mathbb C}(N_m/H)\le t
                     \quad\Longrightarrow\quad \partial H\ge b_* .   \tag{3}
\]
If \(K_\infty=0\), fit a nonzero common multiple of \(U_* b\) inside \(H\).
Indeed for any fixed finite list of rows in \(N_\infty\), clear denominators in a \(k\)-basis from some \(N_{m_0}\).
The resulting list and its successive translates by \(z\) through \(m-m_0\) all lie in \(N_m\), enlarging \(m_0\) initially to accommodate the cleared list.
This follows from \(zR(Q_j)\subset R(Q_{j+1})\).
Multiplying the list by one polynomial of degree at most \(m-m_0\) to land in \(H\) costs at most \(t\) complex linear conditions per row, so a nonzero choice exists.
Apply this to a basis of \(U_* b\) and use invariance of the minimum under a nonzero scalar factor.

If \(\dim_F K_\infty=1\), choose a row \(\lambda\) with \(\lambda L_0-b\in N_\infty\) by matching on \(K_\infty\).
Apply the same list argument to a basis of \(U_*\) times each of \(\lambda L_0-b\) and \(\lambda L_j\) for \(j>0\).
Let \(f\ne0\) be the resulting common multiplier.
Then \(H'=H+f U_* b\) gains \(\dim_{\mathbb C} U_*\) dimensions since \(b\notin N_\infty\).
The space \(R(H')\) contains both \(R(H)\) and \(f U_*\lambda\), with zero intersection since \(\lambda L_0\notin N_\infty\).
Hence \(b_*\le\partial H'\le\partial H\), proving (3).

Use the [dual construction](Yin_C_F0493_v1.md#dual), on the duals of \(Q_m,R(Q_m),S_m\), with the same maps \(D_m,B_{mj},T_m\) dual to right multiplication by \(L_0,L_j\) and to inclusion of \(S_m\), respectively.
The finite common kernel \(K_m=\operatorname{ann}(N_m)\) can have growing dimension.
For every subspace \(E\) of the dual of \(Q_m\), its image dimension gain for the drift and noises together is
\[
     \dim\left(D_m E+\sum_{j>0}B_{mj}E\right)-\dim E
                         =\partial(\operatorname{ann}E)-b_* ,
\]
where the annihilator is in \(Q_m\) and dimensions are complex.
Taking \(E=K_m\) and using (3) gives injectivity of \(D_m\) there.
For \(E\subseteq\ker T_m\) the gain is at least \(\dim E/h_*\) by (2), showing \(K_m\cap\ker T_m=0\).

For the [weighted inequality](Yin_C_F0493_v1.md#statement), use \(V_0=K_m^\perp,\ V_1=\ker T_m\) and \(P_0\) the projection off \(D_m K_m,\ P_1=I\).
Denote the dimension differences in that inequality by \(d_0,d_1\) for \(E_0\subseteq V_0,E_1\subseteq V_1\).
The annihilator of \(E_0+K_m\) has codimension \(\dim E_0\) in \(N_m\).
Thus the same dual calculation gives
\[
      d_0\ge-b_*,\quad d_0\ge0\ \text{if }\dim E_0\le t,\qquad
      d_1\ge\max\left(\frac{\dim E_1}{h_*},
                              \frac{\dim E_0}{g}-\dim E_1\right).
\]
Indeed the first two bounds use the gain for \(E_0+K_m\) with exactly \(D_m K_m\) projected out, using (3) for the second.
The last term follows from injectivity of the combined noise map on \(E_0\).
Then \(d_1>0\) for every nonzero pair, and \(d_1\ge\dim E_0/(g(h_*+1))\).
Take \(0<\rho<\min(\eta/3,1/4)\), then \(t>g(h_*+1)b_*/\rho\) and finally \(m\) sufficiently large for (3).
This proves \((1-v)d_0+v d_1>0\) for \(\rho\le v\le1-\rho\).

<a id="reconstruct"></a>
## Recovering the coordinates omitted by the noise

Apply the [two-type estimate](Yin_C_F0494_v1.md#statement) with the [free omitted columns](Yin_C_F0495_v1.md#omissions) to the finite maps just obtained, retaining \(\lceil\rho n\rceil\) of the observed sites.
For every sufficiently small \(\theta>0\), with \(\delta\) sufficiently small this gives recovery of the finite input coordinates off at most \(\theta n\) ordinary sites, with operator norm cost \(n^2\).
The estimate with omitted columns uses only the weighted inequality and fixed map identities just verified, allowing arbitrary free columns supported on \(T_*\) in the observation equations.

More precisely the [evaluation argument](Yin_C_F0495_v1.md#lift) up to its last left inverse recovers the evaluation on \(N_m\) off that exceptional set depending on the observation sites, with error at most \(C n^2\) times the two discrepancies in (1) and an additional space of dimension \(C\dim Z\).
Indeed multiplication by \(W_*\) sends the original residual modulo \(\mathcal J^D\) to the \(L_j\) residual on \(x'=V_*x\), and the observed scalar is \(b x'\).
Taking evaluation of the rows of \(Q_m\) at \(x'\) gives the finite dual input, projected off \(K_m\) at unobserved sites.
Its noise images are unchanged, and the change in its drift is killed by \(P_0\) there.
The evaluation of \(S_m\) is the observed scalar times a fixed vector of functions, so the images of \(Z\) in all copies of the dual of \(S_m\) cost only \(C\dim Z\).
Projecting the recovered inputs off \(K_m\) is restriction of evaluation to \(N_m\) up to a fixed linear isomorphism.
Since \(N_m\) spans \(N_\infty\) over \(F\), this recovers any fixed quotient of \(x'\) over \(F\) killing \(K_\infty\), with bounded channel maps away from a finite set on regular compacts.
For level independence take all constant channel matrix units applied to the additional space, as in the evaluation argument.

Remove \(K_\infty\) from the domain and \(L_0 K_\infty\) from the target by passing to the two quotient spaces.
The substitution remains invertible on the quotient because the removed part is an isomorphism there.
Continue until the noise maps have zero common kernel or no channels remain.
At each step choose bases over \(F\), giving a system of the form
\[
                 \begin{pmatrix} I & B(z,W)\\0&C(z,W)\end{pmatrix}
\]
after domain and target changes, with the first column group corresponding to the removed kernel and \(B,C\) affine in the letters.
If the initial kernel is zero keep the original system.
The final quotient is among those just recovered off the observation-dependent exceptional sites.
Its residual modulo the omitted ranges is bounded by the original one times a fixed constant.
For this quotient use [the common set](Yin_C_F0495_v1.md#exterior) and [iteration](Yin_C_F0495_v1.md#iteration).
They require only bounded coefficients and a bounded left inverse of the stacked noise maps, available after deleting finitely many levels.
This gives a common coordinate space on at most \(2\theta n\) sites, cost \(C n^\alpha\dim Z\) in other dimensions and precision \(e^{C(\log n)^2}\).
For the empty final quotient this step is vacuous.

Recover the removed groups in reverse order from their equations with identity coefficient.
For each such group add the corresponding copies of \(\mathcal J\) to the common space.
Apply to each existing space the finitely many channel matrix units tensored with \(I\) or an ordinary \(W_{j,O,O}\), retaining the original spaces as well.
This suffices for all levels, since the drift and noise coefficients and the basis changes are bounded on the regular compact set.
Each step costs a fixed dimension factor and \(O(1+n^3)\) in precision by the ordinary norm bound, since all large diagonal sites belong to \(T_*\) and the zero-diagonal parts have polynomial norm by summation of the squared Frobenius tail at \(n^2\).
The number of steps and the dimension factors for these reverse substitutions depend only on the tuple and bases.
Take \(\theta\) sufficiently small and then \(\delta\) sufficiently small, using \(\dim\mathcal J\le g\delta n\).
This gives (1) and the required dimensions.

## Current assessment

[Selected decision](#decision-rows-reviewed)

## Assessment history

### Decision rows-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T14:43 |
| status | open |
| reason | The enlargement over the base field, the common kernel argument and the reconstruction in reverse order await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Smallest pair](#statement) | Common low dimensional space and level-independent recovery of the indicated rows for a nonshrunk pencil with the given regular substitution. |
| argument | [Minimal spaces](#argument) | Whole proof, including passage from the rational to the coefficient field. |
| support | [Kernel](#noise) | Weighted inequality without a joint kernel hypothesis. |
| support | [Recovery](#reconstruct) | Partial finite observations, quotient iteration and restoring the removed coordinates. |
| dependency | [regular sheet convention](Yin_C_F0423_v1.md#curve) | Finite extension and the compact sets for the field entries. |
| dependency | [weighted inequality](Yin_C_F0493_v1.md#statement) | Trace observation and dimensions used in the two-type test. |
| support | [independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Independence and qualitative entry conditions. |
| support | [singular evaluation question](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Motivation from systems with an additional pencil. |
| dependency | [minimum construction](Yin_C_F0493_v1.md#minimum) | Nonnegative boundary and finite upper bound over a finite extension. |
| dependency | [saturation argument](Yin_C_F0493_v1.md#saturation) | Minimum choice and the proportional gain for subspaces containing all observed translates. |
| dependency | [equation (6)](Yin_C_F0493_v1.md#noise) | Equality of dimensions of the two limiting spans over the rational base. |
| dependency | [dual construction](Yin_C_F0493_v1.md#dual) | Dual maps, projection and dimension counts. |
| dependency | [two-type estimate](Yin_C_F0494_v1.md#statement) | Uniform finite maps with weighted positive dimension gain. |
| dependency | [free omitted columns](Yin_C_F0495_v1.md#omissions) | Uniform omitted columns and recovery except on a set depending on the observations. |
| dependency | [evaluation argument](Yin_C_F0495_v1.md#lift) | Evaluation on the finite dual and choice of constant channel maps. |
| dependency | [the common set](Yin_C_F0495_v1.md#exterior) | Common set and exterior bounds independent of the observation sites. |
| dependency | [iteration](Yin_C_F0495_v1.md#iteration) | Iteration for a quotient with stacked noises injective. |

### Decision rows-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T14:57 |
| status | proved |
| reason | The independent review verifies the equal pairs over the two fields, the codimension test in the finite noise span, and the reconstruction of each removed group. The exceptional set can depend on the fixed observation row, now named explicitly with the other fixed data. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Smallest pair](#statement) | Common low dimensional space and level-independent recovery of the indicated rows for a nonshrunk pencil with the given regular substitution. |
| argument | [Minimal spaces](#argument) | Whole proof, including passage from the rational to the coefficient field. |
| support | [Kernel](#noise) | Weighted inequality without a joint kernel hypothesis. |
| support | [Recovery](#reconstruct) | Partial finite observations, quotient iteration and restoring the removed coordinates. |
| dependency | [regular sheet convention](Yin_C_F0423_v1.md#curve) | Finite extension and the compact sets for the field entries. |
| dependency | [weighted inequality](Yin_C_F0493_v1.md#statement) | Trace observation and dimensions used in the two-type test. |
| support | [independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Independence and qualitative entry conditions. |
| support | [singular evaluation question](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Motivation from systems with an additional pencil. |
| dependency | [minimum construction](Yin_C_F0493_v1.md#minimum) | Nonnegative boundary and finite upper bound over a finite extension. |
| dependency | [saturation argument](Yin_C_F0493_v1.md#saturation) | Minimum choice and the proportional gain for subspaces containing all observed translates. |
| dependency | [equation (6)](Yin_C_F0493_v1.md#noise) | Equality of dimensions of the two limiting spans over the rational base. |
| dependency | [dual construction](Yin_C_F0493_v1.md#dual) | Dual maps, projection and dimension counts. |
| dependency | [two-type estimate](Yin_C_F0494_v1.md#statement) | Uniform finite maps with weighted positive dimension gain. |
| dependency | [free omitted columns](Yin_C_F0495_v1.md#omissions) | Uniform omitted columns and recovery except on a set depending on the observations. |
| dependency | [evaluation argument](Yin_C_F0495_v1.md#lift) | Evaluation on the finite dual and choice of constant channel maps. |
| dependency | [the common set](Yin_C_F0495_v1.md#exterior) | Common set and exterior bounds independent of the observation sites. |
| dependency | [iteration](Yin_C_F0495_v1.md#iteration) | Iteration for a quotient with stacked noises injective. |
| review | [Independent review](../audits/reviews/Yin_R_F0626_v1.md#finding) | Independent review of recovery from a fixed scalar observation for an affine system with additional channels. |

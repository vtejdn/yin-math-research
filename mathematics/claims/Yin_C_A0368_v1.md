---
author: Yin
---

# An upper bound from the difference of the two off-diagonal equations on the same endpoints

## Statement

Use the two original affine matrices with coordinate anchors and a common scale \(s\) from the [mixed return test](Yin_C_A0360_v1.md#a-finite-signed-return-beyond-the-cover).
At a common order \(n\), let \(P_n=(I-AA^*/s)^n,\ Q_n=(I-B^*B/s)^n\) on the original group \(G\).
Write \(a_i=(P_n)_{ii}\), \(d_i=(Q_n)_{ii}\) at the indicated anchors.
For a set \(S\) of original endpoints let \(M_S\) retain the corresponding Fourier coefficients, as an orthogonal projection on group \(L^2\).
For any \(\lambda>0\) compute
\[
 e_\lambda=\|M_S[\lambda(a_1-a_2)-(a_1d_2-a_2d_1)]\|_2,\qquad
 N_S=-\operatorname{Re}\langle M_S a_1,M_S a_2\rangle.
\]
If the two [constant off-diagonal identities](Yin_C_A0358_v1.md#lifting-the-three-witnessed-tensors) hold with numerical multipliers \(U_{ij},V_{ij}\), put
\(b=\sum_{ij=12,21}(\|U_{ij}\|_{\rm HS}+\|V_{ij}\|_{\rm HS})\).
Then at every order on the same endpoint set,
\[
       4N_S\ \le\
       \lambda^{-2}\bigl(e_\lambda+b\sqrt{s/(2n+1)}\bigr)^2
                    -\|M_S(a_1+a_2)\|_2^2.                         \tag{1}
\]
All terms use finite word supports, the needed endpoint identifications and membership in the specified set on those supports.
For \(S=J\setminus C_G(h)\) compare (1) with the [finite lower bound](Yin_C_A0365_v1.md#a-finite-exclusion-from-bounds-on-the-two-projection-columns) for a complete system.
Interchange the two graphs by taking adjoints if the reference pair is suppressed on the second side.
For the reference group \(H\) obtained by imposing the maximal root of a known relation, removing the equal reference lifts from \(N_S\) adds to each bound the correction
\[
      \operatorname{Re}\sum_{\bar v\in S}\overline{a_{1,H}(v)}a_{2,H}(v).
\]
Its modulus is at most \(\|a_{1,H}\|_2\|a_{2,H}\|_2\), which tends to zero on a suppressed side.
Thus an upper deficit on this endpoint set persists with the stated correction after removing that relation and all its consequences.

## Compressing both equations on the same set

The scalar \(a_i d_j\) is an entry of \(P_n\alpha_i\beta_jQ_n\).
Inserting the formal identity \(\alpha_i\beta_j=AU_{ij}+V_{ij}B\) and using \(\|P_nA\|,\|BQ_n\|\le\sqrt{s/(2n+1)}\) gives \(\|a_i d_j\|_2\le(\|U_{ij}\|_{\rm HS}+\|V_{ij}\|_{\rm HS})\sqrt{s/(2n+1)}\).
This uses the ordinary numerical Hilbert--Schmidt norms of the multipliers and the unnormalized coordinate trace for the regular Hilbert--Schmidt norm.
Restriction to \(S\) is contractive in \(L^2\).
Consequently \(\lambda\|M_S(a_1-a_2)\|_2\le e_\lambda+b\sqrt{s/(2n+1)}\).
Subtracting \(\|M_S(a_1+a_2)\|_2^2\) from the squared difference norm gives \(4N_S\), proving (1).
Folding a pair of reference coefficient lists sums over all ordered lifts \(v,w\) with \(\bar v=\bar w\in S\).
Deleting \(v=w\) in their negative real cross product gives exactly the correction in the statement.

The bound on \(b\) can be fixed from the pencils before testing solvability.
Let \(\mathcal F(U,V)=(A_0U+VB_0,(A_gU+VB_g)_g)\) on the direct sums of numerical matrix spaces with Hilbert--Schmidt norms.
For each target \((\alpha_i\beta_j,0,\ldots,0)\) of norm one in its image, the minimum-norm preimage has pair norm at most \(\|\mathcal F^\dagger\|\).
Thus \(b_*=2\sqrt2\|\mathcal F^\dagger\|\) is an upper bound for some choices if both identities hold.
Inequality (1) uses no general bound on \(e_\lambda\).
For example if \(d_2=a_1,d_1=a_2\) and \(a_1+a_2=\lambda I\), then \(a_1d_2-a_2d_1=\lambda(a_1-a_2)\) and \(e_\lambda=0\).

## Two positive returns and enough negative mass before testing the two equations

Take \(G=F(a,b,t,z_1,z_2,z_3,z_4)\rtimes\langle c\rangle\), where \(c\) inverts \(t\) and fixes the other free generators.
This group is torsion-free by the quotient onto \(\mathbb Z\) and the free kernel.
Put \(k=c^{-1}\), \(D=\operatorname{diag}(1,-1)\), and define a column and a row by
\[
       u=(1-t,\ c(1+t))^{\mathsf T},\qquad
       w^*=(1+t,\ (1-t)k).
\]
Thus \(u,w\) are columns, \(u^*u=w^*w=4\), and \(w^*Du=0\).
In fact \(Duu^*D+ww^*=4I\), either by multiplication or by orthogonality of the two ranges of regular dimension one each.
Use as columns of \(A\) the ten \(ur\) with
\[
 r\in\{1,t^{-1},k,t^{-1}k,a,b,z_1,z_2,z_3,z_4\},
\]
and as rows of \(B\) the ten \(v w^*\) with
\[
 v\in\{1,t^{-1},c,ct^{-1},a,b,z_1,z_2,z_3,z_4\}.
\]
Mark every distinct nonidentity group element occurring as a monomial in these matrices, together with the displayed free generators and \(c\) if needed.
The entries are affine on these marking positions.
Independently mix the three columns and the three rows indexed by \(1,a,b\) using a constant unitary Fourier matrix of size three with constant first column and first row.
Use these mixed bases for the graphs.
Unitary changes of relation coordinates preserve the two positive matrices and existence of constant multipliers.

The graphs both have \(k\) as an open label through the mixed column or row with constant Fourier coefficients.
Parallel terms of its first anchor entry give loops generating \(a,b,t\) on each graph.
Hence \(h=tk\) is a common open label.
The intersection \(J\) of the four closed-label groups contains \(t\) because the groups at anchor two are conjugated by \(k\), which inverts \(t\).
Both \(t\) and \(t^{-1}\) fail to commute with \(h\).
Thus disjointness in a finite quotient cannot separate the two open-label sets.

The formal diagonal difference holds.
Indeed
\[
              D=\tfrac14 uu^*D+\tfrac14 Dww^* .
\]
Every term of the two entries of \(u^*D\) is one of the right translates in \(A\), and every term of \(Dw\) is one of the left translates in \(B\).
Thus both summands are constant combinations \(AU_0,V_0B\) after expansion.
This is also an identity in the formal variables since each group element in the affine expansion has its own distinct marking position.

There are actual bounded endpoints for the diagonal equation.
Take the semicircle projection \(p=\mathbf1_{\{\operatorname{Im}z>0\}}(t)\), and put
\[
 x=\sqrt2\,p(1+t,-(1-t)k),\qquad y^*=\sqrt2\,Du p .
\]
Here the two entries of the column \(y^*\) are \(y_i^*\).
One has \(xA=0,\ B y^*=0,\ cpc^{-1}=1-p\).
The right supports of both \(x_i,y_i\) are \(p\) at the first anchor and \(1-p\) at the second.
This follows from the full support of \(1\pm t\) and their commutation with \(p\).
The translation spans are therefore the two complementary spaces with these right supports.
For \(i\ne j\), \(x_i y_j^*=0\), while both diagonal products equal \(2p(1-t^2)\) with trace one by integration of the Haar law of \(t\).
Thus the vectors are biorthogonal.
To recover the actual diagonal commutator, expand the constant identity \(D=AU_0+V_0 B\) on \(x,y^*\).
The constant terms give the tensor \(x_1\otimes y_1^*-x_2\otimes y_2^*\).
Substituting \(xA=0,\ B y^*=0\) and \(A_gU_0+V_0 B_g=0\) expresses it as the sum over \(g,l\) of
\((x A_g)_l\otimes g(U_0y^*)_l-(x A_g)_l g\otimes(U_0y^*)_l\).
These generator balances give a finite-rank commutator sum in the original regular representation.
The displayed finite pencils use the ten chosen relations on these endpoint vectors.

## A finite cutoff on the two noncommuting endpoints

Use the known relator \(X_{ct}(X_cX_t)^{-1}\) in the free marking.
It is primitive by substitution for \(X_{ct}\), and after imposing it \(H\) is free on the remaining positions.
The scale \(s=1601\) exceeds the squared sum of the numerical coefficient norms of either pencil, since there are forty monomial occurrences before the constant unitary change.
On \(H\) the four columns of \(A\) indexed by \(z_i\) have sixteen pairwise distinct free letters as terms, none eliminated by the relator.
The same holds for the four rows of \(B\) indexed by \(z_i\), where distinctness within each list follows from free-by-cyclic normal form.
The bipartite convolution graph of this submatrix in the regular representation is a forest, since a nonbacktracking circuit would give a nonempty freely reduced word in these independent labels.
From the two anchor coordinates to the four relation coordinates the degrees are eight and four.
Root each component at an anchor vertex.
For the operator from anchor vectors to relation vectors, split according to the parent and child edges at every relation vertex.
Each anchor is the parent of at least seven relation vertices, whereas each relation vertex has three anchor children and each nonroot anchor has only one parent.
The two maps therefore have respectively norm bounded below by \(\sqrt7\) and norm bounded above by \(\sqrt3\), irrespective of the edge signs.
The entire map is bounded below by \(\sqrt7-\sqrt3\).
Consequently \(AA^*,B^*B\ge(\sqrt7-\sqrt3)^2 I\) on the reference group.

On \(G\) the exact identities \(AA^*=10uu^*\), \(B^*B=10ww^*\) give
\[
  P=I-uu^*/4,\quad Q=I-ww^*/4,\quad
  P_n=P+\rho(I-P),\quad Q_n=Q+\rho(I-Q),\qquad
  \rho=(1-40/s)^n .
\]
Here \(Q=I-DPD\), so the two open entries coincide, \(T=P_{12}=Q_{12}=(t-t^{-1})k/4\).
The diagonal entries of \(P\) are \(f=(2+t+t^{-1})/4\) and \(1-f\).
Set \(S=J\setminus C_G(h)\).
Only \(t,t^{-1}\) contribute to \(N_S\), and
\[
       N_S=(1-\rho)^2/8,\qquad |\widehat T(h)|^2=1/16 .
\]
The two numerical heat matrices on \(G\) have equal diagonal entries \((1+\rho)/2\) and zero off-diagonal trace.
On \(H\) both heat operators have norm at most \(\exp(-n(\sqrt7-\sqrt3)^2/s)\).
For the endpoint vectors above one has \(xx^*=y y^*=8p\), where \(y\) is the row \((y_1,y_2)\).
Each individual vector has squared norm two and the two vectors on each row have orthogonal right supports.
Thus on both sides the [dual Gram matrix](Yin_C_A0361_v1.md#two-dual-columns-and-the-finite-matrix-bound) for this pair of two-coordinate bases is \(16I_2\).
For \(n\ge 64s\) both reference heat norms and \(\rho\) are below \(1/1000\).
The two positive relative matrices exceed their cutoff \(I_2/32\), and the correction from equal reference lifts has modulus below \(10^{-6}\).
The actual negative contribution after deleting those lifts exceeds \(1/10\), exceeding the required limiting open coefficient squared \(1/16\).
These numerical tests already allow a strictly negative diagonal product at each of the two responsible endpoints.

At the same orders \(d_2=a_1,d_1=a_2\), and \(a_1+a_2=(1+\rho)I\).
Thus \(e_{1+\rho}=0\) in (1), and its last squared norm is zero as the chosen set omits the identity.
At any integer \(n\ge 64s(1+b_*^2)\), the two off-diagonal equations would force \(N_S<1/512\).
This contradicts the exact value at those same endpoints, with the same equal-lift correction on both sides.
The cutoff is explicit from the finite coefficient matrix \(\mathcal F\) above.
In this group the individual operator compressions also have squared norm \(\|P\alpha_1\beta_2 Q\|_2^2=\tau(f^2)=3/8\) and \(\|P\alpha_2\beta_1 Q\|_2^2=\tau((1-f)^2)=3/8\).
Thus this example has neither off-diagonal formal identity for the chosen pencils.
Its connected nonabelian path patterns, diagonal commutator and both old return inequalities give a finite calibration of the additional joint upper bound.

For the displayed ten relation positions one can take the concrete order \(n=102464=64s\).
Here is a direct bound \(\|\mathcal F^\dagger\|\le1\) for the finite coefficient map of these pencils.
Undo the two unitary basis changes, which preserve its singular values in the numerical Hilbert--Schmidt spaces.
Index the forty input coordinates in two lists by \(U_{p1},U_{p2}\) and \(V_{1p},V_{2p}\), respectively, with \(p=1,\ldots,10\) in the order of the displayed translates.
Each column has squared norm four.
Columns on the \(U\) side have disjoint matrix entries when the second index differs, and columns on the \(V\) side have disjoint entries when the first index differs.
For a reproducible calculation the columns are the signed indicator lists of the terms of \((ur_p)e_j^*\) and \(e_i(v_p w^*)\), indexed by the triple (output row, output column, original marked monomial).
Pair these lists at equal triples, including those with identity monomial.
On each list the sums of the absolute off-diagonal Gram entries, in pairs at each \(p\), are
\[
 (4,3),\ (4,3),\ (3,4),\ (3,4),\
 (1,0),\ (1,0),\ (1,0),\ (1,0),\ (1,0),\ (1,0).
\]
The eight columns of sum four constitute a separate Gram block.
In order \(U_{11},U_{21},U_{32},U_{42}\) and \(V_{11},V_{12},V_{23},V_{24}\), its two diagonal blocks are \(4I_4\), and pairing equal triples gives the upper right block
\[
 \begin{pmatrix}0&1&2&1\\-1&0&1&2\\2&-1&0&-1\\-1&2&1&0\end{pmatrix}.
\]
Negating the first column and the third row gives the real symmetric circulant with first row \((0,1,2,1)\), whose eigenvalues are \(4,-2,0,-2\).
The eigenvalues of the eight-square block are four plus or minus its four singular values.
Thus its smallest positive eigenvalue is two, and the remaining Gram block is at least \(I\) by diagonal dominance.
This gives the claimed inverse bound.
Since \(b_*^2\le8\), (1) at \(n=64s\) would give \(N_S<1/64\), below the required \(1/16\) and the actual value exceeding \(1/10\).
At \(n=922176=576s\) it would give \(N_S<1/512\).

## Completing the two first-translate lists

The same exclusion works with bases of all first-translate relations of the displayed two pairs of vectors on this marking.
First, each displayed list is linearly independent as a list of coefficient relations.
For the unitarily unmixed \(A\) this follows from the distinct translates \(r\) and injectivity of multiplication by \(1-t\), and for \(B\) it follows from the distinct \(v\) and injectivity of right multiplication by \(1+t\).
The unitary changes preserve independence.
Extend each mixed list to a basis of its finite coefficient relation space while retaining the displayed entries.
The extended matrices are denoted \(A',B'\).

The group is free-by-cyclic, so every nonzero complex group-ring scalar is an affiliated unit by [Linnell's theorem](../audits/literature/Lin93/Yin_U001.md#lin93-u001).
For any relation column \(d\) with \(xd=0\), the group-ring scalar \((1+t,-(1-t)k)d\) vanishes, since \(p\) times it is zero.
The row \((1+t,-(1-t)k)\) annihilates \(u\) and has full regular row rank.
Its kernel is the closed range of \(u\) by the regular dimension one of both.
Consequently extending \(A\) leaves its closed image unchanged, since the original columns already span this range.
For an additional row \(e\) of \(B'\), the same argument applied to \((eDu)p=0\) gives \(eDu=0\).
Since the kernel of \(B\) is the closed range of \(Du\), extending \(B\) leaves its kernel unchanged.
Both extended projections on \(G\) are therefore exactly the same \(P,Q\).
Their individual diagonal entries \(f,1-f\) have full scalar support, so the stacks of the two compressed anchor columns and of the two rows have respectively full column and row rank.
This gives both [stacked rank increments](Yin_C_A0358_v1.md#statement) on the original group.
The formal diagonal identity persists through the same old multipliers extended by zeros.

Choose a sufficiently large common heat scale \(s'\) for \(A',B'\), and define \(b_*'\) by their finite coefficient map.
All earlier graph paths remain present because the original mixed basis elements were retained.
The new set \(S'=J'\setminus C_G(h)\) still contains \(t,t^{-1}\) and omits the identity.
Adding columns to \(A\) and rows to \(B\) increases their positive matrices.
The original spectral gap on the respective range complements is at least 40 and the reference gap remains at least \((\sqrt7-\sqrt3)^2\).
On \(G\) the extended heat entries are within \(\rho'=\exp(-40n/s')\) in operator norm of the corresponding entries of \(P,Q\).
At the limit \(a_1-a_2=a_1d_2-a_2d_1\) holds for those entries.
Telescoping the two products of contractions therefore gives \(e_1\le 6\rho'\), and replacing the two factors in the restricted diagonal inner product gives \(N_{S'}\ge 1/8-2\rho'\).
At every integer \(n\ge64s'(1+(b_*')^2)\) the original approximation error is below \(1/1000\), so (1) would give \(4N_{S'}<(6/1000+1/\sqrt{128})^2\).
The actual value has \(4N_{S'}\ge4(1/8-2/1000)\).
The suppressed reference corrections have modulus below \(10^{-6}\), while both positive cutoffs and the required negative mass \(1/16\) still pass.
Thus the example also realizes the stated finite-order discrepancy for complete first-translate lists of these actual bounded vectors.

## Assessment history

### Decision the-same-two-noncommuting-endpoints-at-a-fixed-order

| Field | Value |
| --- | --- |
| date | 2026-11-28T15:24 |
| status | proved |
| reason | Polarization of the two projected affine equations yields a finite upper bound. The explicit marked example forces a contradiction on the two endpoints contributing to the negative mass. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Polarization of the two projected affine equations yields a finite upper bound. The explicit marked example forces a contradiction on the two endpoints contributing to the negative mass. |
| argument | [Compressing both equations on the same set](#compressing-both-equations-on-the-same-set) | The common Fourier restriction, the sign of the lift correction and the finite multiplier bound. |
| argument | [Two positive returns and enough negative mass before testing the two equations](#two-positive-returns-and-enough-negative-mass-before-testing-the-two-equations) | A nonabelian intersection, actual bounded vectors and the finite-rank diagonal commutator. |
| argument | [A finite cutoff on the two noncommuting endpoints](#a-finite-cutoff-on-the-two-noncommuting-endpoints) | The reference forest, explicit Gram calculation and the two numerical cutoffs. |
| argument | [Completing the two first-translate lists](#completing-the-two-first-translate-lists) | Preservation of the projections and the finite exclusion on complete relation bases. |
| dependency | [A finite signed return beyond the cover](Yin_C_A0360_v1.md#a-finite-signed-return-beyond-the-cover) | Uniform heat bounds on a fixed affine identity and a common scale. |
| dependency | [Lifting the three witnessed tensors](Yin_C_A0358_v1.md#lifting-the-three-witnessed-tensors) | The two finite affine multiplier equations. |
| dependency | [A finite exclusion from bounds on the two projection columns](Yin_C_A0365_v1.md#a-finite-exclusion-from-bounds-on-the-two-projection-columns) | Finite approximation errors at the two original anchors. |
| dependency | [Two dual columns and the finite matrix bound](Yin_C_A0361_v1.md#two-dual-columns-and-the-finite-matrix-bound) | Reference suppression, the two positive cutoffs and dual Gram normalization. |
| dependency | [lin93-u001](../audits/literature/Lin93/Yin_U001.md#lin93-u001) | Scalar injectivity and complex matrix integrality for the free-by-cyclic group. |
| dependency | [Statement](Yin_C_A0358_v1.md#statement) | The original regular rank increments for coordinate anchors. |
| review | [The same two noncommuting endpoints at a fixed order](../audits/reviews/Yin_R_A0248_v1.md#the-same-two-noncommuting-endpoints-at-a-fixed-order) | Independent review of the fixed argument and its used interfaces. |

## Current assessment

[Selected decision](#decision-the-same-two-noncommuting-endpoints-at-a-fixed-order)

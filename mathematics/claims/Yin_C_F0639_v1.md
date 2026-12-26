---
author: Yin
---

# A fixed cutoff for common tests on repeated strict factors

<a id="statement"></a>
<a id="target"></a>
## A fixed rank for each type

Work on [Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) under the hypotheses, flag, common coordinates and ordinary site convention of [the joint logarithmic cutoff](Yin_C_F0632_v1.md#statement).
In particular \(Q(s)\) is injective, the arrays satisfy (L-off) and (D-trunc) with arbitrary cross-size coupling, and the evaluation is \(R=D_{\rm out}-C Q^\dagger B\).
The list of nonconstant types can have repetitions and the extensions between factors need not split.
Omit the empty list, for which the determinant maximum is one.

One can choose an enlargement \(E\) of \(E_0\), of dimension \(o(n)\), independent of the level, and use \(X_a=Y_a=E^{p_a}\) so that
\[
        \log^+ b_{d_0}(Z)
              \le 151 n/(\log n)^6,\qquad
        b_j(Z)=\inf_P s_j^\downarrow(P Z P^{-1}),\quad
        P=\bigoplus_a P_a\otimes I,\quad P_a\in{\rm GL}_{m_a}(\mathbb C).
                                                                    \tag{1}
\]
Here \(d_0\) is fixed and \(Z\) is the compressed inverse of the changed completed matrix \(U_M N_z V_M\).
One may take \(d_0=1+100M^4(t+1)\), with \(M=\sum_a m_a\) and \(t\) specified [with the probes](#probes).
The estimate holds almost surely outside area tending to zero on every regular compact set, simultaneously over sheets, on an extension by the auxiliary variables below.
The finitely many base exclusions are those needed for the fixed algebraic systems, the minimal row constructions at the observation fractions used below and their regular compact bounds.
It persists under further common compressions by the intertwining of the two similarities.
Consequently one can use the fixed rank \(M(d_0-1)\) per type in the [common determinant comparison](Yin_C_F0628_v1.md#statement).
The oscillation of those fixed-rank tests remains open.

The issue with applying [the single-block proof](Yin_C_F0625_v1.md#cube) directly is that one member's similarity can arbitrarily amplify a source normalized at another member.
We use a tuple \(U=(U_a)_a\) of arbitrary multiplicity matrices on the sources, including singular matrices.
The [left column estimate](#left) works for every \(U\) at each of the good centers, so no bases are compared across members.
After recovery we obtain for every \(U\) a row test of the original compressed matrix on inputs weighted by \(U\).
Two points require additional arguments.
The [marked observations](#subspaces) must preserve the linear restrictions specified by \(U\), even though \(U\) may have no regular dependence on the level.
We also need [a second estimate on many Gaussian vectors](#many) because the enlarged projection is chosen using the same vectors being tested.
The next finite-dimensional observation explains the order of the quantifiers.

<a id="argument"></a>
<a id="matrix"></a>
## A criterion allowing singular weights on the input

Let \(B_1\) be any block matrix with output blocks \(\mathbb C^{m_a}\otimes H_a\) and input blocks \(\mathbb C^{m_a}\otimes K_a\) for the same types, with finite-dimensional Hilbert spaces \(H_a,K_a\).
Use \(P B_1 P^{-1}\) and \(b_j(B_1)\) with the corresponding two sizes of identities.
Write \(\mathcal U=\bigoplus_a U_a\otimes I_{K_a}\), where each \(U_a\) is \(m_a\)-square.
Write \(B_{1,a}\) for the block row.
Suppose that for every \(\max_a\|U_a\|=1\) there exist a type \(a\) and a row \(r\) on its multiplicity space with
\[
      \|r U_a\|\ge1,\qquad
      s_\nu^\downarrow((r\otimes I)B_{1,a}\mathcal U)\le H .           \tag{2}
\]
Then \(b_{1+M^4\nu}(B_1)\le C_M H\).
This includes unbounded choices of \(r\).

Indeed for each block \(a,b\) write
\[
               T(c)=\sum_{\gamma,\mu}c_{\gamma\mu} B_{1,a\gamma,b\mu}.
\]
Use [the maximum determinant argument (5)](Yin_C_F0632_v1.md#balance) on the coefficient space of dimension \(m_a m_b\), with \(g(c)=s_\nu^\downarrow(T(c))\).
There is a common orthogonal projection \(R_{ab}\) on \(K_b\), of codimension at most \(m_a m_b(\nu-1)\), with
\[
                  \|T(c)R_{ab}\|\le 2m_a m_b g(c)
                                      \quad\text{for all }c.
\]
The same proof uses the operator norm in place of Hilbert–Schmidt norm since \(g(c)\) is the minimum after deleting at most \(\nu-1\) input directions.
Replace each block by its restriction on the right by \(I_{m_b}\otimes R_{ab}\), extended by zero.
This changes the matrix by rank at most \(M^4\nu\), also after any similarity.

Take a maximum-volume basis of the span of the matrices
\[
               (y^* B_{1,a\gamma,b\mu}R_{ab} x)_{\gamma,\mu},
                     \qquad \|x\|,\|y\|\le1 ,
\]
from that compact set, denoting the list by \(A_{abj}\).
Every such matrix has coordinates bounded by one on the list.
Thus the norm after the replacement and similarity is at most \(C_M\max_{a,b,j}\|P_a A_{abj}P_b^{-1}\|\), by testing each single-copy block on unit vectors.
Use zero for an empty maximum.
Consider the positive linear map
\[
                 \Phi(G)_a=\sum_{b,j} A_{abj} G_b A_{abj}^*
\]
on tuples of square matrices.
For \(u>0\) put \(G_N=\sum_{j=0}^N u^{-j}\Phi^j(I)\).
If these partial sums are bounded, they increase to \(G\ge I\) with \(\Phi(G)\le u G\).
Then [conjugating by the positive square roots](Yin_C_F0127_v1.md#a-positive-stability-certificate-on-the-full-hermitization) gives the desired bound, since \(P_a=G_a^{-1/2}\) makes every indicated norm at most \(\sqrt u\) by the individual inequalities \(A_{abj}G_b A_{abj}^*\le uG_a\).

If the partial sums are unbounded, use \(\Phi(G_N)\ge u(G_N-I)\).
A limit of \(G_N/\max_a\|(G_N)_a\|\) along a subsequence satisfies \(\Phi(G)\ge u G,\ G\ge0,\ \max_a\|G_a\|=1\).
Use \(U_a=G_a^{1/2}\) in (2).
Then
\[
          u\le u\|r U_a\|^2
                        \le\sum_{b,j}\|r A_{abj}U_b\|^2\le C_M H^2 .
\]
For the last inequality each entry uses \(c_{\gamma\mu}=r_\gamma(U_b)_{\mu k}\) for one \(k\).
The corresponding \(T(c)\) is a restriction of the matrix in (2), and the previous common projection bound applies.
Thus for every \(u>C_M H^2\) the bounded case applies.
Letting \(u\) decrease to this threshold proves the criterion, with a possible change in the dimension constant.

<a id="probes"></a>
## Common probes and the identity on two configurations

Use the [changed three-block pencil with the two projection equations (7)](Yin_C_F0632_v1.md#sources), with the same \(\widehat H,\mathcal H,J,\mathcal E,Q_\sharp,X(\mathbf x),Y(\mathbf y)\) and channel order \(D=p+2q+4p'q^2\), where \(p'=\sum_a m_a p_a\).
Let
\[
   d_1=\sum_a m_a^2,\qquad b=M(d_1+2),\qquad h=2D+b+1,\qquad
         t=D h d_1 .
\]
Here \(b\) counts left probes, \(h\) right probes in one group, and \(t\) bounds the dimension of a subsequent linear observation.
Use the deterministic stages of that result with \(m_n\ge n^{1/2}\) eventually, possible by delaying each fixed stage, and use \(O_1=O\setminus A_{\rm res}\).
The physical space projected away initially is \(E_0+\mathbb C^{A_{\rm res}}\).
Its restriction to \(O_1\) is \(V_0\), of dimension \(d_V\le2q\dim\ker Q=o(m_n)\) almost surely.
Write \(I\) for the coordinate embedding from \(\mathscr F=(\mathbb C^{O_1})^{p'}\) into the \(p'\) channels.

For \(P_X,P_Y\) take two oblique projections on \(\mathbb C^{O_1}\) onto \(V_0^\perp\), each along the span of the first \(d_V\) columns of its own Gaussian matrix of width \(s=\lfloor m_n/8\rfloor\).
Repeat each projection identically on all \(p'\) channels.
All Gaussian columns in this proof are independent before specified reuse or masking, independent of the original arrays, with independent centered circular entries of absolute second moment \(1/n\).
Use [the square Gaussian argument](Yin_C_F0624_v1.md#pencil) for existence and polynomial norm bounds outside summable failures on \(d_V\le s\).
The initial Gaussian matrices are fixed across all choices of marks, with only \(d_V\) determining the column cut.
For two members \(s_1,s_2\) of equal \(d_V\) the kernels of each corresponding pair of projections agree, giving \(P_{X,s_1}P_{X,s_2}=P_{X,s_1}\), and likewise for \(Y\).

For \(f\in\mathscr F\) write \(\mathbf x(f)\) for a solution of [the joint cutoff equations (7)](Yin_C_F0632_v1.md#sources) with their \(S_0 a\) replaced by \(I P_Y f\).
For \(v\in\mathscr F\) write \(\mathbf y(v)\) for the transpose solution with source \(I\overline{P_X}v\), namely the conjugate of the adjoint solution with source \(I P_X\bar v\).
In \(Y(\mathbf y)\) use the ordinary linear extractor on the transpose coordinates, which has real entries.
One can arrange
\[
   I^*X(\mathbf x(f))=\mathcal B f,\qquad
   I^*Y(\mathbf y(v))=\mathcal B^{\mathsf T} v,\qquad
      \mathcal B=P_X^* I^*J^*\,\widehat G\, J I P_Y .                  \tag{3}
\]
Here \(\widehat G\) takes the indicated right side in \(\widehat H\) to a solution, extended linearly if necessary.
As in [the proof of (8)](Yin_C_F0632_v1.md#sources), the physical kernel components in this extraction are killed and the remaining map is the changed completed inverse between the projected spaces.
To arrange (3) use \(I^*\mathcal E\ker Q_\sharp=V_0^{p'}\) and its transpose analogue, since \(P_X^*-I_{\mathscr F}\) has image in \(V_0^{p'}\).
All solutions can be taken linear in the sources.
After multiplication by \(\Delta(z)=\det(R-z)\) the right solutions have polynomial expression degree \(O(n)\) over the fixed field.
Indeed undo the triangular changes, solve for the middle variables by \(Q^\dagger\) and the resolvent of \(R\), use fixed linear right inverses on the constant auxiliary ranges and redo the changes.
The new source terms in the first equation are in \((\ker Q)^\perp\) by their physical support in \(V_0^\perp\) on \(O_1\).
All other choices solving for the projections can use fixed right inverses on their ranges.

Consequently, when just a star is changed from \(s_1\) to \(s_2\), with \(d_V,O_1\) fixed, we have
\[
    \mathbf y_{s_2}(v)^{\mathsf T}
           (\mathcal H_{s_2}-\mathcal H_{s_1})\mathbf x_{s_1}(f)
               =v^{\mathsf T}(\mathcal B_{s_1}-\mathcal B_{s_2})f.    \tag{4}
\]
In fact the first product on the left gives \(v^{\mathsf T}P_{X,s_2}^*\mathcal B_{s_1}f\) and the second \(v^{\mathsf T}\mathcal B_{s_2}P_{Y,s_1}f\).
The common kernels remove the extra projections even when \(V_0\) changes.
We use regular levels where the characteristic determinants are nonzero.

Take a matrix \(G_{\rm L}\) of \(b\) Gaussian columns in \(\mathscr F\), used as transpose sources, and write \(\mathbf Y=\mathbf y(G_{\rm L})\).
Write \(W=(W_j)_j\) for the original Hermitian input arrays.
Use \(j_a,i_a,l_a,c_a\) for the chosen noise color, output and input coordinate and nonzero scalar of [the common pairing (13)](Yin_C_F0628_v1.md#units).
Let \(J_{a,l_a}\) insert a multiplicity vector into that input coordinate of all copies, extended by zeros in the other channels of \(\mathcal H\).
Set
\[
   F_{i,a}=\mathbf Y_i^{\mathsf T}\mathcal H_{j_a}J_{a,l_a},\qquad
   L_{a,x}=(G_{\rm L}^{\mathsf T}\mathcal B)_{:,a}(I_{m_a}\otimes x)
        \quad(x\in(\mathbb C^{O_1})^{p_a}) .                          \tag{5}
\]
Both have \(b\) rows and \(m_a\) columns.
For \(\xi\in\mathbb C^{m_a}\) write \(L_a[\xi]\) for the matrix of \(x\mapsto L_{a,x}\xi\).

<a id="left"></a>
## Simultaneous left estimates for every multiplicity weight

We need the following implication on the original samples.
For any fixed small positive fraction, almost surely eventually on regular compacts up to null sets of levels, all but that fraction of sites \(i\in O_1\) have the following property.
For **every** \(\max_a\|U_a\|=1\) there is a row \(\lambda\) on the \(b\) probes with
\[
    \max_{a,k}|\lambda F_{i,a} U_a e_k|=1,\qquad
    \max_{a,k}\|\lambda L_a[U_a e_k]\|\le e^{200(\log n)^3}.           \tag{6}
\]
The hypothesis and conclusion use the same member's \(\mathcal B,\mathbf Y\).
The row is allowed to depend on \(U\).
We prove this by [interpolation on independent fresh rows](Yin_C_F0626_v1.md#fresh).
Here the directions of the small changes in the old variables will come from the actual columns in (5).

First, \(L_a[\xi]\) has rank \(b\) for every nonzero \(\xi\), almost surely at almost every regular level eventually.
Indeed \(\mathcal B\) has nullity \(o(n)\) on \(\mathscr F\).
The complementary forward square to the orthogonal compression of the completed inverse consists of all constant blocks and \(o(n)\) additional axes.
Its nullity is \(o(n)\) since the constant diagonal blocks have this property by [free injectivity](Yin_C_F0385_v15.md#statement) and [weak singular convergence](Yin_C_F0397_v1.md#weak), the strictly upper entries preserve the sum bound on nullities, and completion and changes on the prescribed axes cost \(o(n)\) in rank.
For the compression of an inverse, its kernel is isomorphic to that of the complementary forward square by applying the inverse to the source vector.
The two oblique factors lose at most \(o(n)\) more dimensions.
Thus before applying \(G_{\rm L}^{\mathsf T}\) the map \(x\mapsto\mathcal B_{:,a}(\xi\otimes x)\) has at least \(n/2\) positive singular values, with the corresponding lower bound uniform for unit \(\xi\) at this size and level by compactness.
For each fixed unit row \(\lambda\) and fixed unit \(\xi\), the probability that \(\|\lambda L_a[\xi]\|<\epsilon\) is at most \(C_n\epsilon^{2\lfloor n/2\rfloor}\) by the Gaussian density on those directions, with the original arrays and the oblique projection data frozen.
Restrict \(\|G_{\rm L}\|\) to an arbitrary finite bound, take nets of mesh a sufficiently small multiple of \(\epsilon\) on the two fixed-dimensional unit spheres and send \(\epsilon\) to zero.
Removing the norm restriction and integrating over levels proves the assertion.

<a id="movements"></a>
### The allowed changes in a site vector

Write \(x_i\in\mathbb C^{bD}\) for the stacked columns of \(\mathbf Y_i\), and \(A_j\) for the corresponding direct sum of \(\mathcal H_j^{\mathsf T}\), applied to the conjugated letters.
For each \(a\) choose a maximum-volume basis of the span of \(L_{a,e_l}\) from the coordinate list.
There are at most \(b m_a\) matrices in this basis and the coordinates of all list members have modulus at most one.
For each selected matrix form a channel vector \(u_{a,l}\) on the stacked columns by placing its entries, divided by \(c_a\), in the corresponding probe and copy at coordinate \(i_a\) of type \(a\), zero elsewhere.
Write \(F_a(x)\) for the linear map giving \(F_{i,a}\) from \(x_i\).
The common pairing gives
\[
                    F_a(u_{a,l})=L_{a,e_l}.
\]
The number of these target vectors has a fixed upper bound independent of \(n\), and their magnitudes are unrestricted.

Use the normalized input algebra of the transpose system as in [the common unit argument](Yin_C_F0632_v1.md#observations), acting on every probe in the same way.
Let \(E_a'\) be its pure active selector on the copies of type \(a\).
For fixed channel maps \(C_j\) in the algebra we have
\[
                   A_0 E_a'=\sum_{j>0} A_j C_j E_a'.                 \tag{7}
\]
Here we take the algebra on the unamplified coordinates, meaning all channel matrices whose tensor products with the auxiliary identity lie in the amplified algebra.
For clarity, the [drift calculation (4)](Yin_C_F0626_v1.md#algebra) applies to the direct sum of as many copies as there are columns in \(E_a'\), starting with the vector \(u\) of these stacked columns.
The amplified space generated by \(u\) and its auxiliary copies is invariant, and the selector fixes \(u\) and belongs to every power of the noise ideal.
Any row killing all noise images of that space kills the drift applied to \(u\) by the displayed drift-generator identity in that calculation.
Thus \(A_0u\) lies in the sum of the noise images there.
The unamplified input space consists of \(C u\) for channel algebra elements \(C\), acting identically on the copies, since the auxiliary units belong to the algebra.
Unstacking gives (7), with the maps chosen over the field by linear elimination.
We exclude the finitely many extra poles as usual.

For the list \(\mathcal U_0\) of all \(A_j u_{a,l}\), including \(j=0\), we have for every row \(\sigma\) on the stacked output
\[
    \#\{i\in O:\max_{j>0}|\sigma A_j x_i|
                  \ge e^{-2(\log n)^3}\max_{u\in\mathcal U_0}|\sigma u|\}
                                         \ge 2\beta n                 \tag{8}
\]
for some fixed \(\beta>0\).
To verify this, take the trace observation for any row \(\ell\) on the stacked input.
By [the argument for the joint cutoff observation (13)](Yin_C_F0632_v1.md#observations), the final quotient of that observation recovers the rows obtained by right multiplication by any fixed element of every power of the input noise ideal.
For each fixed \(C\) in (7) or \(C=I\), the maps \(C E^{\rm common}_{i_a j}\) have this property.
The quantity \(\ell C u_{a,l}\) uses just the corresponding recovered coordinates on \(O_1\) contracted with one column of \(P_Y\) and divided by \(c_a\).
Indeed write \(y_{\rm L}\) for the first group in \(\mathbf Y\).
Then \(G_{\rm L}^{\mathsf T}\mathcal B=(I^*J^*y_{\rm L})^{\mathsf T}P_Y\) by (3), since multiplication by \(P_Y\) kills the transposed auxiliary kernel corrections and \(\mathcal B P_Y=\mathcal B\).
Therefore the absolute value of this quantity is bounded by \(n^{C'}\) times the norm of the final quotient on \(O\).

Use the [single column observation proof](Yin_C_F0625_v1.md#oblique) for this trace.
The only sources here are from the fixed Gaussian columns of \(G_{\rm L}\) and the oblique projection columns on \(O_1\), masked to zero on \(T\cup A_{\rm res}\).
The [two-range argument](Yin_C_F0623_v1.md#spread) permits arbitrary coefficients on these columns.
It uses no extra coordinate sources here, and the number of Gaussian columns is at most a fixed multiple of \(s\).
In the first range their masks on \(A_{\rm res}\) remove them, and in the second the masked sites cost \(o(n)\) rows in the Gaussian lower test.
For the upper implication (18) there use extra independent GUE colors with columns on the first \(s\) omitted sites, omitting \(A_{\rm res}\) also in that implication.
Consequently if \(|\ell x_i|\le u\) on \(n/3\) sites, then the final quotient on \(O\) has norm at most \(u e^{O((\log n)^2)}\), by the recurrence from index zero.
This is simultaneous over all rows \(\ell\), including arbitrary combinations of the probes.
Apply it to \(\ell=\sigma A_j\) for each noise, and use (7) for the drift, taking the finite union of the fixed channel tests.
This proves (8), using the lower count for a noise attaining the largest required value up to a fixed factor.

<a id="pivots"></a>
### A failure gives more equations than new parameters

Suppose a site fails (6), and take its own \(U=U(i)\).
The list of columns
\[
                L_{a,e_l} U_a e_k
\]
over the selected bases and all \(a,k\) spans \(\mathbb C^b\) by the rank assertion.
Choose \(b\) of largest absolute determinant, and write \(D_i\) for that square matrix.
Each row \(\lambda\) of \(D_i^{-1}\) satisfies \(\max_{a,k}\|\lambda L_a[U_a e_k]\|\le C\sqrt n\) by replacement and the first basis choice.
Thus failure implies \(\max_{a,k}|\lambda F_a(x_i)U_a e_k|\le C\sqrt n e^{-200(\log n)^3}\) for every such row, by rescaling if the maximum is positive.
Among the chosen columns at least \(b/M=d_1+2\) use the same pair \(a,k\).
Keep \(r_0=d_1+2\) of these positions \(j\), with corresponding coordinate indices \(l(j)\) and inverse rows \(\lambda_j\).
They give \(r_0\) equations
\[
                      \lambda_j F_a(x_i')U_a e_k=0,                  \tag{9}
\]
after replacing \(x_i\) by
\[
            x_i'=x_i-\sum_j(\lambda_j F_a(x_i)U_a e_k)u_{a,l(j)} .
\]
Indeed their values on the listed \(u_{a,l(j)}\)'s form the identity matrix.
The correction has small coefficients along the target vectors regardless of their norms.
For (9) at each site only \(d_1\) complex matrix entries of \(U(i)\) and one extra scalar for \(1/\det D_i\) need be counted.
The matrices \(L_{a,e_l}\) in the selected lists are a fixed number of common complex parameters.
No index from an alphabet of growing size is required per site.

<a id="count"></a>
### Applying the interpolation count

Here are the changes to [the rectangle and old equation argument](Yin_C_F0626_v1.md#rectangle), including the use of (9) in the degree count.
Fix a sufficiently small positive \(\tau\) and take \(\lfloor\tau n\rfloor\) failed sites.
Using (8), choose the cross columns \(J_1\) disjoint from them of size at most \(\lambda_0 n\) as in that proof, where \(\lambda_0\) can be arbitrarily small and fixed.
The sampling and deletion proof only uses the two counts there, and applies to the bounded list \(\mathcal U_0\) by normalizing the maximum in (8) to one.
In particular the fresh span \(\mathcal C=\operatorname{span}\{A_jx_l:j>0,l\in J_1\}\) contains \(\mathcal U_0\), and after projecting isomorphically to \(r=\dim\mathcal C\) coordinates both fresh-row count conditions hold.
This rank is positive by the existence of a nonzero target and the invertible substitution.

On \(I_1=O\setminus J_1\) the unprojected old right sides in (16) of that argument now allow the omitted column ranges from \(T\) and the indicated masked Gaussian columns, at cost \(O(|T|+s+1)=o(n)\) variables.
Freeze the Gaussian data before the fresh rectangle and union over the site sets, without conditioning on their selection.
The conjugated array entries in the rectangle have the same scalar concentration hypotheses.
At the tested levels the full stacked pencil has nullity \(o(n)\), since \(N_z\) is invertible, \(M_z-N_z\) has rank \(O(\dim\ker Q)\) and the other triangular factors and added summands contribute at most \(O(\dim\ker Q)\).
Thus for an annihilator of \(\mathcal C\) of full row rank, the complementary equations have rank at least
\[
            (bD-r)|I_1|-bD(|T|+|J_1|)-\delta_1 n
\]
on the old input variables for any fixed \(\delta_1>0\) eventually, by deleting the columns outside \(I_1\).
All target variables have zero coefficients there since every \(A_j u_{a,l}\in\mathcal C\).
Consequently (9) can be imposed after solving a maximal required subsystem of the complementary equations.

In detail, choose a basis at each failed site beginning with its \(r_0\) selected target vectors, extending first through the common target list and then by coordinate vectors.
These are finite discrete choices per site with common parameter entries.
The complementary pivot coefficients depend only on a fixed number of parameters, including the annihilator, level, target lists and channel bases.
After Cramer's rule their common denominator has degree \(O(n)\) in those parameters.
The remaining old variables enter affinely.
For (9) solve for the first \(r_0\) coordinates at each failed site, using their identity coefficient matrix.
In all other coefficients use the adjugate of \(D_i\) times the extra scalar above.
Thus the new expressions are polynomial of bounded degree in the remaining old variables, counting the \(d_1+1\) new variables per failed site, with no conjugation of these variables.
This avoids multiplying separate denominators over the sites.
The degree in the common parameters is still \(O(n)\) after clearing the common pivot denominator.
Since \(r_0-(d_1+1)=1\), the number of old variables apart from fixed counts is at most
\[
                         r|I_1|-\tfrac34\tau n
\]
for \(\delta_1,\lambda_0\) sufficiently small.
The changes in the projected old right sides have coefficients below \(e^{-64(\log n)^3}\) on the projected target list, by the formula for \(x_i'\) and the ordinary polynomial norm bound on \(O\).

Now apply [the simultaneous table estimate](Yin_C_F0626_v1.md#adaptive), [weighted interpolation](Yin_C_F0626_v1.md#weights) and [the word rank comparison (19)–(20)](Yin_C_F0626_v1.md#rank) with [its explicit precision](Yin_C_F0626_v1.md#precision).
The projected target list and its conjugate use only a fixed number of parameters and are allowed to depend on the fresh rows in that estimate.
For clarity, at interpolation degree \(L\) there are \(\binom{L+r}{r}\) choices per row.
The lower log rank is at least \((|I_1|-3\delta n)r\log L-O(n)\), whereas the old-variable upper log cost is at most \((r|I_1|-\tfrac34\tau n)\log L+O(n)\).
The constants in these two linear remainders can be chosen independently of \(L\), since the degree in old variables is a fixed multiple of \(Ln\) and the discrete choices have fixed exponential cost.
The common parameters cost \(O_L(\log n)\), and the cross lists cost at most \(n\) in log rank for \(\lambda_0\) sufficiently small after choosing \(L\).
Take \(3\delta bD<\tau/4\) and then \(L\) large as in that comparison.
This gives summable failure on the original samples in addition to the common tests already imposed.
The change from fixed to algebraic coefficients needs only finitely many field generators as common parameters and the uniform regular compact bounds.
This proves (6) by taking a countable sequence of \(\tau\)'s.

<a id="subspaces"></a>
## Marked observations restricted to an arbitrary subspace

We need a uniform version of [the marked differences implication](Yin_C_F0501_v1.md#statement).
Use its data of any fixed dimension \(t\), and set
\[
        g=n/(\log n)^6,\qquad w=n^{1-1/1000},\qquad \lambda_0=\xi=1/100 .
\]
Here \(\lambda_0\) denotes the grid exponent, independently of the preceding cross fraction.
Use arbitrary finite heights of the algebraic data \(Y_l\).
In the marked test and its conclusion impose the normalization \(a_1=1\) as in [the specified component version](Yin_C_F0625_v1.md#direction).
We may also impose that \(a\) belong to a prescribed complex linear subspace \(S\subseteq\mathbb C^t\) common to the successful groups at the point.
Assume the witnessing directions in the hypothesis have norm at most some finite \(B_0\), common to the disk, with no bound on \(B_0\).
The subspace may vary with the point.
We claim that the resulting list of sets and spaces for the conclusion is simultaneous over all such \(S\), with at most \(O(n^{5\lambda_0})\) choices per disk.
The output direction lies in the same \(S\) and has first component one.
The distance error can be taken to be \(e^{-u+30g}\) when the threshold in the hypothesis is \(e^{-u}\).
The number of leaves is at least \(\eta n\) for some fixed \(\eta>0\), and the dimension of each space is at most \(n^{\xi+\lambda_0}\).
The relative area exception \(O(n^{-\gamma})\) for some \(\gamma>0\) is common to the subspaces.
Any one fixed nonzero linear functional in place of the first component is allowed by a constant invertible change of variables.

Here is the proof, with the three uses of uniformity separated.
Use [the two probability events](Yin_C_F0501_v1.md#events), increasing the lower bound on each packet count \(L_p\) by a fixed dimension factor to allow \(t\) directions per group.
We use [direction sampling](Yin_C_F0499_v1.md#statement) with exponent \(7\), \(\gamma=\lambda_0/2\) in its enlargement and \(\chi\) sufficiently small that
\[
                        3\chi<\lambda_0/(8(t^2+t+1)).
\]
For the disjoint packet test use tests of \(t+1\) packets, and also the first \(d+1\) packets of these tests for every \(1\le d\le t\).
This only increases the finite number of applications of [the simultaneous disjoint packet estimate](Yin_C_F0498_v1.md#statement) with the first-component proof in the specified component version.
Its success event holds for every set of invertible \(d\)-square matrices on the leaves.
Thus given \(S\) of dimension \(d\) with nonzero first component functional, parameterize it by an injective \(T:\mathbb C^d\to S\) preserving the first component.
For leaf matrices \(B_l\) of size \(t\), use \((T^* B_l^*B_l T)^{1/2}\) in dimension \(d\).
This retains the exact restriction of the norm and needs no condition bound on \(T\).

First divide all data by a constant \(A\ge1\) giving supremum at most one on the enlarged disk, increasing \(u\) by \(\log A\), as in the specified component version.
Undo this common scaling at the end.
For each fixed group and part use the matrix \(Z_0\) of its packet differences followed by \(e^{-u}(1+B_0)^{-1} I_t\).
Any witnessing \(a\) has \(\|Z_0 a\|\le C e^{-u}\).
Use the [first grid of small disks](Yin_C_F0501_v1.md#regular) with the same enlargement.
For regularity use the determinants of every \(t\)-row choice \(H\) and the entries of \(Z_0\operatorname{adj}H\) whenever nonzero.
These are a fixed number per group of expression degree \(O(n)\).
With \(h_0=g/\log n\), the same local oscillation and averaging leave, off a relative area \(O(n^{-\lambda_0/5})\), at most an arbitrarily small fixed multiple of \(n b_n/a_0\) nonregular groups at a point, where \(a_0\) denotes the group length.
For each small disk \(D_1\) and each group regular somewhere in it choose one such point \(z_*\), independent of \(S\), and a maximizing determinant there in each part.
Use all \(t\) columns of
\[
                  e^{-u}\operatorname{adj} H(z)/\det H(z_*)
\]
as the directions for that group and part.
On the enlargement \(D_1^+\) their residuals have modulus at most \(e^{-u+2h_0}\) by replacement and regularity at \(z_*\).
At every regular point of the group on \(D_1\), every witnessing \(a\) is a combination of these directions with coefficients bounded by \(C e^{h_0}\).
Indeed they are \(e^u H(z)a\det H(z_*)/\det H(z)\).
This step preserves the entire feasible set of directions at the original point.

Apply direction sampling separately per part with threshold \(u-2h_0\).
The number of directions on any center is at most \(2\log n\) by taking the total group length sufficiently large compared with \(t\).
The total count hypothesis (1) there still holds by increasing \(L_p\) after \(k_p\), since the cost per group is \(t\) while the number of disjoint tests per group in part \(p\) is \(L_p/(t+1)\).
More precisely, for a required fraction \(\theta n b_n/a_0\) of groups and \(m\) parts take the threshold \(\delta_p n b_n\) there with \(\delta_p=\theta L_p/(64m a_0(t+1))\).
It suffices that \(\kappa_p\delta_p\ge 2t/a_0\), where \(\kappa_p\) is the sampling constant for that part.
Take \(B_l=H_l^{-1}\) from the maximizing short-list basis at a leaf, and \(B_l=e^{10g} I_t\) on ineligible indices.
All the directions of a regular successful group obey the strong residual test at its chosen leaves.
By the sampling conclusion outside its area exception, fewer than \(\delta_p n b_n\) marked pairs in a part can violate the bound \(\sqrt t e^{h_0}\) on any of their sampled direction tests against \(B_l\).
Thus for the part with the largest count of regular successful groups, more than \(\delta_p n b_n\) disjoint tests remain with \(\|B_l a\|\le C e^{2h_0}\) on the chosen leaves.
Here the selected pairs are distinct over packets, so losing a violating pair removes at most one test.
The restricted disjoint packet result above gives \(y\in S\) of first component one with \(\|B_l y\|\le e^g\) on at least \(\eta n\) eligible leaves.
All these events and area exceptions hold before choosing \(S\).

Finally the sets of leaves and their approximation spaces must be fixed across \(S\) and the levels.
Use the list of \(N\le n^{3\chi}\) directions from sampling and the scaled coordinate columns, with their retained sublists on each leaf as in [the fixed observation construction](Yin_C_F0500_v1.md#statement).
At the point in question take the stack of inverse rows from the bases \(H_l\) on the successful leaves.
Choose \(t\) rows of largest absolute determinant, forming \(B_*\).
Then
\[
                  \|B_*y\|\le \sqrt t e^g,\qquad
                      \|H_l^{-1}B_*^{-1}\|\le t
\]
on those leaves.
For each possibility for \(B_*\) and each possible \(H\) on the list, \(H^{-1}B_*^{-1}\) has numerator and common denominator of degree \(O_t(n)\) by the adjugate formula.
Include the determinants testing invertibility as well.
The number of functions used is \(O_t(N^{t^2+t})\).
On the [second grid and its regular points](Yin_C_F0500_v1.md#oscillation), for each choice of \(B_*\) allow all \(H\) for which the displayed second inequality holds at some regular point in the small disk where both are invertible.
At all other regular points there the same \(H\) are invertible and the inequality holds with right side \(C_t e^{2g}\) by comparison of the numerator and denominator.

Include every eligible leaf with some such basis among its retained directions, and assign it one such basis and its fixed menus.
This only enlarges the original successful set.
At the point of use the same \(y\in S\) now satisfies \(\|H^{-1}y\|\le C_t e^{3g}\) on that set.
The [grouping by ordered bases](Yin_C_F0500_v1.md#space) gives a fixed space of dimension at most \(t N^t n^\xi\) with the claimed error.
There are \(O(n^{4\lambda_0})\) disks over the two grids and at most \(t^t N^{t^2}\) row choices per disk and part.
The area bounds follow by the same bounded overlaps and Markov estimates, giving the asserted count and area loss.
In particular this last step has kept the actual normalized \(y\), even when its norm is arbitrarily large.

For later use the individual pairs consisting of a leaf set \(J_0\) and its space \(V\) come from a family of size at most \(\exp(C n\log n)\) determined by the menus alone.
Indeed record the leaf subset, a partition into at most \(N^t\) classes and at most \(t\) menu choices per leaf, including the center index and the zero list.
The space uses just the spans of the coefficient columns on each class.
All these records have a polynomial number of possibilities per leaf with a fixed exponent.
This bound counts a single pair, without counting whole lists of pairs.

<a id="grid"></a>
## One common comparison over all source weights

We take
\[
           k_n=\lceil(\log n)^{22}\rceil,\qquad
           h_n=\lceil(\log n)^9\rceil .
\]
Use \(k_n\) Gaussian test vectors \(G_j=(f_{j,1},\ldots,f_{j,h})\in\mathscr F^h\) with the above variance, drawing all their entries independently on the full sites before restriction to \(O_1\), independently also of the left probes, projection data and candidate representation.
We keep the same \(G_j\)'s across the alternatives, using \(\|G_j\|\le n\) outside summable failure.
We reserve these tests for the argument below and keep them out of the equations used to construct the recovery spaces.

For \(f=(f_1,\ldots,f_h)\in\mathscr F^h\) and a vector \(\theta\in\mathbb C^t\) of coefficients, define the scalar observation \(T_\theta f\) on sites by
\[
        (T_\theta f)_i=
              \sum_{\ell=1}^h\sum_{\alpha=1}^{d_1}
                       \theta_{\ell\alpha}\,
                             \mathbf x(\mathcal E_\alpha f_\ell)_i .   \tag{10}
\]
Here \(\mathcal E_\alpha\) runs through the individual matrix units on the multiplicity spaces, zero elsewhere, with identity on the corresponding single-copy space.
Each \(\theta_{\ell\alpha}\) is a \(D\)-entry row.
The map uses the original member.
For fixed \(U\), the subspace \(S(U)\) of interest consists of
\[
              \theta_{\ell\alpha}=U_\alpha r_\ell,\qquad
                       \mathcal U=\sum_\alpha U_\alpha\mathcal E_\alpha ,
\]
where \(r_\ell\) are arbitrary rows.
For a type \(a\), let \(r_{\ell,a}\) denote the row of entries of \(r_\ell\) on the input coordinate \(l_a\) over its copies.
The numbers
\[
                           r_{\ell,a}U_a e_k                            \tag{11}
\]
are fixed linear functionals of \(\theta\) on this subspace, by summing the matching entries of the rows for the units in column \(k\) of \(U_a\).

We claim that almost surely on a fixed compact chart, except on area tending to zero, the following holds for every \(j\le k_n\) and every normalized \(U\).
There are a type \(a\), indices \(\ell,k\), a \(\theta\in S(U)\) with (11) equal to one, and a pair \(J_0,V\) from a selected list, with
\[
      |J_0|\ge\eta n,\quad \dim V\le n^{2/100},\qquad
      \operatorname{dist}((T_\theta G_j)_{J_0},V)\le e^{50g}.          \tag{12}
\]
The list over all \(j\), types, normalizations and levels has length \(O(k_n n^{6/100})\), with each pair in the family counted above.
Its selection can depend on all \(G_j\).
The elementary matrices in (10) allow \(U\) to vary arbitrarily with the level without putting its entries into the field of functions.

<a id="colors"></a>
### Marks on several colors

Use the [independent candidate construction](Yin_C_F0441_v1.md#statement) separately for each distinct color \(j_a\), with a common \(b_n\rightarrow\infty,\ b_n\le\log n\), possible by taking the slow sequence in the construction for the finite list.
As in [the ordinary graph exposure](Yin_C_F0504_v1.md#application), reveal all candidates and diagonals, then the marks touching \(A_{\rm res}\) and \(T\).
The original laws at each size can be extended by these variables under any size coupling, by conditional sampling given the entries.
Keep a set of centers of asymptotic size \(n/2\) in \(O_1\) and partition the remaining sites into a disjoint leaf set of fixed positive fraction for each of the chosen colors.
Use one bipartite graph per color.
The eligible cut estimate at sufficiently small fixed fraction leaves at least \(n/4\) centers each with at least \(c n\) eligible leaves of each color, for some fixed \(c>0\).
Indeed a larger deficient set for one color contradicts the lower bound on its cut to that leaf set.
Freeze all remaining marks outside these graphs.
The marks still to be drawn are independent.

Use the [ordered grid argument](Yin_C_F0497_v1.md#statement) with pool exponent \(1/100\), constant scores and the following modification.
Give each color its own uniform ordering of marked leaves at every center.
Use rows where each ordered list has length between \(c b_n/2\) and \(2b_n\).
There are at most \(n/20\) degree failures outside probability \(e^{-c' n b_n}\), by the same count as in [the reflected test](Yin_C_F0503_v1.md#grids).
Form groups up to the shortest list, with each group having \(a_0=\sum_p k_p L_p\) positions in each color.
Each part \(p\) now contains \(L_p\) packets of length \(k_p\) **per color**, and a change of that part uses one packet in just one color.
Combinations across distinct parts are as before.

For precision, in [the fiber proof](Yin_C_F0497_v1.md#fiber) condition on all the degrees and outside positions.
Each color supplies an independent uniform injection with alphabet of size at least \(cn-2b_n\), and the alphabets of the colors are disjoint.
The lower count of failing injections uses the total group length over the colors, with the same bounded exponent loss for a common label.
Randomly partition the alphabets within each color as in [the all-groups argument](Yin_C_F0497_v1.md#base).
The word proof now has the total packet count in each part multiplied by the number of colors.
The length choice depends only on the previous parts and initial exponent, so it remains possible to take \(L_p\) arbitrarily large after \(k_p\).
The [pool estimate](Yin_C_F0497_v1.md#pool) applies to the combined records unchanged.
For the restricted observations apply the sampling and disjoint packet estimates separately on each color, using only that color's positions and menus.
They hold for all subsequent subfamilies since unused groups can be dropped, with the same bound \(2 n b_n/a_0\) on total groups.
The choice of groups by degrees can also be fixed before the orderings in the disjoint packet estimate.
Use all lists of [signed ratios](Yin_C_F0503_v1.md#grids) with support of size at most \(2k_p\) in the corresponding color as the menus, specified before drawing its marks.

<a id="labels"></a>
### Which configurations are used

At a configuration require the dimension and transversality conditions for (3) and label each center by \(d_V\) and a positive or negative flag.
A positive flag requires (6) at the center on all but a small fraction of the area of a fixed chart disk.
The test includes regularity and invertibility at the tested points.
By (6) and averaging over the disk, for the original sample all but \(o(n)\) centers are positive eventually, with an area allowance tending to zero sufficiently slowly.
One can first take any fixed allowance, taking the site fraction in (6) sufficiently small, and then choose deterministic stages using the almost sure tail suprema.
Use the same labels on all the small grid disks inside the fixed disk.
All labels are specified on unordered configurations before the uniform orderings.
Use exponent at least 20 for the ordered grid and a fixed number of parts greater than the deletion count in [the row derivative argument (5)](Yin_C_F0623_v1.md#row) at dimension \(D\).
There are at least \(c_2 n b_n/a_0\) complete groups at positive centers for some \(c_2>0\).
At each group the number of its alternative combinations is bounded independently of \(n\), and every member is positive at that same center with the same \(d_V\).
By integration and Markov, outside a set of area tending to zero, at least \(c_2 n b_n/(2a_0)\) groups have (6) at the point throughout their grids.
The same statement holds on smaller closed disks in the interior, which suffice for a compact exhaustion.

<a id="test"></a>
### The bilinear test and the marked observation

Fix a test \(G_j\), a point with these successful groups and an arbitrary \(\max_a\|U_a\|=1\).
Use the \(h\) original right columns \(\mathbf X=\mathbf x(\mathcal U G_j)\), with \(G_j\) written as a matrix of \(h\) columns.
For each group at center \(i\) choose an isometry \(R_0\) of width \(D+1\) in the common kernel of
\[
                       \mathbf X_i,\qquad G_{\rm L}^{\mathsf T}\mathcal B\mathcal U G_j .
\]
This costs at most \(D+b\) of the \(h\) columns.
The first condition eliminates the reflected changes and the second eliminates the original term on the right of (4), simultaneously for all left probes and all alternatives.
For each alternative take its row \(\lambda\) from (6) and put \(\rho=\lambda(\mathbf Y'_i)^{\mathsf T}\), where the prime indicates that member.
By (4) and (6) we obtain for the row changes \(\delta_{cl}\) of the marking indicators in color \(c\), of weights \(d_{il,c}\),
\[
 \begin{split}
          \|B(\delta)\rho\|&\le C n e^{200(\log n)^3},\\
          B(\delta)\rho&=\rho\sum_{c,l}\delta_{cl}d_{il,c}
                                      \mathcal H_c\mathbf X_l R_0,\\
                \max_{a,k}|\rho\mathcal H_{j_a}J_{a,l_a}U_a e_k|&=1 .
 \end{split}                                                         \tag{13}
\]
The upper bound uses only \(\|\lambda G_{\rm L}^{\mathsf T}\mathcal B'\mathcal U\|\le\sqrt M e^{200(\log n)^3}\).
In particular (13) requires no size comparison of two members' inverse norms.

Choose a unit linear combination \(\Lambda\) of the last list of functionals detecting every one of the finitely many witnessing rows up to a fixed factor.
For example a standard complex Gaussian combination has the required simultaneous lower bound with positive probability by the union bound, also with bounded coefficient norm by Markov.
Divide each row by its value on \(\Lambda\).
We may add \(\epsilon\rho\) to the output of \(B(\delta)\) in separate coordinates to bound the norms of subsequent rows.
For each fixed sample and size \(\epsilon>0\) can be taken common for all groups and normalized \(U\), discarding additional area at most \(n^{-1}\).
Indeed at any retained point the minimum of \(\max_{a,k}\|\lambda L_a[U_a e_k]\|\) over unit rows and normalized tuples is strictly positive by the full rank assertion for the members in use.
Include that assertion in the positive flags, which is permitted by its almost everywhere conclusion.
Thus (6) gives a finite uniform bound on the needed rows at this point, using also the finite norms of the transpose solutions over the finite configurations.
Exhaust these bounds by increasing constants, taking \(\epsilon\) small enough that the added output costs at most one.

Use the largest nuisance rank and maximum-volume choice of [the ordered grid proof (26)–(27)](Yin_C_F0625_v1.md#cube) for the augmented output, with \(\Lambda(\rho)=1\).
It gives a base in the grid, a single row \(\rho^0\) normalized by \(\Lambda\), and a part on which all the single changes from this base have projected difference norm at most \(C n e^{200(\log n)^3}\).
The projection removes the range at that base, of dimension at most \(D\).
The proof applies because the added coordinates are constant across the cube and each part is allowed to change in just one of its packets.
At the maximizing base the row obtained by orthogonalization has image norm bounded by the initial tolerance, since it minimizes over \(\Lambda(\rho)=1\).
Hence its norm is bounded by the tolerance divided by \(\epsilon\).
Take a unit column on the original \(D+1\) output coordinates annihilated by all rows in the projected-away space and use its image \(q\) under \(R_0\).

Some \(a,k\) have \(|\rho^0\mathcal H_{j_a}J_{a,l_a}U_a e_k|\ge 1/\sqrt M\).
Use every packet in the successful part on color \(j_a\), subtracting its two alternatives and dividing by the distinguished weight, whose modulus is at least \(1/(3n)\).
The scalar functional of the original site columns is now \(\rho^0\mathcal H_{j_a}\mathbf X_l q\).
It has the form (10) with \(r_\ell=q_\ell\rho^0\mathcal H_{j_a}\), so (11) is bounded below in modulus by \(1/\sqrt{Mh}\) for some \(\ell\).
After dividing by that component the residuals on the packet differences are at most \(e^w\) for large \(n\).
The directions have finite common norm bounds on the retained set by the added coordinates.
Choose the successful color, part and normalization by pigeonholing the groups, retaining a fixed positive multiple of \(n b_n/a_0\).
All packet menus and their distinguished leaves are fixed across the disk before this selection.

Apply the restricted observation result to the raw list (10) at \(G_j\), of dimension \(t\), on the [height grid](Yin_C_F0504_v1.md#heights) of radius \(n^{-1/200}\).
Choose its count threshold small enough for the finite pigeonholing, and choose the lengths and packet counts in the indicated order.
The only height required is \(v_0=\sup_{8D'}\log|\Delta|\) on each grid disk \(D'\).
Multiply the raw list by \(e^{-v_0}\Delta\), making its entries polynomial expressions of degree \(O(n)\) and preserving the residual bound.
Outside vanishing area, undoing this normalization costs at most \(e^w\) on all disks containing the point by the cited local oscillation argument.
Use \(u=-w\) in the restricted result, with the subspace \(S(U)\) and the selected component (11).
Its uniform area exception can be summed over the \(k_n\) probes by bounded overlap and the fixed power saving.
There are \(O(n^{1/100})\) grid disks.
This proves (12), including the cardinality assertions, without a regularity requirement on the function \(z\mapsto U\).

<a id="transfer"></a>
## From an observation on a Gaussian vector to a statement on the input space

The spaces found in (12) can depend on that Gaussian vector.
Applying recovery with the tested columns themselves as omitted columns would introduce this dependence into the recovery map.
We first remove the tested Gaussian columns from the hypothesis by a singular value estimate.

We use the following quantitative consequence of [the bounded rational filter](Yin_C_F0632_v1.md#transfer).
For a family of complex matrices \(A(\theta)\) with \(O(n)\) rows and columns, polynomial entries of fixed degree in \(p_n\) real variables, and \(H>0\), use
\[
               F(\theta)=
          (A(\theta)^* A(\theta)+H^2 I)^{-1} A(\theta)^* A(\theta).
\]
If \(s_d^\downarrow(A)>H\), then \(s_d^\downarrow(F)>1/2\), and \(\|F x\|\le\|A x\|/(2H)\).
A list of \(m\le n\) such filters using the same parameters admits a simultaneous net in operator norm of mesh \(e^{-g}\) with cardinality at most \(\exp(4p_n g)\) for all sufficiently large \(n\).
In fact use entry grids of mesh \(e^{-2g}\) for the real and imaginary parts, with \(O(m n^2 e^{2g})\) comparisons of degree \(O(n)\) by the adjugate formula.
The [polynomial sign estimate](Yin_C_F0409_v2.md#signs) gives the bound, using translates by small positive and negative constants on one representative per pattern to include equality signs.
This estimate permits unbounded parameters and coefficients.

For each fixed tuple of matrices in the net with \(s_d^\downarrow\ge1/3\) in every entry of the list, the probability of image norms at most \(e^{-g/2}\) on \(m\) independent Gaussian vectors of the stated variance is at most \(\exp(-d m g/2)\).
Indeed each of \(d\) independent scalar Gaussian coordinates per vector must have modulus at most \(3e^{-g/2}\), an event of probability at most \(9n e^{-g}\) for one coordinate.
Thus, on the event that the vector norms are at most \(n\), a simultaneous choice with all \(s_d^\downarrow(A)>H\) and \(\|A G_j\|\le H e^{-2g}\) costs probability at most \(\exp((4p_n-d m/2)g)\).
The net is chosen with the matrix families fixed before those Gaussian vectors.

For each fixed level condition on all original data and auxiliary variables except the \(G_j\)'s.
For each individual possible \(J_0,V\) from the menu family in (12), write
\[
                      T_{\theta,J_0,V}=\pi_{V^\perp}\pi_{J_0}T_\theta .
\]
Use the filter for this linear family with \(p_n=2t,\ d=h_n,\ m=1,\ H=e^{55g}\), for each test in turn.
Taking the union over \(k_n\) and \(\exp(C n\log n)\) choices costs \(O(n^{-20})\) in failure probability, since \(g h_n\ge n(\log n)^3\).
Consequently, outside the resulting exception, every witness in (12) satisfies
\[
                       s_{h_n}^\downarrow(T_{\theta,J_0,V})
                                               \le e^{55g}.           \tag{14}
\]
Only the count of individual pairs enters this first estimate.

<a id="forcing"></a>
## Removing large coefficients of the inhomogeneous equations

The next step is deterministic on the indicated common sample estimates.
Consider one \(\theta,J_0,V\) satisfying (14), without any bound on \(\|\theta\|\).
We show that there is a space \(E(J_0,V)\subset\mathbb C^{O_1}\) independent of \(\theta\), level and tested Gaussian vectors, with the following estimate.
Write
\[
      Y_{\theta,a}f
       =\sum_{\ell,\alpha,\gamma}
          (\theta_{\ell\alpha})_{a,\gamma,l_a}
                   (\mathcal B\mathcal E_\alpha f_\ell)_{a,\gamma}.
\]
This has \(p_a\) physical channels.
For \(\theta\in S(U)\) it equals \(\sum_\ell(r_{\ell,a}\otimes I)\mathcal B_a\mathcal U f_\ell\), where \(\mathcal B_a\) is the corresponding block row.
With a common space \(E_{\rm c}\) of arbitrarily small fixed dimension fraction, we can take \(E(J_0,V)\) to consist of \(E_{\rm c}\) plus at most \(C n^{1/10}\dim V\) dimensions.
For every \(f\in\mathscr F^h\),
\[
 \operatorname{dist}\big(Y_{\theta,a}f,E(J_0,V)^{p_a}\big)
          \le e^{70g}\big(\|f\|+\|T_{\theta,J_0,V} f\|\big).           \tag{15}
\]
All spaces can be chosen from the individual pair and the data frozen before the \(G_j\)'s.

### Sparse inputs where the observation is small

Insert (10) in the [minimal trace system](Yin_C_F0622_v1.md#statement) for \(D\) copies of \(\mathcal H\), with copy \(i\) the sum of the columns in (10) weighted by entry \(i\) of each row \(\theta_{\ell\alpha}\).
Take the minimal equal row pair with the trace on the input side and write \(x'\) for the input in those row coordinates, \(b'\) for its trace observation, so \(b'x'=T_\theta f\).
On \(O\), with \(f\) extended by zero, this system reads
\[
                  A'(W)x'=C_\theta f\quad\bmod\ \mathcal J^{d'},       \tag{16}
\]
where \(d'\) is its fixed order and \(\mathcal J\) is the sum of the ranges of \(W_{j,O,T}\) and of the masked Gaussian columns for \(P_Y\).
All equations here use the arrays restricted to \(O,O\).
Indeed a physical source through \(P_Y\) equals the raw source up to these Gaussian columns.
The forcing \(C_\theta\) is a sitewise channel map of fixed size, including the auxiliary right side of [the joint cutoff equations (7)](Yin_C_F0632_v1.md#sources).
No bound on its entries or the coefficients in \(\mathcal J\) is assumed.

Use [the successive quotients by the common noise kernel](Yin_C_F0622_v1.md#reconstruct) on this minimal system.
By fixed changes of coordinates its matrix has the form
\[
               \begin{pmatrix} N(W)&B'(W)\\0&A''(W)\end{pmatrix},
          \qquad x' \ \text{in these coordinates is } (x_0,x_1).
\]
Here \(N(W)\) is upper triangular in a fixed number of groups with identity diagonal, so its inverse is polynomial of bounded degree with bounded coefficients on regular compacts.
The last tuple \(A''\) has jointly injective noise maps.
Write \(C_{\theta,0},C_{\theta,1}\) for the changed forcing and \(b'_0,b'_1\) for the observation rows.
The active target coordinates before the oblique projection are fixed bounded images of \(x_1\) by [the pure common units and (13)](Yin_C_F0632_v1.md#observations).

By (14) there is a subspace \(\mathscr D\) in the source space of codimension at most \(H_n=h_n+\dim V\) on which
\[
                          \|\pi_{J_0}T_\theta f\|\le e^{55g}\|f\| .
\]
For this intersect the small singular space with the kernel of the projection of the observation onto \(V\).
Here \(H_n+1=o(m_n)\).
Whenever \(f\in\mathscr D\) is supported on at most \(H_n+1\) physical sites in \(O_1\), we have
\[
                             \|x_1\|\le e^{56g}\|f\|.                 \tag{17}
\]
Indeed omit these sites also for the [vector test (18)](Yin_C_F0623_v1.md#spread) on a fixed positive fraction of \(J_0\).
Use its proof with the finite maps of the minimal row system and one column, as in the proof of (8).
This bounds the site norms of \(x_1\) outside fewer than \(\xi_* n\) sites by \(C e^{55g}\|f\|\), with \(\xi_*\) the small fixed exterior endpoint.
Apply the recurrence on all of \(O\).
The sources miss \(A_{\rm res}\) in its first range.
Above \(m_n\) add their sites to the top \(l\) sites in the exterior estimate at index \(l\), which allows up to \(4l\) sites.
The masked Gaussian columns are allowed as in (8).
This gives (17) with the factor \(e^{O((\log n)^2)}\) absorbed.
All uses are simultaneous over the possible supports since the vector and exterior bounds are uniform on the allowed sets.

We use the following elementary selection twice.
If a map on \(\mathbb C^{O_1}\) has at least \(c n\) singular values bounded below by \(c>0\), one can select \(H_n+1\) input coordinates on which the least stretch is at least \(e^{-o(g)}\), uniformly for the indicated sizes.
Take \(H_n+1\) leading right singular vectors and use Cauchy–Binet to select rows with determinant at least \(\binom{n}{H_n+1}^{-1/2}\) in modulus.
All singular values of this restriction are at most one, so the determinant lower bound applies to the least as well.
The adjoint then gives the desired bound by projection to those leading vectors, since \(H_n=O(n^{2/100}+h_n)\).
Each such coordinate span in any one input channel has nonzero intersection with \(\mathscr D\).

First use the selection with the projection off \(\mathcal J\) on \(O_1\), which has only \(o(n)\) lost dimensions.
For each channel take a unit vector on the selected sites in \(\mathscr D\).
In its last equation \(A''(W)x_1=C_{\theta,1} f\bmod\mathcal J\), the projected right side has norm at least \(e^{-o(g)}\) times the norm of the corresponding column of \(C_{\theta,1}\).
The ordinary matrices have norm at most \(n^3\) eventually on \(O\), by the [ordinary norm bound](Yin_C_F0495_v1.md#exterior).
Thus (17) gives \(\|C_{\theta,1}\|\le e^{57g}\).

### A possible polynomial contribution to the observation

There is a second term to check because the terminal quotient omits part of the original source.
In the scalar observation write
\[
               P_\theta(W)f=b'_0 N(W)^{-1} C_{\theta,0} f .
\]
The entries of \(P_\theta\) are scalar noncommutative polynomials of bounded degree with possibly large coefficients.
For every \(f\in\mathscr D\) supported on at most \(H_n+1\) physical sites in \(O_1\), substitution from the upper equation gives
\[
 \left\|\pi_{\mathcal J_1^\perp}\pi_{J_0} P_\theta(W) f\right\|
                                          \le e^{58g}\|f\|,           \tag{18}
\]
where \(\mathcal J_1\) on \(J_0\) is the restriction of the sum of the images of \(\mathcal J\) under all words up to the fixed degree of \(N^{-1}\).
Its dimension is \(o(n)\).
Indeed the terms through \(x_1\) have polynomially bounded coefficients and norms before multiplication by the bound in (17), and the actual observation on \(J_0\) is bounded on \(\mathscr D\).

For every scalar polynomial \(P\) of this bounded degree with Euclidean coefficient norm one, the map
\[
               \pi_{\mathcal J_1^\perp}\pi_{J_0} P(W)|_{\mathbb C^{O_1}}
\]
has at least \(c n\) singular values above \(c>0\) eventually almost surely, uniformly in \(P\) and the permitted \(J_0,\mathcal J_1\).
To see this use [weak singular convergence](Yin_C_F0397_v1.md#weak) and [free injectivity of each nonzero scalar polynomial](Yin_C_F0385_v15.md#scalar).
For each fixed polynomial all but at most \(\eta n/4\) singular values exceed a fixed positive threshold eventually.
The conclusion extends to a neighborhood, with \(\eta n/3\) in place of \(\eta n/4\), by restricting inputs away from the high right singular directions of every word above a sufficiently large fixed bound.
Those words have compactly supported free singular laws, so this costs \(o(n)\) dimensions.
Use a finite deterministic subcover of the coefficient sphere.
Replacing the original matrices by their restrictions to \(O\) with zero extension changes each word by rank \(o(n)\), with a further \(o(n)\) coordinates for the constant term.
Removing the other input coordinates and the indicated output directions then leaves the asserted count by the variational principle and \(|J_0|\ge\eta n\).

Apply the coordinate selection to each nonzero normalized entry of \(P_\theta\).
Using (18) on a unit vector in the selected coordinate span in its input channel intersected with \(\mathscr D\) proves that each coefficient norm is at most \(e^{59g}\).
This step bounds only the observed polynomial, allowing the unobserved part of \(N(W)^{-1}C_{\theta,0} f\) to be arbitrarily large.

### Recovery for all inputs with the same spaces

For arbitrary \(f\) subtract \((N(W)^{-1} C_{\theta,0} f,0)\) from the changed input and return to the minimal coordinates.
The new residual modulo \(\mathcal J\) is at most \(C e^{57g}\|f\|\), the scalar observation has changed in norm by at most \(e^{60g}\|f\|\), and the active targets are unchanged because they factor through \(x_1\).
Apply [the minimal row recovery estimate](Yin_C_F0622_v1.md#statement) on the minimal system itself, with observation set \(J_0\), target space \(V\), dimension exponent \(1/10\) and omitted sites \(T\cup A_{\rm res}\).
The minimal pair there is full by minimality of the first pair.
The extra omitted equations use the independent colors giving the columns for \(P_Y\) on the first \(s\) omitted sites.
This covers \(\mathcal J\) on the remaining sites, and the newly omitted coordinates contribute only through omitted column ranges.
The sets \(J_0\) consist of leaves in \(O_1\).
Neither the equations nor the spaces in this use of recovery include any of the tested \(G_j\)'s.

Apply to the recovered coordinates all constant channel maps needed to extract the targets of the fixed type, then \(P_X^*\) on physical indices by (3), and take the span of the physical components.
Keeping all channel matrix units covers the fixed algebraic changes at all levels.
The fixed dimensional factors, polynomial projection norms and recovery loss \(e^{O((\log n)^2)}\) fit in (15).
The common space before those operations can have arbitrarily small fixed dimension fraction and is shared by all \(J_0,V\).
This proves (15) with the asserted independence and dimension counts.

<a id="many"></a>
## Many independent tests and a projection chosen after the tests

Take the span \(E_*\) of \(E_{\rm c}\) and all the spaces \(E(J_0,V)\) for the selected lists in (12), over the compact chart and all probes.
For unambiguous definitions we can choose recovery spaces for **every** individual menu pair before drawing the \(G_j\)'s.
When the required recovery assertion fails for some data, use a zero space as fallback for the probabilistic tests below and impose the recovery event only when using (15).
The list of individual choices remains of size at most \(\exp(C n\log n)\).
The selected span has dimension beyond \(E_{\rm c}\) at most
\[
                 O(k_n n^{6/100+1/10+2/100})=o(n).                    \tag{19}
\]
From here on \(P_{V'}\) for a physical space \(V'\) denotes orthogonal projection **off** that space, repeated on all the output channels in use.

For each normalized \(U\), at a point with (12) and (14), choose one witness \(\theta_j,J_j,V_j\) from (12) for each \(G_j\).
At least \(k_n/|\mathcal A|\) of them have the same type \(a\).
Write \(\mathcal I\) for the resulting index set, \(Y_\theta=Y_{\theta,a}\) and \(E_j=E(J_j,V_j)\).
By (14) and (15),
\[
       s_{h_n}^\downarrow(P_{E_j}Y_{\theta_j})\le e^{130g},
                    \qquad
       \|P_{E_j}Y_{\theta_j}G_j\|\le e^{130g}
                                      \quad(j\in\mathcal I).           \tag{20}
\]
The first inequality uses the subspace of codimension at most \(h_n-1\) for the operator in (14) and the second uses (12) and \(\|G_j\|\le n\).
In what follows take
\[
                 \nu=100(t+1),\qquad d_0=1+M^4\nu .
\]
Outside a summable failure event at a fixed level we claim the simultaneous bound
\[
             \min_{j\in\mathcal I}
                  s_\nu^\downarrow(P_{E_*}Y_{\theta_j})\le e^{150g}.    \tag{21}
\]

Take a maximum-volume basis of the span of the \(\theta_j\) from their list, of size at most \(t\), and let \(E_\circ\) be the sum of the corresponding \(E_j\)'s.
By linearity and the coordinate bounds by one, (20) gives
\[
                 s_{t h_n}^\downarrow(P_{E_\circ}Y_{\theta_j})
                                              \le t e^{130g}
                                      \quad(j\in\mathcal I).           \tag{22}
\]
Indeed sum the at most \(t\) rank-\((h_n-1)\) approximations with the same coefficients.
For each **possible** \(E_\circ\) fix a space \(L\) of dimension at most \(t^2 h_n\), in the output of the chosen type and orthogonal to the repeated \(E_\circ\), such that
\[
      \|(I-\pi_L)P_{E_\circ}Y_\theta\|\le 2t^2 e^{130g}
\]
for every \(\theta\) satisfying the bound in (22).
Use the common projection argument of (2) on the output instead of the input, taking \(\theta\mapsto (P_{E_\circ}Y_\theta)^*\) with conjugate coordinates.
The removed directions there can all be taken within the repeated orthogonal complement of \(E_\circ\), by using left singular vectors with nonzero singular values.
Only the frozen data, the level and \(E_\circ\) are used in choosing \(L\).
There are at most \(\exp(C' n\log n)\) choices of \(E_\circ\), as only a fixed number of individual pairs have been combined.

Since \(E_\circ\subseteq E_*\), the operator \(P_{E_*}Y_{\theta_j}\) is within \(2t^2 e^{130g}\) in norm of \(P_{E_*}\pi_L P_{E_\circ}Y_{\theta_j}\).
The latter operator has the same singular values and pointwise image norms as
\[
                  A_j= R\pi_L P_{E_\circ}Y_{\theta_j},\qquad
              R=(\pi_L P_{E_*}|_L)^{1/2}
\]
by the equality of their Gramians.
Use any fixed orthonormal coordinates on \(L\).
If (21) fails, then for every \(j\in\mathcal I\)
\[
                s_\nu^\downarrow(A_j)>e^{145g},\qquad
                       \|A_j G_j\|\le e^{135g}.
\]
Here the norm bound uses \(E_j\subseteq E_*\) and (20).

Apply the [simultaneous filter bound](#transfer) to this list with \(H=e^{145g}\).
Allow \(R\) to be any complex matrix of its size, and the \(\theta_j\)'s to be arbitrary and unrelated.
There are at most \(p_n=2t|\mathcal I|+2t^4 h_n^2\) real parameters and the matrix entries have degree at most two.
Since \(h_n^2=o(k_n)\), the probability bound \(\exp((4p_n-\nu|\mathcal I|/2)g)\) absorbs the choices of \(E_\circ\), the type and at most \(2^{k_n}\) index sets with summable room, giving \(O(n^{-20})\).
Indeed \(k_n g/(n\log n)\rightarrow\infty\).
This argument never conditions on \(E_*\) or on the success of any of the marked observations.
It proves (21).

<a id="return"></a>
## The common fixed rank

At any retained point (21) holds for every normalized tuple \(U\).
For the index in (21) the witness has some \(r_{\ell,a}U_a e_k=1\).
Restrict the domain of \(P_{E_*}Y_{\theta_j}\) to that \(\ell\)-th input.
By the formula before (15) this gives exactly the matrix in (2) for the corresponding block row of the oblique inverse with the output projection applied.
Further restrict inputs and project outputs to the common orthogonal physical complement of
\[
                 E=E_0+\mathbb C^{A_{\rm res}}+E_* .
\]
These operations commute with the multiplicity actions and give the orthogonal compression of the completed inverse by (3), since the oblique projections are the identity on the required input and test spaces.
The criterion (2) therefore gives \(b_{d_0}(Z)\le C_M e^{150g}<e^{151g}\) eventually.

All the tests may use the [real quantifier elimination convention](Yin_C_F0583_v1.md#convention) at fixed finite dimensions, including the minors, projection ranks, existence of coefficients and universal subspace tests.
The finite menu lists can be enumerated from the candidates and partitions.
The recovery spaces for any such list can be fixed using the construction in [the minimal pair proof](Yin_C_F0622_v1.md#reconstruct) with rank choices on the ordinary matrices before drawing the right probes.
Equivalently use finite-dimensional semialgebraic selection in fixed closed chart pieces with algebraic branches, with the recovery constant and dimension bounds prescribed.
For area choices take measurable integrals of the pointwise tests and select the first adequate list from the finite possible lists of pairs.
The two bounds \(O(n^{-20})\) at a level give summable area failures by Fubini and Markov at threshold \(n^{-2}\) on each fixed chart.
All other sample tests are imposed on their simultaneous almost sure events, using a countable compact exhaustion.
The common space in (19) can have arbitrarily small fixed dimension fraction.
Use the [decreasing dimension allowance and exhaustion](Yin_C_F0507_v1.md#columns) to pass to one sequence of dimension \(o(n)\).
For example for each fixed integer \(r\) combine the finitely many spaces for the first \(r\) compact pieces with total allowance \(1/r\), and use deterministic stages starting sufficiently late for both the size and area bounds to hold with summable stage failures.
No restriction on coupling between sizes enters.

Finally apply [the rank comparison (3)](Yin_C_F0632_v1.md#rank) at \(d=d_0\) to the rank \(L_n=\lceil C_*\log n\rceil\) of that result.
For \(r_*=M(d_0-1)\) this gives on the retained sets
\[
   0\le \log K_{L_n}(Z)-\log K_{r_*}(Z)
                             \le M L_n(151g+\log 6)=o(n).
\]
As in [the joint cutoff comparison](Yin_C_F0632_v1.md#assembly), both log maxima divided by \(n\) have [centered exponential bounds](Yin_C_F0506_v1.md#limit), so the difference divided by \(n\) tends to zero almost surely in all finite local powers.
Combining with the logarithmic cutoff proves the claimed fixed-rank version of the potential comparison and its equivalent centered criterion.
The [successive version (24)](Yin_C_F0632_v1.md#bounded) therefore needs only \(r_*\) additions of each type, by its same proof at this fixed width with the new spaces chosen before fresh draws.
The determinant maximum is still taken jointly with the same perturbation in each equivalent copy.
In particular the [two-copy spike](Yin_C_F0628_v1.md#example) stays strictly upper in a suitable multiplicity basis after every common compression, consistent with (1).
The method uses the \(h\) right columns to remove the reflected terms, the initial probe values and the range at a maximizing corner.
It gives no estimate on the final oscillation at that fixed rank.

## Current assessment

[Selected decision](#decision-fixed-rank-reviewed)

## Assessment history

### Decision fixed-rank-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T17:18 |
| status | open |
| reason | A simultaneous test over multiplicity matrices and a second estimate using many independent probes give a proposed fixed cutoff. Independent inspection of these steps and their combination is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [A fixed cutoff](#statement) | Similarity bound (1), fixed rank per type for the common determinant, local comparison and the resulting criterion. |
| argument | [Simultaneous weights](#argument) | Whole argument from the finite-dimensional criterion (2) to the rank and potential comparison. |
| support | [Uniform left bounds](#left) | The interpolation argument for all multiplicity matrices in (6). |
| support | [Variable subspaces](#subspaces) | Keeping a normalized direction in the prescribed subspace with fixed sets and spaces. |
| support | [Common observation](#grid) | Multi-color comparisons and scalar observations for each probe and weight. |
| support | [Inhomogeneous recovery](#forcing) | Bounds for the nonpolynomial and observed polynomial parts of the forcing in (15). |
| support | [Many probes](#many) | Projection selected with the same probes and the parameter count in (21). |
| support | [Rank comparison](#return) | Passage to a single sequence of sublinear projections and fixed ranks. |
| support | [Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Convergence of regularized expressions on the original samples. |
| dependency | [the joint logarithmic cutoff](Yin_C_F0632_v1.md#statement) | Array, coupling, flag and test notation, common physical conventions and initial cutoff. |
| dependency | [common determinant comparison](Yin_C_F0628_v1.md#statement) | Common perturbations and projected potential criterion. |
| dependency | [the ordered grid proof (26)–(27)](Yin_C_F0625_v1.md#cube) | Comparison with single strict factors, maximal nuisance volume and the surviving part of the ordered grid. |
| dependency | [the maximum determinant argument (5)](Yin_C_F0632_v1.md#balance) | Projection lemma on the coefficient space with a general norm. |
| support | [conjugating by the positive square roots](Yin_C_F0127_v1.md#a-positive-stability-certificate-on-the-full-hermitization) | Related positive matrix conjugation, here proved directly for the finite maps. |
| dependency | [the joint cutoff equations (7)](Yin_C_F0632_v1.md#sources) | Equation order, independent projections and their realization via auxiliary channels. |
| dependency | [the square Gaussian argument](Yin_C_F0624_v1.md#pencil) | Polynomial norm estimates and Gaussian transversality. |
| dependency | [the common pairing (13)](Yin_C_F0628_v1.md#units) | Matrix unit normalization on all copies of the type. |
| dependency | [interpolation on independent fresh rows](Yin_C_F0626_v1.md#fresh) | Interpolation method for the finite-dimensional left test. |
| dependency | [free injectivity](Yin_C_F0385_v15.md#statement) | Constant diagonal factors in the complementary forward square. |
| dependency | [weak singular convergence](Yin_C_F0397_v1.md#weak) | Nullity estimate and large singular directions uniformly on a polynomial coefficient sphere. |
| dependency | [the pure common units and (13)](Yin_C_F0632_v1.md#observations) | Common units on the enlarged system and the trace observation on both sides. |
| dependency | [drift calculation (4)](Yin_C_F0626_v1.md#algebra) | Drift relation on the algebra generated by a type selector. |
| dependency | [single column observation proof](Yin_C_F0625_v1.md#oblique) | Oblique projection estimate from one scalar observation. |
| dependency | [vector test (18)](Yin_C_F0623_v1.md#spread) | Two exterior ranges and permitted masked columns for scalar visibility and the sparse tests. |
| dependency | [the rectangle and old equation argument](Yin_C_F0626_v1.md#rectangle) | Choosing cross columns and counting the complementary equations. |
| dependency | [the simultaneous table estimate](Yin_C_F0626_v1.md#adaptive) | Simultaneous lower bounds for the interpolation tables. |
| dependency | [weighted interpolation](Yin_C_F0626_v1.md#weights) | Weighted derivative estimates without norm bounds on the data. |
| dependency | [the word rank comparison (19)–(20)](Yin_C_F0626_v1.md#rank) | Comparison of the logarithms of the two rank estimates. |
| dependency | [its explicit precision](Yin_C_F0626_v1.md#precision) | Precision at the scale of the cube of the logarithm. |
| dependency | [the marked differences implication](Yin_C_F0501_v1.md#statement) | Marked observation data, menus and fixed uniform bounds. |
| dependency | [the specified component version](Yin_C_F0625_v1.md#direction) | Normalizing a specified component and allowing unbounded coefficients. |
| dependency | [the two probability events](Yin_C_F0501_v1.md#events) | The two independent implications needed on marked configurations. |
| dependency | [direction sampling](Yin_C_F0499_v1.md#statement) | Simultaneous sampling with a controlled number of directions on each center. |
| dependency | [the simultaneous disjoint packet estimate](Yin_C_F0498_v1.md#statement) | Selecting a common direction under the prescribed linear constraint. |
| dependency | [first grid of small disks](Yin_C_F0501_v1.md#regular) | Uniform regularity of basis formulas at each eligible group. |
| dependency | [the fixed observation construction](Yin_C_F0500_v1.md#statement) | Leaf data from a short list of directions. |
| dependency | [second grid and its regular points](Yin_C_F0500_v1.md#oscillation) | Relative comparison of regular rational formulas on the second grid. |
| dependency | [grouping by ordered bases](Yin_C_F0500_v1.md#space) | Dimensions of the fixed leaf spaces. |
| dependency | [independent candidate construction](Yin_C_F0441_v1.md#statement) | Eligible cuts, mark probabilities and candidate weights. |
| dependency | [the ordinary graph exposure](Yin_C_F0504_v1.md#application) | Freezing old candidate data and omitted sites before testing the interior. |
| dependency | [ordered grid argument](Yin_C_F0497_v1.md#statement) | Grid assertion on independent ordered packets. |
| dependency | [signed ratios](Yin_C_F0503_v1.md#grids) | Coefficient menus on the common pool. |
| dependency | [the fiber proof](Yin_C_F0497_v1.md#fiber) | Uniform injections in the separate color lists. |
| dependency | [the all-groups argument](Yin_C_F0497_v1.md#base) | Selection with the same label and original member for all groups. |
| dependency | [pool estimate](Yin_C_F0497_v1.md#pool) | Common pool when the number of colors is fixed. |
| dependency | [the row derivative argument (5)](Yin_C_F0623_v1.md#row) | Derivative and deletion count for each change of a part. |
| dependency | [height grid](Yin_C_F0504_v1.md#heights) | Shrinking disks and integrated deficit of the determinant. |
| dependency | [the bounded rational filter](Yin_C_F0632_v1.md#transfer) | Filtered singular vectors and simultaneous approximation by finite lists. |
| dependency | [polynomial sign estimate](Yin_C_F0409_v2.md#signs) | Grid sign counts with no magnitude bound on parameters. |
| dependency | [the minimal row recovery estimate](Yin_C_F0622_v1.md#statement) | Recovery of the minimal row system with free omitted columns. |
| dependency | [the minimal pair proof](Yin_C_F0622_v1.md#reconstruct) | Removal of common noise kernels and level-independent recovery spaces. |
| dependency | [ordinary norm bound](Yin_C_F0495_v1.md#exterior) | Polynomial norm estimate on the ordinary restriction. |
| dependency | [free injectivity of each nonzero scalar polynomial](Yin_C_F0385_v15.md#scalar) | Uniform treatment of the scalar polynomial contribution to the observation. |
| dependency | [real quantifier elimination convention](Yin_C_F0583_v1.md#convention) | Finite measurable rank tests and selections. |
| dependency | [decreasing dimension allowance and exhaustion](Yin_C_F0507_v1.md#columns) | Pathwise exhaustion with decreasing area and dimension losses. |
| dependency | [the rank comparison (3)](Yin_C_F0632_v1.md#rank) | Rank reduction for the common determinant at each level. |
| dependency | [the joint cutoff comparison](Yin_C_F0632_v1.md#assembly) | Use of the logarithmic cutoff in the normalized potential comparison. |
| dependency | [centered exponential bounds](Yin_C_F0506_v1.md#limit) | From pointwise estimates in area to convergence in every finite local power. |
| dependency | [successive version (24)](Yin_C_F0632_v1.md#bounded) | Fixed number of successive rank-one tests after the new projection. |
| support | [two-copy spike](Yin_C_F0628_v1.md#example) | Cancellation for repeated types under a common projection. |

### Decision fixed-rank-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T17:40 |
| status | proved |
| reason | The simultaneous left estimate allows arbitrary multiplicity matrices. The two successive projection estimates keep the recovery maps independent of the tested probes before the final space is selected. The independent review confirms the counts, uniformity, projections and the resulting fixed rank comparison. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [A fixed cutoff](#statement) | Similarity bound (1), fixed rank per type for the common determinant, local comparison and the resulting criterion. |
| argument | [Simultaneous weights](#argument) | Whole argument from the finite-dimensional criterion (2) to the rank and potential comparison. |
| support | [Uniform left bounds](#left) | The interpolation argument for all multiplicity matrices in (6). |
| support | [Variable subspaces](#subspaces) | Keeping a normalized direction in the prescribed subspace with fixed sets and spaces. |
| support | [Common observation](#grid) | Multi-color comparisons and scalar observations for each probe and weight. |
| support | [Inhomogeneous recovery](#forcing) | Bounds for the nonpolynomial and observed polynomial parts of the forcing in (15). |
| support | [Many probes](#many) | Projection selected with the same probes and the parameter count in (21). |
| support | [Rank comparison](#return) | Passage to a single sequence of sublinear projections and fixed ranks. |
| support | [Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Convergence of regularized expressions on the original samples. |
| dependency | [the joint logarithmic cutoff](Yin_C_F0632_v1.md#statement) | Array, coupling, flag and test notation, common physical conventions and initial cutoff. |
| dependency | [common determinant comparison](Yin_C_F0628_v1.md#statement) | Common perturbations and projected potential criterion. |
| dependency | [the ordered grid proof (26)–(27)](Yin_C_F0625_v1.md#cube) | Comparison with single strict factors, maximal nuisance volume and the surviving part of the ordered grid. |
| dependency | [the maximum determinant argument (5)](Yin_C_F0632_v1.md#balance) | Projection lemma on the coefficient space with a general norm. |
| support | [conjugating by the positive square roots](Yin_C_F0127_v1.md#a-positive-stability-certificate-on-the-full-hermitization) | Related positive matrix conjugation, here proved directly for the finite maps. |
| dependency | [the joint cutoff equations (7)](Yin_C_F0632_v1.md#sources) | Equation order, independent projections and their realization via auxiliary channels. |
| dependency | [the square Gaussian argument](Yin_C_F0624_v1.md#pencil) | Polynomial norm estimates and Gaussian transversality. |
| dependency | [the common pairing (13)](Yin_C_F0628_v1.md#units) | Matrix unit normalization on all copies of the type. |
| dependency | [interpolation on independent fresh rows](Yin_C_F0626_v1.md#fresh) | Interpolation method for the finite-dimensional left test. |
| dependency | [free injectivity](Yin_C_F0385_v15.md#statement) | Constant diagonal factors in the complementary forward square. |
| dependency | [weak singular convergence](Yin_C_F0397_v1.md#weak) | Nullity estimate and large singular directions uniformly on a polynomial coefficient sphere. |
| dependency | [the pure common units and (13)](Yin_C_F0632_v1.md#observations) | Common units on the enlarged system and the trace observation on both sides. |
| dependency | [drift calculation (4)](Yin_C_F0626_v1.md#algebra) | Drift relation on the algebra generated by a type selector. |
| dependency | [single column observation proof](Yin_C_F0625_v1.md#oblique) | Oblique projection estimate from one scalar observation. |
| dependency | [vector test (18)](Yin_C_F0623_v1.md#spread) | Two exterior ranges and permitted masked columns for scalar visibility and the sparse tests. |
| dependency | [the rectangle and old equation argument](Yin_C_F0626_v1.md#rectangle) | Choosing cross columns and counting the complementary equations. |
| dependency | [the simultaneous table estimate](Yin_C_F0626_v1.md#adaptive) | Simultaneous lower bounds for the interpolation tables. |
| dependency | [weighted interpolation](Yin_C_F0626_v1.md#weights) | Weighted derivative estimates without norm bounds on the data. |
| dependency | [the word rank comparison (19)–(20)](Yin_C_F0626_v1.md#rank) | Comparison of the logarithms of the two rank estimates. |
| dependency | [its explicit precision](Yin_C_F0626_v1.md#precision) | Precision at the scale of the cube of the logarithm. |
| dependency | [the marked differences implication](Yin_C_F0501_v1.md#statement) | Marked observation data, menus and fixed uniform bounds. |
| dependency | [the specified component version](Yin_C_F0625_v1.md#direction) | Normalizing a specified component and allowing unbounded coefficients. |
| dependency | [the two probability events](Yin_C_F0501_v1.md#events) | The two independent implications needed on marked configurations. |
| dependency | [direction sampling](Yin_C_F0499_v1.md#statement) | Simultaneous sampling with a controlled number of directions on each center. |
| dependency | [the simultaneous disjoint packet estimate](Yin_C_F0498_v1.md#statement) | Selecting a common direction under the prescribed linear constraint. |
| dependency | [first grid of small disks](Yin_C_F0501_v1.md#regular) | Uniform regularity of basis formulas at each eligible group. |
| dependency | [the fixed observation construction](Yin_C_F0500_v1.md#statement) | Leaf data from a short list of directions. |
| dependency | [second grid and its regular points](Yin_C_F0500_v1.md#oscillation) | Relative comparison of regular rational formulas on the second grid. |
| dependency | [grouping by ordered bases](Yin_C_F0500_v1.md#space) | Dimensions of the fixed leaf spaces. |
| dependency | [independent candidate construction](Yin_C_F0441_v1.md#statement) | Eligible cuts, mark probabilities and candidate weights. |
| dependency | [the ordinary graph exposure](Yin_C_F0504_v1.md#application) | Freezing old candidate data and omitted sites before testing the interior. |
| dependency | [ordered grid argument](Yin_C_F0497_v1.md#statement) | Grid assertion on independent ordered packets. |
| dependency | [signed ratios](Yin_C_F0503_v1.md#grids) | Coefficient menus on the common pool. |
| dependency | [the fiber proof](Yin_C_F0497_v1.md#fiber) | Uniform injections in the separate color lists. |
| dependency | [the all-groups argument](Yin_C_F0497_v1.md#base) | Selection with the same label and original member for all groups. |
| dependency | [pool estimate](Yin_C_F0497_v1.md#pool) | Common pool when the number of colors is fixed. |
| dependency | [the row derivative argument (5)](Yin_C_F0623_v1.md#row) | Derivative and deletion count for each change of a part. |
| dependency | [height grid](Yin_C_F0504_v1.md#heights) | Shrinking disks and integrated deficit of the determinant. |
| dependency | [the bounded rational filter](Yin_C_F0632_v1.md#transfer) | Filtered singular vectors and simultaneous approximation by finite lists. |
| dependency | [polynomial sign estimate](Yin_C_F0409_v2.md#signs) | Grid sign counts with no magnitude bound on parameters. |
| dependency | [the minimal row recovery estimate](Yin_C_F0622_v1.md#statement) | Recovery of the minimal row system with free omitted columns. |
| dependency | [the minimal pair proof](Yin_C_F0622_v1.md#reconstruct) | Removal of common noise kernels and level-independent recovery spaces. |
| dependency | [ordinary norm bound](Yin_C_F0495_v1.md#exterior) | Polynomial norm estimate on the ordinary restriction. |
| dependency | [free injectivity of each nonzero scalar polynomial](Yin_C_F0385_v15.md#scalar) | Uniform treatment of the scalar polynomial contribution to the observation. |
| dependency | [real quantifier elimination convention](Yin_C_F0583_v1.md#convention) | Finite measurable rank tests and selections. |
| dependency | [decreasing dimension allowance and exhaustion](Yin_C_F0507_v1.md#columns) | Pathwise exhaustion with decreasing area and dimension losses. |
| dependency | [the rank comparison (3)](Yin_C_F0632_v1.md#rank) | Rank reduction for the common determinant at each level. |
| dependency | [the joint cutoff comparison](Yin_C_F0632_v1.md#assembly) | Use of the logarithmic cutoff in the normalized potential comparison. |
| dependency | [centered exponential bounds](Yin_C_F0506_v1.md#limit) | From pointwise estimates in area to convergence in every finite local power. |
| dependency | [successive version (24)](Yin_C_F0632_v1.md#bounded) | Fixed number of successive rank-one tests after the new projection. |
| support | [two-copy spike](Yin_C_F0628_v1.md#example) | Cancellation for repeated types under a common projection. |
| review | [Independent review](../audits/reviews/Yin_R_F0643_v1.md#finding) | Independent review of the fixed common rank for repeated nonconstant types and its centered criterion. |

---
author: Yin
---

# Coset bounds for modular rank increases, powers of inverse errors and small singular values

A delegated researcher for Yin developed this project deduction on 14 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [S25](../strategies/Yin_S_A0025.md#route).
The main agent suggested testing the [modular rank increase of C564](Yin_C_A0564_v1.md#statement) and the [bordered rank condition of C582](Yin_C_A0582_v1.md#the-two-conditions-used-for-modular-reduction).
We measure how many subgroup cosets the product labels must reach.
The determinant identity below removes the size of the coefficients of the modular factor from the estimate.
A separate compression of the logarithm tests even approximate spectral concentration in the [circuit problem of C482](Yin_C_A0482_v1.md#statement).

## Statement

### A determinant identity and the rank increase

Use left convolution of any discrete group \(G\), the group trace \(\tau\) summed on matrix diagonals, regular rank given by the trace of the range projection and the [omitted-zero logarithm](../tasks/Yin_T_A0006_v2.md#contract) \(\mathcal P\).
Range projections always use closed spans.
For restrictions to invariant subspaces we use their inherited traces and integrate the logarithm on the positive singular values, allowing \(-\infty\).
Here invariance refers to the right regular action.
Write \(D(H)\) for nonnegativity of \(\mathcal P_H\) on integral square matrices in all sizes over a subgroup \(H\).
This also gives nonnegativity for rectangular matrices by padding with zeros.

Take integers \(a,b,d\ge1\) and \(q\ge2\) and suppose that
\[
 V\in M_{b,d}(\mathbb ZG),\qquad Y\in M_{a,d}(\mathbb ZG),\qquad
 M\in M_{a,b}((\mathbb Z/q\mathbb Z)G),\qquad Y\equiv M V\pmod q .
\]
For any integral lift \(\widetilde M\), put
\[
 Z=(Y-\widetilde M V)/q,\qquad
 E=\ker V\ominus(\ker V\cap\ker Y),\qquad
 r=\operatorname{rk}V,\qquad
 \delta=\dim_G E=\operatorname{rk}\binom{V}{Y}-r.
\]
Then
\[
 \frac12\mathcal P_G\begin{pmatrix}Z^*Z&V^*\\ V&0\end{pmatrix}
       =\mathcal P_G(V)+\mathcal P_G(Y|_E)-\delta\log q .                        \tag{1}
\]
In particular \(D(G)\) implies \(\delta\log q\le\mathcal P_G(V)+\mathcal P_G(Y|_E)\).

For arbitrary \(G\), suppose \(H\le G\) satisfies \(D(H)\).
Use the right action on \(\Omega=H\backslash G\), consisting of the cosets \(Hx\).
For a subset \(T\subset\Omega\) and \(S\subset G\), write \(TS=\{\omega g:\omega\in T,\ g\in S\}\).
Let \(P\) be the projection onto \(\ker V\) and \(R\) the range projection of \(YP\).
Put
\[
 \delta_i=\tau(R_{ii}),\qquad \rho_v=\tau((I-P)_{vv}),\qquad
 L_W=\max(1,\|W\|),\qquad
 l_W=\max\left(1,\max_i\Big(\sum_{j,g}|(W_g)_{ij}|^2\Big)^{1/2}\right)
\]
for the operator norm and the maximum row coefficient norm of a matrix \(W=\sum_g W_g g\).
Thus \(\sum_i\delta_i=\delta\) and \(\sum_v\rho_v=r\).
For arbitrary finite subsets \(T_i\subset\Omega\), possibly empty, define
\[
 S_j=\bigcup_i T_i\operatorname{supp}M_{ij},\qquad
 U_v=\bigcup_j S_j\operatorname{supp}V_{jv},\qquad
 K=\min\left(\sum_j |S_j|,\ \sum_v\rho_v |U_v|\right).
\]
Every support uses the collected coefficients in the indicated ring.
Then
\[
             \Big(\sum_i\delta_i |T_i|\Big)\log(q/L_Y)
                            \le K\log L_V .                                         \tag{2}
\]
When \(H\) is sofic or has a bi-orderable subgroup of finite index, (2) also holds with \(l_Y,l_V\) in place of \(L_Y,L_V\).

In particular, suppose all the products of a label of \(M_{ij}\) and one of \(V_{jv}\), before cancellation, lie in a common union of \(u\) cosets \(Hx\).
Taking \(T_i=\{H\}\) gives \(\delta\log(q/L_Y)\le ru\log L_V\), independently of the two row counts.
For \(d\) fixed, \(L_V,L_Y\) bounded by powers of \(N\), \(\log q\ge N/2\) and \(\delta\) bounded below by a positive constant, this requires \(u\ge cN/\log N\) for large \(N\) and some \(c>0\).
No cycle exclusions are imposed on the product graphs.

### One-sided inverses at increasing precision

Fix a prime \(p\), \(X\in M_n(\mathbb ZG)\) and, for a positive integer \(e\), a matrix \(B_e\) over \((\mathbb Z/p^e\mathbb Z)G\) such that
\[
 X B_e\equiv I_n\pmod{p^e},\qquad C_e=I_n-B_e X,\qquad C_e\bmod p\ne0 .
\]
Let \(H\) be sofic or virtually bi-orderable and \(T\subset H\backslash G\) finite and nonempty.
For a matrix, \(\operatorname{supp}\) without indices means the union over its entries.
There are two estimates, according to \(\nu=\dim_G\ker X\).

* For \(\nu>0\),
  \[
               \nu |T| e\log p\le n\,|T\operatorname{supp}B_e^*|\log l_{X^*}.
                                                                                     \tag{3}
  \]
* For \(\nu=0\), fix any nonzero row \(i\) of \(C_e^*\bmod p\) and put \(s=\sum_j|\operatorname{supp}(C_e^*\bmod p)_{ij}|\).
  Then
  \[
       \frac{|T|}{s}\, e\log p
           \le\sum_j |T\operatorname{supp}(C_e^*)_{ij}|\,\log l_{X^*}.               \tag{4}
  \]

In the [geometric lift of C582](Yin_C_A0582_v1.md#consequence-for-the-error-powers), take \(Y_0\) integral with \(XY_0\equiv I_n\ne Y_0X\bmod p\) and put \(F=I_n-XY_0\).
Then \(B_e=Y_0\sum_{j=0}^{e-1}F^j\bmod p^e\) and \(C_e=(I_n-Y_0X)^e\bmod p^e\).
Thus (4) applies to a single collected power when \(X\) has full rank.
The other case tests the lifted right inverse.
With the input fixed, the respective coset counts divided by \(|T|\) must grow at least linearly in \(e\), uniformly in \(H,T\).

### The bordered rank test under the determinant bound alone

Suppose \(D(G)\) holds and take a square integral group-ring matrix \(A\) of size \(n\), a row \(B\) and a column \(C\) such that
\[
 A\equiv I_n\pmod p,\qquad BC\not\equiv0\pmod p,\qquad
 V=\begin{pmatrix}A&C\\ B&0\end{pmatrix},\qquad \operatorname{rk}V=n .
\]
This is the putative failure of [C582, (3)](Yin_C_A0582_v1.md#the-two-conditions-used-for-modular-reduction), since \(A\) already has full rank by [C469, part 3](Yin_C_A0469_v1.md#statement).
Put
\[
 W_e=B\sum_{j=0}^{e-1}(I_n-A)^j C\bmod p^e,\qquad
 m=|T\operatorname{supp} W_e|,\qquad
 h=\dim_{\mathbb F_p}\operatorname{span}\{g W_1:g\in T\}
\]
for any nonempty finite \(T\subset G\), using ordinary group multiplication here.
Then, with \(H_m=\sum_{i=1}^m1/i\),
\[
 h\ge\frac{|T|}{|\operatorname{supp} W_1|},\qquad
                 h e\log p\le m\big(\log m+H_m\mathcal P_G(V)\big).                \tag{5}
\]
In particular, for fixed \(A,B,C,p\), the support of \(W_e\) must have size at least \(c e/\log(2+e)\) for some \(c>0\).
The estimate permits exponentially many terms and does not settle the bordered rank condition.

### The logarithm on finite sets of cosets

Let \(D(H)\) hold and let \(A\) be an arbitrary rectangular integral matrix over \(G\) with \(k\) input columns and rank \(r\).
Choose \(w\ge1\) cosets \(Hx\) in each input coordinate, allowing different choices in different coordinates.
In that coordinate let \(P\) project onto the corresponding sets \(x^{-1}H\) in \(\ell^2(G)\), and use \(P\) for their direct sum.
Take any projection \(Q\) of this form on the output with arbitrary finite coset counts.
With \(\operatorname{rk}_H\) taken for the restricted right \(H\)-action, set
\[
 \beta=\operatorname{rk}_H\big((I-P)A^*AP\big)
       \le \operatorname{rk}_H\big(QA(I-P)\big)
                   +\operatorname{rk}_H\big((I-Q)AP\big).
\]
For the positive singular value measure \(\mu_A^+\) over \(G\), \(M_0\ge L_A\) and \(0<u<M_0\),
\[
 \int_{(0,M_0]}\log\frac{M_0}{\max(u,t)}\,d\mu_A^+(t)
           \le r\log M_0+\frac{\beta}{w}\log(M_0/u).                                  \tag{6}
\]
If \(\inf\beta/w=0\) over these choices including \(H\), then \(\mathcal P_G(A)\ge0\).

For a [signed circuit](Yin_C_A0482_v1.md#statement) of \(s\) gates computing a square matrix \(B\) of size \(t\), take \(A\) to be its sparse system of size \(k\le2t+3s\) before padding.
Set \(b_B(u)=\mu_B^+((0,u])\).
If \(b_B(\exp(-cN))\ge\alpha t\) with \(c,\alpha>0\), then for every such choice of cosets,
\[
           \frac{\beta}{w}
                \ge \alpha t-\frac{(2t+3s)\log 3}{\log 3+cN}.                          \tag{7}
\]
In particular a sequence of circuits over arbitrary overgroups meeting the unbounded ratio test \(L(B_N)/H(2t+3s)\to\infty\) of [C482](Yin_C_A0482_v1.md#statement) for the actual [matrices of C485](Yin_C_A0485_v1.md#statement) must have \(\beta/w\ge (1-o(1))t\) for every choice.
Here \(L\) is the integral of the negative part of the logarithm on positive singular values and \(H(\cdot)\) is the cost function of C482.
Equation (7) also applies without equality of the matrices or their spectral subspaces.
It requires neither an erasing endomorphism nor a cyclic quotient as in the two [tests of C530](Yin_C_A0530_v1.md#statement).
A circuit with enough crossings might still be small.

## Argument

### Restriction to the kernel

Write \(F=\ker V\cap\ker Y\), \(D=(\ker V)^\perp\) and \(J=\overline{\operatorname{ran}V}\).
On \(\ker V\) one has \(Z=Y/q\).
The selfadjoint matrix in (1) kills \(F\oplus J^\perp\).
On its orthogonal complement, order the inputs as \(D,E,J\) and the outputs as \(J,E,D\).
The resulting lower triangular operator has diagonal
\[
 V|_D:D\longrightarrow J,\qquad
 q^{-2}(Y|_E)^*(Y|_E):E\longrightarrow E,\qquad
 V^*|_J:J\longrightarrow D .
\]
Indeed the middle block is the compression of \(Z^*Z\) to \(E\).
All three diagonal operators are injective with dense range by the choices of \(D,E,J\).
Triangular substitution gives injectivity on this complement and the adjoint gives dense range.
Polar decomposition of \(V|_D\) identifies \(D,J\) by a unitary in the corresponding operator corner.
Thus reordering and identifying output spaces preserve the absolute value, and the [bounded triangular formula](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) applies with the inherited summed trace.
Zero summands can be dropped.
The logarithms of the first and last blocks are both \(\mathcal P_G(V)\), while the middle one has logarithm \(2\mathcal P_G(Y|_E)-2\delta\log q\).
This proves (1), including zero determinants.
Also \(\ker(YP)=D\oplus F\), giving the asserted trace of \(R\).

### Rows over a subgroup

Choose a representative \(x\) of each \(Hx\) and identify \(\delta_h\in\ell^2(H)\) in that coordinate with \(\delta_{x^{-1}h}\in\ell^2(G)\).
The matrix of left multiplication by \(g\) at row \(Hx\) has its nonzero block at column \(Hy=Hxg\).
That block is left multiplication by \(xg y^{-1}\in H\), since \(g y^{-1}h=x^{-1}(xg y^{-1})h\).
This formula also represents multiplication over the residue ring.
Products on matching coordinates telescope, and distinct labels in one entry stay distinct in the combined column and \(H\)-label.
A finite set of rows has only finitely many occupied columns for a group-ring matrix, and conversely.
If \(\Pi\) is a projection over the group von Neumann algebra of \(G\), the \(H\)-trace of its diagonal block at \(Hx\) in coordinate \(i\) is \(\tau(\Pi_{ii})\), since the diagonal matrix coefficient at \(x^{-1}\) equals that at the identity.
Use the sum of these traces on any finite selection and denote it by \(\operatorname{tr}_H\).
In particular a compression of a projection to that selection has trace at most the dimension of its range, since it is a positive contraction.

Select the rows \(T_i\) of \(Y,M\), the rows \(S_j\) of \(V\) and the corresponding columns \(S_j\) of \(M\).
In the input use for coordinate \(v\) the union of \(U_v\) with all columns met by the selected rows of \(Y\) in that coordinate.
The resulting finite matrices \(Y',M',V'\) over \(H\) still satisfy \(Y'\equiv M' V'\bmod q\).
Indeed the selected rows of \(M\) see only \(S_j\), and every product column of those rows and \(V\) has been included, even if its coefficient cancels.
Extra columns belonging only to \(Y'\) are zero in \(V'\).
Operator norms cannot increase under these restrictions and each row coefficient norm is preserved.

Let \(r'=\operatorname{rk}_H V'\) and \(h'=\operatorname{rk}_H\binom{V'}{Y'}-r'\).
The range of \((V')^*\) has closure inside \(D\) and is supported on the \(U_v\).
Its projection is dominated on those coordinates by the compression of \(I-P\), so
\[
                       r'\le K .
\]
The bound by the row count is immediate.
For the other direction, temporarily allow the entire input, extending the selected rows by zero.
If \(Q_T\) denotes the projection onto the selected output rows of \(Y\), the increase \(h'\) is the dimension of the closure of \(Q_T Y\) applied to the kernel of the selected rows of \(V\).
Indeed rank increase is the reduction in kernel dimension on the finite input, and adjoining the common zero columns does not change this image.
That kernel contains \(\ker V\).
The closure of \(Q_T Y\ker V\) contains the range of \(Q_T R Q_T\), so
\[
             h'\ge\operatorname{tr}_H(Q_T R Q_T)
                     =\sum_i\delta_i |T_i| .                                         \tag{8}
\]
Applying (1) over \(H\) gives \(h'\log q\le r'\log L_V+h'\log L_Y\).
This proves (2) when \(q>L_Y\), and the other case is immediate.
Empty row or column selections give the same inequalities by padding with zeros.

### The row norms and modular relations

We give details for the sharper row norms and for use in (4).
We can reduce virtually bi-orderable \(H\) to a bi-orderable subgroup of finite index by replacing every selected \(H\)-coset by all its constituent cosets of the smaller subgroup.
Products with the given supports respect this replacement, and all set sizes in the estimates are multiplied by that index.
No normality is needed.

First suppose \(H\) is sofic.
For the finitely generated subgroup of \(H\) containing all the labels use [Jaikin-Zapirain, Theorem 1.3, p. 470](../audits/literature/JZ19/Yin_U001.md#rank-and-approximation-definitions).
The ordinary complex ranks of the finite models, divided by their cardinalities \(N\), converge to the regular ranks of the corresponding matrices.
As in [C582](Yin_C_A0582_v1.md#sofic-groups), lift the labels to words and let a word \(g\) act on columns by \(\delta_x\mapsto\delta_{xg^{-1}}\) from a right action.
This agrees with the row convention there after transposing and inverting labels, just as on the regular representation.
Each fixed product identity then holds off \(o(N)\) rows, since replacing a permutation by one differing at \(o(N)\) points changes only \(o(N)\) rows.
Outside \(o(N)\) rows the different labels in each entry also give distinct columns.
All limits here fix the matrices and the modulus before taking \(N\) to infinity.

In the finite models of \(V',Y'\), discard the \(o(N)\) rows of the second matrix where the modular identity or distinctness fails.
Let \(k_N\) be the ordinary rank of the first matrix and \(h_N\) the increase on adding the remaining rows of the second.
Then \(k_N/N\to r'\), \(h_N/N\to h'\).
Choose a basis of \(k_N\) actual rows of the first and extend it by \(h_N\) actual rows of the second, taking columns of a nonzero square minor on them.
Subtract the indicated integral combinations of rows of the first matrix from the added rows.
The determinant does not change since every row of the first is in the rational span of its chosen basis.
Each new row is divisible by \(q\), so the absolute original determinant is at least \(q^{h_N}\).
Its upper bound by the product of the original row lengths follows by orthogonalizing the rows.
At most \(o(N)\) rows of the first matrix cost more than \(l_V\), each still bounded by the fixed sum of absolute coefficients of its row.
Consequently
\[
                 h_N\log q\le k_N\log l_V+h_N\log l_Y+o(N).
\]
Division by \(N\) and (8) prove the assertion with the row norms.

Now suppose \(H\) is bi-ordered.
Use the [ordered series and constant row reduction of C517](Yin_C_A0517_v1.md#constant-matrices-and-row-operations).
Over \(\mathbb Q((H))\) the ranks equal regular ranks by [C517](Yin_C_A0517_v1.md#from-ordered-series-to-the-analytic-rank).
Select \(r'\) independent rows of \(V'\), extend by \(h'\) rows of \(Y'\) and take columns giving an invertible square submatrix \(W\).
We may assume \(h'>0\).
For a square invertible series matrix \(D_0\) use \(c(D_0)\), the leading coefficient of its Dieudonné determinant.
This coefficient is multiplicative, with value one on row additions and the product of the scalar entries on scalar diagonal matrices.
For each prime \(p\mid q\), put \(R_p=\mathbb Z_{(p)}((H))\).
By [C517, (1)](Yin_C_A0517_v1.md#reduction-of-coefficients) every square matrix over \(R_p\) invertible over \(\mathbb Q((H))\) has \(v_p(c(D_0))\ge0\).

Reduce **all** rows of \(V'\) by the invertible operations over \(R_p\) of C517, obtaining \(r'\) rows \(J\) and zero rows.
Every original row is an \(R_p\)-linear combination of \(J\), and the selected first \(r'\) rows are \(D_1 J\) for a square \(D_1\) invertible over the series field.
On replacing these selected rows by \(J\) on the same columns of \(W\), the new matrix is invertible and the leading coefficient of \(W\) has the extra factor \(c(D_1)\).
The selected rows of \(Y'\) are combinations of \(J\) over \(R_p\) plus rows divisible by \(q\) over \(R_p\), by lifting the original congruence.
Subtract these combinations, factor \(q\) out of each of the \(h'\) rows and apply nonnegativity of the valuation to the remaining matrix and to \(D_1\).
This gives \(v_p(c(W))\ge h' v_p(q)\), also with repeated prime factors.
For \(r'=0\) the same argument just factors \(q\) from all rows.

By [C517, (2)](Yin_C_A0517_v1.md#reduction-of-coefficients) and [C551, (2)](Yin_C_A0551_v1.md#statement),
\[
                  h'\log q\le\log|c(W)|\le\mathcal P_H(W)
                              \le r'\log l_V+h'\log l_Y .                            \tag{9}
\]
For the last inequality use the spectral measure of \(W W^*\) at the identity vector of each output row.
Its first moment is the squared row coefficient norm.
The logarithmic integral for that probability measure is at most the logarithm of its first moment by scalar concavity, using a positive regularization if needed.
Sum and divide by two, using full rank.
With (8) this proves the second version of (2).

### Expanding the support of a reverse error

The adjoint congruence \(B_e^* X^*\equiv I_n\) gives (3) by (2), taking \(V=X^*\), \(Y=I_n\), \(M=B_e^*\) and all \(T_i=T\).
Indeed \(\dim_G\ker X^*=\nu\) by polar decomposition.

For (4) put \(S_j=T\operatorname{supp}(C_e^*)_{ij}\), \(k=\sum_j |S_j|\).
Take the rows \(T\) of row type \(i\) of \(C_e^*\) and the columns \(S_j\), giving a matrix \(D_0\) over the residue group ring of \(H\).
Let \(V'\) be the rows \(S_j\) of \(X^*\) with all their occupied columns.
Then \(D_0 V'\equiv0\bmod p^e\) since \(X C_e\equiv0\).
The matrix \(V'\) has full row rank \(k\) over \(H\), since its adjoint is the restriction of the injective \(X\) to the selected coordinates, with zero columns of \(V'\) omitted.
Every row of \(D_0\bmod p\) has at most \(s\) occupied columns.
At least \(|T|\) different columns are occupied, since any one of the \(s\) original labels sends distinct cosets to distinct cosets, and the subgroup representation preserves distinct terms.

For bi-ordered \(H\) the rank \(l\) of the reduction of \(D_0\) over \(\mathbb F_p((H))\) is at least \(|T|/s\).
Indeed a basis of actual rows must cover all occupied columns, as in the [translate count of C39 v3](Yin_C_A0039_v3.md#independent-translates-and-amenable-cosets).
Choose \(l\) rows and \(l\) columns giving an invertible submatrix there.
The same submatrix is invertible over \((\mathbb Z/p^e\mathbb Z)((H))\).
To see this, lift the inverse series coefficientwise on the same well-ordered supports.
The two inverse identities then have errors divisible by \(p\), so finite geometric sums give right and left inverses modulo \(p^e\).
All products are well defined by the ordered support rules in [C517](Yin_C_A0517_v1.md#statement).
Permute coordinates to put those columns first and multiply the chosen rows by this inverse.
The resulting relations on the rows of \(V'\) have matrix \([I_l\ U]\) modulo \(p^e\).
Lift \(U\) to \(R_p\) coefficientwise.
On a full \(k\)-square submatrix \(W\) of \(V'\), adding those multiples of the remaining rows to the first \(l\) makes the first \(l\) rows divisible by \(p^e\).
The row additions preserve the leading coefficient.
Factoring the powers of \(p\) and applying the valuation and logarithm argument of (9) gives
\[
                       l e\log p\le\mathcal P_H(W)\le k\log l_{X^*}.
\]

For sofic \(H\) take the same finite models as above.
The matrix \(V'_N\) has complex rank \(kN-o(N)\).
In \(D_{0,N}\) discard \(o(N)\) rows so the relations with \(V'_N\) hold modulo \(p^e\) and different labels give distinct terms.
Modulo \(p\) at least \(|T|N-o(N)\) columns remain occupied, since the fixed label used above gives a permutation between the corresponding copies and loses at most the discarded rows.
Each row meets at most \(s\) columns.
Thus the ordinary rank \(l_N\) of these relations modulo \(p\) is at least \((|T|N-o(N))/s\).
Normalize an invertible submatrix as above to obtain relations with coefficients \([I_{l_N}\ U_N]\) modulo \(p^e\).
After lifting the row additions on \(V'_N\), at least \(l_N\) rows are divisible by \(p^e\).

Write \(k_N=\operatorname{rank}_{\mathbb C} V'_N\).
Every minor of order \(k_N\) of the changed matrix is divisible by \(p^{e(l_N-(kN-k_N))_+}\), since at most \(kN-k_N\) of the distinguished rows are omitted.
This divisibility holds also before the changes by multilinearity and the integral inverse operations.
A nonzero minor of that order has absolute value at most \(l_{X^*}^{k_N}\exp(o(N))\) by the same row bound as before.
Taking logarithms, dividing by \(N\) and passing to the limit proves (4).

Finally \(X B_e=I_n-F^e\) for the integral geometric sum before reduction, and \(Y_0F^j=(I_n-Y_0 X)^jY_0\).
Telescoping gives the stated reverse error.
The reduction of \(C_e\) modulo \(p\) is always \(I_n-Y_0X\bmod p\), so \(s\) in (4) can be kept fixed.

### Simultaneous short representatives for the bordered matrix

The determinant bound and \(A\equiv I_n\bmod p\) give full rank of \(A\) by [C469](Yin_C_A0469_v1.md#decision-reviewed-kernel-arithmetic).
Consequently projection of \(\ker V\) to its last coordinate is injective, and has dense image since \(\dim_G\ker V=1\).
The last assertion follows by polar decomposition since the target has dimension one.

Put \(q=p^e\), \(D_e=\sum_{j=0}^{e-1}(I_n-A)^j\).
The identity
\[
           (B D_e,-1)V=(B D_e A-B,\ B D_e C)\equiv(0,W_e)\pmod q
\]
shows that every element of the left span of \(W_e\) modulo \(q\) can be used as the last entry of a target row in (1), with all previous entries zero.
We use many such rows at the same time.

On the set \(U=T\operatorname{supp}W_e\) of \(m\) labels, take the additive subgroup generated by the \(gW_e\) for \(g\in T\) modulo \(q\).
Represent its elements after dividing by \(q\) by points of \([0,1)^m\), forming a finite set \(\mathcal C\).
The reductions modulo \(p\) span a space of dimension \(h\) and the union of the supports of a basis chosen among them contains \(T\operatorname{supp} W_1\).
This gives the first inequality of (5).
An invertible \(h\)-minor modulo \(p\) is invertible modulo \(q\), so \(|\mathcal C|\ge q^h\).

We adapt the [finite packing argument in C473](Yin_C_A0473_v1.md#a-bound-on-the-number-of-denominators) to different costs in independent directions.
Among the nonzero vectors \(x-y+z\) with \(x,y\in\mathcal C\), \(z\in\mathbb Z^m\) and Euclidean norm at most one, choose successively a shortest vector \(v_i\) outside the span of those already chosen.
This set is finite and contains the coordinate vectors.
Write \(0<\lambda_1\le\cdots\le\lambda_m\le1\) for their lengths and choose an orthonormal basis \(u_i\) by orthogonalizing in this order.
The translates by \(\mathcal C\) of the box
\[
              \left\{\sum_i x_i u_i:\ 0\le x_i<\lambda_i/\sqrt m\right\}
\]
are disjoint modulo \(\mathbb Z^m\), including injectivity on each box.
Otherwise a nonzero difference in this box would be \(x-y+z\) as above.
If \(j\) is its last nonzero coordinate in the basis \(u_i\), its norm is strictly below \(\sqrt{j/m}\lambda_j\le\lambda_j\).
This contradicts the choice of \(v_j\).
Adding the box volumes in the unit torus yields
\[
                   h\log q\le\tfrac m2\log m+\sum_{i=1}^m\log(1/\lambda_i).          \tag{10}
\]

For every \(i\) form a column \(D\) of the \(i\) group polynomials with coefficient vectors \(v_1,\ldots,v_i\).
The matrix \(Y=(0,qD)\) is integral and has the required modular factorization through \(V\).
The rank increase \(h'\) equals \(\operatorname{rk}_G D\) since projection from \(\ker V\) to the last coordinate has dense image.
The range of \(D^*\) contains the \(i\) independent vectors obtained by applying it to the identity basis vectors of the \(i\) input coordinates.
Their supports lie in \(U^{-1}\), so the compression of the range projection there has ordinary trace \(m h'\ge i\).

On \(E\) of (1) the operator \(Y/q\) is \(D\) after the last coordinate projection.
Its squared \(L^2\)-norm, meaning the trace of its adjoint times itself, is at most \(\sum_{j\le i}\lambda_j^2\le i\lambda_i^2\) by the projection bound.
Use scalar concavity on the positive squared singular values of total mass \(h'\).
By (1),
\[
 0\le\mathcal P_G(V)+\mathcal P_G((Y/q)|_E)
     \le\mathcal P_G(V)+\tfrac{h'}2\log(i\lambda_i^2/h')
     \le\mathcal P_G(V)+h'\log(\sqrt m\,\lambda_i).
\]
Since \(\mathcal P_G(V)\ge0\), this gives \(\log(1/\lambda_i)\le\tfrac12\log m+(m/i)\mathcal P_G(V)\).
Summing and applying (10) proves (5).
Take \(T\) a singleton and use \(H_m\le1+\log m\), treating \(m\ge e\) separately, for the asymptotic assertion.

### Compressing the logarithm

Use the coset coordinates above and regard \(A_P=A|_{P\ell^2(G)^k}\) as a finite rectangular matrix over \(H\), retaining every occupied output coordinate.
It is integral and has norm at most \(M_0\).
Write \(\nu_P=\dim_H\ker A_P\).
The kernel projection on this input is dominated by the compression of the kernel projection of \(A\).
Hence \(\nu_P\le w(k-r)\) by the diagonal trace calculation.

On the entire input space put
\[
 K_0=\max(u^2 I,A^*A),\qquad S=(P K_0^{-1}P)^{-1}
\]
by spectral calculus, with the last inverse taken on the range of \(P\).
Both \(K_0,S\) have spectrum in \([u^2,M_0^2]\).
The logarithmic compression inequality gives
\[
                        P(\log K_0)P\ge \log S .                                     \tag{11}
\]
This is the compression case of the operator Jensen inequality for \(-\log\), as in [Hansen and Pedersen, Theorem 2.1(ii)](../audits/literature/HP03/Yin_U001.md#hp03-u001).
We give the argument on the full Hilbert space, since that source inspection used the finite-dimensional case.
For a positive boundedly invertible \(D\) and \(\xi\) in the range of \(P\),
\[
 \left\langle \xi,(P D^{-1}P)^{-1}\xi\right\rangle
                =\inf_{P\eta=\xi}\langle\eta,D\eta\rangle .                          \tag{12}
\]
Indeed \(D^{-1}(P D^{-1}P)^{-1}\xi\) meets the constraint and its image under \(D\) is orthogonal to the kernel of \(P\).
Taking \(\eta=\xi\) and inverting gives \((PDP)^{-1}\le PD^{-1}P\).
Apply this to \(D=K_0^{-1}+sI\) and integrate after subtracting \((1+s)^{-1}P\).
The formula \(-\log t=\int_0^\infty((t+s)^{-1}-(1+s)^{-1})\,ds\) converges uniformly on compact positive intervals and gives (11).

If \(\xi\) also belongs to the kernel of \((I-P)A^*AP\), then \(A\xi\) is orthogonal to \(A(I-P)\ell^2(G)^k\).
By (12) and \(K_0\ge A^*A\),
\[
                          \langle \xi,S\xi\rangle\ge\|A_P\xi\|^2
\]
on this subspace of codimension \(\beta\) over \(H\).
For \(u^2\le x\le M_0^2\) it follows that
\[
 \operatorname{tr}_H\mathbf1_{(x,\infty)}(S)
           \ge\operatorname{tr}_H\mathbf1_{(x,\infty)}(A_P^*A_P)-\beta .
\]
Indeed intersect the latter spectral subspace with the indicated kernel, losing dimension at most \(\beta\) by polar decomposition.
Projection from this intersection to the former spectral subspace is injective by the strict quadratic form inequality there.
The bound on \(\beta\) in the statement follows by inserting \(Q+(I-Q)\) between \(A^*\) and \(A\), bounding the two ranks by those of the crossing factors and using equality of the ranks of an operator and its adjoint.

Integrate the tail inequality against \(dx/x\), adding \(kw\log u^2\).
Use \(D(H)\) on \(A_P\) to obtain
\[
 \begin{split}
 \operatorname{tr}_H\log S
    &\ge\operatorname{tr}_H\log\max(u^2 I,A_P^*A_P)-2\beta\log(M_0/u)\\
    &\ge 2\mathcal P_H(A_P)+2\nu_P\log u-2\beta\log(M_0/u) .
 \end{split}
\]
For \(0<u\le1\) the last expression is at least \(2w(k-r)\log u-2\beta\log(M_0/u)\).
On the other hand (11) and the diagonal trace formula give
\[
       \tfrac12\operatorname{tr}_H\log S
       \le \tfrac w2\operatorname{tr}_G\log K_0
       =w\left((k-r)\log u+\int_{(0,M_0]}\log\max(u,t)\,d\mu_A^+(t)\right).
\]
Cancel the kernel terms to obtain (6).
When \(1<u<M_0\), (6) is immediate from the mass \(r\).
If the infimum of \(\beta/w\) is zero, first take the infimum at fixed \(u\) and then use monotone convergence as \(u\) decreases to zero.

For (7), the [reduction to three terms per row and column](Yin_C_A0482_v1.md#reduction-to-three-terms-in-each-row-and-column) gives \(\|A\|\le3\), by the row and column sums of absolute coefficients.
The [elimination comparison](Yin_C_A0482_v1.md#positive-singular-values-under-elimination) gives \(b_A(u)\ge b_B(u)\) with the kernel omitted.
The left side of (6) for \(M_0=3\) is at least \(b_A(u)\log(3/u)\).
Take \(u=\exp(-cN)\) and use \(r\le k\).

For [C485](Yin_C_A0485_v1.md#integrality-and-spectral-bounds) the eigenvalue \(-1/q\) has multiplicity at least \(t-2t/N\) and \(\log q\ge N/2\).
These facts survive passage to an overgroup by the decomposition into right cosets.
Also \(L(B_N)=O(tN)\), and \(H(2t+3s)\ge2t+3s\), as in the [circuit calculation of C530](Yin_C_A0530_v1.md#twisting-a-sparse-system).
Thus the indicated unbounded ratio requires \(s=o(tN)\).
Taking \(c=1/2\) and the actual fraction \(1-2/N\) in (7) proves the stated necessary condition.
This calculation gives no construction of a divergent logarithm.

## Current assessment

[Selected decision](#decision-reviewed-coset-losses)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-14T09:14 |
| status | open |
| reason | The determinant identity, coset bounds, prime power and bordered estimates, and logarithmic compression await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equations (1)–(7), including the two norm choices and their hypotheses, the power dichotomy and the circuit consequence. |
| argument | [Argument](#argument) | Whole argument including (8)–(12), the effective support, ordered and sofic calculations, packing and the kernel subtraction. |
| dependency | [HS07, Proposition 2.24](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Bounded triangular logarithm with the inherited corner traces, including vanishing determinants in (1). |
| dependency | [JZ19, Theorem 1.3](../audits/literature/JZ19/Yin_U001.md#rank-and-approximation-definitions) | Complex ranks in the finite models of the sofic subgroup in the row norm and reverse error arguments. |
| dependency | [C517](Yin_C_A0517_v1.md#decision-reviewed-ordered-reduction) | Ordered series operations, regular ranks, constant row reduction over a discrete valuation ring, and integrality of leading coefficients. |
| dependency | [C551](Yin_C_A0551_v1.md#decision-reviewed-all-biorders) | Lower bound by the logarithm of the leading coefficient in (9) and the proof of (4). |
| dependency | [C469](Yin_C_A0469_v1.md#decision-reviewed-kernel-arithmetic) | Full regular rank of the pivot in the bordered test under the single group determinant bound. |
| dependency | [C482](Yin_C_A0482_v1.md#decision-reviewed-fixed-template) | Circuit convention, size, row and column bounds and transfer of positive singular values in (7). |
| dependency | [C485](Yin_C_A0485_v1.md#decision-reviewed-necessary-cancellations) | Common eigenspace and loss bounds in the simultaneous prime example. |
| dependency | [C530](Yin_C_A0530_v1.md#twisting-a-sparse-system) | Size implications of the cost ratio for the C485 family. |
| support | [C564](Yin_C_A0564_v1.md#decision-reviewed-modular-products) | Rank increase question and comparison with hypotheses on short product cycles. |
| support | [C582](Yin_C_A0582_v1.md#decision-reviewed-rank-closure-coefficients) | Bordered condition, geometric lift and orientation of the finite models. |
| support | [C39 v3](Yin_C_A0039_v3.md#independent-translates-and-amenable-cosets) | Independent translates of a fixed residue in the support counts. |
| support | [C473](Yin_C_A0473_v1.md#a-bound-on-the-number-of-denominators) | Finite packing of coefficient representatives adapted to the rank cost in (10). |
| support | [HP03, Theorem 2.1(ii)](../audits/literature/HP03/Yin_U001.md#hp03-u001) | Operator Jensen attribution for (11), with the compression calculation given here on the full space. |

### Decision reviewed-coset-losses

| Field | Value |
| --- | --- |
| date | 2026-12-14T09:39 |
| status | proved |
| reason | The support decomposition gives the three triangular blocks with the restricted traces. The row estimates, lattice packing and resolvent comparison yield the claimed expansion and spectral costs, including the subtraction of the kernel. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equations (1)–(7), including the two norm choices and their hypotheses, the power dichotomy and the circuit consequence. |
| argument | [Argument](#argument) | Whole argument including (8)–(12), the effective support, ordered and sofic calculations, packing and the kernel subtraction. |
| dependency | [HS07, Proposition 2.24](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Bounded triangular logarithm with the inherited corner traces, including vanishing determinants in (1). |
| dependency | [JZ19, Theorem 1.3](../audits/literature/JZ19/Yin_U001.md#rank-and-approximation-definitions) | Complex ranks in the finite models of the sofic subgroup in the row norm and reverse error arguments. |
| dependency | [C517](Yin_C_A0517_v1.md#decision-reviewed-ordered-reduction) | Ordered series operations, regular ranks, constant row reduction over a discrete valuation ring, and integrality of leading coefficients. |
| dependency | [C551](Yin_C_A0551_v1.md#decision-reviewed-all-biorders) | Lower bound by the logarithm of the leading coefficient in (9) and the proof of (4). |
| dependency | [C469](Yin_C_A0469_v1.md#decision-reviewed-kernel-arithmetic) | Full regular rank of the pivot in the bordered test under the single group determinant bound. |
| dependency | [C482](Yin_C_A0482_v1.md#decision-reviewed-fixed-template) | Circuit convention, size, row and column bounds and transfer of positive singular values in (7). |
| dependency | [C485](Yin_C_A0485_v1.md#decision-reviewed-necessary-cancellations) | Common eigenspace and loss bounds in the simultaneous prime example. |
| dependency | [C530](Yin_C_A0530_v1.md#twisting-a-sparse-system) | Size implications of the cost ratio for the C485 family. |
| support | [C564](Yin_C_A0564_v1.md#decision-reviewed-modular-products) | Rank increase question and comparison with hypotheses on short product cycles. |
| support | [C582](Yin_C_A0582_v1.md#decision-reviewed-rank-closure-coefficients) | Bordered condition, geometric lift and orientation of the finite models. |
| support | [C39 v3](Yin_C_A0039_v3.md#independent-translates-and-amenable-cosets) | Independent translates of a fixed residue in the support counts. |
| support | [C473](Yin_C_A0473_v1.md#a-bound-on-the-number-of-denominators) | Finite packing of coefficient representatives adapted to the rank cost in (10). |
| support | [HP03, Theorem 2.1(ii)](../audits/literature/HP03/Yin_U001.md#hp03-u001) | Operator Jensen attribution for (11), with the compression calculation given here on the full space. |
| support | [Mec19](../literature/pdf/Mec19.pdf#page=58) | Hadamard’s inequality preceding Theorem 6.14, for the row bound. |
| support | [VauND](../literature/pdf/VauND.pdf#page=4) | Blichfeldt’s principle, Theorem 3.8, for the volume comparison in (10), as checked in R530. |
| review | [Independent finding R530](../audits/reviews/Yin_R_A0530_v1.md#finding) | All of (1)–(7), the determinant identity, singular case, two norm choices, both branches of the power test, the lattice argument and the circuit consequence. |

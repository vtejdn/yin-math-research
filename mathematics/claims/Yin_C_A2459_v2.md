---
author: Yin
---

# Transfer matrices over groups and logarithms at the minimum cuts

On 29 December 2026 UTC I continued [S49](../strategies/Yin_S_A0049.md#route) for Yin on the torsion-free part of [A0006](../tasks/Yin_T_A0006_v2.md#contract).
In a linear network, each relay replaces its list of inputs by a list of linear combinations.
I use one independent lamp for each coefficient in these combinations.
Feedback is allowed.
A single choice over a torsion-free extension of a torsion-free group implements the maximum possible rank, and comes within a bounded additive error of the best regularized logarithms in arbitrary finite tracial extensions.
One can even use actual contractions given by rational expressions in the group elements.

For the finite-dimensional rank precedent with commuting indeterminates see [Park and Sahai, Theorems 1 and 2, p. 4](../audits/literature/PS13b/readme.md#yin).
They also pass to a linear problem.
Here the cuts recover determinant class as well as regular rank.
The comparison with other choices charges a logarithm for the feedback denominator.
This charge vanishes in an acyclic network.

## Statement

### Networks and two choices of relays

Use the group von Neumann algebra of any discrete group \(G\) and its affiliated algebra, with the regular trace summed on matrix diagonals as \(\mathrm t\).
Allow arbitrary bounded coefficient matrices of the following sizes.
\[
 \begin{array}{c|c|c|c|c}
               &A&B&C&D\\ \hline
 \text{size}&a\times b&a\times M&N\times b&N\times M
 \end{array}
 \qquad
 M=\sum_{i=1}^k m_i,\qquad N=\sum_{i=1}^k n_i,\qquad m_i,n_i\ge1 .
\]
Internal outputs \(y_i\) have sizes \(m_i\), and the inputs to the relays have sizes \(n_i\).
Take \(X=\operatorname{diag}(X_1,\ldots,X_k)\), with \(X_i\) of size \(m_i\times n_i\).
For external input \(x\), solve \(y=X(Cx+Dy)\) and return \(Ax+By\).
Thus the denominator and the transfer matrix are
\[
             P_X=I_M-XD,\qquad T_X=A+B P_X^{-1}XC .                     \tag{1}
\]
Inversion here is in the affiliated algebra.
When \(D\) is strictly block lower triangular in a common ordering of the relays, any choice works, and \(P_X^{-1}\) is a finite sum of powers of \(XD\).

Choose positive integers \(d_i\).
In the regular restricted wreath product with \(\mathbb Z^{\sum m_i n_i}\) as lamp group over \(G\), take the generators at the identity once each as the entries of the matrices \(Z_i\) of sizes \(m_i\times n_i\).
Adjoin a single independent central infinite cyclic generator \(z\) for the second choice.
Set
\[
 \begin{split}
          H_i &=Z_i/d_i,\\
          V_i &=(I_{m_i}-zH_iH_i^*)^{-1}(1-z)H_i .
 \end{split}                                                           \tag{2}
\]
Write \(H,V\) for the block diagonal choices.
The \(V_i\) are contractions.
Both \(P_H,P_V\) are invertible in the affiliated algebra with nonnegative logarithmic determinants.
These group extensions preserve torsion-freeness by their kernels.
All the relay formulas are independent of \(A,B,C,D\).

Use \(r(Y)\) for regular rank, \(f_Y(t)=\log\mu_Y(t)\) on \(0<t<r(Y)\) for the logarithm of the decreasing singular function, and
\[
 L_\pm(Y)=\int_0^{r(Y)}(f_Y)_\pm,\qquad
 J_u(Y)=\int_0^{r(Y)}\min\{u,(f_Y)_-\},\qquad 0\le u\le\infty .
\]
Both parts are nonnegative.
We omit zero and use \(\mathcal P(Y)=L_+(Y)-L_-(Y)\) when defined.
The transfers for the two choices in (2) have finite \(L_+\).

### Cuts and finiteness

For \(S\subseteq\{1,\ldots,k\}\), use the block columns indexed by its complement and the block rows indexed by \(S\).
Set
\[
 K_S=\begin{pmatrix} A&B_{S^c}\\ C_S&D_{S,S^c}\end{pmatrix},
 \qquad r=\min_S r(K_S),\qquad
 W_S(u)=\int_0^r\min\{u,(f_{K_S})_-\}.
\]
Then for \(Y=H,V\),
\[
 \boxed{
 \begin{split}
           r(T_Y)&=r,\\
       \max_S W_S(u)-c &\le J_u(T_Y)\le (M+1)\max_S W_S(u)+c .
 \end{split}}                                                          \tag{3}
\]
The finite constant \(c\) can be chosen uniformly for bounded sizes, \(d_i\) and norms of \(A,B,C,D\).
The rank \(r\) is maximal even among bounded relay matrices in arbitrary finite tracial von Neumann algebra extensions of the coefficient algebra for which (1) is defined.
Throughout, extensions preserve the given faithful normal tracial state and have faithful normal tracial states.

In particular the transfer has finite logarithmic determinant exactly when all cuts of rank \(r\) do.
For families the precise tests for uniform finiteness under the indicated bounds are the \(W_S(\infty)\), which discard only the bottom \(r(K_S)-r\) units of positive rank.
With integral coefficients the cuts remain integral over \(G\).
Also for \(d_i=1\) the matrix
\[
             F_H=\begin{pmatrix} A&B\\ -HC&P_H\end{pmatrix}             \tag{4}
\]
is integral over the wreath product.
Its rank is \(M+r\) and its \(J_u\) differs from that of \(T_H\) by a uniformly bounded amount under the same bounds.
Thus the minimum cut tests apply directly to these integral matrices, including in the template question.
A rectangular matrix can be padded by zero rows or columns.

### Comparison with arbitrary relays

For bounded \(X\) in any such extension suppose \(P_X\) is invertible in the affiliated algebra and \(\mathcal P(P_X)>-\infty\).
Call this choice admissible.
Then \(L_+(T_X)<\infty\).
At scale \(u\in\mathbb R\) compare
\[
 \Phi_u(T)=\tfrac12\mathrm t\log(I+e^{2u}T^*T),\qquad
             \Lambda_u(X)=\mathcal P(P_X)+\Phi_u(T_X).
\]
Put
\[
 \alpha=\tfrac12\sum_i\left(49m_i+
                     m_i\log(1+d_i^2/m_i)\right),\qquad
 \beta=2L_+(H)\le\sum_i m_i n_i/d_i^2 .
\]
For every admissible \(X\) with \(\sum_\delta\tau(X_{\gamma\delta}X_{\gamma\delta}^*)\le1\) on each individual row \(\gamma\), using the tracial state \(\tau\),
\[
 \boxed{
 \begin{split}
           \Lambda_u(X)&\le\Lambda_u(H)+\alpha,\\
           \Lambda_u(H)&\le\Lambda_u(V)+\beta .
 \end{split}}                                                          \tag{5}
\]
In particular these inequalities compare both choices with the supremum over admissible contractions, and \(V\) itself is such a contraction.
For \(d_i=\lceil\sqrt{n_i}\rceil\) we have \(\alpha\le49M/2+2N,\ \beta\le M\).
For \(d_i=1\), the first comparison costs at most \(25M\), regardless of the input widths of the relays.

The two inequalities also hold for
\[
        \Lambda^{[s]}(X)=\mathcal P(P_X)+\int_0^s f_{T_X}(t)\,dt,
               \qquad s\ge0 ,                                         \tag{6}
\]
with \(2M\log2\) added to each allowance.
Use zero for the empty integral and \(-\infty\) for the integral beyond the positive rank.
An integral up to the exact rank can also be \(-\infty\).
In an acyclic network the denominator logarithms in (5) and (6) vanish.
Taking \(d_i=\lceil\sqrt{n_i}\rceil\), the choice \(V\) thus attains the best value of (6) over admissible contractions up to additive error linear in the sum of the relay dimensions, simultaneously for every \(s\) and every coefficient system with those sizes.
No assumption of bounded invertibility at the spectral origin is used.

## Argument

### Logarithms and the denominator

Use [affiliated operations and coset inclusions](Yin_C_A0764_v1.md#linear-relations-with-cyclic-functions), [singular count inequalities](Yin_C_A2423_v1.md#singular-counts) and [the logarithmic ring and multiplicativity of Haagerup and Schultz](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms).
In particular \(L_+(P_X^{-1})=L_-(P_X)\) for admissible \(X\) and [C2452 (7)–(8)](Yin_C_A2452_v1.md#changing-a-logarithm-by-composition) give finite \(L_+(T_X)\).
The support and logarithm arguments just cited work unchanged in any finite tracial algebra, since they use only polar identification, spectral counts and multiplicativity in corners.
The estimates with group coefficients can be made on a countable subgroup generated by their Fourier supports, retaining the regular distributions of its wreath product and the central generator by coset decomposition.
An extension for the original group still contains the smaller coefficient algebra.

We use the following circle mean comparison.
For a bounded matrix polynomial \(R(w)\) over a finite tracial algebra and \(J>0\) boundedly invertible, the trace of \(\log(J+R(w)^*R(w))\) is subharmonic.
After factoring out \(J\), this follows from [the calculation in C468](Yin_C_A0468_v1.md#a-local-logarithmic-comparison) for \(R(w)J^{-1/2}\).
Indeed writing \(S=I+YY^*\) for this last matrix \(Y\), the mixed derivative is
\(\mathrm t(S^{-1}Y'(I+Y^*Y)^{-1}Y'^*)\ge0\).
For a square polynomial with \(R(0)=I\), take \(J=\epsilon I\) and let \(\epsilon\downarrow0\).
By monotone convergence from a common upper bound the full trace logarithm of \(|R|\) averaged on the circle is nonnegative, with a kernel counted as logarithm \(-\infty\).
In particular it gives an affiliated inverse with finite positive logarithm in the product with the circle.

Multiplying every lamp entry by a common phase preserves the joint law with the old coefficients.
Indeed the character summing all lamp exponents vanishes on \(G\) in additive notation, and the corresponding unitary character twist preserves the regular trace.
This action also multiplies every \(V_i\) by that phase.
The inverses in (2) exist by the circle comparison, and by polar decomposition the singular values for \(V_i\) at a circle point are obtained from those of \(H_i\) by
\[
        s\longmapsto s|1-z|/|1-zs^2|.
\]
For \(z\ne1\) the denominator is nonzero and the difference of the squared denominator and numerator is \((1-s^2)^2\).
This gives the contraction assertion.
Apply the circle comparison to \(I-wYD\) for \(Y=H,V\).
By the character invariance each of these denominators has finite nonnegative logarithm at \(w=1\), where \(w\) is the auxiliary phase.
Also
\[
 E=I_M-zHH^*,\qquad
                 \mathcal P(E)=2 L_+(H)=\beta                            \tag{7}
\]
by the scalar mean of \(\log|1-zs^2|\) and spectral integration.
The uniform upper bound for the integrand allows integration even at the singularity.
The bound on \(\beta\) uses \(2\log^+s\le s^2\) and the entries in (2).
For an acyclic network \(P_X\) is unit triangular, so \(\mathcal P(P_X)=0\) by the shear argument in [C675](Yin_C_A0675_v1.md#maps-between-subspaces).

### Removing a system of internal equations

Write \(R=[A\ B]\).
Use bounded matrices \(J_0,Q\) of sizes \(M\times b,M\times M\) with \(Q\) invertible in the affiliated algebra and \(\mathcal P(Q)>-\infty\).
Let \(W=[-J_0\ Q]\).
For fixed \(\epsilon>0\) put \(J=\operatorname{diag}(I_b,\epsilon I_M)+e^{2u}R^*R\).
Then
\[
 \lim_{\epsilon\downarrow0}\lim_{h\to\infty}
    \left(\tfrac12\mathrm t\log(J+hW^*W)-\tfrac M2\log h\right)
       =\mathcal P(Q)+\Phi_u(A+BQ^{-1}J_0).                              \tag{8}
\]
To see this take
\[
            K=\begin{pmatrix} I_b&0\\-J_0&Q\end{pmatrix},\qquad
            L_h=\operatorname{diag}(I_b,h^{-1/2}I_M).
\]
Congruence by \(K^{-1} L_h\) gives
\[
              S_h=L_h(K^{-1})^*J K^{-1}L_h+\operatorname{diag}(0,I_M).
\]
The left side inside the limits in (8) equals \(\mathcal P(Q)+\tfrac12\mathrm t\log S_h\) by multiplicativity and triangular elimination.
All factors have finite positive logarithm.
For \(h\ge1\) these \(S_h\) have a common positive lower bound at fixed \(\epsilon\), since \((K^{-1})^*JK^{-1}\ge\min(1,\epsilon)\|K\|^{-2}I\).
Their decreasing singular functions are bounded above by those of \((K^{-1})^*JK^{-1}\) plus one by contraction and the singular count inequality.
This gives an integrable bound for the positive logarithms.
As \(h\to\infty\) the matrices converge in measure by continuity of multiplication.
Thus the singular functions converge at continuity points, and the trace logarithms converge by domination.
The limit is block diagonal with second block \(I_M\) and first block
\[
            I_b+\epsilon (Q^{-1}J_0)^* Q^{-1}J_0
                       +e^{2u}(A+B Q^{-1}J_0)^*(A+B Q^{-1}J_0).
\]
The same argument as \(\epsilon\downarrow0\), using the bound at \(\epsilon=1\), proves (8).

For \(J_0=XC,\ Q=P_X\) the right side is \(\Lambda_u(X)\).
Alternatively multiply both these internal blocks on the left by the same bounded matrix with affiliated inverse and finite logarithm.
This adds just its logarithmic determinant on the right of (8).

### Comparing a fixed relay with the lamps

Write \(L=[C\ D]\), with block rows \(L_i\), and \(Y_0=[0\ I_M]\) with individual rows \(Y_\gamma\).
In (8) the rows of the internal equations are those of \(Y_0-XL\).
For a row \(\gamma\) in block \(i\), choose \(0<s_\gamma\le1\) and set
\[
 S_i=\operatorname{diag}(s_\gamma:\gamma\text{ in }i),\qquad
       a_i=d_i^{-2}\operatorname{Tr} S_i,\qquad
 W_s=\sqrt h
    \begin{bmatrix}
        \operatorname{diag}(S_i^{1/2})Y_0\\
        \operatorname{diag}(\sqrt{a_i}I_{n_i})L
    \end{bmatrix}.
\]
Define
\[
       F=\inf_s\{\mathrm t\log(J+W_s^* W_s)-\sum_\gamma\log s_\gamma\}.
\]
By [C2449 (1)](Yin_C_A2449_v1.md#rows-and-a-variational-bound) and [the absolute row bound in C2452](Yin_C_A2452_v1.md#one-row),
\[
 F-49M\le \mathrm t\log\big(J+h(Y_0-HL)^*(Y_0-HL)\big)\le F .              \tag{9}
\]
Indeed each random row uses the stack of \(Y_\gamma\) and \(-L_i/d_i\), with multiplier \(\sqrt h\), combined by a leading one and independent phases.
The independent phases are taken at every group site in the regular wreath product.

For an arbitrary \(X\) as in (5), first multiply the individual internal rows by \(\sqrt{s_\gamma}\).
The weight removal from this scaled system to the original increases the trace logarithm by at most \(-\sum_\gamma \log s_\gamma\).
For one row the derivative in its log weight is the trace of the contribution of the scaled row after normalization by the inverse square root of the total Gram matrix including \(J\).
This is a contraction of rank at most one.
The derivative follows by cyclic differentiation at the positive lower bound given by \(J\).

The scaled internal matrix including \(\sqrt h\) equals \(U W_s\) with
\[
                U=[I_M\ \ -\operatorname{diag}(S_i^{1/2}X_i/\sqrt{a_i})].
\]
The increase in the trace logarithm from \(W_s\) to \(U W_s\) is at most \(\mathrm t\log(UU^*)\).
Indeed factor out \((J+W_s^*W_s)^{1/2}\) on both sides.
The remaining matrix is bounded above by
\(I+Z^*(U^*U-I)_+ Z\), where \(Z=W_s(J+W_s^*W_s)^{-1/2}\) is a contraction.
Its trace logarithm is at most \(\mathrm t\log(I+(U^*U-I)_+)\) by singular value comparison.
This last trace is \(\mathrm t\log(UU^*)\) since \(UU^*\ge I_M\).
For each block \(\mathrm t(S_i^{1/2}X_i X_i^* S_i^{1/2})\le\operatorname{Tr} S_i\) by the row constraint.
Scalar Jensen on its spectral measure gives
\[
             \mathrm t\log(UU^*)\le\sum_i m_i\log(1+d_i^2/m_i).
\]
All terms involving just coefficients have the original trace.
Taking the infimum over \(s\), applying (9) and then (8) proves the first inequality in (5).

For the second use the circle mean on the internal matrix
\[
                 (I_M-zHH^*)Y_0-(1-z)HL .
\]
At zero it gives the original relay \(H\).
On the product with the circle it equals \(E(Y_0-VL)\).
Use the subharmonic comparison with the same \(J\) and \(\sqrt h\) and pass to (8) for each side.
The extra logarithm on the circle side is \(\mathcal P(E)=\beta\) by (7).
This proves (5), with all comparisons at finite \(h,\epsilon\) made before either limit.

### Prefix integrals and ranks

Replace \(\Phi_u(T)\) by \(\Psi_u(T)=\int_0^{r(T)}(u+f_T)_+\).
The difference is the trace integral of a scalar function on the nonnegative axis, vanishing at zero and tending to zero at infinity.
It increases to \((\log 2)/2\) at \(e^{-u}\) and decreases thereafter.
Changing \(T\) by rank at most \(M\) changes that integral by at most \(M\log2\), by integration against the upper singular counts whose differences are at most \(M\).
Each transfer differs from \(A\) by rank at most \(M\), so use \(A\) as common reference.
For \(s\ge0\),
\[
             \inf_{u\in\mathbb R}(\Psi_u(T)-su)=\int_0^s f_T .
\]
For \(0<s<r(T)\) put the threshold at the \(s\)-th singular value, with ties immaterial.
This realizes the lower bound obtained by integrating just on the first \(s\) units and removing the positive part there.
At zero take \(u\to-\infty\), and at or beyond the full rank take \(u\to\infty\), using finite \(L_+(T)\) and monotone convergence of the truncated negative part.
Taking the infima in the comparisons proves the assertion for (6).
In particular \(H,V\) have transfers of equal rank, using (5) with \(X=V\) and testing strictly below each rank in (6).

To compute the rank, apply [C2449 (2)](Yin_C_A2449_v1.md#ranks-and-all-truncated-negative-logarithms) to (4).
The fixed rows are \(R=[A\ B]\).
The stack \(R_I\) for a subset \(I\) of the \(M\) individual relay rows adds for each selected row \(\gamma\) of block \(i\) the rows \(Y_\gamma,-L_i/d_i\).
Thus
\[
                 r(F_H)=\min_I\{r(R_I)+M-|I|\}.                          \tag{10}
\]
Enlarge \(I\) to \(I'\) consisting of all rows in the blocks \(S\) that it meets.
Each added row contributes at most one to the rank because the \(L_i\) rows are already present.
So it suffices to minimize over these full choices.
At a full choice, the selected \(y_i\) coordinates are read directly and can be eliminated, with the result
\[
                        r(R_{I'})=|I'|+r(K_S).
\]
Since \(P_H\) is invertible, elimination gives \(r(F_H)=M+r(T_H)\), proving the rank in (3).
For any bounded relay choice \(X\), keep the external rows and only the rows of the internal equations indexed by \(I'\) in the matrix \(F_X\) of the form (4).
They factor through \(R_{I'}\).
The remaining \(M-|I'|\) rows add at most that much rank, so \(r(F_X)\le M+r(K_S)\).
This proves maximality whenever \(P_X\) is invertible, without needing a logarithm assumption for that assertion.

### Passing the logarithmic tests through the cuts

In this part constants denoted by \(O(1)\) are uniform under the bounds in (3), independently of \(u\ge0\).
For a matrix \(Y\) put \(d_Y(v)=\mathrm t\mathbf1_{(v,\infty)}(|Y|)\).
In (2) of C2449 the term for \(R_I\) is
\[
        D_I(u)=\int_0^u [r+|I|-d_{R_I}(e^{-v})]_+\,dv .                 \tag{11}
\]
This follows by subtracting the excess \(r(R_I)-|I|-r\) from its positive singular count below or at the indicated threshold.
For a full choice \(I'\) we have
\[
                         D_{I'}(u)=W_S(u)+O(1).                          \tag{12}
\]
Indeed (11) integrates the truncated negative logarithms on the first \(r+|I'|\) units.
After unitary changes of output coordinates, repeated identical stacks can be reduced to a single copy scaled by the square root of the repetition count, with other outputs zero.
Remove the resulting nonzero factors and eliminate the columns read by the coordinate rows \(Y_\gamma\) from the remaining rows.
This gives \(I_{|I'|}\oplus K_S\), up to signs, permutations and zero rows.
All these operations and their inverses on the padded matrices have uniformly bounded norm, so they change each positive log singular value by \(O(1)\).
For the direct sum each unit at one contributes zero loss and the strictly subunit singular values filling the selected prefix are precisely those needed for \(W_S\), with no such values needed if at least \(r\) units of the cut already lie at or above one.

For a partial choice \(I\) meeting the same blocks there is a uniform \(c_0\ge1\) such that
\[
            d_{R_{I'}}(v)\le d_{R_I}(v/c_0)+|I'|-|I|,\qquad v>0 .
\]
Repeat copies already present by a bounded output map of norm at most \(c_0\), then add the new coordinate rows, a perturbation of rank at most \(|I'|-|I|\).
Put \(a_0=\log c_0\).
For \(v\ge a_0\), applying the count inequality at \(c_0 e^{-v}\) gives
\[
 [r+|I|-d_{R_I}(e^{-v})]_+
   \le [r+|I'|-d_{R_{I'}}(e^{-(v-a_0)})]_+ .
\]
On \(0\le v<a_0\) the left side is at most \(r+|I|\).
Thus
\[
 D_I(u)\le (r+|I|)\min(u,a_0)+D_{I'}((u-a_0)_+)
                  \le D_{I'}(u)+O(1) .
\]
C2449 gives
\[
        \max_S W_S(u)-O(1)\le J_u(F_H)
                  \le(M+1)\max_S W_S(u)+O(1) ,
\]
since the norms of the combined rows and the positive logarithms are uniformly bounded, and chains have length at most \(M+1\).

It remains to compare the outputs.
Since \(P_H\) is uniformly bounded and \(\mathcal P(P_H)\ge0\), its inverse has uniformly bounded \(L_+\).
The row and column shears reducing \(F_H\) to \(T_H\oplus P_H\) have off-diagonal entries \(-BP_H^{-1}\) and \(P_H^{-1}HC\), respectively.
The shears and their inverses have uniformly bounded \(L_+\) by (7)–(8) of C2452 and the singular count inequality for addition of the identity.
An invertible left multiplier with bounded \(L_+\) for it and its inverse changes \(J_u\) by at most the sum of those bounds.
In fact restrict it to the final space of the matrix being multiplied and take its image closure as target.
The inverse restriction is a compression of the original inverse, and the forward restriction is a compression of the original map.
Use [C2452 (6)](Yin_C_A2452_v1.md#changing-a-logarithm-by-composition) on the support isomorphisms and the Lipschitz bound of one for the truncated negative part.
The right version follows by adjoints.
This proves \(J_u(T_H)=J_u(F_H)+O(1)\), since \(J_u(P_H)=O(1)\).

Both \(P_H,P_V\) have bounded nonnegative logarithms under the current size and norm bounds.
Their inverses therefore have bounded \(L_+\), giving bounded \(L_+\) for both transfers as well.
At \(u\ge0\) each transfer satisfies
\[
           0\le \Phi_u(T)-\big(ru+L_+(T)-J_u(T)\big)
                        \le (r/2)\log 2 .
\]
Apply (5) with \(X=V\) to get \(J_u(T_V)=J_u(T_H)+O(1)\) for finite \(u\).
All inequalities extend to \(u=\infty\) by monotone convergence, read as inequalities with the constants added on the appropriate sides.
Finally \(W_S(\infty)\) is finite automatically for a single cut of rank greater than \(r\), since a prefix strictly short of its positive rank is bounded away from zero.
This proves all the tests in (3).

### Revision

This version keeps the [original statement](Yin_C_A2459_v1.md#statement).
After (12) the count comparison for a partial selection moves the logarithmic parameter down by \(\log c_0\).
The estimate now pays separately for the initial interval of that length.

## Current assessment

[Selected decision](#decision-reviewed-network-cuts)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T21:19 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Universal relays, comparison with other choices, exact transfer rank and the cut tests for logarithmic integrability. |
| argument | [Argument](#argument) | Regularized elimination, comparison of weighted internal equations, one central phase, partial and complete selections of relay rows. |
| dependency | [C2449](Yin_C_A2449_v1.md#decision-reviewed-random-rows) | The two random row estimates, the rank formula and the regular wreath realization. |
| dependency | [C2452](Yin_C_A2452_v1.md#decision-reviewed-scalar-pivots) | Absolute constant for a phase row and logarithmic estimates for multiplication on supports. |
| dependency | [C468](Yin_C_A0468_v1.md#a-local-logarithmic-comparison) | Subharmonicity calculation for bounded matrix polynomials. |
| dependency | [C2423](Yin_C_A2423_v1.md#singular-counts) | Singular counts and passage to limits in measure. |
| dependency | [C764](Yin_C_A0764_v1.md#linear-relations-with-cyclic-functions) | Affiliated operations and coset inclusions. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Propositions 2.5 and 2.6 for positive logarithms and multiplicativity. |
| dependency | [C675](Yin_C_A0675_v1.md#maps-between-subspaces) | Triangular elimination in finite corners, using the explicit logarithm bounds here. |
| support | [PS13b](../audits/literature/PS13b/readme.md#yin) | Comparison with Theorems 1 and 2 for finite networks over a commutative field. |
| support | [Prior statement](Yin_C_A2459_v1.md#statement) | Same statement with a corrected partial selection estimate after (12). |

### Decision reviewed-network-cuts

| Field | Value |
| --- | --- |
| date | 2026-12-29T21:22 |
| status | proved |
| reason | The partial selection estimate now separates the initial interval and moves the remaining logarithmic parameter down by the cost of duplication. R2431 checks this bound, the resulting upper estimate and all other conclusions for the two relay choices. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Universal relays, comparison with other choices, exact transfer rank and the cut tests for logarithmic integrability. |
| argument | [Argument](#argument) | Regularized elimination, comparison of weighted internal equations, one central phase, partial and complete selections of relay rows. |
| dependency | [C2449](Yin_C_A2449_v1.md#decision-reviewed-random-rows) | The two random row estimates, the rank formula and the regular wreath realization. |
| dependency | [C2452](Yin_C_A2452_v1.md#decision-reviewed-scalar-pivots) | Absolute constant for a phase row and logarithmic estimates for multiplication on supports. |
| dependency | [C468](Yin_C_A0468_v1.md#a-local-logarithmic-comparison) | Subharmonicity calculation for bounded matrix polynomials. |
| dependency | [C2423](Yin_C_A2423_v1.md#singular-counts) | Singular counts and passage to limits in measure. |
| dependency | [C764](Yin_C_A0764_v1.md#linear-relations-with-cyclic-functions) | Affiliated operations and coset inclusions. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Propositions 2.5 and 2.6 for positive logarithms and multiplicativity. |
| dependency | [C675](Yin_C_A0675_v1.md#maps-between-subspaces) | Triangular elimination in finite corners, using the explicit logarithm bounds here. |
| support | [PS13b](../audits/literature/PS13b/readme.md#yin) | Comparison with Theorems 1 and 2 for finite networks over a commutative field. |
| support | [Prior statement](Yin_C_A2459_v1.md#statement) | Same statement with a corrected partial selection estimate after (12). |
| review | [R2431](../audits/reviews/Yin_R_A2431_v1.md#finding) | Independent review of the whole revised proof, including both limit steps, the corrected partial selection estimate, its uses in (3) and the input interfaces. |

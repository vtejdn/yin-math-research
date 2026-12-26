---
author: Yin
---
# Finite displacements and the complete tensors of a Schur complement

On 26 December 2026 UTC a delegated researcher for Yin investigated the [finite displacement question of C1921](Yin_C_A1921_v1.md#limit-of-the-test) for [A0001](../tasks/Yin_T_A0001_v1.md#contract) along [S72](../strategies/Yin_S_A0072.md#next-discriminating-step-and-decision-conditions).
I checked the finite matrix and scalar tensor calculations, and added uniformity for bounded cardinality and a choice of witnesses recovering the vector from the identity row alone.
For every finite displacement set, including incompatible labels around cycles, the desired estimate is equivalent to a lower bound for a finite group-ring matrix after removing the exact row relations.
The new matrix has no nonzero finitely supported kernel vector, but the lower bound remains open.
There is also a limitation on passing from such bounds to the full tensors of [C157 v2](Yin_C_A0157_v2.md#statement).
For the Schur complement of the given smallest matrix, finitely many rows of the actual tensors recover all coordinates of a nonzero vector in the kernel of the original matrix.
Consequently their joint truncation error bounds the best possible constant from above after a fixed finite enlargement of the displacement set.
This holds even on discarding the labels in an arbitrary cyclic subgroup.

## Statement

Under the size minimality and \(n\ge2\) assumption below, formula (2) characterizes positivity of the displacement constant \(\gamma(E)\).
For fixed \(B\) and any bound on \(|E|\), all the strictly positive values of \(\gamma(E)\) are bounded away from zero.
Vanishing is determined by finitely many tests on the labels at that cardinality.
For every chosen Schur complement as below, (4) gives the individual ranks for the direct expression using the labels of \(B\).
Formulas (5) and (9) give the lower bounds outside a cyclic subgroup and the obstruction for the complete tensors, respectively.
In the last section we choose row translations and bounded multipliers to obtain (9) with **no enlargement** of \(E\), for the same \(P\) and the same function \(\gamma\).
In particular, even if \(\gamma(E)\) is positive for every fixed \(E\), the joint truncation errors for these witnesses cannot be negligible relative to \(\gamma(E)\).
The estimates are on those witnesses and do not give a lower bound for every representation by finite-rank operators.

## Argument

### A finite matrix for the right compression

Let \(G\) be countable and torsion-free, \(\mathcal H=\ell^2(G)\), \(M=\mathcal N(G)\) with group trace \(\tau\), and \(\mathrm t=\operatorname{Tr}_n\otimes\tau\).
Let \(B=\sum_{s\in S_0}B_s\lambda_s\) have noninteger rank and the least sum of its sizes among such matrices over \(\mathbb CG\).
Here \(S_0\) is the support and \(\lambda_s\) acts by left translation.
By [C892](Yin_C_A0892_v1.md#minimality-and-supported-compressions) the matrix is square of size \(n\), and its full kernel projection \(P\) has trace \(0<a<1\).
Assume \(n\ge2\) and put \(Q=I-P\).
For a nonempty finite \(E\subset G\), let
\[
 \gamma(E)=\inf_{ZP\ne0}\frac{\|QZP\|_{\rm HS}}{\|ZP\|_{\rm HS}},
 \qquad
 Z(x,y)=0\ \text{if }xy^{-1}\notin E ,
\]
where \(Z\) ranges over Hilbert–Schmidt operators on \(\mathcal H^n\).
The empty set allows only the zero operator.

Give the finite-dimensional space
\[
 \mathcal R_E=\{rP:r\in M_{1,n}(\mathbb CG),\ \operatorname{supp}r\subset E\}
\]
the norm \(\|u\|_2^2=\tau(uu^*)\).
Let \(\alpha_E>0\) be the smallest positive singular value of the map \(r\mapsto rP\) with the coefficient Euclidean norm on the indicated domain.
The map is nonzero since \(P\ne0\) and a single group letter acts invertibly.
A field \(w\in\ell^2(G;\mathcal R_E^n)\) parametrizes \(ZP\) isometrically by
\[
                    ((ZP)\zeta)_i(x)=(w_i(x)\zeta)(x).
\]
Indeed the row on the right has squared norm \(\tau(w_i(x)w_i(x)^*)\) by right translation invariance.
Every allowed \(Z\) gives these rows by taking \(r_{x,i}\) with coefficient at \(t\in E\) equal to row \(i\) of \(Z(x,t^{-1}x)\).
Conversely, using the least norm lift of each \(w_i(x)\) gives a representative satisfying \(\|Z\|_{\rm HS}\le\alpha_E^{-1}\|ZP\|_{\rm HS}\).

Define
\[
   (A_E w)_i(x)=\sum_{s\in S_0,j}(B_s)_{ij}\lambda_s w_j(s^{-1}x)
       \quad\text{in }\mathcal R_{S_0E}.                              \tag{1}
\]
Here \(\lambda_s\) multiplies the row on the left.
In orthonormal bases the maps \(\mathcal R_E\rightarrow\mathcal R_{S_0E}\) induced by \(\lambda_s\) are constant matrices, so (1) is a finite matrix over \(\mathbb CG\).
Evaluation at \(x\) gives precisely the rows of \(BZP\).
In particular \(\|A_Ew\|_2=\|BZP\|_{\rm HS}\).

Write \(b(E)=\inf_{\|w\|_2=1}\|A_Ew\|_2\).
For every \(\delta>0\), with \(D_\delta=1_{(0,\delta)}(|B|)\), we have
\[
 b(E)\le\|B\|\gamma(E),\qquad
 \gamma(E)^2\le\delta^{-2}b(E)^2+
                |E|\alpha_E^{-2}\mathrm t(D_\delta).                 \tag{2}
\]
The first bound uses \(B=BQ\).
For the second, each column of the least norm representative \(Z\) at site \(y\) has support in \(Ey\).
The compression of \(D_\delta\) to these sites has ordinary trace \(|E|\mathrm t(D_\delta)\), hence norm at most this number.
Summing the column bounds gives
\[
 \|D_\delta ZP\|_{\rm HS}^2\le\|D_\delta Z\|_{\rm HS}^2
             \le |E|\mathrm t(D_\delta)\|Z\|_{\rm HS}^2 .
\]
The orthogonal part \(Q-D_\delta\) is bounded above by \(\delta^{-2}B^*B\).
Taking the infimum at \(\|w\|_2=1\) proves (2).
As \(\mathrm t(D_\delta)\rightarrow0\) when \(\delta\downarrow0\), this proves \(\gamma(E)>0\) exactly when \(b(E)>0\), without assuming a spectral gap for \(|B|\) on \(Q\).

There is no nonzero finitely supported \(w\) in \(\ker A_E\).
Otherwise \(ZP\ne0\) would have finite output support and image in \(P\mathcal H^n\).
This space contains no nonzero finitely supported vector, since such a vector lies in the image of the corresponding single group-ring column, excluded by C892.
The unresolved issue is the infimum on unit fields of growing support.
Different terms in (1) can use the same subspace of \(\mathcal R_{S_0E}\), and the absence of a finite support kernel gives no estimate on these cancellations.

### Uniformity at each fixed cardinality

For fixed \(B\) and fixed size \(r\) of \(E=\{t_1,\ldots,t_r\}\), there are only finitely many possibilities for (1) up to invertible constant changes in the domain and codomain of its matrix coefficients.
The changes and their inverses can be taken uniformly bounded.
In particular the positive values of \(b(E)\), hence also of \(\gamma(E)\), are bounded away from zero.
This conclusion for \(\gamma\) includes all \(1\le |E|\le r\) on taking the minimum of the bounds.
It does not assert positivity on every set.

To prove this, use the two fixed spaces of formal scalar coefficients listing the rows \(e_j^*\lambda_{t_i}P\) and \(e_j^*\lambda_{s t_i}P\), respectively, for \(1\le j\le n\), \(1\le i\le r\), \(s\in S_0\).
Here \(e_j\) is the \(j\)-th coordinate vector, and repetitions are retained.
The two actual row spaces are their quotients by the kernels of their Gram matrices.
For sites \(a,b\) the inner product of the rows is
\(\tau(e_j^*\lambda_a P\lambda_b^* e_k)\), using linearity in the first entry.
This depends only on \(a^{-1}b\) by traciality and tends to zero as that difference leaves every finite set, by square summability of the Fourier coefficients of \(P\).

Given a sequence of sets, take a subsequence on which each of these finitely many differences is either constant or leaves every finite set.
In each list partition by the equivalence relation of constant difference.
Within each part the Gram matrix is fixed.
Between distinct parts its blocks tend to zero.
Thus the limit Gram matrix is block diagonal, and its kernel lies in every kernel along the subsequence, since every relation on one part holds exactly.
On the orthogonal complement of this fixed kernel the limiting matrix is positive definite, so the kernels eventually coincide.
This argument gives only finitely many possible kernel subspaces, since otherwise one could start with a sequence of distinct subspaces.
It also bounds all positive Gram eigenvalues away from zero uniformly, since any contrary sequence admits the same subsequence argument.
The upper bounds are immediate from the fixed number of rows of bounded norm.

For each \(s\) the map between the two spaces before quotient sends the formal input at \(t_i\) to its formal position at \(s t_i\).
This does not vary, and the actual induced map on the quotients is exactly left multiplication by \(\lambda_s\).
Use the Euclidean norms on the quotients first, so that the matrices of (1) come from a finite list.
Passing to the true quotient norms costs uniformly bounded isomorphisms in both directions by the Gram bounds, also on the spaces of square-summable fields.
This proves the assertion.

In fact for fixed \(B,r\), vanishing is determined by tests
\[
           t_i^{-1} s^{-1} s' t_j=g,\quad s,s'\in S_0\cup\{e\},
\]
using just finitely many fixed \(g\in G\).
Otherwise take a finite exhaustion of the countable \(G\) and at each step two tuples with matching tests so far but different vanishing results.
On passing to a subsequence for the first tuple sequence as above, each difference constant there is eventually the same for the second sequence, and each escaping difference escapes there as well.
Hence the two limits and eventual Gram kernels coincide in both lists.
The corresponding matrices (1) have the same positivity result, contrary to (2).
No effective choice of the finite tests or decision procedure for the finite list of spectral gaps is asserted.

### The individual ranks in the scalar construction

For the tensor calculation work over the subgroup generated by \(S_0\) if necessary.
Each right coset carries a copy of the group operators, so the trace and minimality persist there by the [Task reduction](../tasks/Yin_T_A0001_v1.md#reduction-to-finitely-generated-groups).
The vectors obtained there extend by zero to \(G\), as do their ordinary finite-rank tensors, and the displacement estimates below use the original \(G\).
Take a finite symmetric marking \(S\) of this subgroup excluding \(e\) and containing \(S_0\setminus\{e\}\), putting missing coefficients equal to zero.

After constant row and column permutations write
\[
 B=\begin{pmatrix}A&b\\ r&d\end{pmatrix},\qquad
 L=(-rA^{-1},1),\qquad R=\binom{-A^{-1}b}{1},\qquad x=d-rA^{-1}b ,
\]
where \(A\) is an \((n-1)\)-square affiliated unit.
Indeed deleting one column gives rank \(n-1\), and successive selection of independent rows gives \(A\) by [C113](Yin_C_A0113_v1.md#finding-a-smallest-fractional-submatrix).
Permuting input coordinates conjugates \(P\) by a constant permutation, leaving the displacement infimum unchanged.
Write \(U=L^0(M)\), using affiliated products and the [relative inverse convention of C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns).
The [Gram argument of C131 v2](Yin_C_A0131_v2.md#linear-pencils-for-scalar-rational-operations) gives \(A^{-1}\) over the division closure, so \(x\) belongs to that closure.
Block elimination gives \(\operatorname{rk}x=1-a\).
Let \(z=x^\dagger,\ p=1-zx,\ q=zx\), so \(p,q\ne0\).

For every nonzero scalar column \(u\) of size \(n\), the element \(Lu\) is a unit of \(U\).
To see this put \(C=\binom A r\).
The matrix \([C,u]\) has integer rank by clearing the constant column, which leaves an \((n-1)\)-square group-ring matrix.
Its rank is \(n-1+\operatorname{rk}(Lu)\) by elimination with \(A\).
If \(Lu=0\), the closed ranges of \(C\) and \([C,u]\) coincide by inclusion and equality of dimensions, so the first contains \(u\mathcal H\).
Then \(\ker B^*\subseteq u^\perp\otimes\mathcal H\), contrary to C892.
Thus \(Lu\) has rank one and is an affiliated unit.
Applying this argument to \(B^*\) gives the same conclusion for \(vR\) for any nonzero scalar row \(v\).

Since \(LB=(0,x)\) and \(BR=(0,x)^{\mathsf T}\), the outer bimodule products give \(\delta x=L(\delta B)R\), where \(\delta y=y\otimes1-1\otimes y\).
Use the individual group elements in \(B\) as letters in this identity.
The primitive tensors before and after the compression in [C157 v2 (1)–(3)](Yin_C_A0157_v2.md#a-direct-normalized-identity-from-the-rational-scalar) are
\[
 c_g=\sum_{i,j}(B_g)_{ij}L_i\otimes R_j,\qquad
 a_g=\sum_{i,j}(B_g)_{ij} zL_i\otimes R_jp\qquad(g\in S).            \tag{3}
\]
Indeed applying \(\Psi_g\) to \(c_g\) inserts \(g\otimes1-1\otimes g\) between the factors, and the identity coefficient contributes zero.
Each of the four lists \(L_i,R_j,zL_i,R_jp\) is complex-linearly independent by the unit property and \(z,p\ne0\).
Thus the complex tensor ranks of \(c_g,a_g\) both equal \(\operatorname{rank}_{\mathbb C} B_g\).

Choose any minimal decompositions in [C157 v2 (5)–(8)](Yin_C_A0157_v2.md#an-actual-positive-denominator-preserving-the-two-corners) and use the actual positive denominator \(c\) and finite-rank operators \(K_g=\Theta(ca_gc)\), \(T_g=K_g+K_{g^{-1}}^*\) there.
Then
\[
       \operatorname{rank}_{\mathbb C} K_g=\operatorname{rank}_{\mathbb C} B_g,
 \qquad
       \operatorname{rank}_{\mathbb C} T_g=\operatorname{rank}_{\mathbb C} B_g+
                                  \operatorname{rank}_{\mathbb C} B_{g^{-1}} .   \tag{4}
\]
These equalities concern the particular expression (3) and its paired tuple.
Changing the marking by telescoping words can change the ranks.

### Recovering a full kernel vector from the tensors

Fix any cyclic subgroup \(H\le G\), allowing the trivial subgroup, and put \(J=S\setminus H\).
The row spaces of \(B_g\), \(g\in J\), together span \(\mathbb C^{1\times n}\).
Otherwise some nonzero scalar column \(u\) would make \(Bu\) supported in \(H\).
This column is nonzero by C892, and its adjoint is a row annihilating the full kernel of \(B^*\).
Its support \(D\subset H\) would satisfy \(|DW|\ge2|W|\) for all finite nonempty \(W\) by [C910 (3)](Yin_C_A0910_v1.md#one-row).
Long integer intervals in \(H\) violate this when \(H\) is infinite cyclic, and \(W=\{e\}\) does so for trivial \(H\).
Applying the argument to \(B^*\) gives the corresponding spanning property for the columns.
In particular (4) gives
\[
        \sum_{g\in J}\operatorname{rank}_{\mathbb C} K_g\ge n,\qquad
        \sum_{g\in J}\operatorname{rank}_{\mathbb C} T_g\ge 2n.     \tag{5}
\]
Here \(J=J^{-1}\), and these external bounds use no binomial-unit hypotheses.

In (3), taking all first-factor linear functionals on \(a_g\) gives the second-factor space
\(\{vRp:v\in\operatorname{row} B_g\}\), by the independence of the \(zL_i\).
This is also the span of the second factors of any minimal decomposition, since its first factors are independent.
Consequently these second factors for \(g\in J\) together span all \(R_jp\).
The first factors together span all \(zL_i\) by the column assertion.
The boundedness proved in C157 v2 for the cleared minimal factors therefore makes
\[
                       X=czL,\qquad Y=Rpc
\]
bounded entrywise.
Write \(\xi=Y\delta_e\in\mathcal H^n\).
Then \(BY=0\) since \(BR=(0,x)^{\mathsf T}\) and \(xp=0\).
The last entry of \(Y\) is \(pc\ne0\) by injectivity of \(c\) and its commutation with \(p\).
Faithfulness of the group trace gives \(\xi\ne0\), so this is a nonzero vector in the original full kernel.

Write \(X(t)\) for the row of Fourier coefficients of \(X\) at \(t\).
The identification \(\Theta(v\otimes w)\zeta=v\tau(w\zeta)\) gives the ordinary matrix entries
\[
                        K_g(t,y)=X(t) B_g\,\xi(y^{-1}).             \tag{6}
\]
In fact \(\tau(w\lambda_y)\) is the coefficient of \(w\) at \(y^{-1}\).
The rows \(X(t)\) span the scalar row space since the entries of \(czL\) remain independent.
Hence the rows \(X(t)B_g\) for \(g\in J\) and all \(t\) span \(\mathbb C^{1\times n}\).
Select a finite spanning list and a left inverse of the resulting matrix.
This expresses \(\xi(y^{-1})\) as a fixed linear combination with vector coefficients of finitely many \(K_g(t,y)\), valid simultaneously at every \(y\).

The same recovery holds using only the paired \(T_g\) for \(g\in J\).
Indeed \(K_g=qK_gp\) and \(K_{g^{-1}}^*=pK_{g^{-1}}^*q\), so \(qT_g=K_g\).
Every row of \(K_g\) lies in the span of the rows of \(T_g\), since that span is finite dimensional and hence closed.
Thus we can select a common finite nonempty set \(D_0\) of row sites for the two recovery formulas.
For each choice \(U_g=K_g\) throughout or \(U_g=T_g\) throughout, we have
\[
                \xi(y^{-1})=\sum_{g\in J,\,t\in D_0}d_{g,t}U_g(t,y) \tag{7}
\]
with fixed vectors \(d_{g,t}\in\mathbb C^n\) that may depend on the choice.

### The cost of truncating the full tensors

For any finite nonempty \(W\subset G\), let \(\Pi_W\) be the site projection in \(\mathcal H^n\).
Put
\[
 m(W)=\min_{\|v\|=1,\ \Pi_Wv=v}\|Qv\|
      =\sqrt{1-\|\Pi_W P\|^2}.
\]
The equality follows from the orthogonal decomposition by \(P,Q\) and taking adjoints.
This minimum is positive by finite dimensionality and the absence of a nonzero finitely supported kernel vector.
Taking \(Z=|v\rangle\langle e_j\otimes\delta_e|\) with a coordinate \(j\) for which \(P(e_j\otimes\delta_e)\ne0\) gives
\[
          \gamma(W)\le m(W)\le \frac{\|(I-\Pi_W)\xi\|}{\|\xi\|}.       \tag{8}
\]
The last bound uses \(P\xi=\xi\) in the norm formula.

For a scalar Hilbert–Schmidt operator \(V\), put
\[
      \epsilon_E(V)^2=\sum_{ty^{-1}\notin E}|V(t,y)|^2 .
\]
Set \(F=D_0^{-1}\cup\{e\}\).
If \(h\notin FE\), then \(th\notin E\) for each \(t\in D_0\).
Using (7) at \(y=h^{-1}\), applying Cauchy–Schwarz and summing over these \(h\) gives
\[
 \boxed{\quad
   \gamma(FE)\le m(FE)
    \le C\min\left\{
       \left(\sum_{g\in J}\epsilon_E(K_g)^2\right)^{1/2},
       \left(\sum_{g\in J}\epsilon_E(T_g)^2\right)^{1/2}
             \right\} .\quad}                                      \tag{9}
\]
One can take \(C\) to be the larger of the two numbers
\((\sum_{g,t}\|d_{g,t}\|^2)^{1/2}/\|\xi\|\).
Both \(C\) and \(F\) are fixed before choosing \(E\).
In particular neither tuple can have all its external entries supported on finitely many displacements.
Along any exhaustion for which \(\gamma(FE)>0\), neither joint truncation error can be \(o(\gamma(FE))\).
The enlargement on the left matters because the recovering rows can occur at different sites.

For comparison, in the matrix identity of [C1899 (3)](Yin_C_A1899_v1.md#an-ordinary-finite-rank-identity-before-summation) one can choose the clearing operator \(P+B^*B\) for \(B^\dagger\).
It is positive and injective, and \((P+B^*B)B^\dagger=B^*\) since \(PB^\dagger=0\) and \(BB^\dagger\) projects onto the closed range of \(B\).
With \(J_e v=v\otimes\delta_e\) the resulting primitives \(B^*J_e B_s J_e^*P\) and target \(B^*B J_e J_e^*P\) have finite displacement representatives before right compression.
Since \(PB^*=0\) and \(P\) commutes with right translations, every finite sum of their simultaneous right translates and every Hilbert–Schmidt limit of such sums lies in \(Q\,\mathcal S_2\,P\).
Thus on those nonzero sums the ratio in the proposed lower bound is exactly one.
This calculation concerns the matrix identity, whereas (9) uses the prescribed scalar operators themselves.

The equivalence (2) leaves open whether every \(A_E\) is bounded below.
Even positive answers at all fixed sets would face (9) in an argument requiring the full raw truncation error to be negligible relative to the constant after recovery.
A use of cancellations among the discarded coefficients could have a smaller error, and (9) gives no obstruction to such a different estimate.

### Recovery at the identity row

Here is a choice of witnesses for which (9) holds with \(F=\{e\}\).
Fix \(H\) as above.
Use the subgroup generated by \(S_0\) for the calculation.
This subgroup is infinite by the expansion (3) of C910 on any row, since a finite subgroup itself would contradict expansion.
Choose \(t_i\) in the subgroup, one for each row, so that \(t_i S_0\) are pairwise disjoint and avoid \(H\).
Indeed the excluded set at each step consists of finitely many points and right cosets of the intersection with \(H\).
That cyclic intersection has infinite index.
Otherwise it is infinite cyclic with finitely many left cosets, and on taking long intervals of its powers in all these cosets, left multiplication by elements of \(S_0\) increases the exponent range by at most a fixed amount, contradicting C910.
Thus the finitely many excluded cosets and points cannot cover the subgroup.

Multiply \(B\) on the left by the diagonal group matrix with entries \(t_i\).
The full kernel \(P\), its complement \(Q\), the size minimality and the function \(\gamma\) are unchanged.
If an input permutation is used in picking the pivot, transport all coordinates back at the end.
Repeat (3)–(7) for this translated matrix, using its own labels in a finite symmetric marking of the subgroup and the same notation for the new data.
Each nonzero \(B_g\) now has only one nonzero row, and all such \(g\) are outside \(H\).
The collection of these rows spans the entire scalar row space by the previous spanning assertion.
Consequently the single row \(v=(1,\ldots,1)\) satisfies
\[
                        \operatorname{span}_{g\in J} v B_g
                                  =\mathbb C^{1\times n}.             \tag{10}
\]

The bounded entries of \(X\) are linearly independent and so are the entries of \(Y^*\).
The former are left supported on \(q\), the latter on \(p\), so the combined list is linearly independent.
Hence we can choose a group-ring element \(h\) in the subgroup satisfying
\[
                         \tau(hX)=v,\qquad \tau(hY^*)=0
\]
entrywise.
Indeed if the map into these two rows were not onto, a nonzero combination of the entries would have all its Fourier coefficients zero.
The choice is nonzero and is an affiliated unit by minimality, since \(n\ge2\) makes the rank of every scalar group-ring element integral.
Put
\[
    \widehat K_g=hK_gh^*,\qquad \widehat T_g=hT_gh^*,\qquad
                   \widehat\xi=Y h^*\delta_e\ne0 .
\]
This preserves the ordinary finite ranks in (4), since \(h\) is injective and \(h^*\) has dense range.
Also \(B\widehat\xi=0\).
The right translations commute with \(h,h^*\), so the paired tuple still satisfies the original [finite-rank equation of A0003](../tasks/Yin_T_A0003_v3.md#contract) for \(p\) on this subgroup.
Take \(s=hc,\ t=ch^*\) with numerators \(sp,pt\), respectively.
The denominator in this last witness need not be positive.
Its adjoint pairing is retained.

By (6) and the two trace prescriptions,
\[
                 \widehat T_g(e,y)=\widehat K_g(e,y)
                                    =v B_g\widehat\xi(y^{-1}).
\]
Indeed the adjoint term has first factor \(hY^*\), whose identity coefficient vanishes.
The original finite matrix identity for the entries of \(K_g\) applies with \(X,Y\) replaced by \(hX,Yh^*\).
By (10), (7) now holds for both tuples with just \(D_0=\{e\}\).
Repeating (8)–(9) proves for every nonempty finite \(E\)
\[
 \gamma(E)\le m(E)\le C
       \min\left\{
       \left(\sum_{g\in J}\epsilon_E(\widehat K_g)^2\right)^{1/2},
       \left(\sum_{g\in J}\epsilon_E(\widehat T_g)^2\right)^{1/2}
             \right\}.
\]
Thus even the comparison on the same set encounters the truncation obstruction for this choice of complete witnesses.
This does not justify removing \(F\) for arbitrary witnesses.

## Current assessment

[Selected decision](#decision-reviewed-complete-displacements)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-26T11:12 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite matrix test, uniformity at bounded cardinality, exact ranks of the stated Schur tensors, recovery, both truncation inequalities and their scope. |
| argument | [Argument](#argument) | All calculations, including stabilization of the two Gram kernels, the subgroup and pivot arguments, and simultaneous recovery of the original kernel vector from the two kinds of witnesses. |
| dependency | [C892](Yin_C_A0892_v1.md#decision-reviewed-minimal-fractional-matrix) | Size minimality, support exclusions on the two full kernels and thinner images. |
| dependency | [C113](Yin_C_A0113_v1.md#decision-finite-syzygy-defect) | Existence of a full square pivot after deleting one column. |
| dependency | [C837](Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Relative inverses and dimensions on affiliated columns. |
| dependency | [C131 v2](Yin_C_A0131_v2.md#decision-division-closure-criterion) | Ordinary rational inversion of a square matrix invertible over the affiliated ring. |
| dependency | [C157 v2](Yin_C_A0157_v2.md#decision-reviewed-projection-rank-cost) | Primitive tensors, simultaneous denominator, ordinary ranks and commutator identities. |
| dependency | [C910](Yin_C_A0910_v1.md#decision-reviewed-finite-rows) | Expansion of the support of an annihilating row, including the adjoint use. |
| dependency | [C1899](Yin_C_A1899_v1.md#decision-reviewed-diagonal-lifts) | The matrix primitive and target for comparison. |
| support | [C1921](Yin_C_A1921_v1.md#limit-of-the-test) | The finite displacement question and the need for right compression. |

### Decision reviewed-complete-displacements

| Field | Value |
| --- | --- |
| date | 2026-12-26T11:16 |
| status | proved |
| reason | I accept the finite matrix test and the uniform separation of its positive values at bounded cardinality. The exact ranks and the two truncation estimates concern the chosen Schur expressions and the modified witnesses, respectively. General positivity and any gain after cancellation remain open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite matrix test, uniformity at bounded cardinality, exact ranks of the stated Schur tensors, recovery, both truncation inequalities and their scope. |
| argument | [Argument](#argument) | All calculations, including stabilization of the two Gram kernels, the subgroup and pivot arguments, and simultaneous recovery of the original kernel vector from the two kinds of witnesses. |
| dependency | [C892](Yin_C_A0892_v1.md#decision-reviewed-minimal-fractional-matrix) | Size minimality, support exclusions on the two full kernels and thinner images. |
| dependency | [C113](Yin_C_A0113_v1.md#decision-finite-syzygy-defect) | Existence of a full square pivot after deleting one column. |
| dependency | [C837](Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Relative inverses and dimensions on affiliated columns. |
| dependency | [C131 v2](Yin_C_A0131_v2.md#decision-division-closure-criterion) | Ordinary rational inversion of a square matrix invertible over the affiliated ring. |
| dependency | [C157 v2](Yin_C_A0157_v2.md#decision-reviewed-projection-rank-cost) | Primitive tensors, simultaneous denominator, ordinary ranks and commutator identities. |
| dependency | [C910](Yin_C_A0910_v1.md#decision-reviewed-finite-rows) | Expansion of the support of an annihilating row, including the adjoint use. |
| dependency | [C1899](Yin_C_A1899_v1.md#decision-reviewed-diagonal-lifts) | The matrix primitive and target for comparison. |
| support | [C1921](Yin_C_A1921_v1.md#limit-of-the-test) | The finite displacement question and the need for right compression. |
| review | [R1912](../audits/reviews/Yin_R_A1912_v1.md#finding) | Independent review of all assertions, including a direct check of the Gram inversion, both spanning arguments and the witness with identity-row recovery. |

---
author: Yin
---

# Equality in the direction count one power below alternation

A delegated researcher for Yin investigated [A0001](../tasks/Yin_T_A0001_v1.md#contract) on [S99](../strategies/Yin_S_A0099.md#next-discriminating-step-and-decision-conditions) on 26 December 2026 UTC.
The question is whether the test of [C96](Yin_C_A0096_v1.md#alternation-in-actual-affiliated-rings) for \(r+1\) rational affiliated coefficients can use just \(r\) independent copies when \(r\ge2\).
A putative failure forces one finite orbit of size \(s^r\) with all nullities \(1/s\).
I checked the orbit, splitting and diagonal arguments and added the structure theorem and group test for the case of four directions.
The diagonal group maps give an extra restriction on the resulting field in the division ring of the product.
The exclusion of this configuration for the regular representation remains open.

## Statement

Let \(G\) be a finitely generated torsion-free ICC group, so all its nonidentity conjugacy classes are infinite.
Use left convolution, regular trace and sums on matrix diagonals.
Let \(r\ge2\) and put
\[
  U_j=L^0(\mathcal N(G^j)),\qquad D_j=\operatorname{Div}_{U_j}(\mathbb Q[G^j]),
                   \qquad F=Z(D_1).
\]
Assume that \(D_r\) is a division ring.
Take \(X_0,\ldots,X_r\in D_1\) such that each nontrivial complex combination of a proper sublist is an affiliated unit.
Assume some combination is a nonzero nonunit.

* With the normalization in (1) below, there is an integer \(s\ge2\).
  The full set of directions of positive nullity consists of exactly \(s^r\) points of nullity \(1/s\), one orbit over \(F\).
  Each generates an extension \(E/F\) of degree \(s^r\).
  The matrix size of the simple Artinian ring \(D_j E\) is exactly \(s^j\) for \(1\le j\le r\).
* The field \(E\) embeds over \(F\) in the subring of \(D_r\) fixed by coordinate permutations.
  The nullities of the coefficient tests on \(m\ge r\) copies are \(s^{r-m}\).
  On a diagonal subgroup involving at least two coordinates, (4) gives the dimension bound for products with this field, and (5) is a unit.
* If \(r=s=2\), choose **any** \(F\)-basis \(L_0,L_1,L_2\) of the span of the three inputs.
  Set \(X=L_0^{-1}L_1,\ Y=L_0^{-1}L_2\).
  There is a nonscalar \(z\in U_1\) such that \(X,Y\) generate a copy of \(M_2(\mathbb C(z))\) over the central field \(\mathbb C(z)\) of that copy.
  Each nonzero polynomial in \(z\) is an affiliated unit.
  In particular for \(C=XY-YX\),
  \[
       C\in D_1^\times,\qquad
       C^2\in D_1\setminus F\text{ commutes with }X,Y,\qquad
                  C X C^{-1}=f(X)
  \]
  with a nonidentity fractional linear involution \(f\) over \(F\).
  If \(X\) is a group element \(g\), then
  \[
       f(w)\in\{-w,w^{-1},-w^{-1}\},\quad
       \begin{cases}
           C_G(g^{2n})\ne C_G(g^n)\text{ for some }n\ge1
                         &\text{if }f(w)=-w,\\
           g^n\text{ is conjugate to }g^{-n}\text{ for some }n\ge1
                         &\text{otherwise}.
       \end{cases}
                                                                  \tag{6}
  \]
  In particular a pair giving a group element excludes this case in a group with unique square roots, meaning \(a^2=b^2\) implies \(a=b\).
  For arbitrary \(X,Y\) the case is impossible if their common centralizer in \(D_1\) is just \(F\).

The numerical equality and proper sublist conditions are attained in a tracial model in the last section, where the trace and the group representation lack key properties of the present setting.

## Argument

### One orbit and exact splitting degrees

Use the group trace normalized at the identity, sums on matrix diagonals and the [affiliated right modules of C453](Yin_C_A0453_v1.md#conventions-on-modules-and-traces).
By [the subgroup inclusion in C373](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) and C96, all \(D_j\) for \(1\le j\le r\) are division rings in their actual affiliated algebras.
Write \(F_j=Z(D_j)\) and \(F=F_1\).
Each \(G^j\) is ICC, so \(F_j=D_j\cap\mathbb C\) by commutation with the group and the [ICC argument of C900](Yin_C_A0900_v1.md#numerical-consequences).
The division ring \(D_j\) is closed under adjoints by construction, hence star-regular, and equals the rational star-regular closure.
Its distinct elements have rank distance one, so it is rank closed.
Consequently [C1025 (1) and the ICC case](Yin_C_A1025_v1.md#one-group-and-one-auxiliary-group) identify \(F_j\) with \(F(G^j)\).

The full list is complex linearly independent, since otherwise the same nonzero nonunit would be a combination of a proper sublist.
Write
\[
 Z(c)=X_0-\sum_{i=1}^r c_i X_i,\qquad
 p_c=\pi_{\ker Z(c)},\qquad a_c=\tau_G(p_c).
\]
Fix a direction \(c\) with \(a_c>0\), necessarily with all coordinates nonzero and \(a_c<1\).
The general list case of [C1971 (5)–(7)](Yin_C_A1971_v1.md#counting-the-exceptional-directions) supplies commuting \(C_i\in D_r\).
Indeed the determinant of \(X_1,\ldots,X_r\) is an affiliated unit in \(D_r\), so its inverse also belongs to \(D_r\).
One has
\[
 X_0^{(q)}=\sum_i X_i^{(q)} C_i\quad(1\le q\le r),\qquad
 \bigcap_i\ker(C_i-b_i)=p_b^{\otimes r}U_r,\qquad
 \sum_{b:\,a_b>0}a_b^r\le1.                                           \tag{1}
\]
Here tensor powers denote products in the independent coordinates.

All automorphisms of \(\mathbb C\) fixing \(F\) preserve \(a_c\) under \(c\mapsto\sigma c\).
In fact the multiplication map \(\mathbb C\otimes_F D_1\to U_1\) is injective by [C899](Yin_C_A0899_v1.md#arbitrary-sets-of-coefficients).
The rank of a scalar expression in this tensor product is unchanged by applying such an automorphism to its coefficients.
To see this directly, take a transcendence basis over \(F\) of the field generated by the coefficients, as in [C899 (1)](Yin_C_A0899_v1.md#finite-sets-of-coefficients).
The automorphism identifies the resulting central rational function division rings over \(D_1\) and their finite scalar extensions by transport of the chosen scalars.
The two simple Artinian rings thus have the same matrix size, and the rank in each is ordinary division-ring rank divided by that size.

By (1) the orbit is finite, so \(E=F(c_1,\ldots,c_r)\) is finite over \(F\).
The transcendence basis and separability argument of [C1971 (8)](Yin_C_A1971_v1.md#restrictions-on-the-row-coefficients-and-group-labels) gives
\[
                  d=[E:F]\le a_c^{-r}.
\]
By C899 in the finite algebraic case,
\[
              D_1 E=D_1\otimes_F E\simeq M_s(V)
\]
for a division ring \(V\), and \(a_c\ge1/s\).
The independent matrix units of [C104](Yin_C_A0104_v1.md#independent-systems-of-matrix-units) work over \(F\) with the actual field \(E\), irrespective of normality of the extension.
Their products give \(s^r\) equivalent diagonal idempotents summing to the identity of \(D_r E\).
The right \(D_r\)-dimension of this ring is therefore divisible by \(s^r\), and it is at most \(d\) by expansion in an \(F\)-basis of \(E\).
Thus
\[
             s^r\le\dim_{D_r}D_rE\le d\le a_c^{-r}\le s^r.
\]
It follows that
\[
     s\ge2,\qquad a_c=1/s,\qquad d=s^r,\qquad
     \{b:a_b>0\}=\{\sigma c:\sigma:E\hookrightarrow\mathbb C
                                          \text{ over }F\}.          \tag{2}
\]
Indeed the conjugates alone exhaust the sum in (1).
Also \(1,c_1,\ldots,c_r\) are linearly independent over \(F\).
Otherwise one could eliminate one coefficient using the others, expressing \(Z(c)\) as a combination of at most \(r\) members of \(D_1\), which is a unit by C96 since \(Z(c)\ne0\).

For \(1\le j\le r\), the \(F\)-basis of \(E\) remains independent over \(D_r\) by the dimension equality and hence over \(D_j\), using coordinate inclusions.
In particular \([F_j E:F_j]=d\).
Apply C899 over \(F_j\) to write \(D_jE=M_{s_j}(V_j)\).
The independent matrix units from \(j\) copies give \(s_j\ge s^j\) by their equal positive ranks.
Conversely use the matrix units of \(D_jE\) together with \(r-j\) more copies of those of \(D_1E\).
They commute across the indicated sets of coordinates, so \(s_j s^{r-j}\le d\) by the same dimension argument over \(D_r\).
Hence \(s_j=s^j\) at every stage.

### The field in the product and the exact nullities

The joint eigenspaces in (1) are in algebraic direct sum by interpolation.
By (2) this finite sum has dimension one, so equals \(U_r\) as a right module by the affiliated image formula in C453.
Consequently
\[
                 \iota:E\hookrightarrow D_r,\qquad c_i\mapsto C_i
\]
is an \(F\)-embedding.
Indeed a polynomial in the \(C_i\) over \(F\) vanishes exactly when it vanishes on \(c\), by restriction to all the conjugate summands and the identity summand in particular.
Here \(F[c_1,\ldots,c_r]=E\) since the extension is finite.
The image is fixed pointwise by permutations of the \(r\) coordinates since the equations in (1) determine the tuple uniquely and are merely reordered.
Its intersection with the center of \(D_r\) equals \(F\), since a scalar value of \(\iota(u)\) would force every embedding of \(E\) over \(F\) to take the same value on \(u\).

For the test of [C1971 (6)](Yin_C_A1971_v1.md#counting-the-exceptional-directions) on any \(m\ge r\) copies, the exact nullity is
\[
                       b_m=s^{r-m}.                                \tag{3}
\]
In fact after the first \(r\) equations one has \(v_i=C_i v_0\).
The direct sum decomposition extends to \(U_m\), since the interpolating idempotents still sum to the identity there.
On the summand indexed by \(\sigma\), each additional equation applies \(Z(\sigma c)\) in its own new coordinate.
The equations preserve each summand since those new coordinates commute with the first \(r\).
Thus the surviving module there is \(p_{\sigma c}^{\otimes m}U_m\) of dimension \(s^{-m}\).
Summing over \(s^r\) embeddings proves (3), including \(b_{r+1}=1/s\).

### Relations along the group diagonal

For a nonempty \(I\subseteq\{1,\ldots,r\}\) of size \(m\), let
\(\delta_I:U_1\to U_r\) be the inclusion sending a group element to the tuple with that element in the coordinates in \(I\) and identity elsewhere.
By C373 it preserves affiliated operations and sends \(D_1\) into \(D_r\).
Use the left \(D_1\)-linear map, with left action on the target through \(\delta_I\),
\[
 \Phi_I:D_1\otimes_F E\longrightarrow D_r,\qquad
        x\otimes u\longmapsto\delta_I(x)\iota(u).
\]
Its kernel is a left ideal, since multiplying the input by \(1\otimes u\) multiplies the output on the right by \(\iota(u)\).
No commutation of \(\iota(E)\) with \(\delta_I(D_1)\) is required.

Put \(A=p_c\ell^2(G)\), and let \(A^{\cdot m}\) be the closed span in \(\ell^2(G)\) of the pointwise products of \(m\) members of \(A\).
Identifying the domain of \(\Phi_I\) with the actual ring \(D_1E\), we have
\[
  \ker\Phi_I=\{z\in D_1E:A^{\cdot m}\subseteq\ker z\},\qquad
  \dim_{D_1}\operatorname{im}\Phi_I\ \ge\
                      s^{r-1}\min(m,s).                              \tag{4}
\]
The dimension here uses left vector spaces, and \(\ker z\) in the set on the right denotes the Hilbert space kernel.

Indeed
\[
        \Phi_I(z)p_c^{\otimes r}=\delta_I(z)p_c^{\otimes r}
\]
because \(\iota(u)\) acts by the given scalar \(u\) on this summand.
The left side vanishes exactly when \(\Phi_I(z)=0\), since a nonzero member of \(D_r\) is a unit.
The right side vanishes exactly when \(p_c^{\otimes r}\le\delta_I(\pi_{\ker z})\), by the subgroup inclusion for kernel projections.
On the right coset of the diagonal subgroup represented by \((h_1,\ldots,h_r)\), the restriction of a pure tensor from \(A^{\bar\otimes r}\) has the form
\[
         g\longmapsto
        \prod_{i\in I}\xi_i(gh_i)\prod_{i\notin I}\xi_i(h_i),
                \qquad \xi_i\in A.
\]
It lies in \(A^{\cdot m}\) by right translation invariance.
Conversely all the products spanning \(A^{\cdot m}\) occur already on the diagonal subgroup itself up to nonzero constants, since \(p_c\delta_e\) has value \(1/s\) at the identity.
Coset restriction is bounded and pure tensors span a dense subspace, proving the kernel description.

Choose an idempotent \(f\) generating this left ideal in \(M_s(V)\).
Such a generator exists by taking a projection onto a complement of the common kernel of the rows of the ideal over \(V\), since left multiplication by matrix units selects and relocates rows.
If its ordinary rank over \(V\) is \(l\), then \(\dim_G\ker f=1-l/s\) by C899.
Iterating [C935 (3)](Yin_C_A0935_v1.md#a-torsion-free-group) gives
\[
                 1-l/s\ge\dim_G A^{\cdot m}\ge\min(1,m/s).
\]
If \(f=w b w^{-1}\) with \(b\) a sum of \(l\) diagonal matrix units, right multiplication by \(w\) takes the left ideal generated by \(f\) isomorphically to the one generated by \(b\).
The latter has left \(D_1\)-dimension \(l d/s\) by the \(s\) isomorphic column summands of \(D_1E\).
This gives (4).

In particular for \(m\ge s\) the map is injective.
For every \(m\ge2\) the element
\[
                  \delta_I(X_0)-\sum_i\delta_I(X_i)C_i              \tag{5}
\]
is a unit of \(D_r\).
Otherwise it is zero, so (4) gives \(A^{\cdot m}\subseteq\ker Z(c)=A\), contradicting \(\min(1,m/s)>1/s\).
For a singleton \(I\) the expression is zero by (1).
The rank comparison in (4) is exact at \(m=1\).
Indeed \(Z(c)\) has rank \(s-1\) over \(V\), so the left ideal generated by \(Z(c)\) already has left \(D_1\)-dimension \((s-1)d/s\) and lies in the kernel.
Thus (1) imposes a relation in each independent coordinate, whereas its direct replacement by any group diagonal on two or more coordinates is invertible.
An implication forcing singularity in (5) from the original equations would settle the exclusion.
That implication remains open.

### Four directions of nullity one half

Now \(r=s=2\).
Every nonscalar element of \(D_1\) has all its shifts by complex scalars invertible in \(U_1\), by the two-term argument of [C96](Yin_C_A0096_v1.md#alternation-in-actual-affiliated-rings) and division of \(D_2\).
Thus the same holds for any nonzero polynomial in a nonscalar element, by factorization over \(\mathbb C\).
In particular \(X\) has this property since \(L_0,L_1\) are independent even over \(\mathbb C\).
The four exceptional points in the projective plane of the span have no collinear triple.
Indeed any projective line has a unit as one basis member since there are just four exceptions.
Multiplying on the left by its inverse, the other three distinct directions on such a line would give three distinct scalar eigenvalues of one affiliated operator, each with kernel dimension \(1/2\).
This is impossible by interpolation on a finite set and additivity on a direct sum.

Take nonzero representatives \(H_1,\ldots,H_4\) of the four points, scaling to give \(H_4=H_1+H_2+H_3\) since any three are independent.
The element \(W=H_1+H_2\) is a unit.
Put
\[
             P=W^{-1}H_1,\qquad Q=-W^{-1}H_3.
\]
Both \(P,1-P\) have rank one half and their ranges sum to the entire affiliated module, hence meet trivially.
Thus \(P(1-P)=0\), since its range is in both ranges.
Likewise \(1-Q=W^{-1}H_4\) gives \(Q^2=Q\).
The element
\[
                     z=(P-Q)^2=P+Q-PQ-QP
\]
commutes with both by expansion.
Every \(W^{-1} L_i\) is a scalar linear combination of \(1,P,Q\), so \(z\) commutes also with \(X,Y\).

Suppose some \(z-\lambda\) had nonzero kernel.
On its affiliated kernel module the two idempotents act, and their complex algebra there is spanned by \(1,P,Q,PQ\).
Indeed \(QP=P+Q-\lambda-PQ\) there, and \(PQP=(1-\lambda)P,\ QPQ=(1-\lambda)Q\).
The restriction of \(W^{-1}L_0\) is invertible there, since it is an affiliated unit commuting with \(z\).
Its inverse belongs to this finite-dimensional algebra, by a polynomial relation of least degree, which must have nonzero constant term.
Thus the restriction of \(X=(W^{-1} L_0)^{-1}W^{-1} L_1\) is algebraic over \(\mathbb C\), contradicting the shift property above.
This proves the assertion on polynomials in \(z\).

Use \(K=\mathbb C(z)\) in \(U_1\).
Over \(K\) the algebra generated by these idempotents is the full two by two matrix algebra with presentation
\[
         P=\begin{pmatrix}1&0\\0&0\end{pmatrix},\qquad
         Q=\begin{pmatrix}1-z&1\\ z(1-z)&z\end{pmatrix}.             \tag{7}
\]
Indeed the abstract relations \(P^2=P,\ Q^2=Q,\ (P-Q)^2=z\) leave a span of dimension at most four as above.
The displayed matrices satisfy them and generate all four matrix units by cutting with \(P,1-P\), since \(z(1-z)\) is invertible.
The unital evaluation in the affiliated algebra is therefore injective by simplicity.
Any member of this matrix algebra invertible in \(U_1\) is already invertible over \(K\), since otherwise it has a nonzero annihilator.
This puts \(X,Y\) in the algebra.
Conversely \(L_0^{-1} W\) is a scalar linear combination of \(1,X,Y\) and its inverse lies in their \(K\)-algebra by the quadratic characteristic identity.
This recovers \(P,Q\) from \(X,Y\), proving generation.

We now use ordinary matrix trace and determinant in (7).
In particular \(C\ne0\) by noncommutativity, so \(C\in D_1^\times\).
It has matrix trace zero, whence \(C^2\in K\).
If \(C^2\) were scalar, the two-term test above would make \(C\) scalar, impossible by its trace.
Also
\[
       X C+C X=[X^2,Y]=\operatorname{Tr}_2(X) C,\qquad
       X'=C X C^{-1}=\operatorname{Tr}_2(X)-X .
\]
Thus \(X'\ne X\) because \(X\) is not central in (7).
Both \(T=\operatorname{Tr}_2(X)=X+X'\) and \(N=\det X=XX'\) belong to \(D_1\).
They have a nontrivial relation
\[
                              a+bT+cN=0,\qquad a,b,c\in F .
\]
To see this, every determinant of \(\alpha+\beta P+\gamma Q\) for complex coefficients equals
\(\alpha(\alpha+\beta+\gamma)+\beta\gamma z\).
The polynomial \(\det(W^{-1}(u L_0+v L_1))\) consequently has its three coefficients in \(\mathbb C+\mathbb C z\).
Dividing by \(\det(W^{-1} L_0)\) gives the coefficients \(1,T,N\), dependent over \(\mathbb C\).
By the injection of C899 they are dependent over \(F\).
Hence
\[
                      X'=-(a+b X)(b+c X)^{-1}.
\]
The denominator is invertible by the shift property, since \(b,c\) are not both zero.
This is a nonconstant fractional linear transformation since \(X'\) is nonscalar.
Its square is the identity by conjugation twice, since \(C^2\) commutes with \(X\) and \(X\) satisfies no nonzero complex polynomial.
It cannot be the identity as \(X'\ne X\).

### When a ratio is a group element

Let \(X=g\in G\).
The infinite-order element \(g\) has Haar spectral measure on the circle by its regular moments.
The normal affiliated \(f(g)\) is a unitary.
Indeed all its positive and negative powers are uniformly bounded in measure since they equal \(C g^n C^{-1}\) for integers \(n\), and truncating the two fixed outside factors gives the bound.
Any positive mass with modulus above \(1+\epsilon\) or below \(1-\epsilon\) would contradict this by spectral calculus.
The polar unitary \(V\) of \(C\) satisfies \(Vg=f(g)V\), by uniqueness of polar decomposition in \(C g=f(g)C\).

Put \(H=\langle g\rangle\).
Right multiplication by \(g\) permutes the cosets \(Hh\), while left multiplication by the unitary \(f(g)\) acts separately and isometrically on each of them.
Comparing the Fourier vector of the two products with \(V\) gives equal square norm of the parts of \(V\) along every such orbit.
A nonzero part therefore has finite orbit, say \(h g^n h^{-1}=g^m\) with \(n>0,\ m\ne0\).
For \(v=\mathbb E_H(V h^{-1})\ne0\) the identity \(V g^n=f(g)^n V\) gives
\[
                              v g^m=f(g)^n v .
\]
Indeed multiply on the right by \(h^{-1}\), use \(g^n h^{-1}=h^{-1}g^m\) and take the subgroup expectation.
In the commutative algebra over \(H\) the equality forces \(f(w)^n=w^m\) on a set of positive Haar measure, hence as rational functions.
Since \(f\) has degree one, its only zero and pole are \(0,\infty\) in some order.
Thus \(f(w)=\zeta w^{\pm1}\), where \(\zeta^n=1\).
The field \(F\) is real by C1025, so \(\zeta=\pm1\), and the identity has been excluded.

If \(f(w)=-w\), the nonzero \(v\) above gives even \(n\), and we can take the least positive period of the coset \(Hh\).
In that case \(m=n\).
Writing \(n=2j\) gives \(h\in C_G(g^{2j})\setminus C_G(g^j)\) by minimality.
When \(f(w)=\pm w^{-1}\) we have \(m=-n\), giving the second alternative in (6).
Unique square roots exclude the first alternative by conjugating the square.
They also exclude the second, since \(h^2\) would commute with \(g^n\), so conjugating \(h^2\) by \(g^n\) would force \(h\) to commute with \(g^n\) as well.
This contradicts torsion-freeness.

### Why the equality alone is insufficient

The [tracial model C102](Yin_C_A0102_v1.md#quaternion-algebras-with-independent-variable-slots) realizes the exact list length and proper sublist hypotheses after collecting its polynomial terms.
Use \(j=r\) in that model, with the constants there denoted by \(\gamma_i\) to distinguish them from directions.
Take
\[
  u^2=t,\quad v^2=\prod_{i=1}^r(\gamma_i-t),\quad vu=-uv,\qquad
  X_0=v-u^r,\qquad X_i=u^{i-1}\quad(1\le i\le r).
\]
These belong to the rational division closure of its represented free group by [C102 (16)](Yin_C_A0102_v1.md#a-positive-tracial-realization).
The rational division closures on the first \(r\) powers are division rings by that same construction.
A nonzero polynomial in \(u\) alone is a unit since neither of its two scalar evaluations at \(\pm i\sqrt{-t}\) vanishes outside a finite set of \(t\)'s.
A combination with leading coefficient normalized to one is \(v-h(u)\) with \(h\) monic of degree \(r\).
By the two-dimensional fibers of [C102 (12), (18)–(21)](Yin_C_A0102_v1.md#a-finite-scalar-group-ring-element-of-rank-one-half), positive nullity is equivalent to the polynomial identity
\[
             h(w)h(-w)=\prod_{i=1}^r(\gamma_i-w^2).
\]
The roots on the right are simple, so \(h\) chooses one root from each pair \(\pm\sqrt{\gamma_i}\).
Every coefficient of \(h\) is nonzero, since each elementary symmetric coefficient is a signed sum of distinct elements of the multiquadratic basis in C102 (2).
This proves the proper sublist condition for all complex combinations.
All \(2^r\) choices have nullity \(1/2\), as the off-diagonal entries of \(v\) are nonzero on the interval used in C102.
They attain equality in (1).

This model uses a noncanonical trace and even kills a nonzero rational group-ring element by [C102 (17) and the following relation](Yin_C_A0102_v1.md#a-positive-tracial-realization).
It supplies no regular group counterexample and no substitution for the actual subgroup inclusions in (4).
The remaining issue is whether the splitting in (2) with the coordinate relations (1) can occur inside the regular affiliated division rings subject to (4).

## Current assessment

[Selected decision](#decision-reviewed-orbit-saturation)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-26T16:19 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact orbit and splitting, field embedding, nullities, diagonal comparison, algebra and conjugacy conditions at four directions, and calibration outside the regular trace. |
| argument | [Argument](#argument) | Coefficient extension, counting, independent units, diagonal restrictions, two idempotents, a fractional linear involution, Fourier comparison and the example. |
| dependency | [C453](Yin_C_A0453_v1.md#decision-reviewed-tensor-differences) | Affiliated modules, images and dimensions of direct sums. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#decision-reviewed-subgroup-division-criterion) | Group and diagonal subgroup inclusions and preservation of kernel projections. |
| dependency | [C96](Yin_C_A0096_v1.md#decision-alternating-coefficients) | Alternation on at most r copies and invertibility for nonzero two-term combinations. |
| dependency | [C900](Yin_C_A0900_v1.md#decision-reviewed-central-extension) | Scalar center for the rational division closure of an ICC group. |
| dependency | [C1025](Yin_C_A1025_v1.md#decision-reviewed-single-group-field) | Identification and reality of the rank field for an ICC group. |
| dependency | [C1971](Yin_C_A1971_v1.md#decision-reviewed-row-directions) | The commuting tuple, its joint eigenspaces and the tests on larger direct powers. |
| dependency | [C899](Yin_C_A0899_v1.md#decision-reviewed-commuting-field) | Injectivity of central scalar extension, normalized rank and the simple Artinian description. |
| dependency | [C104](Yin_C_A0104_v1.md#decision-galois-divisor) | Matrix units from independent factors and dimension over the rational division ring. |
| dependency | [C935](Yin_C_A0935_v1.md#decision-reviewed-regular-kneser) | Lower bound on the dimension of a pointwise product of invariant subspaces in a torsion-free group. |
| dependency | [C102](Yin_C_A0102_v1.md#decision-rational-power-threshold-model) | Quaternion model, rational ranks on the first powers, fibers, and independence of the multiquadratic basis. |

### Decision reviewed-orbit-saturation

| Field | Value |
| --- | --- |
| date | 2026-12-26T16:27 |
| status | proved |
| reason | I accept the proof after R1942, including the classification at four exceptional points and the group conjugacy conditions. The assumptions concern a rational division ring on an independent power, and the sharpness example does not use a regular trace. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact orbit and splitting, field embedding, nullities, diagonal comparison, algebra and conjugacy conditions at four directions, and calibration outside the regular trace. |
| argument | [Argument](#argument) | Coefficient extension, counting, independent units, diagonal restrictions, two idempotents, a fractional linear involution, Fourier comparison and the example. |
| dependency | [C453](Yin_C_A0453_v1.md#decision-reviewed-tensor-differences) | Affiliated modules, images and dimensions of direct sums. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#decision-reviewed-subgroup-division-criterion) | Group and diagonal subgroup inclusions and preservation of kernel projections. |
| dependency | [C96](Yin_C_A0096_v1.md#decision-alternating-coefficients) | Alternation on at most r copies and invertibility for nonzero two-term combinations. |
| dependency | [C900](Yin_C_A0900_v1.md#decision-reviewed-central-extension) | Scalar center for the rational division closure of an ICC group. |
| dependency | [C1025](Yin_C_A1025_v1.md#decision-reviewed-single-group-field) | Identification and reality of the rank field for an ICC group. |
| dependency | [C1971](Yin_C_A1971_v1.md#decision-reviewed-row-directions) | The commuting tuple, its joint eigenspaces and the tests on larger direct powers. |
| dependency | [C899](Yin_C_A0899_v1.md#decision-reviewed-commuting-field) | Injectivity of central scalar extension, normalized rank and the simple Artinian description. |
| dependency | [C104](Yin_C_A0104_v1.md#decision-galois-divisor) | Matrix units from independent factors and dimension over the rational division ring. |
| dependency | [C935](Yin_C_A0935_v1.md#decision-reviewed-regular-kneser) | Lower bound on the dimension of a pointwise product of invariant subspaces in a torsion-free group. |
| dependency | [C102](Yin_C_A0102_v1.md#decision-rational-power-threshold-model) | Quaternion model, rational ranks on the first powers, fibers, and independence of the multiquadratic basis. |
| review | [R1942](../audits/reviews/Yin_R_A1942_v1.md#finding) | Independent review of the counting equality, splitting, field, diagonals, four-point classification, model and direct dependencies. |

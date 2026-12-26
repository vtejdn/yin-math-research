---
author: Yin
---

# Additive cancellation of affiliated coefficients on subgroup cosets

On 26 December 2026 UTC a delegated researcher for Yin investigated simultaneous coset decompositions along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions) and [S13](../strategies/Yin_S_A0013.md#next-discriminating-step-and-decision-conditions).
For [A0006](../tasks/Yin_T_A0006_v2.md#contract) the two lists can arise from the [positive equation of C1926](Yin_C_A1926_v1.md#the-group-ring-numerator), as explained in [C1930](Yin_C_A1930_v1.md#the-two-lists).
For [A0003](../tasks/Yin_T_A0003_v3.md#contract) the question concerns the cancellation step with multiple subgroups in [C763](Yin_C_A0763_v1.md#eliminating-the-coefficients-on-one-subgroup).
If each of several finite lists gives a representation of an affiliated operator by terms on its cosets, does it have a representation on the actual intersections, even when these involve noncommuting subgroups of infinite index in their join?
The [finite common part theorem](Yin_C_A1928_v1.md#statement) imposes no moment condition and permits approximation in measure.
Equation (11) below permits the infinite intersections to have two arbitrary commensurability classes of right stabilizers.
The last section uses this to treat longer exact relations with a suitable order of elimination.

## Statement

For a left coset \(C=gH\) of a discrete group \(G\) put \(V(C)=gU_H\), where \(U_H\) is the affiliated algebra for left convolution with the regular trace.
Put \(V(\varnothing)=0\).
Take finitely many nonempty finite lists \(C_{ai}\), with at least one list.
Write \(F_I=\bigcap_a C_{a i_a}\) and \(F=\bigcup_I F_I\).
If the right stabilizers of the **infinite** \(F_I\) form at most two commensurability classes, then
\[
           \bigcap_a\overline{\sum_i V(C_{ai})}^{\,\mathrm{measure}}
                                  =\sum_I V(F_I).
\]
Here two subgroups are commensurate when their intersection has finite index in both.
In particular, for a single list with this property the sum is closed in measure.
The assertion also holds with left stabilizers throughout by taking adjoints.

We prove the stronger containment in the sum for any auxiliary cover of \(F\) by two finite lists, each list consisting of left cosets of one subgroup, together with finitely many exceptional points.
We also identify the kernel of the product of the independent lamp differences for such lists without the exceptional points.
The conditional translation formulas (1)–(2) and the retraction (8)–(9) are valid for arbitrary inputs as specified below.
For exact relations admitting the ordering at (12), cancellation takes place on the actual pairwise intersections.
This applies to three terms with no restriction, and in particular to four terms if two of their cosets have finite or empty intersection.
No logarithmic approximation estimate for two different directions is asserted here.

## Argument

### Conditional translation

Let \(\mathcal M\) have a faithful normal tracial state, write \(U(\mathcal M)=L^0(\mathcal M)\), and let \(\mathcal N\subseteq\mathcal M\) be a unital von Neumann subalgebra.
Use affiliated sums and products, and normalized matrix traces.
For \(X\in U(\mathcal M)\) put
\[
 A(X)=\begin{pmatrix}1&X\\0&1\end{pmatrix},
 \qquad D(X)=m_{M_2(\mathcal N)}(A(X)A(X)^*),
 \qquad r_{\mathcal N}(X)=D(X)_{12}D(X)_{22}^{-1}.
\]
Here \(m\) is the [conditional normalization of C1926](Yin_C_A1926_v1.md#conditional-normalization).
The triangular matrix is invertible with inverse \(A(-X)\).
The bottom diagonal entry of the positive affiliated unit \(D(X)\) is a positive affiliated unit, since a kernel projection for it in that corner would be killed by \(D(X)^{1/2}\).

For \(Y\in U(\mathcal N)\) and unitaries \(u,v\in\mathcal N\), congruence by \(A(Y)\operatorname{diag}(u,v)\) carries the input of \(m\) at \(X\) to its input at \(Y+uXv^*\).
By covariance it carries \(D(X)\) to \(D(Y+uXv^*)\).
The new bottom right entry is \(vD(X)_{22}v^*\) and the top right one is \(YvD(X)_{22}v^*+uD(X)_{12}v^*\).
Consequently
\[
 r_{\mathcal N}(Y+uXv^*)=Y+u r_{\mathcal N}(X)v^* .                 \tag{1}
\]
The map fixes \(U(\mathcal N)\) since \(D(0)=I\).
If \(E_{\mathcal N}(\mathcal B)\subseteq\mathcal N\cap\mathcal B\) for another unital von Neumann subalgebra, the intersection assertion of C1926 applied entrywise to the matrix expectation gives
\[
 r_{\mathcal N}(U(\mathcal B))\subseteq U(\mathcal N\cap\mathcal B).     \tag{2}
\]

### Two mixed differences

For a discrete group \(G\) use the left regular algebra \(\mathcal N(G)\), its group trace and \(U_G=U(\mathcal N(G))\).
Use the [actual affiliated inclusions of C373 v3](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients).
For a left coset \(C=gH\) put \(V(C)=gU_H\), and put \(V(\varnothing)=0\).
Changing the representative does not change this space.
Every nonempty intersection of left cosets is a left coset of the intersection of their right stabilizers.

For each coset \(C_i=g_iH_i\) take a separate copy \(L_i\) of the direct sum of groups of order two indexed by \(G/H_i\), with left translation by \(G\).
In the extension \((\bigoplus_i L_i)\rtimes G\) write \(u_i,v_i\) for the lamps at \(g_iH_i,H_i\), and put
\[
                T_i X=u_i X v_i^*,\qquad \delta_i=1-T_i .
\]
The \(T_i\) commute and are involutions.
As in [C1928 (4)](Yin_C_A1928_v1.md#one-independent-coordinate-per-tuple-and-list), \(T_i\) fixes a group element precisely when its projection to \(G\) lies in \(C_i\).
One may also take a product of lamps on distinct coordinates whose cosets have intersection \(C_i\).
The same fixed point test holds.

If \(X\) uses only the other lamp groups and \(G\), then \(\delta_i X=0\) holds exactly when \(X\) belongs to \(V(p^{-1}(C_i))\) in this smaller group, with \(p\) its projection to \(G\).
Indeed \(X_m=X\mathbf1_{[0,m]}(|X|)\) satisfies \(T_iX_m=X_m\) by the covariance of the right cutoff under two-sided unitary multiplication.
For a basis element in the smaller group not fixed by \(T_i\), its image has nontrivial lamps of index \(i\), hence zero coefficient in \(X_m\).
Thus \(X_m\) is supported on the indicated coset and belongs to the corresponding bounded space by subgroup expectation.
Letting \(m\) tend to infinity proves the assertion, since \(X_m\) converges in measure and the subgroup affiliated algebra is closed for that topology by completeness and preservation of singular laws.
Here we use the [finite tracial measure topology](../audits/literature/FK86/Yin_U001.md#measure-topology-interface).
Conversely the lamp \(v_i\) commutes with the preimage of \(H_i\) in the smaller group and \(u_i g_i=g_i v_i\), which proves the fixed point assertion also for affiliated operators.

For two such cosets the exact kernel is
\[
   \{X\in U_G:\delta_1\delta_2 X=0\}=V(C_1)+V(C_2).                 \tag{3}
\]
The inclusion from right to left follows by commutation.
For the other one let \(\mathcal M=\mathcal N(L_2\rtimes G)\), \(h=g_1\) and \(\mathcal N=\mathcal N(L_2\rtimes H_1)\).
Then \(Y=h^{-1}\delta_2 X\) belongs to \(U(\mathcal N)\) by the preceding fixed point test.
Write \(Z=h^{-1}X\) and \(u=h^{-1}u_2h\).
The equality \(Z=Y+uZv_2^*\) and (1) give
\[
              r_{\mathcal N}(Z)=Y+u r_{\mathcal N}(Z)v_2^* .
\]
By (2) with \(\mathcal B=\mathcal N(G)\) we have \(r_{\mathcal N}(Z)\in U_{H_1}\), since subgroup expectations restrict Fourier coefficients as in [C1926](Yin_C_A1926_v1.md#subgroups-and-the-periodic-product).
Thus \(B=h r_{\mathcal N}(Z)\in V(C_1)\) satisfies \(\delta_2 B=\delta_2 X\).
The same fixed point test puts \(X-B\) in \(V(C_2)\).
In particular \(V(C_1)+V(C_2)\) is closed in measure.
No commutation or commensurability hypothesis on \(H_1,H_2\) enters this argument.

### A common part covered by two cosets and finitely many points

Take finitely many nonempty finite lists of left cosets \(C_{ai}\) of \(G\), with at least one list, and put
\[
 F_I=\bigcap_a C_{a i_a},\qquad F=\bigcup_I F_I,\qquad
 \mathcal V=\bigcap_a\overline{\sum_i V(C_{ai})}^{\,\mathrm{measure}} .
\]
If \(F\setminus(C_1\cup C_2)=E\) is finite for two auxiliary cosets, then
\[
                \mathcal V\subseteq V(C_1)+V(C_2)+\mathbb C[E].       \tag{4}
\]
Here \(\mathbb C[E]\) is the space of finite sums supported on \(E\).
In particular, if \(C_1,C_2\) are themselves among the \(F_I\), then
\[
                \mathcal V=\sum_I V(F_I)
                   =V(C_1)+V(C_2)+\mathbb C[E].                       \tag{5}
\]
Each \(V(F_I)\) is contained in each list sum, and each point of \(E\) belongs to some \(F_I\).
This proves the reverse inclusions needed in (5).
The two auxiliary cosets may coincide.
For \(F\) finite the analogous assertion with no auxiliary cosets is [C1928](Yin_C_A1928_v1.md#statement).

### Removing the covered tuples

Take \(X\in\mathcal V\).
Use the independent tuples of lamps \(T_I\) from [C1928 (4)–(8)](Yin_C_A1928_v1.md#one-independent-coordinate-per-tuple-and-list), and separately the two lamp groups for \(C_1,C_2\).
Those estimates give
\[
                    \prod_{I:F_I\ne\varnothing}(1-T_I)X=0.
\]
Apply \(\delta_1\delta_2\) and put \(Y=\delta_1\delta_2 X\).
Every tuple with \(F_I\subseteq C_1\cup C_2\) can now be removed.
Indeed, at the step of removing \(1-T_I\), let \(W\) be the product of all remaining factors other than this one applied to \(Y\).
Then \(W\) uses no tuple-\(I\) lamps and \((1-T_I)W=0\).
By the fixed point test its bounded right cutoffs have Fourier labels projecting into \(F_I\).
Both \(T_1\) and \(T_2\) corresponding to the auxiliary cosets act by \(-1\) on \(W\), and also on those cutoffs by unitary covariance.
Every basis element in the indicated support is fixed by at least one of these two maps.
Its coefficient is therefore zero.
This proves \(W=0\) and justifies each removal.

All tuples left after this operation are finite.
To see this, fix \(g\in F_I\setminus(C_1\cup C_2)\) and write \(F_I=gH\).
If \(H\) is infinite, the complement in \(H\) of two cosets missing the identity cannot be finite.
Indeed, when that complement is finite and nonempty, every nonempty one of the two cosets has finite stabilizer or the other coset meets all but finitely many points of its stabilizer through the identity.
In the latter case the intersection is a coset in an infinite group missing the identity, which cannot be cofinite since a disjoint translate of an infinite coset is infinite.
Thus each of the two cosets is finite or empty, also impossible.
Apply this observation to \(H\cap g^{-1} C_i\), \(i=1,2\), using \(g^{-1} E\) for the exceptional points.

### Recovering the exceptional coefficients

Let \(\mathcal K\) be the remaining tuples.
If \(\mathcal K\) is empty then \(Y=0\) and (3) applies.
Otherwise put \(A=(L_1\oplus L_2)\rtimes G\) for the two auxiliary lamp groups alone.
For \(S\subseteq\{1,2\}\) denote the products of the two auxiliary left and right lamps by \(u_S,v_S\), respectively.
For \(J\subseteq\mathcal K\) denote the corresponding products of the tuple lamps by \(u'_J,v'_J\).
We have two representations of \(Y\).
The definition of \(Y\) places it on the list \(u_S G v_S^{-1}\), \(S\subseteq\{1,2\}\).
Expanding \(\prod_{I\in\mathcal K}(1-T_I)Y=0\) and using \(Y\in U_A\) places it on the list \(u'_J A (v'_J)^{-1}\), \(\varnothing\ne J\subseteq\mathcal K\).
All these are left cosets of conjugate subgroups with exactly the indicated affiliated spaces.

In the common part a label from the first list has no tuple lamps.
Thus its projection \(g\) to \(G\) belongs to \(F_I\) for every \(I\) in the corresponding nonempty \(J\) of the second list.
There are finitely many possibilities for \(g\), and for each one at most four labels on the first list.
By [C1928 (2)](Yin_C_A1928_v1.md#statement), \(Y\) is a finite sum supported there.
Again \(T_iY=-Y\) for the two auxiliary lamps.
For \(g\in C_1\cup C_2\) this forces all coefficients above \(g\) to vanish.
Otherwise the four labels \(u_S g v_S^{-1}\) are distinct and their coefficients must be \((-1)^{|S|}c_g\), where \(c_g\) is the coefficient at \(g\).
Hence \(Y=\delta_1\delta_2 B\) with \(B=\sum_{g\in E} c_g g\).
Apply (3) to \(X-B\) to obtain (4).

### Any number of left cosets of one subgroup and one further coset

The two auxiliary cosets in (4) can be replaced by an arbitrary list
\[
                h_1H,\ldots,h_mH,\quad C=gK,\qquad m\ge 1,           \tag{6}
\]
with distinct \(h_iH\).
In particular the two subgroups may be noncommuting and noncommensurable.
For \(E=F\setminus(C\cup\bigcup_i h_iH)\) finite the conclusion becomes
\[
           \mathcal V\subseteq\sum_{i=1}^m h_i U_H+g U_K+\mathbb C[E].
                                                                        \tag{7}
\]
When the cosets in (6) occur among the \(F_I\), equality with \(\sum_I V(F_I)\) holds as in (5).
All right cosets are allowed instead by taking adjoints.

The argument from (3) to (4) extends to any finite number of auxiliary lamp groups once the kernel of their product of differences is known.
Indeed the removal of a covered tuple uses just the negative eigenvalue at every auxiliary position.
For the assertion that uncovered tuples are finite, intersect a tuple \(g_0H_0\) with all auxiliary cosets and add the finitely many uncovered points.
If \(H_0\) is infinite, the finite-index members alone cover \(H_0\).
Indeed a missing coset of the common finite-index subgroup would be covered by finitely many cosets of infinite-index subgroups after restriction and translation, contrary to [Neumann's coset covering lemma as proved in C1129](Yin_C_A1129_v1.md#constructing-the-lists).
An infinite-index subgroup still has infinite index after intersection with a finite-index subgroup, as measured in the latter.
Thus no singleton is needed.
For the exceptional coefficients each label outside the auxiliary union now has exactly \(2^{m+1}\) different lifts and the same sign rule.
We prove the required kernel assertion next.

### A retraction onto a finite sum

For any group \(\Gamma\), subgroup \(B\) and distinct left cosets \(h_iB\), we construct a map
\[
   R:U_\Gamma\longrightarrow\sum_{i=1}^m h_i U_B .
\]
For \(Y=\sum_i h_i y_i\) with \(y_i\in U_B\), \(v\in B\) and \(u\in\Gamma\) satisfying \(u_i=h_i^{-1}u h_i\in B\) for every \(i\), it satisfies
\[
              R(Y+uXv^*)=Y+uR(X)v^*.                                 \tag{8}
\]
If \(\Gamma_0\le\Gamma\) contains all \(h_i\), then
\[
              R(U_{\Gamma_0})\subseteq\sum_i h_i U_{\Gamma_0\cap B}.   \tag{9}
\]

Use the [Vandermonde separation of C1931](Yin_C_A1931_v1.md#coefficient-recovery-on-one-finite-list-of-d-cosets) to obtain an invertible positive input for the conditional normalization.
Take the extension \(\widehat\Gamma=L\rtimes\Gamma\) by independent infinite cyclic lamps on \(\Gamma/B\), and let \(w\) be the lamp at \(B\).
The maps \(\iota_k(x)=w^k x w^{-k}\), \(0\le k<m\), fix \(U_B\).
In \(U_{\widehat\Gamma}\) put
\[
        Z_k(X)=(\iota_k(h_1)^*,\ldots,\iota_k(h_m)^*,\iota_k(X)^*)^{\mathrm t},
    \qquad
        P(X)=\sum_{k=0}^{m-1} Z_k(X)Z_k(X)^*+e_{m+1,m+1}.
\]
Here \(e_{m+1,m+1}\) is the last diagonal matrix unit.
The columns \(Z_k(X)\) followed by the last coordinate column form an invertible matrix.
Indeed the top square block has entries
\[
             \iota_k(h_i)^*=h_i^*w_i^k w^{-k},\qquad w_i=h_i w h_i^{-1}.
\]
After invertible diagonal factors this is the Vandermonde matrix on the \(w_i\).
For \(i\ne j\), \(w_i-w_j\) is a unit in the commutative affiliated lamp algebra, since \(w_i^{-1}w_j\) has infinite order and its left translation has no nonzero invariant square-summable vector.
The determinant formula and adjugate thus give an inverse there.
Consequently \(P(X)\) is a positive affiliated unit.

Write the conditional normalization over \(M_{m+1}(\mathcal N(B))\) in blocks of sizes \(m,1\),
\[
           m_{M_{m+1}(\mathcal N(B))}(P(X))
            =\begin{pmatrix}D&b\\ b^*&d\end{pmatrix},
          \qquad z=D^{-1}b,\qquad R(X)=\sum_i h_i z_i .
\]
As for (1), the compression \(D\) is an affiliated unit.
With \(U=\operatorname{diag}(u_i)\) and \(y=(y_i)_i\) a column, the exact formula is
\[
       Z_k(Y+uXv^*)=
          \begin{pmatrix}U&0\\ y^*U&v\end{pmatrix}
                 Z_k(X)\iota_k(u)^* .
\]
Indeed \(\iota_k(h_i)^*\iota_k(u)^*=u_i^*\iota_k(h_i)^*\) and \(\iota_k\) fixes \(U_B\).
The left matrix fixes the last diagonal matrix unit by congruence.
It is a unit over the conditioning algebra, so the normalized positive matrix transforms by the same congruence.
The new upper blocks are \(UDU^*\) and \(UDU^* y+Ubv^*\), giving the new column \(y+Uzv^*\).
This proves (8).
At \(X=0\) the input is block diagonal, so the normalized matrix is also block diagonal by covariance under the sign change in the last position.
Thus \(R(0)=0\), and (8) shows that \(R\) is a retraction.

For (9), all entries of \(P(X)\) lie over \(L\rtimes\Gamma_0\).
The expectation to \(B\) restricts that subgroup algebra to \(\Gamma_0\cap B\) by Fourier restriction.
The intersection property of C1926 now puts \(D,b\) and hence \(z\) over \(\Gamma_0\cap B\).

### The mixed kernel for the longer list

Use independent order-two lamps for (6) and denote the extra lamp group by \(L_*\), its involution by \(T_*\) and its difference by \(\delta_*\).
Suppose \(X\in U_G\) satisfies \(\prod_i\delta_i\,\delta_*X=0\).
In \(\Gamma=L_*\rtimes G\) put \(B=L_*\rtimes H\) and \(W=\delta_*X\).
Then
\[
                          W\in \sum_i h_i U_B .                       \tag{10}
\]
Indeed, take the single list of cosets \(h_iB\) in \(\Gamma\) in [C1931 (13)](Yin_C_A1931_v1.md#a-bound-at-a-single-scale-for-the-union-of-cosets).
The set \(\Gamma/B\) identifies with \(G/H\), with \(\Gamma\) acting through \(G\).
The independent lamp groups for that list are exactly the remaining \(H\) lamp groups, since \(L_*\) acts trivially on them.
Thus the product \(\Lambda\) there is \(\prod_i\delta_i\), which kills \(W\).
The [zero case of that estimate](Yin_C_A1931_v1.md#conclusion-on-the-common-support) proves (10).

Apply (8) to \(X=W+T_* X\).
The right lamp belongs to \(B\) and each \(h_i^{-1}u_* h_i\) belongs to \(L_*\subseteq B\).
It follows that \(\delta_*R(X)=W\), while (9) with \(\Gamma_0=G\) gives \(R(X)\in\sum_i h_iU_H\).
The fixed point test puts \(X-R(X)\) in \(gU_K\).
Each coset space on the right is killed by one of the commuting factors, proving the kernel assertion in both directions and hence (7).

### Two arbitrary finite lists with one subgroup in each

The extra coset \(gK\) of (6) may itself be replaced by any finite list of distinct left cosets \(k_1 K,\ldots,k_n K\).
In particular, suppose the right stabilizers of the nonempty infinite \(F_I\) fall into **at most two commensurability classes**.
Then
\[
                \boxed{\quad\mathcal V=\sum_I V(F_I).\quad}          \tag{11}
\]
There is no bound on indices and no relation required between the two classes.
For this consequence refine each class over the intersection of its right stabilizers.
Each member splits into finitely many left cosets of that intersection, with the corresponding affiliated spaces summing to its original space by [finite-index expansion](Yin_C_A0581_v1.md#commensurate-subgroups-and-cyclic-coefficients).
The uncovered points form a finite set and are treated as in (7).
The conclusions also hold for matrices entrywise.

### A common lamp for the second subgroup

We prove the kernel assertion with independent differences on all the cosets \(h_iH,k_jK\).
By the argument for (7) it gives (11) and also the inclusion for any auxiliary cover of \(F\) by these cosets and finitely many additional points.
Let \(X\in U_G\) be killed by the product of those independent differences.
Keep the \(H\) lamps and replace the \(K\) lamps by a single group \(L\) of independent infinite cyclic lamps on \(G/K\).
Write \(v\) for the lamp at \(K\) and \(u_j\) for the one at \(k_jK\).
The new differences on the second list are \(1-T_j\) with \(T_j W=u_j W v^{-1}\).
They commute with one another and the other differences.
The product still kills \(X\).
In fact, replace one difference at a time.
The product of all the other differences on \(X\) uses no lamps of the old position and is fixed by its old involution.
Thus it belongs to the space of the preimage of \(k_jK\) by the fixed point test.
The new map fixes that whole space, since all the lamps in \(L\) commute and the base lamp commutes with the preimage of \(K\).

Put \(\Gamma=L\rtimes G\), \(B=L\rtimes H\), \(D=L\rtimes K\) and
\[
         \mathcal A=\sum_i h_i U_B,\qquad \mathcal B=\sum_j k_j U_D .
\]
The proof of (10) gives \(\prod_j(1-T_j)X\in\mathcal A\), since the remaining independent \(H\) lamps act on \(\Gamma/B\).
The space \(\mathcal A\) is stable under both left and right multiplication by \(U_L\), by normality of \(L\).
Write \(R_v\) for right multiplication by \(v\) and \(L_z\) for left multiplication by \(z\).
These actions commute, and all the left coefficients below belong to the commutative \(U_L\).
Therefore
\[
           W=\prod_j(R_v-L_{u_j})X
             =\Big(\prod_j(1-T_j)X\Big)v^n\in\mathcal A .
\]
Set
\[
      d_j=\prod_{\ell\ne j}(u_j-u_\ell),\qquad
      X_j=d_j^{-1}\prod_{\ell\ne j}(R_v-L_{u_\ell})X .
\]
All \(d_j\) are units by the same infinite-order test as for (8).
Lagrange interpolation of the constant polynomial gives \(\sum_j X_j=X\).
Indeed the sum of the interpolating polynomials minus one has degree less than \(n\) and vanishes at all \(u_j\), so the invertible Vandermonde matrix forces every coefficient to vanish.
Moreover
\[
              X_j-u_j X_j v^{-1}=d_j^{-1}W v^{-1}\in\mathcal A .
\]
Apply (8) with target \(\mathcal A\) to this equation, using \(h_i^{-1}u_jh_i\in L\).
Then \(X_j-R(X_j)\) is fixed by \(T_j\).
Even in \(U_\Gamma\) this fixed point condition implies membership in \(k_j U_D\).
On group elements projecting outside \(k_jK\) the orbit under \(T_j\) is infinite, since every step adds the same nonzero difference of two infinite cyclic lamps.
A fixed square-summable vector consequently vanishes on each such orbit.
Apply this to the bounded right cutoffs of the fixed element and pass to the measure limit.
Thus \(X=A_1+B_1\) for \(A_1\in\mathcal A\), \(B_1\in\mathcal B\).
This step allows lamp coefficients on both sides.

### Removing the extra group

Now work in \(\Gamma'=(L^{(1)}\oplus L^{(2)})\rtimes G\), with two copies of \(L\) and their swapping automorphism \(\sigma\).
Let \(p:\Gamma'\longrightarrow G\) be projection.
Use subscripts \(1,2\) for the two copies of the preceding decomposition.
Since \(\sigma\) fixes \(X\), we have
\[
        A_1-A_2=B_2-B_1\in
                \sum_i h_i U_{p^{-1}(H)}\ \cap\
                \sum_j k_j U_{p^{-1}(K)} .
\]
Let \(f_s(H\cap K)\) be the distinct nonempty \(h_iH\cap k_jK\), taking \(f_s\in G\).
Each corresponding intersection in \(\Gamma'\) equals \(f_s p^{-1}(H\cap K)\).
When there is a nonempty intersection all the intersections have the same right stabilizer, so [C1931 (2)](Yin_C_A1931_v1.md#commensurate-directions) puts \(A_1-A_2\) in
\[
                    \mathcal C=\sum_s f_s U_{p^{-1}(H\cap K)} .
\]
For an empty intersection use [C1928 (2)](Yin_C_A1928_v1.md#statement) and \(\mathcal C=0\).

Take the retraction \(R_{\mathcal C}\) of (8) for these representatives, or zero when there is no representative.
It commutes with \(\sigma\).
Indeed the swap preserves the conditioning subgroup and fixes the representatives.
It extends to the auxiliary infinite cyclic lamps in the retraction by permuting the coset coordinates, fixing the base lamp.
The conditional expectation intertwines that automorphism by Fourier restriction, so the normalized positive matrix intertwines it by uniqueness in C1926.
The remaining formulas for the retraction then commute with the swap.
By translation covariance and (9),
\[
         A_1-R_{\mathcal C}(A_1)= A_2-R_{\mathcal C}(A_2)
                    \in U_{L^{(1)}\rtimes G}\cap U_{L^{(2)}\rtimes G}=U_G .
\]
The final equality follows by bounded right cutoffs and Fourier restriction.
Call this element \(A_0\).
Since \(\mathcal C\) lies in both sums, \(A_0\) belongs to the first sum over \(p^{-1}(H)\) and \(X-A_0\) belongs to the second over \(p^{-1}(K)\).
Intersecting these sums with \(U_G\) and applying C1931 (2) to each one with the additional singleton list \(G\) gives
\[
                 A_0\in\sum_i h_i U_H,\qquad X-A_0\in\sum_j k_j U_K .
\]
Indeed the actual intersections are the \(h_i H\) and the \(k_j K\), respectively.
This proves the kernel assertion, since the reverse inclusion follows from the individual fixed point tests.

### Exact relations with more than two directions

Take a finite family of left cosets \(D_s\) and a relation \(\sum_s x_s=0\) with \(x_s\in V(D_s)\).
Suppose the family admits an ordering such that, for each \(s\), the infinite \(D_s\cap D_t\) with \(t>s\) have at most two commensurability classes of right stabilizers.
This condition can instead be checked with left stabilizers at any particular step, by taking adjoints there.
Then there exist
\[
           z_{st}\in V(D_s\cap D_t),\qquad z_{st}=-z_{ts},
             \qquad x_s=\sum_{t\ne s}z_{st}.                           \tag{12}
\]
Indeed at the first step \(x_1\) belongs both to \(V(D_1)\) and to \(\sum_{t>1} V(D_t)\).
By (11) for these two lists it is a sum of the \(z_{1t}\).
Replacing each \(x_t\) by \(x_t+z_{1t}\) gives a relation on the remaining positions.
Induction now proves (12), with the last coefficient zero at the last step.
For three terms no hypothesis is needed.
For four terms it suffices that some position have one finite or empty intersection with another position, or that two infinite intersections at one position have commensurate right or commensurate left stabilizers.

Given two representations of \(X\), apply (12) to their concatenation with the second representation negated.
Summing (12) over the first list cancels the internal terms and leaves a representation on the actual intersections across the lists.
This applies to arbitrarily many directions even if the complete set of cross intersections has more than two commensurability classes.
For example it suffices that every subfamily contain a member meeting at most two other members of that subfamily in infinite sets.
For several exact lists one can combine two at a time whenever the same condition holds at each successive combination.

For the [pair of lists in C1930](Yin_C_A1930_v1.md#one-class-or-one-pair-suffices) the common positive operator therefore has such an expansion under either the condition of (11) on the cross intersections or the elimination condition of (12) on all positions.
For [C763 (5)](Yin_C_A0763_v1.md#eliminating-the-coefficients-on-one-subgroup) the same two-list argument applies to one output coset against the other output cosets with arbitrary affiliated inputs whenever its infinite intersections have at most two commensurability classes of left stabilizers.
In that application the previous square-summable splitting already works for the square-summable inputs.
The extension concerns the unbounded coefficients and supplies no group-ring kernel generators, rationality of the resulting coefficients or logarithmic bound on them.

The general mixed kernel is still open here for three mutually noncommensurate subgroups.
For instance, take three cosets with independent lamps and \(X\) killed by all three differences in product.
Equation (3) decomposes \(\delta_3X\) over the preimages of the first two cosets in \(L_3\rtimes G\).
To repeat the argument for (3) one would need a retraction with (8) and (9) onto that sum, now with different right stabilizers.
The construction of (8) uses the single subgroup \(B\) for the conditioning algebra and all Vandermonde columns.
It gives no such retraction for that mixed sum.
Neither (11) nor (12) gives the uniform same-scale comparisons of C1931 for the new directions.

## Current assessment

[Selected decision](#decision-reviewed-two-directions)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-26T09:47 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two classes of right or left stabilizers, the mixed difference kernels, the auxiliary cover, the retraction and exact cancellation. |
| argument | [Argument](#argument) | All arguments (1)–(12), including the replacements of lamps, the change to two copies, elimination order and limits of the method. |
| dependency | [C1926](Yin_C_A1926_v1.md#decision-reviewed-conditional-product) | Conditional normalization with exact covariance and intersection property. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#decision-reviewed-subgroup-division-criterion) | Actual inclusions of subgroup affiliated algebras and spectral laws. |
| dependency | [C1928](Yin_C_A1928_v1.md#decision-reviewed-finite-common-support) | Independent lamps and empty tuple removal, finite common part and Fourier restriction. |
| dependency | [C1931](Yin_C_A1931_v1.md#decision-reviewed-common-direction) | Vandermonde inversion, mixed kernel and expansion on cosets of one subgroup. |
| dependency | [C1129](Yin_C_A1129_v1.md#decision-reviewed-triangular-tests) | Finite coset covering lemma. |
| dependency | [C581](Yin_C_A0581_v1.md#decision-reviewed-coset-sums) | Affiliated expansions at finite index. |
| dependency | [FK86](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) | Completeness in the finite trace measure topology and continuity of operations. |
| support | [C1930](Yin_C_A1930_v1.md#one-class-or-one-pair-suffices) | The positive congruence as motivation for the two lists. |
| support | [C763](Yin_C_A0763_v1.md#eliminating-the-coefficients-on-one-subgroup) | Comparison with the earlier coefficient splitting. |

### Decision reviewed-two-directions

| Field | Value |
| --- | --- |
| date | 2026-12-26T09:54 |
| status | proved |
| reason | I accept the equality in measure for two commensurability classes of the actual infinite intersections, the retractions, mixed kernels and exact elimination rule. These conclusions do not include the quantitative bound for two distinct directions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two classes of right or left stabilizers, the mixed difference kernels, the auxiliary cover, the retraction and exact cancellation. |
| argument | [Argument](#argument) | All arguments (1)–(12), including the replacements of lamps, the change to two copies, elimination order and limits of the method. |
| dependency | [C1926](Yin_C_A1926_v1.md#decision-reviewed-conditional-product) | Conditional normalization with exact covariance and intersection property. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#decision-reviewed-subgroup-division-criterion) | Actual inclusions of subgroup affiliated algebras and spectral laws. |
| dependency | [C1928](Yin_C_A1928_v1.md#decision-reviewed-finite-common-support) | Independent lamps and empty tuple removal, finite common part and Fourier restriction. |
| dependency | [C1931](Yin_C_A1931_v1.md#decision-reviewed-common-direction) | Vandermonde inversion, mixed kernel and expansion on cosets of one subgroup. |
| dependency | [C1129](Yin_C_A1129_v1.md#decision-reviewed-triangular-tests) | Finite coset covering lemma. |
| dependency | [C581](Yin_C_A0581_v1.md#decision-reviewed-coset-sums) | Affiliated expansions at finite index. |
| dependency | [FK86](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) | Completeness in the finite trace measure topology and continuity of operations. |
| support | [C1930](Yin_C_A1930_v1.md#one-class-or-one-pair-suffices) | The positive congruence as motivation for the two lists. |
| support | [C763](Yin_C_A0763_v1.md#eliminating-the-coefficients-on-one-subgroup) | Comparison with the earlier coefficient splitting. |
| review | [R1901](../audits/reviews/Yin_R_A1901_v1.md#finding) | Independent verification of all assertions, with the supporting comparison and source scopes. |

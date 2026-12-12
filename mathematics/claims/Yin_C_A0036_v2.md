---
author: Yin
---

# Central roots and conjugation in torsion-free finite extensions

## Statement

For a discrete group \(G\) let \(M_G=\mathcal N(G)\) in its left regular representation, \(U_G=L^0(M_G)\) and \(D_G=\operatorname{Div}_{U_G}(\mathbb CG)\), the [division closure in the actual affiliated algebra](../audits/literature/JZLA20/Yin_U001.md#rank-and-closures).
Sums and products in \(U_G\) use affiliated closures.
For a matrix with \(n\) inputs write \(\nu_G\) for the trace of the kernel projection with the canonical group trace \(\tau_G\) and \(\operatorname{Tr}_n(I_n)=n\).
Complex strong Atiyah for a torsion-free \(G\) means integer \(\nu_G\) for all finite rectangular matrices over \(\mathbb CG\), as in [A0001](../tasks/Yin_T_A0001_v1.md#contract).

We use [property \(P(G)\) of C399 v2](Yin_C_A0399_v2.md#ranks-and-filtrations), which requires torsion-freeness, complex strong Atiyah and agreement of the subspace filtrations for every subgroup of \(G\).
In particular, by the [filtration comparison](Yin_C_A0399_v1.md#equivalent-forms-of-agreement),
\[
                         D_G\cap U_I=D_I\qquad (I\le G).         \tag{1}
\]
A subgroup is almost malnormal if its intersection with each conjugate by an element outside the subgroup is finite.
There is no countability assumption.

### The central root problem

The following two universal assertions are equivalent.

1. For every torsion-free \(L\) with a finite-index subgroup \(K\) satisfying complex strong Atiyah, \(L\) satisfies complex strong Atiyah.
2. Suppose \(H\) is torsion-free with complex strong Atiyah and \(h\) is a central element of infinite order such that \(H/\langle h\rangle\) is torsion-free.
   For every prime \(p\) there is no \(x\in D_H\) with \(x^p=h\).

More precisely, fix a prime \(p\) and suppose \(K\lhd L\), \(L\) is torsion-free, \(K\) satisfies complex strong Atiyah and \(\varphi:L\to\mathbb Z/p\mathbb Z\) is onto with kernel \(K\).
Take \(t\in L\) with \(\varphi(t)=1\).
In \(L\times\mathbb Z\) put \(z=(e,1)\), \(h=z^p\), and
\[
              H=\{(\ell,n):\varphi(\ell)=n\bmod p\}.
\]
We identify \(L\) with \(L\times\{0\}\).
The data \(H,h\) satisfy the hypotheses of assertion 2, and
\[
 \begin{aligned}
 L\text{ fails complex strong Atiyah}
   &\ \Longleftrightarrow\ (\exists x\in D_H)\quad x^p=h\\
   &\ \Longleftrightarrow\ (\exists x\in D_K^\times(tz))\quad x^p=h .
 \end{aligned}                                                 \tag{2}
\]
Here \(P(H)\) holds exactly when \(P(K)\) holds.
Local indicability also passes from \(K\) to \(H\).
This equivalence concerns finite extensions of groups satisfying complex strong Atiyah.
It leaves open how to pass from an arbitrary failure of A0001 to such an extension.

### Conjugation by an affiliated unit

For arbitrary \(A,B\le G\) and \(u\in U_G^\times\), suppose
\[
                           u A u^{-1}\subseteq U_B.            \tag{3}
\]
Then there exist \(r\in G\) and a finite-index subgroup \(A_0\le A\) with \(rA_0r^{-1}\le B\).
If \(Z\le B\) is central in \(G\), the image of \(A\) in \(G/Z\) is infinite and \(B/Z\) is almost malnormal in \(G/Z\), then
\[
                  u=d r,\qquad d\in U_B^\times,\qquad
                             r A r^{-1}\le B.                  \tag{4}
\]
If also \(u\in D_G^\times\) and \(D_G\cap U_B=D_B\), then \(d\in D_B^\times\).
These statements require no boundedness of \(u\) or its inverse.

### Finite-index structure

Let \(K\le L\) have finite index \(d\).
If (1) holds for \(G=K\), then it holds for \(G=L\).
Assume in addition that \(L\) is torsion-free and \(K\) satisfies complex strong Atiyah.
For example, the hypotheses hold for a torsion-free finite extension of a group with \(P(K)\).
Write \(\Delta(L)\) for the [subgroup of elements with finite conjugacy class](../audits/literature/KLS17/Yin_U001.md#finite-conjugacy-center-and-finite-normal-subgroup).
Then
\[
                  Z(D_L)=D_{\Delta(L)}^{\,L},\qquad
                  D_L\cong M_s(E),\qquad s\mid d,              \tag{5}
\]
where the superscript means fixed under conjugation by \(L\) and \(E\) is a division ring.
For every \(X\in M_{m,n}(D_L)\) let \(X_E\in M_{ms,ns}(E)\) be its block expansion using this isomorphism.
Then
\[
             \nu_L(X)=\frac{\dim_E\ker X_E}{s}.               \tag{6}
\]
The kernel on the right is a right \(E\)-vector space of columns.
There is a square matrix over \(\mathbb CL\) with nullity \(1/s\), and the set of all finite matrix nullities over \(\mathbb CL\) is exactly \(s^{-1}\mathbb Z_{\ge0}\).
In particular, at a failure with \(d=p\) prime one must have \(s=p\).

### Descent at a prime step

Keep \(K,L,t,p\) as in (2), and suppose \(v\in D_K^\times t\) satisfies \(v^p=1\).
By the [prime-index criterion of v1](Yin_C_A0036_v1.md#decision-prime-index-witness), such a \(v\) exists precisely at a failure over \(L\).
For \(A\le K\) infinite and almost malnormal in \(K\) with \(D_K\cap U_A=D_A\), the following are equivalent.

1. For some \(c\in D_K^\times\), conjugation by \(v\) maps \(cD_Ac^{-1}\) into itself.
2. Some \(g\in Kt\) normalizes \(A\), satisfies \(g^p\in A\), and \(\langle A,g\rangle\) fails complex strong Atiyah.

The equivalence is independent of the choice of \(v\) in this coset.
In particular condition 1 is impossible for infinite cyclic \(A\).

Under the hypotheses on \(H,h,p\) in the [central root problem](#the-central-root-problem), suppose \(x\in D_H\) satisfies \(x^p=h\) and set \(Z=\langle h\rangle\).
If \(Z\le B\le H\), \(B/Z\) is infinite and almost malnormal in \(H/Z\), and \(D_H\cap U_B=D_B\), then for every \(c\in D_H^\times\)
\[
     x(cD_Bc^{-1})x^{-1}\subseteq cD_Bc^{-1}
                  \quad\Longrightarrow\quad c^{-1}xc\in D_B.  \tag{7}
\]
When \(P(H)\) holds, any root is noncentral in \(D_H\).

### Intersections after conjugation

Suppose \(B\le G\) is torsion-free abelian, \(Z\le B\) is central in \(G\) and is trivial or infinite cyclic, and \(B/Z\) is nontrivial, torsion-free and almost malnormal in \(G/Z\).
There is no bound on the rank of \(B/Z\).
For every \(u\in U_G^\times\) outside \(U_B\),
\[
                       uD_Bu^{-1}\cap U_B=D_Z.                \tag{8}
\]
Equivalently, if \(u f u^{-1}\in U_B\) even for one \(f\in D_B\setminus D_Z\), then \(u\in U_B^\times\).

Under these subgroup hypotheses the following conclusion holds in both settings below.
For \(c\in D_G^\times\) set \(a=c^{-1}x c\).
For every pair of integers \(i,j\) distinct modulo \(p\),
\[
            a^iD_Ba^{-i}\cap a^j U_Ba^{-j}=D_Z.              \tag{9}
\]
The same equality holds with \(D_B\) in place of \(U_B\).

* In the central root problem take \(G=H\), \(Z=\langle h\rangle\), \(x^p=h\) in \(D_H\) and \(D_H\cap U_B=D_B\).
  Here \(D_Z=\mathbb C(h)\).
* At the original prime step take \(G=L\), \(Z=\{e\}\), \(x=v\) as above and \(D_L\cap U_B=D_B\).
  Here \(D_Z=\mathbb C\), and the transfer of (1) gives the needed subgroup intersection under \(P(K)\).

The requirement that \(B\) itself be abelian is retained, including in the case of the central quotient.

### Obstruction to transporting a whole example

Suppose A0001 fails, and choose a group \(J\) as in [C248 v2, part 2](Yin_C_A0248_v2.md#statement) with unital matrix units of every size in \(D_{\mathbb Q}(J)=\operatorname{Div}_{U_J}(\mathbb QJ)\).
For a torsion-free \(L\) with a finite-index subgroup satisfying complex strong Atiyah, there is no unital ring homomorphism
\[
                         D_{\mathbb Q}(J)\longrightarrow M_m(D_L)
                        \qquad(m\ge1).
\]
In particular \(J\) cannot embed in \(L\).
This leaves open transformations that use only one witness.

## Argument

### Subgroup and rank conventions

The [subgroup inclusion](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) for \(I\le G\) comes from copies of the left regular representation of \(I\) on the right cosets.
It preserves the trace, affiliated operations and kernel projections, reflects units and identifies \(D_I\) with a subring of \(D_G\).
It follows that complex strong Atiyah passes to subgroups.
We use
\[
                           U_I\cap U_J=U_{I\cap J}
\]
from [C158 v3, equation (3)](Yin_C_A0158_v3.md#subgroup-and-cyclic-coordinates).
In particular \(G\cap U_I=I\) by Fourier support.
For torsion-free groups the rank hypothesis is equivalent to division of \(D_G\) by [Lück and Linnell, Theorem 2.3(3), printed p. 42](../literature/pdf/LL18--journal.pdf#page=11), with coefficient field \(\mathbb C\).
For a right convolution convention, taking the adjoint of each component and writing the result as a row turns \(X\xi\) into \(\xi^*X^*\).
The antiunitary \(\xi(g)\mapsto\overline{\xi(g^{-1})}\) fixes \(\delta_e\), so this conversion preserves the kernel trace and the number of inputs.

### A cyclic lift of the prime step

The map \((\ell,n)\mapsto n-\varphi(\ell)\bmod p\) has kernel \(H\) and sends \(z\) to \(1\).
The second coordinate gives \(H=K\rtimes\langle tz\rangle\).
Thus the [extension theorem of C399 v3](Yin_C_A0399_v3.md#decision-reviewed-relative-graph-quotients) applies with torsion-free kernel \(K\) of integral ranks and quotient \(\mathbb Z\), which lies in both initial classes there.
Conclusion 1 gives complex strong Atiyah for \(H\), so conclusion 2 now gives \(P(H)\) exactly when \(P(K)\) holds.
If \(K\) is locally indicable, every nontrivial finitely generated subgroup of \(H\) either has nonzero image in \(\mathbb Z\) or is a subgroup of \(K\), and in both cases maps onto \(\mathbb Z\).

The first coordinate on \(H\) surjects onto \(L\) since any representative of \(\varphi(\ell)\) serves as the second coordinate.
Its kernel is \(\langle h\rangle\).
The element \(h\) is central of infinite order.
In any group satisfying the hypotheses of assertion 2, a group element \(r\) with \(r^p=h\) would map to a torsion element of \(H/\langle h\rangle\).
It would thus be a power of \(h\), impossible since \(h\) has infinite order.

Complex strong Atiyah for \(L\times\mathbb Z\) is equivalent to that for \(L\), by restriction and the same infinite cyclic extension theorem.
For \(H\lhd L\times\mathbb Z\) the lift \(z\) centralizes \(U_H\).
The [ordered norm equation of v1](Yin_C_A0036_v1.md#a-one-dimensional-module-at-a-prime-index-failure) therefore reduces to \(x^p=h\).
It has a solution in \(D_H\) exactly when the larger group fails complex strong Atiyah.
In case of failure for \(L\), v1 also gives \(v\in D_K^\times t\) with \(v^p=1\).
Since \(z\) commutes with \(U_L\), \(x=vz\in D_K^\times(tz)\subset D_H\) satisfies \(x^p=h\).
This proves (2).

To deduce assertion 1 from assertion 2, take the normal core of the given finite-index subgroup.
It has finite index and inherits complex strong Atiyah.
The [prime-step reduction in v1](Yin_C_A0036_v1.md#finding-the-prime-in-a-finite-extension) turns any failure into a failure as in (2), contradicting assertion 2.
Conversely, for the \(H,h,p\) in assertion 2 put
\[
       J=(H\times\langle s\rangle)/\langle(h^{-1},s^p)\rangle,
                   \qquad \langle s\rangle\cong\mathbb Z.
\]
The defining subgroup is central and intersects both factors trivially, so both embed.
The quotient by \(H\) is cyclic of order \(p\) generated by the image of \(s\).
The quotient by \(\langle s\rangle\) is \(H/\langle h\rangle\), so torsion in \(J\) would lie in its infinite cyclic subgroup \(\langle s\rangle\).
Consequently assertion 1 gives strong Atiyah for \(J\), and v1 with the central lift \(s\) rules out \(x^p=h\).
This proves the universal equivalence.

### Two copies and a bounded transform

Assume (3) and take \(\Omega=G_1*_{B}G_2\), writing subscripts for the two copies.
The [Bass–Serre tree described by Diekert and Weiß, arXiv v3, pp. 25–26](../literature/pdf/DW13--arxiv-v3.pdf#page=26) has edges \(\gamma B\) with endpoints \(\gamma G_1,\gamma G_2\).
The action is by left translation without inversions, so stabilizers are the corresponding conjugate subgroups.
In particular \(G_1\cap G_2=B\), by taking the stabilizer of the edge \(B\).

The two inclusions in \(U_\Omega\) agree on \(U_B\), so \(y=u_1^{-1}u_2\) obeys \(a_1 y=y a_2\) for each \(a\in A\).
As \(a_1,a_2\) are unitary, \(a_2^*y^*ya_2=y^*y\).
Functional calculus gives
\[
                w=y(1+y^*y)^{-1/2}\in M_\Omega,\qquad
                              a_1 w a_2^{-1}=w.
\]
The bounded transform is applied after comparing the copies, when both intertwining actions are unitary.
The Fourier vector \(w\delta_e\) is nonzero and square summable, with constant coefficients on each orbit \(\{a_1\gamma a_2^{-1}:a\in A\}\).
At a nonzero coefficient the stabilizer \(A_0\) therefore has finite index in \(A\).
For \(a\in A_0\) we have \(a_1=\gamma a_2\gamma^{-1}\).
Hence the first copy of \(A_0\) fixes \(G_1\) and \(\gamma G_2\).
These vertices have different types.
Their connecting path has a first edge \(s_1B\) for some \(s\in G\), so \(A_0\le s B s^{-1}\).
Take \(r=s^{-1}\).

For (4) put \(C=rA_0r^{-1}\le B\) and \(u'=ur^{-1}\).
The image of \(C\) in \(G/Z\) is infinite by finite index and centrality of \(Z\).
Now \(u' C (u')^{-1}\subseteq U_B\), and the copies of \(C\) agree.
For each nonzero Fourier coefficient at \(\gamma\) of the bounded transform of \((u'_1)^{-1}u'_2\), the preceding argument gives a finite-index subgroup \(C_0\le C\) centralizing \(\gamma\).
Thus \(C_0\) fixes both edges \(B\) and \(\gamma B\).

The copies of \(Z\) agree and are central in \(\Omega\), since the two vertex groups generate it.
If those edges differed, the path between their midpoints would give two distinct adjacent edges fixed by \(C_0\).
At their common vertex the two stabilizers, up to simultaneous conjugation in \(\Omega\), are \(B\) and \(s_i B s_i^{-1}\) for some \(s\notin B\).
By almost malnormality their intersection has finite image modulo \(Z\).
This contradicts the infinite image of \(C_0\), so \(\gamma\in B\).

The subgroup expectation therefore fixes the bounded transform.
Recovering the affiliated operator by \(w\mapsto w(1-w^*w)^{-1/2}\) gives \((u'_1)^{-1}u'_2\in U_B^\times\).
It follows that \(u'_2\in U_{G_1}\cap U_{G_2}=U_B\).
Thus \(d=u'\in U_B^\times\) by reflection of invertibility, and \(rAr^{-1}\subseteq G\cap U_B=B\) by (3).
Under the extra rational assumptions, \(d=ur^{-1}\) and its inverse lie in \(D_G\cap U_B=D_B\).
This proves (4) without a rank hypothesis on the double.

### Coset coefficients and the center

For a finite-index inclusion \(K\le L\), let \(r_1,\ldots,r_d\), with \(r_1=e\), represent the left cosets.
In the representation on \(\bigoplus_i r_i\ell^2(K)\) an affiliated \(y\in U_L\) acts by a matrix over \(U_K\).
Its first column \((y_i)\) gives the unique expression \(y=\sum_i r_i y_i\) by the [finite-index calculation of L73](../ledger/Yin_L_A0073_v1.md#the-finite-index-coefficient-matrices).
Indeed a zero first column implies that the kernel projection contains the identity summand, and right translations then put every summand in the kernel.
For \(y\in D_L\) the whole matrix has entries in \(D_K\), also by L73.
That calculation uses inverse matrices of injective group-ring pencils over \(K\), whose entries belong to \(D_K\) by scalar elimination on the positive Gram matrix.
It requires neither normality of \(K\) nor division of \(D_K\).

Let \(I\le L\).
Choose representatives for \(I/(I\cap K)\) and extend them to the above list, since different cosets of \(I\cap K\) in \(I\) give different cosets of \(K\) in \(L\).
For \(y\in D_L\cap U_I\) its expansion in \(I\) over \(U_{I\cap K}\), padded by zeros, has the same coefficients by uniqueness.
These belong to \(D_K\cap U_{I\cap K}=D_{I\cap K}\) by (1) for \(K\).
Hence \(y\in D_I\), giving (1) for \(L\) since the reverse inclusion always holds.

Now assume \(L\) torsion-free and \(K\) satisfies complex strong Atiyah.
The normal core of \(K\) has finite index in \(L\), is torsion-free and has division closure a division ring by restriction and the division criterion.
Thus \(D_L\) is semisimple Artinian by [Lück and Linnell, Lemma 2.9, printed p. 46](../literature/pdf/LL18--journal.pdf#page=15), with the [normality and coefficient hypotheses of the source inspection](../audits/literature/LL18/Yin_U001.md#finite-index-closure).

For any torsion-free group \(G\), \(\Delta(G)\) is torsion-free abelian.
Indeed the centralizers of finitely many elements in \(\Delta(G)\) have finite-index intersection, which proves closure under products and shows that each finitely generated \(V\le\Delta(G)\) has center of finite index \(n\).
As in the [determinant argument of L71](../ledger/Yin_L_A0071_v1.md#central-fourier-coefficients-and-finite-index), represent \(V\) by left multiplication on the rank \(n\) free module over \(\mathbb C Z(V)\).
The determinant kills commutators and takes each central \(b\) to \(b^n\).
For \(a\in[V,V]\), \(a^n\) is central, so \(a^{n^2}=1\).
Torsion-freeness makes \(V\) abelian.

If \(y\in Z(D_G)\), its bounded transform commutes with every group unitary.
The Fourier coefficients of that transform are constant on conjugacy classes, hence vanish on infinite conjugacy classes by square summability.
As in the two-copy argument, this puts \(y\) in \(U_{\Delta(G)}\).
Under (1) we obtain \(y\in D_{\Delta(G)}\).
Conversely an element of \(D_{\Delta(G)}\) fixed by \(G\) commutes with the group ring and hence also with its division closure by the inverse rule.
This proves the center formula in (5).

For any torsion-free abelian group \(B\), \(D_B\) is the field of fractions of \(\mathbb CB\).
A nonzero polynomial is supported on a finitely generated free abelian subgroup and becomes a nonzero Laurent polynomial on its dual torus.
Its zero set is Haar null by successive one-variable root counts and Fubini, so it is an affiliated unit.
The resulting fraction field is closed under the required inverses and is generated by them.
In particular \(D_{\Delta(L)}\) is a field.
Thus \(Z(D_L)\) has no nontrivial idempotent and the semisimple Artinian \(D_L\) has a single simple block \(M_s(E)\), as in the [block analysis of v1](Yin_C_A0036_v1.md#a-one-dimensional-module-at-a-prime-index-failure).

### The exact denominator

Use the original \(K\), even if it is not normal.
The coset expansion identifies \(D_L\) with a right \(D_K\)-space of dimension \(d\).
In \(D_L=M_s(E)\) let \(e_{ij}\) denote the matrix units.
The right ideals \(e_{ii}D_L\) sum directly to \(D_L\) and are isomorphic by left multiplication by the appropriate \(e_{ji}\).
These isomorphisms are right \(D_K\)-linear, so each such ideal has right \(D_K\)-dimension \(d/s\), proving \(s\mid d\).

For \(X\) as in (6) put \(q=\dim_E\ker X_E\).
Identifying \(D_L^n\) with \(M_{ns,s}(E)\), the kernel over \(D_L\) consists of the matrices whose \(s\) columns all lie in \(\ker X_E\).
A right \(E\)-basis of that kernel identifies this right \(D_L\)-module with \(M_{q,s}(E)\), the direct sum of \(q\) copies of \(e_{11}D_L\).
Thus its right \(D_K\)-dimension is \(qd/s\).
In coset coordinates, the matrix over \(D_K\) has this same nullity after passage to \(U_K\), by elimination over the division ring \(D_K\).
The basis changes are invertible affiliated matrices and preserve ranks by the product inequality in both directions.
For the same coset matrix the kernel trace is \(d\,\nu_L(X)\) by the [trace comparison of v1](Yin_C_A0036_v1.md#restriction-to-a-subgroup-and-the-actual-crossed-product).
This proves (6).

In particular \(1-e_{11}\) has nullity \(1/s\).
Use the [Schur realization of C12](Yin_C_A0012_v1.md#rational-expressions-and-explicit-polynomial-schur-realizations) with constant group-ring coefficients, taking a finite rational expression for \(1-e_{11}\) whose inverse gates are defined in \(U_L\).
It gives \(1-e_{11}=A-BQ^{-1}C\) with all four blocks over \(\mathbb CL\) and \(Q\) an affiliated unit.
The square block matrix with first row \((A,B)\) and second row \((C,Q)\) reduces by invertible block operations to \(\operatorname{diag}(1-e_{11},Q)\) and has nullity \(1/s\).
Consequently the possible nullities over all finite group-ring matrices are exactly \(s^{-1}\mathbb Z_{\ge0}\), by direct sums and an invertible matrix for zero.
At index \(p\) a failure forces \(s\ne1\) and hence \(s=p\).

### Which witnesses descend

Suppose \(v\) preserves \(cD_Ac^{-1}\) as in condition 1 at the prime step.
Replace \(v\) by \(c^{-1}vc\), which still lies in \(D_K^\times t\) because \(t\) normalizes \(D_K\).
The resulting conjugation preserves \(D_A\) with equality by periodicity.
Writing \(v=ut\), apply (4) in \(K\) to \(u\) with source \(t A t^{-1}\), target \(A\) and trivial central subgroup.
We get \(v=d g\) with \(d\in D_A^\times\), \(g\in Kt\) and \(gD_Ag^{-1}=D_A\).
Intersecting with \(K\) gives \(gAg^{-1}=A\).
Since \(g\) normalizes \(D_A\), expanding \((dg)^p=1\) puts \(g^p\) in \(K\cap D_A=A\).
Thus \(A\) has index \(p\) in \(\langle A,g\rangle\).
The subgroup \(A\) inherits complex strong Atiyah from \(K\), and v1 with the witness \(dg\in D_A^\times g\) gives condition 2.

Conversely, v1 applied to that smaller extension gives \(w\in D_A^\times g\) of order \(p\).
On the complex vector space \(D_K\) put \(T(b)=v b w^{-1}\).
This is a linear endomorphism since \(v,w\) lie in \(D_K^\times t\), and \(T^p=I\).
For a primitive \(p\)-th root of unity \(\zeta\) the \(p\) elements
\[
               c_j=p^{-1}\sum_{i=0}^{p-1}\zeta^{-ji}T^i(1),
                                  \qquad 0\le j<p,
\]
sum to one and satisfy \(T(c_j)=\zeta^j c_j\) by cyclic reindexing.
Choose any nonzero \(c_j=c\), a unit of \(D_K\).
Then \(v=\zeta^j c w c^{-1}\).
Since \(w\) normalizes \(D_A\), this proves condition 1.
The argument applies to each \(v\) in the prescribed grade.
When \(A\) is infinite cyclic, \(\langle A,g\rangle\) is torsion-free and an extension of a free group by a finite group, so [Lück and Linnell, Theorem 2.3(4)](../literature/pdf/LL18--journal.pdf#page=11) excludes condition 2.

### Intersections over an abelian subgroup

We prove (8).
Let \(f\in D_B\setminus D_Z\) and suppose \(u f u^{-1}\in U_B\).
Use the same double \(\Omega=G_1*_{B}G_2\) and put \(y=u_1^{-1}u_2\).
This time \(fy=yf\), since both copies agree on \(f\) and its conjugate.
Here \(f\) is normal but can be unbounded.

We recall the finite tracial case of the [Fuglede–Putnam theorem for locally measurable operators, Ber, Chilin, Sukochev and Zanin, arXiv v1, Theorem 3 and Corollary 4, p. 2](../literature/pdf/BCSZ18--arxiv-v1.pdf#page=2).
Every affiliated operator here is measurable because the trace is finite.
For the needed conclusion \(f^*y=yf^*\) we include a direct proof.
Let \(q\in M_2(M_\Omega)\) be the graph projection of \(y\).
In the affiliated module its range consists of the columns \((b,yb)^{\mathsf T}\), \(b\in U_\Omega\).
Indeed the [graph formula](Yin_C_A0399_v1.md#equivalent-forms-of-agreement) is
\[
           q=\binom{1}{y}R\begin{pmatrix}1&y^*\end{pmatrix},
                          \qquad R=(1+y^*y)^{-1}.
\]
It is a selfadjoint idempotent and fixes every such column.
Put \(F=\operatorname{diag}(f,f)\).
The relation \(fy=yf\) gives \((1-q)Fq=0\).

For \(e_n=\mathbf 1_{[0,n]}(|f|)\) consider \(y_n=e_n y e_n\) in the affiliated algebra of the corner \(e_n M_\Omega e_n\).
It commutes with the bounded normal \(f_n=e_n f\) since \(e_n\) commutes with \(f\).
The graph projection of \(y_n\) is invariant under \(\operatorname{diag}(f_n,f_n)\) by the same module calculation.
In a finite von Neumann algebra with a faithful tracial state every invariant projection for a bounded normal operator reduces it.
Indeed in the upper triangular form \(\left(\begin{smallmatrix}a&b\\0&c\end{smallmatrix}\right)\), normality gives \(aa^*+bb^*=a^*a\), so faithfulness of the trace gives \(b=0\).
Applying the adjoint diagonal to the graph column with first entry \(e_n\) gives \(f_n^* y_n=y_n f_n^*\).
Hence \(e_n(f^*y-yf^*)e_n=0\).
Writing the full difference as its left multiple by \(1-e_n\) plus the remaining part with right factor \(1-e_n\) bounds its rank by \(2\tau_\Omega(1-e_n)\to0\).
Thus \(f^*y=yf^*\), giving \((1-q)F^*q=0\) as well.
Taking adjoints now shows \(qF=Fq\).
In particular every entry \(w\) of \(q\) is bounded and commutes with \(f\).

The adjacent-edge argument used for (4) shows that \(B\cap\gamma B\gamma^{-1}\) has finite image modulo \(Z\) whenever \(\gamma\in\Omega\setminus B\).
Since \(B/Z\) is torsion-free and \(Z\) central in \(\Omega\), this means
\[
                          B\cap\gamma B\gamma^{-1}=Z.         \tag{10}
\]
Choose a finitely generated subgroup \(B_0\le B\) containing \(Z\) and all the labels in a fraction \(f=P/Q\) with \(P,Q\in\mathbb CB\), \(Q\ne0\).
The quotient \(B_0/Z\) is finitely generated free abelian, say of rank \(r\).
Since \(B\) is abelian, lifts \(b_1,\ldots,b_r\) of a basis identify \(B_0\) with \(Z\times\mathbb Z^r\).
Indeed they commute and any product of their powers in \(Z\) must have all exponents zero.
In particular \(r>0\), since \(f\notin D_Z\).
Write \(b^\alpha=b_1^{\alpha_1}\cdots b_r^{\alpha_r}\).

Clearing both denominators in \(fw=wf\) gives \(PwQ=QwP\).
On \(w\delta_e\) the resulting identity acts by left and right translations, separately on each double coset \(B_0\gamma B_0\).
For \(\gamma\notin B\) there is a bijection
\[
        Z\times\mathbb Z^r\times\mathbb Z^r
                 \longrightarrow B_0\gamma B_0,\qquad
         (z,\alpha,\beta)\longmapsto z b^\alpha\gamma b^\beta .
\]
Surjectivity uses centrality of \(Z\).
Equality of two words forces the difference of the right exponents to be zero by (10), then equality of the other coordinates in \(B_0\).
Left and right multiplication by \(Z\) give the same translations in the first coordinate, while left and right multiplication by \(b_k\) translate the two independent copies of \(\mathbb Z^r\).

After Fourier transformation the corresponding component of \(w\delta_e\) is annihilated by
\[
                P(\lambda,\xi)Q(\lambda,\eta)
                    -Q(\lambda,\xi)P(\lambda,\eta),
\]
where \(\lambda\) denotes the central coordinate, absent for trivial \(Z\), and \(\xi,\eta\) are the two \(r\)-tuples of torus coordinates.
This Laurent polynomial is nonzero.
Otherwise comparing the coefficient of an \(\eta\)-monomial with nonzero coefficient in \(Q\) gives \(P/Q\in D_Z\).
Its zero set is Haar null, so the component vanishes.
The double cosets in question partition \(\Omega\setminus B\), including when \(B\) is infinitely generated.

Every entry of \(q\) consequently has Fourier support in \(B\), hence belongs to \(M_B\).
From the first column, \(y=(yR)R^{-1}\) lies in \(U_B\).
The two copies again give \(u\in U_B\).
This proves (8) because \(D_Z\) is central in \(U_G\) and contained in \(D_B\).

### Powers and rational conjugates

For the data of (7), write \(a=c^{-1}xc\), so \(a^p=h\).
The inclusion in (7) gives \(aBa^{-1}\subseteq U_B\).
Apply (4) to \(a\) with source and target \(B\).
Then \(a=d r\), \(d\in D_B^\times\), and \(rBr^{-1}\le B\).
The latter subgroup has infinite image modulo \(Z\), so almost malnormality forces \(r\in B\), proving (7).
Using the quotient by \(Z\) matters because every infinite almost malnormal subgroup in a group with infinite center is the entire group.
Indeed elements of the center normalize that subgroup, which must therefore contain the center, forcing every conjugate to intersect it infinitely.

No \(p\)-th root of \(h\) lies in \(D_C\) for any abelian \(C\le H\) containing \(h\).
It would belong to the fraction field of the group ring of a finitely generated free abelian subgroup containing \(h\).
In Laurent coordinates the least exponent in each variable adds under products, by nonvanishing of the product of the two leading coefficients over the other variables.
Extending by differences to fractions, \(x^p=h\) would make every coordinate of the exponent vector of \(h\) divisible by \(p\).
This would give a group root, already excluded.
Under \(P(H)\), formula (5) with \(K=L=H\) gives \(Z(D_H)\subseteq D_{\Delta(H)}\).
Taking \(C=\Delta(H)\) excludes a central root.

For (9), in the central case \(a^p=h\) still holds after any \(D_H^\times\)-conjugation.
If \(k\) is prime to \(p\) and \(a^k\in U_B\), the assumed intersection puts \(a^k\) in \(D_B\).
Choose integers \(m,n\) with \(km+pn=1\).
Then \(a=(a^k)^m h^n\in D_B\), contrary to the abelian root exclusion.

In the original prime step, \(v\) is nonscalar since it belongs to \(D_K^\times t\) and the cosets are independent over \(D_K\).
Every \(a=c^{-1}vc\) for \(c\in D_L^\times\) is likewise nonscalar.
If \(p\nmid k\), \(a^k\) cannot be scalar since \(a^p=1\) and \(km+pn=1\) would give \(a=(a^k)^m\).
If \(a^k\in U_B\), it belongs to the field \(D_B\) by \(D_L\cap U_B=D_B\).
In that field every \(p\)-th root of unity is scalar, by factorization over \(\mathbb C\), a contradiction.
This uses the field intersection since \(U_B\) itself can have nonscalar \(p\)-th roots of unity.
We have made no assumption on the grade after conjugation by a general \(c\in D_L^\times\).

Thus \(a^{i-j}\notin U_B\) in both settings.
Conjugate the intersection in (9) by \(a^{-j}\) and apply (8) to \(u=a^{i-j}\).
Since \(D_Z\) is central, conjugating back gives (9).
Replacing \(U_B\) by \(D_B\) leaves the intersection unchanged because it still contains \(D_Z\).

### Why the conditional examples cannot be transferred intact

Let \(K\le L\) have index \(d\) with \(L\) torsion-free and \(K\) satisfying complex strong Atiyah.
We need no assumption on (1).
The [finite-index representation over a division ring](Yin_C_A0382_v2.md#finite-index-descent-does-not-require-normality) embeds \(M_m(D_L)\) unitally in \(M_{md}(D_K)\).
A unital homomorphism from \(D_{\mathbb Q}(J)\) would send a full system of matrix units of size \(md+1\) to such a system in this last ring.
Its diagonal idempotents would split a right \(D_K\)-space of dimension \(md\) into \(md+1\) isomorphic summands, with the off-diagonal matrix units giving the isomorphisms.
Their sum is the whole nonzero space, so they cannot all be zero.
This is impossible by dimension.
An embedding of \(J\) in \(L\) would give a unital inclusion of \(D_{\mathbb Q}(J)\) in \(D_L\) by the actual subgroup inclusions.

There is also a numerical obstruction if the chosen countable set in [C248 v2](Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) includes an irrational number.
The corresponding rational scalar yields a group-ring matrix of that nullity by the same Schur realization as for (6).
Every matrix over \(\mathbb CL\) has nullity in \(d^{-1}\mathbb Z\) by the coset trace comparison, so even this nullity cannot be preserved.

## Comparison and limits

### What the root condition uses

The group \(J\) constructed from \(H\) and \(s\) in the universal equivalence imposes \([s,H]=1\).
The [free adjunction in C377 v9](Yin_C_A0377_v9.md#statement) only identifies the cyclic subgroups in the root case.
Its graph theorem gives no integrality conclusion for the additional quotient by these commutation relations.

For a concrete test, let \(H_0=\mathbb Z^p\rtimes\langle b\rangle\), where \(b\) has infinite order and cyclically permutes the basis \(b_0,\ldots,b_{p-1}\).
This group is locally indicable by projection to the exponent of \(b\) and local indicability of the kernel.
Here \(h_0=b^p\) is central but \(b\) is a noncentral root.
Even \(x=(1+2b_0)b(1+2b_0)^{-1}\) is a root outside \(U_{\langle h_0\rangle}\).
Indeed \(1+2b_0\) has a bounded inverse by the geometric series after factoring \(2b_0\), so \(x\) is nonzero and bounded with Fourier support in \(\mathbb Z^p b\), disjoint from \(\langle h_0\rangle\).
The image of \(b\) in \(H_0/\langle h_0\rangle\) has order \(p\).
Thus the example violates the torsion-free quotient hypothesis while disproving the inference that centrality of the power alone places the root in the cyclic field.

For (2) with \(P(K)\), the new restriction (9) makes it sufficient to force just one intersection larger than \(\mathbb C(h)\) with an eligible abelian subgroup.
The equation \(x^p=h\) gives periodic conjugation but supplies no such intersection in this argument.
Groups with no eligible subgroup need a separate method.
Likewise simplicity in (5) leaves the size \(s\) undetermined.

By [v1](Yin_C_A0036_v1.md#the-rank-and-a-finite-matrix-over-the-group-ring) a root would give a group-ring matrix of nullity \(1/p\) in the corresponding finite extension.
This construction does not produce two nonzero finite group-ring elements with zero product as required by [A0002](../tasks/Yin_T_A0002_v1.md#contract) and the [scalar dichotomy](Yin_C_A0248_v3.md#decision-reviewed-scalar-dichotomy).
For finitely generated \(L\) with a finite-index subgroup satisfying complex strong Atiyah, [L73](../ledger/Yin_L_A0073_v1.md#scope-of-the-transfer) already gives a positive answer to [A0003](../tasks/Yin_T_A0003_v3.md#contract) from regularity of the subgroup division ring.
This remains so in the matrix block alternative in (5).
None of these deductions decides the unrestricted Tasks.

### Source scope and relation to the earlier version

This project deduction by Yin's research agent on 2026-12-12 UTC extends the [prime-index result and its original proof](Yin_C_A0036_v1.md#decision-prime-index-witness).
The earlier argument supplies the first failing prime step, its ordered norm criterion, the trace comparison and the finite matrix witness.
Here we convert that problem to roots of central group elements, compare conjugation in two copies and apply the subgroup intersections to the actual simple block.
The [independent review of v1](../audits/reviews/Yin_R_A0067_v1.md#whole-argument-finding) concerns that earlier version only.

A bounded search on that date considered finite extensions of locally indicable groups, division rings, conjugacy of subgroup rings, one-sided quasi-normalizers and commutation of unbounded normal operators.
[Linnell and Schick, arXiv v5, Theorem 4.60, p. 34](../literature/pdf/LS07--arxiv-v5.pdf#page=34) assume a finite classifying space, enough torsion-free quotients and cohomological completeness in addition to the subgroup rank hypothesis.
[Fang, Gao and Smith, arXiv v1, Section 5, (5.1) and Theorem 5.1, p. 13](../literature/pdf/FGS11--arxiv-v1.pdf#page=13) control Fourier support for a bounded one-sided quasi-normalizer of one group von Neumann algebra inclusion.
In (3) the two subgroups may differ and no bounded module generators for such an inclusion are assumed.
These two comparisons use the cited statements only.
The theorem of Ber, Chilin, Sukochev and Zanin was checked at Theorem 3 and Corollary 4 for attribution.
The finite tracial argument above proves the needed case.
No priority claim is made.

We accept the cited Lück–Linnell inputs with field \(\mathbb C\) at the checked theorem and lemma statements and the [recorded proof inspection for Lemma 2.9](../audits/literature/LL18/Yin_U001.md#finite-index-closure).
For the tree we use the coset and incidence description of Diekert and Weiß, also used in [C399 v2](Yin_C_A0399_v2.md#inputs-and-the-induction), for the single edge graph with injective inclusions of \(B\).
These uses do not claim a new full proof audit of the originals.

## Assessment history

### Decision central-roots-and-intersections

| Field | Value |
| --- | --- |
| date | 2026-12-12T21:51 |
| status | open |
| reason | The candidate argument for the central root equivalence, conjugation restrictions, finite-index structure and limits on transport awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Universal finite-extension equivalence, (2)–(9), descent at a prime step and the obstruction for the conditional C248 examples. |
| argument | [Proof](#argument) | Cyclic lift, two-copy argument, coset coefficients, exact denominator, homogeneous conjugation, graph projection, finite abelian coordinates and obstruction to transport. |
| argument | [Comparison and limits](#comparison-and-limits) | The central quotient and the calibration after relaxing its torsion hypothesis, with the exact scope for the three Tasks. |
| dependency | [Prime-index criterion](Yin_C_A0036_v1.md#decision-prime-index-witness) | The ordered norm, witness in a fixed grade, first failing prime step, trace comparison and matrix realization. |
| dependency | [Subgroup inclusions](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Affiliated inclusions, preservation of ranks and inverses, and reflection of units. |
| dependency | [Affiliated intersection](Yin_C_A0158_v3.md#subgroup-and-cyclic-coordinates) | Equation (3) for the two copies of a group in the amalgam. |
| dependency | [Filtration comparison](Yin_C_A0399_v1.md#decision-reviewed-graph-filtrations) | Agreement implies (1), and the graph formula used for the affiliated commutant. |
| dependency | [Relative filtration theorem](Yin_C_A0399_v3.md#decision-reviewed-relative-graph-quotients) | Conclusions 1 and 2 for the infinite cyclic quotient of the lift and conclusion 1 for a direct product with the infinite cyclic group. |
| dependency | [Diekert and Weiß](../literature/pdf/DW13--arxiv-v3.pdf#page=26) | The Bass–Serre tree of the single edge amalgam, cosets, endpoints and left action, arXiv v3, pp. 25–26. |
| dependency | [Lück and Linnell, Theorem 2.3](../literature/pdf/LL18--journal.pdf#page=11) | Parts (3) and (4) for the actual division criterion and torsion-free extensions of a cyclic group by a finite group. |
| dependency | [Lück and Linnell, Lemma 2.9](../audits/literature/LL18/Yin_U001.md#finite-index-closure) | Semisimple Artinian closure for the normal core of the subgroup of finite index. |
| dependency | [Coset coefficients](../ledger/Yin_L_A0073_v1.md#the-finite-index-coefficient-matrices) | Unique expansion over the affiliated subgroup algebra, with coefficients in the subgroup division closure on rational inputs. |
| dependency | [Finite conjugacy classes](../ledger/Yin_L_A0071_v1.md#central-fourier-coefficients-and-finite-index) | The finite-index center and determinant argument for the abelian subgroup used in (5). |
| dependency | [Schur realization](Yin_C_A0012_v1.md#rational-expressions-and-explicit-polynomial-schur-realizations) | Constant-coefficient realization of a scalar with defined affiliated inverse gates by a group-ring block matrix. |
| dependency | [Conditional matrix units](Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) | Part 2 for a prescribed countable set of nullities and unital matrix units of every size. |
| dependency | [Finite-index representation](Yin_C_A0382_v2.md#finite-index-descent-does-not-require-normality) | Embedding into a matrix ring over a subgroup division ring, without a normality hypothesis. |
| dependency | [Unrestricted equation at finite index](../ledger/Yin_L_A0073_v1.md#scope-of-the-transfer) | Regularity transfer in the finitely generated application to A0003. |
| support | [Ber, Chilin, Sukochev and Zanin](../literature/pdf/BCSZ18--arxiv-v1.pdf#page=2) | Theorem 3 and Corollary 4 for attribution of the normal commutation fact proved in the finite tracial case. |
| support | [Bounded quasi-normalizers](../literature/pdf/FGS11--arxiv-v1.pdf#page=13) | Comparison with Theorem 5.1 and equation (5.1) for one group inclusion. |
| support | [Finite extensions with additional hypotheses](../literature/pdf/LS07--arxiv-v5.pdf#page=34) | Comparison with Theorem 4.60 at the stated subgroup hypotheses. |

### Decision reviewed-central-roots-and-intersections

| Field | Value |
| --- | --- |
| date | 2026-12-12T22:00 |
| status | proved |
| reason | The independent review verifies the universal finite-extension equivalence, the actual coefficient and conjugation arguments, the one-block calculation and the limits of transport. The coset calculation and finite tracial commutation argument are proved at the required scopes independently of the two source notation issues noted in the review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Universal finite-extension equivalence, (2)–(9), descent at a prime step and the obstruction for the conditional C248 examples. |
| argument | [Proof](#argument) | Cyclic lift, two-copy argument, coset coefficients, exact denominator, homogeneous conjugation, graph projection, finite abelian coordinates and obstruction to transport. |
| argument | [Comparison and limits](#comparison-and-limits) | The central quotient and the calibration after relaxing its torsion hypothesis, with the exact scope for the three Tasks. |
| dependency | [Prime-index criterion](Yin_C_A0036_v1.md#decision-prime-index-witness) | The ordered norm, witness in a fixed grade, first failing prime step, trace comparison and matrix realization. |
| dependency | [Subgroup inclusions](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Affiliated inclusions, preservation of ranks and inverses, and reflection of units. |
| dependency | [Affiliated intersection](Yin_C_A0158_v3.md#subgroup-and-cyclic-coordinates) | Equation (3) for the two copies of a group in the amalgam. |
| dependency | [Filtration comparison](Yin_C_A0399_v1.md#decision-reviewed-graph-filtrations) | Agreement implies (1), and the graph formula used for the affiliated commutant. |
| dependency | [Relative filtration theorem](Yin_C_A0399_v3.md#decision-reviewed-relative-graph-quotients) | Conclusions 1 and 2 for the infinite cyclic quotient of the lift and conclusion 1 for a direct product with the infinite cyclic group. |
| dependency | [Diekert and Weiß](../literature/pdf/DW13--arxiv-v3.pdf#page=26) | The Bass–Serre tree of the single edge amalgam, cosets, endpoints and left action, arXiv v3, pp. 25–26. |
| dependency | [Lück and Linnell, Theorem 2.3](../literature/pdf/LL18--journal.pdf#page=11) | Parts (3) and (4) for the actual division criterion and torsion-free extensions of a cyclic group by a finite group. |
| dependency | [Lück and Linnell, Lemma 2.9](../audits/literature/LL18/Yin_U001.md#finite-index-closure) | Semisimple Artinian closure for the normal core of the subgroup of finite index. |
| dependency | [Coset coefficients](../ledger/Yin_L_A0073_v1.md#the-finite-index-coefficient-matrices) | Unique expansion over the affiliated subgroup algebra, with coefficients in the subgroup division closure on rational inputs. |
| dependency | [Finite conjugacy classes](../ledger/Yin_L_A0071_v1.md#central-fourier-coefficients-and-finite-index) | The finite-index center and determinant argument for the abelian subgroup used in (5). |
| dependency | [Schur realization](Yin_C_A0012_v1.md#rational-expressions-and-explicit-polynomial-schur-realizations) | Constant-coefficient realization of a scalar with defined affiliated inverse gates by a group-ring block matrix. |
| dependency | [Conditional matrix units](Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) | Part 2 for a prescribed countable set of nullities and unital matrix units of every size. |
| dependency | [Finite-index representation](Yin_C_A0382_v2.md#finite-index-descent-does-not-require-normality) | Embedding into a matrix ring over a subgroup division ring, without a normality hypothesis. |
| dependency | [Unrestricted equation at finite index](../ledger/Yin_L_A0073_v1.md#scope-of-the-transfer) | Regularity transfer in the finitely generated application to A0003. |
| support | [Ber, Chilin, Sukochev and Zanin](../literature/pdf/BCSZ18--arxiv-v1.pdf#page=2) | Theorem 3 and Corollary 4 for attribution of the normal commutation fact proved in the finite tracial case. |
| support | [Bounded quasi-normalizers](../literature/pdf/FGS11--arxiv-v1.pdf#page=13) | Comparison with Theorem 5.1 and equation (5.1) for one group inclusion. |
| support | [Finite extensions with additional hypotheses](../literature/pdf/LS07--arxiv-v5.pdf#page=34) | Comparison with Theorem 4.60 at the stated subgroup hypotheses. |
| support | [Trace-measurable version](../literature/pdf/BCSZ18--arxiv-v1.pdf#page=3) | For clarity on attribution, Theorem 6 states the adjoint intertwining implication for trace-measurable operators. This formulation includes the finite tracial case directly, without the domain clause in the definition of local measurability on p. 2 discussed in the review. |
| review | [Whole independent finding](../audits/reviews/Yin_R_A0067_v2.md#whole-finding) | All statements, dependencies, proofs and comparisons, with attribution of the directly proved normal commutation fact to the source as cited in the argument. |

## Current assessment

[Selected decision](#decision-reviewed-central-roots-and-intersections)

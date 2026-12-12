---
author: Yin
---

# Atomless free product operators and annihilators in the regular closure

## Statement

### Free product operators

Fix a positive integer \(N\).
Take any discrete group \(H\), let \(\Gamma:=H*\langle u\rangle\) with \(\langle u\rangle\cong\mathbb Z\), and use
\[
 A:=\sum_{i\in I}c_i a_i,\qquad X:=Au,\qquad T:=X+X^* .
\]
As in [C394 v2](Yin_C_A0394_v2.md#a-general-finite-support-result), assume that \(I\) is finite with at least two elements, that the \(a_i\in H\) are distinct, and that each of \((i,j)\mapsto a_i^{-1}a_j\) and \((i,j)\mapsto a_i a_j^{-1}\) is injective on the ordered pairs of unequal indices.
Each \(c_i\in M_N(\mathbb C)\) is a nonzero scalar multiple of a unitary.
Use left convolution on \(\mathcal H:=\ell^2(\Gamma)\otimes\mathbb C^N\), the canonical group trace and its unnormalized matrix extension, denoted below by \(\operatorname{tr}\).
Write \(\|Y\|_2^2:=\operatorname{tr}(Y^*Y)\).
Ranks are taken with that trace unless explicitly stated to be complex ranks.
For any discrete group \(K\), put \(U_K:=L^0(\mathcal N(K))\) and denote by \(R_K\) the [regular closure](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions) of \(\mathbb CK\) in \(U_K\).
Products of affiliated elements are taken in that algebra.
For a rectangular affiliated matrix \(Y\), \(\operatorname{lp}(Y)\) and \(\operatorname{rp}(Y)\) are its range and initial support projections.

For every constant matrix \(\Lambda\in M_N(\mathbb C)\), \(T-\Lambda\) has zero kernel.
In particular the entire spectral measure of \(T\) has no atoms.

Let \(\Sigma\) be a nonempty compact subset of the spectrum of \(T\), separated by a positive distance from the remaining spectrum, allowing also the whole spectrum.
Set \(p:=\mathbf 1_\Sigma(T)\).
Decompose \(\mathbb C^N\) orthogonally into common irreducible reducing subspaces of the \(c_i\), and let \(W\) be the sum of those summands \(V\) on which \(p|_{\ell^2(\Gamma)\otimes V}\ne0\).
Let \(E_W\) be the constant orthogonal projection onto \(W\).
Let \(P\) be the [projection of v2](Yin_C_A0394_v2.md#the-projection-onto-words-ending-in-the-free-generator) onto reduced words ending in the positive letter \(u\), applied componentwise at the appropriate multiplicity.

For every row \(b\in M_{1,N}(\mathcal N(\Gamma))\) for which \(Pb-bP\) has finite complex rank, and also for every possibly unbounded row \(b\in M_{1,N}(R_\Gamma)\), one has
\[
                        bp=0\quad\Longleftrightarrow\quad bE_W=0.
\]
More generally, for any \(m\ge1\) and \(D\in M_{m,N}(R_\Gamma)\), the least projection in \(M_m(R_\Gamma)\) dominating \(\operatorname{lp}(Dp)\) is \(\operatorname{lp}(D E_W)\).
In particular \(p\in M_N(R_\Gamma)\) if and only if \(p=E_W\).

For any finite homogeneous system of equations over \(\mathbb C\Gamma\) with \(N\) retained coordinates and any finite number of auxiliary coordinates, suppose the closure of the coordinate image of its Hilbert space kernel contains \(p\mathcal H\).
Then it contains \(E_W\mathcal H\), so its von Neumann dimension is at least \(\dim_{\mathbb C} W\ge1\).
The analogous containment holds in the affiliated right modules, with no closure operation there.
These assertions require no torsion or integrality assumption on \(H\).

### The projections in Ope26e

Assume the construction and estimates of the 23 September 2026 preprint Ope26e as specified in the [reviewed v1](Yin_C_A0394_v1.md#decision-reviewed-band-comparison) and [reviewed v2](Yin_C_A0394_v2.md#decision-reviewed-finite-band-rows) for a common sufficiently large final parameter.
The preceding results apply to the original \(T,p_0\) over \(\Gamma_{\mathrm{proj}}\).
The projection \(p_0\) lies outside the matrix regular closure and \([P,p_0]\) has infinite complex rank.
Over \(G:=\Gamma_{\mathrm{proj}}*F_N\) the scalar compression \(e\) of [Proposition 2.2](../literature/pdf/Ope26e.pdf#page=4) has no nonzero left or right annihilator in \(R_G\).
Thus \(e\notin R_G\) and no proper projection over \(R_G\) dominates \(e\).
At least one entry of \(p_0\) and the element \(e\) fail the respective [unrestricted finite-rank criterion](Yin_C_A0131_v1.md#decision-group-algebra-criterion).

## Argument

The first step uses a rank estimate for compressions of an off-diagonal matrix and the [two-row rank identity](Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel).
We then extend the [complementary resolvent argument](Yin_C_A0394_v2.md#rank-loss-for-the-complementary-resolvent) by applying right translations to the resulting holomorphic relation.
This replaces the longest-word comparison, which required finite support of the annihilator.

### Ranks of the two off-diagonal blocks

To prove injectivity rescale \(T,\Lambda\) by the same positive number so that \(c_i^*c_i=c_i c_i^*=\beta_i I_N\) with \(\sum_i\beta_i=1\).
Adjoin a new free generator \(h\) and put
\[
     H':=H*\langle h\rangle,\quad v:=hu,\quad
     \Gamma':=\Gamma*\langle h\rangle=H'*\langle v\rangle,\quad
     A':=Ah^{-1}.
\]
The second description of \(\Gamma'\) follows by substituting \(u=h^{-1}v\).
It gives \(X=A'v\).
Kernels of the old operators have the same trace in the larger group by coset decomposition.
The labels \(a_i h^{-1}\) of \(A'\) retain both ordered difference properties, one by conjugation and one unchanged.

Set
\[
                         B:=\begin{pmatrix}0&A'\\ (A')^*&0\end{pmatrix}.
\]
For any constant orthogonal projections \(L,R\) block diagonal with respect to the two \(N\)-dimensional blocks,
\[
 \operatorname{rk}(LBR)\ge\tfrac12\|LBR\|_2^2,\qquad
 \|LB\|_2^2=\operatorname{tr}(L),\qquad \|BR\|_2^2=\operatorname{tr}(R).
 \tag{1}
\]
The last two equalities follow because the identity coefficient of \(B^2\) is the identity.
For the rank bound first consider \(Y=L_1 A' R_2=\sum_i d_i a_i h^{-1}\), where \(d_i:=L_1 c_i R_2\) and \(L_1,R_2\) are the indicated constant diagonal blocks.
Write \(M:=\sum_i d_i^*d_i\) and \(D:=\sum_i d_i d_i^*\).
Both are positive contractions since \(d_i^*d_i\le\beta_i R_2\) and \(d_i d_i^*\le\beta_i L_1\).
Their two traces equal \(\|Y\|_2^2\).
In \(Y^*Y\) the identity coefficient is \(M\), and every other coefficient \(d_i^*d_j\) occurs on its own group element.
Hence
\[
 \begin{aligned}
 \|Y^*Y\|_2^2
 &=\operatorname{Tr}(M^2)+\sum_{i\ne j}\operatorname{Tr}(d_j^*d_i d_i^*d_j)\\
 &\le \operatorname{Tr}(M^2)+\operatorname{Tr}(D^2)
 \le 2\|Y\|_2^2 .
 \end{aligned}
\]
By Cauchy–Schwarz against the support projection of \(Y^*Y\),
\(\|Y\|_2^4\le\operatorname{rk}(Y)\|Y^*Y\|_2^2\).
This proves (1) on the first block, including \(Y=0\).
For \(L_2 (A')^*R_1\) use the other ordered differences in the same calculation.
The two ranks and squared norms add because the initial spaces and the ranges are respectively orthogonal.

### A rank bound with arbitrary constant diagonal terms

Let \(Q,Z\) be constant block diagonal orthogonal projections in \(M_{2N}(\mathbb C)\).
They need not commute with one another.
Let \(C\) be any constant block diagonal matrix with \(C=(1-Z)CQ\).
We claim
\[
                   \operatorname{rk}\big((1-Z)BQ-C\big)
                   \ge \tfrac12\big(\operatorname{tr}Q-\operatorname{tr}Z\big).
 \tag{2}
\]
Denote the input and range support projections of \(C\) by \(\operatorname{rp}(C)\) and \(\operatorname{lp}(C)\), and put
\[
        Q_0:=Q-\operatorname{rp}(C),\qquad S:=1-Z-\operatorname{lp}(C).
\]
Write \(q_+,q_-\) for the projections onto the kernels within \(Q\) of \((1-Z)BQ-C\) and \((1-Z)BQ+C\).
Conjugation by \(\operatorname{diag}(I_N,-I_N)\) negates \(B\) and fixes the other matrices, so these kernel projections have the same trace.
Their intersection is the kernel within \(Q_0\) of \((1-Z)B Q_0\).
Also \(SB q_\pm=0\), since \(S C=0\).
Thus their join is orthogonal within \(Q\) to the range of \(Q B S\).
By the [dimension formula for two projections](Yin_C_A0007_v13.md#free-vertex-projections-with-a-common-kernel-of-full-expected-support) we have
\[
 2\operatorname{tr}(q_+)
 \le\operatorname{tr}Q-\operatorname{rk}(Q B S)
       +\operatorname{tr}Q_0-\operatorname{rk}((1-Z)B Q_0).
\]
By (1) and contraction under multiplication by projections,
\[
 \begin{aligned}
 \|Q B S\|_2^2
 &\ge\operatorname{tr}Q-\operatorname{tr}(1-S)
   =\operatorname{tr}Q_0-\operatorname{tr}Z,\\
 \|(1-Z)B Q_0\|_2^2
 &\ge\operatorname{tr}Q_0-\operatorname{tr}Z .
 \end{aligned}
\]
Indeed in the first line the loss is \(\|QB(1-S)\|_2^2\le\|B(1-S)\|_2^2\) and in the second it is \(\|ZB Q_0\|_2^2\le\|ZB\|_2^2\).
Applying (1) to both ranks gives \(2\operatorname{tr}(q_+)\le\operatorname{tr}Q+\operatorname{tr}Z\), proving (2).

### Excluding all atoms

Use the four \(N\)-component inputs \((x,y,x',y')\) for the two equations over the free factors \(H'\) and \(\langle v\rangle\),
\[
 \begin{aligned}
 L_1(x,y,x',y')&:=(A'x'+y-\Lambda x,\ (A')^*x-y')=0,\\
 L_2(x,y,x',y')&:=(x'-vx,\ y'-vy)=0 .
 \end{aligned}
 \tag{3}
\]
Their common kernel consists of the columns
\[
              (x,X^*x,vx,v X^*x),\qquad (T-\Lambda)x=0.
\]
Indeed \(v^{-1}(A')^*=X^*\), and substitution in the first row gives \(Xx+X^*x=\Lambda x\).
The map from \(x\) to this column is bounded, commutes with right translations and has a bounded inverse on the graph given by the first coordinate.
Its polar decomposition gives the same von Neumann dimension to the common kernel and to \(\ker(T-\Lambda)\).

Let \(q\) project onto the old graph \((x,X^*x)\) with \(x\in\ker(T-\Lambda)\), viewed over \(\Gamma\).
By coset decomposition \(q\) is still the projection onto that graph after passage to \(\Gamma'\).
With \(v\) acting on both components, the map \(z\mapsto 2^{-1/2}(z,vz)\) is an isometry.
Thus the projection onto the common kernel of (3) is
\[
                 \tfrac12\begin{pmatrix} q&qv^*\\ vq&v q v^*\end{pmatrix}.
\]
Take the entrywise canonical group trace to compute the expectation onto the constants.
The identity coefficients of the off-diagonal blocks vanish, since \(q\) is over \(\Gamma\) and \(v=hu\) lies outside \(\Gamma\).
Those of the diagonal blocks agree by traciality.
Thus the support of the expectation onto the constants is \(L\oplus L\), where \(L\) projects onto the range of the identity coefficient of \(q\).
This is the purpose of adjoining \(h\).

We use a constant subspace also for its tensor product with the relevant group Hilbert space when discussing ranges.
Identify \(L\) with its range in \(\mathbb C^N\oplus\mathbb C^N\) and write
\[
 L=\{(x,C_0x+y):x\in V,\ y\in Z_0\}.
\]
Here \(V\) is the projection onto the first coordinate and \(Z_0:=\{y:(0,y)\in L\}\).
For \(x\in V\), project any second coordinate of a pair in \(L\) with first coordinate \(x\) onto \(Z_0^\perp\).
This gives a well-defined linear map \(C_0:V\rightarrow Z_0^\perp\), since the choices differ by elements of \(Z_0\).
Use \(R_0,D_0\) for the constant projections onto \(V,Z_0\), and write \(r:=\dim V\), \(d:=\dim Z_0\).
The restriction of \(L_2\) to \(L\oplus L\) has range exactly \(L\) on the matrix coordinates, since \(v\) commutes with the constants and the primed pair varies freely.
Thus it has rank \(r+d\).

For \(L_1\), the two free variables in \(Z_0\) supply exactly \(Z_0\oplus Z_0\) in the output, with opposite signs in the two slots.
After removing this output summand, the remaining map on \((x,x')\in V\oplus V\) is
\[
  \big((1-D_0)(A'x'+C_0x-\Lambda x),\ (1-D_0)((A')^*x-C_0x')\big).
\]
This is the operator \((1-Z)BQ-C\) of (2) on \(Q\), with
\[
 Q:=\operatorname{diag}(R_0,R_0),\quad
 Z:=\operatorname{diag}(D_0,D_0),\quad
 C:=\operatorname{diag}\big((1-D_0)(\Lambda-C_0)R_0,\ C_0 R_0\big).
\]
Here \(C_0\) is extended by zero off \(V\).
Projecting off a full output summand computes the remaining rank even for nonclosed range, since the range contains the summand and so splits orthogonally before closure.
By (2) the rank on \(L\oplus L\) is at least \(2d+(r-d)=r+d\).

Apply [C7 v13, equation (4)](Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) over the trivial edge group in \(\Gamma'=H'*\langle v\rangle\).
Both rows are bounded over the stated vertex algebras and the actual expected support is \(Q_L:=L\oplus L\).
The trace of the common kernel projection is exactly
\[
  \operatorname{tr}Q_L-\operatorname{rk}(L_1Q_L)-\operatorname{rk}(L_2Q_L)
                       \le 2(r+d)-(r+d)-(r+d)=0 .
\]
Faithfulness proves \(\ker(T-\Lambda)=0\), in particular when \(\Lambda=\lambda I_N\) for any scalar \(\lambda\).

### Holomorphic relations from a finite-rank commutator

Return to the original \(T\) and its nonempty separated spectral set \(\Sigma\).
Suppose \(b\in M_{1,N}(\mathcal N(\Gamma))\) has \(Pb-bP\) of finite complex rank and \(bp=0\).
Restrict to a common irreducible reducing summand on which \(p\ne0\), write \(r\) for its dimension and keep the notation \(A,X,T,p,b\) for the corresponding operators.
In particular \(b\) is now the restriction of the given row to these inputs.
This operation preserves the finite complex rank condition since the constant inclusion commutes with the terminal projections.
Use \(\mathcal H:=\ell^2(\Gamma)\otimes\mathbb C^r\) on this summand, and let \(J\) insert the identity fiber.
The [calculation in C394 v2](Yin_C_A0394_v2.md#the-projection-onto-words-ending-in-the-free-generator) gives
\[
                [P,X]=XJJ^*,\qquad [P,T]=XJJ^*-JJ^*X^* .
 \tag{4}
\]
The restricted spectral set \(\Sigma\cap\sigma(T)\) is infinite by the first assertion, since a nonempty finite separated spectral set would give an eigenvalue.

For holomorphic germs \(v(z),w(z)\) at zero with values in \(\mathbb C^r\), set
\[
                   f(z):=(1-zT)^{-1}(zXJv(z)-Jw(z)).
 \tag{5}
\]
Consider the set \(\mathcal A_b\) of pairs of such germs for which \(b f(z)\) lies in a fixed finite-dimensional complex subspace of \(\ell^2(\Gamma)\) for all sufficiently small \(z\).
The subspace may depend on the pair.
This set is a module over scalar holomorphic germs, and is closed under division by \(z\) when both entries vanish at zero.
Indeed the quotient takes values in the same subspace after applying (5) and \(b\), by continuity at zero.

We claim that \(\mathcal A_b\) contains a pair with nonzero value at zero.
To justify this use the [complementary resolvent proof](Yin_C_A0394_v2.md#rank-loss-for-the-complementary-resolvent) with the projection off the finite-dimensional range of \(Pb-bP\) in place of the projection off the finite support set.
If \(p=1\) on this summand then \(b=0\) there and the claim is immediate.
Otherwise write \(Q_b\) for this orthogonal projection and \(R(s):=(s-T|_{(1-p)\mathcal H})^{-1}(1-p)\).
On the restricted spectral set the map
\[
                   (v,w)\longmapsto Q_b b R(s)(XJv-Jw)
\]
cannot be injective.
Otherwise a local uniform lower bound, applied to \((J^*E,J^*X^*E)\) for \(E:=\mathbf 1_{[s-\varepsilon,s+\varepsilon]}(T)\le p\), would give \(\|J^*E\|=O(\varepsilon)\).
Indeed \(Q_b bP E=Q_b P b E=0\).
Applying \(Q_b bR(s)\) to \((s-T)PE=P(s-T)E+[P,T]E\) and using \(b(1-p)=b\) shows by (4) that the image of this column is \(-Q_b b R(s)P(s-T)E\).
As in v2, the trace estimate \(O(r\varepsilon^2)\) contradicts positive spectral mass on a neighborhood after summing over \(O(1/\varepsilon)\) windows.
Every full minor therefore vanishes on an infinite compact subset of the connected complementary resolvent domain.
The identity theorem and the substitution \(s=1/z\) give vanishing of the full minors of \((v,w)\mapsto Q_b b(1-zT)^{-1}(zXJv-Jw)\), since \(b(1-p)=b\).
As in v2, take a largest nonzero minor of the resulting holomorphic matrix of germs and append one more column.
The signed minors of these selected rows give a nonzero vector annihilated by every output row by maximality.
For the zero matrix take any nonzero constant pair.
Removing a common power of \(z\) gives a kernel pair with nonzero value at zero.
This proves the assertion about \(\mathcal A_b\).

### Right translations force all holomorphic pairs

For each \(g\in\Gamma\), let \(D_g\) be right multiplication of basis indices by \(g^{-1}\), so \((D_g f)_1=f_g\).
Here \(f_g\) is the coefficient at \(g\) and the notation \(D_g\) applies on both input and output spaces.
The letters \(v,w\) in (5)–(8) refer to holomorphic germs, independently of the generator used in (3).
Let \(\epsilon_g\) be the indicator that \(g^{-1}\) ends in the positive letter \(u\).
For any pair in \(\mathcal A_b\) and any \(g\), the pair
\[
           \big(\mathbf 1_{\{g=1\}}v+f_g,\ z(X^*f)_g\big)
           \quad\text{belongs to }\mathcal A_b .
 \tag{6}
\]
To see this, \(P D_gJ=\epsilon_g D_gJ\) and (4) gives
\[
 P X D_g J=\epsilon_g X D_g J+\mathbf 1_{\{g=1\}} X J .
\]
Since \(D_g\) commutes with \(T,X\), applying \(1-zT\) to \((P-\epsilon_g)D_g f\) yields
\[
 z XJ\mathbf 1_{\{g=1\}}v+z[P,T]D_g f
       =zXJ\big(\mathbf 1_{\{g=1\}}v+f_g\big)-J z(X^*f)_g .
\]
Thus \((P-\epsilon_g)D_g f\) is exactly the vector (5) for the new pair.
Its image by \(b\) equals
\[
                 (P-\epsilon_g)D_g b f-(Pb-bP)D_g f ,
\]
which lies in a fixed finite-dimensional space because \(b\) commutes with right translations and its commutator has finite complex rank.

Let \(L_b\subset\mathbb C^r\oplus\mathbb C^r\) be the linear space of the values at zero of pairs in \(\mathcal A_b\).
For \((v_0,w_0)\in L_b\), use (6) at \(g=a_i u\) or \(g=u^{-1}a_i^{-1}\), respectively, and divide by \(z\).
The values at zero show that \(L_b\) contains
\[
             (c_i(v_0-w_0),0),\qquad
             (-c_i^* w_0,-c_i^*w_0).
 \tag{7}
\]
Indeed the constant term of \(f\) is \(-Jw_0\) and its linear term is \(XJ(v_0-w_0)-X^*Jw_0-Jw_1\) for the linear coefficient \(w_1\) of \(w\).
The two sets of group elements have opposite degrees for the homomorphism taking \(u\) to one and \(H\) to zero.

For \(i\ne j\), use (6) at \(g=a_i a_j^{-1}\) and \(g=u^{-1}a_i^{-1}a_j u\).
These elements are nonidentity of degree zero and lie in disjoint sets by free product normal form.
Both entries of the new pairs vanish through order one.
Let \(f_2\) and \(g_2\) be the coefficients of \(z^2\) in \(f\) and \(zX^*f\), respectively.
Away from the identity their degree-zero parts agree with those of the displayed vectors
\[
            X^*XJ(v_0-w_0)-XX^*Jw_0,\qquad X^*XJ(v_0-w_0),
\]
in the order \(f_2,g_2\).
Indeed \(f_2=T XJ v_0-T^2 Jw_0+XJv_1-TJw_1-Jw_2\), and \(g_2\) comes from applying \(X^*\) to the linear term of \(f\).
Since each indicated ordered difference occurs just once, dividing (6) by \(z^2\) now gives in \(L_b\)
\[
                 (-c_i c_j^* w_0,0),\qquad
                 (c_i^* c_j(v_0-w_0),c_i^* c_j(v_0-w_0)).
 \tag{8}
\]

A nonzero pair in \(L_b\) supplies a nonzero pair of the form \((d,0)\), by (7) if \(v_0\ne w_0\) and by (8) otherwise.
By (7) the space of these first components is invariant under every \(c_i\), hence is all of \(\mathbb C^r\) by irreducibility and finite-dimensional unitarity up to nonzero scalars.
Now (8), using the invertibility of \(c_i^*c_j\) for one fixed \(i\ne j\), supplies all pairs \((d,d)\).
Therefore \(L_b=\mathbb C^{2r}\).
Choose \(2r\) pairs realizing a basis at zero.
Their matrix is holomorphically invertible near zero, so every pair of holomorphic germs belongs to \(\mathcal A_b\).

In particular the finitely many constant pairs \((0,e_j)\) show that the ranges of all \(b T^k J\), \(k\ge0\), lie in one finite-dimensional space by taking Taylor coefficients in (5).
These maps themselves lie in a finite-dimensional space since their domain is \(\mathbb C^r\).
A linear dependence gives \(b Q(T)J=0\) for a nonzero scalar polynomial \(Q\).
Right translation gives \(b Q(T)=0\).
By the first assertion \(Q(T)\) has dense range, so \(b=0\) on this summand.
Applying the argument to all summands with nonzero spectral projection proves \(bE_W=0\), and \(p\le E_W\) gives the converse.

### Regular closure and finite systems

Restore all \(N\) matrix coordinates in \(\mathcal H\).
Every projection \(q\) over \(R_\Gamma\) has \([P,q]\) of finite complex rank.
Here \(P\) acts componentwise and we use the appropriate multiplicity on each side of a rectangular operator.
For a bounded rectangular \(Y\) with \(PY-YP\) of finite complex rank, let \(k\) project onto \(\ker Y\).
Then \(Y(1-k)Pk=-(PY-YP)k\) has finite complex rank.
Since \(Y\) is injective on the range of \(1-k\), the same holds for \((1-k)Pk\), and taking adjoints gives the other off-diagonal block.
Thus \([P,k]\) has finite complex rank.
Applying this to \(Y^*\) gives the assertion for the range projection of \(Y\) as well.
The product and adjoint rules preserve this condition, and group-ring matrices satisfy it by (4) and \([P,u]=uJJ^*\), \([P,h_0]=0\) for \(h_0\in H\).

Use the [finite-system construction in C158 v2](Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems) and [matrix regularity with relative inverses](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions).
The graph construction there needs no countability in this use.
Indeed the relation \(y=x^{[-1]}v_0\) for a relative inverse over \(U_\Gamma\) is given by the existence of \(w\) with \(y=x^*w\) and \(x^*(xy-v_0)=0\).
The first condition puts \(y\) on the initial support of \(x\), and the second specifies \(xy\) as the range projection of \(x\) applied to \(v_0\).
Iteration, encoding products by intermediate variables and sums by addition, gives finite homogeneous group-ring equations for every graph over \(R_\Gamma\).
Apply this to \(y=qv_0\) and keep the output \(y\).
The affiliated coordinate image is \(qU_\Gamma^n\) for the matrix size \(n\) of \(q\).
If \(k\) is the group-ring system's kernel projection and \(D\) the coordinate selection, this image is \(Dk U_\Gamma^m\) with \(m\) the full input size.
Consequently \(q=\operatorname{lp}(Dk)\), the orthogonal projection onto the closure of the Hilbert space image.
The preceding commutator calculation applies first to \(k\) and then to this last range projection.

For an arbitrary affiliated \(b\) over \(R_\Gamma\), the projection \(q:=b^{[-1]}b\) is over the same ring.
If \(bp=0\) in the affiliated algebra, \(qp=0\).
The bounded assertion applied to the rows of \(q\) gives \(qE_W=0\), hence \(bE_W=bqE_W=0\).
The converse follows from \(p\le E_W\).
In particular any projection \(q_1\) over \(R_\Gamma\) dominating \(p\) must dominate \(E_W\), by applying the result to \(1-q_1\).
Conversely \(E_W\) itself is a projection over \(R_\Gamma\) dominating \(p\).
Thus \(p\) is a projection over \(R_\Gamma\) if and only if \(p=E_W\).

For any rectangular \(D\) over \(R_\Gamma\) with \(N\) inputs the same reasoning gives
\[
 \min\{q_1:q_1\text{ is a projection over }R_\Gamma,\ q_1\ge\operatorname{lp}(Dp)\}
            =\operatorname{lp}(DE_W).
 \tag{9}
\]
Indeed \((1-q_1)Dp=0\) implies \((1-q_1)DE_W=0\).
Conversely the right side is over the regular closure and dominates the given image.
Now let \(k\) project onto the kernel of any finite group-ring system with \(m\) inputs and let \(D\) select its \(N\) retained coordinates.
The projection onto the closure of the retained image is \(\operatorname{lp}(Dk)\), over \(R_\Gamma\) by matrix regularity.
If that closed image contains \(p\mathcal H\), its projection dominates \(E_W\), and the image has von Neumann dimension at least \(\dim_{\mathbb C}W\).
This lower bound is positive because \(\Sigma\) is nonempty and separated.
For the affiliated image \(Dk U_\Gamma^m=\operatorname{lp}(Dk)U_\Gamma^N\), containment of \(pU_\Gamma^N\) likewise implies containment of \(E_W U_\Gamma^N\).
This argument concerns the closure of the Hilbert space coordinate image and makes no assertion that the unclosed Hilbert space image must itself contain \(E_W\mathcal H\).

### Consequences for the original band and scalar compression

Apply the [change of generators and label checks in C394 v2](Yin_C_A0394_v2.md#a-free-factor-in-the-preprint-group) at the hypotheses of that claim on Ope26e.
They give exactly the coefficient and ordered difference hypotheses used above.
The nonzero upper projection \(p_0\) has trace in \((0,1/2)\) by the [v1 statement](Yin_C_A0394_v1.md#statement) for the same sufficiently large final parameter.
Consequently \(p_0\ne E_W\), so \(p_0\) is outside the matrix regular closure and \([P,p_0]\) has infinite complex rank.
For the latter assertion, finite rank would let the bounded argument apply to \(1-p_0\).
At least one matrix entry therefore fails the [unrestricted finite-rank criterion](Yin_C_A0131_v1.md#decision-group-algebra-criterion), since \(\Gamma\) is finitely generated.

Now put \(G:=\Gamma*F_N=(H*F_N)*\langle u\rangle\), where \(F_N\) has free generators \(u_1,\ldots,u_N\), and \(U:=(u_1,\ldots,u_N)\).
The projection \(e\) of [Ope26e, Proposition 2.2, as used in C394 v1](Yin_C_A0394_v1.md#why-the-actual-scalar-compression-has-no-finite-annihilator) is the range projection of \(U p_0\).
In the new free product the same \(T,p_0\) and the same active constant subspace \(W\) apply by coset decomposition.
If \(b\in R_G\) satisfies \(be=0\), then \(bU p_0=0\) and hence \(bU E_W=0\).
Take \(0\ne x\in W\).
The element \(Ux=\sum_i x_i u_i\) is nonzero and is a unit of \(U_{F_N}\) by the [free-group division-ring result](../audits/literature/Lin00/Yin_U004.md#the-division-ring-and-free-field-assertions-are-separate).
It stays a unit in \(U_G\) by the [affiliated subgroup inclusion](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients).
Thus \(b=0\).
The other side follows by adjoints.
Any projection \(q_1\) over \(R_G\) dominating \(e\) satisfies \((1-q_1)e=0\), hence \(q_1=1\).
Also \(e\ne1\) by the trace bound on \(p_0\) and the equality of the two traces in Proposition 2.2.
Thus \(e\notin R_G\), and the unrestricted equation fails for \(e\) as well by [C131 v1](Yin_C_A0131_v1.md#statement) for the finitely generated group \(G\).
The matrix and scalar conclusions concern these groups and their indicated free factors.
They do not give an example in the difference between the regular closure and the division closure, nor do they settle strong Atiyah for other matrices over these groups.

### Provenance and limits

This project deduction for Yin on [A0001](../tasks/Yin_T_A0001_v1.md#contract) and [A0003](../tasks/Yin_T_A0003_v3.md#contract) strengthens the finite-row conclusions of v2.
It reuses the [v1](../audits/reviews/Yin_R_A0336_v1.md#whole-proof-finding) and [v2](../audits/reviews/Yin_R_A0336_v2.md#whole-proof-finding) source checks at their recorded scopes.
A bounded search on 2026-12-12 UTC for matrix-valued free convolution atoms, finite rank commutators and fourth-moment estimates for adjacency operators supplied no additional input.
The source construction remains conditional throughout the application.

## Assessment history

### Decision regular-band-annihilators

| Field | Value |
| --- | --- |
| date | 2026-12-12T20:25 |
| status | open |
| reason | The rank argument for constant shifts, the finite-rank commutator extension and the applications to the two projections await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Constant shifts, all separated spectral sets, finite-rank commutator tests, regular-closure rows and auxiliary coordinates, and both conditional applications. |
| argument | [Argument](#argument) | Fourth moments, the four-coordinate system, right translates of the resolvent relation, regular support projections and the two preprint projections. |
| dependency | [C7 v13](Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) | Equation (4) on the support of the expectation for two rectangular systems over free factors, and the two-projection dimension formula. |
| dependency | [C394 v2](Yin_C_A0394_v2.md#decision-reviewed-finite-band-rows) | Terminal commutators and the complementary resolvent argument, and for Ope26e the original free factor, label conditions and nonempty separated band. |
| dependency | [C394 v1](Yin_C_A0394_v1.md#decision-reviewed-band-comparison) | Trace bound for the original band and identification of the scalar range projection at the preprint hypotheses. |
| dependency | [Ope26e](../literature/pdf/Ope26e.pdf#page=4) | Proposition 2.2 for the scalar projection under the same assumed construction and small trace condition. |
| dependency | [C158 v2](Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems) | Graphs by finite equations with auxiliary inputs and the affiliated coordinate image. |
| dependency | [JZ19](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions) | Regular closure, relative inverses and matrix supports. |
| dependency | [Free-group case](../audits/literature/Lin00/Yin_U004.md#the-division-ring-and-free-field-assertions-are-separate) | Invertibility of a nonzero element of the free group ring in its affiliated algebra. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Preservation of affiliated units under subgroup inclusion. |
| dependency | [C131 v1](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Meaning of the unrestricted finite-rank equation for the finitely generated groups in the application. |

### Decision reviewed-regular-band-annihilators

| Field | Value |
| --- | --- |
| date | 2026-12-12T20:31 |
| status | proved |
| reason | I accept the proof for arbitrary constant shifts, separated spectral sets, finite-rank commutators and auxiliary variables. Both applications to the preprint projections retain their specified assumptions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Constant shifts, all separated spectral sets, finite-rank commutator tests, regular-closure rows and auxiliary coordinates, and both conditional applications. |
| argument | [Argument](#argument) | Fourth moments, the four-coordinate system, right translates of the resolvent relation, regular support projections and the two preprint projections. |
| dependency | [C7 v13](Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) | Equation (4) on the support of the expectation for two rectangular systems over free factors, and the two-projection dimension formula. |
| dependency | [C394 v2](Yin_C_A0394_v2.md#decision-reviewed-finite-band-rows) | Terminal commutators and the complementary resolvent argument, and for Ope26e the original free factor, label conditions and nonempty separated band. |
| dependency | [C394 v1](Yin_C_A0394_v1.md#decision-reviewed-band-comparison) | Trace bound for the original band and identification of the scalar range projection at the preprint hypotheses. |
| dependency | [Ope26e](../literature/pdf/Ope26e.pdf#page=4) | Proposition 2.2 for the scalar projection under the same assumed construction and small trace condition. |
| dependency | [C158 v2](Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems) | Graphs by finite equations with auxiliary inputs and the affiliated coordinate image. |
| dependency | [JZ19](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions) | Regular closure, relative inverses and matrix supports. |
| dependency | [Free-group case](../audits/literature/Lin00/Yin_U004.md#the-division-ring-and-free-field-assertions-are-separate) | Invertibility of a nonzero element of the free group ring in its affiliated algebra. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Preservation of affiliated units under subgroup inclusion. |
| dependency | [C131 v1](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Meaning of the unrestricted finite-rank equation for the finitely generated groups in the application. |
| review | [Whole independent finding](../audits/reviews/Yin_R_A0336_v3.md#whole-proof-finding) | Entire argument and scope, including the two rank bounds, both rows, the holomorphic relations, support projections and conditional applications. |

## Current assessment

[Selected decision](#decision-reviewed-regular-band-annihilators)

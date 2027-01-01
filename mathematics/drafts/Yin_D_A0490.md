---
author: Yin
---

# DoS on the number and heights of translated columns needed to approximate the output space

A bounded strategic investigation for Yin on 1 January 2027 UTC along [S49](../strategies/Yin_S_A0049.md#route) for [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract).
The proposed use of an ordinary integral volume is to charge it on the **image** of a finite selection of actual translated input columns.
To charge the regular logarithm we have to approximate the output at a full balanced set of sites.
I get an inequality in that direction, followed by an obstruction even if the balanced test vectors can be changed by an arbitrary group-ring coisometry.
The height dependence below concerns the coefficients after collection and the ordinary covolume of a list of independent integral vectors.

## Question and finite comparison

Let \(T\in M_k(\mathbb ZG)\) for a discrete group \(G\), with total absolute coefficient sum \(b\).
For left convolution let \(\mathrm t\) be the regular trace summed on the diagonal, \(\pi\) the projection onto the closure of the image and \(r=\mathrm t(\pi)\).
The question on torsion-free groups is whether the logarithmic integral \(\mathcal P(T)\) over strictly positive singular values is finite from below at each input and whether it has an explicit common lower bound in \(k,b\).
The zero matrix has zero integral.
Assume \(r>0\), with no injectivity assumption.
Let \(B\ge\max(1,\|T\|)\), and let \(f_h(s)=\min(h,\log(B/s))\) for \(0<s\le B\), with \(f_h(0)=0\), \(h>0\).
Then
\[
  \mathcal L_h=\mathrm t f_h(|T^*|)\ \uparrow\ r\log B-\mathcal P(T).
\]

Work on \(d\ge1\) direct copies in any overgroup \(J\) of \(G\).
Suppress the copies on operators.
Take a rectangular \(Q\) over \(\mathbb CJ\) with \(kd\) rows and \(Q Q^*=I\).
For instance, divide the integral columns of [C1203 (1)](../claims/Yin_C_A1203_v1.md#two-finite-lists-of-columns) by the square root of the frame constant.
In each column type take \(m\ge1\) distinct right translates of its identity column, and write \(Z\) for the resulting ordinary coefficient array.
Thus \(Z\) is a contraction by restriction of \(Q\).
Put \(M=dm\).
These choices include [the dyadic words of C2870 v2](../claims/Yin_C_A2870_v2.md#collecting-coefficients-and-splitting-the-spectral-law) and [the balanced selections of C2874](../claims/Yin_C_A2874_v1.md#finite-selections).
For every bounded group von Neumann algebra matrix \(D\) on the original types, acting on each direct copy,
\[
               \operatorname{Tr} Z^*D Z = M\,\mathrm t(D).              \tag{1}
\]
Indeed right translation commutes with the whole left action, summation over types removes \(Q\) by traciality and the group trace restricts to the subgroup trace.
Explicitly, if the identity columns are \(v_i\), the equations used here are \(\sum_i\sum_x v_i(gx)v_i(x)^*=\mathbf1_{g=e}I\) for every \(g\in J\).
The selected translates can be different in every type, but these equations use a single multiplication table.
Keeping only the equation at \(e\) would give the total squared norm and would not give (1).
Here \(\operatorname{Tr}\) denotes the usual trace.
In particular \(\|\pi Z\|_{\rm HS}^2=rM\).
The same group action supplies the translates and the identification of matrix coefficients for every \(D\) in (1).

Independently choose any finite set of individual site columns of \(T\), with all touched rows kept.
Retain a basis from those columns and write \(Y\) for its ordinary coefficient matrix, \(\sigma\) for its rank and \(P\) for its range projection.
Allow the empty basis.
Use
\[
  H_Y=\sigma\log B-\tfrac12\log\det(Y^*Y),\qquad
  \delta=\frac{\|(\pi-P)Z\|_{\rm HS}^2}{rM}
        =1-\frac{\operatorname{Tr} Z^*P Z}{rM}.
\]
The cost is the loss of ordinary log volume relative to the upper bound \(B^\sigma\) on volume.
The following estimate uses both the real volume and the position of the range.
\[
 \boxed{\quad
   \sqrt{\mathcal L_h}\le \sqrt{H_Y/M}+\sqrt{hr\delta},
                 \qquad 0\le H_Y\le\sigma\log B .\quad}              \tag{2}
\]
In particular a bounded cost per \(M\) and bounded \(h\delta\) along unbounded \(h\) would suffice for the individual assertion.
Common effective bounds with \(B\) controlled in \(k,b\) suffice for the uniform assertion.

To prove (2), each unit left singular vector \(y\) of \(Y\) at singular value \(s>0\) has a \(T\)-preimage of norm \(1/s\), since the input sites are orthonormal.
By polar decomposition the spectral probability of \(|T^*|\) on \(y\) has zero mass at zero and inverse second moment at most \(s^{-2}\).
Indeed the inverse of \(|T^*|\) on its support sends \(y\) to the polar partial isometry applied to that preimage.
Scalar Jensen for the logarithm bounds \(\langle y,f_h(|T^*|)y\rangle\) by \(\log(B/s)\).
Summing over the basis gives \(\operatorname{Tr}P f_h(|T^*|)P\le H_Y\).
The integral Gram determinant is at least one.
In the Hilbert–Schmidt norm of \(f_h(|T^*|)^{1/2} Z\), split \(\pi Z=P Z+(\pi-P)Z\) and apply (1).
This proves (2), including the correction for a nonzero kernel.

## The obstruction

Take the free group on \(u,v\), set \(q=3\), and use
\[
             A=u+u^{-1}+v+v^{-1},\qquad
             X=A\otimes T\quad\text{on }\mathbb F_2\times G.
\]
Use any overgroup of this product for the selections.
The main height consequence (9) below allows arbitrary finite integer combinations of translated columns, even with no bound on the number of input sites.
The size is unchanged and the coefficient sum is \(4b\).
The product is torsion-free for torsion-free \(G\).
The new range projection is \(I\otimes\pi\), the rank is still \(r\), and
\[
       \mathcal P(X)=\mathcal P(T)+r\mathcal P(A),\qquad
                         -4\le\mathcal P(A)\le\log 4.                \tag{3}
\]
Thus both original questions transfer, including divergence and the effective uniform quantifier.

Apply the finite comparison to \(X\), using \(\pi\) now for its range projection, and put \(\rho=\sigma/(r M)\) and \(L=1+\log(1+\rho)\).
For absolute effective constants the following hold for every simultaneous choice of \(Q,Z,Y\).
\[
      \boxed{\qquad \delta\ \gtrsim\ L^{-2},\qquad
        \delta\ \gtrsim\ (D_0+L)^{-1}
           \quad\text{if }2^{D_0} Q\text{ is integral},\ D_0\ge0 .\qquad} \tag{4}
\]
The first bound allows arbitrary finite complex coefficients.
The second is sharp in its dependence on \(L\) at \(D_0=0\) already for \(T=1\).
In fact for every integer \(n\ge1\) put
\[
 \eta_n=\frac1{rM}\sum_{i,j:\,|Z_{ij}|<q^{-n/8}}|Z_{ij}|^2 .
\]
Then
\[
     1\ \lesssim\ \sqrt{n\delta}
          +q^{-3n/8}\sqrt{(1+\rho)\rho}
          +L\sqrt{\eta_n}.                                         \tag{5}
\]
Take \(n\) a sufficiently small fixed multiple of \(1/\delta\) rounded down for small positive \(\delta\).
Whenever \(L\) is below a sufficiently small absolute multiple of \(1/\delta\), (5) requires mass at least a constant times \(rM/L^2\) below that coefficient threshold.

With \(B=4b\) every selected column has norm at most \(2b\), so \(H_Y\ge \sigma\log 2\) by Hadamard.
For one fixed nonzero input, keeping \(h\delta\) bounded forces \(\sigma/(rM)\) to grow at least as \(\exp(c\sqrt h)\) for large \(h\).
At bounded dyadic denominator exponent it forces at least \(\exp(c h)\).
Thus one cannot bound both terms on the right of (2) along unbounded cutoffs on any of these inputs, regardless of \(\mathcal P(T)\).
The estimates are uniform over direct copies and placements of the finite sets.

## Proof on the tree

Orient the tree toward an end and let \(S\) send each vertex basis vector to \(q^{-1/2}\) times the sum over its children away from the end.
The child sets partition the vertices, so \(S\) is an isometry and \(A=\sqrt q(S+S^*)\).
Compare [C2865](../claims/Yin_C_A2865_v1.md#the-two-incidence-estimates) and the [orientation in C2919](../claims/Yin_C_A2919_v1.md#the-normalization-and-the-trees).
For \(l\ge1\) set
\[
    R_l=q^{-1/2}\sum_{j=0}^{l-1}(-1)^j(S^*)^{2j+1},\qquad
                    R_l A=I-(-1)^l(S^*)^{2l}.                       \tag{6}
\]
For \(x=\mathbf1_{[-t,t]}(A)\delta_e\) with \(0<t\le1\), apply (6) at the root and average over \(1\le l\le N=\lceil 1/t\rceil\).
The vectors \(S^i\delta_e\) for different \(i\) are orthonormal since the descendant generations are disjoint.
Consequently
\[
   \|x\|^2=\langle\delta_e,x\rangle
       \le(\sqrt{N/q}\,t+N^{-1/2})\|x\|.
\]
It follows that \(\tau\mathbf1_{[-t,t]}(A)\le4t\), giving injectivity by faithfulness and the lower bound in (3) by integration.
The upper bound follows from the coefficient sum.
On the product the two positive moduli act on separate factors.
Integrating the sum of their logarithms on the positive part with the product spectral measure proves (3), including a possible infinite negative part.

Decompose the overgroup into right cosets of \(\mathbb F_2\times G\).
We have a tree with the same Hilbert space at each vertex, carrying the original types, all copies, the \(G\)-coordinate and the coset index.
All tree operators below are tensored with the identity there.
Before applying \(A\), the selected columns of \(X\) span a space \(V=\bigoplus_y V_y\) over tree vertices \(y\).
Here \(V_y\) is spanned by the corresponding translates of columns of \(T\) in the fiber.
The decomposition holds because each individual site column starts at one vertex.
By injectivity of \(A\), \(\sum_y\dim V_y=\sigma\) and \(P\) projects onto \(A V\).
Write \(P_V\) for the projection onto \(V\) and \(K\) for the inverse of \(A:V\to A V\) extended by zero on the orthogonal complement of \(A V\).
Then \(A K=P\).

### The inverse on selected inputs

In each tree fiber take the span there of the subspaces \(V_y\) from neighboring vertices, using the common fiber identification.
Let \(U\) be the direct sum of these spans.
Thus \(A V\subset U\) and \(\dim U\le(q+1)\sigma\).
Writing \(P_U\) for the corresponding orthogonal projection gives
\[
              \|(S^*)^j P_U\|_{\rm HS}^2=q^{-j}\dim U .
\]
Indeed a single vertex is sent to its unique ancestor with coefficient \(q^{-j/2}\).
Since the same observation holds for \(V\), the identity \(R_l P=R_l A K=K-(-1)^l(S^*)^{2l}K\) from (6) gives \(K=\lim_{l\to\infty}R_l P\) in Hilbert–Schmidt norm.
The sum of the Hilbert–Schmidt norms of the omitted terms starting at \(j=l\) is at most \(C q^{-l}\sqrt\sigma\), by the estimate on \(U\) and \(P\le P_U\).
Here and below \(C\) is absolute and effective.
Thus
\[
       \|K\|_{\rm HS}\le C\sqrt{\sigma},\qquad
       \|KZ\|_{\rm HS}\le C L\sqrt{rM}.                              \tag{7}
\]
For the latter use \(\|PZ\|_{\rm HS}\le\sqrt{rM}\), \(\|R_l\|\le l/\sqrt q\) and \(l=\lceil1+\log_q(1+\rho)\rceil\).

### One test using the full action

Write \(S_j'\) for the zero-one matrix of distance \(j\) on the tree, with \(S_0'=I\), and put
\[
   D_l=\sum_{j=0}^l(-1)^j q^{-j} S_{2j}',\qquad
   D=\frac1n\sum_{l=n}^{2n-1} D_l .
\]
The recurrence \(A S_j'=S_{j+1}'+q S_{j-1}'\) for \(j\ge2\) gives \(A D_l=(-1)^l q^{-l}S_{2l+1}'\).
Disjoint spheres have orthogonal identity columns and each sphere of positive radius \(j\) has size \((q+1)q^{j-1}\).
Hence
\[
    \tau D=1,\qquad \tau D^2\le Cn,\qquad \tau(AD)^2=(q+1)/n .
\]
Also \(\|AD\|\le C\) uniformly.
Indeed \(\|A\|\le2\sqrt q\) and for \(x=A/(2\sqrt q)\),
\(q^{-j/2}S'_j=U_j(x)-q^{-1}U_{j-2}(x)\) for \(j\ge1\), where \(U_{-1}=0\) and \(U_j(\cos\theta)=\sin((j+1)\theta)/\sin\theta\).
The identity follows by recurrence from \(S'_1=A,\ S'_2=A^2-(q+1)I\).
Pair consecutive terms of \(AD_l\) in the average, using \(|U_j-U_{j+2}|\le2\) on the interval and \(|U_j|\le j+1\) for a possible unpaired term.

By (1) and the separate factors,
\[
 \begin{split}
 rM&=\operatorname{Tr} Z^*D\pi Z\\
    &=\operatorname{Tr} Z^*D(\pi-P) Z+
                        \operatorname{Tr} (AD Z)^* K Z .
 \end{split}                                                        \tag{8}
\]
The first term has absolute value at most \(C r M\sqrt{n\delta}\), since \(\|\pi D Z\|_{\rm HS}^2=r M\tau D^2\).
In the second term we can project \(AD Z\) onto \(\pi\), since \(V\subset\operatorname{ran}\pi\).
Its projected squared norm is \(rM(q+1)/n\) by (1).
Using (7) gives \(1\le C\sqrt{n\delta}+CL/\sqrt n\).
Taking \(n\) a sufficiently large absolute multiple of \(L^2\) rounded up proves the first assertion of (4).

### Coefficient sizes

Let \(Z_0\) be \(Z\) with coefficients smaller than \(q^{-n/8}\) in absolute value set to zero.
Both its absolute row and column sums are at most \(H=q^{n/8}\), since \(Z\) is a contraction.
Write \(\alpha\) for a fiber index including the type, and \(p_\alpha\) for the diagonal of \(\pi\) there.
For every \(l\ge n\),
\[
 \|P_V S'_{2l+1} Z_0\|_{\rm HS}^2
       \le C H^2 q^l(rM+\sigma).
\]
Bound the squared norm for each column by \(H\) times the sum over its entries of the absolute coefficient times
\(\|P_V S'_{2l+1}\delta_{x,\alpha}\|^2\), using weighted Cauchy–Schwarz.
This last squared norm is the sum of \(\|P_{V_y} e_\alpha\|^2\) over tree vertices \(y\) at distance \(2l+1\) from \(x\).
On the path from \(x\) to \(y\) there is a segment toward the end followed by a segment away from it, allowing an empty segment.
If the second segment has length at most \(l\), there are at most \(\sum_{j=0}^l q^j\) such \(y\) for each \(x\).
Bound each squared norm by \(p_\alpha\).
The sum of absolute coefficients weighted by \(p_\alpha\) is at most \(H rM\), since \(|(Z_0)_{ij}|\le H |Z_{ij}|^2\) and (1) applies to the numerical diagonal of \(\pi\).
Otherwise the reversed path has its second segment of length at most \(l\), giving the same count of possible \(x\) for each \(y\).
Use the absolute row sum bound and \(\sum_{y,\alpha}\|P_{V_y}e_\alpha\|^2=\sigma\).
This proves the displayed estimate.

Averaging with the coefficients of \(AD_l\) therefore gives
\[
          \|P_V AD Z_0\|_{\rm HS}
               \le C q^{-3n/8}\sqrt{rM+\sigma}.
\]
In the second trace in (8) use this estimate against \(\|KZ\|_{\rm HS}\le C\sqrt{\sigma}\).
For the removed part use \(\|AD\|\le C\), \(\|Z-Z_0\|_{\rm HS}^2=rM\eta_n\) and the other bound in (7).
This proves (5).
For \(2^{D_0} Q\) integral choose \(n\) a sufficiently large multiple of \(D_0+L\) rounded up.
The small entries then vanish and the middle term of (5) can be made less than one half including its absolute constant.
This proves (4).
The same proof uses any lower bound \(2^{-D_0}\) on nonzero absolute coefficients.

### A lower bound on covolume without any support budget

Now replace \(Y\) by **any** \(\sigma\) independent finite integral columns in the algebraic image of \(X\) on finitely supported complex vectors.
Continue to define \(P,\delta,\rho,L\) from this \(Y\).
Write \(s=rM\).
Assume the nonzero coefficients of \(Z\) have absolute value at least \(2^{-D_0}\).
For an ordinary finite column array \(F\) of full column rank let \(\mathcal B(F)\) count its nonzero maximal minors on unordered row sets.
This counts the nonzero coordinates of the determinant tensor before assigning any real or finite-place weights, as in the [copied index of C2874](../claims/Yin_C_A2874_v1.md#price-of-a-copied-index).
Use \(F=Y\), or \(F=U_0\) for any integral array of finitely supported preimages with \(X U_0=Y\).
There exist effective absolute constants \(c_0,c_1>0\) such that
\[
        \boxed{\quad
       \frac{\log\det(F^*F)}{s}
          \ \ge\ \frac{\log\mathcal B(F)}s
          \ \ge\ c_1\log^+\frac{c_0}{\delta(D_0+L)} .\quad}             \tag{9}
\]
In particular at bounded \(\rho,D_0\), approximating the range with \(\delta\to0\) forces the log covolume per \(s\) to diverge even on an integral basis of the saturated lattice in the chosen space.
A saturated basis still has finite preimages since its members belong to the same complex span.

To see the support restriction behind (9), let \(W\) be a finite-dimensional subspace of the algebraic image, with finite union of coordinate supports of size \(N\).
Write \(W=A W_0\) by taking the finite preimages immediately before applying \(A\).
They are unique, and \(W_0\subset\operatorname{ran}\pi\).
The union of their supports has size at most \(N/(q-1)\).
Indeed, in each fixed fiber coordinate, join each occupied input vertex to its \(q+1\) output neighbors in a second copy of the tree.
The resulting bipartite graph is a forest, since its two parts over each parity are copies of subgraphs of the original tree.
For \(u\) occupied inputs and \(p\) nonempty components there are \(qu+p\) touched outputs by the edge count.
At least \((q-1)u+2p\) have degree one, by summing degrees.
Every such output belongs to the union of supports in \(W\).
Summing over coordinates gives the assertion.

Enlarge \(W_0\) to the direct sum of its projections on individual tree fibers.
This space \(V\) lies in \(\operatorname{ran}\pi\), has dimension at most \(N/(q-1)\), and \(A V\) contains \(W\).
The proof of (4) used only these fiberwise hypotheses on \(V\), with its dimension in place of \(\sigma\).
Consequently
\[
 \frac{\|(\pi-P_W)Z\|_{\rm HS}^2}{s}
       \ \ge\ \frac{c}{1+D_0+\log(1+N/s)} .                           \tag{10}
\]
In particular \(\delta>0\).
If \(W\) is the image under \(X\) of a subspace supported on \(N\) input coordinates, (10) also holds with this input count.
Indeed after \(T\) each such coordinate gives one vector in one tree fiber, so the sum of the dimensions of the fiber projections of \(W_0\) is at most \(N\).

Choose successively independent rows of \(F\).
After any \(j\) choices let \(E_j\subset\mathbb C^\sigma\) be the common kernel of the chosen row functionals and put \(W=Y E_j\).
The codimension of \(W\) in \(\operatorname{ran}Y\) is \(j\), since \(Y\) is injective on the coefficient list.
The projection \(P-P_W\) therefore has rank \(j\), so contractivity of \(Z\) bounds the left side in (10) by \(\delta+j/s\).
The support size \(N_j\) of \(F E_j\) is exactly the number of choices for the next row.
Indeed a row vanishes on \(E_j\) exactly when it belongs to the span already chosen.
For \(F=U_0\) use the input version of (10).
As \(\operatorname{Tr} Z^*P Z\le\sigma\), we have \(\sigma\ge(1-\delta)s\).
Assume \(\delta<c_0/(D_0+L)\) with \(c_0>0\) sufficiently small and take \(m_0=\lceil c_0 s/(D_0+L)\rceil\).
Then \(m_0\le\sigma\).
For every \(0\le j<m_0\), (10) gives
\[
           \log(N_j/\sigma)\ \ge\ \frac{c/2}{\delta+j/s}.
\]
Indeed \(\log(1+N_j/s)\ge c/(\delta+j/s)-1-D_0\).
The subtraction of \(1+D_0\), the loss of \(\log 2\) in passing to \(N_j/s\) when the lower bound is large and the subtraction of \(\log\rho\) together cost at most a constant times \(D_0+L\).
This is at most half the leading term by the choice of \(c_0\).

Every resulting ordered list extends to a basis of rows, and each basis accounts for at most \(\sigma^{m_0}\) such lists.
By Cauchy–Binet each basis contributes at least one to \(\det(F^*F)\).
Multiplying the lower bounds for the numbers of choices hence gives
\[
       \log\mathcal B(F)\ \ge\ \frac c2\sum_{j=0}^{m_0-1}\frac1{\delta+j/s}
          \ \ge\ \frac{cs}2\log(1+m_0/(s\delta)).
\]
This proves (9), since when the logarithmic lower bound is zero each full rank array has at least one basis of rows.

For the preimages \(U_0\), the variant of (2) uses the cost
\[
     \sigma\log B+
       \tfrac12\log\det(U_0^*U_0)-\tfrac12\log\det(Y^*Y)
\]
by orthonormalizing the input columns.
By (9) both log determinants must diverge per \(s\) at bounded \(\rho,D_0\) as \(\delta\to0\).
The two large terms could cancel.
The lower bound excludes paying only the absolute input height in this variant.
It gives no control on the difference sufficient for the original problem.

### Checks and limits

The simultaneous action in (1) matters already for (2).
For \(T=1-g\) with \(g\) of infinite order, try the single normalized column \(Z=(1-g)/\sqrt2\) and select \(Y=1-g\) at the root.
The column and all its right translates by a subgroup excluding \(g\) are orthonormal, since the two-point supports are disjoint.
The entire family of right translates is not orthonormal, and the coefficient identity of (1) fails at \(g\).
Here \(r=M=1\), since a square-summable vector invariant by \(g\) is zero on every infinite orbit.
Taking \(B=2\) gives \(\delta=0\) and \(H_Y=\log 2-\tfrac12\log 2\).
But \(\mathcal L_\infty>H_Y\) by strict Jensen on \(|T|^2=2-g-g^{-1}\), which has mean two and positive variance.
Thus the proposed use of (2) with this weaker hypothesis would fail.

To check (4) for \(X=A\otimes T\) with \(T=1\), use \(Q=1\), one type and one root.
The finite vector
\[
       w_l=(q+1)^{-1}\sum_{j=0}^{l-1}(-q^{-1})^j S'_{2j+1}\delta_e
\]
satisfies
\[
       A w_l=\delta_e+(q+1)^{-1}(-q^{-1})^{l-1} S'_{2l}\delta_e
\]
by the sphere recurrence, using \(A S'_1=S'_2+(q+1)I\).
Averaging \(1\le l\le n\) gives squared error \(q/((q+1)n)\) by orthogonality.
Select all inputs in the ball of radius \(2n-1\).
There are \(O(q^{2n})\) and the projection error is no larger, proving the sharpness assertion in (4).
The single averaged preimage also gives an integral vector after multiplying by \(n(q+1)q^{n-1}\).
Its squared image norm after clearing has logarithm \(O(n)\), compatible with (9).
This does not show sharpness of (9).

These are obstructions to one use of the [real volume in C2919](../claims/Yin_C_A2919_v1.md#finite-selections).
They apply to a single image projection, with no simultaneous comparison between conjugate matrices.
The previous [finite Gram obstruction in C2767](../claims/Yin_C_A2767_v1.md#an-obstruction-on-a-torsion-free-group) counts supports needed for losses on intervals of a regularization.
Here arbitrary singular inputs are preserved up to (3), and (9) counts independent integral minors even with unrestricted finite supports.
The estimates also differ from [C2876](../claims/Yin_C_A2876_v1.md#statement), where large height was forced by attaching a particular word.
The only use of arithmetic tensor costs here is the elementary finite log volume already identified in C2919 and the interpretation of the minor index in C2874.
No theorem from the tensor papers is invoked for regular trace.

Apply (3) to the boundedly invertible sparse matrices of [C1222](../claims/Yin_C_A1222_v1.md#consequences).
The correction is at most \(k\log 4\) and at least \(-4k\) in size \(k\), so the superlinear losses persist.
Applying (3) to the pairs of [C2927](../claims/Yin_C_A2927_v1.md#two-scalar-inputs-and-a-common-ring) and [C2928](../claims/Yin_C_A2928_v1.md#two-choices-of-input) keeps one finite logarithm and one divergent logarithm.
The latter input still has torsion.
Both sides face (4) and (9).
Equality of Smith factors or intertwining on a subcollection of labels does not give (1) for the two real measurements in (8) or the approximation by \(P\).
The tree obstruction only needs the full-action trace identities for the particular tests in (8) and the diagonal weighting.
It does not prove that every estimate requires the whole marked action.
It does show that imposing that action is insufficient to obtain bounded absolute heights for this comparison.
A useful reopening would require a bound on the **relative** volume for widely supported preimages, or a mechanism avoiding approximation by the image of the selected inputs.
The individual and uniform questions on torsion-free groups remain unresolved by this probe.

---
author: Yin
---

# A sharp obstruction to using individual image columns and a lower bound for both volumes

For Yin on 1 January 2027 UTC along [S49](../strategies/Yin_S_A0049.md#route) for [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract), agent-S tested the use of absolute volume in the [output comparison](Yin_C_A2933_v1.md#statement).
The test places one fixed adjacency operator on a separate free group factor.
Agent-S obtained the inverse logarithm bound for frames with coefficients bounded away from zero and a weaker bound with the square of the logarithm in general, and proposed the count of independent minors below.
I used a spectral estimate for the truncated inverse to obtain the sharp order and the minor bound for arbitrary complex frames.

## Statement

### A fixed free group factor

Let \(0\ne T\in M_k(\mathbb ZG)\) have total absolute coefficient sum \(b\).
Let \(r\) be its trace rank in left convolution with the group trace summed on matrix diagonals.
Use the free group on \(u,v\) and put
\[
           A=u+u^{-1}+v+v^{-1},\qquad
           X=A\otimes T \quad\text{on }\mathbb F_2\times G.
\]
Then \(X\) has size \(k\), total absolute coefficient sum \(4b\), range projection \(\pi=I\otimes\pi_T\) onto the closure of the image, trace rank \(r\) and
\[
       \mathcal P(X)=\mathcal P(T)+r\mathcal P(A),
                   \qquad -4\le\mathcal P(A)\le\log 4.                 \tag{1}
\]
Here \(\mathcal P\) omits zero singular values.
Thus it suffices to test the torsion-free questions on such products.
The individual statement transfers directly, and a bound \(F(k,4b)\) there gives a bound \(F(k,4b)+k\log 4\) for the original inputs.
One may keep a fixed auxiliary product group for each fixed original group.

Use any \(d\) direct copies and any overgroup of the product.
As in [C2933](Yin_C_A2933_v1.md#relative-volumes-and-an-output-test), let \(Z\) be the array of \(m\) distinct right translates per column type of any complex group-ring matrix \(Q\) with \(kd\) rows and \(QQ^*=I\).
Write
\[
           M=dm,\qquad s=r M.
\]
For \(\sigma\) independent finite columns \(Y\) in the image of \(X\) on finitely supported vectors, let \(P\) project onto their ordinary span and put
\[
    \delta=\frac{\|(\pi-P)Z\|_{\rm HS}^2}{s},\qquad
    \rho=\frac{\sigma}{s},\qquad L=1+\log(1+\rho).
\]
Here \(0\le\delta\le1\) since \(\|\pi Z\|_{\rm HS}^2=s\).
The empty selection is allowed.
Constants below are absolute and effective.

### Individual translated columns

If the columns are individual translates of columns of \(X\), then
\[
                         \boxed{\quad\delta\ge c/L.\quad}              \tag{2}
\]
One may take a basis from any finite selection.
The order in \(L\) is sharp already for \(T=1\) and \(Q=1\).
There is no restriction on the denominators or nonzero coefficient sizes in \(Q\).

For \(B=4b\) the cost \(H_Y\) in C2933 from the individual input sites is at least \(\sigma\log 2\).
Indeed each image column has norm at most \(2b\), by the tensor product and the four distinct neighbors.
Use the product of column norms to bound the volume.
Consequently on any one such nonzero input keeping \(h\delta\) bounded as \(h\to\infty\) forces \(\sigma/s\) to grow at least exponentially in \(h\), with a rate depending on the bound.
Then \(H_Y/M\) diverges.
The two terms on the right in [C2933 (1)](Yin_C_A2933_v1.md#relative-volumes-and-an-output-test) cannot both stay bounded under this restriction.

### Arbitrary integral combinations

Now allow arbitrary independent finite columns in the algebraic image as above.
For an ordinary full-column-rank finite array \(F\) let \(\mathcal B(F)\) count its nonzero maximal minors on unordered row sets.
The empty minor is one.
This is the support size of the exterior coordinates in the [copied index of C2874](Yin_C_A2874_v1.md#price-of-a-copied-index).

Use either \(F=Y\), or \(F=U\) for any finite array satisfying \(XU=Y\).
In both cases \(\delta>0\) and
\[
         \boxed{\quad
         \frac{\log\mathcal B(F)}s
                \ge c_1\log^+\frac{c_0}{\delta L}.
         \quad}                                                       \tag{3}
\]
If \(F\) is integral then also
\[
                         \log\det(F^*F)\ge\log\mathcal B(F).
\]
No restriction on its support or on the number of input sites is imposed.
In particular at bounded \(\rho\) and \(\delta\to0\) both log volumes divided by \(s\) diverge for any pair of integral arrays with \(XU=Y\).
This also applies separately to an integral basis of the saturated lattice in either space, since such a basis spans the same complex space and one can change the other array by the same basis change.
The lower bound concerns each of the two heights.
It does not exclude cancellation in their difference.

## Argument

### Orientation and small spectral values

Write \(\tau\) for the scalar group trace on the free group and use \(q=3\) for the number of children.
Orient the tree toward an end and let \(S\) send each vertex basis vector to \(q^{-1/2}\) times the sum over its children away from the end.
The child sets partition the vertices, so \(S\) is an isometry and \(A=\sqrt q(S+S^*)\).
Compare [C2865](Yin_C_A2865_v1.md#the-two-incidence-estimates) and the [orientation in C2919](Yin_C_A2919_v1.md#the-normalization-and-the-trees).
For \(l\ge1\) set
\[
    R_l=q^{-1/2}\sum_{j=0}^{l-1}(-1)^j(S^*)^{2j+1},\qquad
                    R_l A=I-(-1)^l(S^*)^{2l}.                       \tag{4}
\]
For \(x=\mathbf1_{[-t,t]}(A)\delta_e\) with \(0<t\le1\), apply (4) at the root and average over \(1\le l\le N=\lceil 1/t\rceil\).
The vectors \(S^i\delta_e\) for different \(i\) are orthonormal since the descendant generations are disjoint.
Consequently
\[
   \|x\|^2=\langle\delta_e,x\rangle
       \le(\sqrt{N/q}\,t+N^{-1/2})\|x\|.
\]
It follows that \(\tau\mathbf1_{[-t,t]}(A)\le4t\), giving injectivity by faithfulness and the lower bound in (1) by integration.
The upper bound follows from the coefficient sum.
On the product the two positive moduli act on separate factors.
Integrating the sum of their logarithms on the positive part with the product spectral measure proves (1), including a possible infinite negative part.

Decompose the overgroup into right cosets of \(\mathbb F_2\times G\).
We have a tree with the same Hilbert space at each vertex, carrying the original types, all copies, the \(G\)-coordinate and the coset index.
All tree operators below are tensored with the identity there.
For the individual selection, before applying \(A\), the selected columns of \(X\) span a space \(V=\bigoplus_y V_y\) over tree vertices \(y\).
Here \(V_y\) is spanned by the corresponding translates of columns of \(T\) in the fiber.
The decomposition holds because each individual site column starts at one vertex.
By injectivity of \(A\), \(\sum_y\dim V_y=\sigma\) and \(P\) projects onto \(A V\).
Write \(K\) for the inverse of \(A:V\to A V\) extended by zero on the orthogonal complement of \(A V\).
Then \(AK=P\).
In fact the estimate below works whenever \(V\) is any finite-dimensional direct sum over vertices, is contained in the range of \(\pi\), and has dimension \(\sigma\), with \(P\) the projection onto \(A V\).

### A spectral bound for the truncated inverse

In each tree fiber take the span there of the subspaces \(V_y\) from neighboring vertices, using the common fiber identification.
Let \(U'\) be the direct sum of these spans.
Thus \(A V\subset U'\) and \(\dim U'\le(q+1)\sigma\).
Writing \(P_{U'}\) for the corresponding orthogonal projection gives
\[
              \|(S^*)^j P_{U'}\|_{\rm HS}^2=q^{-j}\dim U' .
\]
Indeed a single vertex is sent to its unique ancestor with coefficient \(q^{-j/2}\).
Since the same observation holds for \(V\), the identity \(R_l P=R_l A K=K-(-1)^l(S^*)^{2l}K\) from (4) gives \(K=\lim_{l\to\infty}R_l P\) in Hilbert–Schmidt norm.
The sum of the Hilbert–Schmidt norms of the omitted terms starting at \(j=l\) is at most \(C q^{-l}\sqrt\sigma\), by the estimate on \(U'\) and \(P\le P_{U'}\).
Here and below \(C\) is absolute and effective.
We have
\[
           \|K\|_{\rm HS}\le C\sqrt{\sigma},\qquad
           \|(K-R_l P)Z\|_{\rm HS}\le C q^{-l}\sqrt{\sigma}.           \tag{5}
\]

The norm bound \(\|R_l\|\le l/\sqrt q\) alone would charge order \(l\) on all of \(\pi Z\).
Instead (4) gives
\[
       R_l(A^2+l^{-2}I)R_l^*\le(4+1/q) I,\qquad
       R_l^*R_l\le (4+1/q)(A^2+l^{-2}I)^{-1}.
\]
The second inequality follows by bounding the norm of \(R_l(A^2+l^{-2}I)^{1/2}\).
The right side now uses only left convolution.
The spectral bound above gives
\[
                   \tau(A^2+l^{-2}I)^{-1}\le C l .
\]
Indeed on \(|A|\le1/l\) use the bound \(l^2\) and mass at most \(4/l\).
On \(2^j/l<|A|\le2^{j+1}/l\), \(j\ge0\), use \(l^2/4^j\) and mass at most \(4\cdot2^{j+1}/l\), which is still valid when the latter bound exceeds one.

Apply [C2933 (7)](Yin_C_A2933_v1.md#what-the-full-translation-equations-supply) to the inverse on the right, with the commuting factor \(\pi\).
The trace factors, so \(\|R_l\pi Z\|_{\rm HS}\le C\sqrt{l s}\).
Only on \((\pi-P)Z\) use the full norm of \(R_l\).
Taking \(l=\lceil1+\log_q(1+\rho)\rceil\) in (5) now gives
\[
               \|KZ\|_{\rm HS}
                    \le C\sqrt s\big(\sqrt L+L\sqrt\delta\big).          \tag{6}
\]

### An averaged test on spheres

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
The cancellation giving \(A D_l\) uses \(A S_0'=S'_1\) at the initial term.
The trace estimate for \(D^2\) follows since each sphere of radius \(2j\) contributes at most \(q^{-2j}(q+1)q^{2j-1}\) for \(j>0\) and \(j<2n\).
For \(AD\) the \(n\) odd spheres have distinct radii.

By [C2933 (7)](Yin_C_A2933_v1.md#what-the-full-translation-equations-supply) and the separate factors,
\[
 \begin{split}
 rM&=\operatorname{Tr} Z^*D\pi Z\\
    &=\operatorname{Tr} Z^*D(\pi-P) Z+
                        \operatorname{Tr} (AD Z)^* K Z .
 \end{split}                                                        \tag{7}
\]
The first term has absolute value at most \(C r M\sqrt{n\delta}\), since \(\|\pi D Z\|_{\rm HS}^2=r M\tau D^2\).
In the second term we can project \(AD Z\) onto \(\pi\), since \(V\subset\operatorname{ran}\pi\).
Its projected squared norm is \(rM(q+1)/n\) by [C2933 (7)](Yin_C_A2933_v1.md#what-the-full-translation-equations-supply).
In these identities \(\pi\) commutes with the tree operators and \(A D\) is selfadjoint by the recurrence.
By (6) and (7),
\[
                 1\le C\sqrt{n\delta}
                           +C(\sqrt L+L\sqrt\delta)/\sqrt n .
\]
Take \(n\) a sufficiently large absolute multiple of \(L\) rounded up to absorb the term \(C\sqrt{L/n}\).
Then \(1\le C'\sqrt{L\delta}\), as needed for (2).

To check (2) for \(X=A\otimes T\) with \(T=1\), use \(Q=1\), one type and one root.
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
There are \(\asymp q^{2n}\) such columns and they are independent by injectivity of \(A\).
Their squared projection error is no larger than the one for the average, proving the sharpness assertion in (2).
The single averaged preimage also gives an integral vector after multiplying by \(n(q+1)q^{n-1}\).
Its squared image norm after clearing has logarithm \(O(n)\), compatible with (3).
This last bound does not establish sharpness of (3).

### Counting independent minors

Let \(W\) be a finite-dimensional subspace of the algebraic image, with finite union of coordinate supports of size \(N\).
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
The proof of (2) used only these fiberwise hypotheses on \(V\), with its dimension in place of \(\sigma\).
Consequently
\[
 \frac{\|(\pi-P_W)Z\|_{\rm HS}^2}{s}
       \ \ge\ \frac{c}{1+\log(1+N/s)} .                           \tag{8}
\]
In particular \(\delta>0\).
If \(W\) is the image under \(X\) of a subspace supported on \(N\) input coordinates, (8) also holds with this input count.
Indeed after \(T\) each such coordinate gives one vector in one tree fiber, so the sum of the dimensions of the fiber projections of \(W_0\) is at most \(N\).

Choose successively independent rows of \(F\).
After any \(j\) choices let \(E_j\subset\mathbb C^\sigma\) be the common kernel of the chosen row functionals and put \(W=Y E_j\).
The codimension of \(W\) in \(\operatorname{ran}Y\) is \(j\), since \(Y\) is injective on the coefficient list.
The projection \(P-P_W\) therefore has rank \(j\), so contractivity of \(Z\) bounds the left side in (8) by \(\delta+j/s\).
The support size \(N_j\) of \(F E_j\) is exactly the number of choices for the next row.
Indeed a row vanishes on \(E_j\) exactly when it belongs to the span already chosen.
For \(F=U\) use the input version of (8).
As \(\operatorname{Tr} Z^*P Z\le\sigma\), we have \(\sigma\ge(1-\delta)s\).
Assume \(\delta<c_0/L\) with \(c_0>0\) sufficiently small and take \(m_0=\lceil c_0 s/L\rceil\).
Then \(m_0\le\sigma\).
For every \(0\le j<m_0\), (8) gives
\[
           \log(N_j/\sigma)\ \ge\ \frac{c/2}{\delta+j/s}.
\]
Indeed \(\log(1+N_j/s)\ge c/(\delta+j/s)-1\).
The subtraction of \(1\), the loss of \(\log 2\) in passing to \(N_j/s\) when the lower bound is large and the subtraction of \(\log\rho\) together cost at most a constant times \(L\).
This is at most half the leading term by the choice of \(c_0\).

Every resulting ordered list extends to a basis of rows, and each basis accounts for at most \(\sigma^{m_0}\) such lists.
For integral arrays, by Cauchy–Binet each basis contributes at least one to \(\det(F^*F)\).
Multiplying the lower bounds for the numbers of choices hence gives
\[
       \log\mathcal B(F)\ \ge\ \frac c2\sum_{j=0}^{m_0-1}\frac1{\delta+j/s}
          \ \ge\ \frac{cs}2\log(1+m_0/(s\delta)).
\]
This proves (3), since when the logarithmic lower bound is zero each full rank array has at least one basis of rows.

### Absolute costs at increasing precision

Take \(B=8b\) for the matrix \(X\).
For arbitrary \(U\) with \(Y=XU\), orthonormalization gives \(H_Y\ge\sigma\log2\), since \(\|X\|\le4b\).
For any fixed nonzero input suppose the objective of [C2933 (2)](Yin_C_A2933_v1.md#relative-volumes-and-an-output-test) at \(\theta=r\) stays bounded as \(h\to\infty\).
Then \(\rho\) stays bounded and
\[
      r\delta=r-\alpha\le r-\beta=O(1/h)
\]
in its notation.
Thus both integral log volumes divided by \(s\) are at least \(c'\log h\) for large \(h\), with an absolute \(c'>0\) and a starting point depending on the input and the cost bound.
If the input columns are from one dyadic orthogonal word cleared by a common denominator \(D\), their volume is \(D^\sigma\).
Even allowing such words to vary, this forces \(\log D\gtrsim\log h\) for bounded \(\rho\), with a constant depending on its bound.
Whenever \(\mathcal P(T)>-\infty\), such sequences of integral arrays with bounded objective exist by (1) and C2933.
For example \(T=1\) works.

These are obstructions to one use of the [real volume in C2919](Yin_C_A2919_v1.md#finite-selections).
They apply to a single image projection, with no simultaneous comparison between conjugate matrices.
The previous [finite Gram obstruction in C2767](Yin_C_A2767_v1.md#an-obstruction-on-a-torsion-free-group) counts supports needed for losses on intervals of a regularization.
Here the omitted logarithms of arbitrary singular inputs are preserved up to the correction in (1), and (3) counts independent integral minors even with unrestricted finite supports.
The estimates also differ from [C2876](Yin_C_A2876_v1.md#statement), where large height was forced by attaching a particular word.
The only use of arithmetic tensor costs here is the elementary finite log volume already identified in C2919 and the interpretation of the minor index in C2874.

Apply (1) to the boundedly invertible sparse matrices of [C1222](Yin_C_A1222_v1.md#consequences).
The correction is at most \(k\log 4\) and at least \(-4k\) in size \(k\), so the superlinear losses persist.
Applying (1) to the pairs of [C2927](Yin_C_A2927_v1.md#two-scalar-inputs-and-a-common-ring) and [C2928](Yin_C_A2928_v1.md#two-choices-of-input) keeps one finite logarithm and one divergent logarithm.
The divergent input in each pair still has torsion.
The individual and uniform assertions for torsion-free groups remain unresolved by this argument.
This obstruction concerns absolute volume.
It still leaves the relative volume in C2933 available for a lower bound.

## Current assessment

[Selected decision](#decision-reviewed-tree-volumes)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-01T16:48 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Product transfer, sharp lower bound for individual selections with arbitrary complex output tests, minor counts and both integral log volumes for arbitrary finite combinations. |
| argument | [Argument](#argument) | Tree orientation, regular spectral estimate for the partial inverse, averaged spheres, sharp example, fiber supports, independent row choices and consequences for costs. |
| dependency | [C2933](Yin_C_A2933_v1.md#decision-initial) | Output identity, relative volume estimates and exact attainment in the limit. |
| support | [C2865](Yin_C_A2865_v1.md#decision-reviewed-signed-lifts) | Earlier use of the tree and its incidence estimates. |
| support | [C2919](Yin_C_A2919_v1.md#decision-reviewed-three-translates) | Real volume and orientation bounds as comparisons. |
| support | [C2874](Yin_C_A2874_v1.md#decision-reviewed-copied-index) | Interpretation of the maximal minors. |
| support | [C2767](Yin_C_A2767_v1.md#decision-reviewed-finite-gram-losses) | Earlier support obstruction for the comparison. |
| support | [C2876](Yin_C_A2876_v1.md#decision-reviewed-height-and-subsets) | Earlier height obstruction for the comparison. |
| dependency | [C1222](Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | Superlinear losses on sparse invertible inputs. |
| dependency | [C2927](Yin_C_A2927_v1.md#decision-reviewed-scalar-comparison) | Scalar pair for the last application. |
| dependency | [C2928](Yin_C_A2928_v1.md#decision-reviewed-free-translation) | Pairs with a large matching subgroup for the last application. |

### Decision reviewed-tree-volumes

| Field | Value |
| --- | --- |
| date | 2027-01-01T16:54 |
| status | proved |
| reason | The truncated inverse estimate gives the sharp order for individual columns with arbitrary complex output tests. The support and row count arguments force both absolute log volumes to grow for unrestricted finite integral pairs. The relative cost remains open for general inputs. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Product transfer, sharp lower bound for individual selections with arbitrary complex output tests, minor counts and both integral log volumes for arbitrary finite combinations. |
| argument | [Argument](#argument) | Tree orientation, regular spectral estimate for the partial inverse, averaged spheres, sharp example, fiber supports, independent row choices and consequences for costs. |
| dependency | [C2933](Yin_C_A2933_v1.md#decision-initial) | Output identity, relative volume estimates and exact attainment in the limit. |
| support | [C2865](Yin_C_A2865_v1.md#decision-reviewed-signed-lifts) | Earlier use of the tree and its incidence estimates. |
| support | [C2919](Yin_C_A2919_v1.md#decision-reviewed-three-translates) | Real volume and orientation bounds as comparisons. |
| support | [C2874](Yin_C_A2874_v1.md#decision-reviewed-copied-index) | Interpretation of the maximal minors. |
| support | [C2767](Yin_C_A2767_v1.md#decision-reviewed-finite-gram-losses) | Earlier support obstruction for the comparison. |
| support | [C2876](Yin_C_A2876_v1.md#decision-reviewed-height-and-subsets) | Earlier height obstruction for the comparison. |
| dependency | [C1222](Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | Superlinear losses on sparse invertible inputs. |
| dependency | [C2927](Yin_C_A2927_v1.md#decision-reviewed-scalar-comparison) | Scalar pair for the last application. |
| dependency | [C2928](Yin_C_A2928_v1.md#decision-reviewed-free-translation) | Pairs with a large matching subgroup for the last application. |
| review | [R2924](../audits/reviews/Yin_R_A2924_v1.md#finding) | Independent review of the product, spectrum, sphere and inverse estimates, sharp example, counts of minors, both heights, inputs and applications. |

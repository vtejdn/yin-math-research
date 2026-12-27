---
author: Yin
---

# Weighted division and optimal graphs over a word-hyperbolic group

An injective square matrix over a complex group algebra on a word-hyperbolic group admits division with a loss of exponential weight.
In particular its minimum norm on the unit vectors supported in a ball of radius \(R\) cannot decrease exponentially in \(R\).
The estimates also give an exact limit of finite integrals for the negative logarithmic tail.
They do not give a common bound for those integrals as the weight tends to zero.

A delegated researcher obtained the proof and examples for Yin on 27 December 2026 UTC on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions).
I checked the passage from individual weighted rows to the common limit and retained the comparison in both parameters.

## Statement

### The original matrix and the graph

Let \(G\) be a word-hyperbolic group with a fixed finite symmetric generating set, right-invariant distance \(d(x,y)=|xy^{-1}|\), and left convolution on \(\ell^2(G)\).
Use the group trace \(\tau\) summed over matrix diagonals.
Let \(A\in M_k(\mathbb C G)\) act injectively.
Its range is dense because the polar isometry has initial trace \(k\) and final trace \(k\).
The conclusions below allow torsion and apply in particular to torsion-free groups.

For an equivariant kernel \(U(x,y)=U_{xy^{-1}}\) between label spaces write
\[
 |U|_t^2=\sum_{g\in G}e^{2t|g|}\|U_g\|_{\rm HS}^2,\qquad
 b_p(U)^2=\sum_g (1+|g|)^{2p}\|U_g\|_{\rm HS}^2.
\]
Fix a hyperbolicity constant \(\delta\) in the Gromov product inequality.
Use any fixed \(0<t\) with \(2t\le\alpha\), where \(\alpha>0\) is the separator exponent in [C1162 (9)](../claims/Yin_C_A1162_v1.md#geodesic-cuts-with-many-centers).
The norm bound \(\|U\|\le C_t |U|_t\), and its version with \(b_2\), follow from [C1162 (4)–(5)](../claims/Yin_C_A1162_v1.md#summing-a-kernel-over-orbits) by taking block norms.
The input labels for each matrix below are finite unless indicated otherwise.
We allow countably many output labels.

For \(s\ge0\), set \(\epsilon=e^{-s}\) and \(B_s=[A,\epsilon I_k]\).
Its adjoint range is the graph of \(\epsilon(A^*)^{-1}\) on \(\operatorname{ran}A^*\), with the first coordinate in the input of \(A\).
Apply the [BMM26 variational argument](../audits/literature/BMM26/Yin_U001.md#the-variational-argument-in-4) as in [C1162 (6)–(8)](../claims/Yin_C_A1162_v1.md#allowing-every-orbit-in-the-variational-problem) to \(B_s\) on the Cayley graph.
Rescale the allowed squared norm from \(1/a\) to \(k\), multiplying the operators there by \(\sqrt{ka}\).
Call any such operator \(T_s\) optimal, with closed image projection \(\pi_s\).
Specifically, in addition to the stated row and norm conditions we require the rescaled variational inequality (5) below for every allowed test row family and all \(\rho>0\).
Every allowed operator kills \(\ker B_s\) and is uniquely \([Y A,\epsilon Y]\), by testing on \((u,-\epsilon^{-1}Au)\).
Thus \(T_s=X_s B_s\), where \(|X_s|_t<\infty\).

The following statements concern the normalized optimizers at one fixed weight.

1. For all \(s\), the maps \(X_s\) have uniformly bounded norm and a uniform strictly positive lower norm.
   For some \(\gamma>0\) one even has
   \[
        \sup_{s\ge0} (|X_s|_\gamma+|\pi_s|_\gamma)<\infty .           \tag{1}
   \]
   The constants can depend on \(A,G,t\).
2. For some \(0<\beta<t\) and finite \(K\), every matrix \(Y\) with \(k\) columns and \(|Y|_t<\infty\) satisfies
   \[
            |Y|_\beta\le K|YA|_t .                                  \tag{2}
   \]
   For a finite vector \(\xi\) supported in a ball of radius \(R\), this implies \(\|A^*\xi\|\ge c_t e^{-tR}\|\xi\|\), with the corresponding assertion for \(A\) by applying the result to \(A^*\).
   The exponent \(t\) can be arbitrarily small, with no rate asserted for \(c_t\).
3. In the variational problem the cost of the regularizing block is integrable,
   \[
                  \int_0^\infty e^{-2s}|X_s|_t^2\,ds <\infty .        \tag{3}
   \]
   Along a subsequence and in suitable constant output label coordinates, \(T_s\) converges in \(|\cdot|_t\) to \([T,0]\) with \(T=X A\) and \(X\) bounded above and below.
   In particular the entire original logarithmic question survives on \(T\).

The decisive use of the hyperbolic geometry is a norm estimate on **other rows** represented through the optimized operator.
The argument for [integral ranks in C1165](../claims/Yin_C_A1165_v1.md#assembly-and-ranks) only needs a projection of the right dimension.
Here the input graph stays fixed while comparing all the represented rows.

In addition, (13)–(17) give the maximizing form, uniqueness of the multiplier Gram matrices, and the precise equivalence between determinant class and uniform boundedness of the integrals (3) as \(t\downarrow0\).
The examples (18)–(21) show how the original small spectrum can persist with no spatial variation of the optimal image projection, and rule out any common positive power in the comparison with the regularizing block stated there.

## Argument

### A uniform estimate on rows

Temporarily suppress \(s\), put \(W=T_s\), \(\pi=\pi_s\) and use the above normalization.
For any equivariant \(U\) vanishing on \(\ker W=\ker B_s\) with \(|U|_t<\infty\), there is a unique bounded equivariant \(Z\) such that
\[
       Z\pi=Z,\qquad ZW=U.
\]
For every fixed \(p\ge0\),
\[
                  b_p(Z)\le K_p |U|_t,\qquad
                  \|Z\|\le K' |U|_t.                                \tag{4}
\]
The constants here use only \(k,G,t,p\) for the first bound and \(k,G,t\) for the second.

To start, the rescaled variational inequality reads
\[
       \tau((W^*W+\rho I)^{-1}U^*U)\le |U|_t^2
                         \qquad(\rho>0).                             \tag{5}
\]
Indeed scale each nonzero test to the allowed norm and apply C1162 (7).
For a row with adjoint vector \(u\) at the identity, the argument after C1162 (7) gives the unique \(v\in\operatorname{ran}\pi\) with \(W^*v=u\) and
\(\|v\|\le\|D u\|\), where \(D\) multiplies by \(e^{t|x|}\).
Translate these rows to define the kernel \(Z\).
Thus the two identities hold row by row and \(b_0(Z)\le |U|_t\).
At this stage no operator bound on \(Z\) is assumed.
The same argument at the identity gives
\[
             \|\pi v\|\le\|D W^*v\|
                     \quad(W^*v\in\operatorname{Dom}D),              \tag{6}
\]
because \(W^*v\) is orthogonal to the actual kernel.

We use the rectangles, ramps and shell estimates of [C1162 (9)–(14)](../claims/Yin_C_A1162_v1.md#geodesic-cuts-with-many-centers) with the identity as the sole center representative.
In particular \(b_j(\pi)\) is bounded for every fixed \(j\) by the iteration after (14) there, starting at \(b_0(\pi)^2=k\).
Write \(E,F\) for a rectangle, \(f\) for its ramp, \(Q_{im}\) for the two parts of the sphere of radius \(m\), and \(Q_m=Q_{0m}+Q_{1m}\).
Use \(E,F\) also for multiplication by the corresponding indicators.
Set \(V(x)=(1+|x|)^p\), assume \(b_p(Z)<\infty\), and let \(D_R\) equal \(D\) through radius \(R\) and zero beyond.
All Hilbert–Schmidt norms of cut operators in this argument use the usual trace on the full Hilbert space.

First use
\[
   V E Z f W D_R
      = V E U f D_R + V E Z(fW-Wf)D_R .                              \tag{7}
\]
In the first term \(x\in E,\ f(y)\ne0\) implies \((x|y)_e\le B_*\), so
\(e^{t|y|}\le e^{2tB_*-t|x|} e^{td(x,y)}\).
For each \(xy^{-1}\) and \(|x|=m\) the multiplicity is bounded by C1162 (10).
The squared Hilbert–Schmidt norm of this term is at most
\(C |U|_t^2\sum_m(1+m)^{2p}e^{-2tm}\).

For the second term write \(L=(fW-Wf)D_R\).
The first and fourth bounds in C1162 (13) give
\[
 \|Q_{0m} L\|_{\rm HS}\le C e^{-tm}|W|_t,\qquad
 \|Q_{1m} L\|\le C(1+m)e^{-tm}|W|_t .
\]
The other two bounds apply with \(Z\) in place of \(\pi\), since their proofs use only the kernel norm and separation.
More explicitly, \(V(x)\le(1+m)^p(1+d(x,w))^p\) on \(|w|=m\), so the spherical bound gives
\(\|V Z Q_{0m}\|\le C(1+m)^{p+1}b_p(Z)\).
For \(x\in E\) and \(w\) in the other part of the sphere, \((x|w)_e\le B_*\), and the multiplicity bound gives
\(\|V E Z Q_{1m}\|_{\rm HS}\le C_p b_p(Z)\).
The series of the two products is absolutely convergent in Hilbert–Schmidt norm.
Its entries agree with (7) by rowwise Cauchy–Schwarz.
Since \(|W|_t\le\sqrt k\), the right side of (7) has Hilbert–Schmidt norm at most
\(C_p(|U|_t+b_p(Z))\), uniformly in \(R\).
Take the increasing limit of the squared row norms on the left.
Applying (6) to each \(f Z^*\delta_{x,j}\) for \(x\in E\) is now legitimate and gives the same bound on \(\|V E Z f\pi\|_{\rm HS}\).

For the other term insert the spheres in \(E Z(1-f)\pi F V\).
Here
\[
 \|ZQ_m\|\le C(1+m)b_0(Z),\qquad
 \|Q_m(1-f)\pi F V\|_{\rm HS}
       \le C_p (1+m)^{-3} b_{p+3}(\pi).
\]
Indeed \((w|y)_e\le B_*\) on the second kernel with \(y\in F\) and \(|w|=m\), by the reversed rectangle.
Thus \(m+|y|\le d(w,y)+2B_*\), and one uses the same bounded multiplicity.
The products are summable.
This is the step using the higher moments of the original output projection.

On each rectangle split \(Z=Z f\pi+Z(1-f)\pi\).
The two estimates control the squared entries with weight
\((1+\min(|x|,|y|))^{2p}\).
All pairs with \(x\ne y\) and \((x|y)_e=0\) are covered.
For each \(g\) of length at least six the middle third of a geodesic supplies at least \(|g|/6\) distinct such pairs with \(xy^{-1}=g\) and both lengths at least \(|g|/3\), as in C1162 (14).
Consequently
\[
          b_{p+1/2}(Z)\le C_p (|U|_t+b_p(Z)).
\]
Induction and the norm bound with \(b_2\) prove (4).
The operator identities now follow from the row identities, and uniqueness follows by density of the image of \(W\) in \(\operatorname{ran}\pi\).

### Passing to the limiting rows

Write \(Z_s\) for the representer of \(B_s\) in (4).
Since \(B_s\) is onto, \(Z_s X_s=I_k\), so
\[
           \|Z_s\|\le K' |B_s|_t\le K'(|A|_t^2+k)^{1/2}
\]
gives the lower norm assertion.
Also \(X_s Z_s=\pi_s\) by uniqueness.
For every \(Y\) with \(|Y|_t<\infty\), (4) gives
\[
                  \|Y Z_s\|\le K' |Y B_s|_t.                         \tag{8}
\]
The right side is finite since multiplication by a fixed finite convolution preserves the weighted space by the triangle inequality for word length.

Choose any sequence \(s\to\infty\).
At the identity the row operator from the full input Hilbert space to the output label space may be replaced by the positive square root of its Gram operator.
This is a constant isometric identification on the active output labels by polar decomposition, with unused labels allowed.
It preserves the weighted norm, the Gram operator of \(T_s\), and the operator norm of \(X_s\).
Use the same label space \(\ell^2(G)^{2k}\) for the positive row operators.
The [compactness argument of C1162](../claims/Yin_C_A1162_v1.md#allowing-every-orbit-in-the-variational-problem) gives a subsequence converging in operator norm and in every smaller nonnegative exponential norm.
In detail, positivity bounds both tails of the identity row by \(\sqrt{k}e^{-tR}\) in Hilbert–Schmidt norm beyond radius \(R\).
Pass to limits on finite corners and use the weighted bound for the tails at any smaller exponent.
Write the operator limit as \([T,L]\).
Since \((\epsilon X_s)A=\epsilon(X_s A)\to0\) in norm, \(L A=0\) and density gives \(L=0\).

In fact the convergence is strong in the original weighted Hilbert space.
The bounded sequence converges weakly there by coordinate convergence.
In particular \(|T|_t^2\le k\), and \(T\) belongs to the weighted closed linear space
\[
             \mathcal R_t=\overline{\{Y A: |Y|_t<\infty\}}^{\,|\cdot|_t}
\]
with these output labels, by weak closedness.
Passing (5) to the limit at fixed \(\rho>0\) with test \(Y B_s\) gives
\[
          \tau((T^*T+\rho I)^{-1}U^*U)\le |U|_t^2
                                    \quad(U\in\mathcal R_t).          \tag{9}
\]
First take \(U=Y A\), then use continuity in the weighted norm.
The same inequality holds with \(U=A\) by taking \(Y=I_k\) in the original test with \(k\) output labels.
It forces \(A\pi_{\ker T}=0\) by multiplying by \(\rho\) and taking the limit.
Hence \(T\) is injective.
Now take \(U=T\) in (9) and let \(\rho\downarrow0\).
The left side tends to \(k\), proving \(|T|_t^2=k\).
Weak convergence and equality of the limiting norm prove the asserted strong convergence.

Choose a fixed \(Y\) with \(|Y|_t<\infty\) and \(|T-Y A|_t<1/(4K')\).
For all sufficiently large terms of this subsequence, (4) applied to \(T_s-Y B_s\) gives
\[
               \|\pi_s-Y Z_s\|\le K' |T_s-Y B_s|_t<1/2 .
\]
Applying the difference to \(X_s\) yields \(\|X_s-Y\|\le\|X_s\|/2\), whence \(\|X_s\|\le2\|Y\|\).
An unbounded sequence of norms would contradict this argument along a subsequence tending to infinity, since \(|X_s|_t\le e^s\sqrt k\) on bounded intervals.
Thus \(\sup_s\|X_s\|<\infty\), uniformly over optimal choices.
For any \(Y\) as in (8) we now have
\[
             \|Y\|\le K'\sup_s\|X_s\|\, |Y A|_t                     \tag{10}
\]
by \(Y=Y Z_s X_s\) and passage to the limit.
The nonquantitative constant in (10) can depend on the input \(A\).

The order of these arguments matters.
At finite \(s\), (6) is available on every vector meeting its domain condition because the admissible rows are specified by an actual kernel.
For the limiting space \(\mathcal R_t\), membership of \(T^* f v\) in that weighted closure would require a separate justification.
The comparison (8) avoids that requirement.

### An exponential estimate from the angular cutoffs

For a single finite row \(Y\) let \(\xi=Y^*\delta_e\).
Then \(\|\xi\|\le\|Y\|\) and \(|Y A|_t=\|D A^*\xi\|\).
Translation of (10) gives
\[
                 \|\xi\|\le K_0\|D_z A^*\xi\|                         \tag{11}
\]
for every finite vector \(\xi\) and every \(z\), with \(D_z(x)=e^{t d(x,z)}\).
Here one uses right translations and the right-invariant metric.

Let \(\sigma\) be the metric in the [separator construction of C1162](../claims/Yin_C_A1162_v1.md#geodesic-cuts-with-many-centers), so
\(\tfrac12 e^{-\alpha(x|y)_e}\le\sigma(x,y)\le e^{-\alpha(x|y)_e}\) for distinct \(x,y\).
Take the function \(l\) on the nonnegative axis equal to one up to \(1\), linear down to zero at \(2\) and zero thereafter.
For \(m\ge1\) and \(|z|=m\) put \(f_z(x)=l(e^{\alpha m}\sigma(x,z))\).
When \(|x|\ge m\), a prefix of a geodesic from \(e\) to \(x\) gives \(f_z(x)=1\) for some such \(z\).
If \(f_z(x)\ne0\), then \((x|z)_e\ge m-c\) for \(c=\alpha^{-1}\log 4\), including \(x=z\).
It follows that
\[
              |x|\ge m-c,\qquad d(x,z)\le |x|-m+2c .
\]
There are boundedly many such \(z\) for fixed \(m,x\), since their pairwise Gromov products at \(e\) are at least \(m-c-\delta\) by hyperbolicity.

Write \(r\) for a propagation bound on \(A^*\).
For \(d(x,y)\le r\),
\[
        |f_z(x)-f_z(y)|\le e^{\alpha r}e^{-\alpha(|y|-m)}
\]
by the metric inequality and \((x|y)_e\ge |y|-r\).
A nonzero difference requires \(|y|\ge m-c-r\) and \(d(x,z)\le |y|-m+2c+2r\).
Sum the squares of (11) applied to \(f_z\xi\) over \(|z|=m\), using \(A^* f_z=f_z A^*+[A^*,f_z]\).
For the first summand use the bound on \(d(x,z)\) on the support of \(f_z\).
For the commutator each pair \(x,y\) occurs for only boundedly many \(z\), and there are boundedly many neighbors \(x\) of each \(y\) and conversely.
Cauchy–Schwarz on the finite sums yields
\[
 \sum_{|y|\ge m}\|\xi(y)\|^2
 \le C e^{-2tm}\|D A^*\xi\|^2+
 C\sum_{|y|\ge m-c-r}e^{-2(\alpha-t)(|y|-m)}\|\xi(y)\|^2 .          \tag{12}
\]
Multiply by \(e^{2\beta m}\) and sum over \(m\ge1\), with \(0<\beta\le t/2\).
The left side is
\((\|D^{\beta/t}\xi\|^2-\|\xi\|^2)/(1-e^{-2\beta})\).
The right side is at most \(C'(\|D A^*\xi\|^2+\|D^{\beta/t}\xi\|^2)\), uniformly in \(\beta\), by the two geometric series since \(\alpha>t\).
Choose \(\beta\) sufficiently small to absorb the last term and use (11) for \(\|\xi\|\).
Summing over the rows and taking limits of finite truncations proves (2).
For the ball assertion use (11) at its center and the radius bound \(R+r\) on the image.

In particular \(\sup_s |X_s|_\beta<\infty\).
Along the preceding subsequence (2) also gives convergence in \(|\cdot|_\beta\) to a matrix \(X\) with \(T=X A\).
Both norm bounds pass to the limit.

To see the last estimate in (1), a product of two families uniformly bounded in \(|\cdot|_u\) is uniformly bounded in \(|\cdot|_{u/2}\).
Indeed the weighted block norms of the product are dominated by convolution of both weighted block norm functions at \(u/2\), of which the first acts boundedly by (5) in C1162.
Thus \(C_s=X_s^*X_s\) is uniformly bounded in \(|\cdot|_{\beta/2}\) and \(C_s^{-1}\) is uniformly bounded in operator norm.
For multiplication \(D_{\gamma,R}(x)=\exp(\gamma\min(|x|,R))\) we have
\[
       \|D_{\gamma,R} C_s D_{\gamma,R}^{-1}-C_s\|\le C\gamma
                            \quad(0<\gamma\le\beta/8).
\]
In fact the block difference is dominated by the convolution kernel
\((e^{\gamma|g|}-1)\|(C_s)_g\|_{\rm HS}\), whose \(\beta/4\) norm is \(O(\gamma)\).
Take \(\gamma\) sufficiently small for the conjugated inverses to be uniformly bounded by the Neumann series.
Testing on the \(k\) columns at the identity and letting \(R\) increase gives \(\sup_s |C_s^{-1}|_\gamma<\infty\).
Since \(\pi_s=X_s C_s^{-1} X_s^*\), two more applications of the product estimate prove (1) at a possibly smaller exponent.
In particular the image projections converge in operator norm along the chosen subsequence to the projection onto the image of \(X\).

### The logarithm left after the change of rows

Put
\[
  Q_s=B_s B_s^*=AA^*+e^{-2s} I_k,\qquad
  H_s=Q_s^{1/2} C_s Q_s^{1/2},\qquad V_s=\tau\log C_s .
\]
Under the coisometry \(Q_s^{-1/2} B_s\), \(H_s\) is the Gram matrix of \(T_s\) on the support of \(B_s^*B_s\).
Taking \(U=Y B_s\) in (5), using this coisometry and letting \(\rho\downarrow0\), gives
\[
             \tau(C_s^{-1}Y^*Y)\le |Y B_s|_t^2.                       \tag{13}
\]
Indeed the matrix paired with \(Y^*Y\) before the limit is
\(Q_s^{1/2}(H_s+\rho I)^{-1}Q_s^{1/2}\).
Equality holds for \(Y=X_s\), with both sides equal to \(k\), by the norm bound on \(T_s\).

For positive invertible matrices in this tracial algebra the derivative of \(\tau\log M\) along a smooth path is \(\tau(M^{-1}M')\).
This follows locally from the norm-convergent power series after dividing \(M\) by a sufficiently large scalar and using cyclicity.
The second derivative on an affine segment with increment \(N=N^*\) is \(-\tau((M^{-1/2}N M^{-1/2})^2)\).
The tangent inequality and (13) therefore imply
\[
      \tau\log(Y^*Y)-|Y B_s|_t^2\le V_s-k
\]
whenever \(Y^*Y\) is boundedly invertible and \(|Y|_t<\infty\).
In particular for \(s<u\),
\[
 (e^{-2s}-e^{-2u})|X_s|_t^2\le V_u-V_s
                    \le(e^{-2s}-e^{-2u})|X_u|_t^2 .
\]
The two comparisons use the optimizers of each other and show that \(|X_s|_t^2\) is nondecreasing for any selection of optimizers.
Summing the inequalities over partitions of \([0,R]\) gives
\[
               V_R-V_0=2\int_0^R e^{-2s}|X_s|_t^2\,ds .
\]
The operator bounds on \(X_s\) bound \(V_s\) uniformly, proving (3).

On the positive invertible path \(Q_s^{v/2} C_s Q_s^{v/2}\), \(0\le v\le1\), the derivative of the traced logarithm is \(\tau\log Q_s\) by cyclicity.
Consequently
\[
             -\tau\log Q_R
              = V_0+2\int_0^R e^{-2s}|X_s|_t^2\,ds
                   -\tau\log H_R .                                   \tag{14}
\]
Here \(-\tau\log H_R\ge0\), since \(\tau(H_R)=|T_R|_0^2\le k\) and \(\log x\le x-1\).
Thus the remaining condition is precisely \(\sup_R(-\tau\log H_R)<\infty\).
The orthogonal projection \(B_s^* Q_s^{-1}B_s\) onto the original graph has second diagonal block \(e^{-2s} Q_s^{-1}\), whose trace \(p_s\) satisfies \(2p_s=(-\tau\log Q_s)'\).
By spectral integration the boundedness of \(-\tau\log Q_s\) as \(s\to\infty\) is equivalent to
\(\int_{(0,1]}|\log x|\,d\mu_{|A|}(x)<\infty\).
The polar unitary identifies \(|A|\) and \(|A^*|\) in this assertion.

The surviving condition can equally be tested on a single limit \(T\) constructed above.
For constants \(0<a\le b<\infty\),
\[
             a^2 A^*A\le T^*T\le b^2 A^*A
\]
by the two norm bounds on \(X\).
The singular counting functions satisfy
\(\mu_{|A|}([0,x/b])\le\mu_{|T|}([0,x])\le\mu_{|A|}([0,x/a])\).
For the upper bound the spectral subspace \(|T|\le x\) intersects \(|A|>x/a\) trivially, so projecting it onto \(|A|\le x/a\) is injective there and polar decomposition gives the trace inequality.
The lower bound follows by exchanging the two operators.
In particular the change of rows preserves determinant class in both directions and has only a constant rescaling effect on the small singular values.

### The two parameters and the uniformity still needed

Restore the weight parameter by writing \(V_s(t),C_s(t),h_s(t)=e^{-2s}|X_s|_t^2\).
For fixed \(t\), the entire family \(C_s(t)\) converges in operator norm as \(s\to\infty\), independently of the choice of optimizers.
Indeed take \(M\) with \(\|C_s(t)\|\le M\) for all \(s\).
The second derivative bound above improves the tangent inequality by subtracting \(\|Y^*Y-C_s(t)\|_{2,\tau}^2/(2M^2)\) when \(\|Y^*Y\|\le M\), where \(\|\cdot\|_{2,\tau}^2=\tau((\cdot)^*(\cdot))\).
Apply it at \(u\ge s\) with \(Y=X_s\).
It gives
\[
 \frac{\|C_u(t)-C_s(t)\|_{2,\tau}^2}{2M^2}
       \le V_u(t)-V_s(t)-(e^{-2s}-e^{-2u})|X_s|_t^2 .
\]
This includes uniqueness at a fixed \(s\) and gives convergence in the trace Hilbert space.
The uniform positive exponential bound on \(C_s(t)\) proved after (12) then gives operator norm convergence by the spherical bound on the tails.
The limit \(C_\infty(t)\) is boundedly invertible and \(V_\infty(t)=\tau\log C_\infty(t)\) is finite.

One can identify this value by a single form inequality.
Among the bounded positive invertible \(D'\in M_k(\mathcal N(G))\) satisfying
\[
              \langle \xi,D'\xi\rangle\le\|D A^*\xi\|^2
                         \quad(\xi\text{ finitely supported}),         \tag{15}
\]
the unique maximizer of \(\tau\log D'\) is \(C_\infty(t)^{-1}\), of value \(-V_\infty(t)\).
Indeed this matrix satisfies (15) by (13) on one row and passage to the limit.
Conversely (15) gives \(\tau(D' X_s^*X_s)\le|X_s A|_t^2\le k\) by approximating the rows by finite vectors and summing.
Thus \(\tau(D' C_\infty(t))\le k\), which proves the assertion by the strict tangent inequality at \(C_\infty(t)^{-1}\).

The limits of the scalar values are
\[
 \lim_{t\downarrow0} V_s(t)=-\tau\log Q_s\quad(s<\infty),\qquad
 \lim_{t\downarrow0} V_\infty(t)=\lim_{s\to\infty}(-\tau\log Q_s).    \tag{16}
\]
For the first equality, (14) gives the upper bound.
In the tangent inequality before (14) take finite polynomials in \(Q_s\) uniformly approximating \(Q_s^{-1/2}\) on its spectrum, positive and bounded below there.
For each fixed polynomial \(Y\) the norm \(|Y B_s|_t^2\) tends to \(|Y B_s|_0^2\) by finite support.
Then take the polynomial limit, for which the test Gram is \(Q_s^{-1}\) and this last squared norm is \(k\).
This gives the lower bound.
Taking the supremum over finite \(s\) gives the second equality, allowing infinity, since \(V_s(t)\le V_\infty(t)\le\sup_u(-\tau\log Q_u)\).

For every fixed \(s>0\), \(h_s(t)\to p_s\) as \(t\downarrow0\).
Indeed the comparison inequalities before (14) bound \(|X_s|_t^2\) between the two adjacent difference quotients of \(V\) in the variable \(-e^{-2s}\).
Take the first limit in (16) and then let the two adjacent parameters tend to \(s\).
The derivative of the limiting function in that variable is \(\tau(Q_s^{-1})\).
In particular
\[
  \lim_{t\downarrow0}\int_R^\infty h_s(t)\,ds
       =\int_R^\infty p_s\,ds \qquad(R\ge0),                          \tag{17}
\]
by subtracting the finite value \(V_R(t)\) from \(V_\infty(t)\) and dividing by two.
This identity uses the variational values, without assuming domination of \(h_s(t)\) on the unbounded interval.

Thus the desired determinant class is equivalent to
\(\sup_{0<t\le\alpha/2}\int_0^\infty h_s(t)\,ds<\infty\).
For the forward implication use \(V_\infty(t)\le\sup_u(-\tau\log Q_u)\) and the uniform lower bound on \(V_0(t)\) from the test \(Y=I_k\).
For the reverse use (17) at \(R=0\).
Equivalently the limit in (17) must tend to zero as \(R\to\infty\).
The estimates with a fixed positive exponent do not bound their constants as \(t\downarrow0\).

### An optimal image projection with no spatial variation

Take \(G=F(a,b)\) with the standard generating set and \(S=\lambda(a)\).
The example also works on the cyclic group alone.
Let \(q=e^{2t}>1\) and \(A=u-vS\), with \(u\ge v>0\).
At \(u=v\) the operator is injective with no spectral gap, and at \(u>v\) it is boundedly invertible.
For \(\epsilon=e^{-s}>0\) choose the smaller positive root
\[
           uv(r^{-1}+qr)=u^2+qv^2+\epsilon^2,\qquad r<q^{-1/2}.
\]
It exists by the strict inequality of the right side with \(2uv\sqrt q\).
At each scale every optimal graph has, after an output label isometry independent of the site, the single nonzero row
\[
             X_s B_s,\qquad
             X_s=\sqrt{r/(uv)}\,(I-rS)^{-1}.                          \tag{18}
\]
In particular \(\pi_s\) is always the identity on a single label with all other labels zero.
All its coefficients away from the identity vanish even before that label identification.
The isometry may depend on the scale.
This tests comparison of the images of entire regularized graphs, a different question from the [local compression and scalar cutoff in C1352](../claims/Yin_C_A1352_v1.md#an-integral-example-forcing-the-defect-for-all-choices) and [C1354](../claims/Yin_C_A1354_v1.md#statement).

To check (18), write
\(D_0=(uv/r)(I-rS)(I-rS)^*\).
For any scalar row \(Y\) with \(|Y|_t<\infty\) we claim
\[
              |Y B_s|_t^2\ge\tau(D_0 Y^*Y) .                         \tag{19}
\]
Use the right multiplication orbits \(x\langle a\rangle\) with \(x\) the reduced representative having no terminal letter \(a^{\pm1}\).
On such an orbit \(|xa^n|=|x|+|n|\).
For \(y_n=Y(xa^n)\) the left form on that orbit is
\[
          q^{|x|}\sum_{n\in\mathbb Z} q^{|n|}
               \bigl(|u y_n-v y_{n-1}|^2+\epsilon^2|y_n|^2\bigr).
\]
The right form is \((uv/r)\sum_n|y_n-r y_{n-1}|^2\), by cycling the trace and taking the coefficients of \(Y(I-rS)\).
Drop the factor \(q^{|x|}\) first.
The difference decouples across the edge \((-1,0)\), whose two cross coefficients cancel.
For a half-line sequence \(w\) put
\[
           J(w)=\frac{uv}{r}\sum_{n\ge1}(q^n-1)|w_n-r w_{n-1}|^2 .
\]
With \(w^+_n=y_n\) and \(w^-_n=y_{-1-n}\) for \(n\ge0\), the difference is
\[
       J(w^+)+J(w^-)
          +(q-1)(u^2+\epsilon^2-v^2)\sum_{n\ge0} q^n|w^-_n|^2 .     \tag{20}
\]
Indeed on the positive half the \(n\)-th diagonal entry is
\(q^n(u^2+qv^2+\epsilon^2)-uv(r+r^{-1})\), the corresponding diagonal of \(J\) by the root equation.
Reflection replaces \(u^2+qv^2+\epsilon^2\) by \(q(u^2+\epsilon^2)+v^2\), and both internal edge entries are \(-uv(q^n-1)\) between \(n-1,n\).
This proves (19), with equality only on the identity orbit, there exactly for \(y_n=c r^n\) on \(n\ge0\) and zero on \(n<0\).

For the proposed row \(X_s\) the weighted norm is finite, equality holds in (19), and \(X_s^*X_s=D_0^{-1}\).
Thus \(|X_s B_s|_t^2=1\) and (19) gives (5) for every test by summing rows and using the coisometry calculation of (13) before taking the limit.
For any other optimum its Gram \(C_s\) satisfies
\(\tau(D_0 C_s)\le1\) by (19) and \(\tau(C_s^{-1}D_0^{-1})\le1\) by (13).
The positive variable \(D_0^{1/2}C_s D_0^{1/2}\) and its inverse therefore both have trace at most one.
The pointwise inequality \(x+x^{-1}\ge2\) and faithfulness force it to be \(I\).
All the rows attain equality in (19), proving (18).

For \(u=v=1\) these rows give the explicit comparison
\[
  h_s(t)=\frac{\epsilon^2 r}{1-q r^2}
         =\frac{\epsilon^2}{\sqrt{(1+q+\epsilon^2)^2-4q}},
  \qquad
  p_s=\frac{\epsilon}{\sqrt{4+\epsilon^2}} .
\]
The first equality sums the weighted squares of the geometric coefficients, the second uses the root equation, and \(p_s\) follows by (16) and the difference quotient argument after it, taking \(t\downarrow0\) in \(h_s(t)\) for \(s>0\).
Continuity of \(p_s\) at \(s=0\) gives the endpoint.
For fixed \(t\) the ratio \(h_s(t)/p_s\) tends to zero as \(s\to\infty\).

The same argument works for a diagonal list of inputs \(u_i-v_i S\) by summing over the coordinates.
The two trace bounds become \(k\), and equality on each row and coordinate gives a constant isometric embedding of the \(k\) displayed rows because the diagonal \(X_s\) is invertible.
For example let
\[
           M_N=\begin{pmatrix}1&N\\0&1\end{pmatrix},\qquad
           A_N=M_N(I-S).
\]
A constant singular value decomposition and the corresponding constant change in the second block of \(B_s\) reduce to two diagonal inputs.
Thus every optimal image projection is constant on two labels after the indicated identification.
The smaller singular value of \(M_N\) is at most \(1/N\) since their product is one and the larger is at least \(N\).
As \(\|I-S\|\le2\), the negative logarithmic part for \(A_N\) is at least \(\log(N/2)\) for \(N>2\).
The group, size and propagation radius stay fixed, and the spatial projection data coincide up to the indicated label isometries.
The coefficient sum grows, and the large positive part offsets the loss in this example.
This does not refute a bound involving coefficient complexity.

### No common power estimate from the regularizing block

Still on the same axis, take \(A=(I-S)^d\), \(d\ge1\).
For any row \(Y\) with \(|Y|_t<\infty\),
\[
            |Y|_t\le(1-e^{-t})^{-d}|Y A|_t .                          \tag{21}
\]
For \(d=1\) write \(z_n=y_n-y_{n-1}\) on each orbit above.
Then \(y_n=-\sum_{j\ge1}z_{n+j}\) on \(n\ge0\) and \(y_n=\sum_{j\ge0}z_{n-j}\) on \(n<0\).
The weighted half-line norms are bounded by the geometric series in \(e^{-t}\) times the corresponding disjoint weighted norms of \(z\), since each shift is toward increasing absolute index.
Iterating gives (21).
Even allowing a smaller exponent \(\beta\) on the left of (2), its constant for this input must grow at least as \(c_d t^{-d}\) as \(t\downarrow0\).
Indeed choose a fixed nonzero smooth function \(\phi\) supported in \((-1,1)\) and take \(y_n=\phi(tn)\) on the identity orbit, zero elsewhere.
Its unweighted norm is at least \(c t^{-1/2}\) for small \(t\) by a subinterval where \(|\phi|\) is bounded below.
The coefficients of \(Y A\) are \(d\)-th differences, of modulus at most \(t^d\|\phi^{(d)}\|_\infty\) by iterating the integral formula for a difference.
They are supported on \(|n|\le t^{-1}+d\), so \(|Y A|_t\le C_d t^{d-1/2}\).

By (21) the integrand \(h_s=e^{-2s}|X_s|_t^2\) in (3) is at most \((1-e^{-t})^{-2d}e^{-2s}\) for every optimizer.

On the other hand
\[
       p_s=\int_{-\pi}^{\pi}
          \frac{\epsilon^2}{|1-e^{i\theta}|^{2d}+\epsilon^2}
                   \frac{d\theta}{2\pi}
                 \asymp_d \epsilon^{1/d}.
\]
Here the restriction to the cyclic subgroup has Haar law by the trace of the powers.
Use \(2|\theta|/\pi\le |1-e^{i\theta}|\le|\theta|\) and scale by \(\epsilon^{1/d}\) to obtain the two bounds.
Thus no single exponent \(\nu>0\) gives \(p_s\le C_A h_s^\nu\) at all large \(s\) for all these scalar integral inputs, even with separate constants.
Take \(d>1/(2\nu)\).
Each input individually has an integrable logarithm.

The estimates leave open whether the residual logarithm in (14) is bounded for every fixed injective matrix on a torsion-free hyperbolic group.
The uniform exponential localization of \(\pi_s\) and the finite integral in (3) are compatible with slow power laws of arbitrarily small exponent.
A further argument would need to control the singular values of the limiting operator itself or obtain a new quantitative use of the original finite coefficients.

## Current assessment

[Selected decision](#decision-reviewed-weighted-division)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T21:30 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Estimates (1)–(3) for injective square matrices on a word-hyperbolic group, including torsion, all variational and limiting assertions, the equivalence at small weights and both examples. |
| argument | [Argument](#argument) | All steps of (4)–(21), including the use of closed ranges at the positive regularization parameter, the angular cutoffs, norm and trace limits, equality and sharpness examples. |
| dependency | [C1162](Yin_C_A1162_v1.md#decision-reviewed-projection-tests) | Rapid decay on shells, existence and inequalities of the optimizers after rescaling, the separator geometry, compactness and all polynomial moments of the original projection. |
| support | [BMM26 U001](../audits/literature/BMM26/Yin_U001.md#the-variational-argument-in-4) | Source of the optimization method as used through C1162. |
| support | [C1165](Yin_C_A1165_v1.md#assembly-and-ranks) | Comparison with integral ranks in the torsion-free case. |
| support | [C1352](Yin_C_A1352_v1.md#an-integral-example-forcing-the-defect-for-all-choices) | Comparison with the local compression obstruction. |
| support | [C1354](Yin_C_A1354_v1.md#statement) | Comparison with earlier scalar cutoffs. |

### Decision reviewed-weighted-division

| Field | Value |
| --- | --- |
| date | 2026-12-27T21:36 |
| status | proved |
| reason | I accept weighted division, the finite integrals at each positive weight and the two-parameter limit. The example excludes a common power estimate across the indicated inputs. Uniform boundedness as the weight tends to zero remains open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Estimates (1)–(3) for injective square matrices on a word-hyperbolic group, including torsion, all variational and limiting assertions, the equivalence at small weights and both examples. |
| argument | [Argument](#argument) | All steps of (4)–(21), including the use of closed ranges at the positive regularization parameter, the angular cutoffs, norm and trace limits, equality and sharpness examples. |
| dependency | [C1162](Yin_C_A1162_v1.md#decision-reviewed-projection-tests) | Rapid decay on shells, existence and inequalities of the optimizers after rescaling, the separator geometry, compactness and all polynomial moments of the original projection. |
| support | [BMM26 U001](../audits/literature/BMM26/Yin_U001.md#the-variational-argument-in-4) | Source of the optimization method as used through C1162. |
| support | [C1165](Yin_C_A1165_v1.md#assembly-and-ranks) | Comparison with integral ranks in the torsion-free case. |
| support | [C1352](Yin_C_A1352_v1.md#an-integral-example-forcing-the-defect-for-all-choices) | Comparison with the local compression obstruction. |
| support | [C1354](Yin_C_A1354_v1.md#statement) | Comparison with earlier scalar cutoffs. |
| review | [R2113](../audits/reviews/Yin_R_A2113_v1.md#finding) | Independent review of (1)–(21), including the use of domains, optimality and the examples. |

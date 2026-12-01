---
author: Yin
---

# Principal singular-value trims for a product of two real polynomials and a reversed quadratic word

<a id="statement"></a>
## The polynomial coefficients and the two cuts

Let \(F(x)=\sum_{j=0}^p a_jx^j,\ G(y)=\sum_{i=0}^q b_i y^i\) be fixed real polynomials of exact degrees \(p,q\ge2\).
Put \(P(x,y)=1+F(x)G(y)+yx\).
Take the original two independent real symmetric Wigner colors \(X,Y\) with the fixed centered variance-one raw upper laws, centered independent finite-variance real diagonals, \(N^{-1/2}\) normalization, and arbitrary coupling across sizes of [F0012](../tasks/Yin_T_F0012_v3.md#contract).
For a deterministic principal restriction of both inputs to \(n=N-o(N)\) sites, keeping the original normalization before evaluating \(P\), write \(t_1(w)\le\cdots\le t_n(w)\) for the singular values of \(P(X_0,Y_0)-wI\), and put \(b_j(w)=N^{-1}\sum_{a=j+1}^n\log t_a(w)\).
With \(h_n=\lceil\log(n+3)\log\log(n+3)\rceil\) and \(u(w)=\tau\log|P(s_x,s_y)-wI|\), under each coupling almost surely
\[
   b_{h_n}\longrightarrow u,\qquad b_{2h_n}\longrightarrow u,\qquad
   (h_n/N)\log^-t_{2h_n+1}\longrightarrow0
   \quad\text{in local planar } L^1 .
\]
For each fixed deterministic \(w_N\to w\notin\mathbb R\), the two trimmed logs at \(w_N\) also converge to \(u(w)\) almost surely.
The [pure-power result](Yin_C_F0367_v4.md#statement) corresponds to \(F=x^p,G=y^q\).
We also obtain below the punctured pure polynomial bounds for both true scalar near-kernels, needed independently of the two cuts.

<a id="argument"></a>
<a id="affine-test"></a>
## Testing a small leading vector with the surviving reversed word

Write \(d=p+q,D=d+5\).
All estimates below apply at principal sizes \(l\sim N\) retaining \(N^{-1/2}\) normalization.
The original guard \(\max(1,\|X\|,\|Y\|)\le N^2\) costs \(O(N^{-3})\) on the full sample by the expected squared Frobenius norms.
For typical frozen \(X\) at least \(c_0l\) of its singular values exceed \(c_0>0\), by the [one-color weak law and row concentration](Yin_C_F0367_v1.md#thin-spaces) on a fixed interior interval away from zero.
This fails with exponentially small probability on these minors, also after a polynomial union.

Fix \(X\), a unit complex \(f\) and a target vector in this conditioning, and put \(t=\|F(X)f\|\).
On \(t\ge N^{-4D}\), use the \(q\) disjoint consecutive rectangular differences of the [independent-color argument](Yin_C_F0367_v4.md#rectangles) for the adjoint scalar action \(f+G(Y)F(X)f+XYf\).
All terms of \(G\) below its degree \(q\) and the affine \(XYf\) disappear.
At the last panel the difference of the chosen real or imaginary component is \(b_q U_q\cdots U_1g\), where \(g\) is its \(F(X)f\) part on the first panel of largest coordinates and \(\|g\|\ge c_q t\).
The actual independent normalized rectangles give a conditional probability at most \(Ce^{-cl}\) for the scalar action to lie in a ball of radius \(c_1t\) about the specified target, as in the fixed argument.

If \(t<N^{-4D}\), the separate norm guard makes \(\|G(Y)F(X)f\|\le C N^{2q-4D}=o(1)\).
Here the affine \(XYf\) itself has a fixed positive small-ball width uniformly for all such \(f\).
Choose a real component \(u=\Re f\) or \(\Im f\) of norm at least \(1/\sqrt2\) and a fixed sufficiently small fraction \(\theta<c_0/8\).
Let \(I\) contain its \(\lfloor\theta l\rfloor\) largest coordinates and \(J=I^c\).
Thus \(\|u_I\|\ge c_\theta>0\).
Expose all \(Y\) entries outside the rectangle \(U=Y_{JI}\) and its true reflection, and project the chosen output component orthogonally to \(\operatorname{ran}X_{:,I}\).
The reflected term \(X_{:,I}U^{\mathsf T}u_J\) vanishes exactly.
The random part of this projected form is \(\Pi X_{:,J} U u_I\), \(\Pi=\mathbf1_{(\operatorname{ran}X_{:,I})^\perp}\).
Deleting the \(I\) columns and applying \(\Pi\) costs at most \(2|I|\) ranks compared to \(X\) with zero padding.
Thus \(\Pi X_{:,J}\) still has \(cl\) singular values above \(c>0\).
The map of the unscaled independent rectangle variables to \(Uu_I\) has all its \(|J|\) row singular values equal to \(\|u_I\|/\sqrt N\).
The [independent-coordinate projection bound](Yin_C_F0186_v41.md#flattening) for this composition gives \(Ce^{-cl}\) small-ball probability at a fixed positive radius about every prescribed translated target.
On the original guard a scalar residual of size \(N^{-5D}\) forces precisely such an affine small ball in the small-\(t\) case.
This event is bounded using the genuine rectangle law before charging the complementary norm guard.
Therefore also in the large-\(t\) case there is exponential conditional cost for a residual of size \(N^{-5D}\) on the original norm guard.
On the right condition instead on \(Y\): use \(p\) rectangles on \(X\) when \(\|G(Y)f\|\ge N^{-4D}\), and project the single surviving \(YXf\) rectangle off \(\operatorname{ran}Y_{:,I}\) otherwise.
This handles arbitrary distinct original upper laws in the two colors and does not require the real roots of either polynomial to lie at zero.

<a id="punctures"></a>
## Erasures and polynomial directions on near-kernels

Off summable old exceptions, on any fixed compact nonreal shift region one has
\[
 \|\pi_{T^c}H(X)f\|\ge N^{-30D}\ \text{on the left},\qquad
 \|\pi_{T^c}H(Y)f\|\ge N^{-30D}\ \text{on the right}
\]
for every \(|T|\le\lfloor l/\log^2N\rfloor\), every unit scalar vector with corresponding residual at most \(N^{-12D}\) and every coefficient-normalized complex polynomial \(H\) of degree at most \(p\) on the left or \(q\) on the right.
Indeed approximate \(H\) on its normalized coefficient sphere by a mesh of width \(N^{-40D}\); the operator error on the separate norm guard is \(o(N^{-30D})\).
For the left mesh polynomial \(H_0\) the spectral subspace \(E=\mathbf1_{\{|H_0(X)|\le N^{-4D}\}}\) has rank \(O_d(l/\log^2N)\) uniformly on the [polynomial-sublevel and real-center count bounds](Yin_C_F0367_v4.md#directions).
Specifically at most \(d\) intervals of radius \(2N^{-\gamma}\) on a deterministic mesh cover this sublevel set in \([-N^2,N^2]\) by Lagrange interpolation, for the fixed sufficiently small \(\gamma>0\) in the count theorem.
A violation puts \(f\) within \(2N^{-26D}\) of
\[
 \operatorname{ran}E+(H_0(X)|_{E^\perp})^{-1}(I-E)\mathbb C^T .
\]
The inverse has norm at most \(N^{4D}\) and the space is determined by the frozen color.
The union over coordinate sets costs \(\exp(O(l\log\log N/\log^2N))\) and a normalized \(N^{-12D}\)-net in each such space costs \(\exp(O_d(l/\log N))\).
The shift and coefficient meshes add only a polynomial factor.
After passing to unit vector and shift net points the forced scalar residual is \(O_{F,G}(N^{-12D+2d})<N^{-5D}\).
The two cases of the preceding conditional test exclude all these net vectors outside exponentially small probability, besides the separately charged count and norm events.
The same argument works on the right with its frozen \(Y\); a union over at most \(N\) prescribed nested minors retains summability.

<a id="channels"></a>
## The affine realization and its two genuine borders

Use \(p+q+1\) old physical channels \(f,\ v_0,\ldots,v_{q-1},\ u_1,\ldots,u_{p-1},\ t\).
Give each auxiliary variable diagonal pivot \(-I\).
Its row then encodes the following equation by subtracting the named variable from the right-hand expression:
\[
 v_i=b_if+Yv_{i+1}\ (0\le i<q-1),\quad v_{q-1}=b_{q-1}f+b_qYf,
 \quad u_1=Xv_0,\quad u_j=Xu_{j-1}\ (2\le j<p),\quad t=Xf .
\]
The root row is
\[
 (1-w)f+Yt+(a_0I+a_1X)v_0+\sum_{j=1}^{p-1}a_{j+1}Xu_j .
\]
Triangular substitution gives \(v_0=G(Y)f,\ u_j=X^jG(Y)f\) and the scalar root \(P(X,Y)-wI\).
On a left null graph over a physical \(g\), the \(u_j\) components are \(\sum_{k=j+1}^p a_k X^{k-j}g\) by back substitution, and the \(v_0\) component equals \(F(X)g\).
For either low pencil frame with residual \(N^{-C_1D}\), choosing a fixed \(C_1\) sufficiently large in terms of \(d\), the same graph identities hold with errors \(O_{F,G}((1+N^2)^{d+1}N^{-C_1D})\).
The first-channel norm of a unit frame vector is at least \(N^{-3D}\) and its normalized scalar residual is below \(N^{-12D}\) for large \(N\); this follows by the same triangular back substitution with at most \(d+1\) factors.

Select incoming columns \(v_0,u_1,\ldots,u_{p-1}\) for the \(X\) draw and \(v_1,t\) for the \(Y\) draw.
The \(p\) pure \(X\) coefficient polynomials are, in their natural order,
\(\sum_{k=j+1}^p a_k x^{k-1-j}\), \(0\le j<p\).
Their degrees descend from \(p-1\) to \(0\), with nonzero leading coefficient \(a_p\) in each.
The other two incoming coefficients are \(F(X)g,g\) of the independent \(Y\) column.
Select outgoing rows \(v_0,\ldots,v_{q-1}\) for the \(Y\) draw and \(u_1,t\) for the \(X\) draw.
The \(q\) pure \(Y\) coefficients are \(\sum_{k=i+1}^q b_k y^{k-1-i}\), \(0\le i<q\), also a triangular basis.
The final two outgoing coefficients are \(G(Y)f,f\).
These observations have only the graph errors above and the common adjoint convention.
The two polynomial basis changes and the pairs \(\{F,1\},\{G,1\}\) have fixed lower coefficient singular bounds, since the leading term of each polynomial is nonzero.
For any unit auxiliary direction one color block has norm at least \(1/\sqrt2\).
The corresponding pure-direction estimate with \(T=\varnothing\), the lower first-channel norm, and the small graph errors give an \(N^{-C_d}\) lower bound for each directed raw coefficient map on the whole respective low frame, allowing constants or exponents to depend on the fixed polynomials.
The bound concerns one low vector and one auxiliary direction at a time.

<a id="assembly"></a>
## The retained products and their scalar limits

The [unequal-volume comparison](Yin_C_F0366_v1.md#statement) applies with \(p+2\) incoming and \(q+2\) outgoing directions and \(d+1\) new physical coordinates per site.
The two actual independent color columns supply the original projected-column estimate with shared reflections charged by a union over the two observations, as in the [two-power assembly](Yin_C_F0367_v4.md#assembly).
More explicitly, for retained index \(r\) and deficit \(s=(d+1)l-r\ge4(d+4)\), if fewer than \(s/2\) old singular values are below the inverse-polynomial low cutoff, old compression alone supplies \(d+4\) factors at inverse-polynomial cost.
Otherwise after discarding up to \(r+\max(p+2,q+2)\) singular directions each projection contains \(\lfloor s/4\rfloor\) usable low directions by min–max.
The coefficient lower bound above and the independent-coordinate projection estimate give a floor \(cN^{-C_d}\sqrt{s/N}\) for each fixed auxiliary direction outside \(Ce^{-cs}\).
The normalized new columns are polynomially bounded on their raw norm cutoff \(N^2\), of failure \(O(N^{-3})\); a sufficiently fine polynomial mesh on the two fixed-dimensional unit spheres gives simultaneous polynomial lower volume bounds.
The retained index thus gains \(d+4\), decreasing the deficit by three, with conditional cost \(N^{C_d}e^{-cs}+O(N^{-3})\) on good old histories.
For target \(j=h_n\) or \(2h_n\), start at \(n-b\) with deficit \(3b+j\), \(b=\lfloor n/\log^3(n+3)\rfloor\).
Summing \(b\) steps costs \(O_{F,G}(b\log N)=o(N)\) in logarithm and a summable failure, since \(h_n/\log N\to\infty\).
The full input guards are charged by their own probabilities.

At native scale \(a=\sqrt{l/N}\to1\) the triangular scalar complement is \(1+F(ax)G(ay)+a^2yx-w\).
It is a nonzero free polynomial uniformly as a nonzero polynomial family for \(1/2\le a\le2\) on each compact shift region, because its highest word coefficient is \(a_p b_q a^{p+q}\).
The [free small-singular counts](Yin_C_F0352_v1.md#statement), [finite two-moment comparison](Yin_C_F0195_v4.md#free-background), and the [pencil-to-scalar initialization and log passage](Yin_C_F0367_v1.md#trim) have the same fixed dimension, coefficient bounds and triangular inverse polynomial bounds as above.
Thus at a sufficiently small inverse-power cutoff the initial count below it is \(o(l/\log^3 N)\) outside summable failure; removing the remaining \(O(b+j)\) initial factors costs \(O((b+j)\log N)\) in the lower comparison.
The endpoint fixed clip and the decreasing free regularizations give the two trimmed scalar pointwise limits at every prescribed nonreal moving sequence as in the cited assembly.
Fubini gives planar convergence almost everywhere, and the original finite-variance positive-log bound together with Jensen's disk \(L^2\) bound for the negative monic scalar logarithm gives local uniform integrability of the trims.
Finally \(h_n\log^-t_{2h_n+1}\) is bounded by \(N(b_{2h_n}-b_{h_n})\) plus the positive logs at \(h_n+1,\ldots,2h_n\).
The latter cost \(O_{F,G}(h_n\log N)\) on the norm guard.
This proves the claimed adjacent loss.

## Current assessment
[Selected decision](#decision-polynomial-factors-trims-reviewed)

## Assessment history

### Decision polynomial-factors-trims-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T19:52 |
| status | open |
| reason | The surviving affine rectangle handles near roots of the two polynomial factors and the triangular pencil preserves the required column counts. The complete trim and puncture argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Polynomial factors](#statement) | Original two-moment real Wigner inputs, arbitrary fixed real factors of degrees at least two, two scalar trims and the adjacent loss. |
| argument | [Conditional rectangles](#argument) | Highest independent-color term at large leading vectors and the actual reflected affine rectangle at small leading vectors. |
| support | [Punctured polynomial directions](#punctures) | Erasures of \(n/\log^2N\) coordinates, uniform polynomial sublevels and both old scalar near-kernels. |
| support | [Affine physical channels](#channels) | Root and auxiliary blocks, exact Horner coefficients and selected actual incoming and outgoing coordinates. |
| support | [Retained-product transfer](#assembly) | Conditional volume costs, scalar initialization and planar convergence. |
| dependency | [Principal two-power assembly](Yin_C_F0367_v4.md#assembly) | Fixed dimensions and real two-color coupling, retained-index iteration and passage from pencil to scalar trims. |
| dependency | [Original-coordinate projection](Yin_C_F0186_v41.md#flattening) | A macroscopic singular lower bound on the reflected cross rectangle with an arbitrary deterministic target. |

### Decision polynomial-factors-trims-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-01T19:59 |
| status | proved |
| reason | The two-scale direction test and the true Horner borders give the two principal trims and adjacent loss for general real polynomial factors. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [General real factors](#statement) | Both fixed real polynomials of degree at least two, original real two-moment colors, specified principal subsets and the full trimmed conclusions. |
| argument | [Physical pencils and projected directions](#argument) | Large and small factor cases, original reflected coordinates, Horner channels and two principal comparisons. |
| review | [Independent whole-proof review](../audits/reviews/Yin_R_F0375_v5.md#polynomial-factors-trims-whole-proof) | Both directions, dependent reflected terms, principal scaling, and trimmed conclusions only. |

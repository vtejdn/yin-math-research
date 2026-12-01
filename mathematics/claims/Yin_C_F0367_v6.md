---
author: Yin
---

# Principal Wigner trims for a rectangular array of ordered words and one reversed word

<a id="statement"></a>
## The ordered coefficient array

Fix \(p,q\ge2\) and a real coefficient array \((c_{ab})_{0\le a\le p,0\le b\le q}\) with \(c_{pq}\ne0\).
Write \(B_b(x)=\sum_a c_{ab}x^a,\ G_a(y)=\sum_b c_{ab}y^b\) and
\[
                  P(x,y)=1+\sum_{a=0}^p\sum_{b=0}^q c_{ab}x^a y^b+yx .
\]
Take the original two independent real symmetric Wigner colors with fixed centered variance-one raw upper laws, centered independent finite-variance real diagonals, \(N^{-1/2}\) normalization and arbitrary coupling across dimensions as in [F0012](../tasks/Yin_T_F0012_v3.md#contract).
For a deterministic principal restriction of both inputs to \(n=N-o(N)\) sites before evaluating \(P\), write \(t_1(w)\le\cdots\le t_n(w)\) for the singular values of \(P(X_0,Y_0)-wI\), retaining original normalization.
Set \(b_j(w)=N^{-1}\sum_{a=j+1}^n\log t_a(w)\), \(h_n=\lceil\log(n+3)\log\log(n+3)\rceil\), and \(u(w)=\tau\log|P(s_x,s_y)-wI|\).
Then \(b_{h_n},b_{2h_n}\) converge to \(u\) and \((h_n/N)\log^-t_{2h_n+1}\) tends to zero almost surely in local planar \(L^1\).
For each fixed deterministic \(w_N\to w\notin\mathbb R\) both trimmed logs converge almost surely to \(u(w)\) at \(w_N\).
The punctured pure polynomial estimates below hold on both original scalar near-kernels.
No rank assumption on the full real coefficient array enters this claim.

<a id="argument"></a>
<a id="rectangles"></a>
## Leading terms and the surviving linear rectangle

Write \(d=p+q,\ A_j=(4d+10)j\) for \(2\le j\le d\), and \(D=20(d+2)^2\).
On the original full norm guard each color has norm at most \(N^2\); its failure costs \(O(N^{-3})\) by the expected squared Frobenius norm.
On the left condition on \(X\) and fix a deterministic unit complex vector \(f\) and target in this conditioning.
The scalar adjoint action is \(f+\sum_b Y^b B_b(X)f+XYf\).
Look in descending order for a \(j\ge2\) with \(\|B_j(X)f\|\ge N^{-A_j}\).
At the first such \(j\), every higher term has norm at most \(N^{2e-A_e}=o(N^{-A_j})\) for \(e>j\) on the separate original norm guard.
Drop those terms in the small-ball comparison.
The \(j\)-fold difference on consecutive independent true rectangular \(Y\) panels eliminates every lower term including \(XYf\); its output on the terminal panel equals the ordered rectangular product on a selected real component of \(B_j(X)f\), as in the [independent-color rectangles](Yin_C_F0367_v4.md#rectangles).
One may consequently bound the probability for a residual below \(N^{-D}\) on the norm guard by \(Ce^{-cl}\), where \(l\) is the old physical size comparable with \(N\).
The difference experiment is performed on the shortened polynomial under the original coordinate laws, without conditioning its resampled entries on any upper norm event.
There are only finitely many \(j\)'s.

If none occurs, all terms of degree at least two in \(Y\) have norm \(o(1)\) on that guard.
For \(XYf+YB_1(X)f\) there is still an exponential conditional small-ball estimate at fixed positive width.
Take \(g=\Re f\) or \(g=\Im f\) with \(\|g\|\ge1/\sqrt2\); in that component put \(h=B_1(X)g\), using real coefficients.
With exponentially high probability the frozen \(X\) has at least \(c_0l\) eigenvalues in each of two fixed separated bulk intervals near \(1\) and \(-1\), by the [one-color counts](Yin_C_F0367_v1.md#thin-spaces).
Consequently \(X+\lambda I\) has at least \(c_0l\) singular values above \(c_1>0\) for every real \(\lambda\).
Choose a sufficiently small fixed \(\theta<c_0/8\), take \(I\) to be the \(\lfloor\theta l\rfloor\) largest coordinates of \(g\) in magnitude, and set \(J=I^c\).
Then \(\|g_I\|\ge c_\theta>0\).
Expose all entries of \(Y\) except \(U=Y_{JI}\) and its reflection.
Project the output off both \(\operatorname{ran}X_{:,I}\) and the coordinate space on \(I\); call the resulting projection \(\Pi\).
This kills the reflected terms \(X_{:,I}U^{\mathsf T}g_J\) and \(\iota_I U^{\mathsf T}h_J\) simultaneously, where \(\iota_I\) is coordinate inclusion.
Write \(h_I=\lambda g_I+h_\perp\) with \(\lambda\) real and \(h_\perp\perp g_I\).
The remaining raw map is the scaled version of
\[
               U\longmapsto
           \Pi(X+\lambda I)_{:,J} U g_I+\Pi\iota_J U h_\perp .
\]
To see its singular lower bound, restrict the rectangle-coordinate space to matrices with each row parallel to \(g_I^{\mathsf T}\).
On that domain its second summand vanishes and the first is \(\|g_I\|\Pi(X+\lambda I)_{:,J}\) in orthonormal coordinates.
Column deletion and projection cost at most \(3|I|\) ranks in the latter matrix, so it has \(cl\) singular values above a fixed positive number.
The full map on the *independent* unnormalized coordinates therefore has \(cl\) singular values at least \(c/\sqrt N\) with the true normalization.
This domain restriction is a deterministic singular-value calculation and imposes no conditioning on linear combinations of the random rectangle.
The [independent-coordinate projection estimate](Yin_C_F0186_v41.md#flattening) then gives \(Ce^{-cl}\) probability for a ball of fixed sufficiently small radius about every prescribed translated target.
The frozen \(B_0(X)f+f\) belongs to this target adjustment.
The result holds for the full scalar test with width \(N^{-D}\) on the separate norm guard in this last case too.
On the right condition on \(Y\): the polynomial part is \(\sum_a X^aG_a(Y)f\), and the residual affine pair is \(YXf+XG_1(Y)f\).
The same degree selection, one reflected rectangle and two bulk intervals in \(Y\) apply.

<a id="punctures"></a>
## Punctured directions for the frozen colors

For \(|T|\le\lfloor l/\log^2N\rfloor\) and every normalized complex polynomial \(H\) of degree at most \(p\) on the left or \(q\) on the right, one has
\[
       \|\pi_{T^c}H(X)f\|\ge N^{-12D},\qquad
       \|\pi_{T^c}H(Y)f\|\ge N^{-12D},
\]
respectively, for all unit scalar vectors of the corresponding side with residual at most \(N^{-4D}\).
The exceptions are summable for every prescribed sequence of near-full minors, also after a union over at most \(N\) prescribed nested minors and uniformly on compact nonreal shift regions.
Indeed approximate \(H\) by a mesh polynomial \(H_0\) with coefficient error \(N^{-16D}\); the change on the norm guard is \(o(N^{-12D})\).
The [thin spectral windows](Yin_C_F0367_v4.md#directions) give rank \(O_d(l/\log^2N)\) to the frozen spectral space \(E=\mathbf1_{\{|H_0(X)|\le N^{-2D}\}}\), or its \(Y\) analogue, since \(2D\) exceeds the interpolation threshold for degree \(d\).
A violation makes \(f\) within \(2N^{-10D}\) of the sum of \(\operatorname{ran}E\) and the image of \((I-E)\mathbb C^T\) under the complementary spectral inverse of \(H_0\).
The sum has dimension at most \(\operatorname{rank}E+|T|\).
Its unit \(N^{-4D}\)-nets and all choices of \(T\), shift and polynomial mesh together cost \(\exp(o(l))\) as in the [polynomial-factor puncture argument](Yin_C_F0367_v5.md#punctures).
The transferred scalar residual is \(O_{P}(N^{-4D+2d})<N^{-D}\) on original guards.
The independent-color estimates above on each fixed net vector and target absorb this union; the frozen counts and the original full norm guard are paid marginally.

<a id="pencil"></a>
## The \(p+q+1\) actual channels

Write \(v_0=f\) and use auxiliary variables \(v_b=Yv_{b-1}\), \(1\le b\le q\), along with \(t=Xf\).
Let \(g_a=\sum_{b=0}^q c_{ab}v_b\), a constant linear combination of these variables.
Use \(p-1\) other rows
\[
             u_{p-1}=g_{p-1}+Xg_p,\qquad
             u_j=g_j+Xu_{j+1}\quad(1\le j<p-1)
\]
and root row \((1-w)f+Yt+g_0+Xu_1\).
Every auxiliary equation has \(-I\) on its own variable after moving all terms to one side.
The auxiliary pivot is triangular after reordering, and its root complement is \(P(X,Y)-wI\).
In a true left zero graph over \(g\) the \(u_j\) components are \(X^jg\) and the \(v_q\) component is \(B_q(X)g\).
These follow by adjoint back substitution; \(v_q\) has no subsequent \(Yv_q\) term and collects exactly the coefficient of the highest \(y\) power.

Take the \(p\) incoming \(X\) columns \(u_1,\ldots,u_{p-1},v_q\), whose raw coefficients are \(g,\ldots,X^{p-2}g,c_{pq}X^{p-1}g\).
The last equality uses the \(Xg_p\) at row \(u_{p-1}\).
For \(Y\) use the column \(v_{q-1}-(c_{p,q-1}/c_{pq})v_q\) and \(t\).
This fixed column basis change cancels its unwanted \(X\)-coefficient exactly and retains the two \(Y\) observations \(B_q(X)g,g\).
On the outgoing side the \(q\) rows \(v_1,\ldots,v_q\) give the pure coefficients \(f,Yf,\ldots,Y^{q-1}f\) of the \(Y\) column, and rows \(u_{p-1},t\) give the \(X\) coefficients \(G_p(Y)f,f\).
The selected incoming change is interpreted by an orthonormal frame in its fixed-dimensional span; its singular-value bounds only differ from the displayed basis by fixed coefficient constants.
The outgoing row span has the displayed fixed dimension.
All these coefficient identities retain inverse-polynomial errors on the low pencil frames by triangular back substitution: taking pencil residual below \(N^{-30D}\) loses at most \(C_P(1+N^2)^{d+2}\) in each reconstruction, with physical first-component norm at least \(N^{-3(d+5)}\).
The normalized scalar residual is then below \(N^{-4D}\).
Because \(B_q,G_p\) have nonzero leading coefficients, both degree-positive pairs with \(1\) have fixed positive coefficient floors.
The punctured estimate at \(T=\varnothing\) therefore gives an inverse-polynomial lower bound in each directed map for every unit frozen auxiliary direction and every low unit vector, after subtracting the graph errors.

<a id="return"></a>
## Two scalar trims

Use the [unequal-volume comparison and retained-product argument](Yin_C_F0367_v5.md#assembly) with the two actual dimensions \(p+2,q+2\) and \(d+1\) new physical coordinates.
The two true fresh columns are independent across colors and a union of their incoming and outgoing tests preserves all reflected dependencies.
At deficit \(s\ge4(d+4)\), old compression or the projected raw estimates increase the retained index by \(d+4\) at cost \(N^{-C_P}\), with conditional failure at most \(N^{C_P}e^{-cs}+O(N^{-3})\).
Here the fixed coefficient basis change affects only constants; the inverse-polynomial norm and mesh exponents can be enlarged for this fixed array.
Starting \(b=\lfloor n/\log^3(n+3)\rfloor\) sites earlier with deficit \(3b+j\) yields \(j=h_n\) or \(2h_n\), logarithmic cost \(O_P(b\log N)=o(N)\) and summable failures.
At native scale \(a=\sqrt{l/N}\) the old scalar complement is \(P(ax,ay)-w\), whose top word coefficient \(a^{p+q}c_{pq}\) stays away from zero as \(a\to1\).
The free power counts, two-moment finite initialization, triangular scalar reduction, fixed-clip limits and local integrability arguments of the cited retained-product proof apply with the same fixed dimensions and degree bounds.
Its endpoint preconditioning matrices and their inverses have polynomial norm on the same true norm guard, and the total trimmed loss from those factors is \(O_P((b+j)\log N)=o(N)\).
The two trimmed limits and the fixed nonreal moving-shift pointwise limits follow.
The adjacent negative loss is bounded by the difference of the two trimmed logs plus at most \(O_P(h_n\log N/N)\) from the omitted positive parts, giving the last conclusion.

## Current assessment
[Selected decision](#decision-rectangular-trims-reviewed)

## Assessment history

### Decision rectangular-trims-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T20:04 |
| status | open |
| reason | Degree selection and a projected true linear rectangle handle arbitrary lower coefficient rows; the fixed incoming basis and triangular pencil supply both trims, pending independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Ordered polynomials](#statement) | All real rectangular arrays with nonzero top corner, original real Wigner inputs, principal trims, moving shifts and adjacent loss. |
| argument | [Conditional degree selection](#argument) | Highest usable word difference and the full affine observation when higher terms are small. |
| support | [Punctured directions](#punctures) | Spectral inverse images, frozen original color and simultaneous coordinate erasures. |
| support | [Actual bordered pencil](#pencil) | Exact affine realization and cancellation of the unwanted incoming color by a constant column operation. |
| support | [Scalar retained products](#return) | Deficit reduction, original-law initialization, two cuts and planar passage. |
| dependency | [Frozen-coordinate projection](Yin_C_F0186_v41.md#flattening) | Independent original rectangular entries and a macroscopic lower singular count. |
| dependency | [Finite-variance trim assembly](Yin_C_F0367_v5.md#assembly) | The physical dimension budget, true column laws and log-statistic passage. |

### Decision rectangular-trims-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-01T20:12 |
| status | proved |
| reason | The two principal trims hold throughout the ordered coefficient family with nonzero top corner, by the original two-color rectangle and channel tests. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Ordered rectangular family](#statement) | Real coefficients with nonzero top corner, finite second real laws and the indicated trimmed conclusions. |
| argument | [True ordered observations](#argument) | Layer thresholds, joint rectangular term, original reflected variables and physical normalization. |
| review | [Independent whole-proof review](../audits/reviews/Yin_R_F0375_v6.md#ordered-array-trims-whole-proof) | Both trims, punctured low directions, actual corner and channel counts. |

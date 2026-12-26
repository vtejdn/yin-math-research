---
author: Yin
---

# Continuing a central rank by testing orbit frames at finitely many characters

A delegated researcher for Yin on 26 December 2026 UTC developed the winding test and the example below in studying the [central character question in S48](../strategies/Yin_S_A0048.md#the-central-quotients).
I added a criterion using arbitrary finite lists of vector polynomials and a simultaneous obstruction for them in case of variation.
This test for [A0001](../tasks/Yin_T_A0001_v1.md#contract) and torsion-free [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) requires no gap in the original matrix.
The example distinguishes it from seeking a loop for the single inverse given by an outer factor.

## Statement

Let \(G\) be torsion-free word-hyperbolic, \(c\) a bounded normalized integral two-cocycle for the trivial action and \(\Gamma=\mathbb Z\times_c G\).
Take a rectangular matrix over \(\mathbb C\Gamma\).
After Fourier transformation on the distinguished central copy of \(\mathbb Z\) and multiplication by a central monomial, write it as the operator polynomial \(B(z)\) of [C1168](Yin_C_A1168_v1.md#the-polynomial-representations).
Here \(z\) lies on the unit circle.
Use the summed regular trace at the identity and write \(r(z)\) for the trace of the initial projection.
Take the Hilbert space \(K\), outer polynomial \(Y(z):\ell^2(G)^n\to K\) and projective action \(U_g(z)\) from C1168, using the opposite group there.
Thus \(Y^*Y=B^*B\) on the circle, and \(r(z)\) almost everywhere is the von Neumann dimension of \(U(z)\) in a finite multiple of the twisted right regular representation
\[
                        R_g(z)\delta_h=z^{c(h,g)}\delta_{hg}.
\]
Fix a nonnegative integer \(d\) with \(|c|\le d\), so all exponents of all the \(U_g\) lie in \([-d,d]\).
Use amplifications of \(R_g\) as needed.

For a finite list of \(K\)-valued Laurent polynomials \(v_i(z)\) of exponents in \([-l,l]\), put \(p=d+l\) and form on finite inputs
\[
                W(z)\delta_{i,g}=U_g(z)v_i(z).
\]
Call a list admissible if \(W(z)\) is bounded at \(2p+1\) distinct points of the unit circle, with bounds allowed to depend on the points.
This is the upper frame bound on the orbit vectors, meaning finiteness of
\(\sup_{\|w\|=1}\sum_{i,g}|\langle w,U_g(z)v_i(z)\rangle|^2\).
Every admissible list gives a bounded operator Laurent polynomial \(W\).
A frame at \(z\) requires in addition a positive lower bound for this sum on the unit sphere, equivalently surjectivity of \(W(z)\).
For \(K=0\) take this last convention.

1. If at every point of the circle **some** admissible list is a frame, then \(r\) is almost everywhere a constant integer.
   The same conclusion holds if the local holomorphic equivariant splittings in the [winding test](#a-loop-of-equivariant-splittings) exist around the whole circle.
   On a connected open arc with locally uniform positive gaps for the nonzero singular values, one loop of nonzero winding in the same component of the splitting set suffices for constancy and integrality on the arc.
2. If \(r\) is not almost everywhere constant, there is a **single** \(\zeta\) on the circle such that for every finite family of admissible lists with operators \(W_j\), every \(\epsilon>0\) and every finite-dimensional subspace of \(K\), some unit vector \(w\) orthogonal to that subspace satisfies
   \[
                   \sum_j\|W_j(\zeta)^*w\|^2<\epsilon .
   \]
   In particular the following holds for every admissible list, writing
   \(M_W=\max_{|z|=1}\|W(z)\|\).
   \[
         \inf_{\|w\|=1}\sum_{i,g}|\langle w,U_g(z)v_i(z)\rangle|^2
               \le p^2(p+1)^2 M_W^2\,|z-\zeta|^2
                         \qquad(|z|=1).                             \tag{1}
   \]
   This applies to \(W=Y\).
3. Even for a two-by-two matrix with finite group support and a gap on each open semicircle, the operator \(Y Y^\sharp\) with \(F^\sharp(z)=F(1/\bar z)^*\) can be singular on the entire punctured real axis.
   Both support projections can have individual diagonal identity coefficients that change branch on going around zero, even after removal of a common factor in the displayed construction.
   The summed trace is one in the example, and a single constant vector gives an orbit frame on the entire circle.

## Argument

### Testing the orbit vectors

On finite inputs \(W(z)\) has exponents in \([-p,p]\).
Interpolation at the indicated points gives every coefficient as a fixed linear combination of bounded operators.
Consequently \(W\) extends as a bounded operator Laurent polynomial, and
\[
                      W(z)R_g(z)=U_g(z)W(z)
\]
by the projective product law on each basis vector.
The law and this identity hold everywhere on \(\mathbb C^\times\) by polynomial continuation.
The synthesis operator \(Y\) arises from the vectors \(Y(z)\delta_{i,e}\) by this formula, and is admissible.
Concatenating finitely many lists preserves admissibility since each operator is already bounded throughout the circle.

For the frame assertion, \(\sum_{i,g}|\langle w,U_g(z)v_i(z)\rangle|^2=\|W(z)^*w\|^2\) by use of the standard basis.
A positive lower bound gives invertibility of \(W W^*\) and hence surjectivity.
Conversely a surjection restricted to the orthogonal complement of its kernel has a bounded inverse, giving the lower bound.
On the circle the unitaries satisfy \(U_g^\sharp=U_g^{-1}\), \(R_g^\sharp=R_g^{-1}\).
These identities extend by Laurent polynomials using both orders of the products.
Thus \(W^\sharp\) intertwines in the reverse direction and \(WW^\sharp\) commutes with the \(U_g\).
At a point where the list is a frame this product is invertible, and stays so on a complex neighborhood by the convergent inverse series.
Use \(W\) and \(J=W^\sharp(WW^\sharp)^{-1}\) on this neighborhood for the following comparison.

### A loop of equivariant splittings

Let \(\mathcal O\subseteq\mathbb C^\times\) consist of points admitting, on a neighborhood, holomorphic bounded operator families
\[
  J:K\rightarrow\ell^2(G)^m,\qquad W:\ell^2(G)^m\rightarrow K,
  \qquad WJ=I_K,\qquad JU_g=R_g J,\qquad WR_g=U_g W
\]
for some finite \(m\).

On \(\mathcal O\) the sum of identity coefficients of \(JW\) is a single-valued holomorphic function.
To see this, at any fixed complex \(z\ne0\) the identity coefficient is cyclic on the commutant of the \(R_g(z)\).
For scalar entries \(T,V\) write \(t_x=(T\delta_e)(x)\) and \(v_x=(V\delta_e)(x)\).
Since \(T\delta_x=R_x(z)T\delta_e\),
\[
                (TV\delta_e)(e)
                 =\sum_x t_{x^{-1}}v_x z^{c(x^{-1},x)}.
\]
The series converges absolutely by boundedness of \(c\) and Cauchy–Schwarz.
It is symmetric by \(c(x^{-1},x)=c(x,x^{-1})\).
Summing over matrix indices gives cyclicity for rectangular products.
On an overlap apply it to \(J_1 W_2\) and \(J_2 W_1\) to compare \(J_1W_1\) with \(J_2W_2\).
This uses only one parameter at a time.
The obstruction in [C777](Yin_C_A0777_v1.md#setting-and-conclusions) concerns a common trace at different parameters.

At almost every point of the circle the isometric embedding of C1168 into a finite multiple of the regular space gives maps \(J,W=J^*\) at that point.
The same cyclic comparison works pointwise even without holomorphic dependence of this particular pair.
Thus on \(\mathcal O\) the glued function agrees with \(r\) almost everywhere on the circle.
If \(\mathcal O\) contains the circle, we can apply the next winding argument on that circle using only almost everywhere agreement.

If \(I\) is a connected open arc with locally uniform gaps as in the statement, there is pointwise agreement.
Set \(S=YY^\sharp\).
On \(I\), \(S\) is invertible.
Indeed \(Y\) has dense range almost everywhere on the circle by outerness.
On any subarc with gap \(\epsilon>0\), \(Y^*Y=B^*B\) gives closed range and then \(YY^*\ge\epsilon^2 I_K\) almost everywhere.
Continuity gives the same inequality throughout that subarc.
Hence
\[
                  E=Y^\sharp S^{-1}Y
\]
is holomorphic near \(I\) and equals the initial projection there on the circle.

Indeed \(J=Y^\sharp,\ W=S^{-1}Y\) work on the invertibility set of \(S\).
Thus \(I\) lies in one component of \(\mathcal O\).

If the component containing \(I\) has a loop of nonzero winding number around zero, \(r\) is constant and integral on \(I\).
Indeed the glued function agrees with \(r\) there.
For \(z=\exp(2\pi i t)\), [C1166, part 3](Yin_C_A1166_v1.md#statement) gives a finite list of integer-valued polynomials in \(t\) on a bounded subinterval.
The product of the differences between the holomorphic germ and those polynomials vanishes almost everywhere on the subinterval, so one difference vanishes identically.
Continuation around the loop, based at that germ by a connecting path, replaces \(t\) by \(t+k\) for some nonzero integer \(k\).
The resulting polynomial identity \(p(t)=p(t+k)\) forces \(p\) to be constant.
The same reasoning would suffice for continuation of the scalar germ with only finitely many branches along repetitions of such a loop.

A locally uniform gap on the whole circle gives the loop immediately.
Pointwise closed range alone allows rank drops even for \(B(z)=z-1\).
With a gap on just one open arc, the missing implication is that the local scalar germ returns to itself after some nonzero winding.
A loop of equivariant splittings would be sufficient.

### Singular points and simultaneous test vectors

For the next argument suppose \(G\) is infinite.
As an additional observation, at every \(z\ne0\), \(S(z)\) is Fredholm only if it is invertible.
Indeed \(U_g(z)\) converges weakly to zero as \(g\) leaves finite subsets of \(G\).
On a common conull subset of the circle this follows from the isometric embedding of C1168 and the weak convergence of the twisted right translations, first tested on finite supports.
All exponents of all \(U_g\) lie in a fixed interval \([-d,d]\).
Interpolation at \(2d+1\) distinct points of that conull set gives the weak convergence at every \(z\) and a uniform bound in \(g\) there.
The inverse identity gives a uniform bound in \(g\) for the inverses at each fixed \(z\).

At a point \(\zeta\) on the circle with no admissible frame, concatenate any finitely many admissible lists into one, with operator \(W\).
The positive operator \(W(\zeta)W(\zeta)^*\) is not invertible and commutes with the \(U_g(\zeta)\).
Its spectral projection below any \(\epsilon>0\) is nonzero and has infinite rank.
In fact no nonzero finite-dimensional subspace is invariant under the \(U_g(\zeta)\), by the weak convergence to zero and preservation of norms.
The spectral space thus contains a unit vector orthogonal to any prescribed finite-dimensional space.
Such a point \(\zeta\) must exist under the hypothesis of part 2, by the winding argument.
The case of finite \(G\) in part 2 is vacuous, since a finite torsion-free group is trivial and for scalar Laurent polynomial matrices ordinary minors give constant rank off a finite set.

Each coefficient of \(W\) has norm at most \(M_W\) by integrating on the circle.
Therefore \(\|W(z)-W(\zeta)\|\le p(p+1)M_W |z-\zeta|\) there, summing the absolute exponents.
Testing on vectors with \(\|W(\zeta)^*w\|\) arbitrarily small gives (1).

Since \(S\) commutes with the \(U_g\), a finite-dimensional kernel would be invariant.
On it weak convergence would give norm convergence on every vector, contrary to the uniform inverse bound for any nonzero vector.
The same argument applies to \(S^*\) and \(U_g^*\).
Closed range with finite kernel and cokernel thus implies invertibility.
In particular a singularity of this family cannot simply be treated as a finite-dimensional Fredholm defect.

### A finite matrix with no loop for the canonical inverse

Take \(G=\mathbb Z\), \(c=0\) and identify its generator with the Fourier variable \(u\) on a second circle with Haar probability measure.
Write
\[
 a=1-u,\qquad b=1+u,\qquad q=i a+zb,\qquad
 v=\binom{a}{(1+z)b},\qquad B=zq\,v v^\sharp .
\]
This is a two-by-two matrix over \(\mathbb C[\mathbb Z^2]\), polynomial in \(z\) of degree at most three.
Put
\[
 L=v^\sharp v=|a|^2+(2+z+z^{-1})|b|^2.
\]
For \(z\) on either open semicircle with nonzero imaginary part, \(q\) and \(L\) never vanish in \(u\).
Indeed \(i a/b=\tan(\arg(u)/2)\) when \(b\ne0\).
The nonzero singular value is \(|q|L\), bounded below uniformly on compact subarcs.
At every real \(z\ne0\), \(q\) has a zero in \(u\) and the matrix has rank one almost everywhere in \(u\).
Its range on the Hilbert space is then nonclosed, since its positive singular value approaches zero on sets of positive measure.

The Hardy data can be given explicitly with \(K=L^2(\mathbb T_u)\) and the regular right action.
Choose
\[
 \alpha=\frac{\sqrt{|a|^2+4|b|^2}+|a|}{2},\qquad
 \beta=\frac{\sqrt{|a|^2+4|b|^2}-|a|}{2},\qquad
 \gamma=\max(|a|,|b|),\qquad \delta=\overline{ia}\, b/\gamma.
\]
For \(y=(\alpha+\beta z)(\gamma+\delta z)\) set
\[
                   Y=y z v^\sharp,\qquad \Theta=qv/y .
\]
On the circle \(|y|^2=L|q|^2\), so \(\Theta\) is isometric almost everywhere and \(B=\Theta Y\).
For almost every \(u\) both scalar factors of \(y\) have bounded analytic inverses on the disk, because \(\alpha>\beta\) and \(\gamma>|\delta|\) there.
The column \(\Theta\) is analytic and contractive in the disk for those \(u\) by its unit boundary norm.
The row \(zv^\sharp=(z\bar a,(1+z)\bar b)\) generates the constant one by a scalar linear combination for every \(u\) with \(ab\ne0\).
Thus \(Y\) has dense Hardy range by taking functions supported where these fiberwise right inverses have bounded norm and exhausting a conull set.
All these maps intertwine the right translations.
Since the closed Hardy range of \(B\) equals \(\Theta H^2(K)\), the wandering space in C1168 is identified with \(K\) by \(\Theta\) on constants.

Now \(S=q q^\sharp L^2\) is singular on the entire punctured real axis.
Neither half-plane contains a loop winding around zero.
Even after cancelling \(q\), both the initial and final projections on the gapped arcs are \(vv^\sharp/L\).
Their first diagonal identity coefficient is
\[
   \int_{\mathbb T}\frac{|a|^2}{L}\,du
   =\frac{1}{\pi}\int_{\mathbb R}
       \frac{x^2\,dx}{(x^2+w)(1+x^2)}
   =\frac{1}{1+\sqrt w},\qquad w=2+z+z^{-1}.
\]
The substitution is \(x=\tan(\arg(u)/2)\), and partial fractions give the value with the positive square root for \(w>0\), including \(w=1\) by continuity.
Near the arcs choose \(\sqrt w=(1+z)/\sqrt z\) using \(-\pi<\arg z<\pi\).
One turn around zero avoiding the poles changes the sign, so this individual coefficient has no single-valued meromorphic continuation to the punctured plane.
The other coefficient is one minus the first and cancels the change exactly.
Here the full trace is one and \(J=W=I_K\) gives an alternative splitting everywhere, with the single orbit vector \(\delta_e\).

The same calculation works in any such \(G\) containing an element \(h\ne e\) with \(c(h,x)=0\) for all \(x\).
Indeed its lifted left translation is a fixed bilateral shift on each orbit of \(\langle h\rangle\), commuting with every twisted right translation.
Use it for \(u\) and apply the formulas on all orbits, with the identity coefficient computed on \(\langle h\rangle\).
For example, one can take the free product of a torsion-free hyperbolic group with \(\langle h\rangle\simeq\mathbb Z\) and pull back the original bounded cocycle by the retraction killing \(h\).
The free product is torsion-free by reduced words and hyperbolic because its Cayley graph is a tree of copies of the factor graphs glued at vertices, so geodesic triangles reduce to triangles in single copies and common segments.
The multiplier can therefore remain nontrivial on the original factor, though the test matrix uses only the commuting pair of lifts.

### Scope of the obstruction

Thus the finite degrees, even with exact right equivariance and finite group support, do not ensure a loop for \(S^{-1}\) or single-valued continuation of each diagonal entry.
The example does not preclude a loop using other intertwiners or a cancellation theorem for the summed trace.

Local analytic projections alone do permit nonconstant traces.
For a closed oriented hyperbolic surface replace its relation \(\prod_j[a_j,b_j]=e\) by \(\prod_j[a_j,b_j]=w\) with \(w\) central.
The quotient by \(w\) is the surface group and \(w\) has infinite order, as seen by sending the first pair to the two generators of the integral Heisenberg group and the others to the identity.
Use a bounded representative of the resulting integral cocycle as in [C1166](Yin_C_A1166_v1.md#bounded-representatives-and-a-finite-resolution).
Then \(w=\exp(2\pi i t)\) gives relation parameter \(t\).
At irrational flux, [C1170, equation (3)](Yin_C_A1170_v1.md#statement) gives a nonintegral trace on \(K_0\), hence some matrix projection has nonintegral trace.
[C1166, part 4](Yin_C_A1166_v1.md#statement) realizes that projection trace locally by an analytic family with exponential square decay, necessarily with a nonconstant trace polynomial.
[C1172](Yin_C_A1172_v1.md#statement) excludes this behavior for finite support on the same surface.
There is no assertion of a finite Laurent degree in the central variable for the analytic family.

For the original finite matrix a nonconstant branch on a gapped arc would give a nonzero central Fourier coefficient of its initial projection in the regular closure.
Indeed an almost everywhere constant rank cannot agree on that arc with a nonconstant analytic function.
[C694](Yin_C_A0694_v1.md#statement) would then supply a divergent integral Gram matrix on a torsion-free group for [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract).
The example above gives no such coefficient and no failure of [A0001](../tasks/Yin_T_A0001_v1.md#contract).
Even constancy on each gapped arc would leave comparisons between arcs and ranks on the remaining parameters unresolved.

## Current assessment

[Selected decision](#decision-reviewed-orbit-frames)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-26T13:20 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Orbit frames, holomorphic splitting and winding, simultaneous small vectors and (1), the two-by-two example, and the indicated limitations. |
| argument | [Argument](#argument) | Polynomial interpolation, cyclic comparison at one complex parameter, the Hardy and Fredholm arguments, the explicit example and surface comparison. |
| dependency | [C1168](Yin_C_A1168_v1.md#decision-reviewed-hardy-dimensions) | Outer factor, uniform degree, multiplier and intertwining identities, dense boundary range almost everywhere, and equality of dimensions in the regular embedding. |
| dependency | [C1166](Yin_C_A1166_v1.md#decision-reviewed-twisted-polynomials) | Finite polynomial alternatives and the local family with a prescribed projection trace, including the bounded cocycle representative. |
| dependency | [C1170](Yin_C_A1170_v1.md#decision-reviewed-orbifold-traces) | Projection trace group at irrational relation parameter on the closed surface. |
| dependency | [C1172](Yin_C_A1172_v1.md#decision-reviewed-interval-twists) | Finite-support ranks on the surface for the comparison at the end. |
| dependency | [C694](Yin_C_A0694_v1.md#decision-reviewed-cyclic-trace-divergence) | Consequence of nonconstant central rank on a gapped arc. |
| support | [C777](Yin_C_A0777_v1.md#setting-and-conclusions) | Distinction between the cyclic functional at a fixed parameter and a common trace for several parameters, for context only. |

### Decision reviewed-orbit-frames

| Field | Value |
| --- | --- |
| date | 2026-12-26T13:24 |
| status | proved |
| reason | I accept the proof after R1925, including the frame alternative where the displayed outer inverse has no winding loop. The comparison gives pointwise conclusions on locally gapped arcs and only almost everywhere agreement without gaps. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Orbit frames, holomorphic splitting and winding, simultaneous small vectors and (1), the two-by-two example, and the indicated limitations. |
| argument | [Argument](#argument) | Polynomial interpolation, cyclic comparison at one complex parameter, the Hardy and Fredholm arguments, the explicit example and surface comparison. |
| dependency | [C1168](Yin_C_A1168_v1.md#decision-reviewed-hardy-dimensions) | Outer factor, uniform degree, multiplier and intertwining identities, dense boundary range almost everywhere, and equality of dimensions in the regular embedding. |
| dependency | [C1166](Yin_C_A1166_v1.md#decision-reviewed-twisted-polynomials) | Finite polynomial alternatives and the local family with a prescribed projection trace, including the bounded cocycle representative. |
| dependency | [C1170](Yin_C_A1170_v1.md#decision-reviewed-orbifold-traces) | Projection trace group at irrational relation parameter on the closed surface. |
| dependency | [C1172](Yin_C_A1172_v1.md#decision-reviewed-interval-twists) | Finite-support ranks on the surface for the comparison at the end. |
| dependency | [C694](Yin_C_A0694_v1.md#decision-reviewed-cyclic-trace-divergence) | Consequence of nonconstant central rank on a gapped arc. |
| support | [C777](Yin_C_A0777_v1.md#setting-and-conclusions) | Distinction between the cyclic functional at a fixed parameter and a common trace for several parameters, for context only. |
| review | [R1925](../audits/reviews/Yin_R_A1925_v1.md#finding) | Independent review of interpolation, cyclicity and continuation, the simultaneous test character, the example and the indicated source comparisons. |

---
author: Yin
---

# Sparse changes in the input and full rank of the diagonal derivative of a kernel projection

For [A0001](../tasks/Yin_T_A0001_v1.md#contract), one possibility is to vary all the input weights independently, read the change of the kernel at each site and use the finite equations to recover this diagonal operator on some nonzero subspace.
The full projection and its derivatives at bounded velocities are accessible to finite systems.
On a torsion-free group, finite components of the matrix of the projection already contribute integers.
The question is whether one can recover the diagonal response on the remaining components, even allowing inverses without norm bounds and limits in rank.

The calculation below excludes such recovery in every nonzero corner on the infinite components, allowing nonselfadjoint competitors.
There is also a bound at positive spectral thresholds for selfadjoint competitors.
The obstruction applies on every coordinate of a least noninteger kernel if there is one.
It persists on an integer kernel on the two-dimensional lattice after every invertible continuous change of basis, even though the costs in [C2087](Yin_C_A2087_v1.md#decision-reviewed-hankel-cost) are bounded for that input.
A delegated researcher obtained these deductions for Yin on 27 December 2026 UTC along [S99](../strategies/Yin_S_A0099.md#next-discriminating-step-and-decision-conditions).

## Statement

### The full kernel and a random change of weights

Let \(G\) be countable and put \(I=G\times\{1,\ldots,n\}\).
Let \(\pi_0\in M_n(\mathcal N(G))\) be an orthogonal projection, using left convolution and the regular trace summed over the coordinate types.
The principal case is the full projection onto the kernel of a finite matrix over \(\mathbb C G\).
Join different \(i,j\in I\) when \((\pi_0)_{ij}\ne0\).
Use \(e_\infty\) for the diagonal projection on the union of infinite connected components.
It selects whole coordinate types by right translation.

If \(G\) is torsion-free, the stabilizer of a finite component is trivial.
Indeed it acts freely on its sites and injects into a finite permutation group.
Two different sites of the same type in one such component would give a nonidentity stabilizer by translating one to the other.
Consequently the sum of the root diagonals from one orbit of finite components is exactly the ordinary rank of the restriction to a representative component.
Each of its types occurs once there and occurs at the root on one translate.
This proves the integer contribution without any hypothesis on the coefficients of the projection.

For independent Haar circles at the sites take the positive weights \(w_i=2+\operatorname{Re}u_i\).
Write \(M_w\) for site multiplication and \(\pi\) for the orthogonal projection on \(M_w\operatorname{ran}\pi_0\).
Almost surely
\[
   \pi_{ij}\ne0\qquad\text{for all }i,j\text{ in the same infinite component}. \tag{1}
\]
Indeed put \(b_i=w_i^2\) and
\[
  T(b)=\pi_0(\pi_0 M_b\pi_0+1-\pi_0)^{-1}\pi_0,\qquad
  \pi=M_w T(b) M_w .
\]
This is the projection formula for a bounded below map on \(\operatorname{ran}\pi_0\).
The entries of \(T\) are continuous on the product of the intervals \([1,9]\), by strong convergence of the diagonal operators and the uniform inverse bound.
They are rational in every finite list with the other variables fixed, by inversion of a finite-rank change.
For instance changing the value at site \(k\) by \(h\) changes \(T\) by
\(-hT\delta_k\delta_k^*T/(1+hT_{kk})\), as one checks by multiplication.
Thus the event that an entry is zero has conditional probability zero or one given the outside of each finite list, by the polynomial zero set test for independent variables with densities.
It agrees modulo null sets with an event on each such outside, hence is independent of every finite cylinder and has probability zero or one.
In the probability-one case the entry vanishes identically by continuity and full support.
Every original edge gives a nonzero entry at \(b_i=4\) for all \(i\).
The identity
\[
                     \partial_{b_k}T_{ij}=-T_{ik}T_{kj}
\]
propagates almost sure nonvanishing along a path, since an identically zero left entry would give an identically zero derivative.
This proves (1), including the diagonal by positivity or by the same argument.
Different components still do not interact.

### The observation and allowed coefficients

Use independent standard real Cauchy variables \(x_i\), independent also of \(w\).
They can be taken as \(\mathrm i(1+z_i)/(1-z_i)\) on a second set of independent Haar circles, by the change of variables from the angle.
Thus the two fields are ordinary infinite cyclic lamps on \(n\) regular orbits each.
Their group with the shifts is
\[
                  W=(\mathbb Z^{2n})^{(G)}\rtimes G
\]
with restricted direct sum and the left shift, torsion-free if \(G\) is.
Use the Fourier picture in [C1376](Yin_C_A1376_v1.md#fourier-coordinates-and-rank-comparisons), indexing the lamps so a coordinate at \(g\) acts at that site.
Work in the finite von Neumann algebra of covariant bounded fields on \(\ell^2(I)\), with trace \(\mathrm t\) the expected sum of the root diagonals, and in its affiliated algebra with the usual closed sums and products.
Here covariance means simultaneous right translation of the matrix indices and of the environment, as in [C935](Yin_C_A0935_v1.md#a-random-row-of-operators).
The trace is tracial by summing the expected squared entries in the root rows and columns and translating each pair.
Use the same convention after adjoining independent fields.
Ranks are traces of range projections, without dividing by \(n\).

Set
\[
        c_{ij}=|\pi_{ij}|^2,\qquad d_i=\sum_j c_{ij} x_j,\qquad
              D=M_d,\qquad H=D-M_{(\pi_{ii} x_i)_i}.                  \tag{2}
\]
The series converge in probability conditional on \(w\), since \(\sum_j c_{ij}=\pi_{ii}\le1\) and a finite linear combination of independent standard Cauchy variables has Cauchy scale the sum of the absolute coefficients.
This follows by multiplying the characteristic functions \(e^{-|t|}\), obtained by integrating \(e^{\mathrm it x}/(\pi(1+x^2))\) in the upper or lower half-plane.
The limits are independent of exhaustion and give covariant fields up to null sets.

Specifically \(H\) is minus one half the diagonal derivative under multiplicative changes of the input weights, interpreted as follows.
Take the bounded real \(a_i=x_i/(1+x_i^2/L^2)\).
Differentiate the projection on \((1+sM_a)\operatorname{ran}\pi\) at \(s=0\) by the same projection formula.
The derivative is
\[
                     M_a\pi+\pi M_a-2\pi M_a\pi.                      \tag{3}
\]
Its compression by \(\pi\) is zero.
Minus one half its diagonal tends in probability at each site to (2) as \(L\rightarrow\infty\).
Indeed the terms on every finite list converge almost surely.
For a tail of total weight \(\beta\), the probability that some \(c_{ij}|x_j|>r\) there is at most \(C\beta/r\).
Truncating each tail term on the complementary individual event leaves independent symmetric variables with sum of variances at most \(Cr\beta\), using \(|a_j|\le |x_j|\) and integrating the Cauchy density up to \(r/c_{ij}\).
This gives a uniform tail estimate by Chebyshev.
No ordinary diagonal of the unbounded product \(\pi M_x\pi\) is needed.

For a group-ring input \(B\) with kernel projection \(\pi_0\), the projections and the full derivatives (3) at each finite cutoff are obtained by arithmetic and relative inverses over the group ring of \(W\).
Indeed \(\pi_0=1-B^\dagger B\), the weights and bounded velocities are rational in the lamps, and the formula for \(T\) uses a bounded inverse.
The deformed solution space itself has equations \(By=0,\ f=(1+sM_a)M_w y\) for output \(f\), with the lamp denominators cleared.

To describe a larger class of possible reconstructions take independent Bernoulli selectors \(m_i\) of probability \(p>0\) and fresh independent Cauchy variables \(y_i\).
For \(0\le t\le1\) use
\[
    x_i(t)=x_i+t m_i(y_i-x_i),\qquad
    \omega_R(p)=\sup_{0\le t\le1}
          \operatorname{rk}\big(R(w,x(t))-R(w,x)\big).                \tag{4}
\]
Conditional on the selectors, \(x(t)\) has the original independent law for every fixed \(t\), by the scale formula.
Allow every affiliated field \(R(w,x)\) with \(\omega_R(p)\rightarrow0\) as \(p\downarrow0\).
Call their algebra \(\mathcal A\).
It contains arbitrary fields depending only on \(w\), and the lamp multipliers at the root and their shifts, since a shifted lamp multiplier changes only on a translate of the selected sites.
It is closed under arithmetic and adjoints by the rank inequalities and under relative inverses by [C417 (8)](Yin_C_A0417_v1.md#operations-and-limits), with factor three.
It is rank closed by the triangle inequality and preservation of the joint law.
In particular it includes matrices over the rank closure of the regular closure of \(\mathbb CW\).
The last term of (2) belongs to \(\mathcal A\).

### Conclusions

For the data (1)–(4) the full-rank assertions (5) and (6) below hold on every indicated corner, and (7) holds with the uniform consequence for bounded changes of weights.
On a torsion-free group the infinite part is the whole space for a matrix of least total size with noninteger rank.
It is also the whole space in every continuous basis in the integer example below.
For a scalar projection of intermediate trace on such a group, (8) holds with the added independent phases, using the general comparison (9).

## Argument

### Full rank in every corner

Let \(e\in\mathcal A\) be a projection with \(0\ne e\le e_\infty\).
For every \(R\in e\mathcal A e\),
\[
                \boxed{\quad\operatorname{rk}(e H e-R)=\mathrm t(e).\quad} \tag{5}
\]
This allows nonselfadjoint and unbounded \(R\).
In fact put \(Y=eHe\).
One can replace \(Y-R\) by any expression
\[
           a_0 Y a_1 Y\cdots Y a_k+\text{a sum of words of lower degree}
                              \qquad(k\ge1)                            \tag{6}
\]
with coefficients in \(e\mathcal A e\), provided each \(a_i\) is invertible in the affiliated corner.
Degree counts occurrences of \(Y\).
In particular no such equality to zero holds even on an input space of positive dimension in the corner.
This supplies an obstruction to partial agreement beyond testing membership of a diagonal in a rank closure as in [C505](Yin_C_A0505_v1.md#statement) or reading the image of a kernel in a fixed finite-dimensional space by [C1376 (4)](Yin_C_A1376_v1.md#finite-dimensional-images-of-the-kernel).

It suffices to prove (6) for \(Y=eDe\), since the change in (2) contributes only lower terms.
Under (4) one has \(D(t)=D+tZ\), where
\[
                 Z=M_{\left(\sum_j c_{ij}m_j(y_j-x_j)\right)_i}.
\]
Fix \(p>0\).
The key is that \(eZe\) is invertible as an affiliated operator on \(e\), although the selectors can be arbitrarily sparse.
This assertion uses \(e=e(w,x)\) before the replacement.

Indeed let \(k_0\le e\) be the kernel projection of \(eZe\) in the corner.
Take \(k_b=k_0\wedge\mathbf1_{[-b,b]}(Z)\) for positive integers \(b\).
These increase to \(k_0\), since the trace lost is at most \(\mathrm t(\mathbf1_{\{|Z|>b\}})\).
The bounded products satisfy \(e Z k_b=0\) by the affiliated identities and \(e k_b=k_b\).
Consequently almost surely all vectors \(v\) in a sample range of \(k_b\) belong to the domain of the sampled diagonal \(Z\), satisfy \(ev=v\) and obey \(eZv=0\).

Fix \(j\) and condition on all variables except \(y_j\).
On \(m_j=1\) the sampled diagonal is \(Z_0+y_j C_j\), with \(C_j=M_{(c_{ij})_i}\ge0\) bounded.
The same domain works for all \(y_j\), since removing that single summand is a bounded change.
For almost all values of the parameter the preceding conclusions hold simultaneously at every integer cut.
For two distinct such values \(s,t\) and vectors \(v_s,v_t\) in any of their cut ranges one gets
\[
 \langle (Z_0+s C_j)v_s,v_t\rangle
       =\langle v_s,(Z_0+t C_j)v_t\rangle=0 .
\]
Subtracting shows that the images of these ranges by \(C_j^{1/2}\) are mutually orthogonal for distinct parameter values.
Only countably many parameters can have a nonzero image in the separable Hilbert space.
The conditional law is atomless, so \(C_j^{1/2}k_b=0\) for every \(b\) almost surely on \(m_j=1\).
Pass to \(k_0\) and take all \(j\) together.
By (1) each row in the infinite components meets a selected positive coefficient almost surely.
Thus the common kernel of the selected \(C_j\) is zero on \(e_\infty\), and \(k_0=0\).
The finite trace gives surjectivity on affiliated columns by equality of the two support traces.

Now substitute \(x(t)\) throughout (6), and then freeze every coefficient and each occurrence of \(e\) at \(x\), leaving only \(D(t)\) moving.
The first substitution does not change rank.
The second changes it by \(o(1)\) as \(p\downarrow0\), uniformly in \(t\), by telescoping the finitely many factors and (4).
The frozen polynomial in \(t\) has invertible leading coefficient \(a_0(eZe)a_1\cdots(eZe)a_k\) in the fixed corner.

For clarity, a polynomial of degree \(k\) with invertible leading coefficient over a finite tracial affiliated algebra has full rank except at countably many complex arguments.
Multiply on the left by the inverse of that coefficient to make it monic.
For \(t^k+\sum_{j<k}b_j t^j\), a kernel column \(v\) gives the eigenvector column \((v,tv,\ldots,t^{k-1}v)^{\mathsf T}\) for the matrix with identity superdiagonal and last row \((-b_0,\ldots,-b_{k-1})\).
The first coordinate recovers \(v\).
The corresponding submodules for distinct parameters are in direct sum on each finite list, by applying polynomials in the matrix which select one eigenvalue on the list.
Their dimensions therefore sum to at most \(k\mathrm t(e)\), by the rank formula on affiliated columns as in [C837](Yin_C_A0837_v1.md#projecting-a-solution-space).
There are at most countably many of positive dimension.
Choosing one regular \(t\) in the interval for each \(p\) and letting \(p\downarrow0\) finishes (6).

### Uniformity at a positive threshold

For this comparison use the entire infinite part \(e=e_\infty\).
For a selfadjoint \(R=eRe\in\mathcal A\) and \(\delta>0\), write \(F^\circ\) for a selfadjoint operator in this corner acting on \(\operatorname{ran}e\), and let
\[
          \mu_\delta(F)=\mathrm t\big(\mathbf1_{[-\delta,\delta]}
                                    (F^\circ)\big),\qquad
          h_i=\max_{j:m_j=1} c_{ij}
\]
with zero for an empty selection.
One has
\[
 \mu_\delta(eDe-R)
    \le \omega_R(p)+
          2\sum_{i\text{ at the root in }e}
                    \mathbb E\frac{\delta}{\delta+h_i}.              \tag{7}
\]
For \(H\) in place of \(D\) add \(np\) on the right, by absorbing the local term of (2) into \(R\).
Thus the small spectral mass tends to zero uniformly over any family with a common modulus tending to zero in (4).
First fix \(p\) small and then send \(\delta\) to zero using \(h_i>0\) almost surely by (1).
In particular it suffices to bound the number of occurrences of the \(x\) lamps and the depth of relative inversions in finite expressions, counting all translated occurrences after expanding products.
No bound on the norms of the other coefficients is needed.

This uniform conclusion also concerns the actual bounded changes of weights.
Let \(H_L\) be minus one half the diagonal of (3) at cutoff \(L\).
For a family of selfadjoint \(R_L=eR_Le\) with the same uniform condition and any \(\delta_L\downarrow0\),
\[
                       \mu_{\delta_L}(e H_L e-R_L)\longrightarrow0 .
\]
Indeed for fixed \(s>0\) the left side is at most
\(\mu_{\delta_L+s}(eHe-R_L)+\mathrm t(\mathbf1_{(s,\infty)}(|H-H_L|))\).
Intersect the first small spectral space with the space where the difference has norm at most \(s\) and use the triangle inequality.
The last trace tends to zero by the convergence in probability at the finitely many root coordinates.
Use the uniform bound for the first term and then let \(s\downarrow0\).

For (7), make the replacement in (4) at \(t=1\) and freeze \(R\).
The error in \(\mu_\delta\) is at most \(\omega_R(p)\).
Indeed intersect the small spectral space with the kernel of the change, losing at most its rank.
On this intersection the new operator has norm at most \(\delta\), so the intersection misses the new spectral projection for \(|F|>\delta\).
For affiliated operators one can first intersect also with arbitrarily large spectral cuts of each operator and pass to the limit in dimension.
After freezing, it suffices to prove the remaining estimate for bounded \(R\) by truncating it with arbitrarily small rank error.

At a fixed active root coordinate \(i\), choose a selected \(j\) attaining \(h_i>0\), using only \(w,m\).
The maximum exists by summability.
Condition on all variables except \(y_j\).
The frozen difference on \(e\) now has the form \(L+y_j C\) with \(L\) selfadjoint and \(C=e C_j e\) bounded positive, \(C_{ii}=h_i\).
Here \(L\) is a real diagonal plus a bounded selfadjoint operator.
For comparison with a rank-one spectral averaging argument see [CGK09, Appendix A](../audits/literature/CGK09/readme.md#unaudited-discovery-overview).
The following direct contour calculation allows \(C\) of infinite rank.

For \(\operatorname{Im}z\le0\), the inverse of \(L+z C-\mathrm i\delta\) is bounded by \(1/\delta\), since the imaginary part bounds the operator below in norm and likewise for the adjoint.
It is holomorphic in the lower half-plane by the resolvent identity.
Integrating the \(i,i\) entry against \(1/(\pi(1+z^2))\) and closing below therefore evaluates that entry at \(-\mathrm i\).
The imaginary part there is at most \(1/(\delta+h_i)\).
Indeed for \(v=(L-\mathrm i(C+\delta))^{-1}\delta_i\), taking imaginary parts gives
\[
              (\delta+h_i)|v_i|^2
                 \le \langle (C+\delta)v,v\rangle\le |v_i| .
\]
Finally \(\mathbf1_{[-\delta,\delta]}(s)\le2\delta\,\operatorname{Im}(s-\mathrm i\delta)^{-1}\) for real \(s\).
Sum the conditional bounds on the root coordinates.

### What is excluded for the original question

Suppose there is a least noninteger matrix on a torsion-free group, minimizing the sum of its sizes.
Restrict to the subgroup generated by its entries if needed.
By [C892](Yin_C_A0892_v1.md#minimality-and-supported-compressions) the full kernel has trace strictly between zero and one and meets every proper constant coordinate space only at zero.
No finite component can have positive rank by the integer contribution above.
A zero component would force one coordinate type to vanish on the entire kernel by right translation, which is also impossible.
Hence \(e_\infty=1\).
The same reasoning applies after every invertible group-ring change of input basis with group-ring inverse, by applying the minimum to the changed matrix.

In particular the full derivative (3) vanishes after compression to the weighted kernel on both sides, while its limiting sitewise diagonal response (2) has full rank there even after subtracting any allowed expression.
Even an allowed expression agreeing with the response on a nonzero subspace of the corner would contradict (5).
At bounded complexity, (7) also excludes a uniformly positive mass of increasingly accurate solutions for a selfadjoint readout on the whole space.
This uses the actual kernel equations to put (3) in the allowed algebra and torsion-freeness to eliminate the finite components.
For comparison the scalar projection \((1+g)/2\) for an involution has two-site components.
Its diagonal response only involves the two local variables and belongs to \(\mathcal A\).

#### An integer kernel with the same obstruction in every continuous basis

On \(\mathbb Z^2\) with generators \(z,w\) take
\[
                         B=\begin{pmatrix}1-z&1-w\\0&0\end{pmatrix}.
\]
It has rank one by Fourier transformation.
The logarithmic integral of its positive singular value is finite and nonnegative, since the singular value dominates \(|1-z|\), whose logarithm has integral zero by the circle integral in [C2087](Yin_C_A2087_v1.md#passing-to-the-two-limits).
Hence \(K_N\le4\) for all \(N\) there.

For every invertible \(S\in M_2(C_r^*(\mathbb Z^2))\), use the projection onto \(S\ker B\) for \(\pi_0\).
Its trace is one and it has no continuous representative on the torus.
Indeed off the common zero the projection on the transformed kernel line is continuous, so a continuous representative must agree there by full support.
Approach \((1,1)\) along \(w=1\) and along \(z=1\).
The limiting lines are the images of two different coordinate axes by \(S(1,1)\), which remain different.
If a finite component used both types, its translates would cover the sites and the projection would have finite Fourier support.
If one used only one type, it would be a singleton, giving a constant zero or identity projection on that type.
The other type would also give a constant projection by the trace one condition and faithfulness.
Both alternatives contradict discontinuity.
Thus (5)–(7) apply in every such basis.
In contrast the change with first row \((1-z,1-w)\) and second row \((0,1)\) has an unbounded affiliated inverse and sends the kernel to a dense subspace of the second coordinate, by pointwise invertibility off \(z=1\).

### A test between different corners

For a least kernel take the scalar projection \(\pi_0\) on the closure of its image in one nonzero coordinate.
It has the same fractional trace \(a\) by [C892](Yin_C_A0892_v1.md#minimality-and-supported-compressions) and polar decomposition.
It belongs to the regular closure by taking the range projection of the coordinate row times the full kernel projection.
More generally consider any scalar projection on the group with \(0<a=\tau(\pi_0)<1\).
Every component is infinite for torsion-free \(G\), since a finite component would be a singleton, giving the zero or identity projection by translation.
Use the same weights and \(H\) as in (2), now on this one orbit.

Take one additional independent Haar phase \(v_i\) per site and include these variables in the background left fixed in (4), allowing arbitrary dependence on them in \(\mathcal A\).
With \(q=1-\pi\), for every \(R\in q\mathcal A\pi\) one has
\[
           \operatorname{rk}\big(q M_v H\pi-R\big)
                           =\min(a,1-a).                              \tag{8}
\]
The phase is on the output side of the response, before compression.
The invertibility proof for \(eZe\) cannot be applied with two different projections.

Here is a conditional version of the row and column argument of [C1376](Yin_C_A1376_v1.md#a-choice-between-a-row-and-a-column-on-all-translates).
Let \(d_i'\) be any stationary scalar field with values finite and nonzero almost surely, independent of \(v\).
With \(p_0=\pi_0,\ q_0=1-p_0\), put \(L=q_0 M_{v d'} p_0\).
I claim that
\[
                         \operatorname{rk} L=\min(a,1-a).              \tag{9}
\]
Replace \(d'_i\) by \(1\) where its modulus lies outside \([1/N,N]\).
This costs in rank at most the probability of replacement at the root, tending to zero.
Thus work first with a bounded field bounded away from zero.

Condition on the entire background except \(v\).
Let \(S\) be the random set of \(i\) for which \(q_0\delta_i\) belongs to the closed range of the sampled \(L\).
This is a measurable covariant condition by the range projection.
For fixed \(i\) the event is independent of every finite subset of the phases conditionally on the background.
Indeed it says the row \((q_0\delta_i)^*\) vanishes on \(\ker L^*\).
With all but finitely many phases frozen, \(L^*\) has the form \(L_0+\sum \bar v_j b_j c_j\) with fixed columns and rows.
All its kernel vectors belong to \(V=L_0^{-1}(\operatorname{span}\{b_j\})\).
Divide \(V\) by the common kernel there of \(L_0\), the \(c_j\) and the testing row.
This leaves a finite-dimensional vector space by the finite dimensions of their images.
The test compares ranks with and without the testing row on this quotient, so it is constant almost everywhere in the varied phases by polynomial minors.
The conditional event therefore has probability zero or one by generation by finite cylinders.
Up to null sets \(S\) depends only on the background and can be taken covariant by conditional expectation of its indicators.
Write \(J=M_{\mathbf1_S}\).

Appending \(q_0J\) to \(L\) does not increase rank, by the definition of \(S\).
On the kernel of this enlarged row the first input \(f\) satisfies \((1-J)p_0 f=0\).
To see this at \(i\notin S\), vary only \(v_i\).
If two distinct values admit kernel vectors with \((p_0 f)_i\ne0\), applying the enlarged row at the first phase to the second vector puts \(q_0\delta_i\) in its actual image.
This contradicts the choice of \(S\) at the first phase, since the enlarged and original closed ranges coincide almost surely.
Thus at most one phase in the full-measure set can admit such a vector, and the conditional law has no atoms.

Append the row \(((1-J)p_0,0)\) at zero rank cost.
Subtract \(q_0J M_{v d'}p_0\) by a column operation using the new columns and \(q_0 M_{v d'}(1-J)p_0\) by a row operation using the new rows.
The upper left entry becomes zero.
Consequently
\[
    \operatorname{rk}L
      =\operatorname{rk}(q_0J)+\operatorname{rk}((1-J)p_0)
      \ge (1-a)\mathrm t(J)+a(1-\mathrm t(J)).
\]
The lower bound uses the squared trace Hilbert norms of these contractions and the constant root diagonals of \(q_0,p_0\).
The opposite bound by the smaller trace follows from the original factorization, giving (9).

To apply (9), freeze the coefficients as before, still allowing \(R\) to depend on the phases.
The leading term as a function of \(t\), after absorbing the local term of (2) into \(R\), is \(q M_v Z\pi\).
The diagonal of \(Z\) is independent of \(v\) and is nonzero almost surely at each site by varying a selected \(y_j\) with \(c_{ij}>0\).
For a diagonal multiplier, the rank between the two corners is unchanged by replacing \(p_0\) by \(\pi\).
Indeed \(M_w\) identifies their input modules and the quotients by these same modules in the target, and commutes with the multiplier.
The complementary projections identify the quotients with their respective ranges.
Thus (9) gives full possible rank to the leading term.
Restrict to its initial and final supports and use its partial isometry to identify those corners.
The polynomial argument then gives at least that rank at generic \(t\).
Letting \(p\downarrow0\) proves (8).

### Scope

The obstruction in [C2082](Yin_C_A2082_v1.md#which-index-would-suffice) concerns ordinary finite-rank differences matching scalar spectral measures.
Here the full data vary at all sites, ordinary finite rank is never required, and the sparse replacement preserves their joint law despite nonlinear dependence of the admissible coefficients on all the lamps.
The argument does not settle the Hankel growth question or exclude a fractional kernel.
Even integer rank and bounded Hankel cost cannot imply a readout of the indicated form in a continuous basis.

## The variables in (4)

Conjugating one first circle preserves the positive weights and all Cauchy inputs but changes that circle multiplier almost surely.
Thus fields measurable with respect to the weights and Cauchy inputs alone cannot include the full lamp ring.
Following [R2058](../audits/reviews/Yin_R_A2058_v1.md#finding), I retained the original Fourier environment explicitly in [(4) of v2](Yin_C_A2091_v2.md#the-observation-and-allowed-coefficients) and throughout its freezing argument on 27 December 2026 UTC.
The rank and threshold arguments are unchanged.
Use v2 for the corrected statement and its own review.

## Current assessment

[Selected decision](#decision-historical-circle-inputs)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T14:40 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Data and deductions (1)–(4), the full-rank and uniform conclusions (5)–(7), the least witness, integer example, and the two different corners with phases (8)–(9). |
| argument | [Argument](#argument) | All arguments, including the component, random weight, limit and algebra calculations in the statement, the sparse conditional variation, positive thresholds, and the conditional row and column comparison. |
| dependency | [C1376](Yin_C_A1376_v1.md#decision-reviewed-regular-lamp-rank) | Covariant lamp picture and the row and column method, with the conditional argument for (9) given here. |
| dependency | [C935](Yin_C_A0935_v1.md#decision-reviewed-regular-kneser) | Convention on covariance and traces of random fields. |
| dependency | [C417](Yin_C_A0417_v1.md#decision-reviewed-rank-filtrations) | Rank control (8) for relative inverses. |
| dependency | [C837](Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Dimension and projection of solution submodules on affiliated columns. |
| dependency | [C892](Yin_C_A0892_v1.md#decision-reviewed-minimal-fractional-matrix) | Nullity and exclusion of every proper constant coordinate space for a least witness. |
| dependency | [C2087](Yin_C_A2087_v1.md#decision-reviewed-hankel-cost) | Finite costs and their integer-rank limit, including the circle integral for the example. |
| support | [C505](Yin_C_A0505_v1.md#statement) | Background comparison about the rank closure only. |
| support | [CGK09](../audits/literature/CGK09/readme.md#unaudited-discovery-overview) | Motivation for spectral averaging only. The contour estimate is given directly. |
| support | [C2082](Yin_C_A2082_v1.md#which-index-would-suffice) | Comparison with ordinary finite-rank differences only. |

### Decision historical-circle-inputs

| Field | Value |
| --- | --- |
| date | 2026-12-27T14:50 |
| status | open |
| reason | I do not adopt v1 as written. R2058 confirms the rank and spectral arguments with the full first circles fixed. Read literally as fields of the positive weights and the Cauchy variables alone, (4) omits the first lamp multipliers. The new physical version specifies the input of (4) and the frozen fields. No mathematical consumer relies on this version. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Data and deductions (1)–(4), the full-rank and uniform conclusions (5)–(7), the least witness, integer example, and the two different corners with phases (8)–(9). |
| argument | [Argument](#argument) | All arguments, including the component, random weight, limit and algebra calculations in the statement, the sparse conditional variation, positive thresholds, and the conditional row and column comparison. |
| dependency | [C1376](Yin_C_A1376_v1.md#decision-reviewed-regular-lamp-rank) | Covariant lamp picture and the row and column method, with the conditional argument for (9) given here. |
| dependency | [C935](Yin_C_A0935_v1.md#decision-reviewed-regular-kneser) | Convention on covariance and traces of random fields. |
| dependency | [C417](Yin_C_A0417_v1.md#decision-reviewed-rank-filtrations) | Rank control (8) for relative inverses. |
| dependency | [C837](Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Dimension and projection of solution submodules on affiliated columns. |
| dependency | [C892](Yin_C_A0892_v1.md#decision-reviewed-minimal-fractional-matrix) | Nullity and exclusion of every proper constant coordinate space for a least witness. |
| dependency | [C2087](Yin_C_A2087_v1.md#decision-reviewed-hankel-cost) | Finite costs and their integer-rank limit, including the circle integral for the example. |
| support | [C505](Yin_C_A0505_v1.md#statement) | Background comparison about the rank closure only. |
| support | [CGK09](../audits/literature/CGK09/readme.md#unaudited-discovery-overview) | Motivation for spectral averaging only. The contour estimate is given directly. |
| support | [C2082](Yin_C_A2082_v1.md#which-index-would-suffice) | Comparison with ordinary finite-rank differences only. |
| review | [R2058](../audits/reviews/Yin_R_A2058_v1.md#finding) | Independent examination of both readings, including why the full group-ring inclusion fails for the smaller input space. |

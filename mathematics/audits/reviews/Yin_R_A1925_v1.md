---
author: Yin
---

# Independent review of orbit frames and continuation of a central rank

## Finding

At 2026-12-26T13:22 UTC I independently checked for Yin the entire statement and argument selected by [C1958 v1](../../claims/Yin_C_A1958_v1.md#decision-initial), unfiltered working file Git blob `2e93216c00697b028b086838e27c1975a89400cb`.
I took no part in developing the proof.
I formed my findings in an isolated context from the fixed mathematics, the relevant Task contracts and the necessary mathematical inputs, without development dialogue, drafts, defenses or earlier verdicts on C1958.
I then checked the selected decisions and review coverage of the direct dependencies.
I find the argument correct for all three assertions and the additional Fredholm and comparison statements.
This finding gives neither a construction with varying central rank nor a completion verdict for either Task.

### Equivariance and the scalar continuation

For right translations the product in operator order is \(R_g R_h=z^{c(h,g)}R_{hg}\).
The same law holds for \(U\) by [C1168](../../claims/Yin_C_A1168_v1.md#the-polynomial-representations) with the opposite group, so \(W R_g\delta_{i,h}=U_g U_h v_i\).
Multiplying by \(z^p\) reduces interpolation to an ordinary Vandermonde system of size \(2p+1\).
Its inverse gives bounded coefficients on the entire input space, agreeing with the original ones on finite inputs.
Testing the adjoint on the standard basis gives exactly the stated sum, with no division by the number of copies.
The frame condition is \(WW^*\ge aI_K\) for some \(a>0\), equivalent to surjectivity by the bounded inverse on \((\ker W)^\perp\).
The zero target has rank zero and the surjectivity convention is consistent.
The columns at the identity of \(Y\) synthesize \(Y\) itself, since \(R_g\delta_e=\delta_g\).

On the circle unitarity gives \(W^*U_g=R_gW^*\).
Laurent continuation gives \(W^\sharp U_g=R_gW^\sharp\) everywhere on the punctured plane.
Thus \(WW^\sharp\) commutes with \(U_g\), and its local inverse at a frame gives the claimed holomorphic right inverse of \(W\).
For fixed \(z\ne0\) the cyclicity sum for two scalar intertwiners is absolutely bounded by
\[
 \max(|z|^d,|z|^{-d})\,\|T\delta_e\|\,\|V\delta_e\|.
\]
The cocycle identity at \((x,x^{-1},x)\) and normalization give equality of the two weights when \(x\) is inverted.
Summing the two matrix indices therefore permits cyclic exchange even for unequal multiplicities.
The products of \(J_1W_2\) and \(J_2W_1\) in the two orders are \(J_1W_1\) and \(J_2W_2\).
Consequently their summed identity coefficients agree on overlaps and form one holomorphic function.
This computation needs only one parameter at a time, independently of the joint trace question in C777.

The almost everywhere comparison uses the isometric embedding of C1168 and its adjoint at the same parameter.
The polar isometry identifies the initial and final dimensions in the summed trace convention.
The polynomial identity \(Y^*Y=B^*B\) extends from almost everywhere to the whole circle by continuity.
On any subarc with gap \(\epsilon\), the range of \(Y\) is closed and is dense almost everywhere, giving \(YY^*\ge\epsilon^2 I_K\) almost everywhere and then everywhere on that subarc by continuity.
Thus \(Y^\sharp(YY^\sharp)^{-1}Y\) is the initial projection pointwise there.
This step explains why global agreement without gaps is asserted only almost everywhere.

In a small logarithm chart write \(z=e^{2\pi i t}\).
[C1166, part 3](../../claims/Yin_C_A1166_v1.md#statement) gives finitely many polynomials integer-valued on \(\mathbb Z\) on a compact real subinterval of positive length.
The product of the differences with the scalar holomorphic germ vanishes on a set with a limit point there.
The identity theorem and absence of zero divisors for holomorphic germs force equality with one polynomial \(P\).
Transport to the loop and back along inverse connecting paths leaves its winding \(k\) unchanged.
Single-valuedness gives \(P(t+k)=P(t)\) as germs, impossible in positive degree for \(k\ne0\) by the leading coefficient of the difference.
For finitely many returning germs two iterations coincide and the same argument uses their nonzero winding difference.
The constant equals \(P(0)\in\mathbb Z\) and remains constant on the component by analytic continuation.
Local splittings along the entire circle put the circle in a single such component.

### Quantifiers at the singular character

For infinite \(G\), at the common conull set of embedding parameters, matrix coefficients of \(U_g\) tend to zero off finite subsets by disjointness of translated finite supports and approximation.
Interpolation at \(2d+1\) fixed such points transfers the weak convergence to each fixed \(z\ne0\), with uniform norm bounds in \(g\).
The identity \(U_g(z)^{-1}=U_g(1/\bar z)^*\) gives the corresponding inverse bound.
On a finite-dimensional invariant subspace weak convergence would imply norm convergence to zero on every vector, contradicting this bound for a nonzero vector.
This argument applies also to the adjoints.
For \(S=YY^\sharp\), the kernel of \(S\) is invariant under \(U_g\), and the kernel of \(S^*\) under \(U_g^*\).
Fredholmness forces both kernels to vanish and the range to be closed, hence gives invertibility.

If the rank varies essentially, the first assertion gives one point \(\zeta\) where no admissible list is a frame.
This choice precedes every choice of lists.
Their finite concatenation is admissible by the already established global bounds and has \(WW^*=\sum_jW_jW_j^*\).
At \(\zeta\) its spectral subspace for \([0,\epsilon)\) is nonzero and invariant under the unitary action, hence infinite-dimensional.
It meets the orthogonal complement of every prescribed finite-dimensional space in a unit vector with the strict bound claimed.
For finite \(G\), torsion-freeness reduces the problem to ordinary Laurent matrices.
Unless the matrix is zero, a nonzero minor of maximal size certifies the generic rank outside its finite zero set.
For each list the Fourier coefficient bound \(M_W\) and \(|z^s-\zeta^s|\le |s|\,|z-\zeta|\) give the factor \(\sum_{s=-p}^p|s|=p(p+1)\).
Taking vectors with adjoint norm tending to zero at \(\zeta\) and then squaring gives (1), including \(p=0\).

### The two-by-two example

The frequencies of \(zqvv^\sharp\) lie between zero and three.
For \(u\ne-1\), \(q=b(x+z)\) with \(x=\tan(\arg(u)/2)\), and \(q=2i\) at \(u=-1\).
Thus on compact subarcs of either open semicircle \(|q|L\) has a positive minimum over the second circle.
For any real \(z\ne0\) the rank is one almost everywhere in \(u\), yet the singular value \(|zq|\|v\|\|v^\sharp\|\) approaches zero on sets of positive measure near \(x=-z\).
This yields nonclosed range, also off the unit circle.

The identities \(\alpha\beta=|b|^2\), \(\alpha^2+\beta^2=|a|^2+2|b|^2\), \(\gamma\delta=\overline{ia}\,b\) and \(\gamma^2+|\delta|^2=|a|^2+|b|^2\) give the two required modulus squares \(L\) and \(|q|^2\).
Off a null set in \(u\), the two factors have no zero on the closed disk, so the boundary norm of \(qv/y\) gives a contractive analytic column there.
The row \(zv^\sharp\) times \((-1/\bar a,1/\bar b)^{\mathsf T}\) equals one when \(ab\ne0\).
Dividing this column by \(y\) gives a Hardy right inverse on each measurable set where its disk supremum norm is bounded.
These sets exhaust a conull set, and restriction to them approximates every target in Hardy norm.
Consequently the displayed \(Y\) is outer, and multiplication by \(\Theta\) carries the constants onto the wandering space of the closed Hardy range of \(B\).

Laurent continuation gives \(YY^\sharp=q q^\sharp L^2\), whose multiplier has essential infimum of its modulus zero at every nonzero real parameter.
Its invertibility set therefore admits no loop of nonzero winding.
For the two equal support projections, removing \(q\) does not change the calculation on the gapped arcs.
With Haar probability the integrand in the real variable is
\[
 \frac{1}{\pi(1-w)}
 \left(\frac{1}{1+x^2}-\frac{w}{x^2+w}\right)
 \qquad(w>0,\ w\ne1).
\]
Its integral is \(1/(1+\sqrt w)\), also at \(w=1\) by continuity.
Since \(w=(1+z)^2/z\), one circuit avoiding poles reverses the sign of \((1+z)/\sqrt z\).
The complementary diagonal coefficient cancels the branch change exactly.
Rank one almost everywhere in \(u\) holds even at \(z=\pm1\), and the regular action on \(K\) gives a frame from \(\delta_e\) at every character.
In the extension of the example, \(c(h,x)=0\) makes the left shift by \(h\) independent of \(z\) and bilateral on each orbit, so its spectral multipliers commute with the twisted right translations.
The free product construction has this property by retraction, preserves the multiplier on the original factor and has the stated torsion and hyperbolicity properties by reduced words and the vertex gluings.

### Surface comparison and conditional determinant consequence

The modified surface presentation has cyclic central kernel, infinite by the indicated Heisenberg image.
Changing to the bounded section preserves the commutator parameter.
With no cone points \(d=1\) in C1170 and \(\chi/2=1-g\), so (3) gives \(\mathbb Z+t\mathbb Z\).
At irrational \(t\), a nonintegral difference of projection traces requires a nonintegral summand.
C1166, part 4, realizes the trace locally, and an integer-valued polynomial with this value cannot be constant.
C1172, part 4, gives integer ranks at every multiplier for finite support on that surface.
The distinction already holds at the chosen parameter and requires no finite Laurent degree for the local analytic family.

For a nonconstant rank on a gapped arc, Fourier uniqueness for the bounded rank function gives a nonzero coefficient at some integer \(k\ne0\).
With central generator \(w\) and initial projection \(P\) of the original matrix the coefficient is \(\operatorname{tr}(w^{-k}P)\).
The projection lies in the actual regular closure by relative inversion.
Equivalently, starting at \(Q=I\), imposing a row \(a\) replaces the common kernel projection by \(Q-Qa^*(aQa^*)^\dagger aQ\), subtracting the initial projection of \(aQ\).
The final complement is \(P\).
The extension is torsion-free since both quotient and kernel are, and \(w^k\) has infinite order and commutes with \(P\).
These are precisely the hypotheses of C694 for the torsion-free class, allowing the resulting integral Gram matrix to be on a different group.
The example has no such coefficient.
Constancy on individual arcs alone gives no comparison across components or on the residual set.

I checked the applicable scopes of [R1119](Yin_R_A1119_v1.md#finding), [R1117](Yin_R_A1117_v1.md#finding), [R1121](Yin_R_A1121_v1.md#finding), [R1123](Yin_R_A1123_v1.md#finding) and [R645](Yin_R_A0645_v1.md#finding) against the selected direct inputs.
I used those proved results at the indicated interfaces without repeating their full upstream proof audits.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1958 v1 initial decision](../../claims/Yin_C_A1958_v1.md#decision-initial) | Fixed selection of the statement, argument, direct dependencies and contextual support. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1958_v1.md#statement) | All three assertions, pointwise and almost everywhere qualifications, the common character, (1) and the example. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1958_v1.md#argument) | Whole argument including interpolation, cyclicity, winding, Fredholmness, the explicit Hardy factors, extension of the example and both closing comparisons. |
| [Finding](#finding) | [C1168 v1](../../claims/Yin_C_A1168_v1.md#decision-reviewed-hardy-dimensions) | Opposite group convention, summed rank, central Fourier decomposition, outer factor, degree bounds, intertwining, dense boundary range and regular embedding. |
| [Finding](#finding) | [C1166 v1](../../claims/Yin_C_A1166_v1.md#decision-reviewed-twisted-polynomials) | Bounded integral representative, finite polynomial alternatives on a compact interval and local analytic realization with exponential square decay. |
| [Finding](#finding) | [C1170 v1](../../claims/Yin_C_A1170_v1.md#decision-reviewed-orbifold-traces) | Relation parameter and trace group (3) for a closed surface at irrational flux. |
| [Finding](#finding) | [C1172 v1](../../claims/Yin_C_A1172_v1.md#decision-reviewed-interval-twists) | Integral rank for every finite-support matrix on that surface at each multiplier. |
| [Finding](#finding) | [C694 v1](../../claims/Yin_C_A0694_v1.md#decision-reviewed-cyclic-trace-divergence) | Nonzero central Fourier coefficient of a commuting regular projection implies conditional divergence for an integral Gram matrix in the torsion-free class. |
| [Finding](#finding) | [C777 v1](../../claims/Yin_C_A0777_v1.md#setting-and-conclusions) | Context only for the distinction between cyclicity at one parameter and a common trace at distinct characters. |

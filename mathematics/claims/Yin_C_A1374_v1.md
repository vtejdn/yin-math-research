---
author: Yin
---
# Relative algebraic closure and scalar extension over abelian subgroups

For an abelian subgroup without relatively rigid elements, [C547](Yin_C_A0547_v1.md#statement) gives a field of commuting coefficients in the ambient rank closure.
We show that its elements algebraic over the subgroup fraction field are rational.
There is no regularity requirement on the measurable choice of algebraic roots.
We also allow algebraic coefficients in a linear relation on the right of arbitrary ambient elements, without creating any new dependence among subgroup-linearly independent coefficients.

I developed this argument for Yin on 23 December 2026 UTC for [A0003](../tasks/Yin_T_A0003_v3.md#contract) along [S13](../strategies/Yin_S_A0013.md#route).
The proof uses the event construction of C547 and the exceptional set for holomorphic operator rank in [C852](Yin_C_A0852_v1.md#nullities-and-the-potential-of-a-curve).
Moving one coordinate around a branch value can change the selected roots on only a small fraction of the torus.
Rank estimates continued along the same path force that fraction to vanish.

## Statement

Let \(A\le G\) be an abelian subgroup of a discrete group such that
\[
           (G,\langle a\rangle)\ \text{fails relative property (T)}
                          \qquad(1\ne a\in A).                     \tag{1}
\]
In particular \(A\) is torsion-free.
Use left convolution, the group von Neumann algebra \(M_G\) with canonical trace, its affiliated algebra \(U_G\) and the rank closure \(E_G\) of the actual \(*\)-regular closure of \(\mathbb CG\).
Rank is the trace of the range projection, summed on matrix diagonals.
Use the Fourier representation \(U_A=L^0(\widehat A)\) for Haar probability measure and put \(K=\operatorname{Frac}\mathbb CA\).
Indeed a nonzero element of \(\mathbb CA\) is almost everywhere nonzero by reduction to a Laurent polynomial on a finite torus and successive use of the one-variable assertion.

**Definition.**
Write \(\mathcal A_A\) for the ring of all elements of \(U_A\) satisfying a nonzero polynomial over \(K\).
The algebra generated over \(K\) by any finite list of them is finite dimensional by reduction of powers, which proves closure under addition and multiplication.
This ring includes all measurable indicators.

Then \(E_G\cap U_A\) is a field and
\[
             (E_G\cap U_A)\cap\mathcal A_A=K,\qquad
             E_G\otimes_K\mathcal A_A\longrightarrow U_G,\qquad
                  x\otimes y\longmapsto xy
                         \quad\text{is injective}.                 \tag{2}
\]
More precisely, for a subgroup \(B\le A\) the elements of \(E_G\cap U_A\) algebraic over \(\operatorname{Frac}\mathbb CB\) are exactly
\[
       \operatorname{Frac}\mathbb C B_*,\qquad
         B_*=\{a\in A:a^n\in B\text{ for some }n\ge1\}.             \tag{3}
\]
In particular this describes all algebraic elements even for a nonprimitive cyclic subgroup.

These conclusions require no condition on determinant class, torsion outside \(A\), finite generation or soficity.
They leave open the exclusion of transcendental elements of \(E_G\cap U_A\) under (1), and the replacement of \(\mathcal A_A\) by all of \(U_A\) in (2).
For comparison [C698](Yin_C_A0698_v1.md#statement) uses a determinant hypothesis for a cyclic algebraicity test and [C552](Yin_C_A0552_v1.md#statement) has full descent under prescribed character hypotheses.

## Argument

### A field preserved by all rotations

First take \(G\) countable.
For each \(1\ne a\in A\) and rational \(0<\delta<1\), use the actions and events \(D_j\) of [C547, (8)–(10)](Yin_C_A0547_v1.md#commutators-in-rank) for \(a\) and an arc of length \(\delta\).
In the tracial crossed product by \(A\) consider the following condition on \(f\in U_A\), for each of these sequences:
\[
                  \operatorname{rk}[D_j,f]\longrightarrow0.          \tag{4}
\]
The crossed product by \(A\) embeds with its trace in the one by \(G\), so the set \(F\) satisfying all tests contains \(E_G\cap U_A\).
It is a regular \(*\)-subring by the rank estimates of [C540](Yin_C_A0540_v1.md#crossing-an-event-boundary), including for relative inverses.
For every \(\chi\in\widehat A\), twisting each group unitary \(u_a\) by \(\chi(a)\) and fixing the functions of the action preserves the trace and each \(D_j\).
This is implemented on the Fourier coordinates by a diagonal unitary.
Thus \(F\) is invariant under every translation of \(\widehat A\).

For a projection \(p\in F\) apply the [arc estimate of C547](Yin_C_A0547_v1.md#the-spectral-cut) to \(p\).
Its proof uses precisely (4) and the event estimates, with the cyclic crossed product included in the one by \(A\).
For an arc \(I\) of length below \(\delta\) one gets \(\tau(p1_I(a))\le\delta\tau(p)\), since \(p\) commutes with \(a\).
Taking the infimum over these \(\delta\) and applying the result to the complementary arc gives equality with \(|I|\tau(p)\).
Consequently every nonconstant Fourier coefficient of \(p\) vanishes by testing all \(a\ne1\).
Thus the support of any nonzero member of \(F\) is one and \(F\) is a field.
In particular two members agreeing on a set of positive measure agree almost everywhere.
This argument uses (1) only to supply the sequences of tests.
The subring \(E_G\cap U_A\) itself is a field since it is closed under relative inverses.

### Reduction to a finite torus

Let \(f\in F\) satisfy a polynomial over \(\operatorname{Frac}\mathbb CB\).
Its coefficients are supported as rational expressions on some finitely generated \(B_0\le B\).
All translates of \(f\) by \(H=\{\chi:\chi|_{B_0}=1\}\) solve the same polynomial in the field \(F\), so there are only finitely many of them.
The stabilizer \(H_0\) is closed by continuity of translation in measure, obtained by truncation and \(L^2\) approximation by characters.
Thus \(H/H_0\) is finite.
For the annihilator \(A'=\{a:\chi(a)=1\text{ for all }\chi\in H_0\}\) the quotient \(A'/B_0\) embeds in the finite character group of \(H/H_0\).
Indeed characters of \(A/B_0\) separate elements, by choosing a nontrivial value on the indicated cyclic subgroup and extending one generator at a time using roots in the circle.
The same extension argument gives surjectivity of restriction to any subgroup.

The Fourier support of the bounded transform \(f/(1+|f|)\) lies in \(A'\) by invariance.
Consequently \(f\in U_{A'}\), with \(A'\) finitely generated and contained in \(B_*\).
It suffices to prove \(f\in\operatorname{Frac}\mathbb CA'\).
For the rest of the rationality argument use \(\widehat{A'}=\mathbb T^d\), where \(d\) is the rank of \(A'\).
The assertion is immediate for \(d=0\).
The field \(F\cap U_{A'}\) is invariant under every rotation of each coordinate by the extension observation.
All its ranks in the tests still use the crossed products by \(A\).

### Transporting an algebraic root

Use an irreducible equation over \(\mathbb C(z_1,\ldots,z_d)\) for \(f\), cleared of denominators to a polynomial \(P(z,w)\) of positive degree in \(w\).
Write the first coordinate as \(\zeta\) and the remaining coordinates as \(y\).
The leading coefficient and discriminant in \(w\) are nonzero polynomials in the torus coordinates by separability.
For almost every \(y\), their product as a polynomial of the first variable is nonzero.
Let \(S_y\subset\mathbb C^*\) consist of its nonzero roots.
Their number is bounded by one constant \(L\ge1\).
Off these points and zero the roots in \(w\) are finite, distinct and locally holomorphic in the first variable by the implicit function theorem.
They can be continued along every path there by covering the path by finitely many such neighborhoods.

For a polygonal path \(\gamma\) in \(\mathbb C^*\) from \(1\) to \(t\), continue the chosen root \(f(\zeta,y)\) along \(\zeta\gamma\) keeping \(y\) fixed.
Denote the endpoint value by \(f_\gamma(\zeta,y)\).
This is defined almost everywhere.
For each good \(y\) a segment of \(\gamma\) meets each circle of a specified radius at most twice, apart from constant segments with just one image point.
Thus only finitely many starting phases can hit \(S_y\).
The continuation is measurable, also for paths with a fixed number of segments and varying vertices.
Indeed away from collisions and vanishing leading coefficient along the path the local simple-root charts and the finitely many transitions persist on neighborhoods of the data, with a choice among finitely many starting labels.
These neighborhoods have a countable subcover.

We claim
\[
       \operatorname{rk}[D,f_\gamma]\le\operatorname{rk}[D,f]        \tag{5}
\]
for each individual event \(D\) in the tests.
For this we use the following consequence of [C852, part 1](Yin_C_A0852_v1.md#nullities-and-the-potential-of-a-curve).
For a norm-holomorphic operator on a connected plane domain in a finite tracial von Neumann algebra, a rank upper bound on any nontrivial circular arc inside the domain holds throughout the domain.
Indeed a failure would put the whole arc in the minus-infinity set of a subharmonic function finite somewhere.
Such a set cannot contain an arc.
In a logarithmic coordinate straightening a small subarc, take a closed rectangle with that segment as base and rescale to width \(\pi\) and height \(b\).
For an upper bound \(M\) on the rectangle and every \(K'>0\), the harmonic function
\[
              M-K'\sin(x)\sinh(b-y')
\]
majorizes the subharmonic function on the boundary and hence in the rectangle, with \(x,y'\) the two real coordinates.
Letting \(K'\) grow contradicts local integrability.
The same rank assertion on an open subset follows immediately.

Fix \(\varepsilon>0\).
On a compact set of torus data of measure greater than \(1-\varepsilon\) the leading coefficient and discriminant remain uniformly bounded away from zero along \(\zeta\gamma\).
Indeed the minimum of the absolute value of their product along the path is continuous and positive almost everywhere.
On that set, taking the chosen initial label measurably, continuation in the multiplier parameter along \(\gamma\) gives a finite chain of bounded \(L^\infty\)-valued holomorphic families, extended by zero off the set.
To see this, on a uniform neighborhood of the compact path data the roots are uniformly bounded and uniformly separated, by the polynomial root bound and the nonvanishing discriminant.
On parameter disks of sufficiently small common radius each root therefore has its own simple-root chart, by compactness, with uniform Cauchy estimates on smaller disks.
The estimates give norm holomorphy even when the chosen initial label varies measurably.
Successive disks along the path agree in their continued choices on an open overlap.
The same is true of the commutators with \(D\).

For multipliers \(\lambda\) on a small unit arc around \(1\), the continued value on this compact set agrees with \(f(\lambda\zeta,y)\) except on a set of measure tending to zero as \(\lambda\to1\).
Indeed the continued value tends uniformly there to the chosen starting value, the rotated function tends in measure to that value, and different roots are uniformly separated.
The commutator rank for the rotated function is exactly \(\operatorname{rk}[D,f]\) by the twist fixing \(D\).
Changing a function on a set of measure at most \(s\) changes that rank by at most \(2s\).
Thus on a sufficiently short arc the truncated family has commutator rank at most \(\operatorname{rk}[D,f]+4\varepsilon\).
The holomorphic rank assertion propagates this bound to the first disk and then through each open overlap to the endpoint.
Restoring the discarded set adds at most \(2\varepsilon\).
This proves (5) since \(\varepsilon\) is arbitrary, so \(f_\gamma\in F\).

### Loops and measurable choices

Consider a polygonal path out from \(1\), followed by a small polygonal loop lying in a disk of center \(b\ne0\) and radius \(\rho|b|\), then the reverse path back.
Take \(0<\rho<1/2\) small enough that \(L\arcsin(\rho)/\pi<1\).
For a fixed \(y\) the continuation must return to the same root unless \(\zeta^{-1} S_y\) meets the disk, up to the null exceptional phases already removed.
This follows by contraction in the disk and uniqueness in the simple-root charts.
For each point of \(S_y\) the eligible phases have normalized length at most \(\arcsin(\rho)/\pi\) by the angle subtended by the disk at zero.
Thus the loop fixes the chosen root on a set of positive measure.
By (5) and the field property it fixes the root almost everywhere.

For small real \(\theta\) also consider the straight chord from \(1\) to \(e^{i\theta}\).
Its continued root agrees almost everywhere with \(f(e^{i\theta}\zeta,y)\).
Indeed the measure of disagreement tends to zero by the compact restriction and separation argument above at the initial point.
Both values are in \(F\), so for every sufficiently small \(\theta\) the disagreement has measure zero.
Fix an integer \(m\ge3\) sufficiently large that this holds for \(|\theta|\le 2\pi/m\).
By composing the chords at rotated starting points, continuation along the regular \(m\)-gon once around zero returns to the initial value almost everywhere.

Use the small based loops above with rational real and imaginary parts of the vertices and disk centers and rational \(\rho\) satisfying the strict inequalities.
These are countably many, so for almost every \((\zeta,y)\) they all avoid the singularities and fix the chosen root, as does the regular polygon.
Fix such data.
Every based loop in \(\mathbb C^*\setminus\zeta^{-1}S_y\) consisting of an access path, a sufficiently small loop in a disk away from zero and the reverse access path has the same fixing property.
Indeed approximate the paths and the disk within the strict bounds by the countable choices, staying closer than the positive distance from the finite excluded set.
The resulting loops are homotopic through paths avoiding that set by linear interpolation, which preserves continuation by subdivision into simple-root charts.

These loops and the regular polygon suffice to fix the chosen root along every based loop.
For detail, first remove the winding around zero using powers of the regular polygon.
A loop of winding zero has a closed logarithm path, so contracts in \(\mathbb C^*\).
In such a contraction one can subdivide the parameter square into small triangles so that each triangle image lies in a disk of the above relative radius, by compactness and uniform continuity.
Use a polygonal loop representative, keep the boundary fixed and perturb interior vertex images slightly so that all straight edges avoid the finitely many punctures, refining along the boundary as needed.
One may take a subdivision with an interior vertex on every nonboundary edge joining two boundary vertices.
The triangle boundaries then avoid the punctures and lie in the prescribed disks.
The outer boundary is a product of the triangle boundaries transported to the base point along the edges, by cancellation of the interior edges, or by successively sweeping the rows of a triangulated square.
Every such transported boundary fixes the chosen root.
This proves the assertion, including either sign of the original winding.

Hence continuation from this starting value supplies a single-valued holomorphic root on the punctured plane with the finite set removed.
At each missing point, including zero and infinity, the elementary root bound for a polynomial with rational coefficients bounds its growth by a power of the inverse local parameter.
It extends meromorphically and is rational, as is also seen by subtracting its principal parts and using boundedness on the sphere.
In the original coordinate write this root as \(R_{\zeta,y}(z)\), with \(R_{\zeta,y}(\zeta)=f(\zeta,y)\).

To identify the measurable slice, for every \(0\le\phi\le2\pi\) concatenate \(m\) successive chords with angle increment \(\phi/m\).
For this fixed \(\phi\) the endpoint equals \(f(e^{i\phi}\zeta,y)\) almost everywhere by the chord identity.
By joint measurability and Fubini, for almost every \((\zeta,y)\) this holds for almost every \(\phi\).
Single-valued continuation then gives
\[
           f(z,y)=R_{\zeta,y}(z)
                       \quad\text{for almost every }z\in\mathbb T .
\]
Thus almost every first-coordinate slice is rational.
The same argument applies separately to every coordinate.

### From slices to a rational function

The numerator and denominator degrees of the reduced one-variable rational roots just found have a common bound \(D\).
For example take the largest degree in any coordinate among the coefficients of \(P\).
For a nonzero root the numerator divides the constant term and the denominator divides the leading coefficient after specialization by coprimality.
If the constant coefficient of \(P\) vanishes identically then irreducibility already gives \(f=0\), and other identically vanishing specializations can be discarded on a null set.

We show by induction on \(d\) that a measurable function whose coordinate slices are almost everywhere rational of degrees at most \(D\) in each numerator and denominator is rational.
The one-variable assertion is the hypothesis.
For \(d>1\), select \(2D+1\) distinct first-coordinate points \(z_i\) so that each \(f(z_i,y)\) agrees almost everywhere with a rational function \(r_i(y)\) by induction and, for almost every \(y\), these samples are values of its reduced first-coordinate rational slice with no poles at the sample points.
Such choices follow from Fubini.
For explicit measurability of the sampling condition one may recover the slice by a linear system.
For almost every \(y\) take the kernel of the Gram matrix of
\[
          1,z,\ldots,z^D,\quad -f(z,y),\ldots,-z^D f(z,y)
\]
in the measure \(dm(z)/(1+|f(z,y)|^2)\), with \(dm\) circle Haar probability.
This matrix is measurable, and elimination with the first available nonzero pivots chooses a measurable nonzero pair of polynomials in the kernel.
Its denominator polynomial cannot vanish identically, and its quotient is the slice almost everywhere.
One may discard the zeros of that polynomial when choosing the samples.

Solve \(U(z_i)=r_i V(z_i)\) over the rational function field in \(y\) for two polynomials of degrees at most \(D\).
There is a nonzero solution by the number of unknowns and \(V\ne0\).
Specializing to almost every \(y\), cross multiplication against the reduced rational slice gives a polynomial of degree at most \(2D\) vanishing at all \(2D+1\) points.
It vanishes identically, proving \(f=U/V\) almost everywhere.
This completes the proof that \(f\in\operatorname{Frac}\mathbb CA'\).

Conversely every element of \(B_*\) is algebraic over \(\operatorname{Frac}\mathbb CB\), and adjoining finitely many of them gives a finite extension.
The field of fractions of \(\mathbb CB_*\) lies in the actual regular closure by inversion of nonzero group polynomials.
This proves (3) and the first assertion of (2) for countable groups.

### Relations with algebraic coefficients on the right

We record an elementary field observation.
Let \(K\subset F'\subset U_A\) be fields with \(K\) relatively algebraically closed in \(F'\).
If \(y_1,\ldots,y_n\in\mathcal A_A\) are linearly independent over \(K\), they remain linearly independent over \(F'\) in \(U_A\).

In fact \(S=K[y_1,\ldots,y_n]\) is a product of finitely many finite field extensions of \(K\).
One can see this by adjoining one element at a time on each factor.
Its minimal polynomial on that factor is square-free since \(U_A\) has no nonzero nilpotent, and coprime factors split the algebra by polynomial Bézout identities.
Each field factor has a single generator over \(K\).
To recall the argument, the number of embeddings in an algebraic closure equals its degree by successively extending over the distinct roots at each adjoining step in characteristic zero.
A linear combination of the generators with coefficients in the infinite field \(K\) separates these finitely many embeddings by avoiding finitely many proper linear conditions, so has that same degree.
Every monic irreducible polynomial over \(K\) stays irreducible over \(F'\).
The coefficients of any monic factor over \(F'\) are algebraic over \(K\), being symmetric functions of a subset of its roots, hence belong to \(K\).
Consequently \(F'\otimes_K S\) is a product of fields with the original factor idempotents.
Multiplication into \(U_A\) preserves each nonzero idempotent and therefore is injective, proving the observation.

Represent a tensor in (2) by a row \(X\) over \(E_G\) and a column \(Y\) of elements of \(\mathcal A_A\) independent over \(K\), using a \(K\)-basis of the finite span of the right factors.
Suppose \(XY=0\).
Let \(p\) be the right support of \(X\), so \(pY=0\).
Use the countable amalgam \(\Omega=*_{A,i\ge1}G_i\).
It still satisfies (1) by pulling back representations along the fold homomorphism to \(G\).
By the [copy argument of C545](Yin_C_A0545_v1.md#the-expected-support-over-an-abelian-subgroup), the join \(V\) of the copies of \(p\) is a matrix over \(F'=E_\Omega\cap U_A\).
In particular these entries lie in a field in which \(K\) is relatively algebraically closed, by the already proved first assertion of (2) applied to \(\Omega\).
Each copy annihilates \(Y\) by the common subgroup inclusion, so their join does also, by testing against the left support of \(Y\).
The observation applied to every row gives \(V=0\).
Hence \(p=0\), \(X=0\), and the tensor vanishes.
This proves injectivity with precisely the indicated multiplication order.

### Arbitrary cardinalities and comparison

Each element of \(E_G\) uses only countably many labels in a sequence of regular expressions approximating it in rank.
Each element of \(U_A\) comes from a countable subgroup by the Fourier support of its bounded transform.
For (3) include the finite labels of the polynomial coefficients in the countable subgroup of \(A\), and for the tensor assertion do so for one algebraic equation for each entry of \(Y\).
Take the countable subgroup of \(G\) generated by all the needed labels.
By [the subgroup and rank operations](Yin_C_A0417_v1.md#operations-and-limits), all the expressions, limits and relations persist there.
Restriction of representations preserves (1) for the selected subgroup of \(A\).
Linear independence over \(K\) implies independence over its smaller subgroup field.
The countable conclusions now give the required rational expression in (3) and \(X=0\) for the tensor assertion.
The field assertion follows from C547 or the same countable reduction.

On 23 December 2026 UTC I compared the earlier determinant and rotation tests above and searched for separate rationality on measurable slices and algebraic descent from the affiliated closure under failure of relative property (T).
The proof uses elementary interpolation and the indicated project inputs.
It does not assume continuity of the original root selection.

## Current assessment

[Selected decision](#decision-reviewed-algebraic-transport)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T07:38 |
| status | open |
| reason | The continuation across exceptional phases, measurable slice identification and scalar extension await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Relative algebraic closure, roots of a subgroup and extension by measurable algebraic coefficients. |
| argument | [Argument](#argument) | Rank estimates continued along polygonal paths, small loops, slice interpolation and the copy argument. |
| dependency | [C547](Yin_C_A0547_v1.md#decision-reviewed-cyclic-gaussian) | Events (8), commutators (9), arc estimates (10)–(11) and the absence of torsion. |
| dependency | [C540](Yin_C_A0540_v1.md#decision-reviewed-kernel-characters) | Rank bounds for regular operations in the tracial crossed product. |
| dependency | [C852](Yin_C_A0852_v1.md#decision-reviewed-analytic-count) | The polar exceptional set for the supremal rank of a norm-holomorphic operator. |
| dependency | [C545](Yin_C_A0545_v1.md#decision-reviewed-cyclic-amalgam) | Join in the countable amalgam and Fourier support on the common abelian subgroup. |
| dependency | [C417](Yin_C_A0417_v1.md#decision-reviewed-rank-filtrations) | Subgroup inclusion, matrix support operations and countable rank limits. |

### Decision reviewed-algebraic-transport

| Field | Value |
| --- | --- |
| date | 2026-12-23T08:13 |
| status | proved |
| reason | The event estimates persist after continuing a root around a polygonal path. Small loops fix the selected root, the winding is controlled by short chords and the join over the amalgam gives the claimed scalar extension. The two attributions identified in the review are included below. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Relative algebraic closure, roots of a subgroup and extension by measurable algebraic coefficients. |
| argument | [Argument](#argument) | Rank estimates continued along polygonal paths, small loops, slice interpolation and the copy argument. |
| dependency | [C547](Yin_C_A0547_v1.md#decision-reviewed-cyclic-gaussian) | Events (8), commutators (9), arc estimates (10)–(11) and the absence of torsion. |
| dependency | [C540](Yin_C_A0540_v1.md#decision-reviewed-kernel-characters) | Rank bounds for regular operations in the tracial crossed product. |
| dependency | [C852](Yin_C_A0852_v1.md#decision-reviewed-analytic-count) | The polar exceptional set for the supremal rank of a norm-holomorphic operator. |
| dependency | [C545](Yin_C_A0545_v1.md#decision-reviewed-cyclic-amalgam) | Join in the countable amalgam and Fourier support on the common abelian subgroup. |
| dependency | [C417](Yin_C_A0417_v1.md#decision-reviewed-rank-filtrations) | Subgroup inclusion, matrix support operations and countable rank limits. |
| support | [C419, second scalar fact](Yin_C_A0419_v1.md#random-rows-and-rational-functions) | Earlier measurable interpolation argument, proved here at the bounded-degree scope. |
| support | [Existing source check](../audits/reviews/Yin_R_A0418_v1.md#finding) | [The Stacks Project, Tag 030N](https://stacks.math.columbia.edu/tag/030N) gives the finite separable case of the primitive element theorem proved locally. |
| review | [R1330](../audits/reviews/Yin_R_A1330_v1.md#finding) | Independent review of the full statement, proof, comparisons and five project interfaces. |

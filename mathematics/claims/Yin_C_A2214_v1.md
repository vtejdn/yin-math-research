---
author: Yin
---

# Comparing positive contractions on graph products and paying for a denominator once

On 29 December 2026 UTC a delegated strategy researcher for Yin suggested using the logarithmic potential of a diffuse marker in the resampling argument of [C1905](Yin_C_A1905_v1.md#statement).
I developed a sharp comparison for changes of the individual laws, estimates for correlated substitutions and cancellation for the marker of [C2179](Yin_C_A2179_v1.md#argument) on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
The height used for cancellation can exist just on a two-generator subgroup at one vertex.
It need not extend even to a nonzero real character of the ambient group.

## Statement

### Counting calls

Use the graph product \(G\) with permutation action by \(K\) of [C1905](Yin_C_A1905_v1.md#statement), including the optional coefficient algebra \(D\).
Thus the countable discrete group \(K\) preserves the countable simple graph, acts by identical transport of the vertex groups on each orbit and acts by trace-preserving automorphisms on the finite tracial algebra \(D\).
Use the product trace at the identity of \(K\) in \((D\bar\otimes\mathcal N(G))\rtimes K\), summed on matrix diagonals and denoted by \(\mathrm t\).
All scalar traces are faithful normal states.
Write
\[
 J_s(P)=\tfrac12\mathrm t\log(P^*P+s I),\qquad
 \ell(P)=\lim_{s\downarrow0}J_s(P)
\]
for a bounded rectangular matrix, so \(\ell\) counts the entire kernel and takes value \(-\infty\) for positive nullity.

At each vertex \(x\) of each changing orbit \(O\) take the same positive contraction \(f_x\) in the vertex group von Neumann algebra, with law \(\rho_O\) on \([0,1]\).
Build a finite rectangular matrix \(P\) by a finite linear circuit.
Its inputs are the column variables.
Take linear combinations with left coefficients that are finite sums of products of scalars, elements of \(D\), letters of \(K\) and letters of the unchanged groups.
The only other operation is a call
\[
                                y=f_x v
\]
on one previously computed scalar coordinate \(v\).
Any result may be used any finite number of times later in the circuit.
Write \(N_O\) for the number of calls on the orbit, counting the displayed operation just once irrespective of those later uses.

For a probability \(\rho\) on \([0,1]\) put
\[
 U_\rho(a)=\int\log|u-a|\,d\rho(u),\qquad
 c(\rho,\nu)=\sup_{a\notin\mathbb R}\big(U_\nu(a)-U_\rho(a)\big).
\]
The cost is nonnegative by taking \(a\) to infinity.
Replace each changing vertex group by another as in C1905 and \(f_x\) by a positive contraction \(w_x\) of law \(\nu_O\) in that vertex, again identical on its orbit.
Then for every \(s>0\),
\[
       J_s(P(f))\ \ge\ J_s(P(w))-\sum_O N_O c(\rho_O,\nu_O).          \tag{1}
\]
Use only orbits with calls.
This constant per call is best possible even for one vertex.

### Correlated substitutions

Now use just the scalars and \(K\) in the linear combinations, with a call available at each vertex.
Allow arbitrary positive contractions \(w_x\) in \(D\), equivariant under \(K\) and commuting across edges.
Evaluate the target in \(D\rtimes K\).
Define
\[
 b(\rho)=\sup_{a\notin\mathbb R}
      \big(\log\max(|a|,|1-a|)-U_\rho(a)\big),\qquad
 M(\rho)=\sup_{a\in[0,1]}-U_\rho(a).
\]
Then
\[
                 M(\rho)-\log 2\ \le\ b(\rho)\ \le\ M(\rho).
\]
The comparison (1) holds with costs \(M(\rho_O)\) in this generality.
With pairwise commuting targets it holds with costs \(b(\rho_O)\), sharp already on the two constant alternatives zero and one.
Consequently \(M(\rho)<\infty\) is necessary and sufficient for some finite universal cost per call even in the general case.

All comparisons with finite costs pass to \(\ell\).
They also give rank on the left at least rank on the right, and at equal ranks the same comparison of logarithms omitting zero.

### A marker with an integral realization

In a vertex group let \(g,h\) have a common height one under a homomorphism \(\langle g,h\rangle\to\mathbb Z\), with \(g^{-1}h\) of infinite order.
Set
\[
 x=1-g,\quad y=1-h,\quad A=x^*x+y^*y,\quad
 f=xA^{-1}x^*,\qquad d=\ell(A).
\]
Here \(x\) denotes a difference within one vertex.
For the law \(\rho\) of \(f\) we have
\[
   0\le d\le\log 4,\qquad
   b(\rho)=d,\qquad
   M(\rho)\le d+\log 2,\qquad
   U_\rho(a)\ge\log\max(|a|,|1-a|)-d
          \quad(a\in\mathbb C).                                     \tag{2}
\]
In particular \(\rho\) has no atoms.

Take square \(P\) with such markers and form the square matrix \(\widehat P\) by realizing each call \(u=fv\) with a fresh variable \(q\), one additional equation and the output
\[
                              A q=x^*v,\qquad u=xq .
\]
This gives an integral group matrix for integral group coefficients in the linear combinations.
For arbitrary changes in (1), or for correlated commuting substitutions as above,
\[
                 \ell(\widehat P)\ \ge\ \ell(P(w)).                  \tag{3}
\]
For the general equivariant substitution in \(D\) the right hand side may be decreased by \((\sum_O N_O)\log 2\).
Appending more output rows to the realized system preserves these lower bounds, allowing further such calls with their own equations.
If a finite bound results the realized system is injective.
No global character, rank integrality or approximation hypothesis on \(K\) is needed.

For (3) with just the substitution one, the common height condition may be replaced by an integer character of \(\langle g,h\rangle\) with \(|\eta(g)|>|\eta(h)|\), assuming \(h\) of infinite order.
For just zero use the reversed strict inequality and assume \(g\) of infinite order.

The same assertions about the marker hold for transports within its vertex group that can twist the group elements but still carry \(f\) to the indicated \(f\) at the next vertex.
Here the transports must define an action by isomorphisms, and the unchanged groups retain their original action.
The [examples below](#two-systems-and-a-group-with-finite-abelianization) include both the interval equations and a group with finite abelianization.

## Argument

### From one potential to the whole circuit

Use [multiplicativity in the logarithmic ring](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) throughout.
An elementary block shear has logarithm zero by conjugacy to its inverse.
In the linearization of [C1905](Yin_C_A1905_v1.md#an-affine-matrix-with-the-required-count) introduce an input variable \(v\) and an output variable \(y\) per call.
Write the input as a linear combination of the original inputs and earlier output variables, then impose \(y-f_xv=0\).
The auxiliary block is unit triangular.
This gives a block realization of \(P\) as a Schur complement with one isolated entry involving \(f_x\) per call.
The adjoint realization has Schur complement \(P^*\) and uses the same counts, even when an output has several uses.
Putting them in the two off-diagonal positions of
\[
             \begin{pmatrix}sI&P^*\\-P&I\end{pmatrix}
\]
gives a boundedly invertible matrix \(L\) with full logarithm \(2J_s(P)\) and \(2N_O\) occurrences on orbit \(O\).
Hermitizing to \(\left(\begin{smallmatrix}0&L\\L^*&0\end{smallmatrix}\right)\) doubles both numbers.

For the local test let \(X(u)\) be a selfadjoint affine pencil for real scalar \(u\) of size \(m\) over an independent finite tracial coefficient algebra and let \(\operatorname{Im} Z\ge\delta I\) there with \(\delta>0\).
Use the affine polynomial in \(z\) extending \(X(u)\).
For \(r>0\) put
\[
 V(z)=r(Z-X(z)),\qquad v(z)=\tfrac12\mathrm t\log(I+V(z)V(z)^*).
\]
By the [differentiation and mass estimate of C468](Yin_C_A0468_v1.md#a-local-logarithmic-comparison), \(v\) is smooth and subharmonic and its Riesz measure \(\sigma\) has mass at most \(m\), since \(v\le C_r+m\log^+|z|\).
The [disk argument of C508](Yin_C_A0508_v1.md#averaging-the-logarithmic-kernel) gives
\[
           \int v\,d\nu-\int v\,d\rho
                 =\int(U_\nu-U_\rho)\,d\sigma\le m c(\rho,\nu).
\]
Indeed the measures in the two means have compact support, the smooth density integrates the logarithmic singularity locally and the real line is \(\sigma\)-null.
Thus the difference needs to be evaluated only off the real line, even in the presence of coincident atoms.
Subtract \(m\log r\) from both means and send \(r\) to infinity.
The lower bound \(\delta\) on the least singular value for real \(u\) gives uniform convergence to the full logarithms.
The tensor trace of the pencil at the vertex element is precisely its scalar integral by spectral calculus.
This is the affine test of C1905 with cost \(c(\rho,\nu)\).

To detail why the resampling in C1905 applies, enlarge each changing vertex by the free product of its two groups, and select the corresponding bounded element by a Bernoulli mark, dealing with one orbit at a time.
Every polynomial trace in the Hermitization uses finitely many marks since a term is a finite product of shifted bounded elements.
No Fourier expansion of the individual element is required.
For a forced site \(o\) each occurrence changes just one coset of its stabilizer, so the common changed principal corner has size at most \(4N_O\) by pairing the adjoints.
The finite path differentiation [C1905 (5)](Yin_C_A1905_v1.md#resampling-on-the-orbit) still holds because all shifts come from the same finite list.
In the [stabilizer decomposition there](Yin_C_A1905_v1.md#the-comparison-on-finitely-many-cosets) the changed terms belong to the tensor product of the base with the vertex von Neumann algebra.
Freeness from the common remainder over the base holds for these bounded terms by separate normality.
Thus [C1808 (1)](Yin_C_A1808_v1.md#statement) and the Schur complement off the changed corner give a decrease at most \(4N_O c(\rho_O,\nu_O)\) for the trace of \(\log|i\epsilon I-T|\) on each finite compression of the Hermitization \(T\).
The [uniform polynomial approximation with derivative in C1905](Yin_C_A1905_v1.md#passing-from-polynomials-to-logarithms) uses just the norm bound, the finite paths and this corner size.
Integration in the Bernoulli parameter followed by \(\epsilon\downarrow0\) therefore gives (1) after division by four and summation.
Taking \(P=f-a\) with nonreal \(a\) and \(s\downarrow0\) proves sharpness.

### The two types of correlation

When the target contractions commute pairwise take \(D\) to be the abelian algebra they generate.
In the same resampling proof keep this whole \(D\) and replace the alternative at each forced site \(o\) by \(w_o\) in \(D\).
This entry is central in the stabilizer base because the stabilizer fixes it and the graph part commutes with \(D\).
It is therefore still in the indicated tensor algebra and the common remainder is free from that algebra over the base.
For the local comparison approximate \(w_o\) in norm by simple functions of itself with values in \([0,1]\).
On each nonzero central block of the base the preceding local test applies with a point mass as \(\nu\), using the normalized trace on that block.
Each cost is at most \(b(\rho)\), since \(|u-a|\le\max(|a|,|1-a|)\) for \(0\le u\le1\).
Weight the inequalities by the block traces and use norm continuity at the upper half-plane argument.
This proves the assertion for commuting targets.
The point masses at zero and one together force the cost \(b(\rho)\).
For \(a\in[0,1]\) approach vertically from above and use monotone convergence with a constant upper bound to obtain \(b(\rho)\ge M(\rho)-\log 2\).
Also \(b(\rho)=\sup_{\nu}c(\rho,\nu)\) over all probabilities on the interval.

For the general comparison we can suppose \(M=M(\rho)<\infty\).
Let \(\lambda\) be the arcsine law on \([0,1]\), the image of the Haar circle by \(k(u)=(2+u+u^*)/4\).
Its potential is continuous and equals \(-\log4\) on the interval.
Indeed factor \(u^2+(2-4a)u+1\) and integrate the two logarithms using the circle mean \(\log^+|\text{root}|\).
Both roots are on the circle precisely on this interval.
Integrating \(U_\rho\) against \(\lambda\) and reversing the integrals of the nonpositive kernel gives \(M\ge\log4\).
Projection of \(a\) onto the interval decreases distances to all its points, so \(U_\rho(a)\ge-M\) everywhere.
The difference \(U_\lambda-U_\rho\) is harmonic off the interval, tends to zero at infinity and has boundary upper limits at most \(M-\log4\).
The maximum principle gives \(c(\rho,\lambda)\le M-\log4\).

First apply (1) with \(k(u_x)\) for the cyclic vertex generators.
Now
\[
      v_x=2w_x-1+2i\sqrt{w_x(1-w_x)}
\]
are equivariant unitaries commuting across edges with \(k(v_x)=w_x\).
Apply [C1905 (4)](Yin_C_A1905_v1.md#cyclic-letters) to the matrix \(L\) above at positive regularization, then take that regularization down to zero.
Here the two realizations in \(L\) each use two cyclic letters per original call and \(L\) has full logarithm \(2J_s(P)\).
The resulting cost is \(\log4\) per original call.
Together the bounds give \(M\), proving also \(b(\rho)\le M\) by the constant tests.
For rank comparison divide by the negative number \(\tfrac12\log s\) and pass to the limit by bounded convergence at fixed matrix size.
At equal nullities subtract the common kernel term and use monotone convergence from an upper bound.

### Cancellation in the integral equations

The Haar laws of \(g,h\) give \(\ell(x)=\ell(y)=0\) by the circle mean.
Since \(A\ge x^*x\) and its trace is four, logarithmic monotonicity and Jensen give \(0\le d\le\log 4\).
The [isometric column of C2179](Yin_C_A2179_v1.md#two-elements-of-order-p) gives \(0\le f\le1\).
The phase of \(xA^{-1/2}\) is unitary by injectivity in the finite algebra.
Consequently
\[
  U_\rho(a)
   =\ell\big(A^{-1/2} x^*x A^{-1/2}-a\big)
   =\ell\big((1-a)x^*x-a y^*y\big)-d.                              \tag{4}
\]
The two factors \(A^{-1/2}\) are in the logarithmic ring by the finite logarithm of \(A\).
At both endpoints (4) gives \(-d\).

With the common height, the coefficient at the top after multiplying the middle polynomial in (4) on the right by \(g^{-1}\) is
\[
                     -(1-a)+a h g^{-1}
\]
at height zero.
Its logarithm is \(\log\max(|a|,|1-a|)\) by the infinite order of \(h g^{-1}\), including the cases of a vanishing scalar coefficient.
It is a unit of the logarithmic ring.
Reverse the height and apply [C513 (2)](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) in \(\langle g,h\rangle\).
The subgroup trace agrees with the ambient trace.
This proves (2), where equality for \(b\) follows by vertical limits at the endpoints.
With \(|\eta(g)|>|\eta(h)|\) only the extreme term \(-(1-a)g^{\pm1}\) is needed, giving \(U_\rho(a)\ge\log|1-a|-d\) for nonreal \(a\).
Divide the height by the generator of its image and translate the extreme to zero as before.
Interchange \(g,h\) in the extreme term for the opposite inequality of heights to get the bound with \(\log|a|\).

Eliminating the calls in the logarithmic ring gives
\[
              \ell(\widehat P)=\ell(P(f))+\sum_O N_O d_O .           \tag{5}
\]
Indeed the block on the new variables is triangular with diagonal blocks \(A\).
It is invertible in this ring, has logarithm the sum of those of the diagonal by shears and has Schur complement \(P(f)\) in the whole matrix.
The same reasoning covers a zero determinant of the Schur complement.
Now (1) and the correlated comparisons give the assertions since \(c(\rho,\nu)\le b(\rho)\).
For extra rows first include all their auxiliary equations with the selected square system, placing the new variables last.
This adds only nonnegative logarithms to its value.
The remaining output rows increase the column Gram matrix, so regularized monotonicity and passage to the limit suffice.

Finally if the transports twist the vertex groups while respecting the markers, the joint law of the markers, unchanged letters, \(D\) and shifts stays the same.
Move all shifts to the right in a word.
The translated markers are the same in both actions and the product trace at the identity gives equality of moments.
These determine the bounded spectral laws used before elimination.
The pivot logarithms in (5) are still the individual vertex logarithms.

### Two systems and a group with finite abelianization

Take the first two outputs of [C2179 (5)](Yin_C_A2179_v1.md#argument) in the following group matrix form, writing \(f\) for the marker at the chosen site and \(w\) for a shift,
\[
 \begin{split}
   &f(w-v)\xi+(1-f)((A_0+a'A_1)\xi+A_2\zeta),\\
   &f(w-v)\zeta+(1-f)(w\zeta-b'w\xi).
 \end{split}
\]
Use any allowed integral background coefficients, with \(v,w\) group elements such that \(w^{-1}v\) has infinite order.
Setting \(f=1\) gives two copies of \(w-v\) with full logarithm zero by the circle mean.
Thus the realized square system already has nonnegative full logarithm.
This persists with the guard rows there, including any calls used only by the guards.
The time direction need not have an infinite cyclic quotient.

Likewise take the second expression in [C1396 (3)](Yin_C_A1396_v1.md#a-marker-from-positive-contractions) for \(l\ge2\) by imposing
\[
        (1-(1-f)V)y-f\xi=0,\qquad
                   fVy-V^l f\xi=0.
\]
Use a shift \(V\) of infinite order.
At one the first equation eliminates \(y\) with identity pivot and the second gives \(V-V^l\) with full logarithm zero.
The integral realization has nonnegative full logarithm, also after appending \((1-f)\xi\).
This reasoning needs no inverse for the displayed first coefficient before specialization.

For an example with no global real character take the group \(K\) of affine motions of \(\mathbb R^3\) generated by
\[
 a(X,Y,Z)=(X+1,-Y,-Z),\qquad b(X,Y,Z)=(-X,Y+1,-Z+1).
\]
The squares \(a^2,b^2,(ab)^2\) generate the normal translation subgroup \(2\mathbb Z^3\), and the quotient is the Klein four group by the square relations and the linear parts.
Each of the other three cosets has odd translation on the axis fixed by its linear part, proving torsion-freeness.
The translations along each coordinate axis are conjugate to their inverses, giving finite abelianization.
Use the edgeless graph on \(K/\langle a\rangle\) with vertex group free on \(g,h\).
Transport by the permutation action twisted by the sign character sending \(a\) to minus and \(b\) to plus, available from the quotient.
Use the involution
\[
          \alpha(g)=g^{-1},\qquad \alpha(h)=g h^{-1}g^{-1}
\]
for the minus sign.
It fixes \(f\), since \(\alpha(x)=-xg^{-1}\) and \(\alpha(A)=g A g^{-1}\).
The semidirect product is torsion-free by the free product normal form and projection to \(K\).
It is generated by \(a,b\) and the two letters at the identity coset.
There \(a\) fixes the site and negates both generators in the abelianization of its vertex group, so the whole abelianization is finite.
For instance one may use \(V=b\) in the second system.

This rules out a divergent logarithm from these substitutions under the indicated local hypotheses.
It gives no such exclusion when neither generator yields a height on the two-generator subgroup.

## Current assessment

[Selected decision](#decision-reviewed-marker-cost)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T00:51 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Optimal law and commuting costs, arbitrary equivariant substitutions, the two-generator marker, integral realization and applications. |
| argument | [Argument](#argument) | Affine test, counts, resampling, arcsine comparison, subgroup extremes, elimination and examples. |
| dependency | [C1905](Yin_C_A1905_v1.md#decision-reviewed-orbit-logarithms) | Permutation action, stabilizer freeness, finite paths, passage to trace logarithms and cyclic specialization. |
| dependency | [C1808](Yin_C_A1808_v1.md#decision-reviewed-free-interpolation) | Interpolation over the matrix stabilizer base. |
| dependency | [C468](Yin_C_A0468_v1.md#decision-reviewed-lamp-comparison) | Smooth subharmonic trace and Riesz mass bound. |
| dependency | [C508](Yin_C_A0508_v1.md#decision-reviewed-conditional-lamp-rates) | Comparison of means by the disk formula. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Affiliated logarithmic ring, inversion and multiplicativity in finite tracial algebras. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Extreme coefficient at a subgroup height. |
| dependency | [C2179](Yin_C_A2179_v1.md#decision-reviewed-prime-intervals) | Isometric column and the interval equations being tested. |
| dependency | [C1396](Yin_C_A1396_v1.md#decision-reviewed-endpoint-circuits) | Two rows supplying the second test. |

### Decision reviewed-marker-cost

| Field | Value |
| --- | --- |
| date | 2026-12-29T00:56 |
| status | proved |
| reason | The resampling uses one corner per scalar call and the potential test is sharp for changes of the individual laws. R2179 checks the correlated bounds, pivot cancellation and both applications. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Optimal law and commuting costs, arbitrary equivariant substitutions, the two-generator marker, integral realization and applications. |
| argument | [Argument](#argument) | Affine test, counts, resampling, arcsine comparison, subgroup extremes, elimination and examples. |
| dependency | [C1905](Yin_C_A1905_v1.md#decision-reviewed-orbit-logarithms) | Permutation action, stabilizer freeness, finite paths, passage to trace logarithms and cyclic specialization. |
| dependency | [C1808](Yin_C_A1808_v1.md#decision-reviewed-free-interpolation) | Interpolation over the matrix stabilizer base. |
| dependency | [C468](Yin_C_A0468_v1.md#decision-reviewed-lamp-comparison) | Smooth subharmonic trace and Riesz mass bound. |
| dependency | [C508](Yin_C_A0508_v1.md#decision-reviewed-conditional-lamp-rates) | Comparison of means by the disk formula. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Affiliated logarithmic ring, inversion and multiplicativity in finite tracial algebras. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Extreme coefficient at a subgroup height. |
| dependency | [C2179](Yin_C_A2179_v1.md#decision-reviewed-prime-intervals) | Isometric column and the interval equations being tested. |
| dependency | [C1396](Yin_C_A1396_v1.md#decision-reviewed-endpoint-circuits) | Two rows supplying the second test. |
| review | [R2179](../audits/reviews/Yin_R_A2179_v1.md#finding) | Independent inspection of the full statement and argument at the eight input interfaces. |

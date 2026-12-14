---
author: Yin
---

# Character twists, relative property (T) and the number of letters in a grading

The main agent for Yin developed this obstruction on 14 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S27](../strategies/Yin_S_A0027.md#mechanism).
A deformation by invariant characters on the kernel of a quotient changes the multiplication of homogeneous unitaries by a scalar cocycle.
We combine the projective comparison of [Nicoara, Popa and Sasyk](../literature/pdf/NPS07.pdf#page=5) with an estimate for the Fourier coefficients of bounded rational expressions.
The estimate uses the rank of a commutator with an event projection and requires no bound on the singular values of any denominator.

## Statement

Groups are countable and discrete.
Represent them by left convolution, use the canonical trace and sum traces over matrix diagonals.
Let \(\rho:J\to G\) be a surjection, \(N=\ker\rho\), \(H\le G\) and \(J_H=\rho^{-1}(H)\).
Form the abelian group and subgroup
\[
      A=N/[J,N],\qquad
      K=\operatorname{image}\big(N\cap[J_H,J_H]\longrightarrow A\big).     \tag{1}
\]
Suppose \((G,H)\) has [relative property (T)](Yin_C_A0533_v1.md#statement).
Let \(U_g\) be a projective unitary representation of \(G\) in a nonzero corner of \(\mathcal N(J)\) with normalized scalar multiplier \(\omega\), so
\[
 U_1=e,\qquad \tau(e)=t,\qquad
 U_gU_h=\omega(g,h)U_{gh},\qquad
                   \operatorname{supp}\widehat{U_g}\subseteq\rho^{-1}(g).
                                                                         \tag{2}
\]
The support is taken on applying the operator to \(\delta_1\).
Then **\(K\) is finite**.
In particular, every real character of \(N\) invariant under \(J\) vanishes on \(N\cap[J_H,J_H]\).
Here a real character means an additive homomorphism to \(\mathbb R\).

There is also a quantitative restriction.
Choose a finite \(F\subset G\) containing \(1\) and \(0<\kappa\le1\) such that a unit vector moved by less than \(\kappa\) on \(F\) in any ordinary unitary representation is within \(1/4\) of an \(H\)-fixed vector.
We recall existence below.
Choose lifts \(j_g\) with \(j_1=1\).
For \(g\in F\) suppose that
\[
                        X_g=U_g j_g^{-1}
\]
has a regular expression over \(\mathbb C N\) using actual affiliated operations.
Use finite formulas with sums, products, adjoints, matrix formation, inverses and relative inverses, in the sense of the [actual regular closure](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions).
Use a tree, counting repeated subexpressions with multiplicity.
Count each group letter once, multiplying its weight by three at each enclosing relative inverse but with no change for an ordinary inverse.
Scalar constants have weight zero.
Let \(d\) be the largest total weight of one of these formulas, and \(m\) the number of distinct letters in their union.
Then
\[
       |K|\le
        \left\lceil\frac{4096\pi^2(1+d)}{t\kappa^2}\right\rceil^{m}.       \tag{3}
\]
The coefficients can be arbitrary complex numbers.
In the [full grading problem of C537](Yin_C_A0537_v1.md#statement) the formulas exist with rational coefficients and only ordinary inverses.
There is no determinant, soficity or torsion assumption in (1)–(3).

For a fixed finitely generated torsion-free \(G\) with a fixed normal subgroup \(H\) having relative property (T), there are the following examples.

* A surjection factoring over \(G\) through the specified integral central extension by \(\mathbb Z\) cannot admit (2), even allowing any multiplier and arbitrary von Neumann algebra coefficients.
  The conclusion holds whenever the map onto \(G\) lifts to that extension, without requiring the lifted map to be onto.
* Assuming failure of [complex strong Atiyah for torsion-free groups](../tasks/Yin_T_A0001_v1.md#contract), for every odd \(n\ge3\) there is a torsion-free \(J_n\) mapping onto the central extension modulo \(n\), whose composite onto \(G\) admits full grading with trace \(1/16\).
  On any such composite surjection, \(n\) divides \(|K|\) whenever (2) holds.
  Thus even with fixed \(G,H\) and trace \(1/16\), no fixed finite collection of rational formulas for the coefficients after removing the lifts can serve all these surjections.
  In fact the total number \(b\) of letter occurrences for ordinary inverse formulas on \(F\) must satisfy \(b\log(2+b)\ge c\log n\) for a constant \(c>0\) independent of \(n\).

This is a restriction on the chosen covering homomorphism.
The group \(G\) in the examples admits the identity grading without any additional hypothesis.

### An estimate for Fourier coefficients

There is a separate assertion for any group \(N\).
For a probability-preserving action on a probability space with event \(D\) put \(l(a)=\Pr(D\triangle aD)\).
For a countable set with a group action and commensurated subset \(D\) one may instead put \(l(a)=|D\triangle aD|\).
If a finite regular expression as above gives a bounded matrix \(T\) over \(\mathcal N(N)\), then
\[
           \sum_{a\in N}\|\widehat T(a)\|_{\rm HS}^2\,l(a)
               \le \|T\|^2 \sum_i w_i\,l(a_i),                       \tag{4}
\]
where the Euclidean matrix norm on the left sums squares over all entries, \(\|T\|\) is the operator norm, and \(a_i,w_i\) are the individual scalar letter occurrences and weights.
For a character \(\chi:N\to\mathbb T\) one can take \(l(a)=|\arg\chi(a)|/\pi\) with principal argument.
For an additive \(\theta:N\to\mathbb R\) one may take \(l(a)=|\theta(a)|\).

## Argument

### Crossing an event boundary

Take the tracial crossed product of the probability space by \(N\).
For clarity we use the algebra generated by functions and unitaries \(a\), with \(a f a^{-1}=f\circ a^{-1}\).
On finite sums \(\sum_a f_a a\) the trace integrates \(f_1\).
Indeed the trace identity follows from invariance and the squared trace norm is \(\sum_a\|f_a\|_2^2\).
In the Hilbert completion the generators act boundedly by left and right multiplication.
The identity vector is cyclic on both sides and separating for the left von Neumann algebra by the commuting right action.
The vector state extends the trace identity there by separate weak continuity, first in one and then the other factor.
The group subalgebra therefore has its regular trace, with its normal faithful realization identified by the trace Hilbert spaces.
Actual inverses and relative inverses are unchanged in the larger affiliated algebra, since the supports and polar decompositions agree there.

Let \(P\) denote the event projection and use diagonal copies in the appropriate matrix sizes.
Write \(\partial T=PT-TP\), with the copies on the two sides allowed to have different sizes.
For a group letter \(a\),
\[
                  \partial a=(1_D-1_{aD})a,\qquad
                  \operatorname{rk}(\partial a)=l(a).
\]
Ranks are traces of range projections.
The rank of a sum or of a matrix assembled from blocks is at most the sum of the ranks, and multiplication cannot increase the smaller rank.
These inequalities follow from dimensions of closed images and the polar decomposition, also for affiliated matrices by their range modules.
The product rule, adjoints and the identity
\(\partial(T^{-1})=-T^{-1}(\partial T)T^{-1}\) control these operations.

For the relative inverse \(Y=T^\dagger\) write \(L=TY,\ R=YT\) for the left and right supports.
Then
\[
 \begin{split}
       R(\partial Y)L&=-Y(\partial T)Y,\\
       (1-R)(\partial Y)&=(1-R)P RY,\\
       (\partial Y)(1-L)&=-Y L P(1-L).
 \end{split}
\]
The last two right sides have rank at most \(\operatorname{rk}(\partial T)\).
Indeed \(R P(1-R)=-Y(\partial T)(1-R)\) and \((1-L)P L=(1-L)(\partial T)Y\), and adjoints preserve rank.
The omitted corner \((1-R)(\partial Y)(1-L)\) vanishes.
This proves the weight factor three and gives
\[
                      \operatorname{rk}(\partial T)
                                 \le\sum_i w_i l(a_i).
\]
For bounded \(T\), the two off-diagonal blocks of \(\partial T\) relative to \(P\) have orthogonal inputs and outputs, so \(\|\partial T\|\le\|T\|\).
Taking the squared trace norm and using orthogonality of Fourier coefficients proves (4).

For a commensurated subset on a countable set, use independent bits of probability \(\epsilon\) on the set and a separate independent fair bit.
Let \(a\) permute the first bits and add to the fair bit the parity of the **new** bits on \(D\triangle aD\).
This preserves probability and gives an action since the sets compose by symmetric difference with the translated sets.
For the event of a fair bit equal to one, the symmetric difference has probability
\[
                    \frac{1-(1-2\epsilon)^{|D\triangle aD|}}{2}.
\]
Divide (4) by \(\epsilon\) and use Fatou's lemma as \(\epsilon\) decreases to zero.
For a character use the rotation action on the circle with normalized length and a semicircle.
For an additive real character use \(\exp(i\epsilon\theta)\) and multiply by \(\pi/\epsilon\) before taking the limit.

### Relative property and projective comparison

We include the relevant projective argument from [NPS07, Lemma 1.1 and Theorem 1.2](../literature/pdf/NPS07.pdf#page=5) to specify the constants.
First we justify the choice of \(F,\kappa\) for the definition of relative property (T) requiring just a nonzero \(H\)-fixed vector.
If the choice were impossible, there would be unit vectors \(\xi_i\) in representations \(\pi_i\) of \(G\) at distance at least \(1/4\) from the respective \(H\)-fixed spaces, with displacement less than \(2^{-i}\) on increasing finite sets exhausting \(G\).
Then
\[
                   b(g)=(\pi_i(g)\xi_i-\xi_i)_i
\]
is a cocycle for the direct sum representation.
It is unbounded on \(H\).
In the first \(r\) coordinates the vector of the \(\xi_i\) has distance at least \(\sqrt r/4\) from the fixed space.
The closed convex hull of its \(H\)-orbit contains a fixed vector by minimizing norm, so its displacement has supremum at least this distance.

For \(u>0\), \(g\mapsto\exp(-u\|b(g)\|^2)\) is positive definite.
Indeed the matrix for any finite list of orbit points uses squared distances between the points.
Factoring out the diagonal exponentials leaves the entrywise exponential of the real Gram matrix multiplied by \(2u\), positive by the tensor power series.
Complete the span of formal group symbols with this Gram kernel after dividing by the null space.
Left translation is unitary and the identity vector is almost fixed on any prescribed finite set for small \(u\).
Along \(h_i\in H\) with \(\|b(h_i)\|\to\infty\), all translated matrix coefficients between the symbols tend to zero by the triangle inequality for cocycle lengths.
Density gives the same for all vectors.
This excludes \(H\)-fixed vectors and contradicts relative property (T).

For a projective representation \(S_g\) and a unit vector \(\xi\) moved by less than \(\kappa/2\) on \(F\), let \(S_g\) act by conjugation on Hilbert-Schmidt operators.
This ordinary representation moves the projection onto \(\mathbb C\xi\) by less than \(\kappa\), by the rank-one tensor identity.
There is an \(H\)-fixed Hilbert-Schmidt operator within \(1/4\) of that projection, so its selfadjoint part is within \(1/4\) in operator norm.
Its spectral projection above \(1/2\) has rank one, since the quadratic form on \(\xi\) exceeds \(1/2\) and on the orthogonal complement is less than \(1/2\).
Thus the projective representation has an \(H\)-invariant line.
The eigenvalues there exhibit the restricted multiplier as a coboundary.

### Twisting a homogeneous representation

Choose a normalized section \(j_g\) of \(\rho\) and put \(n(g,h)=j_g j_h j_{gh}^{-1}\in N\).
By (2), \(X_g\in\mathcal N(N)\), by [compression to the identity coset](Yin_C_A0533_v1.md#characters-and-the-homogeneous-components).
For a character \(\chi\) of \(A\), also written on \(N\), let \(\theta_\chi\) multiply the Fourier coefficients on \(N\) by \(\chi\).
It is a trace-preserving automorphism by conjugation by the diagonal character on \(\ell^2(N)\), and commutes with the \(J\)-action by invariance.
Set
\[
              V_g^\chi=\theta_\chi(X_g)j_g,\qquad
              e_\chi=\theta_\chi(e).
\]
Then \(V_g^\chi\) is unitary in the corner \(e_\chi\) because the left support transforms by \(\theta_\chi\), as does the right support after moving \(j_g\) past it.
Multiplying two expressions and using
\(X_g(j_g X_h j_g^{-1})n(g,h)=\omega(g,h) X_{gh}\) gives multiplier
\[
                 \omega(g,h)\overline{\chi(n(g,h))}.                \tag{5}
\]
The inverse character in (5) comes from the unchanged factor \(n(g,h)\) in the product of the two section letters.

Suppose two characters \(\chi,\psi\) satisfy
\[
      \max_{g\in F}\|V_g^\chi-V_g^\psi\|_2
                           <\epsilon=\kappa\sqrt t/16.               \tag{6}
\]
On \(e_\chi L^2(\mathcal N(J))e_\psi\) let \(S_g\) act by left multiplication by \(V_g^\chi\) and right multiplication by \((V_g^\psi)^*\).
The vector \(e_\chi e_\psi\) has norm at least \(\sqrt t-\epsilon\) by the test at \(1\).
Its displacement on \(F\) is at most \(2\epsilon\), by comparing \(V_g^\chi e_\psi\) with \(e_\chi V_g^\psi\) through \(V_g^\psi\).
Thus its normalization gives the preceding projective comparison.
Writing \(\eta=\psi\overline\chi\), we find scalars \(r_h\) of modulus one on \(H\) with
\[
                  \eta(n(h,h'))=r_h r_{h'}\overline{r_{hh'}}.
\]
Hence \(a j_h\mapsto\eta(a)r_h\) for \(a\in N,\ h\in H\) defines a character on \(J_H\), by invariance of \(\eta\).
It kills commutators.
So (6) implies agreement on \(K\).

The characters on \(A\) form a compact space for pointwise convergence, as a closed subset of a countable product of circles.
Each \(\chi\mapsto V_g^\chi\) is continuous in the Hilbert space norm \(\|\cdot\|_2\) by square summability of the coefficients.
Thus only finitely many restrictions to \(K\) occur.
Every character of a subgroup of a countable abelian group extends to the group.
Adjoin one generator at a time, taking a suitable root if a least positive multiple lies in the preceding subgroup, then take the union.
A cyclic subgroup of infinite order would give infinitely many characters.
If all elements have finite order, every finitely generated subgroup is finite, with as many characters as its order by adjoining generators successively.
This proves finiteness of \(K\), and shows the number of distinct restrictions is exactly \(|K|\).

### Counting the restrictions with rational formulas

Partition the circle into \(M=\lceil 4096\pi^2(1+d)/(t\kappa^2)\rceil\) arcs of equal length.
Two characters agreeing on the arc index at each of the \(m\) input letters give \(|\arg\eta(a_i)|\le 2\pi/M\).
Use the semicircle form of (4), \(\|X_g\|=1\) and \(|1-z|^2\le\pi|\arg z|\) on the circle.
For \(g\in F\) this gives
\[
 \begin{split}
 \|V_g^\chi-V_g^\psi\|_2^2
       &=\sum_{a\in N}|1-\eta(a)|^2\,|\widehat X_g(a)|^2\\
       &\le \pi\sum_i w_i|\arg\eta(a_i)|
         \le 2\pi^2 d/M < \epsilon^2 .
 \end{split}
\]
Now (6) gives (3).
In particular, for ordinary inverses \(m,d\le b\), so a fixed lower bound on \(t\) and a fixed pair \(F,\kappa\) give the stated growth requirement whenever \(n\) divides \(|K|\).

### An integral extension and its finite central quotients

Put
\[
    \Lambda=\left\langle
       \begin{pmatrix}1&3\\0&1\end{pmatrix},
       \begin{pmatrix}1&0\\3&1\end{pmatrix}\right\rangle,\qquad
    H=\mathbb Z^2,\qquad G=H\rtimes\Lambda .
\]
This \(\Lambda\) is torsion-free by the [binomial calculation of C121](Yin_C_A0121_v1.md#the-obstruction-to-an-amenable-action), applied after adjoining a third diagonal entry \(1\).
Thus \(G\) is finitely generated and torsion-free.

For completeness, relative property (T) here follows directly by the spectral measure argument for the two shears.
In the contrary case take unit vectors in representations with no \(H\)-fixed vector and displacements on the generators tending to zero.
Use the joint spectral measures of the two commuting unitaries for \(H\) at these vectors.
They are probabilities on \(\mathbb R^2/\mathbb Z^2\) giving the origin no mass, since that spectral projection is the fixed space.
They concentrate near the origin by integrating the squared differences of the two coordinate characters from one.
Their translates by each of the two inverse transpose shears differ by quantities tending to zero against all functions bounded by one, by covariance and the bound twice the vector displacement.
Send each nonzero representative in the centered half-open unit square to its real projective direction.
For either fixed shear this map intertwines the action near zero away from zero, where no wrap occurs.
Thus any weak limit of a subsequence on the compact projective line is invariant under both inverse transpose shears.
Each shear is conjugate on the complement of its fixed line to a nonzero translation on the real line, so any invariant probability is concentrated at that fixed line, by the disjoint translates of a half-open interval.
The two fixed lines differ.
This proves the claim.

Write \(g=(v,\lambda)\), \(h=(w,\mu)\), and let
\[
                    a(g,h)=\det(v,\lambda w).
\]
Bilinearity and invariance under \(\Lambda\) give the normalized cocycle identity by expansion.
Let \(E_\infty\) be the central extension with multiplication
\[
           (c,g)(c',h)=(c+c'+a(g,h),gh),\qquad c,c'\in\mathbb Z,
\]
and \(E_n\) the same extension with the central coordinate reduced modulo \(n\).
The commutator of any lifts of the two basis vectors of \(H\), in the order \(xyx^{-1}y^{-1}\), has central coordinate \(2\).
A lift of \(\rho\) to \(E_\infty\) would send \(N\) to the center, so this commutator would give an element of \(K\) of infinite order.
The same reasoning for a lift to \(E_n\) gives a surjection \(K\to\mathbb Z/n\mathbb Z\) for odd \(n\).
This proves the obstructions, independently of any Atiyah hypothesis.

### Realizing the finite quotients at a fixed trace

Assume now failure of complex strong Atiyah for torsion-free groups.
Reduction of the vectors of \(H\) modulo \(n\), keeping \(\Lambda\) and the central coordinate, maps \(E_n\) onto \(B\rtimes\Lambda\) with torsion-free kernel \(n\mathbb Z^2\).
Here \(B\) is the central extension of the single finite site \((\mathbb Z/n\mathbb Z)^2\) by \(\mathbb Z/n\mathbb Z\) given by the determinant.
Apply [C538](Yin_C_A0538_v1.md#statement) and its pullback to obtain a surjection \(J'_n\to E_n\) from a torsion-free group with full grading of trace \(1/4\).
Write the representing unitaries as \(W_{(c,g)}\), with unit \(e'\), and \(Z=W_{(1,1)}\).
In particular \(Z^n=e'\).
After projecting to \(G\) the unitary \(Z\) has identity degree.

Independently take matrix units \(P_{y,x}\) indexed by \(x,y\in B_0=(\mathbb Z/n\mathbb Z)^2\), with unit \(q\) of trace \(1/4\) over a torsion-free group \(J''_n\) by [C529, (6)](Yin_C_A0529_v1.md#matrix-units-and-the-degrees-of-the-lamps).
They are rational over the whole auxiliary group.
Use \(J_n=J'_n\times J''_n\), mapping through the first factor to \(E_n\) and then \(G\).
In the product corner define
\[
           R_g=\sum_{x\in B_0} Z^{-\det(\bar v,\bar\lambda x)}
                            \otimes P_{\bar v+\bar\lambda x,x},
      \qquad U_g=R_g(W_{(0,g)}\otimes q).                           \tag{7}
\]
Bars denote reduction modulo \(n\).
The affine permutations show \(R_g\) is unitary.
The two exponents on the input column \(x\) in \(R_gR_h\) sum to
\[
       -\det(\bar w,\bar\mu x)-\det(\bar v,\bar\lambda(\bar w+\bar\mu x))
       =-\overline{a(g,h)}
                    -\det(\bar v+\bar\lambda\bar w,\bar\lambda\bar\mu x).
\]
Hence \(R_gR_h=(Z^{-a(g,h)}\otimes q)R_{gh}\).
The \(R_g\) commute with the first-factor representation, so the two multipliers cancel and (7) gives an ordinary representation of \(G\).

The unit \(e'\otimes q\) has trace \(1/16\).
All \(R_g\) are rational over the kernel of the map to \(G\).
Indeed the powers of \(Z\) have this property by full grading before projection, since the removed lift of the central generator is itself in the new kernel.
For the same reason the coefficients of \(W_{(0,g)}\) after removing lifts belong to the rational division closure of the new kernel.
This uses the [actual subgroup inclusions of C373](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients).
Changing a lift over \(G\) only multiplies the coefficient by an element of that kernel.
This proves full grading on the claimed surjection, with no bound independent of \(n\) on the formulas.

### Source coverage

The search of 14 December 2026 UTC covered relative property (T) for projective representations, invariant characters of central extensions, twisted group factors and restrictions of scalar multipliers.
I checked [NPS07, arXiv v8, Definition (1.0) and Lemma 1.1, pp. 5–6](../literature/pdf/NPS07.pdf#page=5), [Theorem 1.2, pp. 6–7](../literature/pdf/NPS07.pdf#page=6) and [Section 2, p. 9](../literature/pdf/NPS07.pdf#page=9).
We use the conjugation action on Hilbert-Schmidt operators and the two-corner comparison, with the estimates above in place of the printed constants.
In using the compact operator argument one needs only spectral projections bounded away from zero to have finite rank.
In the two-corner estimate the adjoint pair is taken in the order in (6), and the coboundary uses the conjugate of the scalar at the product.
The conclusion here concerns the finite subgroup in (1), with a bound in terms of actual expression sizes.
It does not rely on an extension of the countability theorem to a nonseparable target.

## Current assessment

[Selected decision](#decision-reviewed-kernel-characters)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-14T01:57 |
| status | open |
| reason | The character comparison, rank estimates, constants, central extensions and fixed-trace construction await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finiteness, count, both types of extensions, hypotheses and lower bound on the number of letters. The [estimate for Fourier coefficients](#an-estimate-for-fourier-coefficients) includes both event versions and character forms of (4). |
| argument | [Argument](#argument) | Whole proof, projective comparison, the two shears, counting and construction (7). |
| dependency | [C533](Yin_C_A0533_v1.md#characters-and-the-homogeneous-components) | Compression to a Fourier component of a quotient. |
| dependency | [C121](Yin_C_A0121_v1.md#the-obstruction-to-an-amenable-action) | Torsion-freeness of the level-three subgroup. |
| dependency | [C538](Yin_C_A0538_v1.md#statement) | Grading at trace one fourth in the single finite site case and pullback. |
| dependency | [C529](Yin_C_A0529_v1.md#matrix-units-and-the-degrees-of-the-lamps) | A full finite matrix algebra over a torsion-free group at trace one fourth. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Actual subgroup inclusions. |
| dependency | [JZ19](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions) | Relative inverse and support conventions. |
| support | [NPS07](../literature/pdf/NPS07.pdf#page=5) | Lemma 1.1, Theorem 1.2 and Section 2 for the projective comparison and relative property example, independently proved here. |

### Decision reviewed-kernel-characters

| Field | Value |
| --- | --- |
| date | 2026-12-14T02:08 |
| status | proved |
| reason | The event commutator gives (4) even for relative inverses. A projective invariant line forces agreement on the subgroup in (1). Counting the restrictions yields (3), and the matrix units cancel the multiplier at a fixed trace in the finite quotients. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finiteness, count, both types of extensions, hypotheses and lower bound on the number of letters. The [estimate for Fourier coefficients](#an-estimate-for-fourier-coefficients) includes both event versions and character forms of (4). |
| argument | [Argument](#argument) | Whole proof, projective comparison, the two shears, counting and construction (7). |
| dependency | [C533](Yin_C_A0533_v1.md#characters-and-the-homogeneous-components) | Compression to a Fourier component of a quotient. |
| dependency | [C121](Yin_C_A0121_v1.md#the-obstruction-to-an-amenable-action) | Torsion-freeness of the level-three subgroup. |
| dependency | [C538](Yin_C_A0538_v1.md#statement) | Grading at trace one fourth in the single finite site case and pullback. |
| dependency | [C529](Yin_C_A0529_v1.md#matrix-units-and-the-degrees-of-the-lamps) | A full finite matrix algebra over a torsion-free group at trace one fourth. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Actual subgroup inclusions. |
| dependency | [JZ19](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions) | Relative inverse and support conventions. |
| support | [NPS07](../literature/pdf/NPS07.pdf#page=5) | Lemma 1.1, Theorem 1.2 and Section 2 for the projective comparison and relative property example, independently proved here. |
| review | [Independent finding R483](../audits/reviews/Yin_R_A0483_v1.md#finding) | Complete argument and examples including the conditional use of C538 and the original projective comparison. |

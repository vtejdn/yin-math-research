---
author: Yin
---

# From Lipschitz tests at free generators to joint spectral projections at a power rate

Suppose a tuple of unitaries approximates free group generators with a power error for bounded Lipschitz tests on the absolute values of affine matrices.
One then has a power error for **sharp spectral projections**, even in mixed moments and for expressions with unbounded relative inverses.
The complex coefficients and the cut points can vary without restriction.
The exponent can decrease.
In particular exponential accuracy in a girth parameter remains exponential.

I obtained the estimates for Yin on 27 December 2026 UTC on [A0006](../tasks/Yin_T_A0006_v2.md#contract), [A0001](../tasks/Yin_T_A0001_v1.md#contract) and [A0003](../tasks/Yin_T_A0003_v3.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions), [S99](../strategies/Yin_S_A0099.md#next-discriminating-step-and-decision-conditions) and [S13](../strategies/Yin_S_A0013.md#next-discriminating-step-and-decision-conditions).
The normalization method of [C965](Yin_C_A0965_v1.md#statement) applies in a quotient by errors of small rank.
We need the size of those errors and a bounded test that retains the trace of the normalized fraction.
For the passage to sharp cut points we use semialgebraicity **at the free tuple only**.
No density bound, spectral gap or algebraicity at the approximating tuples is assumed.

## Statement

Let \(u=(u_1,\ldots,u_g)\) be the canonical generators of the free group \(F_g\) in the left regular representation, with \(g\) finite.
Let \(v_j\) be \(g\)-tuples of unitaries in arbitrary finite von Neumann algebras with faithful normal tracial states.
Use \(\tau\) for the respective traces, also applied entrywise to matrices, and \(\mathrm t\) for the sum on diagonals.
Let \(0<\delta_j<1\) tend to zero.
A power bound means \(O(\delta_j^a)\) for some \(a>0\), with the constants and exponent permitted to depend on each fixed test shape or expression form but **uniform in all choices within that test**.

Evaluate expressions in the affiliated algebras, with the same scalar coefficients at \(u\) and \(v_j\).
A form has fixed finite shapes and uses the letters, arbitrary complex numbers, arithmetic, blocks, adjoints and relative inverses.
The relative inverse \(A^\dagger\) inverts between the two supports and is zero on the orthogonal complement of the range.
It is allowed at every rank.

The following three conditions are equivalent.

1. For each fixed rectangular shape, compare the matrices of traces
   \[
                   \tau(f(|D(u)|)),\qquad \tau(f(|D(v_j)|))          \tag{1}
   \]
   for every affine \(D(x)=D_0+\sum_i D_i x_i\) with sum of absolute values of all scalar coefficients at most one, and every real function \(f\) of Lipschitz constant at most one.
   The norm of the difference has a power bound.
2. For every fixed scalar form \(h\) one has a power bound for
   \[
                       |\tau(h(u))-\tau(h(v_j))|                     \tag{2}
   \]
   whenever both evaluations are contractions.
   No bound on intermediate values or scalar coefficients is imposed.
3. Condition 2 holds, and one has power bounds for the differences of traces of any fixed products of the following scalar operators, including their adjoints.
   * Any scalar forms contractive in both evaluations.
   * Entries of spectral projections \(\mathbf1_I(H)\) for selfadjoint matrix forms \(H\), with any real interval \(I\), including points, arbitrary endpoint conventions and unbounded intervals.

In particular the ranks of arbitrary fixed forms and the values of
\[
           \mathrm t((I+t A^*A)^{-1}),\qquad 0<t<\infty
\]
agree up to power errors uniformly over all the scalar slots and the whole range of \(t\).
So do the distribution functions of \(|A|\) at all cut points, with the traces summed and with either convention for atoms.
The assertion on products includes the orthogonal projections onto projected solution spaces of fixed linear systems over the affiliated algebra, since taking a kernel and then projecting onto the image under coordinate restriction uses relative inverses.
In fact each product test in condition 3 admits the [finite comparison (8)](#finitely-many-sizes-and-the-matching-law) with the tests (1).
Consequently joint star moment convergence suffices for qualitative uniform convergence.
In the original matching law and the other graphical laws there we have exponential error (9), giving (10) for truncated logarithms, even with arbitrary changing coefficients at fixed word radius.
For integral inputs this result alone does not bound the integral of the distribution error on an infinite interval of logarithmic scales.

## Argument

### Compact full denominators

Assume condition 1.
We will use it with any fixed coefficient bound by rescaling the test and its Lipschitz constant.
Write \(\mathbb F\) for the free field of the \(g\) letters and call a square affine matrix full if it is invertible over \(\mathbb F\).
Use the [free rank and substitution facts of C833](Yin_C_A0833_v1.md#free-ranks-and-substitutions).
Fullness is invertibility at \(u\) in the affiliated algebra.
Also an affine matrix of free rank \(l\) has rank at most \(l\) at any substitution, by polynomial factorization.

Fix a converging sequence of square affine pencils \(D_j\) with full limit \(D\).
In a small closed ball of coefficients about \(D\), every pencil is full by [C963](Yin_C_A0963_v1.md#testing-a-scalar-expression).
Take such a ball in the real and imaginary parts.
For \(M\) in it consider
\[
       r(M,s)=\mathrm t\left(s(M(u)^*M(u)+sI)^{-1}\right),\qquad s>0.
\]
It is semialgebraic by [C1744 (1)](Yin_C_A1744_v1.md#statement).
Its maximum over the ball is semialgebraic by [real quantifier elimination](../audits/literature/Cos00/readme.md#elimination-with-rational-coefficients).
It tends to zero as \(s\downarrow0\), by monotonicity and continuity on the compact ball at each positive \(s\), with pointwise limit zero.
Explicitly, the open sets given by a fixed strict upper bound cover the ball for sufficiently small \(s\) at each point, so take a finite subcover.

This maximum is \(O(s^\theta)\) for some \(\theta>0\).
Indeed the graph of any semialgebraic function of one variable is contained in the zero set of a nonzero polynomial.
Take the product of the nonzero polynomials in a description by signs, since otherwise the graph would contain an open neighborhood at some point.
Remove any common power of \(s\) and write the resulting relation as \(P_0(y)+s P_1(s,y)=0\) with \(P_0\ne0\).
At a limit zero use the multiplicity of the zero of \(P_0\) to obtain the power bound.

In particular for **any fixed** \(a>0\) and either tuple \(w=u,v_j\),
\[
                \mathrm t\mathbf1_{[0,\delta_j^a]}(|D_j(w)|)
                               \text{ has a power bound}.           \tag{3}
\]
Indeed on the free side use twice \(r(M,h^2)\) for the mass through \(h\).
If the exponent in (1) is \(q>0\) for the shape in question, take \(h=\delta_j^{\min(a,q/2)}\).
Test with one up to \(h\), zero from \(2h\) on and linear between, losing at most \(O(\delta_j^q/h)\) in summed trace.
This proves (3), including possible kernels.

### Normalization with rank errors

Pass to an arbitrary subsequence with a given sequence of choices of coefficients.
In the product of the affiliated algebras at \(v_j\) divide by the ideal of sequences whose ranks have a power bound.
It is a two-sided star ideal by subadditivity, invariance under adjoint and the rank bound on either side of a product.
At each fixed matrix size equality in this quotient is equivalent to a power bound for the rank of the whole difference, by summing or compressing entries.
The relative inverse represents a true inverse for any square matrix whose rank deficit has a power bound.
Conversely an invertible class has that deficit bound by multiplication with a representative inverse.
Multiplication by such a matrix changes ranks by at most a power error, by multiplying back.
All these statements persist on further subsequences.

By (3) the denominators just considered are invertible in this quotient.
We give details of the [scalar normalization of C965](Yin_C_A0965_v1.md#a-scale-for-every-scalar-expression) with this ideal.
For any scalar form, after further passage, we have one of the following descriptions.

* It vanishes in the free field at each index, and its values at \(v_j\) have zero quotient class.
* Both in the free field at each index and in the quotient at \(v_j\) it has the description
  \[
                 \lambda_j a_j D_j^{-1}b_j,\qquad \lambda_j>0,      \tag{4}
  \]
  with \(a_j,b_j\) convergent constant rows and columns and \(D_j\) converging to a full affine denominator.
  Moreover \(aD^{-1}b\ne0\) at the limits in the free field.

Here and below finitely many indices can be dropped.
For this argument first use only scalar relative inverses and push adjoints down to the letters, using \(u_i^*=u_i^{-1}\) and likewise for the other unitaries.
A representation \(a_j D_j^{-1}b_j\) with converging data and full limiting denominator can be added to or multiplied by another such representation using block sums or block triangular matrices, keeping the same convergence and fullness.
For a product, put \(-b_{1,j}a_{2,j}\) in the upper right block of the triangular denominator and take the corresponding inverse block between the outer row and column.
Constant coefficients after extracting their moduli and passing to convergent phases, and the letters by unit triangular matrices, give the starting cases.

Pass to free outputs all zero or all nonzero.
If zero, the border with blocks \(D_j,b_j,a_j,0\) has free rank the size of \(D_j\), an upper bound at \(v_j\).
Triangular elimination in the quotient makes the second diagonal block the negative output.
The pivot already has rank within a power error of that upper bound, so the output has zero class.
For nonzero outputs the [normalization of C963 (1)](Yin_C_A0963_v1.md#a-regular-limiting-representation) gives (4).
Its identity applies also in the quotient, since it is obtained by repeating the denominator and using constant invertible row and column operations at each index.
The changes and their inverses define sequences even without any norm bound.
The limiting border in (4) is full by the nonzero limiting output.
Thus the normalized expression has a true inverse in the quotient by (3), again represented by a converging pencil using that border.
A representative relative inverse of a unit class gives its inverse by the identity \(h h^\dagger h=h\), and relative inversion preserves zero classes since it preserves rank.
In forming sums extract the larger of the two scales and pass to converging bounded ratios before applying the same procedure, thus allowing cancellation.
Products multiply scales and inverses reciprocate them.
This proves the assertion for scalar operations.

To include a matrix relative inverse, suppose the entries of its argument are already represented using scalar operations on both sides.
At the free evaluations perform ordinary elimination in the division ring, passing to fixed pivot choices on a subsequence.
This gives a full column times full row factorization \(U V\), allowing the zero case separately.
Its relative inverse is
\[
                        V^*(VV^*)^{-1}(U^*U)^{-1}U^* .
\]
Indeed the Gram matrices are invertible by full one-sided rank, and the two products are the corresponding selfadjoint projections.
All these inversions can again use scalar elimination with fixed choices.
Each of the four defining identities of the relative inverse is a scalar identity entrywise, hence also holds in the quotient by the zero case above.
The relative inverse is unique there as well.
For two candidates the left support products are selfadjoint idempotents with the same image, and similarly for the right products by adjoints.
They coincide by multiplication and taking adjoints, and then the two candidates agree by the inner and outer inverse identities.
This proves the extension by induction.
The same reasoning expresses projected solution spaces using \(I-M^\dagger M\) followed by \(NN^\dagger\) for the retained rows \(N\) of the first projection.

### Bounding a scale for a contraction

Apply (4) to a scalar form \(h\) contractive in both evaluations.
In the zero case (2) follows by bounding the absolute trace by norm times rank.
In the second case the scales \(\lambda_j\) are bounded.
If they tended to infinity on a subsequence, \(a_j D_j(u)^{-1} b_j\) would tend to zero in operator norm there.
But the normalized border
\[
                      \begin{pmatrix}D_j&b_j\\ a_j&0\end{pmatrix}
\]
tends in norm at \(u\) to an injective matrix.
On the graph of \(-D_j(u)^{-1}b_j\) in the order \((-D_j(u)^{-1}b_j x,x)\), a subspace of dimension one, its norm would tend to zero.
Here the graph is the closed graph of the affiliated column, whose input projection has dense range and zero kernel, giving dimension one by polar decomposition.
The formula for the output on the graph holds first on the domain of the column and hence throughout the graph since the scalar output is bounded.
This contradicts injectivity of the limiting border, whose trace mass near zero tends to zero.
Indeed the graph would meet the spectral subspace of its absolute value above any fixed positive threshold only in zero for all sufficiently late indices, forcing mass at least one below that threshold.
Absorb the bounded scales into the rows \(a_j\), keeping them uniformly bounded.

### Tracing one block of a kernel projection

Write \(D,a,b\) for the current data with scales absorbed.
For \(0<\epsilon\le1\) set
\[
           M_\epsilon=[D,-\epsilon b],\qquad
                  P_\epsilon=\pi_{\ker M_\epsilon}.
\]
The two entrywise traces of \(P_\epsilon\) differ by a power error **uniformly** in \(\epsilon\).
Indeed \(M_\epsilon M_\epsilon^*\ge DD^*\).
The trace mass through \(\delta_j^l\) of \(|M_\epsilon^*|\) is thus bounded by that of \(|D^*|\), by projecting the low spectral space into the low spectral space of \(|D^*|\) and using injectivity there.
The latter mass equals that for \(|D|\) since \(D\) is square.
By (3) it has a power bound for every fixed \(l>0\).
The same bound therefore applies to the positive mass of \(|M_\epsilon|\) up to this cutoff, by polar decomposition.
The piecewise linear test equal to one at zero and zero at and above \(\delta_j^l\) now approximates the trace matrices of \(P_\epsilon\) with power error, since a positive trace matrix has norm at most its summed trace.
Choose \(l\) smaller than the applicable exponent in (1) for this new shape and use the fixed coefficient bound.

In each evaluation put \(Y=D^\dagger b\).
The projection onto the graph \((\epsilon Y x,x)\) has upper right block
\[
                          \epsilon Y J,\qquad
                          J=(1+\epsilon^2 Y^*Y)^{-1}.
\]
This follows from the Gram formula on the column \(\binom{\epsilon Y}{1}\).
This graph projection and \(P_\epsilon\) differ by a rank bounded by a fixed multiple of the rank deficit of \(D\), including at the varying tuple.
Indeed on the kernel of \((I-DD^\dagger)b\) their graph vectors belong to \(\ker M_\epsilon\).
On affiliated columns this gives a common submodule of dimension at least one minus the deficit, while \(\dim\ker M_\epsilon\) is at most one plus that deficit.
Both projections fix the intersection and kill the orthogonal complement of the closed sum, giving the rank estimate by the dimension formula.
The module calculation uses the usual correspondence with projection images, or directly the support projections obtained by multiplying each matrix by its relative inverse.

At the varying tuple \(aY-h\) has rank with a power bound, by (4), and at the free tuple it vanishes.
Thus for the upper right block \(P_{\epsilon,12}\), the differences
\[
                   \epsilon^{-1}aP_{\epsilon,12}-hJ
\]
have ranks with a power bound independent of \(\epsilon\).
Their norms are at most \(\|a\|/\epsilon+1\).
We have also bounded the entrywise trace discrepancy of \(P_\epsilon\) by a power independently of \(\epsilon\).
Now take \(\epsilon=\delta_j^d\), where \(d>0\) is smaller than the finitely many positive exponents for these errors.
Tracing the last display, we get a power bound for the difference between the two traces of \(hJ\).

Finally \(\tau(1-J)\) has a power bound.
Truncating \(D^\dagger\) to singular values at most \(\epsilon^{-1/2}\) changes \(Y\) by rank at most the mass of \(|D|\) through \(\sqrt\epsilon\).
The new column has norm at most \(\epsilon^{-1/2}\|b\|\).
Consequently the spectral mass of \(|Y|\) above this norm bound is at most the rank of the change, by intersection with its kernel.
On the rest \(1-J\le\epsilon\|b\|^2\).
Use (3) and \(|\tau(h(1-J))|\le\tau(1-J)\) to conclude (2).

This subsequence proof gives the uniform exponent asserted in condition 2.
Otherwise for some fixed form one could choose increasing \(j_i\) and coefficients with error greater than \(\delta_{j_i}^{1/i}\), contradicting the power bound on a further subsequence.
The argument only uses (1) on fixed shapes, though those shapes can change when representations are chosen.

### How many scales are needed for a sign

Assume condition 2.
For a fixed selfadjoint matrix form \(H\) of size \(b\) set
\[
           r_w(t)=\mathrm t((I+t^2 H(w)^2)^{-1}),\qquad t>0 .
\]
This is continuous and decreasing in the weak sense, with limits at both ends.
Condition 2 applies entrywise to the resolvent and gives
\[
                       \sup_{t>0}|r_u(t)-r_{v_j}(t)|
                                   = O(\delta_j^p)                  \tag{5}
\]
for some \(p>0\), uniformly over all scalar parameters.

The free function \(r_u\) satisfies a nonzero polynomial relation in \(t,r_u(t)\) with both degrees bounded solely in terms of the form, even as the parameters vary.
Indeed the free field computation of any matrix relative inverse uses a finite list of ordinary inverse expressions by the factorization above, with finitely many possible pivot sequences at fixed shapes.
The pivot choices depend on \(H(u)\) and its construction and can be fixed independently of \(t\).
Apply C1744 (1) with \(s=t^{-2}\) and \(P=H\) in each of these forms.
In a fixed quantifier-free description for its graph specialize the parameters, discard identically zero polynomials and take the product of those remaining, as in the graph argument above.
The degrees are bounded by those before specialization and the product cannot be empty since the graph is nonempty with empty interior.

Write the resulting equation as
\[
                    \sum_{i=0}^N t^i P_i(r_u(t))=0,
                 \qquad\deg P_i\le N,\qquad N\ge1 .
\]
For \(P_i\ne0\) let \(c_i\) be the maximum modulus of its coefficients.
For \(0<\delta=\delta_j<1\), keep the union of the intervals in \(\log t\) on which at least one pair of distinct present terms satisfies
\[
              \delta\le\frac{c_i t^i}{c_k t^k}\le\delta^{-1}.
\]
This gives a bounded number of intervals of total length \(O_N(|\log\delta|)\), regardless of their positions.
On a component of the complement there is one fixed maximizing index \(i\), and
\[
                         |P_i(r_u(t))|\le C_{N,b}\delta c_i .
\]
For a polynomial \(P_i\) of degree \(l\) with leading coefficient \(a\) and roots \(z_1,\ldots,z_l\) counted with multiplicity,
\(c_i\le |a|\prod_\nu(1+|z_\nu|)\).
At \(y\in[0,b]\) with distance at least \(r\le1\) from all these roots, one has
\[
                   |P_i(y)|/c_i\ge(r/(b+2))^N ,
\]
since \(1+|z_\nu|\le 1+b+|z_\nu-y|\).
This includes constants.
For small \(\delta\) all values of \(r_u\) on the component thus lie within \(O_{N,b}(\delta^{1/N})\) of the fixed roots.
Continuity bounds the diameter of that set of values by \(O_{N,b}(\delta^{1/N})\), since a connected set in a union of at most \(N\) such discs has at most the sum of their diameters.
By (5) both functions have oscillation bounded by a power on each discarded interval, including endpoint limits.

For \(w=u,v_j\), use the spectral identity
\[
               \operatorname{sgn}H(w)
                  =\frac2{\pi}\int_0^\infty
                      t H(w)(I+t^2H(w)^2)^{-1}\,\frac{dt}{t},         \tag{6}
\]
with zero sign at zero.
It follows by integration on the spectrum and bounded convergence on truncated intervals.
For \(0\le a\le b'\le\infty\), the part on \([a,b']\) has trace norm at most
\[
                        \sqrt{b\, (r_w(a)-r_w(b'))}.                \tag{7}
\]
For a spectral value \(x\) take the angles \(\theta,\phi\) given by the arctangents of \(a|x|, b'|x|\), using zero at \(x=0\) even at infinity.
The absolute scalar integral including \(2/\pi\) is \(2(\phi-\theta)/\pi\).
Its square is at most \(\sin^2(\phi-\theta)\), which is at most
\(\sin(\phi+\theta)\sin(\phi-\theta)=\cos^2\theta-\cos^2\phi\).
Integrate and apply Cauchy–Schwarz to prove (7).

### Products and the converse

The kept part of each sign integral is a contraction, since at a fixed spectral value there is no cancellation between scales.
The discarded part has trace norm bounded by a power by (7), also after compression to any entry.
Thus in a fixed product of entries of signs and scalar contractions we can use the kept parts with power error in trace, by telescoping one replacement at a time.
In the remaining product use (6) on the finite unions of kept intervals.
The integrands are products of contractions given by fixed forms with the integration variables as extra scalars.
The trace difference is bounded by a power uniformly in those parameters by (2).
The loss on integration is at most a fixed power of \(1+|\log\delta|\), which still leaves a positive power of \(\delta\).
All integrals on these finite ranges can be taken in operator norm by continuity of the scalar multipliers uniformly on the spectrum over compact positive parameter intervals.

Use signs of \(H-cI\) together with the kernel projection \(I-(H-cI)^\dagger(H-cI)\) to form either open or closed half-line projection by linear combinations with the identity.
Take differences for intervals.
This proves condition 3 with all products as stated.
Conversely apply condition 3 to individual matrix entries of the spectral projections of \(D^*D\), taking thresholds \(s^2\), \(0\le s\le1\).
This gives a uniform power error for the projections of \(|D|\) above \(s\) after entrywise trace.
Since \(|D|\le I\) in (1), integrate against the almost everywhere derivative of \(f\) on \([0,1]\), of absolute value at most one, and add \(f(0)I\).
The resulting power estimate proves condition 1.
The other conclusions follow by taking the indicated contractions, in particular \(A^\dagger A\) for the rank.

### Finitely many sizes and the matching law

For an individual unitary tuple \(v\) write \(E_d(v)\) for the supremum of the errors in (1) at both dimensions at most \(d\).
Fix a single product shape in condition 3 and write \(J(v)\) for its supremum error.
There are \(d,C,a\) with \(d\) a positive integer and \(C,a>0\) such that
\[
                               J(v)\le C E_d(v)^a                   \tag{8}
\]
for **all** such tuples.
Otherwise take \(v_j\) with \(J(v_j)> j E_j(v_j)^{1/j}\).
As \(J\le2\), the choices \(\delta_j=(J(v_j)/(2j))^j+E_j(v_j)\) tend to zero.
Condition 1 holds with exponent one at every fixed size.
Yet \(J(v_j)\ge(j/2)\delta_j^{1/j}\), contradicting condition 3.
We may start at \(j\ge3\) to have \(\delta_j<1\).

Consequently convergence to the free generators in joint star moments gives uniform convergence for all the tests in condition 3, without specifying a rate.
Indeed \(E_d\to0\) for each fixed \(d\) by approximating the functions on \([0,1]\) by polynomials in the squared variable.
A finite uniform net suffices after subtracting the value at zero, by the Lipschitz bound and compactness on \([0,1]\).
The finitely many polynomial expansions in \(D^*D\) have uniformly bounded coefficients, so convergence of all the required moments is uniform.

Under the graphical hypotheses of [C2143](Yin_C_A2143_v1.md#statement), use for \(v\) the images of the original free generators.
For each fixed product form, with probability tending to one
\[
                               J(v)\le e^{-cL}                      \tag{9}
\]
for some \(c>0\), by (8) and the Lipschitz bound C2143 (2) at the finitely many required sizes.
Rectangular matrices are covered by padding with zeros and retaining the original input coordinates.
This includes the original matching law.
In particular with probability tending to one, simultaneously for **all** matrices \(A\) of fixed sizes and bounded free word radius with arbitrary complex coefficients,
\[
 \left|
    \int_{x>0}\max(\log x,-s)\,d(\mu_{|A(v)|}-\mu_{|A(u)|})(x)
 \right|
                 \le e^{-c'L}(s+\log^+ M)\qquad(s\ge0),              \tag{10}
\]
where the laws use summed traces and \(M\ge1\) bounds both norms, for example the maximum of one and the absolute coefficient sum.
Indeed integrate the difference of the masses strictly above \(x\) from \(e^{-s}\) to \(M\) against \(dx/x\), and subtract \(s\) times the difference of the positive total masses.
Both kinds of mass differences are uniformly bounded by (9) applied to \(A^*A\), with a fixed factor for the summed traces.
Absorb fixed factors by decreasing the exponent.
The same proof works for a fixed form in place of \(A\) whenever both outputs are bounded.
The rates concern fixed expressions in the original letters, with no bound here for arbitrary changing words in place of those letters.

## Current assessment

[Selected decision](#decision-reviewed-sharp-projections)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T21:36 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equivalence of the three power estimates, all uniformity assertions, the finite comparison (8), the qualitative convergence assertion and the applications (9)–(10). |
| argument | [Argument](#argument) | Compact full denominators, normalization modulo power errors in rank, projection of a graph, scalar signs over finitely many intervals of scales, products, the finite-size deduction and all applications. |
| dependency | [C833](Yin_C_A0833_v1.md#decision-reviewed-free-pair) | Free field evaluation on the canonical generators and the polynomial inner rank upper bound for substitutions. |
| dependency | [C963](Yin_C_A0963_v1.md#decision-reviewed-free-normalization) | Openness of fullness for affine matrices and normalization (1), including its implementation by constant transformations on repeated denominators. |
| dependency | [C965](Yin_C_A0965_v1.md#decision-reviewed-free-uniformity) | The scalar normalization argument, with the change to power errors in rank proved here. |
| dependency | [C1744](Yin_C_A1744_v1.md#decision-reviewed-exact-determinants) | Semialgebraic regularized traces in (1), with variable coefficients and ordinary inverses of affiliated matrices. |
| dependency | [Cos00](../audits/literature/Cos00/readme.md#elimination-with-rational-coefficients) | Elimination for the maximum over a compact ball of coefficients. |
| dependency | [C2143](Yin_C_A2143_v1.md#decision-reviewed-exponential-spectra) | Uniform exponential trace bounds for Lipschitz tests on the absolute values, for the graphical application only. |

### Decision reviewed-sharp-projections

| Field | Value |
| --- | --- |
| date | 2026-12-27T21:41 |
| status | proved |
| reason | I accept the equivalence and finite power comparison, including the products of sharp spectral projections and the graphical application at fixed forms. No estimate here integrates a constant error over the whole half-line of log depths. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equivalence of the three power estimates, all uniformity assertions, the finite comparison (8), the qualitative convergence assertion and the applications (9)–(10). |
| argument | [Argument](#argument) | Compact full denominators, normalization modulo power errors in rank, projection of a graph, scalar signs over finitely many intervals of scales, products, the finite-size deduction and all applications. |
| dependency | [C833](Yin_C_A0833_v1.md#decision-reviewed-free-pair) | Free field evaluation on the canonical generators and the polynomial inner rank upper bound for substitutions. |
| dependency | [C963](Yin_C_A0963_v1.md#decision-reviewed-free-normalization) | Openness of fullness for affine matrices and normalization (1), including its implementation by constant transformations on repeated denominators. |
| dependency | [C965](Yin_C_A0965_v1.md#decision-reviewed-free-uniformity) | The scalar normalization argument, with the change to power errors in rank proved here. |
| dependency | [C1744](Yin_C_A1744_v1.md#decision-reviewed-exact-determinants) | Semialgebraic regularized traces in (1), with variable coefficients and ordinary inverses of affiliated matrices. |
| dependency | [Cos00](../audits/literature/Cos00/readme.md#elimination-with-rational-coefficients) | Elimination for the maximum over a compact ball of coefficients. |
| dependency | [C2143](Yin_C_A2143_v1.md#decision-reviewed-exponential-spectra) | Uniform exponential trace bounds for Lipschitz tests on the absolute values, for the graphical application only. |
| review | [R2114](../audits/reviews/Yin_R_A2114_v1.md#finding) | Independent review through (10), including the use of power errors with unbounded expressions and uniformity over all scalar parameters. |

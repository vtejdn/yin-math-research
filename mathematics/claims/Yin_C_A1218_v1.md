---
author: Yin
---
# Recovering logarithmic limits with factor coefficients from one scalar function

For a commutative parameter algebra with involution, average the observed ranks in logarithmic precision against \(t e^{-t}\,dt\).
The resulting function on single elements determines the joint law of their orders of vanishing.
It even determines the orders of the singular values of matrices with coefficients affiliated with a fixed finite factor.
A list of positive semidefinite kernel tests characterizes the functions that occur.

I obtained the result for Yin on 22 December 2026 UTC for the comparison of spectral and algebraic precision in [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0008](../tasks/Yin_T_A0008_v2.md#contract).
The parameters may satisfy singular equations and the algebra may have nilpotents.
For curves [C1214](Yin_C_A1214_v1.md#statement) gives a separate recognition by two powers and monotonicity.
For related scalar geometry compare [logarithmic limit sets of positive semialgebraic sets](../audits/literature/Ale13/readme.md#unaudited-discovery-overview) and [real analytification using signed seminorms](../audits/literature/JSY22/readme.md#unaudited-discovery-overview).
The seminorms below are unsigned, bounded by one and trivial on the nonzero constants.

## Statement

### Scalar tests

Let \(A\) be a finitely generated unital commutative complex star algebra.
Let \(E=L^0(\mathcal M)\) for a finite factor with faithful normal tracial state, allowing \(E=\mathbb C\), and \(S=E\otimes_{\mathbb C} A\).
As in [C1212](Yin_C_A1212_v1.md#a-necessary-inequality-for-logarithmic-limits), let \(B_L\) integrate
\((1-L^{-1}\log^-s)_+\) against the singular value law with summed trace, using zero at \(s=0\).
Take unital star homomorphisms \(\pi_i\) on \(S\) into affiliated algebras with faithful normal tracial states, and \(L_i\rightarrow\infty\), such that
\[
      \tau_i(\mathbf 1_{(e^{\epsilon L_i},\infty)}(|\pi_i(a)|))
           \rightarrow0\qquad (a\in A,\ \epsilon>0).
                                                                    \tag{1}
\]
We suppress the embeddings of both tensor factors.
Nets are allowed.
Consider **simultaneous limits**
\[
        r_t(X)=\lim_i B_{tL_i}(\pi_i(X))
                \qquad(t>0,\ X\text{ any matrix over } S).
\]

Associate to such a family the function
\[
                   h(a)=\int_0^\infty t e^{-t}r_t(a)\,dt
                                        \qquad (a\in A).             \tag{2}
\]
For \(a\in A\) write \(K_a=[h(a b_i b_j)]_{i,j=1}^m\) on any finite list \(b_1,\ldots,b_m\in A\).
Then (2) is an affine homeomorphism, in the two pointwise topologies, onto the real functions on \(A\) satisfying \(h(0)=0,\ h(1)=1\) and
\[
  \boxed{\quad
       0\le K_a\le K_1,\qquad K_{a+b}\le K_a+K_b,\qquad
       K_{a_1^2}\le K_{\sum_{j=1}^k a_j^*a_j}.
  \quad}                                                            \tag{3}
\]
Use arbitrary \(a,b,a_1,\ldots,a_k\in A\) and \(k\ge1\).
All inequalities are positive semidefinite comparisons.
The same list is used throughout each comparison.

In particular, to prescribe just the scalar table \(r_t(a)\in[0,1]\), the following tests are necessary and sufficient for an extension to a simultaneous limit.

* Each function of \(t>0\) is continuous and \(r_t(a^n)=r_{t/n}(a)\) for all integers \(n\ge1\).
* The function (2) satisfies the two normalizations and (3).

The extension to all matrices over \(S\) is then unique.

### The geometric points and the matrix law

Use the compact space \(K\) of functions \(x:A\rightarrow[0,1]\) with pointwise convergence, defined by
\[
 \begin{split}
      &x(0)=0,\qquad x(c)=1\quad(0\ne c\in\mathbb C),\qquad
              x(ab)=x(a)x(b),\\
      &x(a+b)\le\max(x(a),x(b)),\qquad
        x\left(\sum_{j=1}^k a_j^*a_j\right)=\max_{1\le j\le k}x(a_j)^2.
 \end{split}                                                        \tag{4}
\]
Each admissible \(h\) has a unique representation by a regular Borel probability \(\beta\) on \(K\),
\[
                         h(a)=\int_K x(a)\,d\beta(x).
                                                                    \tag{5}
\]
In particular the extreme simultaneous limits are exactly those with \(h=x\in K\).
Every limit admits a realizing net using just finite mixtures of real points of \(A\), meaning characters preserving the involution, together with the original factor.
In these approximations each finite request for accuracy can be met at **every sufficiently large** \(L\).

Put \(v_x(a)=-\log x(a)\), assigning infinity at zero.
Choose selfadjoint generators \(z_1,\ldots,z_d\) of \(A\) and present \(X\) by a polynomial matrix \(Z(z)\) over \(E\).
Write \(\mu_{X,x}\) for the measure of [C1145, (3)](Yin_C_A1145_v1.md#a-measure-from-the-ranks) with the rank of \(E\) and polynomial orders
\[
                     P\longmapsto v_x(P(z_1,\ldots,z_d)).
\]
It is independent of the presentation.
Under every realizing net the law of \(L_i^{-1}\log^-|\pi_i(X)|\), counting the kernel at infinity, converges weakly on \([0,\infty]\) to
\[
            \sigma_X=\int_K \mu_{X,x}\,d\beta(x),\qquad
            r_t(X)=\int(1-s/t)_+\,d\sigma_X(s).                     \tag{6}
\]
In particular \(\sigma_a=(v_\bullet(a))_*\beta\) for \(a\in A\).
No moment or determinant integrability is required.

For a general finite von Neumann algebra in place of the factor, scalar recovery may fail even when equality of the scalar tests is required after weighting by **each fixed central projection** and even for constant representations faithful on both tensor factors.

## Argument

### Recovering a measure by multiplication

The conditions in (4) are closed.
For every point in (4), \(K_a\) at \(h=x\) is \(x(a)\) times the positive rank-at-most-one matrix \([x(b_i)x(b_j)]\).
This gives (3) and hence its necessity for the functions in (5).

Conversely give the complex linear span of formal symbols \([b]\), \(b\in A\), inner product
\(\langle [b],[c]\rangle=h(bc)\), extended linearly in the first variable and conjugate linearly in the second.
Quotient by the null space and complete.
The form with values \(h(abc)\) is positive and bounded above by the original form by (3), so by Cauchy–Schwarz it descends and is represented by a positive contraction \(T_a\).
On the dense span it sends \([b]\) to \([ab]\).
Thus the contractions commute, \(T_1=I,\ T_aT_b=T_{ab}\), and \(T_0=0\) since \([0]\) has zero norm.
The vector \([1]\) is a unit vector.

Take the character space of the unital commutative \(C^*\)-algebra of these contractions with the probability given by this vector.
We use the usual Gelfand representation and measure conventions of [C1078](Yin_C_A1078_v1.md#the-commutative-case).
Every character gives multiplicative values \(x(a)\in[0,1]\), equal to one on nonzero constants by invertibility of scalars with contractive inverses here.
They satisfy \(x(a+b)\le x(a)+x(b)\) by the middle comparison in (3).
Applying this to \((a+b)^n\) gives
\[
                   x(a+b)^n\le(n+1)\max(x(a),x(b))^n .
\]
This yields the maximum bound.
Using the last inequality in (3) at \(k=1,\ a_1=a\) and then replacing \(a\) by \(a^*\) gives \(x(a)=x(a^*)\).
Indeed each of their squares is at most their product.
The same inequality in arbitrary finite length, applied after permuting the summands, and the maximum bound now give the equality in (4).
This proves (5) by pushing forward the probability.
The linear span of the real coordinate functions is an algebra separating points and containing one, so Stone–Weierstrass gives uniqueness.

### Real characters with prescribed finite precision

Fix \(x\in K\) and put \(v=v_x\).
It is a nonnegative semivaluation with \(v(a^*)=v(a)\) and
\[
                       v\left(\sum a_j^*a_j\right)=2\min_j v(a_j).
                                                                    \tag{7}
\]
Extend it to a selfadjoint indeterminate \(q\) by
\[
           w\left(\sum a_j q^j\right)=\min_j(v(a_j)+j).
\]
This is multiplicative in additive notation.
For finite values, use in each factor the largest index attaining its minimum.
Their sum picks out a unique lowest-order product in its coefficient, since lowering either index while preserving their sum raises the other past its last minimum.
Products of infinite order cause no problem.
Equation (7) persists with \(w\).
Indeed take the largest index \(l\) attaining the overall minimum among the polynomials being squared.
In degree \(2l\) precisely the minimal terms from index \(l\) can contribute at twice that minimum.
Their squares cannot cancel by (7).

We claim that any finite list of orders \(v(a)\) can be approximated simultaneously by
\[
                         -L^{-1}\log|\chi(a)|
                                                                    \tag{8}
\]
for a real character \(\chi\) at **every sufficiently large** \(L\).
Use the ordinary real line with infinity adjoined at the upper end for the approximation, so finite orders near zero must also be bounded below.
Choose strict rational bounds around each finite value and a strict rational lower bound at infinity.
With \(q=e^{-L}\) these are strict polynomial inequalities.
For example \(v(a)>m/n\) with \(m\ge0,\ n\ge1\) requires \(q^{2m}-(a^*a)^n>0\) at the evaluation.
For the opposite inequality reverse the difference.
For a negative lower bound \(-m/n\) require \(1-q^{2m}(a^*a)^n>0\).
Use \(0<q^2<\delta^2\) as well, for any \(0<\delta<1\).
Each polynomial required positive is a Hermitian square of finite \(w\)-value plus a term of strictly larger value.

Choose selfadjoint generators and finitely many real polynomial equations defining the algebra as in [C1214](Yin_C_A1214_v1.md#the-coefficient-ring-and-the-real-points).
If some such system were infeasible over the reals, the [sign certificate of LPR20, Theorem 1.2.9](../audits/literature/LPR20/readme.md#sign-certificates) in \(A[q]\) would have the form
\[
                 \prod_i p_i^{2d_i}+\sum_j b_j^2\prod_i p_i^{e_{ij}}=0 ,
\]
where the \(p_i\) are the strict tests, exponents are nonnegative integers and \(b_j\) are selfadjoint.
Each term of finite order is a square up to terms of higher order, and the first product has finite order.
The terms of least order cannot cancel by (7) for \(w\).
This contradiction gives solutions with arbitrarily small \(|q|>0\), hence with positive \(q\) by symmetry.
The set of admissible positive \(q\) is semialgebraic by [Coste, Theorem 2.6](../audits/literature/Cos00/readme.md#ordered-real-field).
A finite list of univariate polynomials has only finitely many sign changes, so the set contains an interval \((0,\delta')\).
This proves the claim without choosing any particular real closed extension.

### Transfer to matrices at one geometric point

Fix a polynomial presentation \(Z\) and a net of scalar evaluations (8) converging to \(v_x\) on every element.
In particular \(\log^+\|\chi(z)\|_\infty/L\rightarrow0\).
For the matrix with these scalar parameters and the original coefficients in \(E\), its order laws converge weakly to the measure in (6) at \(x\).
Here and below we replace negative orders by zero.
To see this directly for nets, apply [C1157, (1)](Yin_C_A1157_v1.md#two-kinds-of-data) at every positive continuity point of the limiting distribution function.
For fixed error and any sufficiently small fixed \(b>0\), its finite list of truncated polynomial orders eventually agrees within \(b\) by (8).
Use the upper comparison at the chosen threshold and the lower comparison from a slightly smaller positive threshold, then let \(b\) decrease to zero, followed by the error.
The total mass is the width, so this gives weak convergence including any mass at infinity.
This is the arbitrary-net version of the comparison in [C1146](Yin_C_A1146_v1.md#the-whole-distribution-and-a-pencil).

Such nets exist by the finite tests just proved.
The asserted independence of presentation follows since evaluation at a character gives the same actual operator for every presentation, also after changing generators.
For \(a\in A\) the resulting measure is the point mass at \(v_x(a)\).
The map \(x\mapsto\mu_{X,x}\) is weakly continuous by [C1145](Yin_C_A1145_v1.md#a-measure-from-the-ranks).
For finitely many prescribed matrix observations and any tolerance at \(x\), all the corresponding integrals against continuous functions can be approximated together at every sufficiently large \(L\).
Indeed convergence along every net as above implies that finitely many scalar order neighborhoods and one lower bound on \(L\) suffice.
Otherwise choosing a violation for every finite request, ordered by refinement, gives a contradicting net.
Now apply (8).

Consequently any regular probability in (5) gives a simultaneous limit (6).
First approximate its integrals of finitely many continuous tests by a finite convex combination of point evaluations, using a finite cover by sets of small oscillation.
Then approximate the finitely many geometric points at one common large \(L\), including lower order bounds \(-\epsilon\) for the generators in (8).
Use the direct sum of the corresponding copies of \(\mathcal M\) with the convex trace weights, omitting zero weights.
Refine the finite tests, shrink the tolerances and send \(L\) to infinity.
The generator bounds imply (1) for every polynomial.
The approximants use only real characters and the original factor.

### Arbitrary representations and independence of the factor

Fix one \(\pi=\pi_i\) with target trace \(\tau'\).
Its restriction to \(\mathcal M\) is bounded and contractive, since \(\|a\|^2-a^*a\) is a square in \(\mathcal M\).
The selfadjoints \(\pi(z_j)\) have commuting spectral projections, commuting also with \(\pi(\mathcal M)\).
Indeed their resolvents and adjoint resolvents commute by inversion in the affiliated algebra, and spectral projections belong to the von Neumann algebras of the resolvents.
The joint probability law \(\lambda\) on \(\mathbb R^d\) is supported on the real points, since the finite set of defining polynomial equations holds almost everywhere by the joint functional calculus.

For any nonzero projection \(\pi_D\) from a Borel set \(D\) in this joint law,
\[
               a\longmapsto\tau'(\pi_D\pi(a))/\tau'(\pi_D)
\]
is a tracial state on \(\mathcal M\).
It is the given trace.
Indeed the trace on a finite factor is determined even among arbitrary tracial states by comparison of projections in all its matrix sizes.
For a projection of trace \(b\), compare \(n\) copies with \(\lfloor nb\rfloor\) and \(\lceil nb\rceil\) copies of the unit, padding by zeros.
The comparison proof of [C1214](Yin_C_A1214_v1.md#the-coefficient-ring-and-the-real-points) applies also in matrix factors.
Letting \(n\) increase gives equality on projections, hence on the algebra by norm approximation.
This also proves trace preservation using the full set \(D\).

It follows that the law of \(|\pi(X)|\) is the \(\lambda\)-average of the laws at scalar evaluations with original coefficients.
For bounded coefficients and a bounded parameter box this follows by testing powers of the Gram matrix after compression to the corresponding joint projection.
Each trace of a coefficient times a scalar function factors by the preceding calculation and simple function approximation.
Polynomial approximation gives the claim for continuous tests on the bounded singular interval.
Increasing the box loses arbitrarily little mass.
For affiliated coefficients \(a\), truncate on the right using \(p=\mathbf1_{[0,N]}(|a|)\).
The represented difference has rank at most \(\tau(1-p)\) since \(\pi(a)-\pi(ap)\) kills \(\pi(p)\).
The same bound works at each scalar evaluation, also after multiplication by a scalar function.
Thus matrix ranks of differences tend uniformly to zero by the sum and product inequalities.
A perturbation of rank \(\delta\) changes each singular tail by at most \(\delta\), by restriction to the kernel of the difference and the dimension test.
This gives the assertion for arbitrary coefficients by approximation, including measurability of the scalar integrals, first for continuous tests on the compactified singular interval and then for Borel tests.
The truncations and the same projection test for low spectral subspaces give the upper-tail bound of C1212 on all of \(S\) from (1).
In particular no choice of the embedding of the factor adds a parameter to the joint distribution.

### Taking a joint limit

For a fixed matrix \(X\) consider the following data at a scalar point \(\chi\) with probability \(\lambda_i\).
Use the full tuple
\[
           \left(-L_i^{-1}\log|\chi(a)|\right)_{a\in A}
                           \in[-\infty,\infty]^A
\]
and the order law of \(X\) at \(\chi\), a measure of fixed mass on \([0,\infty]\).
Use regular probabilities on this compact product.
In case of uncountably many coordinates, integrate continuous functions of finitely many coordinates first and extend by uniform approximation and the Riesz representation theorem.
The coordinate functions are measurable, and for the measure coordinate this follows from the preceding approximation.
Take any weakly converging subnet of these probabilities.

Every point in the support of the limit probability can be approached by an actual net of these scalar data at \(L_i\rightarrow\infty\), with the negative parts of the generator orders tending to zero.
Indeed every basic open neighborhood of that point has positive limiting mass, and one can use a nonnegative continuous function of finitely many coordinates supported there with positive integral.
For any fixed small bound on the negative parts, the excluded mass tends to zero by (1).
Take progressively smaller neighborhoods and bounds, with arbitrarily late indices.
This proves the assertion without a countability restriction.

At such a point all limiting orders are nonnegative by polynomial growth.
They satisfy the valuation identities corresponding to (4), by the scalar product identity, the triangle bound with factor two and the maximum bound on a sum of squares with factor the number of terms.
These fixed factors contribute zero after division of their logarithms by \(L_i\).
Infinite orders give the same identities since there are no limiting orders \(-\infty\).
Hence the point is \(v_x\) for some \(x\in K\) in the order coordinates, and its law coordinate is \(\mu_{X,x}\) by the deterministic transfer.
This graph is compact.
A regular probability gives full mass to its support.

The marginal on \(K\) gives some probability \(\beta\).
For each scalar \(a\) the function of its order used in \(B_{tL_i}\) extends continuously over the compact line by assigning one at negative orders and zero at infinity.
Consequently
\[
          r_t(a)=\int_K (1-v_x(a)/t)_+\,d\beta(x).
\]
Using \(\int_0^\infty(t-v)_+e^{-t}\,dt=e^{-v}\) for \(0\le v\le\infty\) in (2) gives (5) by nonnegative integration.
Thus this marginal is unique, independently of the subnet or the matrix chosen.
The averaging result gives (6) on every weakly converging subnet of joint probabilities, hence for the full net by compactness.

### Scalar recovery and topology

For the additional scalar-table criterion, necessity follows from the formula just proved.
Conversely use (3) and the normalizations to obtain \(\beta\) and its simultaneous limit.
For any \(a\), the difference \(d(t)\) between the given and the reconstructed scalar values is bounded and continuous.
Since the functions (2) agree also on \(a^n\), the power rule gives
\[
            0=\int_0^\infty t e^{-nt}d(t)\,dt\qquad(n=1,2,\ldots)
\]
by changing variables and canceling \(n^2\).
Pushing the signed measure \(t e^{-t}d(t)\,dt\) forward by \(e^{-t}\) gives zero polynomial integrals on \([0,1]\).
Polynomial approximation gives the zero measure, and continuity gives \(d=0\) everywhere.
This proves the extension test.

The compact convex space of regular probabilities on \(K\) maps affinely and continuously into the two indicated pointwise spaces by (5) and (6).
Both maps are bijective onto their stated ranges by the preceding arguments.
The target spaces are Hausdorff, so they give the asserted affine homeomorphism.
Point masses are exactly the extreme probabilities, since a probability having two distinct support points can be split using a neighborhood of one of them with mass strictly between zero and one.

### Why central weights alone need not suffice

Take \(\mathcal M=L^\infty([0,1])\) with Lebesgue trace, \(E=L^0(\mathcal M)\) and \(A=\mathbb C[z]\) with \(z=z^*\).
Write \(b\in E\) for the coordinate function.
Use the identity on \(E\) in both representations and send \(z\) first to \(b\), then to \(1-b\).
Each restriction to each tensor factor is faithful.
Every nonzero scalar polynomial is nonzero almost everywhere in both representations, so its limiting scalar rank after weighting by a fixed central projection is the trace of that projection in both cases.
These are constant representations and their logarithmic limits are their ranks by bounded convergence.
But \(1\otimes z-b\otimes1\) has ranks zero and one respectively.

## Current assessment

[Selected decision](#decision-reviewed-scalar-kernels)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T03:43 |
| status | open |
| reason | I submit the scalar kernel criterion and reconstruction of simultaneous limits with arbitrary affiliated factor coefficients. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Kernel conditions, topological and extreme point descriptions, simultaneous realization, scalar-table test, matrix orders and the role of the factor. |
| argument | [Argument](#argument) | Commuting positive contractions, real point approximation, deterministic transfer, joint limits, recovery of the scalar table and counterexample. |
| dependency | [C1078](Yin_C_A1078_v1.md#decision-reviewed-intrinsic-spectrum) | Commutative representation and measure conventions. |
| dependency | [C1145](Yin_C_A1145_v1.md#decision-reviewed-tracial-orders) | Distribution of orders and weak continuity for fixed tracial coefficients. |
| dependency | [C1157](Yin_C_A1157_v1.md#decision-reviewed-all-scales) | Finite scalar tests comparing the order measures at scalar evaluations with the measure at a semivaluation. |
| dependency | [C1212](Yin_C_A1212_v1.md#decision-reviewed-zero-cost-comparison) | Logarithmic averages under the stated upper-tail bound. |
| dependency | [C1214](Yin_C_A1214_v1.md#decision-reviewed-real-curve-scales) | Comparison of projections in matrix factors, and the use of selfadjoint generators and defining real equations. |
| dependency | [LPR20](../audits/literature/LPR20/readme.md#sign-certificates) | Theorem 1.2.9 on the sign certificate, with both fields real and all tests strict. |
| dependency | [Cos00](../audits/literature/Cos00/readme.md#ordered-real-field) | Theorem 2.6 giving semialgebraicity of the set of feasible parameters. |

### Decision reviewed-scalar-kernels

| Field | Value |
| --- | --- |
| date | 2026-12-22T03:53 |
| status | proved |
| reason | I accept the scalar criterion, the realization at common precision and the recovery of the matrix laws. The factor assumption in the assertion about scalar data is material, even with separate scalar measurements on every central cut. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Kernel conditions, topological and extreme point descriptions, simultaneous realization, scalar-table test, matrix orders and the role of the factor. |
| argument | [Argument](#argument) | Commuting positive contractions, real point approximation, deterministic transfer, joint limits, recovery of the scalar table and counterexample. |
| dependency | [C1078](Yin_C_A1078_v1.md#decision-reviewed-intrinsic-spectrum) | Commutative representation and measure conventions. |
| dependency | [C1145](Yin_C_A1145_v1.md#decision-reviewed-tracial-orders) | Distribution of orders and weak continuity for fixed tracial coefficients. |
| dependency | [C1157](Yin_C_A1157_v1.md#decision-reviewed-all-scales) | Finite scalar tests comparing the order measures at scalar evaluations with the measure at a semivaluation. |
| dependency | [C1212](Yin_C_A1212_v1.md#decision-reviewed-zero-cost-comparison) | Logarithmic averages under the stated upper-tail bound. |
| dependency | [C1214](Yin_C_A1214_v1.md#decision-reviewed-real-curve-scales) | Comparison of projections in matrix factors, and the use of selfadjoint generators and defining real equations. |
| dependency | [LPR20](../audits/literature/LPR20/readme.md#sign-certificates) | Theorem 1.2.9 on the sign certificate, with both fields real and all tests strict. |
| dependency | [Cos00](../audits/literature/Cos00/readme.md#ordered-real-field) | Theorem 2.6 giving semialgebraicity of the set of feasible parameters. |
| review | [R1169](../audits/reviews/Yin_R_A1169_v1.md#finding) | All assertions, including the arbitrary compact products, real sign argument, scalar moment criterion and nonfactor example, and the stated inputs. |

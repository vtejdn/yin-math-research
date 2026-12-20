---
author: Yin
---

# Classical and free random sums in the topology of convergence in measure

A common large compression of a family of operators can be recognized by a scalar singular law.
Independent random signs, independent complex Gaussians and free circular variables give equivalent tests.
Their regularized logarithms need not agree.
For the Gaussian and free cases the same variance derivatives select projections at any prescribed finite collection of scales.

## Statement

### A test on an arbitrary family

Let \((\mathcal M,\tau)\) be a von Neumann algebra with a faithful normal tracial state.
For a nonempty family \(\mathcal F\subset L^0(\mathcal M)\) test the sums
\[
             D_\lambda=\sum_{i=1}^d\sqrt{\lambda_i}\,a_i\otimes c_i,
                   \qquad a_i\in\mathcal F,\qquad
                   \lambda_i\ge0,\quad\sum_i\lambda_i=1.             \tag{1}
\]
Use any finite list, with repetitions allowed.
The second factor has a faithful normal tracial state \(\sigma\), and \(\phi=\tau\otimes\sigma\).
Use the following condition, with the supremum taken over all the sums of the specified kind.
\[
      \lim_{t\downarrow0}\sup_{D_\lambda}\delta_t(D_\lambda)=0,
                 \qquad
      \delta_t(D)=\phi\!\left(I-(I+t D^* D)^{-1}\right).            \tag{2}
\]
The following conditions are equivalent.

1. For a positive contraction \(w\in\mathcal M\) with zero kernel, \(\sup_{a\in\mathcal F}\|w a w\|_2<\infty\).
2. Condition (2) holds for a standard free circular family.
3. It holds for a standard free semicircular family.
4. It holds for independent standard complex Gaussians in a classical probability space.
5. It holds for independent uniform signs.
6. It holds uniformly over **all** orthonormal systems in tracial \(L^2(\mathcal N,\sigma)\), allowing the second algebra to vary.

In 2, 3 or 4 it suffices to test \(\lambda_i=1/d\) for each \(d\).
The centered systems in 2 through 5 have variance one.
In 6 the second moments are one and no centering is required.
When \(\mathcal F\) is a subgroup of the affiliated units, these conditions are also equivalent to simultaneous unitarizability by an affiliated unit.
When it is the image of the norm unit ball under a unital complex algebra homomorphism on a dense unital star subalgebra of a unital \(C^*\)-algebra, they are equivalent to extension after affiliated similarity to a star representation in \(\mathcal M\).

### Projection estimates for several scales

For a fixed bounded list \(a_i\in\mathcal M\), use either free family or the classical complex Gaussians.
Fix finitely many \(t_j>0\) and \(\beta_j>0\).
Choose a maximizer \(\lambda\) on the probability simplex of
\[
                   \sum_j\beta_j\phi\log(I+t_jD_\lambda^*D_\lambda).
                                                                    \tag{3}
\]
Such a maximizer exists.
There are projections \(p_j\), common to the list, in \(\mathcal M\) in the free case and in \(\mathcal M\bar\otimes L^\infty(\Omega)\) in the Gaussian case, satisfying
\[
 \begin{split}
       \operatorname{tr}(I-p_j)&\le4\delta_{t_j}(D_\lambda),\\
       \sum_j\beta_j t_j\|p_j a_i p_j\|_2^2
                         &\le4\sum_j\beta_j\delta_{t_j}(D_\lambda)
                                                 \quad(1\le i\le d). \tag{4}
 \end{split}
\]
Here \(\operatorname{tr}\) is the state of the algebra containing the projections and the \(a_i\) there are the constant images.
The second inequality is a bound on the **sum**, using the same weights \(\lambda\) at all scales.

## Argument

### Bounded tests and arbitrary orthonormal systems

The scalar condition (2) is equivalent to uniform boundedness in measure of all the sums, using their respective traces.
Indeed at \(t=s^{-2}\) it bounds the singular tail above \(s\) by twice the defect, and conversely
\(\delta_t(D)\le t s^2+N_D(s)\) with \(N_D(s)=\phi(1_{(s,\infty)}(|D|))\).
Norm and rank splitting as in [C875](Yin_C_A0875_v1.md#truncation-and-weights) applies for each trace.

Under 1, \((w\otimes I)D_\lambda(w\otimes I)\) has squared Hilbert norm \(\sum_i\lambda_i\|w a_i w\|_2^2\) by tensor orthogonality.
The computation holds for unbounded \(L^2\) factors by truncation, since the elementary tensor norm is the product of the Hilbert norms, and the products converge in measure.
The resulting uniform second moment gives uniform tails.
Multiplying on both sides by \(w^{-1}\otimes I\) preserves uniform boundedness in measure by [the product estimate of C868](Yin_C_A0868_v1.md#common-cutoffs-and-weights), since these multipliers have the same singular law in every extension.
This proves 6, which implies each of 2 through 5.

Under 5 the test holds also for independent real standard Gaussians.
Write each as the product of a sign and an independent modulus \(r_i\).
Conditioned on the moduli, the sum is a sign sum with normalized weights times \(R=(\sum_i\lambda_i r_i^2)^{1/2}\) when \(R>0\), and zero otherwise.
For any \(K>0\) its integrated tail at \(s\) is at most \(1/K^2\) plus the supremum of the sign tails at \(s/K\), since \(\mathbb E R^2=1\).
A standard complex Gaussian is the sum of two independent such real variables with multipliers \(1/\sqrt2,i/\sqrt2\).
Use the tail inequality for addition to obtain 4.

Here and below one may use the same probability space of a sequence of independent Gaussians for all finite lists.
The product trace on bounded simple random operators is integration of the individual traces.
For finite sums of fixed affiliated operators times scalar random variables this rule for singular laws follows first by bounding all entries and coefficients, then by simple approximation and truncation.
Indeed convergence of the scalar coefficients almost surely gives convergence in measure of each fiber sum and convergence in the product measure topology by continuity of finite sums and products.
For bounded continuous tests of the modulus apply [spectral convergence in measure](../audits/literature/BHL21/Yin_U001.md#separability-in-the-applications) in both algebras and scalar dominated convergence on the fibers.
The law identity extends to Borel tests by uniqueness of measures, including positive tests by monotone approximation.

### Variance derivatives

For the bounded list at a single scale \(t\), abbreviate \(F_\lambda(t)=\phi\log(I+tD_\lambda^*D_\lambda)\).
Allow initially any nonnegative weights.
For free sums take \(X_t,Y_t\) to be the conditional expectations of \((I+t D_\lambda D_\lambda^*)^{-1},(I+t D_\lambda^*D_\lambda)^{-1}\) onto the coefficient algebra.
For classical Gaussian sums take the actual two inverses in the product algebra, without averaging.
In either case put
\[
                b_{it}=\operatorname{tr}(X_t a_i Y_t a_i^*).
\]
We have the derivative formulas
\[
     \partial_{\lambda_i}F_\lambda(t)=t b_{it},\qquad
     \sum_i\lambda_i t b_{it}=\delta_t(D_\lambda).                   \tag{5}
\]
The partials are continuous up to the boundary, with right derivatives at zero.
For free sums this follows from [C874 v2](Yin_C_A0874_v2.md#decision-reviewed-free-mixtures).
Its proof of the minimum applies unchanged to nonnegative weights by absorbing their total into \(t\), with the zero list immediate.
The two minimizing pairs before and after a perturbation bound the derivative by their affine slopes, which agree in the limit by continuity of the resolvents.
The second identity follows by radial scaling.

For the Gaussian case fix the other coefficients and write \(D=A+zB\) for the term varying in \(z\), with \(B=a_i\).
Let \(X=(I+t D D^*)^{-1}\), \(Y=(I+t D^* D)^{-1}\), \(f(z)=\tau\log(I+t D^*D)\) on that fiber.
Using Wirtinger derivatives and the [traced logarithm derivative](Yin_C_A0832_v1.md#relative-logarithms),
\[
 \begin{split}
       \partial_z f &= t\tau(Y D^* B),\\
       \partial_{\bar z}\partial_z f
                  &=t\tau(Y B^*(I-t D Y D^*) B)=t\tau(X B Y B^*) .
 \end{split}
\]
For \(u>0\) the density \((\pi u)^{-1}\exp(-|z|^2/u)\) has \(u\)-derivative equal to its \(\partial_{\bar z}\partial_z\) derivative.
Integrating by parts twice therefore differentiates the Gaussian expectation in the variance \(u\).
The boundary terms vanish by Gaussian decay since the logarithm and its first derivatives grow at most polynomially.
The mixed derivative lies between zero and \(t\|B\|^2\).
It follows by dominated convergence that the averaged derivative extends continuously to variance zero and to zero values of the other variances.
The values themselves are continuous by the upper bound \(t\|D\|^2\) and the finite Gaussian second moments on bounded sets of weights.
Integration in \(u\) down to zero gives the stated right derivative.
These continuous partials give the one-sided slopes on feasible segments by successive coordinate changes.
Scaling all weights together gives the second identity of (5) by scalar differentiation, whose derivative at scaling one is the bounded resolvent defect.

### Common projections

The values in (3) are continuous on a compact simplex.
At a maximum the slope toward any vertex is nonpositive.
Using (5) gives
\[
      \sum_j \beta_j t_j b_{i t_j}\le
                         \sum_j\beta_j\delta_{t_j}(D_\lambda).
\]
In each algebra take \(p_j\) to be the meet of the two spectral projections for \([1/2,1]\) of \(X_{t_j},Y_{t_j}\).
The trace defects of \(X_{t_j},Y_{t_j}\) both equal \(\delta_{t_j}(D_\lambda)\) by polar decomposition and preservation of the trace.
The union bound and \(X_{t_j},Y_{t_j}\ge p_j/2\) give (4).

### Removal of bounds and of the auxiliary probability space

Suppose 2, 3 or 4 holds.
For a given \(\epsilon>0\) choose a single \(t>0\) so the supremum of the defects is less than \(\epsilon/8\).
For each finite list choose \(p_0\in\mathcal M\) with \(\tau(I-p_0)<\epsilon/2\) such that every \(p_0 a_i p_0\) is bounded.
Use the meet of sufficiently large right spectral cutoffs.
For every \(\lambda\) the sum with the compressed entries is the compression of the original sum, so its singular tails and its defect do not increase.
This follows from the rank splitting estimate and integration of the increasing scalar defect.
Apply (4) at this one scale to the bounded list and intersect the resulting projection with \(p_0\) in the relevant algebra.
The complement trace is less than \(\epsilon\) and every compressed Hilbert norm is at most \(2/\sqrt t\), independently of the list.
The bound persists on the intersection because compression by projections contracts the Hilbert norm.

Thus the finite-list criterion of [C875](Yin_C_A0875_v1.md#decision-reviewed-weight-descent) holds in a single algebra for \(q=2\), using the fixed product algebra for the Gaussian case.
Its equivalence with a common weight and its descent to the original algebra prove 1.
The group and homomorphism assertions are now [C868](Yin_C_A0868_v1.md#decision-reviewed-common-compression), since condition 1 is its symmetric weight test.

Finally rational probability vectors are realized by repeating entries in equal-weight lists in 2, 3 and 4.
Group independent Gaussians or free variables on disjoint blocks and divide each block sum by the square root of its size.
The resulting joint laws are the original ones by Gaussian convolution or the equal-index pairings of [C874 v2](Yin_C_A0874_v2.md#the-two-resolvents).
The same statement for affiliated coefficients follows by truncation and convergence in measure.
Approximating real weights by rational ones on a fixed list also gives convergence in measure in a fixed algebra.
The defect is a bounded continuous test of the singular law, so each fixed-scale estimate passes to all weights.
This proves the equal-weight assertions.

## Current assessment

[Selected decision](#decision-reviewed-random-tests)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T06:11 |
| status | open |
| reason | Check the two variance calculations, common compression at several scales and removal of the Gaussian space. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Arbitrary affiliated families, six equivalent tests in measure, consequences for similarities and a summed projection estimate for bounded lists. |
| argument | [Argument](#argument) | Orthonormality and tails, conditional signs, two variance formulas, simultaneous maximization, finite tests and descent. |
| dependency | [C875](Yin_C_A0875_v1.md#decision-reviewed-weight-descent) | Truncation estimates, finite lists, common weights and transfer between the two tracial algebras. |
| dependency | [C874 v2](Yin_C_A0874_v2.md#decision-reviewed-free-mixtures) | Free singular laws, regularized minimum and derivatives. |
| dependency | [C832](Yin_C_A0832_v1.md#relative-logarithms) | Traced logarithm derivative for the fiber calculation. |
| dependency | [C868](Yin_C_A0868_v1.md#decision-reviewed-common-compression) | Products bounded in measure and group and homomorphism applications of weights. |
| dependency | [BHL21](../audits/literature/BHL21/Yin_U001.md#separability-in-the-applications) | Bounded continuous tests of singular laws under sequential measure convergence. |

### Decision reviewed-random-tests

| Field | Value |
| --- | --- |
| date | 2026-12-20T06:16 |
| status | proved |
| reason | The Gaussian second derivative and the two free conditional resolvents supply the same weighted estimate. Descent applies before any choice of sample. For arbitrary orthonormal systems the normalization is unit second moment and no centering is needed. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Arbitrary affiliated families, six equivalent tests in measure, consequences for similarities and a summed projection estimate for bounded lists. |
| argument | [Argument](#argument) | Orthonormality and tails, conditional signs, two variance formulas, simultaneous maximization, finite tests and descent. |
| dependency | [C875](Yin_C_A0875_v1.md#decision-reviewed-weight-descent) | Truncation estimates, finite lists, common weights and transfer between the two tracial algebras. |
| dependency | [C874 v2](Yin_C_A0874_v2.md#decision-reviewed-free-mixtures) | Free singular laws, regularized minimum and derivatives. |
| dependency | [C832](Yin_C_A0832_v1.md#relative-logarithms) | Traced logarithm derivative for the fiber calculation. |
| dependency | [C868](Yin_C_A0868_v1.md#decision-reviewed-common-compression) | Products bounded in measure and group and homomorphism applications of weights. |
| dependency | [BHL21](../audits/literature/BHL21/Yin_U001.md#separability-in-the-applications) | Bounded continuous tests of singular laws under sequential measure convergence. |
| review | [R833](../audits/reviews/Yin_R_A0833_v1.md#finding) | Independent full check of all families, the normalization in 6, derivative formulas, simultaneous projections and descent. |

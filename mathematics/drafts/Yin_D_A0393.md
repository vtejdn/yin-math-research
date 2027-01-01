---
author: Yin
---

# From finite integral tests to arbitrary complex parameters

On S49 for A0006 v2 the implication in the short kernel comparison from universal rank to determinant estimates would be stronger if we could use the rank hypothesis on integral templates and conclude estimates for arbitrary complex coefficients.
It is important that the test radius is allowed to grow with the template and has to be chosen before the marking or coefficient values.
The global rational rank hypothesis of [C96 v1](../claims/Yin_C_A0096_v1.md#statement) on the power with the prescribed bound on its exponent would not by itself give this finite form.
Use its alternation test and bounded elimination only in a compact space of algebraic tables.

Record scalar terms using integers, letter unitaries, central complex variables and their conjugates, arithmetic and the inverse that is zero on nonunits.
A table of equalities is a unital nonzero ring with central specified parameters.
For every fixed list of at most \(J\) scalar terms without parameters, require every linear combination with coefficients arbitrary integer polynomials in the parameters to vanish or be a unit.
In particular the parameter-free terms then form a division ring.
Use C96 v1 with its explicit \(J\), noting that the coefficients of combinations needed in the terminal degree filtration are just monomials.
Thus every table gives exact Gaussian reduction with all nonzero pivots units.
Failure of all successful paths is a finite collection of forbidden patterns.
A finite truth table search extracts a finite list of the stipulated tests on parameter-free terms.
To enforce one such list uniformly take every sublist and the alternating tensor of its terms on separate copies, realized on the \(J\)-th power.
If this nonzero tensor is a unit whenever the sublist is independent, its span has only zeros and units by the kernel argument of C96.
The tensor is represented by a fixed integral regular expression since an inverse at a nonunit can instead be freely replaced by zero or the actual inverse when using branches of a calculation.
It is even easier to use the scalar relative inverse throughout.
Impose only the equations of a unital ring and the correct values for zero and units.
Use the finite graph rank pair of C1582 for each tensor.
For multiple finite tests one can further take the product of the complementary projections on additional copies, charging one scalar rank increment overall.

## A quantitative replacement for alternation

Let \(x=(x_i)_{1\le i\le m}\) be a column in a finite tracial algebra of total trace one, allowing affiliated entries.
Normalize to bounded entries by a common right multiplier \((1+x^*x)^{-1/2}\).
Let \(\delta\) be the smallest regular rank of a scalar combination with a unit coefficient vector.
I expect
\[
  \operatorname{rk}\Delta(x_1,\ldots,x_m)\ge (\delta/m)^m
\]
on the spatial product.
For \(0<\rho<\delta/m\), minimize
\[
            \tau\log(1+x^*A x)-\rho\log\det A
\]
over positive definite scalar \(m\)-square matrices.
A top eigenvector and compactness of the coefficient sphere give coercivity, since the rank margin is strict.
At a minimum let \(y=A^{1/2} x (1+x^*A x)^{-1/2}\).
The column is contractive and the trace Gram matrix is \(\rho I\) by first variation.
Thus \(\Delta(y)/\sqrt{m!}\) is contractive and has squared trace norm of order two exactly \(\rho^m\).
Its rank is the same as for \(x\).
The estimate has the right power of small rank by restricting all entries to a common small central corner.
Conversely a combination with kernel of trace \(b>0\) gives nullity at least \(b^m\) by the tensor of that kernel.
If each alternating tensor on a sublist has rank within \(\epsilon\) of an integer, repeatedly use the small-rank case to drop one entry modulo rank \(m\epsilon^{1/m}\), and use the nearly full case to finish.
This yields a uniform power law in the complex coefficient tests by quotienting ordered ranks by multiples of \(\epsilon^{1/J}\).

## A two-factor estimate

[C1106 (1)](../claims/Yin_C_A1106_v1.md#optimal-law-and-optimal-projections) gives a shorter proof with more information than the minimization above.
For \(X=(x_1,\ldots,x_m)\) a row, \(Y=(y_1,\ldots,y_m)^{\mathsf T}\) a column on a separate factor, take the intermediate projections \(P=\operatorname{rp}X\), \(Q=\operatorname{lp}Y\).
Their overlap after using \(X a^*,(a^*)^{-1}Y\), \(a\in{\rm GL}_m(\mathbb C)\), is bounded above by the rank of the tensor contraction.
The trace of their product factors through the two scalar trace matrices.
By C1106 for the inclusion of the scalar \(m\)-square matrices, the least eigenvalue of the trace matrix on the first side can approach
\[
            \min_{0\ne e=e^2=e^*}\frac{\operatorname{rk}(X e)}{\operatorname{rank}_{\mathbb C}e}
                  \ge\delta/m .
\]
This gives a lower bound of this minimum times the maximum rank of a scalar combination of the \(y_i\), and hence injectivity of tensoring two rank ultraproducts over the ultraproduct of the scalar fields.
Iterating gives \(\delta^m/m!\) for alternation.
For the matrix application use the stronger filtration of [C779](../claims/Yin_C_A0779_v1.md#eliminating-one-invertible-submatrix) instead of iterated degree growth in C96.

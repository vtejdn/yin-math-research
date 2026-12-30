---
author: Yin
---

# Uniform separation from a fixed operator by rational columns over varying groups

On 30 December 2026 UTC I continued [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) for Yin along [S49](../strategies/Yin_S_A0049.md#route).
In the problem of replacing the modulus in [C2571](Yin_C_A2571_v1.md#statement), even small errors in a conditional expectation can matter.
I give a uniform separation on locally indicable groups for a general bounded operator on a fixed subgroup.
The coefficient field and the number of operations are fixed while the groups and the word lengths are free.

## Statement

For a countable discrete group \(J\) let \(M_J\) be its von Neumann algebra for left regular convolution and \(U_J\) its affiliated algebra, with products and sums taken with closure.
Use the faithful trace \(\mathrm t\) summed over matrix diagonals and write \(\|X\|_2^2=\mathrm t(X^*X)\).
Call a group locally indicable when every nontrivial finitely generated subgroup maps onto the integers.
For such \(J\) let \(\mathcal D_J\) be the actual division closure of \(\mathbb Q J\) in \(U_J\).
It is a division ring, equal to the regular closure, by [C1436](Yin_C_A1436_v1.md#statement) for the trivial normal subgroup.
One may throughout replace \(\mathbb Q\) by \(\mathbb Q(i)\).

Use a fixed finite list of matrix expressions in finitely many group marks with fixed rational scalars, by blocks, arithmetic, adjoints and relative inverses.
The relative inverse is the affiliated inverse between the initial and range projections and zero on the range complement.
This allows all expressions to be evaluated at all choices of marks.
We call these regular expressions.
In particular formulas with actual inverses may be used wherever defined.

### Uniform approximation and limits

Over all locally indicable \(J\) and all marks, each regular expression can be approximated uniformly in measure by a matrix of group polynomials in the same marks.
That is, for each \(\epsilon>0\) the same polynomial gives error with trace dimension at most \(\epsilon\) above singular value \(\epsilon\).
On any subfamily where the final values have a common operator norm bound one can instead approximate there in trace square norm with an operator norm bound on the approximants independent of the accuracy.

Thus under marked convergence between these groups, permitting countably many marks and using finite word tests, all ranks of regular expressions converge.
All joint star moments of uniformly bounded evaluations converge, when their evaluations on the limit are also bounded.
One can include in these moments any fixed finite list of bounded matrices over a countable group \(\Delta\) embedded as a common marked subgroup, with all its elements marked.

### The subspace where the values are rational

Fix a countable locally indicable group \(\Delta\) and a bounded \(D\in M_{p,k}(M_\Delta)\).
Take the right vector space
\[
             L_D=\{x\in\mathcal D_\Delta^{\,k}:
                                 Dx\in\mathcal D_\Delta^{\,p}\}.
\]
There is a projection \(e\in M_k(\mathcal D_\Delta)\) with image \(L_D\) over that division ring, and \(De\in M_{p,k}(\mathcal D_\Delta)\).
For **every** locally indicable overgroup \(J\) of \(\Delta\),
\[
         \{x\in\mathcal D_J^{\,k}:Dx\in\mathcal D_J^{\,p}\}
                                =e\mathcal D_J^{\,k}.                 \tag{1}
\]
The trace of \(e\) is the dimension of \(L_D\) over the division ring.

For any fixed finite list of pairs of regular column formulas of heights \(k,p\), there is \(\gamma>0\) such that at every evaluation \(x,y\) of a pair on such an overgroup,
\[
 (I-e)x\ne0 \quad\Longrightarrow\quad
     \left\|(Dx+y)(1+x^*x+y^*y)^{-1}\right\|_2\ \ge\ \gamma .           \tag{2}
\]
One may even require trace at least \(\gamma\) on singular values above \(\gamma\) of the normalized column in (2), after decreasing \(\gamma\).
In particular, for a scalar \(D\notin\mathcal D_\Delta\), no sequence from any such fixed list of scalar formulas over the overgroups converges in measure to \(D\), with differences taken in the respective overgroups.

These constants can depend on \(D,\Delta\) and the formulas.
No bound on intermediate inverses, and no restriction on the lengths of substituted group labels, enters (2).
For \(\Delta\cong\mathbb Z^q\) one may take any bounded measurable scalar function on the torus which is not almost everywhere a rational Laurent function over the chosen field.
The odd powers of \(|u+u^{-1}|\) for an infinite order generator of a cyclic group are examples even over complex Laurent coefficients.

## Argument

### Measure estimates for the operations

For an affiliated matrix \(T\) write
\[
                 n_T(s)=\mathrm t\mathbf1_{(s,\infty)}(|T|).
\]
We use the elementary inequalities
\[
            n_{A+B}(s+t)\le n_A(s)+n_B(t),\qquad
            n_{AB}(st)\le n_A(s)+n_B(t)\qquad(s,t>0).
\]
For the sum intersect the two lower spectral subspaces.
For the product restrict to \(|B|\le t\), then impose that its image lie in the spectral subspace \(|A|\le s\).
The second restriction loses at most \(n_A(s)\) by polar decomposition of the bounded composition with the complementary projection.
The estimate follows by intersecting with the upper spectral space of the result, as in [C1597](Yin_C_A1597_v1.md#sums-of-positive-forms).
It applies to the closed affiliated operations since they agree with the bounded restrictions just used.
Adjoints preserve the upper tails away from zero.

Every expression here is uniformly bounded in measure.
In fact [C1597 (2)](Yin_C_A1597_v1.md#statement) applied to \(X^*X\) bounds
\[
            \int_{(0,1]}-\log s\,d\mu_{|X|}(s)
\]
uniformly for each regular expression \(X\).
The coefficients are fixed and can be written with Gaussian integers and relative inversions of nonzero integers.
Apply it also to \(X^\dagger\).
Its nonzero singular values have the reciprocal distribution by polar decomposition, hence both
\[
       \mathrm t\mathbf1_{(0,\eta]}(|X|),\qquad
       n_X(1/\eta)
\]
are bounded by \(C_X/|\log\eta|\) for \(0<\eta<1\).

The estimates for sums and products give the polynomial approximation claim inductively for these operations.
Indeed, for products first impose a large uniform upper cutoff on the factors in measure.
The approximants retain that bound up to the approximation error by the sum estimate.
Then use the product estimate on each term of the telescoped error with the chosen large cutoff.
For forming blocks one can pad by zeros and add.

For a relative inverse use the selfadjoint dilation with off-diagonal entries \(X,X^*\).
The relative inverse of the dilation has the relative inverses in the reverse positions by polar decomposition.
For such a selfadjoint \(T\), use
\[
                 f_\lambda(T)
                  =\tfrac12\big((T+i\lambda)^{-1}+(T-i\lambda)^{-1}\big),
                        \qquad \lambda>0 .
\]
This is zero on the kernel.
On \(|T|\ge\eta\) its error as an inverse is at most \(\lambda^2/\eta^3\).
Choose \(\eta\) first using the uniform lower-tail estimate, then \(\lambda\).
For this fixed \(\lambda\), approximate \(T\) in measure by a selfadjoint polynomial \(P\), symmetrizing if needed.
The resolvent identity in the affiliated algebra writes the difference of the resolvents as the error in the middle and two factors of norm at most \(\lambda^{-1}\).
It is therefore small in measure, uniformly under the approximations already obtained.
The spectrum of \(P\) lies in a fixed bounded interval by its coefficient sum.
On it \(f_\lambda\) admits an ordinary uniform polynomial approximation, proving the induction.
One can take rational real coefficients for these scalar approximations by a final approximation of the finitely many coefficients.

If \(\|T\|\le M\) at the final step for a selfadjoint dilation, approximate the identity function by \(x/(1+\alpha^2 x^2)\) on \([-M,M]\) with \(\alpha>0\) small.
This function is a multiple of \(f_{1/\alpha}\).
After obtaining a polynomial approximation to \(T\) in measure, apply the same resolvent comparison to this new function.
To retain a bound independent of \(\alpha\), compose the resulting bounded approximation with a continuous clipping to \([-M,M]\).
For fixed \(\alpha\) both regularized operators have norm at most \(1/(2\alpha)\).
Their difference can be made arbitrarily small in trace square norm since a bound in measure plus a common norm bound gives this by splitting at the measure threshold.
The continuous clipping then changes the two regularized results by a comparison which is arbitrarily small in trace square norm, by uniform polynomial approximation of the clipping on that interval and telescoping powers.
The regularized target was already in \([-M,M]\).
The whole scalar composition on the spectrum of the input polynomial can now be approximated in operator norm by a polynomial, with final norm at most \(M+1\).
Extract the required rectangular block.
This proves the bounded version.

### Marked convergence

For any finite word in the bounded evaluations, replace them by the bounded approximants in trace square norm.
The trace error is arbitrarily small by telescoping and trace Cauchy–Schwarz.
With only polynomials, convergence follows from the finitely many group words used to determine the trace.
If fixed bounded operators from \(M_\Delta\) occur, one can first approximate each in turn by a finite group polynomial in trace square norm, by truncating its square summable Fourier coefficients.
At each replacement use the already chosen finite operator bounds of the earlier polynomials, and the original bounds on the other occurrences.
There is no need for a common bound on the Fourier truncations.
All the approximations have the same errors in every group by the right coset decomposition.
This proves joint moment convergence.
For arbitrary regular expressions take the trace of the initial projection \(X^\dagger X\), itself a regular expression bounded by one.
This proves rank convergence even for unbounded evaluations.

We will use sequential compactness with countably many named elements.
For any sequence choose a subsequence giving an eventual answer to every word test by diagonal selection.
The limiting equalities define a normal subgroup of the free group on those names, by the finite tests for products, inverses and conjugations.
The quotient realizes exactly the limit.
If all elements of \(\Delta\) are named, this subgroup of the marked groups remains embedded by the multiplication and inequality tests.

The limit is locally indicable.
For otherwise some finite list of words generates a nontrivial subgroup that does not map onto the integers.
Its abelianization is finite by finite generation.
For each generator a positive power therefore equals a finite product of commutators in these generators.
These finitely many relations and one nonidentity test persist in the sequence, giving a nontrivial finitely generated subgroup with finite abelianization, a contradiction.
This uses no condition on how many additional elements the original groups contain beyond the named subgroup.
All operations and spectral tests on the names are preserved under passage to that subgroup, by the trace preserving inclusion on affiliated algebras.

### Rational columns

The space \(L_D\) is closed under addition and right multiplication by \(\mathcal D_\Delta\) by associativity in the affiliated algebra.
For a basis matrix \(X\) with basis columns take
\[
                           e=X(X^*X)^{-1}X^*
\]
and take \(e=0\) in dimension zero.
A full column matrix over the division ring has a left inverse, so \(X^*X\) has zero kernel projection and is invertible in that ring by elimination.
The indicated matrix is the range projection of \(X\) by polar decomposition, with trace the number of columns.
The identity \(De=(DX)(X^*X)^{-1}X^*\) gives the rationality assertion.

By [C1596 (3)](Yin_C_A1596_v1.md#statement) for the trivial normal subgroup, and taking adjoints, multiplication gives an injection
\[
                     U_\Delta\otimes_{\mathcal D_\Delta}\mathcal D_J
                                             \longrightarrow U_J .    \tag{3}
\]
Suppose \(x,y\) are columns over \(\mathcal D_J\) with \(Dx+y=0\).
Choose a left basis of the finite span in \(\mathcal D_J\) over \(\mathcal D_\Delta\) of all their entries.
Write \(x=\sum x_i b_i,\ y=\sum y_i b_i\) using this same basis on the right, with column coefficients in the smaller division ring.
In (3) the \(b_i\) retain independence over \(U_\Delta\), since a basis over a division ring extends to a basis of the whole left space and tensoring gives a direct sum of copies of \(U_\Delta\).
It follows that \(Dx_i+y_i=0\) for each \(i\), hence \(ex=x\).
The converse follows from rationality of \(De\).
This proves (1).

### Separation

Suppose (2) fails uniformly.
Take a sequence of violations with the displayed norm tending to zero, passing to one pair of formulas.
Name all its marks, and all elements of \(\Delta\), and take the locally indicable limit above.
Use the bounded columns
\[
       x'=x(1+x^*x+y^*y)^{-1},\qquad y'=y(1+x^*x+y^*y)^{-1}.
\]
They are regular expressions bounded by one at every evaluation, by the singular value function \(t/(1+t^2)\) of the stacked column.
The inverse in this normalization always exists in the affiliated algebra.
The condition \((I-e)x'\ne0\) holds throughout the sequence.
The entries of \(e\) are given by fixed finite formulas on elements of \(\Delta\), so the initial projections of these nonzero columns have trace one and their traces converge to the trace of the initial projection in the limit.
Here a nonzero column has a nonzero scalar entry in a division ring, which gives a left inverse.
In particular \((I-e)x'\ne0\) in the limit.

On the other hand, joint moment convergence of the bounded columns with the fixed \(D\) gives
\[
                             \|Dx'+y'\|_2=0
\]
on the limit.
Faithfulness and (1) contradict \((I-e)x'\ne0\).
The uniform positive mass assertion follows by splitting the squared norm at a small threshold using the bound \(\|D\|+1\) and column trace one.

For a scalar outside the division ring we have \(e=0\), since any nonzero rational input is invertible there.
Apply (2) to \(x=1\) and \(y\) the negative of a proposed approximation.
If \(D+y\) tends to zero in measure, right multiplication by the normalizing contractions preserves this convergence.
The normalized outputs are uniformly bounded, contradicting (2).
For the torus the division ring is just the field of rational Laurent functions, since nonzero Laurent polynomials have null zero sets by one-variable factorization and induction with Fubini.
For \(r\) odd and positive the modulus power agrees with \((u+u^{-1})^r\) on the positive arc and its negative on the negative arc.
A rational function agreeing on the positive arc must equal the first polynomial identically, giving the contradiction on the other arc.

### Scope

For the uniform approximation I used the local positive logarithm and regular support results C1596–C1597, the rank comparison in [C2579](Yin_C_A2579_v1.md#measurements) as a comparison of scopes, and the [public discovery check](Yin_C_A2516_v1.md#argument).
The trace square conclusion here needs the stated common bound on final outputs.
The gap is for the prescribed formulas and a fixed \(D\), with no asserted effective dependence for an arbitrary bounded operator.

## Current assessment

[Selected decision](#decision-reviewed-formula-gap)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T18:54 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform convergence in measure for the polynomial approximations, joint moment and rank continuity, the rational subspace and the gap outside it. |
| argument | [Argument](#argument) | Regularizing relative inverses, marked limits with a fixed subgroup, tensor injectivity, and the normalization of graph columns. |
| dependency | [C1436](Yin_C_A1436_v1.md#decision-reviewed-finite-denominator) | Division ring and regular closure for locally indicable groups. |
| dependency | [C1596](Yin_C_A1596_v1.md#decision-reviewed-finite-support-formulas) | Injectivity of multiplication with subgroup coefficients in the locally indicable case. |
| dependency | [C1597](Yin_C_A1597_v1.md#decision-reviewed-positive-expectations) | Uniform bounds on negative logarithms for the expressions and their relative inverses. |
| support | [C2579](Yin_C_A2579_v1.md#decision-reviewed-uniform-mixed) | Related measurements with varying integer coefficient models. |
| support | [C2571](Yin_C_A2571_v1.md#decision-reviewed-single-modulus) | The particular scalar modulus under consideration. |

### Decision reviewed-formula-gap

| Field | Value |
| --- | --- |
| date | 2026-12-30T18:58 |
| status | proved |
| reason | R2571 checks the approximation at all inverse layers, convergence with the marked subgroup, rational tensor injection and preservation of the nonzero normalized column in the limit. The result is uniform for each prescribed finite list over either stated coefficient field. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform convergence in measure for the polynomial approximations, joint moment and rank continuity, the rational subspace and the gap outside it. |
| argument | [Argument](#argument) | Regularizing relative inverses, marked limits with a fixed subgroup, tensor injectivity, and the normalization of graph columns. |
| dependency | [C1436](Yin_C_A1436_v1.md#decision-reviewed-finite-denominator) | Division ring and regular closure for locally indicable groups. |
| dependency | [C1596](Yin_C_A1596_v1.md#decision-reviewed-finite-support-formulas) | Injectivity of multiplication with subgroup coefficients in the locally indicable case. |
| dependency | [C1597](Yin_C_A1597_v1.md#decision-reviewed-positive-expectations) | Uniform bounds on negative logarithms for the expressions and their relative inverses. |
| support | [C2579](Yin_C_A2579_v1.md#decision-reviewed-uniform-mixed) | Related measurements with varying integer coefficient models. |
| support | [C2571](Yin_C_A2571_v1.md#decision-reviewed-single-modulus) | The particular scalar modulus under consideration. |
| review | [R2571](../audits/reviews/Yin_R_A2571_v1.md#finding) | Independent review of the full statement and argument, including the torus examples and the uses of C1436, C1596 and C1597. |

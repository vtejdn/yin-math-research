---
author: Yin
---

# A Lindeberg converse for matrix quadratics with unitary coefficients and separate linear terms

<a id="statement"></a>
## The coefficient class without an extra band assumption

For [Axis A.1](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) take any Hermitian \(g\)-square scalar matrix \(\mathcal B\) with no zero row.
Assume it passes [the test (1) on the retained eigenspaces](Yin_C_F0842_v1.md#statement).
In particular this holds strictly if the positive or negative spectral subspace has dimension at most one.
Allow all zero patterns on the diagonal of \(\mathcal B\).
On \(g\) letters \(x_j\) and a disjoint list of any number of further letters \(y_l\), take
\[
           P(x,y)=c I_m+\sum_{j,k}\mathcal B_{jk} U_j U_k^* x_j x_k
                             +\sum_l \ell_l H_l y_l ,                 \tag{1}
\]
where \(c\in\mathbb R,\ \ell_l\in\mathbb R\setminus\{0\}\), each \(U_j\) is unitary of order \(m\), and each \(H_l\) is a selfadjoint unitary of order \(m\).
No commutation between these matrices is required.
The output order and the polynomial stay fixed as the site count tends to infinity.

Use the [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) with centered strict upper entries of second absolute moment \(1/n\) in matrix units, any pseudovariances, independent real diagonals satisfying (D-trunc) and arbitrary couplings over sizes.
Then weak convergence of the mean empirical probabilities of (1) to the spectral law of its free semicircular evaluation forces (L-off) on **every** letter.
Use normalized trace on the output channels.
There is no band condition, even on a letter appearing only in mixed terms.
This includes the scalar homogeneous quadratic in the cited test itself.

For the strict test there is a positive radius independent of \(m\) and of the unitaries for which the same conclusion holds for every fixed selfadjoint matrix quadratic on these letters with every word coefficient within this radius in operator norm of the corresponding coefficient in (1).
The perturbation may include terms between the two lists or linear and quadratic terms on the same variable.
Use the respective free law for each polynomial.
For the centers (1) there is the uniform finite order estimate (2) of the cited test under strictness, with constants also independent of \(m\) and the unitaries.

Thus under (D-trunc), (L-off) is equivalent to weak convergence in probability, almost sure weak convergence under any given coupling, or almost sure weak convergence under every coupling.
These equivalences extend to convergence of centered potentials in the corresponding modes in all local \(L^q,\ 1\le q<\infty\), and to convergence in every positive finite moment of the disk norm errors.
Use ordinary potentials as well under bounded average raw diagonal second moments.
Even under (D-trunc) alone, ordinary potential convergence in probability in local \(L^1\) implies necessity.
The assertions also pass to any invertible complex affine change of the output.

<a id="words"></a>
## Cancellation of the unitary factors for each pairing

Use the [finite table moments](Yin_C_F0840_v1.md#uniform) with one real symmetric table in \([0,1]\) per letter.
In each tree pairing in a power of (1) all the unitary factors cancel before taking the channel trace.
To see this ignore the constant factors.
Label the two successive positions of each quadratic word by \(U_j,U_k^*\), and each linear position by \(H_l\).
Every pair of quadratic positions of like letter has an even number of quadratic positions strictly between its ends, since all interior steps pair internally and cannot pair between lists.
In the subsequence of quadratic positions the two ends therefore have opposite parity, giving inverse factors.
Two paired linear positions also carry inverse factors since \(H_l^2=I_m\).
Successively removing innermost pairs proves the assertion.
Thus all these moments, including at the full tables, equal those of the scalar polynomial obtained by replacing all the unitaries by one.
One may also remove the scalar constant by binomial expansion.
Up to any fixed order the difference lists with and without the constant are related by a fixed invertible triangular transformation.

<a id="constraint"></a>
## The additional term in the mean constraint

Use the [formal setup and normalized contradiction](Yin_C_F0842_v1.md#reduction) on the scalar polynomial without the constant.
In addition to \(S_j,D_j=J-S_j\) on the quadratic list write \(S'_l,D'_l=J-S'_l\) on the linear list, with \(J\) the all-ones table and \(E\) the uniform site average.
Use \(\delta\) for the total of all the pair means of the missing tables on both lists.
Again assume fixed moment errors \(o(\delta)\) with \(\delta>0\), bounded away from zero in the qualitative contradiction.
After extraction at least one quadratic letter has a positive limiting share of \(\delta\).
Indeed if all quadratic shares vanish then in the second moment the pure quadratic error is \(o(\delta)\) by telescoping the finitely many edge weights, while the cross terms vanish by odd length.
The linear contribution to the full minus tested second moment is
\(\sum_l\ell_l^2 E(D'_l\mathbf1)\), forcing all the other shares to vanish too.

Use \(I\) for the quadratic letters with positive limiting shares.
Replace the other quadratic tables by full tables at coefficientwise cost \(o(\delta)\).
The first moment is unchanged by the linear terms, so the retained spectrum has both signs as before.
Choose the overall sign and use equations (4)–(10) of the constrained argument, keeping its notation \(A,C,\gamma,R,Y,\eta\).
Set
\[
                       D'=\sum_l\ell_l^2D'_l .
\]
The only change to its mean constraint (4) is
\[
          \gamma+\eta-h^{-1}-\mathcal S(R(Y))+t^2D'h=0,\qquad
                          Y=S(h),\qquad E h=1.                        \tag{2}
\]
Indeed in the [paired path identity](Yin_C_F0824_v1.md#paths) a linear letter can occur only on a base loop with weight \(z^{-1}\ell_l\), paired with another such loop.
Thus in the reciprocal rooted series \(G^{-1}\) its additional term is \(-\ell_l^2 S'_l G\).
Here \(zG\) is the paired series between the two loops, and the factor \(z\) in the reciprocal converts \(z^{-2}(zG)\) to \(G\).
At full tables the scalar inverse series \(z(t)\) acquires \(t\sum_l\ell_l^2\).
Multiply by \(t\), substitute \(G=t h\), and use \(E h=1\) to obtain the displayed addition.
The same normalization to exact mean, omission of the hidden quadratic eigenspaces and formal inversion at zero as in the constrained argument therefore give \(\eta=o(\delta)\) coefficient by coefficient.

<a id="derivative"></a>
## The additional quadratic form in the derivative

On the compact initial intervals of [the derivative argument](Yin_C_F0842_v1.md#tangent) impose the same bound on \(\eta\).
For a positive solution of (2) we have
\(0\le D'h\le\sum_l\ell_l^2\) by nonnegativity and the exact mean.
Thus the uniform lower bound on \(1/h\) persists and the upper bound increases by at most \(t^2\sum_l\ell_l^2\).
In the derivative equation the operator on a tangent \(u=hv\) gains \(t^2D'u\).
The old estimate (7) for its quadratic form gains exactly
\[
 t^2\big(E\big[h v^2(D'h)\big]+E\big[u(D'u)\big]\big)
             =\frac{t^2}2 E_{ik} D'(i,k)h(i)h(k)(v(i)+v(k))^2\ge0 ,   \tag{3}
\]
where the two averages inside the parentheses mean averages of the pointwise products.
The first addition comes from using (2) in \(E v^2\) and the second from the derivative.
The equality uses the symmetry of \(D'\).
The kernel need only be entrywise nonnegative.
All the hypotheses for the [uniform continuation](Yin_C_F0842_v1.md#continuation) hold, since \(D'\) also has bounded operator norm from normalized \(L^2\) to sup norm by its entry bound.
In the averaged equation the new term is
\[
        -\eta=\operatorname{Tr} C-E\operatorname{Tr}(R(Y)Y)
                                      +t^2 E\big[h(D'h)\big].         \tag{4}
\]
In each complex neighborhood its additional term has absolute value at most
\(|t|^2\|h\|_\infty^2\sum_l\ell_l^2 E(D'_l\mathbf1)=O(\delta)\).
Thus the compactness and overlap argument still gives \(\eta=o(\delta)\) at each fixed \(0<t<1/a\), where \(a\) is the retained positive eigenvalue of largest size.

On this real interval the extra term in (4) is nonnegative.
The [positive pole obstruction (10)](Yin_C_F0842_v1.md#obstruction) applies with the upper bound \(M_t\) for \(1/h\) increased by \(t^2\sum_l\ell_l^2\), still \(O(1+ta/(1-ta))\).
The negative eigenvalue estimates only use the upper bound on \(h\) and the coefficient norms and are unchanged.
Thus taking the model limit first yields the same contradiction as the pole is approached, dividing by \(\delta\) in the strict case and using the positive lower bound on \(\delta\) in the qualitative case.
This gives the table assertions for (1) with no band assumption involved.

<a id="transfer"></a>
## Passage to every active letter

Under strictness, telescope the word coefficients up to the resulting finite order as in [the uniform neighborhood argument](Yin_C_F0840_v1.md#transfer).
The coefficient norms in (1) have bounds independent of \(m\) and of the particular unitaries.
Thus for all sufficiently small perturbations specified in the statement, the change in each difference of tree moments is at most half the positive constant in the finite order lower bound times \(\delta\).
Also take the radius small enough that every letter stays active.

Now for a polynomial in the conclusion with mean weak convergence, apply [the compact limit reduction (1)–(2)](Yin_C_F0843_v1.md#statement).
This input permits **every** letter to be truncated even for a mixed coefficient joining letters without squares.
The spectral law of the free evaluation is compactly supported since the free inputs are bounded.
Its moments are the full-table moments.
Thus the reduction gives the required moment limits on finite tables, using the perturbed coefficients when these are present.
The just proved implications force \(\delta\to0\), hence (L-off) on each letter by (2) of that reduction.
This is the step removing the extra assumption (3) of the constrained derivative result from the present application.
The [mode implications of the square pole test](Yin_C_F0840_v1.md#statement) then apply using the selfadjoint matrix limit and the kernel bounds there.

## Current assessment

[Selected decision](#decision-unitary-coefficients-reviewed)

## Assessment history

### Decision unitary-coefficients-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T23:04 |
| status | open |
| reason | Paired cancellation and the additional nonnegative form in the mean zero derivative extend the pole criterion. Compact limit truncation removes the extra band hypothesis. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Matrix quadratics](#statement) | All active letters, no band condition, both tests, matrix neighborhoods and modes. |
| argument | [Pairings](#words) | Cancellation for each paired word. |
| argument | [Constraint](#constraint) | The additional linear terms and the normalized profiles. |
| argument | [Derivative](#derivative) | Sign of the additional quadratic form and the unchanged obstruction. |
| argument | [Transfer](#transfer) | Uniform radius and passage from compact mean limits without a band assumption. |
| support | [Axis A.1](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Per-letter necessity. |
| dependency | [the test (1) on the retained eigenspaces](Yin_C_F0842_v1.md#statement) | Test, spectral convention and prior scope. |
| support | [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Array hypotheses and normalization. |
| dependency | [finite table moments](Yin_C_F0840_v1.md#uniform) | Tree moments and strict estimate convention. |
| dependency | [formal setup and normalized contradiction](Yin_C_F0842_v1.md#reduction) | Formal series and retained spectrum. |
| dependency | [paired path identity](Yin_C_F0824_v1.md#paths) | Linear loops in the paired path recursion. |
| dependency | [the derivative argument](Yin_C_F0842_v1.md#tangent) | Derivative, uniform bounds and mean zero test. |
| dependency | [uniform continuation](Yin_C_F0842_v1.md#continuation) | Inverse bounds and continuation of normalized averages. |
| dependency | [positive pole obstruction (10)](Yin_C_F0842_v1.md#obstruction) | Bounds on both signs at the pole. |
| dependency | [the uniform neighborhood argument](Yin_C_F0840_v1.md#transfer) | Perturbation of all word coefficients. |
| dependency | [the compact limit reduction (1)–(2)](Yin_C_F0843_v1.md#statement) | Truncation for every letter using compactness of the mean limit. |
| dependency | [mode implications of the square pole test](Yin_C_F0840_v1.md#statement) | Weak and potential mode implications. |

### Decision unitary-coefficients-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T23:09 |
| status | proved |
| reason | The independent review verifies the cancellations, derivative and common bounds for the separate linear terms, and the application of the compact limit reduction to every letter without a prior band hypothesis. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Matrix quadratics](#statement) | All active letters, no band condition, both tests, matrix neighborhoods and modes. |
| argument | [Pairings](#words) | Cancellation for each paired word. |
| argument | [Constraint](#constraint) | The additional linear terms and the normalized profiles. |
| argument | [Derivative](#derivative) | Sign of the additional quadratic form and the unchanged obstruction. |
| argument | [Transfer](#transfer) | Uniform radius and passage from compact mean limits without a band assumption. |
| support | [Axis A.1](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Per-letter necessity. |
| dependency | [the test (1) on the retained eigenspaces](Yin_C_F0842_v1.md#statement) | Test, spectral convention and prior scope. |
| support | [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Array hypotheses and normalization. |
| dependency | [finite table moments](Yin_C_F0840_v1.md#uniform) | Tree moments and strict estimate convention. |
| dependency | [formal setup and normalized contradiction](Yin_C_F0842_v1.md#reduction) | Formal series and retained spectrum. |
| dependency | [paired path identity](Yin_C_F0824_v1.md#paths) | Linear loops in the paired path recursion. |
| dependency | [the derivative argument](Yin_C_F0842_v1.md#tangent) | Derivative, uniform bounds and mean zero test. |
| dependency | [uniform continuation](Yin_C_F0842_v1.md#continuation) | Inverse bounds and continuation of normalized averages. |
| dependency | [positive pole obstruction (10)](Yin_C_F0842_v1.md#obstruction) | Bounds on both signs at the pole. |
| dependency | [the uniform neighborhood argument](Yin_C_F0840_v1.md#transfer) | Perturbation of all word coefficients. |
| dependency | [the compact limit reduction (1)–(2)](Yin_C_F0843_v1.md#statement) | Truncation for every letter using compactness of the mean limit. |
| dependency | [mode implications of the square pole test](Yin_C_F0840_v1.md#statement) | Weak and potential mode implications. |
| review | [Independent review](../audits/reviews/Yin_R_F0848_v1.md#finding) | Independent review of unitary word coefficients, separate linear terms, the constrained derivative and the transfer without a band assumption. |

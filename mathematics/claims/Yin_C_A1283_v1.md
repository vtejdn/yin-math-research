---
author: Yin
---

# Uniform comparison of the small spectrum of free rows under changes of scalar representation

A rank over a field can have a unique extension to every larger field.
We use this property twice, first for the ordinary ranks of the rows and then for the dimensions detected at arbitrarily small positive fractions of a moving logarithmic scale.
This gives a quantitative comparison with finitely many tests in the separate factors.
All scalar embeddings and all tracial representations can change at once.

I developed this argument on 22 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It is intended for integration over a common center.
The comparison uses [C1282](Yin_C_A1282_v1.md#statement) with no convergence of the moments.

## Statement

Let \(q\ge2\) and let \(k\) be a countable field of characteristic zero with involution, containing involution-stable subfields \(k_a\) for \(1\le a\le q\).
For each \(a\) let \(R_a\) be a countable unital star algebra over \(k_a\) with a normalized Sylvester matrix rank \(r_a\).
Assume that for every field extension \(K/k_a\) there is **at most one** normalized Sylvester matrix rank on
\[
                               R_a\otimes_{k_a}K
\]
restricting to \(r_a\).
For instance this holds if the rank completion of \(R_a\) is a simple regular ring with center \(k_a\) and faithful normalized rank, by [C1023](Yin_C_A1023_v1.md#statement).
This includes a division ring with its center.

Put \(B_a=R_a\otimes_{k_a} k\).
Take any nonempty family of realizations of the following kind.

* Embed \(k\) in \(\mathbb C\), respecting involution.
  Represent the \(R_a\) by unital star maps compatible with the embeddings on \(k_a\), into the affiliated algebras of separate, freely independent unital von Neumann subalgebras of a finite von Neumann algebra with a faithful normal tracial state.
  Use the trace summed on matrix diagonals.
  The ranks on \(R_a\) must be \(r_a\).
  Use the given scalar embedding to evaluate \(B_a\).
* Take fixed matrices \(L_a\) over \(B_a\) with common input size \(n\ge1\).
  Require the evaluated vertical stack \(L\) to be bounded in operator norm uniformly over the family.

For a matrix \(Y\) put \(b_Y(t)=\mathrm t\mathbf1_{(0,t]}(|Y|)\), and let \(Y^\dagger\) denote the affiliated relative inverse, zero off the closed range.

Then the rank of \(L\) is constant.
There are a finite list of matrices \(B\), each over a single \(B_a\), and constants \(C\ge1,\gamma>0\) such that at **every** realization
\[
 \boxed{\quad b_L(t)\ \le\ C t^\gamma+
                C\sum_{B}\left(b_B(Ct^\gamma)
                               +b_{B^\dagger}(Ct^\gamma)\right)
                                    \qquad(0<t\le1).\quad}           \tag{1}
\]
If \(k/k_a\) is algebraic for every \(a\), one can take all the tests over the \(R_a\) themselves.
Only the individual rows must be bounded as stated above.
The tests in (1) may be unbounded.
A change of scalar basis can have large norm at some embeddings, so it is important to allow tests on the scalar field itself.
Both tails on the right can alternatively be bounded by positive small tails of matrices over any generating star rings from which the \(B_a\) are given by fixed regular expressions, as detailed below.

## Argument

### Scalar extensions and a flag

First, in the completion example, any rank extending \(r_a\) gives distance at most \(r_a(d)\) to zero on \(d\otimes c\).
Approximate the finitely many entries in a sum of tensors from the completion by entries of \(R_a\).
The rank difference is bounded by the sum of the approximation errors by the Sylvester inequalities.
More explicitly, expand on any fixed \(k_a\)-basis of the scalar field extension, using finite spans.
Changing the finite basis makes only fixed finite linear combinations of the approximants, and an approximation of zero in each coefficient has rank tending to zero in the tensor product.
Thus the limit defines a rank on the scalar extension of the completion, since sums and products pass to the limit by the same rank inequalities.
[C1023](Yin_C_A1023_v1.md#statement) gives uniqueness there.

Fix an algebraic closure \(k'\) of \(k\).
At each realization extend the embedding to \(k'\), without any further condition on involutions.
The ordinary ranks on \(R_a\otimes_{k_a} k'\) are independent of all choices by the hypothesis.
Write these ranks as \(r_a'\).
Use on scalar subspaces of \((k')^n\) the function
\[
                    \delta(W)=\dim W-\sum_a r_a'(L_a W),            \tag{2}
\]
where one can use any scalar column basis in the matrix argument.

We will also use (2) over algebraically closed extensions \(F\) of \(k'\) carrying extensions of all these ranks.
For an interval of scalar subspaces with endpoints defined over \(k'\), any trial over \(F\) can be replaced by one over \(k'\) of the same dimension with no larger row ranks.
Indeed parameterize a trial by an idempotent with that image.
The interval conditions are polynomial on the idempotent, using \(P U=U\) and \(V P=P\) for fixed idempotents \(U,V\) at the endpoints.
The ordinary scalar trace prescribes the dimension.
The rank constraints on \(L_a P\) are Zariski closed by [C1022 (2)](Yin_C_A1022_v1.md#polynomial-sublevels) in the field \(F\).
They are invariant under every automorphism of \(F\) fixing \(k'\) by uniqueness of the extended ranks.
Hence they are defined by equations over \(k'\), by the reduced row echelon argument of [C515 (11)](Yin_C_A0515_v1.md#choosing-projections-over-the-given-field).
At each degree the echelon basis of the vanishing polynomials is fixed, and the fixed field is \(k'\) by translating a transcendence basis element.
The [weak Nullstellensatz](../audits/literature/The26b/Yin_U002.md#residue-fields-of-finite-type-algebras) therefore supplies the desired trial over \(k'\).

Choose the flag from zero by repeatedly taking a strictly larger maximizer of \(\delta\) of smallest possible dimension, stopping if there is none.
Write \(h\) for the number of these steps and append the full space if needed, giving length \(l\).
These choices can be made over \(k'\).
Indeed a maximum exists first at one realization over \(\mathbb C\) by compactness of the orthogonal projections and upper semicontinuity of the defect, since \(L_a\) is bounded there.
The interval replacement preserves both the maximum and the minimum dimension of an extension.
It also shows that the resulting flag is valid over every \(F\) above, by ruling out any better trial or a smaller increment there.
Ordinary ranks on subspaces use only the image of the idempotent by the product inequality.
In a realization, write \(W_j\) for the orthogonal projections onto these subspaces.
Their entries come from \(k'\) because the embedded algebraic closure is conjugation-stable.
There are only finitely many possible lists of entries in the abstract field \(k'\), since the conjugate of each of the finitely many basis entries solves the corresponding conjugate polynomial over \(k\), and the projection uses just the column basis and its Gram inverse.

The maximum \(\nu\) is nonnegative by the zero trial.
By [C1282 (6)](Yin_C_A1282_v1.md#reading-the-metric-at-exponential-thresholds) it is the ordinary kernel trace of \(L\) in every realization.

### If there is no comparison

Enumerate all finite matrices on the separate \(B_a\).
If (1) fails, at step \(i\) use the first \(i\) tests, \(C=i\) and \(\gamma=1/i\).
Take a violating realization and a violating threshold \(t_i\).
Put \(T_i=-\log t_i\).
Since \(i e^{-T_i/i}< b_L(t_i)\le n\), we have \(T_i\to\infty\).
Set \(u=T_i/(2l+1)\), and use a nonprincipal ultrafilter to apply [C1282 (1)](Yin_C_A1282_v1.md#ranks-at-the-given-scales).
Use \(r_0\) as in that formula.
For every fixed \(B\) on the list and every \(\epsilon>0\),
\[
         b_B(e^{-\epsilon u})+
         \mathrm t\mathbf1_{[e^{\epsilon u},\infty)}(|B|)
                           \ \le\ b_L(t_i)/i                        \tag{3}
\]
eventually, by the inclusion of that test and the reciprocal singular values of the relative inverse.
In particular the mass above \(e^{\epsilon u}\) tends to zero.
Also every nonzero scalar in \(k\) has \(\log\) modulus \(o(u)\) at the moving embeddings, using (3) on the one-by-one test.
The same is true on all of \(k'\) by the root bound for a monic polynomial and its application to the inverse element, using the chosen embeddings.

### Rank over the residue field

In the ultraproduct of the scalar fields use the order \(v(c)=\lim_\omega -u^{-1}\log|c_i|\) with extended real values.
Use the ring \(v\ge0\) modulo the ideal \(v>0\), obtaining a field \(F\).
Indeed the ultrametric inequality follows since \((\log 2)/u\to0\), and every representative of value zero has inverse of value zero.
This field is algebraically closed, by lifting monic polynomials and choosing roots of modulus at most one plus the largest coefficient modulus.
It contains \(k'\) by the preceding estimates.

On \(R_a\otimes_{k_a}F\), evaluation with any representatives of the scalars of order at least zero followed by \(r_0\) defines a normalized Sylvester rank extending \(r_a\).
Here order at least zero allows growth \(e^{o(u)}\).
We give the verification, since the operators representing the coefficients need not be tight at fixed thresholds.
Compare [the averaged rank construction of C1146](Yin_C_A1146_v1.md#a-rank-in-a-limiting-field), where the full range of positive orders is retained.

For each finite calculation first truncate the finitely many represented \(R_a\)-entries on the right, at a bound \(e^{o(u)}\) high enough to change each by rank tending to zero.
This is possible by (3), taking thresholds \(e^{u/j}\) with \(j\) increasing sufficiently slowly.
Products and sums then change by rank tending to zero even with arbitrary scalar multipliers.
A rank change \(d\) can change a strict upper singular count at the same positive threshold by at most \(d\), by restricting to the kernel of the difference.
This argument with affiliated matrices uses right spectral cuts at arbitrarily large finite bounds and the dimension formula.
Thus we may use the truncated operators for the estimates.

A change of scalar representatives by differences of positive order now gives errors of norm at most \(e^{-\delta u}\) for some \(\delta>0\) along \(\omega\).
Such errors have \(r_0=0\).
The strict upper count of a sum at \(s\) is at most the sum of those counts at \(s/2\), by intersection of the low subspaces.
Thus \(r_0\) is subadditive and unchanged by the errors, since the fixed factor two can be absorbed by an arbitrarily small increase in \(\epsilon\) in (1) of C1282.
This respects all tensor relations, by writing any given finite equality as a finite combination of bilinear and balancing identities, exact on the represented algebra and exact modulo such scalar errors on the representatives.
The same observations justify arithmetic with lifts.

Normalization and block diagonal addition are immediate.
The product inequality follows by bounding either factor by \(e^{o(u)}\), using adjoints to pass between the two bounds.
For the triangular inequality restrict the two diagonal inputs to their strict upper spaces at \(e^{-\epsilon u}\).
On their direct sum the triangular map has lower bound at least \(e^{-3\epsilon u}\) along \(\omega\) by back substitution, since the off-diagonal part has norm \(e^{o(u)}\).
Compare with the strict upper space at \(e^{-4\epsilon u}\), then let \(\epsilon\downarrow0\).
This gives the required lower bound by the sum of the two diagonal ranks.
Finally (3) shows that the restriction to \(R_a\) is \(r_a\).
By the hypothesis this is the unique extension, so its restriction to \(k'\) as scalar field gives \(r_a'\).

### Moving subspaces on an increment

We may fix the entries in \(k'\) for the flag projections along \(\omega\) by their finite choice.
Their images in \(F\) have exactly the desired subspaces as ranges, since the range relations with a fixed basis over \(k'\) pass to this field.
For any sequence of scalar projections \(X_i\le V_j=W_j-W_{j-1}\) of fixed dimension, their entries are bounded.
They give an idempotent over \(F\) of the same dimension, by its scalar trace.
Together with \(W_{j-1}\) their ranges give an intermediate subspace in the interval ending at \(W_j\).
Let \(D_{aj}\) and \(Q_{aj}\) be as in C1282.
Then
\[
 \begin{split}
 r_0(D_{aj}X_i)&\ge
          r_0(L_a(W_{j-1}+X_i))-r_a'(L_a W_{j-1}),\\
 r(D_{aj})&= r_a'(L_a W_j)-r_a'(L_a W_{j-1}).
 \end{split}                                                         \tag{4}
\]
Indeed the projection of \(L_a(W_{j-1}+X_i)\) off \(Q_{a,j-1}\) is \(D_{aj}X_i\), and the rest has ordinary rank at most \(r_a'(L_a W_{j-1})\).
Use subadditivity for the first line and the dimension formula on the nested closed images for the second.

By the rank over \(F\), the defect using the first line is at most the difference of (2) at the intermediate subspace and at \(W_{j-1}\).
The flag remains optimal over \(F\).
Hence all the strict tests of C1282 (2) hold.
For the first increment with \(\nu>0\), no smaller subspace attains \(\nu\).
For a balanced increment, a proper nonzero intermediate increment cannot reach the maximum.
On an appended last block even the full increment does not reach it.
The ordinary dimension equalities of C1282 follow from the second line of (4).
Thus
\[
      b_L(t_i)\le e^{-u+o(u)}+\sum_{j\le h}\sum_a b_{D_{aj}}(e^{-u})
                                                                  \tag{5}
\]
along \(\omega\).

### Returning to tests over the given fields

Each \(D_{aj}\) is a fixed regular expression on that set of indices, using entries of \(L_a\), the scalar projections, adjoints and relative inverses.
For nested images one uses \(Q_{aj}=(L_a W_j)(L_a W_j)^\dagger\).
The [single graph comparison of C516](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) bounds \(b_{D_{aj}}(s)\) by the positive small tail at \(s\) of one matrix over \(R_a\otimes_{k_a} k'\).
The proof uses the equations of the graph on affiliated columns, then appends the output coordinates.
It applies without a bound on the original entries and without a group hypothesis.
In using these equations we can treat every entry of a scalar projection and its conjugate by the chosen list in \(k'\), since the projection is selfadjoint in the realization.
Adjoints on \(B_a\) already use its given involution.

Only a finite field extension of \(k\) is used by that test.
Replace coefficients from this extension by multiplication matrices in a basis over \(k\), obtaining a fixed test \(B\) on the list.
The [restriction of scalars in C516](Yin_C_A0516_v1.md#scalar-and-matrix-logarithms) gives, after scalar changes on the inputs and outputs, a direct sum over the embeddings above the current embedding of \(k\).
One block is the desired matrix.
The change matrices and their inverses have norms at most \(e^{o(u)}\).
Indeed they use the basis and its conjugate images under the finitely many field embeddings in \(k'\) and the inverse of their evaluation matrix, invertible by separability.
All entries and all nonzero denominators therefore have the required bounds at the chosen embeddings.
Multiplication on the two sides by invertible matrices changes the small singular threshold by at most the product of the relevant inverse norms, by the Gram comparison and polar decomposition as in [C1275](Yin_C_A1275_v1.md#elementary-changes-in-a-test).
For affiliated matrices one can equivalently use the strict upper count for a product bounded on one side, then subtract from the equal ranks.
We obtain
\[
                     b_{D_{aj}}(e^{-u})\le b_B(e^{-u/2})
                                                  \le b_L(t_i)/i
\]
along \(\omega\), by (3).
The number of terms in (5) is fixed, and \(e^{-u+o(u)}=o(b_L(t_i))\) by the strict inequality \(b_L(t_i)>i e^{-T_i/i}\).
This contradicts (5) and proves (1).

When every \(k/k_a\) is algebraic, repeat the contradiction using the enumeration of matrices over the \(R_a\) alone.
Then (3) on \(k_a\) still gives the bound on all of \(k'\) by algebraicity.
The representation of the rank over \(F\) required (3) only on \(R_a\).
In returning from \(k'\), now use the same finite restriction of scalars over \(k_a\), separately for each test in its own factor, to reach the new list.
This proves the assertion for algebraic extensions.

Finally both \(B\) and its relative inverse have graph presentations over any indicated generating ring, so the same reasoning with [C516 (1)](Yin_C_A0516_v1.md#regular-closure-and-scalar-extension) gives the last assertion of the statement.

## Current assessment

[Selected decision](#decision-reviewed-uniform-representations)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T16:49 |
| status | open |
| reason | Uniform comparison over the moving representations, including the passage through the residue field and the smaller test list for algebraic extensions, awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Constant rank, finite comparison (1), the smaller list under algebraicity and the assertion about regular generators. |
| argument | [Argument](#argument) | Completion, the common flag, rank on the residue field, the increment comparison and scalar extensions with moving change matrices. |
| dependency | [C1023](Yin_C_A1023_v1.md#decision-reviewed-all-fields) | Uniqueness for the simple regular completion in the example. |
| dependency | [C1022](Yin_C_A1022_v1.md#polynomial-sublevels) | Closed rank constraints over the two types of scalar fields. |
| dependency | [C515](Yin_C_A0515_v1.md#choosing-projections-over-the-given-field) | Descent by invariance of rank sublevels and idempotents in an interval. |
| dependency | [The26b U002](../audits/literature/The26b/Yin_U002.md#residue-fields-of-finite-type-algebras) | Weak Nullstellensatz for the flag subspaces. |
| dependency | [C1282](Yin_C_A1282_v1.md#decision-reviewed-moving-scales) | The kernel formula (6) and moving estimate (3) using the common flag. |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Spectral comparison via the graph of a regular expression and the basis change for a finite scalar extension. |
| dependency | [C1275](Yin_C_A1275_v1.md#elementary-changes-in-a-test) | Comparison under scalar changes, applied at each index with the stated control of their norms. |

### Decision reviewed-uniform-representations

| Field | Value |
| --- | --- |
| date | 2026-12-22T16:53 |
| status | proved |
| reason | R1233 verifies the two uses of rank extension, the residue rank under the positive and negative tail tests, and the graph comparison over the unital generating rings. The scalar changes in the finite extension have subexponential cost in the contradiction sequence. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Constant rank, finite comparison (1), the smaller list under algebraicity and the assertion about regular generators. |
| argument | [Argument](#argument) | Completion, the common flag, rank on the residue field, the increment comparison and scalar extensions with moving change matrices. |
| dependency | [C1023](Yin_C_A1023_v1.md#decision-reviewed-all-fields) | Uniqueness for the simple regular completion in the example. |
| dependency | [C1022](Yin_C_A1022_v1.md#polynomial-sublevels) | Closed rank constraints over the two types of scalar fields. |
| dependency | [C515](Yin_C_A0515_v1.md#choosing-projections-over-the-given-field) | Descent by invariance of rank sublevels and idempotents in an interval. |
| dependency | [The26b U002](../audits/literature/The26b/Yin_U002.md#residue-fields-of-finite-type-algebras) | Weak Nullstellensatz for the flag subspaces. |
| dependency | [C1282](Yin_C_A1282_v1.md#decision-reviewed-moving-scales) | The kernel formula (6) and moving estimate (3) using the common flag. |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Spectral comparison via the graph of a regular expression and the basis change for a finite scalar extension. |
| dependency | [C1275](Yin_C_A1275_v1.md#elementary-changes-in-a-test) | Comparison under scalar changes, applied at each index with the stated control of their norms. |
| review | [R1233](../audits/reviews/Yin_R_A1233_v1.md#finding) | Full proof including the formula for projected rows, all changes of realization, algebraic extensions and unital generating rings. |

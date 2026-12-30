---
author: Yin
---

# Changing the values of cyclic projections in rational column relations on a free group

On 30 December 2026 UTC I continued [A0006 v2](../tasks/Yin_T_A0006_v2.md) at the obstruction for positive conditional means in [S49](../strategies/Yin_S_A0049.md#route).
In a product of the measured matrices several different conjugates of the same modulus occur.
To test rational right kernels, one needs an identity that survives changing several such functions in arbitrary order.
The finite rank of the word matrices from [C406 v2](Yin_C_A0406_v2.md#the-group-and-the-uniform-length-bound) supplies the required separation.

## Statement

Let \(\Delta\) be a free group on a nonempty finite basis \(u_1,\ldots,u_d\).
Write \(M_\Delta\) for the left group von Neumann algebra with its group trace, \(U_\Delta\) for its affiliated algebra, and \(R_\Delta\) for the regular closure of \(\mathbb C\Delta\) there, using adjoints and matrix relative inverses.
Products and sums of affiliated operators use closure.

Identify each cyclic algebra \(M_{\langle u_i\rangle}\) with \(L^\infty(\mathbb T)\) for normalized Haar measure, with \(u_i\) corresponding to \(z\).
Choose a complex unital subalgebra \(\mathcal A_i\) of this algebra containing \(\mathbb C[z,z^{-1}]\) and having a basis
\[
                            1,\quad f_{i,t}\quad (t\in I_i)
\]
as a module over \(\mathbb C[z,z^{-1}]\).
In particular these functions are independent over \(\mathbb C(z)\) in the space of measurable functions, by clearing denominators.
Take the algebraic free product \(\mathcal A=*_{\mathbb C,i}\mathcal A_i\), identifying the units.
The generator maps give a copy of \(\mathbb C\Delta\) in \(\mathcal A\), since their composition with evaluation in \(M_\Delta\) is faithful on the group algebra.
Then the complex linear map
\[
           \mathcal A\otimes_{\mathbb C\Delta} R_\Delta
                         \longrightarrow U_\Delta,\qquad
                  a\otimes x\longmapsto a(u_1,\ldots,u_d)x             \tag{1}
\]
is injective.
The tensor product here is algebraic, using right multiplication on the first factor.

In particular suppose \(W\) has entries in \(\mathcal A\) and \(X\) has entries in \(R_\Delta\), with compatible sizes.
If their product vanishes after evaluation in \(U_\Delta\), then the same holds after changing the maps out of the \(\mathcal A_i\) to **any** unital complex algebra homomorphisms into \(U_\Delta\) fixing the Laurent polynomials.
The matrix \(X\) stays unchanged.
More generally, one may take values in another unital complex algebra equipped with a homomorphism from \(R_\Delta\), provided the new maps agree with it on the respective Laurent polynomials.

For example, partition each circle into finitely many measurable cells of positive measure.
Use the algebra of functions given by one Laurent polynomial per cell.
A basis consists of one and all but one of the cell indicators, by uniqueness of a Laurent polynomial on each cell.
For each axis separately one may select any cell and use its polynomial on the entire circle.
One may also replace the indicators by mutually orthogonal projections summing to the identity and commuting with the corresponding generator.
The projections used for different axes need not commute.
In particular for positive odd \(r\) a right relation on polynomials involving
\[
                           |u_i+u_i^{-1}|^r
\]
survives replacing these occurrences by \(\epsilon_i(u_i+u_i^{-1})^r\) for **any** fixed choices of signs \(\epsilon_i\), one per generator.
Only the entries of \(W\) use these substitutions.
No identity with rational factors interspersed arbitrarily in the product is asserted.

## Argument

### A recurrence independent of the outside words

Let \(x\in M_\Delta\cap R_\Delta\), and write \(x_g\) for the coefficient of \(\delta_g\) in \(x\delta_e\).
For a letter \(s=u_i^{\pm1}\) and words \(a,b\) with \(a s b\) reduced as concatenated, we need a common recurrence for
\[
                             x_{a s^n b},\qquad n\ge1 .               \tag{2}
\]
The words \(a,b\) may be empty.
Use [C406 v2, (2) and (5)](Yin_C_A0406_v2.md#suffixes-and-observation-at-short-words) with trivial coefficient group.
The coefficient condition is automatic over \(\mathbb C\), and the scalar nilpotence index and the central bound parameter \(b_G(H)\) there are one.
For any nonempty reduced word \(w\) put
\[
                V_w(g)=
          \begin{cases}
           x_{gw}, & gw\text{ reduced as concatenated},\\
           0, & \text{otherwise}.
          \end{cases}
\]
These vectors span a finite dimensional complex space.
Indeed for first letter \(s\) of \(w\) they are columns indexed by \(w^{-1}\) of the part of \(x\) mapping words ending in \(s^{-1}\) to words without that ending.
All finite blocks of this part have uniformly bounded rank by the group assertion of C406 v2.
Any finite independent list of columns remains independent after a sufficiently large finite row restriction, by convergence of the Gram matrices.
There are only finitely many first letters.

On this space use the operator deleting a terminal \(s\), with value at \(g\) equal to the old value at \(gs\) for reduced concatenation and zero otherwise.
It sends \(V_w\) to \(V_{sw}\) if \(sw\) is reduced as concatenated, and to zero otherwise.
It thus preserves the finite dimensional space.
Its characteristic polynomial gives (2) by applying successive powers to \(V_{sb}\) and reading coordinate \(a\).
If all columns vanish we may use the constant polynomial one.

### Reading one cyclic coset

For a fixed \(i\) let \(w\) run over the empty word and the reduced words starting outside \(u_i^{\pm1}\).
These represent all right cosets \(\langle u_i\rangle w\) exactly once.
For \(Z\in M_\Delta\) put
\[
                        P_{i,w}Z=E_{\langle u_i\rangle}(Zw^{-1})
\]
with trace-preserving expectation.
Its coefficient at \(u_i^n\) is \(Z_{u_i^n w}\).
It is a left module map over the bounded cyclic algebra.
If \(Y\in M_\Delta\) is supported on the empty word and words starting outside \(u_i^{\pm1}\), then
\[
                       P_{i,w}(Yx)\in\mathbb C(z) .                   \tag{3}
\]
Indeed for \(n\ne0\) the coefficient is
\[
                         \sum_v Y_v x_{v^{-1}u_i^n w}.
\]
The sum is absolutely convergent by square summability and Cauchy–Schwarz.
For every \(v\) occurring here the concatenation is reduced.
Thus the positive indices satisfy the same recurrence (2), and the negative indices have a common recurrence in the reverse direction.
Multiplying the series by the two nonzero Laurent polynomials of these recurrences kills all coefficients sufficiently far in either direction.
The remaining finite polynomial proves (3), since the multiplier is nonzero almost everywhere.
In particular left multiplication by an ordinary power of \(u_i\) does not spoil rationality in (3).

We will use products of centered bounded cyclic functions on successively distinct axes.
Centered means of trace zero.
Such a nonempty product is supported on reduced words with exactly that sequence of axes in their nonzero power blocks.
For centered Laurent polynomials this follows by expansion.
For bounded cyclic functions use their Fejér sums, retaining zero mean, converging in trace square norm with uniformly bounded operator norms.
Indeed the Fejér kernel is nonnegative of integral one, and its Fourier multipliers tend to one and are bounded by one, so these assertions follow by integration and Parseval.
The products converge in trace square norm by telescoping.
This proves the support assertion, including when a fixed ordinary prefix is adjoined with no cancellation at the joining axis.

### Separating the first nonpolynomial factor

It suffices first to test finite sums of tensors with bounded \(x\in R_\Delta\) on the right.
On the left use products of centered factors on successively distinct axes, each factor either a nonconstant ordinary monomial \(u_i^b\), \(b\ne0\), or
\[
                    f_{i,t} u_i^b-c_{i,t,b},\qquad
                   c_{i,t,b}=\tau(f_{i,t}u_i^b),\qquad b\in\mathbb Z. \tag{4}
\]
Allow the empty product.
Scalar coefficients can be absorbed on the right.
These products span the free product by expanding in the specified bases, centering each factor and multiplying adjacent factors on a common axis.
The process terminates by shortening the list whenever an axis merger or deletion occurs.
If one starts with \(j\) factors outside the Laurent polynomial algebras and arbitrary Laurent factors, the expansion uses at most \(j\) factors of type (4) per term.
Multiplication within an axis can produce such a factor only when at least one of the multiplied factors is outside the Laurent algebra.

Call the number of occurrences of (4) in a term its depth.
We prove that any relation evaluating to zero is zero in the tensor product by induction on the counts of terms of each positive depth, compared lexicographically from the largest depth down at the fixed initial upper bound.
At depth zero all left factors can be moved to the right by tensor balancing, proving the assertion.

Consider the terms of positive depth in such a relation.
Each begins with a reduced ordinary word \(g\), possibly empty, followed by its first factor (4), on an axis \(i\) different from the last axis of \(g\) when nonempty.
Choose a shortest such prefix in letter length and one corresponding axis \(i\).
Collect all terms with this same \(g,i\), writing them
\[
                 \sum_\alpha g(f_{i,t_\alpha}u_i^{b_\alpha}
                       -c_{i,t_\alpha,b_\alpha})Z_\alpha\otimes x_\alpha .
                                                                         \tag{5}
\]
Each \(Z_\alpha\) is empty or starts on a different axis.
After evaluation and left multiplication by \(g^{-1}\), apply \(P_{i,w}\) for any \(w\) as in (3).

Every uncollected term gives a rational function.
For an ordinary group word times a bounded rational coefficient, this follows from (3) by factoring out the initial \(u_i\)-power of the word.
For a positive depth term with another prefix \(g'\), if \(g'\ne g\), the reduced \(g^{-1}g'\) is nonempty and ends with the last letter of \(g'\).
Indeed \(g'\) could have cancelled in full only by being a prefix of \(g\), contrary to minimality or distinctness.
Its last axis therefore differs from the next centered factor's axis.
Factor off the initial \(u_i\)-power of \(g^{-1}g'\), if any.
The remaining product starts outside the \(i\)-th axis, even if the whole ordinary word was this one power.
For \(g'=g\) the next centered axis differs from \(i\) by the choice of the collection.
This proves the assertion by (3) and the support rule.

Also \(P_{i,w}(Z_\alpha x_\alpha)\) is rational by (3), writing \(Z_\alpha\) for its evaluation.
Thus (5) and the other terms give a rational function plus a sum of the \(f_{i,t}\) with rational coefficients, equal to zero.
Independence gives, for each fixed \(t\),
\[
                P_{i,w}\left(\sum_{t_\alpha=t} u_i^{b_\alpha}
                                      Z_\alpha x_\alpha\right)=0 .
\]
This holds for every \(w\).
The cosets exhaust the free group, so the expression in parentheses vanishes by faithfulness of the regular representation.

In the resulting tensor relation
\[
                        \sum_{t_\alpha=t} u_i^{b_\alpha}
                                       Z_\alpha\otimes x_\alpha
\]
all the participating terms have lost at least one unit of depth.
After expansion the induction applies, since the count at the highest participating depth has decreased and no higher counts have increased.
Hence this tensor is zero.
Multiplying on the left by \(g f_{i,t}\) and summing over \(t\) removes all of (5) except the terms with scalar coefficients \(-c_{i,t_\alpha,b_\alpha}\).
Those terms now start with \(g Z_\alpha\), where cancellations or axis mergers may occur.
Their expansion again has depth at least one lower per replacement, so the induction applies to this remaining relation including the uncollected terms.
This proves injectivity for bounded right coefficients.

### Unbounded coefficients and changes of values

For an arbitrary finite sum with right coefficients \(x_j\in R_\Delta\), multiply on the right by
\[
                         b=\left(1+\sum_j x_j^* x_j\right)^{-1}
\]
in the affiliated algebra.
This belongs to \(R_\Delta\) with inverse there, by regularity and the positive lower bound.
Each \(x_j b\) is bounded by the singular value calculation on the stacked column, using \(s/(1+s^2)\le1/2\).
A sum evaluating to zero therefore becomes zero in the tensor product after this right multiplication, and multiplication by \(b^{-1}\) proves (1).

Given maps as in the statement, multiplication of their images defines a linear map on the tensor product by balancing over \(\mathbb C\Delta\).
Apply it to each vanishing row-column relation in (1).
The cell substitutions are homomorphisms because the projections in each partition are orthogonal with sum one and commute with that generator.
The two arcs of opposite signs of \(z+z^{-1}\) give the modulus application.

I used the [public discovery check](Yin_C_A2516_v1.md#scope-of-the-comparison), the local finite rank and free group descent records and the finite dimensional assertion of C406 v2.
The proof of (1) uses a common recurrence on unrestricted outside words, beyond rationality of the restriction of a single series to one cyclic subgroup.
It does not assert that a cyclic projection is rational in the free group.

## Current assessment

[Selected decision](#decision-reviewed-cyclic-cells)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T19:38 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Injectivity of (1) over a free group, arbitrary changes of maps preserving the Laurent polynomials, and the partition and modulus consequences. |
| argument | [Argument](#argument) | The common two-sided recurrence, recovery on all cyclic cosets, induction on centered products with right coefficients, and passage to the affiliated algebra. |
| dependency | [C406 v2](Yin_C_A0406_v2.md#decision-reviewed-finite-reconstruction) | Finite rank of crossing matrices for the regular closure with trivial coefficient group, and the terminal letter operators. |

### Decision reviewed-cyclic-cells

| Field | Value |
| --- | --- |
| date | 2026-12-30T19:42 |
| status | proved |
| reason | I accept the proof after the independent check of the common recurrence, shortest prefix and descending induction. This gives right relations over the regular closure even for unbounded coefficients. The coefficient substitutions act only on the free product side of (1). |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Injectivity of (1) over a free group, arbitrary changes of maps preserving the Laurent polynomials, and the partition and modulus consequences. |
| argument | [Argument](#argument) | The common two-sided recurrence, recovery on all cyclic cosets, induction on centered products with right coefficients, and passage to the affiliated algebra. |
| dependency | [C406 v2](Yin_C_A0406_v2.md#decision-reviewed-finite-reconstruction) | Finite rank of crossing matrices for the regular closure with trivial coefficient group, and the terminal letter operators. |
| review | [R2577](../audits/reviews/Yin_R_A2577_v1.md#finding) | Independent check of tensor injectivity, the exact finite rank input and all changes of maps. |

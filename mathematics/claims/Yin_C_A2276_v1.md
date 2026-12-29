---
author: Yin
---

# Uniform powers on each unit of singular mass for rational expressions

I obtained this comparison for Yin on 29 December 2026 UTC for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#route).
In [C1754 (2)](Yin_C_A1754_v1.md#statement) the bounds have a cost depending on polynomial tests of the complex coefficients.
Here each unit of positive mass is measured at its own geometric mean.
At those scales all dependence on the coefficients disappears, even when some of the coefficients tend to rank-changing values.
The free product step uses a change of coordinates shared by two systems, giving half weight to each of two alternative rows.

## Statement

Take a fixed finite construction as in [C1754](Yin_C_A1754_v1.md#statement).
Start with trivial groups and form free products and direct products by torsion-free abelian groups.
At every abelian step use any tuple of the prescribed length, with no bound on relations or exponents, and take its generated group.
Use the concatenated marking and normalized regular trace, summed on matrix diagonals.
Fix a rectangular matrix expression \(X\) in these marks and arbitrary complex scalars, allowing arithmetic, adjoints, blocks, Moore–Penrose inverses in the affiliated ring and ordinary inverses wherever defined.

Let \(r\) be its rank, an integer by C1754.
Write \(\sigma(u)\), \(0<u<r\), for the decreasing rearrangement of its positive singular law with multiplicities, so Lebesgue measure on this interval gives the law omitting zero.
For \(1\le j\le r\) set
\[
             a_j=\exp\int_{j-1}^j\log\sigma(u)\,du.
\]
There exist \(C<\infty,\ \alpha>0\) depending only on the construction and expression, including their sizes, such that in every defined evaluation
\[
    \boxed{\quad
     \int_{j-1}^j\left[\left(\frac{\sigma(u)}{a_j}\right)^\alpha+
                       \left(\frac{a_j}{\sigma(u)}\right)^\alpha\right]du
                         \le C\qquad (1\le j\le r).
    \quad}                                                               \tag{1}
\]
The assertion at rank zero is empty.
There is no assertion that the \(a_j\) are comparable with one another.

For a nonzero scalar expression \(x\) the single scale is its Fuglede–Kadison determinant \(\Delta(x)\).
Put \(\Delta(0)=0\).
For a fixed list of scalar expressions \(x_j\), including arbitrary scalar parameters, one also has
\[
               \Delta\left(\sum_j c_j x_j\right)
                    \le C\max_j |c_j|\Delta(x_j)
                           \qquad(c_j\in\mathbb C).                      \tag{2}
\]
Both (1) and (2) allow different choices of the marks and the complex parameters at every evaluation.

## Argument

### Passing between scalars and matrices

We use [C1754](Yin_C_A1754_v1.md#passing-to-the-regular-closure) throughout.
It gives integral ranks and a division ring of scalar expressions at every node.
On finitely many cases each entry can be computed with ordinary scalar inversions only.
Positive and negative logarithms on positive supports are integrable separately at each fixed evaluation by [its two tail estimates](Yin_C_A1754_v1.md#both-tails).
These facts also apply after introducing extra scalar parameters.
All constants below can be enlarged and positive powers decreased for finitely many expressions, sizes and cases.

For a rectangular affiliated \(V\) let \(r_t(V)=\mathrm t\mathbf1_{(t,\infty)}(|V|)\).
We repeatedly use
\[
 r_{s+t}(U+V)\le r_s(U)+r_t(V),\qquad
 r_{st}(UV)\le r_s(U)+r_t(V)                                             \tag{3}
\]
for positive thresholds and compatible sizes.
Intersect the two low spaces for the sum.
For the product restrict the low space of \(V\) to vectors sent to the low space of \(U\), at codimension at most \(r_s(U)\) there by polar decomposition.
These spaces give the bounds by intersection with the respective high spaces.
For the affiliated operations the pointwise sums and products on these vectors agree with their closures.
An estimate \(r_{1/t}(V)\le C t^\beta\) for \(0<t\le1\) thus passes to sums, products and blocks of fixed sizes with possibly changed constants.
For a block matrix use the sum of its entries inserted by coordinate isometries.
For an invertible scalar the singular law of the inverse is the reciprocal law by polar decomposition.

For a nonzero scalar \(x\) it suffices to find *some* scale \(b>0\) at which \(x/b\) and \(b x^{-1}\) both satisfy this upper tail estimate.
Indeed \(\log(\sigma/b)\) then has exponentially decreasing absolute tail, so its mean is bounded in absolute value.
Replacing \(b\) by \(\Delta(x)\) costs only a bounded factor.
Integrating the tail with any strictly smaller positive exponent gives (1).
The same reasoning works on any unit interval in (1).
Conversely (1) gives both tails there by Markov's inequality.

Once the scalar assertion holds for all expressions at a node, apply (3) after normalizing a linear combination by the right side of (2) without \(C\).
When that normalizer is positive the upper tail is uniform, giving a uniform bound on the integral of the positive logarithm and hence (2).
When it is zero all summands vanish.

For matrices use Gaussian elimination, choosing each nonzero pivot with **largest determinant** among the remaining scalar entries.
Permute to the first position and eliminate its column and row.
Each multiplier is a product of an entry and the inverse pivot in one order or the other.
Its upper tail is uniform by (3), since the ratio of the two scales is at most one.
The subsequent entries are still from finitely many expressions, regardless of pivot choices.
Thus
\[
                        X=U D V
\]
where \(D\) is rectangular diagonal with \(r\) nonzero pivots, and \(U,V,U^{-1},V^{-1}\) have uniform upper tails.
Indeed the latter matrices are products of permutations and shears or their inverses.
The rank count follows from preservation of affiliated image dimension by isomorphisms, or from (3) in both directions as the cutoff on an invertible multiplier tends to infinity and the cutoff on the middle factor tends to zero.

Arrange the pivot scales \(b_i=\Delta(D_{ii})\) in decreasing order, permuting the diagonal as necessary.
For \(0<v\le1,\ t>0\),
\[
  \#\{i:b_i>t/v^3\}-C v^\beta
        \le r_t(X)\le \#\{i:b_i>t v^3\}+C v^\beta .                    \tag{4}
\]
Indeed \(r_t(X)\le r_{t v^2}(D)+C v^\beta\) and \(r_t(X)\ge r_{t/v^2}(D)-C v^\beta\) by (3).
Use the scalar tails of the pivots at a further factor \(v\).
Atoms at a cutoff are handled by enlarging the tail constant to include equality, using half the large threshold.
In the interval \(j-1<u<j\), apply the upper bound with \(t=b_j/v^3\) and the lower with \(t=b_jv^3/2\).
Outside a subset of length at most \(2C v^\beta\) the values lie between those two levels.
The same integration and change of center as for scalars now give (1).
It remains to pass the scalar assertion through each operation, with trivial groups immediate.

### Adjoining central letters

Suppose (1) holds at the old node, with scalar division ring \(D_0\).
First consider a nonzero expression
\[
                    P=\sum_{j=1}^k x_j g_j,\qquad x_j\in D_0,
\]
with distinct central letters \(g_j\) in the new abelian group, including possible products of the marks.
The \(x_j\) are given by fixed old expressions.
Use the Fourier variable \(\chi\) on the dual group with Haar probability, and write \(P_\chi=\sum_j x_j\chi(g_j)\).
The singular law of \(P\) is the average of these fiber laws.
Indeed approximate the finitely many old coefficients by their spectral cutoffs.
For bounded coefficients this follows from the product trace on words and polynomial approximation.
For the cutoffs the difference from the original expressions has rank bounded by the sum of removed traces, both globally and in every fiber.
This bounds the discrepancy at every singular threshold by intersection with the kernel of the difference, proving the assertion in the limit.
It also gives measurability of the laws and hence of their logarithmic integrals by truncation.

Put \(b=\max_j\Delta(x_j)>0\).
We claim
\[
        \Pr_\chi\{\Delta(P_\chi)\le t b\}\le C t^\gamma
                               \qquad(0<t\le1) .                        \tag{5}
\]
Here zero fibers count in the event.
For any coefficient vector \(v\) of Euclidean norm one, the probability of
\(\big|\sum v_j\chi(g_j)\big|\le s\) is at most \(C_k s^{1/k}\).
Indeed use the [one-variable maximum coefficient estimate of C542 (4)](Yin_C_A0542_v1.md#one-variable-in-a-determinant), whose maximum is here at least \(1/\sqrt k\), along a circle separating the distinct characters as in [C1746 (3)](Yin_C_A1746_v1.md#argument).
An integer vector avoiding finitely many proper hyperplanes supplies that circle on the dual torus, and translation leaves the coefficient moduli unchanged.
Use a limit for the weak inequality and the trivial bound for \(k=1\).

If the event in (5) has probability \(p>0\), choose \(k\) rows \((\chi(g_j))_{j=1}^k\) from it successively at distance at least \(c_k p^k\) from the span of the preceding rows.
At each step apply the scalar estimate in a unit direction orthogonal to that span, choosing \(c_k>0\) small.
The resulting determinant in modulus is at least \((c_k p^k)^k\) by Gram–Schmidt, so inverse entries are at most \(C_k p^{-k^2}\).
Interpolate \(x_j\) from the selected \(P_\chi\) using this inverse.
By (2) at the old node, with the selected phases among its scalar parameters,
\(b\le C p^{-k^2}t b\), proving (5).
Thus almost every fiber is nonzero.
Those of determinant at least \(b\sqrt t\) have uniformly small mass through \(bt\) by (1) at the old node, bounded by \(C t^{\alpha/2}\).
The other fibers have small probability by (5).
Also \(\Delta(P_\chi)\le C b\) by (2), giving the upper tail at \(b/t\).
This gives the scalar conclusion at scale \(b\).

Every scalar expression needed at this node is a right fraction \(P Q^{-1}\) of such polynomials, with bounded numbers of terms and coefficients from a finite list of old expression forms.
Here is the uniformity argument.
The group ring over \(D_0\) in the central letters is a domain by ordering the finitely generated free abelian group lexicographically and comparing leading terms.
It embeds by the preceding fiber calculation.
Any two nonzero polynomials \(A,B\) with combined support \(S\) of bounded size have a common nonzero right multiple \(A U=B V\) with \(U,V\) of uniformly bounded support size.
Indeed for some bounded \(j\) the set \(F=(S\cup\{1\})^j\) satisfies \(|SF|<2|F|\), since the size at level \(j\) is at most \((j+1)^{|S|}\), excluding repeated doubling from level zero.
Solve the homogeneous right linear system over \(D_0\) on \(2|F|\) coefficients of \(U,V\) supported there.
The fewer equations give a nonzero solution, with both entries nonzero by the domain property.
Elimination with one free variable set to one and the others to zero uses a bounded number of operations, and only finitely many coincidences of labels and pivot choices are possible at each bounded size.
This allows common denominators on addition and the replacement \(A^{-1}B=UV^{-1}\) in products.
Inversion of a nonzero fraction exchanges numerator and denominator, zero numerators are immediate, and adjoints can first be moved inside the expression.
Apply the finite conversion in C1754 before these operations.
This proves the claimed finite control.
For a nonzero fraction use the ratio of the polynomial scales and (3) in both directions.

### Preparing two square systems for a free product

Now take a free product of nodes satisfying (1).
By the finite conversion it suffices to treat a nonzero scalar \(x\) given by arithmetic and actual scalar inversions.
Use a linear system with \(N\) coordinates, two of which are the scalar input and output with selectors \(l_0,l_1\).
It has \(N-1\) rows grouped in matrices \(W_i\), one per factor, of sizes \(b_i\)-by-\(N\).
Every row uses only bounded entries from its factor.
Scalar rows are assigned to any factor.
A letter or scalar multiplication introduces one output and one row.
For addition give the summands the same input with separate new variables and sum their outputs by a new row.
Compose by using the first output as the next input.
For inversion reverse the input and output of the corresponding system, legitimate because that scalar is invertible.
One may include identity wires to keep the two selectors distinct.
Thus for each input there is a unique solution on affiliated columns, with output \(x\) times the input, and the same holds from the output using \(x^{-1}\).
Sizes and row forms belong to fixed finite lists.

Consequently both stacks \(S_j\) of the \(W_i\) followed by \(l_j\), \(j=0,1\), are square invertible in the affiliated ring.
Indeed their kernels vanish by uniqueness, so finiteness and polar decomposition apply.
Write \(g\in\mathrm{SL}_N(\mathbb C)\).
For a row block \(R\) among \(W_i,l_0,l_1\) use the left polar decomposition
\[
           Rg=D_R V_R,\qquad
           D_R=((Rg)(Rg)^*)^{1/2},\qquad V_R V_R^*=I,\quad Q_R=V_R^*V_R .
\]
Suppress \(g\) in this notation and omit empty blocks.
The coisometry condition follows from full row rank, since each block is part of a full square stack.
In particular \(Q_R=(Rg)^\dagger Rg\) belongs to the individual factor and is given by an allowed expression.
For the scalar rows put \(u_j=l_j g/\|l_jg\|\), so \(Q_{l_j}=u_j^*u_j\).
Let \(E\) be entrywise trace onto scalar matrices, \(\mathrm t\) the summed trace.

There exists \(g\) with
\[
       \left\|\sum_i E Q_{W_i}+\tfrac12(Q_{l_0}+Q_{l_1})-I\right\|
                                  \le\frac1{4N}.                        \tag{6}
\]
To prove this give each \(W_i\) weight one and the two scalar rows weight one half, denoted by \(w_R\).
Minimize approximately
\[
                      F(g)=\sum_R w_R\,\mathrm t\log D_R .
\]
There is a finite lower bound for each fixed input.
Indeed factor \(S_j g\) as the block diagonal of the corresponding positive factors times the stack of their coisometries.
By [bounded determinant multiplicativity](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) its log determinant equals that of \(S_j\), finite by C1754.
All factors are bounded at each \(g\), and the last stack has norm at most \(\sqrt{m+1}\) for \(m\) factors.
Thus every term is finite and the sum over either square system is bounded below by the fixed log determinant less \(\frac N2\log(m+1)\).
Average these two inequalities.

For traceless scalar Hermitian \(H\) of Hilbert–Schmidt norm one replace \(g\) by \(g e^{tH}\).
By the same multiplicativity applied to \(D_R(V_R e^{2tH}V_R^*)D_R\), the increment of each term before weighting is
\[
        \tfrac12\mathrm t\log(V_R e^{2tH} V_R^*)
                     =t\,\mathrm{Tr}((E Q_R)H)+O_N(t^2).
\]
Here \(\mathrm{Tr}\) is the ordinary matrix trace, and the error is uniform by the norm series at the identity since \(V_R\) is a coisometry.
The matrix inside the norm in (6) is traceless, since the total weighted row count is \(N\).
If (6) failed everywhere, taking \(H\) opposite to this matrix and normalized would give a decrease bounded below by a positive constant for a sufficiently small fixed positive step.
This contradicts the finite infimum.

### Why the half weights suffice

Use this \(g\), writing \(Q_i=Q_{W_i}\), and form the two bounded stacks \(Z_j\) with blocks \(Q_i\) and final row \(u_j\).
For every scalar projection \(P\) on the \(N\) input coordinates,
\[
            \sum_i\mathrm t(P Q_i)+\mathrm t(P u_j^*u_j)
                                   \ge\mathrm{Tr}(P)-\tfrac34 .          \tag{7}
\]
Indeed (6) costs at most \(1/4\) and replacing the two half weights by one selected row costs at most \(1/2\).

For each block \(R\) of \(Z_j\) use the old matrix conclusion (1) on the contraction \(R P\), with the entries of \(g,P\) and the normalized scalar row allowed as arbitrary scalar parameters.
There are uniform \(C,\alpha>0\) for these finitely many forms.
Take \(0<\alpha\le1\) by decreasing it and enlarging \(C\).
Let \(k_R\) count the unit intervals with scale at least a fixed \(0<\delta<1\).
Each of the others contributes at most \(C\delta^\alpha\) to the squared norm integral, since \(\sigma^2\le\sigma^\alpha\) on \([0,1]\).
Every counted interval has mass through \(q>0\) at most \(C(q/\delta)^\alpha\) by its inverse estimate.
Thus
\[
    \mathrm t(P R^*R)\le k_R+NC\delta^\alpha,\qquad
    r_q(RP)\ge k_R-NC(q/\delta)^\alpha.
\]
Choose \(\delta\) so that the sum of the first errors is strictly less than \(1/4\).
Now (7) gives \(\sum_R k_R>\mathrm{Tr}(P)-1\), hence \(\sum_R k_R\ge\mathrm{Tr}(P)\) by integrality.
The same estimates hold for the scalar row, treated as a block in its own copy of the base.

After matrix amplification the factors are free over \(M_N(\mathbb C)\), by expansion in entries and the free product trace.
A block in the base is free from them over that base since its centered part is zero.
Thus [C1613 (2)](Yin_C_A1613_v1.md#a-base-of-finite-dimension) with \(d=N\) applies to \(Z_j\), whose blocks have norm at most one.
The maximal deficit over all scalar projections at \(q\) is at most \(C' q^\alpha\).
Consequently
\[
         \mathrm t\mathbf1_{[0,q^{2N+2}]}(|Z_j|)
                          \le C'' q^\alpha \qquad(0<q<1) .             \tag{8}
\]
This includes any kernel.
It holds for both choices with the same constants and the same change \(g\).

Finally consider columns \(w\) satisfying \(Q_i w=0\) for all \(i\).
Equivalently \(W_i g w=0\), so
\[
           u_1 w=(x/b)u_0w,\qquad b=\|l_1g\|/\|l_0g\| .
\]
On affiliated columns the map \(w\mapsto u_jw\) on these solutions is bijective, by the original uniqueness and existence.
Its inverse is the last column of \(Z_j^\dagger\).
Indeed the column with just the last entry prescribed lies in the image module and \(Z_j\) is injective.
By (8) the upper tails of \(Z_j^\dagger\) have a common power bound, by reciprocation of the positive singular values.
Thus \(x/b\) and \(b x^{-1}\), obtained by applying the other unit row to that last column, have the required upper tails by (3).
This proves the scalar assertion for the free product.
The passage to matrices and induction complete the proof.

## Current assessment

[Selected decision](#decision-reviewed-unit-powers)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T06:55 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform two-sided powers around the geometric mean of each unit of positive mass, and scalar sums. |
| argument | [Argument](#argument) | Pivot comparison, central interpolation and clearing, simultaneous weighted normalization and free product transfer. |
| dependency | [C1754](Yin_C_A1754_v1.md#decision-reviewed-iterated-powers) | Family, integer ranks, scalar division rings, finite conversion and logarithm finiteness at each evaluation. |
| dependency | [C542](Yin_C_A0542_v1.md#decision-reviewed-mask-entropy) | Maximum coefficient estimate (4) for a sparse Laurent polynomial on the circle. |
| dependency | [C1746](Yin_C_A1746_v1.md#decision-reviewed-central-markings) | Reduction to a circle separating distinct characters in the proof of (3). |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Bounded determinant products in the minimization and its increment. |
| dependency | [C1613](Yin_C_A1613_v1.md#decision-reviewed-free-thresholds) | Estimate (2) over a matrix base for the two normalized stacks. |

### Decision reviewed-unit-powers

| Field | Value |
| --- | --- |
| date | 2026-12-29T07:00 |
| status | proved |
| reason | I accept (1) and (2) after R2244. The central interpolation uses only estimates at the previous node. In the free step the strict combined loss below one gives an integer count at every trial projection. No uniformity of the geometric means themselves is required. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform two-sided powers around the geometric mean of each unit of positive mass, and scalar sums. |
| argument | [Argument](#argument) | Pivot comparison, central interpolation and clearing, simultaneous weighted normalization and free product transfer. |
| dependency | [C1754](Yin_C_A1754_v1.md#decision-reviewed-iterated-powers) | Family, integer ranks, scalar division rings, finite conversion and logarithm finiteness at each evaluation. |
| dependency | [C542](Yin_C_A0542_v1.md#decision-reviewed-mask-entropy) | Maximum coefficient estimate (4) for a sparse Laurent polynomial on the circle. |
| dependency | [C1746](Yin_C_A1746_v1.md#decision-reviewed-central-markings) | Reduction to a circle separating distinct characters in the proof of (3). |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Bounded determinant products in the minimization and its increment. |
| dependency | [C1613](Yin_C_A1613_v1.md#decision-reviewed-free-thresholds) | Estimate (2) over a matrix base for the two normalized stacks. |
| review | [R2244](../audits/reviews/Yin_R_A2244_v1.md#finding) | Independent inspection of both complete estimates, the two induction steps and the declared inputs. |

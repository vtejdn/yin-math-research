---
author: Yin
---

# Separating central lamps at one height by the even powers of a shift

For Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S117](../strategies/Yin_S_A0117.md#route), I returned on 2 January 2027 UTC to the example with \(H_+\) in C3026.
The even powers in C3048 act at the next height.
A finite matrix separates the central lamp coordinates there, which first gives the polar loss and then allows the use of translations at other heights.
This version keeps the separate generator cost in the distance estimate after (3), including when all the chosen indices vanish.

## Statement

### A test on one successor

Use C3048 with \(c=b a^{-1}\), \(cX=X\), including the exact scaled identity of width possibly larger than \(k\), and write \(P=aX\).
Let \(K_c\) be the subgroup of \(G\) fixed pointwise by \(c\), meaning \(K_c=\{g:cg=g\}\) for the action.
Assume
\[
           P=B B^*,\qquad B=\sum_{i=1}^r B_i z_i,\qquad
           B_i\in M_{k,w}(\mathcal N(K_c)),\qquad z_i\in G
\]
with distinct right cosets \(K_c z_i\).
Take regular left convolution and the trace \(\tau=\mathrm t/k\), where \(\mathrm t\) denotes the sum of regular traces on matrix diagonals.
Use this same divisor for auxiliary matrices.
Write \(L_\pm\) for the trace integrals of the positive and negative parts of the logarithm on positive singular values in this normalization.

Suppose there is a finite list of integers \(n_j\) such that
\[
                     M=(c^{2n_j}(z_i^{-1}))_{j,i}                     \tag{1}
\]
has full column rank and finite \(L_-(M)\).
Then
\[
                    \eta=d,\qquad L=\Gamma                           \tag{2}
\]
for the polar loss and subgroup of C3048.
In particular the scaled identity is impossible for square factors or equal initial projections of their polar factors.
For \(Y_c=E_{K_c}P=\sum_i B_i B_i^*\), with \(E\) the trace preserving subgroup expectation, the relative loss satisfies
\[
     0\le\lim_{s\downarrow0}\{\tau\log(Y_c+sI)-\tau\log(P+sI)\}
             \le C\big(1+d\sum_j|n_j|+L_-(M)\big).                   \tag{3}
\]
Here \(C\) can be taken to depend only on the matrix sizes including the size of the list.
With the word length in \(a,b\) and their inverses, the distances of C3048 satisfy
\[
             D(g,e)\le C\big(1+d+d\sum_j|n_j|+L_-(M)\big)|g|_{a,b}.
\]

A sufficient condition for (1) is that the even iterates of all the \(z_i\) lie in one torsion-free abelian subgroup and that each \(z_i z_{i'}^{-1}\) for \(i\ne i'\) have infinite orbit under \(c^2\).
In that case (1) can use \(r\) nonnegative indices bounded in terms of \(r\) alone, and \(L_-(M)\) is bounded in terms of \(r\) alone.

### The action with one inverse image at each height

Take
\[
    \Gamma=\left(\bigoplus_{\mathbb Z}\mathbb Z\right)\rtimes\langle a\rangle,
    \qquad c=c_0,\qquad b=c a,\qquad c_i=a^i c a^{-i},
\]
with \(a\) shifting the indices.
Use height \(\chi\) sending \(a\) to one and the base \(N\) to zero.
Let \(H_+=\langle c_i:i\ge0\rangle\le N\).
Take the disjoint union of \(\mathbb Z\) with the height action and \(\Gamma/H_+\) with the left action.
One may include extra infinite orbits, in particular the regular orbit in C3026.
Use the restricted direct sum of copies of any group \(B_0\) on this set and its semidirect product \(G\) by any group \(J\) of automorphisms commuting with \(\Gamma\).
Here \(\Gamma\) shifts the sites and fixes \(J\).

Let \(X=A A^*\) with
\[
                  A=\sum_{i=1}^m A_i g_i,\qquad
                   A_i\in M_{k,w}(\mathcal N(J)).
\]
The distinct positions \(g_i\) are finitely supported lamp functions.
Allow arbitrary entries on the line \(\mathbb Z\).
Allow entries on \(\Gamma/H_+\) only at sites of height at most zero, all in a single torsion-free abelian subgroup of \(B_0\), for example its center when torsion-free.
No other sites occur in these positions.
Suppose \(X\) is injective and satisfies the exact scaled identity of C3048.

Then (2) holds and for \(Y=E_J X\) there is a finite uniformly bounded loss \(D_0\) with
\[
 \begin{split}
       D_0&=\lim_{s\downarrow0}
                  \{\tau\log(Y+sI)-\tau\log(X+sI)\}\ge0,\\
       \tau\log X&=\tau\log Y-D_0 .                                  \tag{4}
 \end{split}
\]
The bound can depend only on \(k,w,m,d\) and a lower bound for the occupied coset heights.
There is no need to bound the number of occupied line sites, the entries or the \(J\)-action.
If \(A\) is integral then \(Y\) is integral, \(\|Y\|_{\ell^1}\le\|A\|_{\ell^1}^2\) and
\[
                 2\mathcal P_G(A)=\mathcal P_J(Y)-kD_0 ,
\]
using summed traces and omitting zero.
The identity in (4) allows the two individual trace logarithms to be \(-\infty\).

In particular this treats the last configuration in C3026 with a noncentral position on the line and a central position at \(H_+\), under the exact identity.
The result uses more than the quadratic inequality alone.

## Argument

### Recovering the coefficients

For a fixed matrix size, a bound on \(L_+\) passes through sums, products and adjoints with a constant multiple of one plus the sum of the input bounds by C1311 (4).
This includes assembling a fixed matrix from its entries or blocks.
We use affiliated products throughout, so all of these estimates apply to expressions with unbounded inverses.

For (1) write the rectangular column of operators
\[
           V_0=\operatorname{col}_{i=1}^r B_i^* P^{-1/2}.
\]
Multiplication by \(M\otimes I_w\), with each scalar entry repeated on the \(w\) coordinates, gives the column with blocks
\[
                           (c^{2n_j}B)^* P^{-1/2}.
\]
The coefficients \(B_i\) are fixed by these powers and the translated labels multiply on the left in the adjoint, without crossing any coefficient.
The absolute value of each resulting block is the absolute value of
\[
                         (c^{2n_j}P)^{1/2}P^{-1/2}.
\]
This follows by equality of the input Grams.
Its \(L_+\) is bounded by \(2|n_j|\eta\) by C3048 (3).
Since \(M\) has full column rank, the relative inverse of the repeated matrix is a left inverse, with \(L_+\) equal to \(w L_-(M)\).
Recovering \(V_0\) thus gives
\[
                 L_+(V_0)\le C\big(1+\eta\sum_j|n_j|+L_-(M)\big).     \tag{5}
\]

The expectation defining \(Y_c\) retains just the diagonal pairs by the coset hypothesis.
Further \(P\le rY_c\) by the squared norm estimate for a sum, so \(Y_c\) is injective.
Put \(R_0=Y_c^{1/2}P^{-1/2}\).
Then \(V_0^*V_0=R_0^*R_0\), and \(\|R_0^{-1}\|\le\sqrt r\) by the form inequality.
Thus \(R_0\) is a unit with integrable logarithm.
By C2986 the limit in (3) is nonnegative and equal to
\[
             -\tau\log(Y_c^{-1/2}P Y_c^{-1/2})
                         =2\tau\log |R_0|\le 2L_+(V_0).
\]
Indeed the matrix inside the first logarithm is \((R_0 R_0^*)^{-1}\), and polar decomposition preserves the singular law.
This proves (3) using \(\eta\le d\).

As \(cY_c=Y_c\), the unit
\[
                (cP)^{1/2} P^{-1/2}=c(R_0^{-1})R_0
\]
has integrable logarithm with \(l\) of C3048 bounded by twice \(l(R_0)\).
This gives \(aL=bL\) and hence \(\eta=d\).
The proof of C3048 (1) also gives
\[
                2D(e,a)\le d+\eta+D(b,a)
\]
by taking \(l\) in the formula for \(T A_b A_a^{-1}\).
Thus \(D(e,a)\le d+l(R_0)\), and \(D(e,b)\le D(e,a)+D(a,b)\le d+3l(R_0)\).
The extra \(d\) need not be controlled by the bound in (3) if all indices are zero.
The triangle inequality and left invariance give \(L=\Gamma\) and the word length bound.

We will use the argument of (5) and the relative loss calculation once more for another positive injective Gram matrix.
They only require a fixed coefficient subgroup, a matrix of translated labels with an integrable left inverse and the indicated logarithmic bounds for the relative changes.
In particular they do not require the exact identity again once these bounds are known.

### A square matrix of commuting labels

Under the sufficient condition in the statement, choose the \(n_j\) inductively.
Require that for the rows chosen so far, the products given by distinct injections of those rows into the \(r\) columns are distinct.
For two injections differing on the last row, equality at a new row with index \(n\) requires a specified value of
\[
                       c^{2n}(z_i z_{i'}^{-1})\qquad (i\ne i').
\]
Here commutativity allows cancellation and collection of all previous factors.
There is at most one forbidden integer for this pair of injections by the infinite orbit condition.
For injections agreeing on the new row, the preceding choices already rule out equality.
There are at most \((r!)^2\) pairs to consider at each step.
Thus we can choose \(r\) distinct nonnegative indices at most \((r!)^2+r\), also for a single column.

The determinant in the resulting abelian subgroup has precisely \(r!\) distinct terms with unit signs.
The argument in C2995 (5) applies to this determinant, or one can use C1790 (4) for a nonzero Laurent polynomial with this many terms and largest coefficient modulus one.
Every singular value is at most \(r\) and their product is the absolute determinant.
Hence the trace mass through \(s>0\) is bounded by \(C_r s^\nu\) for a fixed \(\nu>0\) at \(s\le1\), with the one-term case immediate.
This gives the required rank and uniform logarithmic cost, using right cosets to pass to \(G\).

### Detecting the sites at the next height

In the given action, a site of height \(j\) in \(\Gamma/H_+\) has stabilizer
\[
                        H_j=\langle c_i:i\ge j\rangle .
\]
This follows by conjugating \(H_+\) by any representative and using commutativity of \(N\).
Thus \(c=c_0\) fixes all positions in \(A\), as well as \(J\), and \(cX=X\).
In \(aA\) only the lamp functions at height one can move under \(c\).
Every site there has infinite orbit even under \(c^2\), since no nonzero power of \(c_0\) lies in \(H_1\).

Write the position of each term of \(aA\) as its part fixed by \(c\) times its part at height one.
Absorb the first part into the coefficient on its left and group by equal remaining parts \(z_i\).
The resulting coefficients are in \(\mathcal N(K_c)\).
A nonidentity ratio of remaining parts has finite nonempty support on infinite cycles of \(c^2\), so has infinite orbit.
In particular the right cosets are distinct.
The translates of the remaining parts lie in a single direct sum of copies of the specified torsion-free abelian subgroup.
Thus the sufficient test just proved applies with \(r\le m\), giving (2) and the uniform bound on the distances for every translate.

### Removing all the coset sites

Choose an integer \(j_0\ge1\) such that \(-j_0\) is strictly below every occupied coset height, taking \(j_0=1\) when there are no such sites.
Now let \(h=c_{-j_0}=a^{-j_0} c a^{j_0}\).
This shift fixes the line and \(J\), and acts in infinite cycles on all occupied coset sites.
Group \(A\) by the entire coset part of each position after absorbing the line part on the left.
Apply the commuting label calculation with even powers of \(h\) to this presentation of \(X\).
The lengths of the powers used are bounded in terms of \(j_0,m\), and (2) with the distance bound gives exactly the input logarithmic bounds used in (5).

The expectation onto the subgroup fixed by \(h\) retains the same pairs of positions here as the expectation onto
\[
                      K_N=\{g\in G:|Ng|<\infty\}.
\]
Indeed a ratio with a nontrivial coset part already moves infinitely under \(h\), while ratios only on the line are fixed by all of \(N\).
The coefficient subgroup \(J\) is fixed pointwise.
Write \(Y_N=E_{K_N} X\).
By (5) and the calculation following it the loss from \(Y_N\) to \(X\) is uniformly bounded.
Also \(Y_N\) is a Gram matrix with positions on the line only, at most \(m\) positions and width at most \(mw\).
To see this give each coset part its own group of \(w\) columns, keeping only the line labels in those columns, and merge equal line positions using zero padding.
This produces exactly the surviving terms.

### A uniform orbit bound on the line

We verify the uniformity needed for the remaining Gram matrix.
For any nonidentity finitely supported line function \(x\), take \(v\) distinct translates \(x_l\) and unit complex scalars \(\lambda_l\).
Put \(Z=v^{-1}\sum_{l=1}^v\lambda_l x_l\).
Then for any fixed \(0<\delta<1\),
\[
                \tau_G\mathbf1_{(\delta,\infty)}(|Z|)
                        \le C_\delta\exp(-c_\delta\sqrt v).           \tag{6}
\]
Here \(\tau_G\) is the scalar regular trace.
This refines the use of C2982 for the line by making the estimate independent of the number of occupied coordinates.

At moment order \(2q\), a nonzero trace contribution in \((Z^*Z)^q\) needs the alternating product of the selected translates and their inverses to be the identity.
Record the weak order of the \(2q\) shift indices by their integer displacements.
There are at most \((2q)^{2q}\) records, since each position can be given its rank among distinct displacements.
Assign displacements to the distinct classes in decreasing order.
A class of multiplicity at least two costs at most \(v\) choices.
A class of multiplicity one costs at most one, as follows.

Form the product of the already assigned letters in their original order with their indicated signs.
If the new singleton has last occupied coordinate \(l\), the previous product has to vanish above \(l\), meaning identity entries there.
At \(l\) the previous product has to be nonidentity.
Indeed the new letter contributes just one nonidentity entry there, and every lower displacement has identity there and above.
If the previous letters at \(l\) had product the identity, inserting a single nonidentity entry anywhere among them would give a conjugate of that entry and could not give the identity.
Thus \(l\) is the largest occupied coordinate of the previous product and determines the displacement of the new singleton.
This also rules out a singleton as the highest displacement.
The argument does not require the group of lamps to be abelian.

There are at most \(q\) repeated classes.
The moment is consequently at most \((2q)^{2q}v^{-q}\) after division by \(v^{2q}\).
Apply the moment bound at threshold \(\delta\) with \(q=\lfloor\delta\sqrt v/4\rfloor\) for large \(v\), increasing the constant for smaller \(v\), to obtain (6).

### The last expectation

The exact identity gives C2987 (1) for \(X\) by Cauchy–Schwarz.
Since \(N\) is normal in \(\Gamma\), \(K_N\) is invariant.
Restriction to it preserves this quadratic inequality by compression to each right coset space and summation by Cauchy–Schwarz, as in C2980 v2.
Thus \(Y_N\) satisfies the quadratic inequality, and it is injective by positivity of the expectation and faithfulness of the trace.
Indeed the kernel projection belongs to the subgroup algebra and has trace pairing zero with \(X\).

The finite-orbit subgroup for \(\Gamma\) is \(J\) since all site orbits are infinite and a finite orbit of a finitely supported function has finite union of supports.
The positions in the presentation of \(Y_N\) are distinct modulo \(J\) and its coefficient tuple is fixed.
Apply the normalization of C2987 through its equation (5) with this tuple, using the identity as the single averaging word.
The normalized contraction has the same positions and a lower bound for its average over \(J\) of at least \(1/m\).
All its nonidentity ratios are line functions.
They satisfy C2980 v2 (2) uniformly by (6) above, and their stabilizers are exactly \(N\), by the largest coordinate of a nonempty finite support.

To see the uniformity of the resulting tail estimate use C2994 with \(\Gamma_0=\Gamma\) and \(\mathcal L=\{\Gamma,N\}\).
Each \(J_T\) there is one of these two groups, so take \(L_T=J_T\).
The transfer in C2994 (2) is then the identity, the finite indices in that result are one and the finite orbit sizes for these ratios are one.
All its remaining data are bounded by \(k,w,m,d\).
This gives a uniform stretched exponential bound in the log variable.
Consequently C2986 and the final loss calculation of C2987 give a uniformly bounded relative loss from \(E_J Y_N=E_J X\) to \(Y_N\).

At each common regularization \(s>0\) the two differences of trace logarithms add exactly, with the intermediate \(Y_N+sI\) cancelling.
Taking their finite limits and using C2986 with \(X\le m E_J X\) proves (4).
For integral \(A\), forming \(AA^*\) and deleting coefficients gives the asserted sum bound and preserves integrality.
The positive singular laws of \(A\) and \(A^*\) agree off zero, proving the formula with the summed trace.

The finite row argument uses the order of the adjoint factors in C2995, here with integrable relative changes in place of its inverse words.
The last comparison uses only translations on the line.
In this example inverse words of equal length can still have identical images of the central site as in C3026.

## Current assessment

[Selected decision](#decision-reviewed-even-powers)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-02T08:07 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | An even-translate test for full polar loss, its realization by commuting labels and a uniform bound for the relative logarithm in the action with the nonnegative lamp stabilizer, under the exact identity. |
| argument | [Argument](#argument) | Recovering the coefficient rows in the logarithmic ring, choice of bounded even powers, the two heights of the coset calculation, ordered displacements on the line and the last relative loss. |
| dependency | [C3048](Yin_C_A3048_v1.md#decision-reviewed-successor-swap) | Successor exchange, distance estimate at even powers and criterion for equality of the polar loss. |
| dependency | [C2986](Yin_C_A2986_v1.md#decision-reviewed-relative-formula) | Identification of the relative loss without subtracting infinite integrals. |
| dependency | [C2987](Yin_C_A2987_v1.md#decision-reviewed-orbit-loss) | Normalization of the line Gram and its relative loss. |
| dependency | [C2994](Yin_C_A2994_v1.md#decision-reviewed-comparison-count) | Uniform tail estimate for the restriction with line positions. |
| dependency | [C2980 v2](Yin_C_A2980_v2.md#decision-reviewed-coset-count) | Quadratic inequality under a subgroup restriction, normalization and orbit assumptions. |
| dependency | [C1311](Yin_C_A1311_v1.md#decision-reviewed-coset-minimality) | Positive logarithmic bounds under the finite matrix operations. |
| dependency | [C1790](Yin_C_A1790_v1.md#decision-reviewed-uniform-levels) | Uniform estimate for a nonzero Laurent polynomial with bounded term count. |
| dependency | [C2995](Yin_C_A2995_v1.md#decision-reviewed-central-returns) | Order of the translated rows and the estimate for a commuting determinant. |
| dependency | [C3026](Yin_C_A3026_v1.md#decision-reviewed-coset-distributions) | Action on cosets at each height and the failure of separation by inverse words at a fixed height. |
| support | [C2982](Yin_C_A2982_v1.md#decision-reviewed-permutations) | Earlier use of high moments for general translates of finitely supported lamps. |
| support | [C3049 v1](Yin_C_A3049_v1.md#decision-missing-generator-cost) | Earlier version, with the dependence on the scale left ambiguous in the word length bound. |
| support | [R3043](../audits/reviews/Yin_R_A3043_v1.md#the-zero-index) | Example requiring the extra generator cost for a zero index. |

### Decision reviewed-even-powers

| Field | Value |
| --- | --- |
| date | 2027-01-02T08:12 |
| status | proved |
| reason | The inverse controls the relative logarithm on the successor, which implies full polar loss. R3044 checks the additional generator term for arbitrary index lists, the repeated application at another height and the uniform comparison for the line. The individual logarithms remain unrestricted. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | An even-translate test for full polar loss, its realization by commuting labels and a uniform bound for the relative logarithm in the action with the nonnegative lamp stabilizer, under the exact identity. |
| argument | [Argument](#argument) | Recovering the coefficient rows in the logarithmic ring, choice of bounded even powers, the two heights of the coset calculation, ordered displacements on the line and the last relative loss. |
| dependency | [C3048](Yin_C_A3048_v1.md#decision-reviewed-successor-swap) | Successor exchange, distance estimate at even powers and criterion for equality of the polar loss. |
| dependency | [C2986](Yin_C_A2986_v1.md#decision-reviewed-relative-formula) | Identification of the relative loss without subtracting infinite integrals. |
| dependency | [C2987](Yin_C_A2987_v1.md#decision-reviewed-orbit-loss) | Normalization of the line Gram and its relative loss. |
| dependency | [C2994](Yin_C_A2994_v1.md#decision-reviewed-comparison-count) | Uniform tail estimate for the restriction with line positions. |
| dependency | [C2980 v2](Yin_C_A2980_v2.md#decision-reviewed-coset-count) | Quadratic inequality under a subgroup restriction, normalization and orbit assumptions. |
| dependency | [C1311](Yin_C_A1311_v1.md#decision-reviewed-coset-minimality) | Positive logarithmic bounds under the finite matrix operations. |
| dependency | [C1790](Yin_C_A1790_v1.md#decision-reviewed-uniform-levels) | Uniform estimate for a nonzero Laurent polynomial with bounded term count. |
| dependency | [C2995](Yin_C_A2995_v1.md#decision-reviewed-central-returns) | Order of the translated rows and the estimate for a commuting determinant. |
| dependency | [C3026](Yin_C_A3026_v1.md#decision-reviewed-coset-distributions) | Action on cosets at each height and the failure of separation by inverse words at a fixed height. |
| support | [C2982](Yin_C_A2982_v1.md#decision-reviewed-permutations) | Earlier use of high moments for general translates of finitely supported lamps. |
| support | [C3049 v1](Yin_C_A3049_v1.md#decision-missing-generator-cost) | Earlier version, with the dependence on the scale left ambiguous in the word length bound. |
| support | [R3043](../audits/reviews/Yin_R_A3043_v1.md#the-zero-index) | Example requiring the extra generator cost for a zero index. |
| review | [R3044](../audits/reviews/Yin_R_A3044_v1.md#finding) | Independent check of both parts of the revised statement and proof, including both generator bounds, uniformity and conversion to summed traces. |

---
author: Yin
---
# Cancelling fractions at common points of an ordered coset space

For two columns, cancellation of their leading terms need not end the determinant estimate.
We give a finite elimination whenever the possible repeated cancellations occur at only finitely many ordered cosets.
Every cancellation decreases the point in this order.
The new coefficients are calculated in the division ring of the stabilizer, which need not be amenable or normal.
A final lower bound for two rows uses three elements of this smaller ring.

I developed this argument on 23 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract), [A0004](../tasks/Yin_T_A0004_v2.md#contract) and [A0003](../tasks/Yin_T_A0003_v3.md#contract) along [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).
It uses [C1425](Yin_C_A1425_v1.md#levels-and-ordered-cosets) and the [Schur comparison of C1423](Yin_C_A1423_v1.md#evaluation-and-logarithmic-cost).
Here a finite calculation in the affiliated algebra suffices without constructing actions of arbitrary rational expressions on series.

## Statement

### Ordered cosets and the calculation

Let \(K\le G\) be discrete groups such that \(X=K\backslash G\) admits a total order preserved by the right action of \(G\).
Choose representatives \(u_x\) with \(u_K=1\).
Use left convolution, the regular trace summed on matrix diagonals, affiliated algebras \(U_G\) and a conjugation-stable subfield \(k\subseteq\mathbb C\).
Write \(D_G\) for the actual division closure of \(kG\) in \(U_G\) and assume \(D_K\) is a division ring.
Use [the notation of C1425](Yin_C_A1425_v1.md#statement) for the logarithmic ring \(\mathscr L\), ordinary logarithm \(\ell\) and omitted-zero logarithm \(\mathcal P\).
For a finite sum in
\[
                          V=\bigoplus_{x\in X}D_K u_x
\]
use its nonzero coefficient positions as support in \(X\).
The space \(V\) is a right \(kG\)-module under multiplication, and is used only as such and for left coefficients in \(D_K\).

Take \(n\ge1\), nonzero \(p_i\in kG\), and \(B_i\in V\).
Use \(S_i=\operatorname{supp}_G p_i\), the actual group supports.
Define
\[
  f_i(x)=\max_{s\in S_i} x s,\qquad
  f_i^{-1}(y)=\min_{s\in S_i}y s^{-1},\qquad
  d_i(x)=\sum_{s\in S_i,\ x s=f_i(x)}
                     (p_i)_s\, u_x s u_{f_i(x)}^{-1}\in kK .
\]
Then each \(f_i\) is an increasing bijection and \(d_i(x)\ne0\).
Every \(p_i\) is a unit in \(U_G\), so we can consider
\[
                             S=\sum_{i=1}^n B_i p_i^{-1}.
\]
Start with \(V_i=B_i\).
If all \(V_i=0\), return zero.
Otherwise take
\[
          x=\max_{i:V_i\ne0} f_i^{-1}(\max\operatorname{supp}_X V_i).
\]
Use the coefficient \(v_i\) of \(V_i\) at \(f_i(x)\), taking zero when absent.
Compute in \(D_K\)
\[
                 a_i=v_i d_i(x)^{-1},\qquad a=\sum_i a_i,\qquad
                 V_i\ \longleftarrow\ V_i-a_i u_x p_i.               \tag{1}
\]
If \(a\ne0\) stop with output \((x,a)\).
Otherwise repeat.

Here are two sufficient tests for termination.
Fix \(s_i\in S_i\), put \(H_i=\langle s t^{-1}:s,t\in S_i\rangle\), and define subsets of \(X\)
\[
       W_i=\bigcup_{y\in\operatorname{supp}_X B_i} y s_i^{-1}H_i.
\]
Use also \(R_i\) obtained from \(f_i^{-1}(\operatorname{supp}_X B_i)\) by closing under the moves
\[
                       z\longmapsto f_i^{-1}(z s)\quad(s\in S_i)
                       \qquad\text{when } f_i^{-1}(z s)<z .
\]
Thus \(R_i\subseteq W_i\).

* It suffices that \(\bigcup_{i<j}(W_i\cap W_j)\) be finite.
* It suffices more generally that \(\bigcup_{i<j}(R_i\cap R_j)\) contain no infinite strictly decreasing sequence.

If either union has cardinality at most a finite \(b\), there are at most \(b+1\) steps (1).
The conclusions below apply at **any** termination, even without either test.

### Value and determinant

A zero output gives \(S=0\).
An output \((x,a)\) gives a unit \(S\) of \(U_G\).
For this second output, \(D_K\subseteq\mathscr L_K\) suffices for
\[
         \ell_G(S)\ \ge\ \ell_K(a)+
                    \sum_i\big(\ell_K(d_i(x))-\ell_G(p_i)\big).        \tag{2}
\]
In fact it suffices to have logarithmic membership for the coefficients of the \(B_i\), the inverses of the \(d_i\)'s used in (1), and the inverse of the final \(a\).
In that case \(S\) and \(S^{-1}\) both belong to \(\mathscr L_G\).
The right side of (2) is finite.

### Matrices

For \(A=\begin{pmatrix}p&q\\c&d\end{pmatrix}\) over \(kG\) with \(p,q\ne0\), apply the calculation to
\[
                       S=dq^{-1}-cp^{-1}.                           \tag{3}
\]
A zero output gives rank one, the other output gives rank two.
In the latter case, under the logarithmic conditions just stated,
\[
                 \mathcal P_G(A)\ge\ell_K(a)
                              +\ell_K(d_q(x))+\ell_K(d_p(x)),         \tag{4}
\]
where the subscripts on the last two coefficients indicate the denominators.
For \(K=1\) and integral \(A\), this gives \(\mathcal P_G(A)\ge0\) whenever the coefficients of \(p,q\) on their supports are signs, with no bound on the number of completed cancellations.
The same sign conclusion holds in the zero case.

More generally take
\[
                  A=\begin{pmatrix}
                      \operatorname{diag}(p_1,\ldots,p_m)&v\\
                          w&d
                    \end{pmatrix},\qquad p_i\ne0,                    \tag{5}
\]
over \(kG\), with one final row and column.
Use the calculation on the Schur complement by expanding
\[
          d-\sum_i w_i p_i^{-1}v_i
                 =d+\sum_{i,\ g\in\operatorname{supp}_G v_i}
                           \big(-(v_i)_g w_i\big)(g^{-1}p_i)^{-1},  \tag{6}
\]
including \(d\) with denominator one.
The ranks at the two outputs are \(m\) and \(m+1\), respectively.
Row and column permutations and passage to the adjoint are allowed before applying the tests.

In both matrix assertions, writing \(r\) for the resulting rank, there is an \(r\)-square submatrix invertible over \(U_G\).
Its inverse, the relative inverse of \(A\) and both support projections have entries in \(D_G\).
If \(D_K\subseteq\mathscr L_K\), all these entries are also in \(\mathscr L_G\) and \(\mathcal P_G(A)>-\infty\).
In particular this holds if all finite matrices over \(kK\) have finite omitted-zero logarithm.
With a zero entry in the two by two case one may always use direct scalar elimination under the same subgroup hypotheses.

## Argument

### Descent of the points

By [actual subgroup inclusion](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) we can work in \(U_G\).
For the direct sum assertion about \(V\), multiply any proposed finite relation on the left by
\((1+\sum_j b_j b_j^*)^{-1/2}\in U_K\) for its coefficients \(b_j\).
This is an affiliated unit making each coefficient bounded by the positive operator inequality.
Now disjoint Fourier supports prove the assertion.
Right multiplication by a group element \(s\) uses \(u_x s u_{xs}^{-1}\in K\), proving the module property without conjugating any coefficient by \(s\).

The formula for the inverse of \(f_i\) follows since \(z s\le y\) for all \(s\in S_i\) exactly when \(z\le\min_s y s^{-1}\), with equality for at least one letter at the endpoint.
Strict increase follows from any maximizing letter at the smaller point.
Distinct contributing \(s\)'s in \(d_i(x)\) give distinct elements of \(K\), so the coefficient is nonzero.
Apply [C1425, the scalar comparison](Yin_C_A1425_v1.md#keeping-terms-over-a-subgroup) to \(u_x p_i\) at its top coset.
The translated top coefficient \(d_i(x)\) has full rank in \(U_K\).
Hence \(p_i\) has full rank and is an affiliated unit.
Also \(\ell_G(p_i)\ge\ell_K(d_i(x))\) if the latter is finite.

At (1) the new sums have all their supports strictly below \(f_i(x)\) by cancellation at precisely that position.
If there is another step its point is strictly smaller than \(x\).
When \(a=0\) at least two of the \(a_i\)'s are nonzero.
For each such index \(i\) the current \(x\) belongs to \(R_i\).
Indeed the coordinates of the initial support pulled back by \(f_i^{-1}\) are in \(R_i\), and each new term remaining below \(f_i(x)\) comes from an allowed move at an active index.
Every starting point belongs to \(W_i\) since any maximizing letter gives \(y s^{-1}=y s_i^{-1}(s_i s^{-1})\).
Each move multiplies on the right by some \(s t^{-1}\), \(s,t\in S_i\).
This also proves \(R_i\subseteq W_i\).
Thus the zero sums \(a=0\) give distinct points in the indicated intersections in strictly decreasing order.
This gives both termination tests and the step bound.

### The last comparison

Each iteration subtracts \(a u_x\) from the sum of the current fractions.
This proves the assertion if the numerators all vanish.
At the other termination we have the exact identity
\[
           S=a u_x+\sum_i V_i p_i^{-1},\qquad
                   y<f_i(x)\quad(y\in\operatorname{supp}_X V_i) .     \tag{7}
\]
Form the matrix
\[
       T=\begin{pmatrix}
                   \operatorname{diag}(p_1,\ldots,p_n)&-\mathbf1\\
                         (V_1,\ldots,V_n)&a u_x
            \end{pmatrix}
\]
with a column of negative ones.
Assign levels \(x\) to its first \(n\) rows, \(K\) to the last row, \(f_i(x)\) to column \(i\le n\), and \(x\) to the last column.
At a site \(g\) use the assigned level translated on the right by \(g\).
For a displacement \(s\) from column to row the comparison at \(g\) is therefore the one at the identity, by translating both sides back.
All displacements go to at most the column level.
In (7) the last row has coefficients in \(U_K\) on the left of the representatives, so its comparisons are constant on the corresponding right cosets.
In the top rows we use individual group terms.

Retaining equality gives an upper triangular matrix \(T_0\) with diagonal
\[
                       u_x^{-1}d_i(x)u_{f_i(x)},\qquad a u_x .
\]
In particular its rank is \(n+1\).
We have
\[
         \operatorname{rk}T\ge\operatorname{rk}T_0,\qquad
         \Phi_T(t)\ge\Phi_{T_0}(t)\quad
                     \text{in the logarithmic case},                \tag{8}
\]
where \(\Phi_T(t)=\mathrm t\log(I+tT^*T)\) for \(t>0\).
Here is the row normalization for using [C1425, (4)–(5)](Yin_C_A1425_v1.md#levels-and-ordered-cosets) in this mixed situation.
Multiply only the last row on the left by
\[
                        E=(1+\varepsilon\sum_j b_j b_j^*)^{-1/2}
\]
with all its coefficients \(b_j\in U_K\) and \(\varepsilon>0\).
These coefficients become bounded and their Fourier supports after the translations still give the same comparisons.
The remaining rows were bounded finite group sums.
The \(L^2\) comparison of C1425 gives (8) for the normalized matrices, first for \(\Phi\) and then for rank.
Rank is unchanged by the row unit.
For logarithmic entries \(\ell_K(E)\to0\) as \(\varepsilon\downarrow0\) by domination at one.
Thus (4) there with the diagonal contraction having last entry \(E\) gives (8) as written.
This argument needs no level comparison on \(K s\) in the top rows for a letter \(s\).

By the pivot \(\operatorname{diag}(p_i)\) and (7), the Schur complement of \(T\) is \(S\).
Hence \(S\) has full rank.
With the stated logarithmic assumptions, every \(V_i\) and \(a\) has logarithmic membership by (1).
The pivot entries have logarithmic inverses by the scalar comparison at the final \(x\).
The diagonal of \(T_0\) consists of logarithmic units.
At full rank the \(\Phi\)-comparison gives the ordinary logarithm comparison by subtracting \((n+1)\log t\) and letting \(t\to\infty\), as in C1425.
Using [multiplicativity and the logarithmic unit criterion](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) and [the shear calculation of C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) gives
\[
              \sum_i\ell_G(p_i)+\ell_G(S)=\ell_G(T)
                    \ \ge\ \ell_G(T_0)=\sum_i\ell_K(d_i(x))+\ell_K(a).
\]
This proves (2) and logarithmic invertibility of \(S\).

### Passing back to the matrices

In (3) the Schur complement at \(p\) is \(Sq\).
Thus the rank is one plus the rank of \(S\), and at full rank
\(\ell_G(A)=\ell_G(p)+\ell_G(S)+\ell_G(q)\) under the logarithmic conditions.
The two costs in (2) cancel exactly, proving (4).
For \(K=1\) every \(d_i(x)\) is a single coefficient.
If these are signs and the input is integral, (1) uses only integer coefficients, so a nonzero final \(a\) has absolute value at least one.
For rank one use the [equal-rank submatrix comparison](Yin_C_A1420_v1.md#reducing-to-scalar-sums) with \(p\), whose logarithm is at least zero by the scalar comparison.
A zero entry allows a nonzero pivot after permutations unless the matrix vanishes.
The remaining scalar Schur complement is then zero, a group polynomial or a signed product of scalar units including an inverse.

For (5) use \((g^{-1}p_i)^{-1}=p_i^{-1}g\) for (6).
The leading block is invertible, so again the Schur complement gives the stated ranks.
At full rank ordinary elimination uses the pivot inverses and the final scalar inverse.
At deficient rank use the leading block for the invertible submatrix.
The [support and inverse formulas of C1420](Yin_C_A1420_v1.md#projections-and-the-moorepenrose-inverse) prove the remaining assertions in \(D_G\) and, when indicated, in \(\mathscr L_G\).
Indeed \(D_K\subseteq D_G\), each actual scalar inverse used lies in \(D_G\) by definition, and the same holds for the entries of the selected matrix inverse by the elimination.
Finite omitted-zero logarithm follows also from logarithmic membership of the relative inverse.
Finally [C516, (1)](Yin_C_A0516_v1.md#regular-closure-and-scalar-extension) gives \(D_K\subseteq\mathscr L_K\) under the stated determinant class assumption.

## Current assessment

[Selected decision](#decision-reviewed-coset-cancellation)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T16:51 |
| status | open |
| reason | The order comparisons with a possibly nonnormal stabilizer, the support tests and the matrix consequences require independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Termination by decreasing common cosets, invertibility and logarithms of a sum of fractions, the two by two estimate and bordered diagonal matrices. |
| argument | [Argument](#argument) | Direct elimination in the right group module, mixed row comparisons for the last matrix, cancellation of both pivot costs and passage to relative inverses. |
| dependency | [C1425](Yin_C_A1425_v1.md#decision-reviewed-ordered-cosets) | Ordered coset scalar comparison, deletion for bounded Fourier supports and row multiplier estimates for the logarithmic ring. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#decision-reviewed-subgroup-division-criterion) | Actual inclusions of subgroup algebras and preservation of ranks and spectral laws. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Ordinary logarithm under block elimination with logarithmic units. |
| dependency | [HS07, U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic ring, inverse criterion and multiplicativity for the summed traces. |
| dependency | [C1420](Yin_C_A1420_v1.md#decision-reviewed-abelian-blocks) | Equal-rank submatrix comparison and formulas for supports and relative inverses. |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Passage of determinant class to logarithmic membership in the regular closure. |
| support | [C1423](Yin_C_A1423_v1.md#decision-reviewed-support-intersections) | Earlier comparison by a bordered matrix with individual leading monomials. |

### Decision reviewed-coset-cancellation

| Field | Value |
| --- | --- |
| date | 2026-12-23T16:54 |
| status | proved |
| reason | I accept the proof after R1402. Normalizing the last row alone preserves every required level comparison, and the final two scalar pivot costs cancel in the two by two formula. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Termination by decreasing common cosets, invertibility and logarithms of a sum of fractions, the two by two estimate and bordered diagonal matrices. |
| argument | [Argument](#argument) | Direct elimination in the right group module, mixed row comparisons for the last matrix, cancellation of both pivot costs and passage to relative inverses. |
| dependency | [C1425](Yin_C_A1425_v1.md#decision-reviewed-ordered-cosets) | Ordered coset scalar comparison, deletion for bounded Fourier supports and row multiplier estimates for the logarithmic ring. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#decision-reviewed-subgroup-division-criterion) | Actual inclusions of subgroup algebras and preservation of ranks and spectral laws. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Ordinary logarithm under block elimination with logarithmic units. |
| dependency | [HS07, U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic ring, inverse criterion and multiplicativity for the summed traces. |
| dependency | [C1420](Yin_C_A1420_v1.md#decision-reviewed-abelian-blocks) | Equal-rank submatrix comparison and formulas for supports and relative inverses. |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Passage of determinant class to logarithmic membership in the regular closure. |
| support | [C1423](Yin_C_A1423_v1.md#decision-reviewed-support-intersections) | Earlier comparison by a bordered matrix with individual leading monomials. |
| review | [R1402](../audits/reviews/Yin_R_A1402_v1.md#finding) | Independent inspection of the full statement and proof, the nonnormal subgroup case and all matrix and sign consequences. |

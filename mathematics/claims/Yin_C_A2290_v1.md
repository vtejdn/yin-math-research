---
author: Yin
---

# Waiting for a projection in a rational Fourier series

On 29 December 2026 UTC a delegated strategy researcher for Yin found the bound from two Hankel matrices and the two oracle thresholds in finite presentations.
I extended the bound to square-integrable inputs and partial rank, and obtained the variational formula for errors and its applications.
This is a project deduction on [S49](../strategies/Yin_S_A0049.md#route), [S3](../strategies/Yin_S_A0003.md#route) and [S10](../strategies/Yin_S_A0010.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) and the three rank questions below.

## Statement

### Two Hankel matrices

Let \(M\) be a von Neumann algebra with a faithful normal tracial state \(\tau\).
Use \(N=M\bar\otimes L^\infty(\mathbb T)\) with central circle coordinate \(z\) and Haar measure, and \(\mathrm t\) for the corresponding traces, summed on matrix diagonals.
Use left supports \(\operatorname{lp}\) and write \(\mathscr R\) for the star-regular closure of \(M[z,z^{-1}]\) in the affiliated ring of \(N\).
In particular, coefficients may be arbitrary members of \(M\).

Take an \(a\)-by-\(b\) matrix \(X=\sum_{k\in\mathbb Z}X_k z^k\) in trace \(L^2\).
Use the Hankel matrices
\[
             H_\pm=(X_{\pm(i+j+1)})_{i,j\ge0},
\]
and let \(d_\pm\) be the supremum of the \(M\)-ranks of their finite rectangles, allowing infinity.
These ranks use the affiliated matrices over \(M\).
Both numbers are finite when \(X\) has entries in \(\mathscr R\).
For a bounded \(X\) over a factor \(M\), finiteness of both also suffices for membership.

Take projections \(P_j\uparrow Q\) over \(M\) in size \(a\), starting with \(j=0\).
If \(\operatorname{lp}X_k\le P_{|k|}\) for all integers \(k\), then with \(E=\operatorname{lp}X\) over \(N\)
\[
 \boxed{\quad
 \sum_{j\ge0}(\mathrm t E-\mathrm t P_j)_+
 \ \le\ \sum_{j\ge0}\mathrm t(E\wedge(1-P_j))
 \ \le\ d_++d_- .\quad}                                             \tag{1}
\]
For \(E=Q\) both inequalities can be equalities simultaneously, with a square bounded \(X\) satisfying \(XX^*=X^*X=Q\).
Thus the exact test, asking for such support \(E=Q\) with the coefficient restrictions and \(X\) square-integrable over \(\mathscr R\), is equivalent for a factor to
\[
                        \sum_{j\ge0}\mathrm t(Q-P_j)<\infty .         \tag{2}
\]
For general \(M\) use the same sum on every central projection \(e\in M\), replacing its terms by \(\mathrm t(e(Q-P_j))\) and requiring a bound \(K\tau(e)\) with a single \(K<\infty\).

An analogous bound for a single affiliated linear system without a convergence assumption is given in [(8)](#a-finite-system-without-convergence-of-the-series).

### Paying for errors

More generally take any positive contractions \(Y_j\le Q\) in the same matrix algebra over \(M\), with no commutation required.
For a rectangular contraction \(X\) over \(N\) with \(\operatorname{lp}X=Q\), define
\[
 \begin{split}
 D(X)&=\sum_{k\in\mathbb Z}|k|\,\|X_k\|_2^2,\\
 B(X)&=\sum_{j\ge0}\sum_{|k|\le j}\|Y_j^{1/2}X_k\|_2^2,\\
 A(X)&=\mathrm t\big(XX^*-Q-\log_Q(XX^*)\big).
 \end{split}
\]
The logarithm is taken in the \(Q\) corner.
All three costs are nonnegative, with \(D(X)\le d_++d_-\).
There is an exact minimum
\[
 \boxed{\quad
 \min_X\big(A(X)+D(X)+B(X)\big)
             =\sup_{m\ge0}\mathrm t\log_Q\left(Q+\sum_{j=0}^m Y_j\right).
       \quad}                                                        \tag{3}
\]
The value is unchanged by requiring entries in \(\mathscr R\), by allowing arbitrary larger finite tracial coefficient algebras with trace-preserving inclusions, or by replacing \(D(X)\) by \(d_++d_-\).
The number of columns may be chosen freely.
When the right side is finite, a constant square minimizer exists in \(M\).

For \(Y_j=Q-P_j\), \(B(X)=0\) means exactly the coefficient restriction in (1).
The test allowing errors asks for a contraction with \(\operatorname{lp}X=Q\), entries in \(\mathscr R\), finite \(B(X)\) and finite logarithm in \(A(X)\).
It is equivalent to
\[
              \sum_{n\ge0}\log(1+n)\,\mathrm t(P_n-P_{n-1})<\infty,
                  \qquad P_{-1}=0 .                                  \tag{4}
\]
Thus (2) measures the first moment of the first available index, while (4) only needs a logarithmic moment.
For instance in a diffuse probability algebra one can use disjoint increments of masses \(1/(n(n+1))\) at \(n\ge1\).
Then (4) holds while (1) precludes the exact test even in any extension.

### Integral matrices

For an integral square group matrix \(T\) on any discrete group \(J\), take the \(d_i\) of [C2212 (3)](Yin_C_A2212_v1.md#recovering-a-matrix-by-scalar-tests).
Thus \(d_i\) is the last diagonal entry of the kernel projection of
\[
 \begin{pmatrix} T^*&I&-E_i\\0&T&0\end{pmatrix},
\]
where \(E_i\) consists of the first \(i\) coordinate columns.
Take \(M=\mathcal N(J),\ Q=1\) and \(Y_j=(1-d_i)^{j+1}\) in (3).
The **sum of the minima** over \(i\) is exactly
\[
         \mathrm t\log(I+T^*T)-2\mathcal P_J(T)+\mathrm t(\pi_{\ker T})\log2 . \tag{5}
\]
Here \(\mathcal P\) omits zero.
Each minimum is attained by the constant last row of the corresponding kernel projection, even if the value is infinite.
Thus individual finiteness or uniform boundedness of these costs at fixed size and bounded coefficient sum tests the corresponding assertion of A0006.
This remains true with the enlarged class of competing operators in (3).

### Schedules for translates

Take the three scopes of [C2212 (4)](Yin_C_A2212_v1.md#stopped-shifts).

| Assertion | Test bases \(J\) |
| --- | --- |
| [A0004](../tasks/Yin_T_A0004_v2.md#contract) | The universal finitely presented torsion-free \(U\) of C2201 |
| [A0001](../tasks/Yin_T_A0001_v1.md#contract), equivalently universal complete deletion in [A0003](../tasks/Yin_T_A0003_v3.md#contract) | All finitely generated torsion-free groups |
| [A0002](../tasks/Yin_T_A0002_v2.md#contract) | All finitely generated torsion-free amenable groups |

Use scalar projections \(p\) in the rational-coefficient star-regular closure of the group ring and an infinite-order \(t\in J\) such that the translates \(t^i p t^{-i}\) commute pairwise.
For \(m\ge0\) put \(Q_m=\bigvee_{0\le i<m}t^i p t^{-i}\) and \(Q=\bigvee_m Q_m\).
Use \(P_n=Q_{r(n)}\) with a nondecreasing unbounded function \(r:\mathbb N_0\to\mathbb N_0\), called a schedule.
Allow a trace-preserving inclusion of \(\mathcal N(J)\) in any finite factor \(M\).

Each assertion is equivalent to existence **on every such input** of some computable schedule admitting the exact test, and also to the same statement for the test allowing errors.
The equivalences persist on restricting to \(Q=1\).

More precisely, under failure in any row, prescribe a partial function \(l\mapsto j_l\) on the nonnegative integers with nonnegative integer values.
In the first row require that the graph have computably enumerable complement.
There is one input on which, for every oracle \(W\), the following are equivalent.

* \(W\) computes some schedule passing the exact test.
* \(W\) computes some schedule passing the test allowing errors.
* \(W\) computes a total function bounding \(j_l\) on its domain.

Only the schedule has to be computable in the indicated oracle.
All auxiliary coefficients are free of effectiveness restrictions.
For a total function the input can have \(Q=1\).
In particular, under failure of A0004 one can require exactly the oracles computing \(0''\) for the partial example, and exactly those computing \(0'\) in a total example with \(Q=1\).
Here \(0'\) is the halting set and \(0''\) its Turing jump.
These obstructions concern the coefficient restrictions or their cost, separately from membership of \(Q\) in group regular closures as tested in [C2213](Yin_C_A2213_v1.md#decision-reviewed-centralizer-support).

## Argument

### Crossing ranks for square-integrable inputs

For bounded inputs the assertions about \(\mathscr R\) and Hankel ranks are [C406](Yin_C_A0406_v1.md#the-two-crossing-directions) with one generator acting trivially.
One crossing runs from strictly negative to nonnegative heights, the other in reverse, with the appropriate translation of the cut.
For bounded maps the rank of the whole crossing is the supremum for finite rectangles.
Indeed first exhaust the input by finite sets, taking the increasing closed spans of their images, and use the same argument for the adjoint to exhaust the output.
A bounded contraction \(X\) has crossing blocks of norm at most one.
The sum of their squared trace Hilbert norms is \(D(X)\) by counting the number of occurrences of each \(X_k\), giving \(D(X)\le d_++d_-\).

For square-integrable \(X\) over \(\mathscr R\), use the orthogonal graph projection \(G\) in the same criterion.
Write \(\Pi\) for either height half-space projection acting on each block.
The image closure of \([\Pi,G]\) has finite \(M\)-rank, bounded on each central cut \(e\) by \(K\tau(e)\) in scalar dimension.
For a vector \(f\) supported on finitely many heights on the opposite side, with bounded \(M\)-entries, \(Xf\) lies in \(L^2\).
Consequently
\[
            (1-G)(0,\Pi X f)=[\Pi,G](f,X f).
\]
The bounded map \(w\mapsto(1-G)(0,w)\) is injective by the graph property.
On the closed right \(M\)-span of all \(\Pi X f\) it embeds that span isometrically by its polar part into the image closure of the commutator.
Compressing to finitely many output heights cannot raise dimension.
The resulting finite rectangle has exactly the rank read from the closure of its values on bounded columns.
Indeed its entries are in \(L^2(M)\), and a bounded projection annihilates those values exactly when it annihilates every column of the affiliated matrix.
This proves the required uniform bounds for the rectangles.

### Injectivity from both directions

Put \(R_j=E\wedge(1-P_j)\).
For any finite \(m\) take columns \(y_j\in R_j N^a\), \(0\le j\le m\).
Consider the two systems
\[
 K_i(y)=\sum_{j=0}^m X_{i+j+1}^*y_j=0,\qquad
 L_i(y)=\sum_{j=0}^m X_{-i-j-1}^* z^{2j}y_j=0,\qquad i\ge0.            \tag{6}
\]
On every finite list the ranks over \(N\) cost at most \(d_++d_-\).
The individual systems use the adjoints of rectangles after trace-preserving inclusion, with a diagonal unitary in the second.
It suffices to show injectivity on bounded columns.
Indeed a nonzero common kernel projection would have a nonzero bounded column, and the dimensions of the finite kernels decrease to the common kernel dimension.

For \(|k|\le j\) we have \(X_k^*y_j=0\).
Thus
\[
        X^*\sum_{j=0}^m z^j y_j
            =\sum_{i\ge0}\big(z^{-i-1}K_i(y)+z^{i+1}L_i(y)\big)=0 .
\]
This is an \(L^2\) identity by grouping finitely many shifted Fourier tails times bounded columns.
The sum on the left after \(X^*\) belongs to \(E N^a\), so \(\sum z^j y_j=0\).
For \(m=0\) this suffices.
Otherwise put \(v_{-1}=v_m=0\) and \(v_j=\sum_{l>j} z^{l-1-j} y_l\) for \(0\le j<m\).
Then \(v_j\in R_j N^a\) by nesting and \(y_j=v_{j-1}-z v_j\).
It follows from (6) that
\[
               K_{i+1}(v)=zK_i(v),\qquad L_{i+1}(v)=z^{-1}L_i(v).
\]
Each sequence is square summable in trace norm of order two by Parseval and boundedness of the finitely many \(v_j\).
The equal norms force both sequences to vanish.
Inducting on \(m\) gives \(v=0\), hence \(y=0\).
This gives the upper bound in (1), and the lower bound is the dimension inequality for intersection.
The proof also works on every central cut with its inherited trace.

To attain both bounds use
\[
                   X=\sum_{n\ge0}(P_n-P_{n-1})z^n .
\]
The orthogonal increments give a bounded partial isometry with both supports \(Q\), with the required coefficients.
Here \(H_-=0\) and \(H_+H_+^*=\operatorname{diag}(Q-P_j)_{j\ge0}\).
This proves (2) and the uniform central version by C406.

### Optimizing the error

Set \(S_m=Q+\sum_{j=0}^m Y_j\).
All logarithms in this calculation are in the \(Q\) corner.
Since \(Y_j\le Q\) and \(QX_k=X_k\),
\[
 \sum_{j=0}^m\mathrm t(Y_j XX^*)
   =\sum_{j=0}^m\sum_k\|Y_j^{1/2}X_k\|_2^2
   \le B(X)+D(X).
\]
For a fixed \(k\) there are only \(|k|\) possible indices \(0\le j<|k|\).
If the negative logarithmic integral of \(XX^*\) is finite, apply [multiplicativity](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) to \(Z=S_m^{1/2}XX^*S_m^{1/2}\).
Then
\[
  A(X)+D(X)+B(X)
       \ge\mathrm t\log S_m+\mathrm t(Z-Q-\log Z)
       \ge\mathrm t\log S_m .
\]
When the negative logarithmic integral is infinite this bound is immediate.

Suppose the supremum on the right of (3) is finite, equal to \(c\).
The positive contractions \(W_m=S_m^{-1}\) decrease to a strong limit \(W\) in the corner.
For \(f_L(x)=\min(L,-\log x)\) on \([0,1]\), with \(f_L(0)=L\), continuous functional calculus on bounded sets gives
\(\mathrm t f_L(W)=\lim_m\mathrm t f_L(W_m)\le c\).
Indeed approximate by polynomials and use normality of the trace on bounded strongly convergent sequences.
Letting \(L\) increase gives support \(Q\) and \(-\mathrm t\log W\le c\).
Use \(X=W^{1/2}\) independent of \(z\).
Then \(D(X)=d_+=d_-=0\) and
\[
             \mathrm t W+B(X)=\lim_m\mathrm t(S_m W)\le\mathrm t Q
\]
since \(W\le W_m\).
This gives the upper bound in (3).
The lower bound persists in every indicated extension and if the ranks replace the squared norm sum.
For infinite supremum all candidates have infinite cost.
This also covers the zero corner with zero cost when \(Q=0\).

For \(Y_j=Q-P_j\) the sum of these defects through index \(m\) equals \(\min(n,m+1)\) on \(P_n-P_{n-1}\).
This proves (4) by monotone convergence, using finite \(D(X)\) for bounded regular entries.
The zero error assertion follows from nesting and the term \(j=|k|\) for each \(k\).

For (5) each \(d_i\) is a positive injective contraction by C2212.
The partial geometric sums \(S_m\) increase spectrally to \(d_i^{-1}\), giving \(-\tau\log d_i\) in (3).
For the indicated row \(X\) we have \(XX^*=d_i\), and \(\tau(d_i)+B(X)=1\) by the same series.
Thus this row attains the minimum.
The identity is now [C2212 (3)](Yin_C_A2212_v1.md#recovering-a-matrix-by-scalar-tests), and the other terms besides \(-2\mathcal P_J(T)\) are uniformly bounded at the stated complexity since the operator norm is at most the coefficient sum.

### First available translates

When the rank assertion holds, \(p\) must be zero or one by [C2212](Yin_C_A2212_v1.md#entropy-without-an-injective-defect), including the scalar amenable case.
Thus \(r(n)=n\) suffices.
One may always use a factor containing the given group algebra, for instance the group algebra in the regular representation, weakly closed, of \(J*\mathbb Z\) when \(J\) contains \(t\).
Indeed each nonidentity element has infinitely many conjugates by free product normal form.
To see this after cyclic reduction, use powers in the opposite factor on a word in one factor.
On a cyclically reduced word of length at least two use distinct powers of an infinite-order element in the factor opposite the first letter.
They give different initial syllables and one can omit the single possible cancellation with the last letter.
Central square-summable coefficients therefore vanish off the identity.

Under failure use the [selection and periods of C2196](Yin_C_A2196_v1.md#selecting-periods) in the first two rows, with [the embedding in C2201](Yin_C_A2201_v1.md#choosing-the-periods-and-the-computations) for the first row.
For the third row use [C2202 (5)](Yin_C_A2202_v1.md#selecting-periods-by-a-finite-expression).
As in [C2212](Yin_C_A2212_v1.md#entropy-without-an-injective-defect), the selected sites give a single rational regular projection \(p_0\).
On disjoint invariant sectors \(F_l C\) of traces \(w_l=c_0\,2^{-l-2}\), with \(c_0=1,1,1/4\) respectively, the translates of the selected site partition the sector once every \(N_l=2^{j_l+2}\) steps.
The translates are periodic, so all commute.
The unselected sectors contribute nothing.
In the first two rows the code of [C2196 (4)](Yin_C_A2196_v1.md#selecting-periods) uses exactly the graph condition in the statement, with no totality requirement.
The third permits an arbitrary graph at this stage.
For a partial graph take \(p=p_0\).
For a total one add \(1-FC\) to \(p_0\) as in C2212 to get \(Q=1\).
Thus for \(m\ge1\)
\[
       \mathrm t(Q-Q_m)=
                \sum_{l\in\operatorname{dom} j}w_l(1-m/N_l)_+ .       \tag{7}
\]
At zero the left side is at least the displayed sum.

If \(f\) bounds the partial function, take \(r(n)\) equal to the maximum of \(n+1\) and all numbers \(2^{f(l)+2}\) with \(l<n\).
Then (7) gives \(\mathrm t(Q-P_n)\le 2^{-n-1}\), so (2) holds.
The exact witness also passes the test allowing errors by its partial isometry property.

Conversely, if the latter test passes, choose a positive integer \(H\) larger than the sum in (4).
For each \(n\),
\[
                  \log(2+n)\,\mathrm t(Q-P_n)<H .
\]
At \(n=2^{H\,2^{l+7}}\) this forces \(r(n)\ge N_l/2\) on every selected row by (7), since otherwise the defect would exceed \(2^{-l-5}\).
As \(N_l/2\ge j_l\), this supplies a total bound computable from \(r\).
The constant \(H\) can be fixed for that schedule.
No uniform recovery of \(H\) is needed.

For the total example take \(j_l=0\) when program \(l\) never halts on input \(l\), and \(m+1\) if its first halt is at time \(m\).
The graph has enumerable complement since incorrect zero answers are detected by halting and every positive answer can be checked in finite time.
Any total bound decides the halting set by bounded simulation and \(0'\) computes the function.
This proves all three equivalences even with \(Q=1\).

For the first row with a partial graph take just the even rows of [C2201](Yin_C_A2201_v1.md#choosing-the-periods-and-the-computations).
At \(l=2h\) the selected value exists exactly for a halting computation of oracle program \(h\) on input \(h\) with oracle \(0'\), and is at least its halting time.
The coded transcript makes the complement enumerable as in that proof.
A total bound first computes \(0'\) by using oracle programs that ignore input and oracle and perform at least one step per simulated ordinary step.
With \(0'\) now available it decides \(0''\) by bounded oracle simulation.
Conversely \(0''\) decides which rows are selected and can then find their values by \(0'\), filling zero elsewhere.
This proves the last threshold.
It does not settle the rank assertions or the determinant questions.

### A finite system without convergence of the series

In the same notation the following version applies even to unbounded coefficients without a Fourier series.
Take affiliated matrices over \(M\) with \(A\) square of size \(d\), \(1-A\) an affiliated unit, \(\operatorname{lp}(C(1-A)^{-1}B)=Q\), and \(\operatorname{lp}(C A^j B)\le P_j\) for all \(j\ge0\).
Then
\[
                        \mathrm t Q+\sum_{j\ge0}\mathrm t(Q-P_j)\le d . \tag{8}
\]
Indeed use the right modules over the affiliated ring and let \(W_j\) be the sum of the images of \(A^i B\) for \(0\le i<j\).
These finite sums are images of finite matrices, with dimension given by their range projections by polar decomposition and relative inversion.
The module \((1-A)^{-1}W_{j+1}\) contains \(W_j\), since \((1-A)W_j\subseteq W_{j+1}\), and contains \((1-A)^{-1}\operatorname{im} B\).
Now \((Q-P_{j-1})C\) kills \(W_j\) and on the larger module its image has dimension \(\mathrm t(Q-P_{j-1})\), using \(P_{-1}=0\).
The difference \(\dim W_{j+1}-\dim W_j\) bounds this from above by rank and nullity.
Summation proves (8).

## Current assessment

[Selected decision](#decision-reviewed-projection-delays)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T08:21 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two Hankel ranks, exact and approximate support tests, integral costs, schedules and the affiliated system in (8) below. |
| argument | [Argument](#argument) | Graph projection, two adjoint systems, determinant minimization and the period constructions. |
| dependency | [C406](Yin_C_A0406_v1.md#decision-reviewed-hankel-crossings) | Two crossings and the graph criterion for the cyclic action. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic multiplication in a finite corner. |
| dependency | [C2212](Yin_C_A2212_v1.md#decision-reviewed-loss-entropy) | Last diagonal test, reduction under integral rank and the three scopes of the periodic construction. |
| dependency | [C2196](Yin_C_A2196_v1.md#decision-reviewed-ineffective-decay) | Finite expression for selected periodic sites and the allowed graphs. |
| dependency | [C2201](Yin_C_A2201_v1.md#decision-reviewed-central-windows) | Universal group embedding and the oracle transcript graph. |
| dependency | [C2202](Yin_C_A2202_v1.md#decision-reviewed-amenable-periods) | Amenable construction and its common corner. |
| support | [C2213](Yin_C_A2213_v1.md#decision-reviewed-centralizer-support) | Earlier obstruction to regularity of the support itself. |

### Decision reviewed-projection-delays

| Field | Value |
| --- | --- |
| date | 2026-12-29T08:28 |
| status | proved |
| reason | The two adjoint recurrences give injectivity on every finite list of missing directions. The positive inverse limit attains the logarithmic minimum even without commutation. R2258 verifies the partial rank and error estimates, both oracle thresholds and all three group applications. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two Hankel ranks, exact and approximate support tests, integral costs, schedules and the affiliated system in (8) below. |
| argument | [Argument](#argument) | Graph projection, two adjoint systems, determinant minimization and the period constructions. |
| dependency | [C406](Yin_C_A0406_v1.md#decision-reviewed-hankel-crossings) | Two crossings and the graph criterion for the cyclic action. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic multiplication in a finite corner. |
| dependency | [C2212](Yin_C_A2212_v1.md#decision-reviewed-loss-entropy) | Last diagonal test, reduction under integral rank and the three scopes of the periodic construction. |
| dependency | [C2196](Yin_C_A2196_v1.md#decision-reviewed-ineffective-decay) | Finite expression for selected periodic sites and the allowed graphs. |
| dependency | [C2201](Yin_C_A2201_v1.md#decision-reviewed-central-windows) | Universal group embedding and the oracle transcript graph. |
| dependency | [C2202](Yin_C_A2202_v1.md#decision-reviewed-amenable-periods) | Amenable construction and its common corner. |
| support | [C2213](Yin_C_A2213_v1.md#decision-reviewed-centralizer-support) | Earlier obstruction to regularity of the support itself. |
| review | [R2258](../audits/reviews/Yin_R_A2258_v1.md#finding) | Independent verification of the full statement and argument including (8), the two crossing tests and the interfaces for the integral and periodic constructions. |

---
author: Yin
---

# A logarithmic bound for subspaces transported with different internal actions

For [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md), an internal action can depend on the position it acts on.
The comparison below only measures how far a move sends a subspace outside its assigned target.
A small number of failures of an integer height relation gives a linear error in logarithmic depth proportional to their mass.
This differs from [C2240](Yin_C_A2240_v1.md#shifts), which uses exact agreement of finitely many moments and compares after a shift.

## Statement

### Hypotheses and logarithmic comparison

Use a finite von Neumann algebra \(M\) with faithful normal trace \(\tau\) of mass one, unitaries \(s_i\) for finitely many letters, and pairwise orthogonal projections \(q_a\) indexed by a finite set.
Write
\[
        q=\sum_a q_a,\qquad b=\tau(q)>0,\qquad
                   \|x\|_2^2=\tau(x^*x).
\]
Choose a permutation \(\sigma_i\) of the index set for each letter.
Suppose
\[
           \sum_a \|(1-q_{\sigma_i(a)})s_i q_a\|_2^2
                         \le b\epsilon^2                               \tag{1}
\]
for every \(i\), with \(\epsilon\ge0\).
The \(q_a\) need not have equal traces.
Assign integer heights \(h_i\) to the letters and \(t_a\) to the indices, and suppose for every \(i\) that
\[
            \sum_{a:\ t_{\sigma_i(a)}-t_a\ne h_i}\tau(q_a)
                            \le b\eta                                 \tag{2}
\]
for some \(\eta\ge0\).

Fix any finite rectangular complex word matrix \(Y\) on the letters and their inverses, with \(n\ge1\) columns.
Give each word the sum of the signed heights, using opposite signs on inverse letters.
Use the chosen formal presentation before evaluation and denote its least or its greatest height part by \(Y_*\).
Take \(Y_*=0\) for an empty presentation.
Evaluate at the unitaries \(s_i\), and set
\[
 \begin{split}
   f_T(x)&=\tfrac12\log(x^2+e^{-2T}),\qquad T\ge0,\\
   J_{q,T}(X)&=\mathrm t\big((I_n\otimes q) f_T(|X|)\big),
 \end{split}
\]
where \(\mathrm t\) sums \(\tau\) over the matrix diagonals.
This weights the actual spectral projections of the full operator by \(q\), even if \(q\) does not reduce it.
The value at zero is \(-T\).

For a constant \(C_Y\) depending only on the presented matrix, for all \(T\ge0\),
\[
             J_{q,T}(Y)\ \ge\ J_{q,T}(Y_*)-
                         C_Y b\big(e^T\epsilon+(1+T)\eta\big).          \tag{3}
\]
The bound does not require common internal unitaries, a lower bound for \(b\), or any relation among the permutations.

### An obstruction and an application

Every word of length \(l\) evaluating to the identity with nonzero assigned height satisfies
\[
                              1\le l\eta+l^2\epsilon^2 .               \tag{4}
\]
Thus for fixed unitaries and fixed heights, if one has systems with \(\epsilon,\eta\to0\) then the heights give a homomorphism of their generated group to \(\mathbb Z\).

In the cycle and neighboring transposition setting of [C2661](Yin_C_A2661_v1.md#statement), use only (1) with \(d\) projections of trace \(b/d\), and call the two unitaries \(s,t\).
For \(s\) take the cycle \((1\,2\,\cdots\,d)\) and for \(t\) take \((1\,2)\).
Set \(h_s=1,\ h_t=0\).
Suppose \(Y\) is scalar and one of its extreme parts is a single word with coefficient of modulus at least one.
For instance one may take any signed trinomial on \(1,s,t\).
For \(T>0\),
\[
        \int_0^T \tau\big(q\mathbf1_{[0,e^{-v}]}(|Y|)\big)\,dv
              \le C'_Y b\big(1+e^T\epsilon+T/d\big).                 \tag{5}
\]
This includes the entire zero mass.
In particular the weighted truncated negative logarithm omitting zero stays bounded at \(\epsilon\le e^{-T},\ d\ge T\).
In the general tracial setting growth of order \(T/d\) can occur even for a single binomial, unitaries of infinite order and perfect transport.
This last example does not require a regular group trace on those unitaries.

## Argument

### Approximation in the corner

For each \(i\) put
\[
    B_i=\sum_a q_{\sigma_i(a)}s_i q_a,\qquad
    A_i=\sum_{a:\ t_{\sigma_i(a)}-t_a=h_i} q_{\sigma_i(a)}s_i q_a .
\]
These are contractions in \(qMq\) by orthogonality of their source and target blocks.
Interpret an inverse in a word on these contractions as the adjoint, and an empty word as the unit \(q\) of the corner.
For \(s_i\) and its inverse we have
\[
         \|s_i q-B_i\|_2^2=\|s_i^*q-B_i^*\|_2^2
                    = b-\|B_i\|_2^2\le b\epsilon^2 .                  \tag{6}
\]
Indeed the kept blocks are orthogonal in the trace Hilbert space, and the adjoint keeps the reverse blocks with unchanged squared norms.
Also \(B_i-A_i\) and its adjoint have rank at most \(b\eta\) by their support on the specified source projections and polar decomposition.
Throughout, rank means trace of the range projection, with sums on matrix diagonals.

By telescoping from the right, for a word \(w\) of length \(l\),
\[
        \|w(s)q-w(B)\|_2\le l\sqrt b\,\epsilon,\qquad
               \operatorname{rk}(w(B)-w(A))\le l b\eta .             \tag{7}
\]
All surrounding factors are contractions in the first estimate.
The second uses subadditivity of rank and the rank bound on either factor of a product.
The same estimates hold for the adjoint word.

For either \(X=Y\) or \(X=Y_*\) let \(Q_1,Q_2\) be the diagonal copies of \(q\) on the input and output.
The first estimate in (7) for each term and its adjoint gives
\[
    \|X(s)Q_1-X(B)\|_2+\|Q_2X(s)-X(B)\|_2\le C_Y\sqrt b\,\epsilon ,
\]
now using summed squared norms.
Thus
\[
         \widehat X=X(B)+(I-Q_2)X(s)(I-Q_1)
\]
differs from \(X(s)\) by at most \(C_Y\sqrt b\,\epsilon\) in this norm, changing the constant as needed.

For selfadjoint \(D,E\), a scalar Lipschitz function \(f\) on their spectral interval satisfies
\[
                      \|f(D)-f(E)\|_2\le\operatorname{Lip}(f)\|D-E\|_2.
\]
To see this first use finite spectral decompositions with projections \(p_j,r_k\).
Both squared norms are sums of squared scalar differences against the same nonnegative weights \(\mathrm t(p_jr_k)\).
Approximate each selfadjoint operator in norm by rounding its spectrum, preserving convergence of the continuous functions.
Apply this to the selfadjoint dilations with off-diagonal entries \(X,X^*\), using the even function \(f_T\), of Lipschitz constant at most \(e^T\).
The input diagonal of its value on the dilation is \(f_T(|X|)\).
By trace Cauchy–Schwarz against \(Q_1\) of squared norm \(nb\), we obtain
\[
   \left|J_{q,T}(X(s))-\mathrm t_q f_T(|X(B)|)\right|
                      \le C_Y b e^T\epsilon .                         \tag{8}
\]
Here \(\mathrm t_q\) sums the original trace restricted to the corner without division by \(b\).
Indeed \(\widehat X\) is block diagonal for the chosen input and output projections.

In the corner, changing \(B\) to \(A\) in \(X\) costs at most \(C_Y b\eta\) in rank by (7), adding over entries.
If two bounded matrices differ by rank at most \(r\), their counts of singular values above any threshold differ by at most \(r\).
Intersect the first upper spectral space with the kernel of the difference, losing dimension at most \(r\).
The intersection projects injectively onto the other upper space by the strict norm inequality there.
Exchange the roles for the other direction.
All the present norms are bounded by the sum of the absolute coefficients of the presentation, enlarged to at least one.
The variation of \(f_T\) on this positive spectral interval including zero is at most \(T+C_Y\).
Integrating the count estimate therefore gives
\[
    \left|\mathrm t_q f_T(|X(B)|)-\mathrm t_q f_T(|X(A)|)\right|
                      \le C_Y b(1+T)\eta .                            \tag{9}
\]

### The comparison in the circle variable

For \(|z|=1\) set \(D_z=\sum_a z^{t_a}q_a\).
Then \(D_z A_i D_z^*=z^{h_i}A_i\), and the opposite exponent applies to the adjoint.
Thus the Laurent matrix obtained from \(Y(A)\) by attaching the powers for the assigned heights is a unitary conjugate on the two matrix spaces.
For the least part multiply the whole matrix by the monomial subtracting the minimum, and for the greatest part first invert the circle variable and then subtract the new minimum.
This gives a polynomial matrix \(F(z)\) with value \(Y_*(A)\) at zero and the same singular laws as \(Y(A)\) on the circle.

The function
\[
             \tfrac12\mathrm t_q\log(F(z)^*F(z)+e^{-2T} I)
\]
is subharmonic by the [trace calculation of C468](Yin_C_A0468_v1.md#a-local-logarithmic-comparison).
Indeed the nonzero singular laws on the two sides agree by polar decomposition, with any difference of zero masses constant.
After scaling \(F\) by \(e^T\) use the output side and differentiate as there.
The mixed derivative is half the trace of the product of \((I+LL^*)^{-1}\) and \(L'(I+L^*L)^{-1}(L')^*\) with \(L=e^T F\), hence nonnegative.
The circle mean bounds the value at zero from above.
Together with (8) and (9) in the two directions this proves (3).

### Nonzero heights and the cycle test

Suppose \(w(s)=1\) for a word of length \(l\) with nonzero assigned height.
Starting on \(q\), apply the factors in \(w(A)\) from right to left.
At each step require the difference between the corresponding \(B\) and \(A\) moves to vanish on the current vector.
Each condition costs rank at most \(b\eta\) by the bound on that difference.
The common solution in the initial space has projection \(p\le q\) with \(\tau(p)\ge b-l b\eta\).
It decomposes over the starting blocks \(q_a\), since each preceding product, followed by the omitted move, sends distinct starting blocks into mutually orthogonal final blocks or to zero.
This argument includes adjoints, which reverse the partial permutations.

Now \(w(B)p=w(A)p\), and every surviving path in \(w(A)\) ends at a height different from its starting height.
Consequently
\[
                 \tau(p)\le\|p-w(A)p\|_2^2
                      =\|(w(s)q-w(B))p\|_2^2\le l^2 b\epsilon^2 .
\]
This proves (4).
If the two errors tend to zero every relation has height zero, proving the character assertion.

On the cycle take \(t_1=t_2=0\) and \(t_a=a-2\) for \(a>2\).
The swap respects its assigned height and the cycle fails only at positions one and \(d\), so use \(\eta=2/d\).
In the scalar situation of (5), \(J_{q,T}(Y_*)\ge0\).
The integral in (5) is the weighted mean of \(\min(T,\log^+(1/x))\) on the singular spectrum with value \(T\) at zero.
For \(0\le x\le\|Y\|\) this function is bounded above by \(-f_T(x)+C_Y\), since \(\sqrt{x^2+e^{-2T}}\le\sqrt2\max(x,e^{-T})\).
This gives (5) by (3).

For the size of the loss use normalized matrix trace of order \(d\) times two independent uniform interval coordinates \(x,y\in[1,2]\).
With the coordinate projections take
\[
              s=e^{i e^{-2T}x} P_{(1\,2\,\cdots\,d)},\qquad
              t=e^{iy}P_{(1\,2)}
\]
where \(P\) denotes a permutation matrix.
Both unitaries have infinite order and satisfy (1) with zero error.
For \(T\ge1\), on the constant vector of the cycle the matrix \(1-s\) has strictly positive singular value at most \(2e^{-2T}\le e^{-T}\).
This contributes \(T/d\) by itself, also with zero omitted.
The phase law here is chosen for the specified depth and is not the Haar law required for an infinite-order group element in regular trace.

## Current assessment

[Selected decision](#decision-reviewed-transport-heights)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T03:39 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A weighted regularized logarithmic comparison using approximate transfers with prescribed heights, obstruction by every relator, the cycle application and an example in a general finite tracial algebra. |
| argument | [Argument](#argument) | Approximation by projected contractions, trace Hilbert space and rank estimates, subharmonicity, decomposition of the error kernel by starting positions, and the two height defects. |
| dependency | [C468](Yin_C_A0468_v1.md#decision-reviewed-lamp-comparison) | Circle mean of the regularized trace logarithm for a rectangular polynomial matrix, with the derivative recalled here. |
| support | [C2240](Yin_C_A2240_v1.md#decision-reviewed-logarithm-shifts) | Earlier comparison at equal moments and a shifted scale. |
| support | [C2661](Yin_C_A2661_v1.md#decision-reviewed-unitary-transport) | The cycle and the neighboring transposition in exact transport. |

### Decision reviewed-transport-heights

| Field | Value |
| --- | --- |
| date | 2026-12-31T03:43 |
| status | proved |
| reason | R2645 verifies both error comparisons, the height argument, the exact relation cost and the bound through the indicated depth for signed trinomials. The example uses a depth-dependent phase law in a finite tracial algebra. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A weighted regularized logarithmic comparison using approximate transfers with prescribed heights, obstruction by every relator, the cycle application and an example in a general finite tracial algebra. |
| argument | [Argument](#argument) | Approximation by projected contractions, trace Hilbert space and rank estimates, subharmonicity, decomposition of the error kernel by starting positions, and the two height defects. |
| dependency | [C468](Yin_C_A0468_v1.md#decision-reviewed-lamp-comparison) | Circle mean of the regularized trace logarithm for a rectangular polynomial matrix, with the derivative recalled here. |
| support | [C2240](Yin_C_A2240_v1.md#decision-reviewed-logarithm-shifts) | Earlier comparison at equal moments and a shifted scale. |
| support | [C2661](Yin_C_A2661_v1.md#decision-reviewed-unitary-transport) | The cycle and the neighboring transposition in exact transport. |
| review | [R2645](../audits/reviews/Yin_R_A2645_v1.md#finding) | Independent full review of the two error parameters, all comparisons and the scope of the example. |

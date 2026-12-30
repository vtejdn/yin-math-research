---
author: Yin
---

# Boundary trajectories and the cost of the terminal observation

## Finding

At 2026-12-30T06:25 UTC an isolated agent for Yin independently checked the entire statement and argument of the uncommitted 2026-12-30T06:22 UTC version of [C2515 v1](../../claims/Yin_C_A2515_v1.md#statement).
The reviewer had no role in developing the proof and received the fixed claim, its declared mathematical inputs, the applicable rules and the review assignment.
No prior review, development discussion or author defense was consulted.
The statement follows at its stated scope, including the conditional gap and the obstruction to requiring (5) for every presentation.

### The compression and its two tests

With the summed trace, C755 gives \(2c-k\log 2\ge a(n_0-3m_0)\log 2>0\).
In C2210 the substitution \(A=B/h\) gives \(qD=q+T,\ qC=q-T\), hence \(T_0=-X\).
The scalar multiplier is unitary almost everywhere, and boundedness and injectivity of \(T\) exclude mass at both endpoints of the \(X\) interval.
The missing columns give the factor \((1-x^2)^2\sum_{j\ge0}x^{2j}=1-x^2\) on \(vv^*\), with the reversed factor on the other block.
The closure of the range of each defect block therefore has trace \(k\), even when the scalar factor approaches zero.
Its underlying singular value calculation uses \((1-x^2)\|v\|^2=1-x^{2m}\).
The unit singular values contribute zero logarithm after omitting the zero eigenvalues of the compression.
The remaining pair has product \((1-x^{2m})/4\), also for \(m=1\) and for \(x=0\).
The identity for \(I-X^2\) reduces integrability to that of \(\log T\) since \(q+T\) is bounded above and bounded away from zero.
This justifies domination and the infinite telescoping sum in (1).

Forward substitution uses the bounded inverse of \(q+T\).
The kernel is an admissible subspace for C676 because \(D_n\) is integral.
After division by \(q+T\) in each fiber the row Gram determinant and the squared trajectory norm both equal \(\sum_{j=0}^n x^{2j}\).
The restriction of \(E_n\) has singular value \((1+x)^n/(\sum_{j=0}^n x^{2j})^{1/2}\).
Its image is dense and its kernel is zero since \(I+X=2T(T+q)^{-1}\) is positive and injective.
For \(q>\|T\|\) the restriction norm is bounded by the stated power strictly below one.
The metric terms in (2) cancel, and \(\mathrm t\log(I+X)=k\log 2-2c-d_q\).
Thus the two instances of C676 (1) with errors cancel \(H(W_n)\) and give (3) without using a sign for \(H\).
The binomial change takes the shifted sum to \(y_{j+1}-y_j\), so eliminating \(y_n\) and reversing gives precisely the subdiagonal \(q+T\) and diagonal \(-2T\).
The diagonal is injective, giving both zero nullities, and integrating the logarithm of the absolute fiber determinant gives \(n\mathcal P(2T)\).
The loss counts transitions, so its increment on doubling \(n\) and its excess over two copies have the distinct values claimed.

### Affiliated graphs and the order of the bounds

On affiliated columns the graph equations determine every \(x_i\) from \(x_0\).
The distinct linear factors of \(f\) split its kernel algebraically by polynomial interpolation, and the terminal map is injective on that direct sum since the roots are nonzero.
The only kernel left consists of the independent lift freedoms.
For the tail starting at \(j\), the rank formula of C837 applied to the first coordinate therefore gives dimension \(\sum_{a=j}^{r-1}b_a'\) after removing those freedoms.
This computation uses the projection of the closed image and requires neither a bounded inverse for the lift nor orthogonal eigenspaces.
The first \(r-j\) coordinates recover the components by a fixed scalar Vandermonde inverse since \(n\ge r\).
The resulting scalar relation for \(x_n\) annihilates the corresponding solution projection on affiliated columns, hence also on Hilbert space by boundedness.
The estimate \(C_r\lambda_j^n\) is uniform in the graph and its labels for fixed \(r\).

Inside the kernel complement a smaller spectral mass through this threshold would force a nonzero intersection with the strictly higher spectral subspace, contradicting the norm estimate.
Writing \(t_j=(n2^j\log 2-\log C_r)_+\) and \(t_{-1}=0\), the integrated bound is
\[
 \sum_{j<r}(t_j-t_{j-1})\sum_{a=j}^{r-1}b_a'
       =\sum_{a<r} b_a't_a .
\]
The loss from the constant is at most \(l\log C_r\) by directness of the eigenspaces.
Each group coefficient contributes at most its absolute value to the trace norm, giving \(ns+l(1+\sum_i |f_i|)\) for the positive part bound in (4).

Taking the upper limit at fixed \(r\) removes both constants, including along dyadic lengths.
Conjugation preserves rank, and the eigenspace at \(\lambda_j\) lies in the kernel of \(Y^2-\lambda_{j+1}\), so C2296 (7) applies without the determinant sign.
The weighted error sums to \((2^r-1)\epsilon\).
For exact recursion one may let \(r\) grow with a common \(K\), whereas one strict uniform inequality at a single \(r\) gives the displayed positive gap.
The scalar maps in C769 cost zero and the graph rows cost at most \(n c_S(L)\).
C787 rules out a general finite rate on its fixed group.
Adjoining independent equations contributes exactly \(n\mathcal P(Q)\) by orthogonal direct sum, including the case \(-\infty\), so the lower bound on the enlarged system forces the stated finiteness by (4).
Zero padding preserves the positive singular values if a rectangular integral matrix is tested.
Finally C2292 uses normalized trace, giving \(J(T/q)=2c/k+\log q\) in the strict contraction case.

### Scope and sources

The cited project statements and the proof passages needed for these substitutions identify the inputs used.
I found no missing source for a substantive step in C2515.
I used the prior mathematical results at the scopes below without reauditing their full proofs or external sources.
This finding gives no unconditional estimate (5), transfer to unrestricted complex coefficients or completion of A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2515 statement](../../claims/Yin_C_A2515_v1.md#statement) | All hypotheses and conclusions, including trace conventions, both parameters and conditional uniformity. |
| [Finding](#finding) | [C2515 argument](../../claims/Yin_C_A2515_v1.md#argument) | Whole proof of (1)–(4), implications of (5), pencil comparison, rank error, cost and enlargement consequences and normalized input. |
| [Finding](#finding) | [C755](../../claims/Yin_C_A0755_v1.md#decision-reviewed-hyperbolic-examples) | Part 2, size, injectivity, group, parameters and summed logarithm in (1). |
| [Finding](#finding) | [C2210](../../claims/Yin_C_A2210_v1.md#decision-reviewed-logarithmic-crossing) | Equation (2), graph multiplier and projection for the rescaled input. |
| [Finding](#finding) | [C837](../../claims/Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Projected image rank in (1), graph systems and passage between affiliated columns and closed subspaces. |
| [Finding](#finding) | [C2296](../../claims/Yin_C_A2296_v1.md#decision-reviewed-dyadic-recursion) | Rank inequalities (7) for a general unit and the scope of the separate complex coefficient argument. |
| [Finding](#finding) | [C769](../../claims/Yin_C_A0769_v1.md#decision-reviewed-pencil-height) | Free scalar operations and the rectangular rate bound (1). |
| [Finding](#finding) | [C787](../../claims/Yin_C_A0787_v1.md#decision-reviewed-superlinear-loss) | Fixed torsion-free example (1) and incompatibility with a finite rate. |
| [Finding](#finding) | [C2292](../../claims/Yin_C_A2292_v1.md#decision-reviewed-finite-chains) | Normalization (8), necessary direction of (3) and scope of auxiliary witnesses. |
| [Finding](#finding) | [C676](../../claims/Yin_C_A0676_v1.md#decision-reviewed-heights) | Admissibility and the form of (1) for the two restrictions with errors. |
| [Finding](#finding) | [C2294](../../claims/Yin_C_A2294_v1.md#decision-reviewed-eigenvalue-heights) | Definitions of the pencil chain and the trajectory in (6) only. |

---
author: Yin
---

# Sharp logarithmic order on the whole Weyl division ring

[Thom and Wang](../audits/literature/TW26/readme.md#unaudited-discovery-overview) realize the commutator \(AB-BA=I\) and the quotient division ring of the first Weyl algebra in a rank completion.
We estimate the singular values in their dyadic model.
The two positive logarithms together attain precisely the order \(\log R\) up to cutoff \(R\) in [C1335](Yin_C_A1335_v1.md#tracial-algebras).
Even for an arbitrary nonzero element of the division ring the two tails of its logarithm are \(O(1/R)\).
No arithmetic hypothesis on its complex coefficients is needed.

I obtained the estimates on 23 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
A bound on the ordinary ranks of the polynomial differential operators does not by itself control small positive singular values.
We use an exponential change of the monomial weights to isolate one diagonal of maximal polynomial degree.

## Statement

Take the dyadic matrix tower \(M_n(\mathbb C)\), \(n=2^k\), \(k\ge0\), with inclusion \(X\mapsto\operatorname{diag}(X,X)\) and normalized traces.
Use its von Neumann algebra in the trace Hilbert space, with tracial state \(\tau\).
In the affiliated algebra let \(A,B\) be the limits of the [Thom–Wang matrices, arXiv v3, Theorem 3.2 and Theorem 5.2](../literature/pdf/TW26--arxiv-v3.pdf#page=5), with \(A\) from differentiation, \(B\) from multiplication by the variable.

They satisfy \(AB-BA=I\).
Write \(D\) for the division ring generated over \(\mathbb C\) by this pair **without adjoining adjoints**.
It is the quotient division ring of the first Weyl algebra.
For each nonzero \(x\in D\), as \(R\to\infty\),
\[
                \tau\mathbf1_{\{|\log |x||>R\}}=O_x(1/R).           \tag{1}
\]
Equivalently the two singular masses are counted below \(e^{-R}\) and above \(e^R\).
The implied constant may depend on the expression and its coefficients.
For the two generators together,
\[
                 \tau\min(R,\log^+|A|)+\tau\min(R,\log^+|B|)
                                      \asymp\log R .                \tag{2}
\]
Thus all absolute logarithmic moments of orders strictly between zero and one are finite on \(D^\times\), whereas at least one of the two generators has infinite positive logarithmic integral.
The model is in a tracial algebra, with no assertion of realization in a group ring or its rational regular closure.

## Argument

### The dyadic changes of basis

We include the relevant construction of [Thom and Wang, arXiv v3, pp. 4–5](../literature/pdf/TW26--arxiv-v3.pdf#page=4) to specify both the Hilbert norms and the rank errors.
The trace on the tower gives a faithful normal tracial state on its weak closure.
Indeed the trace vector is cyclic also for the right actions of the union, which commute with the left actions, and the trace identity extends separately in the two variables.

Use the Euclidean coefficient norm on polynomials of degree less than \(n\), with orthonormal monomials in increasing order.
Write \(D_n\) for differentiation and \(X_n\) for multiplication by \(t\) modulo \(t^n\).
For degree less than \(2n\) put
\[
           \Psi_n f=(f\bmod t^n,\ f\bmod(t-1)^n),
\]
with both remainders in the original variable \(t\).
The inverse exists by the two relatively prime factors.
More precisely
\[
                   \|\Psi_n\|+\|\Psi_n^{-1}\|\le \exp(C n).        \tag{3}
\]
For the upper bound translate by one, discard degrees at least \(n\), and translate back for the second output.
Each translation of monomials up to degree \(2n\) has absolute coefficient sum at most \(2^{2n}\), which suffices by comparison with the Euclidean norm.
To invert a pair \(g,h\), take \(f=g+t^n q\).
In the variable \(s=t-1\), compute \(q(1+s)\) by truncating the product of \((h-g)(1+s)\) with
\[
                     \sum_{j=0}^{n-1}(-1)^j\binom{n+j-1}{j}s^j
\]
below degree \(n\).
This is the inverse of \((1+s)^n\) modulo \(s^n\), by taking the \(n\)-th power of a geometric series.
The coefficients are at most \(2^{2n}\) in absolute value, and translation back costs at most another exponential.
This proves (3).

Let \(C_1=I\) and use subscripts for the matrix size, setting
\[
             C_{2n}=\Psi_n^{-1}\operatorname{diag}(C_n,C_n),
        \qquad A_n=C_n^{-1} D_n C_n,\qquad B_n=C_n^{-1}X_n C_n .
\]
This is the recursion of Theorem 3.2 there.
Summing the exponents in (3) over dyadic sizes shows
\[
                \|C_n\|+\|C_n^{-1}\|\le\exp(C' n).                 \tag{4}
\]
The two differences of \(A_{2n},B_{2n}\) from the respective doubled matrices have ordinary rank at most two.
For the first, the derivative of \((t-a)^n q\) modulo \((t-a)^n\) depends only on \(q(a)\) for \(a=0,1\).
For the second, the first remainder commutes with the truncated multiplication.
In the second remainder the discrepancy comes only from the removed top term of degree \(2n\) and the difference between the two reductions of the degree \(n\) term after multiplying the remainder by \(t\).
These give at most two directions, as in Lemma 3.1 there.

Thus the normalized rank distances to the two limits are at most \(2/n\), by summing the errors \(1/n,1/(2n),\ldots\) and [rank completeness on affiliated operators](Yin_C_A0714_v1.md#convergence-and-independence-of-the-equations).
The commutator \(D_n X_n-X_nD_n\) differs from the identity only on the last monomial.
Conjugation preserves rank, and rank convergence passes through sums and products since the rank of a product is at most that of either factor.
This proves (1) of C1335 for \(A,B\).

### A uniform estimate on a large subspace of each finite model

Use the normal form in [Thom and Wang, Lemma 5.1 and Theorem 5.2 on p. 9](../literature/pdf/TW26--arxiv-v3.pdf#page=9).
For a nonzero formal sum
\[
        P=\sum_{a,b\ge0} p_{ab} x^a y^b,\qquad
             P_n=\sum_{a,b}p_{ab} X_n^a D_n^b
\]
take only finitely many nonzero complex \(p_{ab}\).
Here \(x\) corresponds to \(B\) and \(y\) to \(A\).
On \(t^j\) away from both ends of the index interval the coefficient at \(t^{j+r}\) is
\[
                    q_r(j)=\sum_{a-b=r}p_{ab}
                                      j(j-1)\cdots(j-b+1).
\]
Use the empty product one.
At a fixed \(r\) the terms have distinct degrees, so not all the \(q_r\) are identically zero.
Only finitely many shifts occur.

Let \(m\) be the greatest degree of the nonzero \(q_r\), and \(r_0\) the largest shift attaining that degree.
There are a real \(L>1\) and an integer \(J\), independent of \(n\), such that
\[
    \inf_{j\ge J}|q_{r_0}(j)|>0,\qquad
    \sum_{r\ne r_0}\ \sup_{j\ge J}
                  \frac{L^{r-r_0}|q_r(j)|}{|q_{r_0}(j)|}<1/2 .       \tag{5}
\]
First take \(L\) large so that the limiting ratios for the other shifts of degree \(m\) sum to less than \(1/4\).
The remaining ratios tend to zero at this fixed \(L\).
Then take \(J\) sufficiently large, also exceeding every \(a,b,|r|\) in use.

Conjugate \(P_n\) by the diagonal matrix with entries \(L^j\) on the left and its inverse on the right.
Restrict the input to the columns \(J\le j<n-J\), and divide each such column by \(L^{r_0}q_{r_0}(j)\).
The contribution of \(r_0\) is now an isometry to the shifted coordinates.
Each other shift has norm bounded by the corresponding supremum in (5), since distinct inputs go to distinct coordinates for a fixed shift.
Thus the resulting operator is bounded below by \(1/2\) there.
Undoing the divisions costs a constant in the lower bound by (5).
Undoing the diagonal conjugation costs at most \(L^{n-1}\).
We obtain a subspace of codimension at most \(2J\) on which \(P_n\) is bounded below by \(\exp(-C_P n)\).
In particular the argument also verifies linear independence of the Weyl normal forms in the limit.

The entire \(P_n\) has norm at most a fixed power of \(1+n\) times a constant, by \(\|X_n\|\le1,\ \|D_n\|\le n\).
Now \(P(B_n,A_n)=C_n^{-1}P_n C_n\).
By (4) it has norm at most \(\exp(C_P' n)\) and is bounded below by \(\exp(-C_P'n)\) on a subspace of codimension at most \(2J\), taking the inverse image of the previous subspace under \(C_n\).
It follows by intersecting with the low spectral subspace that at most \(2J\) singular values lie strictly below this latter threshold.
The rank distance to \(P(B,A)\) is \(O_P(1/n)\), by the fixed polynomial and the two generator estimates.
[The rank bound on changes of tails](Yin_C_A1192_v1.md#expansion-in-a-positive-direction) gives the same order of probability outside the two thresholds for the limit.
Choosing the largest dyadic \(n\le R/C_P'\) proves (1) for this polynomial, including the absence of a kernel by taking \(R\to\infty\).

### Passing to fractions

The relation permits moving every \(y\) past every \(x\) until only the displayed normal forms remain, by \(yx=xy+1\).
We just verified that all nonzero normal forms act as units.
For completeness, the space of forms of total degree at most \(k\) has dimension \((k+1)(k+2)/2\).
Left multiplication by either of two fixed nonzero elements is injective and increases the degree bound by at most a fixed number.
Thus for all large \(k\) the two images must meet nontrivially by dimension.
This supplies common right multiples and gives the division ring by right fractions as in [C1329](Yin_C_A1329_v1.md#a-common-division-ring), agreeing with Theorem 5.2 of Thom and Wang.

Inversion preserves (1) by polar decomposition.
For two units \(U,V\), the mass above \(e^R\) for \(UV\) is bounded by the sum of the masses above \(e^{R/2}\) for the two factors.
Indeed truncating the two moduli at \(e^{R/2}\) gives a product of norm at most \(e^R\), changing rank by at most that sum.
Apply this also to the inverse product.
This proves (1) for all fractions.
Integrating the tail gives the stated moments and the upper bound in (2).
The lower bound follows from [C1335 (3)](Yin_C_A1335_v1.md#tracial-algebras).

## Current assessment

[Selected decision](#decision-reviewed-weyl-division-ring)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T00:32 |
| status | open |
| reason | The logarithmic estimates for the whole division ring and sharpness for the original pair await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equations (1)–(2) for the dyadic pair and its complex quotient division ring without adjoining adjoints. |
| argument | [Argument](#argument) | Equations (3)–(5), rank and norm estimates, exponential weights on a large subspace, fractions and moments. |
| dependency | [TW26 construction](../literature/pdf/TW26--arxiv-v3.pdf#page=4) | Lemma 3.1 and Theorem 3.2, pp. 4–5, and the dyadic tracial representation on p. 10. |
| dependency | [TW26 division ring](../literature/pdf/TW26--arxiv-v3.pdf#page=9) | Polynomial normal forms and representation of Theorem 5.2, with a new singular value estimate. |
| dependency | [C714](Yin_C_A0714_v1.md#convergence-and-independence-of-the-equations) | Rank completeness of the affiliated algebra. |
| dependency | [C1192](Yin_C_A1192_v1.md#expansion-in-a-positive-direction) | Comparing small and large singular tails under a rank perturbation. |
| dependency | [C1329](Yin_C_A1329_v1.md#a-common-division-ring) | Fraction operations from common right multiples. |
| dependency | [C1335](Yin_C_A1335_v1.md#tracial-algebras) | Universal lower bound for the pair realizing the identity commutator. |

### Decision reviewed-weyl-division-ring

| Field | Value |
| --- | --- |
| date | 2026-12-23T00:37 |
| status | proved |
| reason | I accept the proof of the two tail estimates for every nonzero fraction and of the lower and upper orders for the sum on the two generators. The cited model and the rank completeness locators have been checked. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equations (1)–(2) for the dyadic pair and its complex quotient division ring without adjoining adjoints. |
| argument | [Argument](#argument) | Equations (3)–(5), rank and norm estimates, exponential weights on a large subspace, fractions and moments. |
| dependency | [TW26 construction](../literature/pdf/TW26--arxiv-v3.pdf#page=4) | Lemma 3.1 and Theorem 3.2, pp. 4–5, and the dyadic tracial representation on p. 10. |
| dependency | [TW26 division ring](../literature/pdf/TW26--arxiv-v3.pdf#page=9) | Polynomial normal forms and representation of Theorem 5.2, with a new singular value estimate. |
| dependency | [C714](Yin_C_A0714_v1.md#convergence-and-independence-of-the-equations) | Rank completeness of the affiliated algebra. |
| dependency | [C1192](Yin_C_A1192_v1.md#expansion-in-a-positive-direction) | Comparing small and large singular tails under a rank perturbation. |
| dependency | [C1329](Yin_C_A1329_v1.md#a-common-division-ring) | Fraction operations from common right multiples. |
| dependency | [C1335](Yin_C_A1335_v1.md#tracial-algebras) | Universal lower bound for the pair realizing the identity commutator. |
| review | [R1289](../audits/reviews/Yin_R_A1289_v1.md#finding) | Independent verification including the corrected locators, the distinction between rank and positive small values, and the finite model at each scale. |

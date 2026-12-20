---
author: Yin
---

# The first derivative at a smallest fractional matrix

Assume a tracial group law has a nonintegral matrix rank.
Choose a witness of least sum of its two matrix sizes.
Its kernel and cokernel avoid every proper constant coordinate space.
After independent free Brownian perturbations the whole loss appears in the first derivative, which admits a bounded scaling to the absolute semicircular singular law.
This requirement applies at the regular trace and also at some faithful nonregular traces on torsion-free groups.

## Statement

### Minimality and supported compressions

Let a discrete group \(\Gamma\) be represented by unitaries \(v_g\) in a von Neumann algebra \((\mathcal M,\tau)\) with a faithful normal tracial state.
We allow any such representation.
Write \(\mathrm t\) for the matrix trace summed over the diagonal, and compute every matrix rank after evaluation in this representation.
Suppose some finite matrix over \(\mathbb C\Gamma\) has noninteger rank and take such a matrix \(B\) of least sum of numbers of rows and columns.
Use \(B\) also for its evaluation.

Then \(B\) is square of size \(n\), and with \(P=\pi_{\ker B}, Q=\pi_{\ker B^*}\),
\[
         0<a:=\mathrm t(P)=\mathrm t(Q)<1,\qquad
         P\wedge p=Q\wedge p=0\quad
                    \text{for every proper scalar projection }p<I_n. \tag{1}
\]
More generally, both \(B\) and \(B^*\) are injective on the closed image of every matrix over \(\mathbb C\Gamma\) with \(n\) rows and fewer than \(n\) columns, in the sense that their kernels meet that image only in zero.

Write the matrix with its actual coefficients as
\[
           B=A_0\otimes I+\sum_{i=1}^d A_i\otimes v_{g_i},
\]
using one variable for each distinct nonidentity group element in the support.
Perturb these positions independently, with no demand that the new tuple satisfy the group relations.
Both paths in [C888](Yin_C_A0888_v1.md#a-finite-order-calculation) have
\[
                         \beta=0,\qquad J=a .                      \tag{2}
\]
In particular a proper initial coordinate space cannot account for any higher order in [the flag formula](Yin_C_A0889_v1.md#statement).

### The singular law after scaling

For the Brownian path write \(S_i\) for the standard semicircular variables in the first Taylor coefficients and
\[
              D=Q\sum_{i=1}^d A_i S_i v_{g_i} P.
\]
There are positive bounded units in the two kernel corners over the **initial** algebra making \(|U^{1/2}D V^{1/2}|\) have the absolute standard semicircular law on \(P\) with trace \(\mathrm t/a\).
Consequently
\(\mathrm t(1_{(0,s]}(|D|))\le C s\) for some finite \(C\).
Let \(\mathcal C\) be the capacity of [C891, (4)](Yin_C_A0891_v1.md#the-determinant) with this \(P,Q\) and the coefficients \(A_1,\ldots,A_d\).
Then \(0<\mathcal C<\infty\), and with \(B(t)\) the actual one-time free Brownian perturbation of \(B\) in the normalization of C885,
\[
 \begin{split}
        \lim_{t\downarrow0}\frac{\mathcal P(B(t))}{\log t}
                                  &=a/2,\\
        \lim_{t\downarrow0}
            \big(\mathcal P(B(t))-\tfrac a2\log t\big)
                                  &=\mathcal P(B)+\tfrac a2(\log\mathcal C-1).
                                                                    \tag{3}
 \end{split}
\]
Here \(\mathcal P\) is the original omitted-zero logarithm.
The right side of the second identity can be \(-\infty\) exactly when \(\mathcal P(B)=-\infty\).
For \(n=1\) the capacity is \(a\sum_{i=1}^d|A_i|^2\).

If [A0004](../tasks/Yin_T_A0004_v2.md#contract) fails, the assertions apply to some such \(B\) in the canonical trace on a finitely presented torsion-free group.
Fractional ranks satisfying these assertions occur in faithful group algebra representations, even with finite abelianization, exact agreement of the two vertex laws in [C834](Yin_C_A0834_v1.md#simultaneous-alternatives), and diffuse law for every nonidentity word.

## Argument

### The size of the witness

Write \(m,n\) for the original two sizes and \(k\) for the integer part of the rank of \(B\).
Then both sizes are at least \(k+1\).
Every proper subset of the columns gives an integer rank at most \(k\), and adding one column increases rank by at most one by the range dimension bound.
Thus removing any one column leaves rank exactly \(k\).
Suppose \(n>k+1\).
Among the first \(n-1\) columns choose \(k\) with the same closed range as these \(n-1\) columns.
Indeed adjoining the columns successively gives increments zero or one, and an increment zero leaves the range projection unchanged by faithfulness.
Keep just the columns with increment one.
For \(k=0\) this is the empty set.
Adjoining the last column to this set of \(k\) still gives a proper subset, hence rank at most \(k\).
Its image lies in the same closed range, contradicting the rank of the full matrix.
Therefore \(n=k+1\).
Apply the argument to \(B^*\), also of minimal total size, to get \(m=k+1\).

The two kernel traces now equal \(a=n-\operatorname{rk}B\) in \((0,1)\) by polar decomposition.
If \(Y\) has \(n\) rows and fewer than \(n\) columns as stated, both \(Y\) and \(B Y\) have integer rank by minimality.
Their difference in rank equals the dimension of the intersection of \(\ker B\) with the closed range of \(Y\).
Indeed the range of \(Y\) is dense in that subspace and \(B\) is bounded, so the closure of the subsequent image agrees with the image closure on the entire subspace.
The intersection therefore has integer dimension at most \(a<1\).
This gives zero, and similarly for \(B^*\).
Using a constant orthonormal basis for a proper subspace proves (1).

### First order

The free rank for this list is an integer at least the rank of \(B\), by [C883](Yin_C_A0883_v1.md#statement).
It must equal \(n\), giving \(\beta=0\).
The list has at least one nonconstant entry since constant matrices have integral rank.
In (4) of [C889](Yin_C_A0889_v1.md#the-order-and-its-first-step), every proper \(p\) gives a nonpositive value by (1).
The full space also gives zero since its coefficient image is the full output space by the free rank.
Thus \(d_2=0\), proving (2).

The smallest scalar projections containing \(P,Q\) are the respective identities by (1).
In (2) of [C891](Yin_C_A0891_v1.md#two-corners-and-the-scaling), pairs of proper scalar projections satisfy strict inequality by (1).
We must also exclude annihilating pairs with one side full because the identity coefficient \(A_0\) is unperturbed.
If a nonzero scalar \(p\) satisfies \(A_i p=0\) for every \(i>0\), then \(B p=A_0 p\).
If \(A_0 p\ne0\), the nonzero scalar range of \(A_0 p\) is orthogonal to \(Q\), putting \(Q\) in a proper constant subspace.
If \(A_0p=0\), the whole projection \(p\) lies in \(P\), contradicting \(\mathrm t(P)<1\).
The opposite case \(q A_i=0\) for all \(i>0\) follows by the same argument for \(B^*\).
This verifies the strict test with precisely the marked coefficients.

### The residual

Use C891 to get the scaling and
\(\mathcal P(D)=a(\log\mathcal C-1)/2\).
The actual derivative between the two kernels of the analytic model is \(iD\), by [C887](Yin_C_A0887_v1.md#decision-reviewed-analytic-brownian-laws).
The scalar phase leaves the singular law unchanged.
The ratio in (3) follows from [C888](Yin_C_A0888_v1.md#decision-reviewed-initial-expansion) and (2), and the residual follows from [C890](Yin_C_A0890_v1.md#decision-reviewed-stable-constant) in its first-order case.
These uses require only the time marginals.
If \(n=1\) then \(\mathrm t(U\eta(V))=(\sum_i|A_i|^2)\mathrm t(U)\mathrm t(V)\).
The arithmetic-geometric mean bound in each normalized corner is an equality on scalar multiples of the corner units, giving the stated value.

### Limits for the canonical problem

The left regular representation satisfies the initial assumptions, so any failure in the stated class has a smallest witness of this kind.
All the preceding implications held for any group and tracial law.
For the contrasting example take the fixed finitely presented torsion-free group and one of the faithful noncanonical representations of [C834](Yin_C_A0834_v1.md#decision-reviewed-amalgam-tests).
There is a matrix of nullity \(1/4\) there, so the set of witnesses is nonempty.
Choose one of least total size at that trace.
It need not be the displayed matrix of C834.
The proof gives (1)–(3) for that witness with the asserted trace properties.
At the regular trace the same group has integral ranks.
This exhibits the exact limitation of these necessary conditions without any inference of a canonical counterexample.

## Current assessment

[Selected decision](#decision-reviewed-minimal-fractional-matrix)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T07:17 |
| status | open |
| reason | Check the minimality argument, the strict test omitting the constant, and the normalization of the initial coefficient at a hypothetical witness. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Minimal fractional complex group matrices at arbitrary tracial realizations, both free orders, scaled Brownian derivative, the residual and the specific limitation on the group problem. |
| argument | [Argument](#argument) | Column and row restrictions, free upper rank, strict compressed covariance, first-order calculation and noncanonical comparison. |
| dependency | [C883](Yin_C_A0883_v1.md#decision-reviewed-largest-tensor-rank) | Greatest scalar free rank and its integrality. |
| dependency | [C889](Yin_C_A0889_v1.md#decision-reviewed-flag-formula) | Two-step test and all subsequent orders. |
| dependency | [C891](Yin_C_A0891_v1.md#statement) | Scaling and logarithm under strict dimension inequalities. |
| dependency | [C887](Yin_C_A0887_v1.md#decision-reviewed-analytic-brownian-laws) | Initial Taylor coefficient and the single-time normalization. |
| dependency | [C888](Yin_C_A0888_v1.md#decision-reviewed-initial-expansion) | Logarithmic slope and time substitution. |
| dependency | [C890](Yin_C_A0890_v1.md#decision-reviewed-stable-constant) | Residual when the first derivative consumes the full excess. |
| dependency | [C834](Yin_C_A0834_v1.md#decision-reviewed-amalgam-tests) | A faithful fractional law on the torsion-free example and integrality at the actual canonical trace. |

### Decision reviewed-minimal-fractional-matrix

| Field | Value |
| --- | --- |
| date | 2026-12-20T07:22 |
| status | proved |
| reason | Minimality forces a square witness with both defects below one. Every thinner image misses the kernel. The flag test and the strict covariance criterion therefore hold with just the nonconstant letters, and the same conclusions also hold for a faithful noncanonical fractional point. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Minimal fractional complex group matrices at arbitrary tracial realizations, both free orders, scaled Brownian derivative, the residual and the specific limitation on the group problem. |
| argument | [Argument](#argument) | Column and row restrictions, free upper rank, strict compressed covariance, first-order calculation and noncanonical comparison. |
| dependency | [C883](Yin_C_A0883_v1.md#decision-reviewed-largest-tensor-rank) | Greatest scalar free rank and its integrality. |
| dependency | [C889](Yin_C_A0889_v1.md#decision-reviewed-flag-formula) | Two-step test and all subsequent orders. |
| dependency | [C891](Yin_C_A0891_v1.md#statement) | Scaling and logarithm under strict dimension inequalities. |
| dependency | [C887](Yin_C_A0887_v1.md#decision-reviewed-analytic-brownian-laws) | Initial Taylor coefficient and the single-time normalization. |
| dependency | [C888](Yin_C_A0888_v1.md#decision-reviewed-initial-expansion) | Logarithmic slope and time substitution. |
| dependency | [C890](Yin_C_A0890_v1.md#decision-reviewed-stable-constant) | Residual when the first derivative consumes the full excess. |
| dependency | [C834](Yin_C_A0834_v1.md#decision-reviewed-amalgam-tests) | A faithful fractional law on the torsion-free example and integrality at the actual canonical trace. |
| review | [R849](../audits/reviews/Yin_R_A0849_v1.md#finding) | Independent full check of the minimality and closed range argument, both orders, scaling, the time coefficient, the residual and the precise C834 comparison. |

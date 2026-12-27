---
author: Yin
---

# Uniform logarithmic tests and the loss for two free projections

## Finding

At 2026-12-27T17:03 UTC I independently reviewed for Yin the entire statement and argument of [C2104 v1](../../claims/Yin_C_A2104_v1.md#decision-initial) as submitted at 17:01 UTC.
I was a separate agent outside proof development.
I formed my first findings from the fixed proposal, the relevant Task contract and the mathematical inputs without access to development dialogue, defenses or earlier findings on this proposal.
I then checked the selected decisions and review coverage of the two dependencies.

The proof establishes (1)–(5), including the order of the suprema, the uniformity in \(\psi\) and the assertions for the complements.
The examples in (2) may depend on \(u\), whereas (4)–(5) use one pair for each admissible \(\psi\) in the same group.
The projections use measurable coefficients, so the [integral group-ring questions](../../tasks/Yin_T_A0006_v2.md#contract) remain open.

### Complementation and the upper bound

The high counts in (6) subtract the spectral masses on \([1-q^2,1]\) of \(WPW\) and \(PWP\) from \(\tau W\) and \(\tau P\), respectively.
The interval excludes zero even at \(q=0\), so the polar decomposition of \(PW\) identifies those masses including the endpoints.
Subtracting the equality at \(q\) from that at zero identifies the positive small tails.
Summing (6) over the two projections yields the original deficit at \(I-W\) for the complementary pair at \(W\).
On the interior spectral subspace of \(S\), the sign of \(D\) is a unitary conjugating \(S\) to \(-S\).
The remaining signed first moment is the difference of the endpoint masses and vanishes by the trace constraint.
Hence \(I+S\) and \(I-S\), the two input Grams, have the same law, including their kernels.

For C1616 take \(X_i=P_i\), \(m=2\), \(n=1\) and \(s=e^{-2u}\).
The Grams are the free projections themselves, and \(Q\) lies between \((2+s)^{-1}I\) and \(s^{-1}I\).
Equations (1) and (5) there give
\[
  2(J_u+u\nu)\le 1+\log4+\ell(Q)-s\tau Q-\sum_i\ell(I+P_i Q P_i).
\]
Here \(\ell(Q)\le2\tau F\).
For \(t\ge0\), the output Gram \(P_i Q P_i\) dominates \(e^{2(t+h)}P_i W_{t+h}P_i\).
The strict upper space of the latter above \(e^{2t}\) has trivial intersection with the low space of the former through \(e^{2t}\), which gives the required trace inequality even at atoms.
Integration uses \(\frac12\log(1+x^2)\ge\log^+ x\) for \(x>0\), with zero contribution at zero.
After separating the first \(h\) levels of \(F\), the variable part is at most
\[
 h+(u-h)f(h)-u\nu\le h+(u-h)\psi(h)-h\nu\le h+u\psi(h).
\]
The bound \(J_u\le u\) covers \(h>u\), including \(u=0\), and taking the infimum needs no minimizer.

### The finite path

Evaluating the infimum bound at \(1\) and at \(h=V(u)/2\) gives \(1\le h<u\) and \(u\psi(h)\ge h\).
The parity classes have orthogonal unit rows, and a centered matrix of either algebra is supported on edges of that parity.
A nonempty alternating walk cannot return on the path, proving freeness over the diagonal.
The restricted row lengths give the positive singular values because the restricted rows of each parity still have disjoint supports and their Gram equals \(W P_i W\).
The preceding rows count all selected indices except possibly \(1\), and once \(v>h\) each selected index \(j\) contributes row \(j\).
This gives the claimed bound even at \(v=h\), where a singular value equal to \(a\) is excluded.
Indeed \(1/N\le h/u\le\psi(h)\).

The square row matrix has input Gram \(P_1+P_2\) and determinant \(a^{N-1}\).
Its sum of negative logarithms in absolute value is at least \((N-1)h\), allowing for positive logarithms.
Truncation preserves this lower bound since \((N-1)h\le u\) and a single truncated term would already contribute \(u\).
Division by \(N\ge2\) gives at least \(h/2\).
Tensoring preserves centered alternation and the restriction estimates pointwise.
For \(\psi(v)=e^{-v}\) the minimum for \(u\ge e\) is \(1+\log u\), as claimed.

### The two vertex algebras and their restrictions

The common subgroup is normal and both extensions split, so the quotient is \((\mathbb Z\times J)*\mathbb Z\) with the stated action on \(H\).
The presentations give mutually inverse maps between the amalgam and the semidirect product.
The vertex groups are torsion-free polycyclic, and a finite-order element in the quotient would be conjugate into a factor by cyclic reduction.
This verifies torsion-freeness and the finite presentations.
Reduced alternating words have no coefficient on \(H\).
Successive \(L^2\) approximation of one centered factor with the others held fixed extends freeness to the von Neumann algebras, since expectation contracts \(L^2\) and left and right multiplication by fixed bounded elements are continuous there.
A base corner inherits this expectation after restriction, with its trace divided by the measure of the part.

The nonzero Fourier orbits are infinite because neither eigenvalue has a positive power equal to one.
An invariant square summable sequence vanishes on each such orbit.
In the matching construction, two final remainders would be disjoint after every translate of the source remainder, contradicting ergodicity if their common measure were positive.
The disjoint domains and images give strong convergence of the partial isometries and their adjoints.
Using the same coordinate on \(E_1\) for all identifications therefore represents every base projection by one measurable choice of \(U\).

The second copy has room for all \(F_{i,d}\) since \(\sum_{i\le k}w_i=k/(k+1)\).
A piece \(E_r\otimes F_{i,d}\) determines the unique possible row \(j=r-d\).
On each output the sum of squared normalized coefficients is one, and distinct rows have disjoint inputs.
Thus \(XX^*\) is the stated output projection of trace \(\epsilon\), including at the short last rows.
In \(XWX^*\) the same orthogonality leaves the sum of selected squares with row weight \(\alpha_i/N\).
The tensor product trace on the other vertex gives \((1-\epsilon)\tau W\) for the second count.
The preceding rows lose at most \(\epsilon/N\) in total.
For \(v\ge1+\max h_i\), every selected \(j\) contributes row \(j,i\) for each \(i\) because \(1/\sqrt3>e^{-1}\).
Monotonicity and strict positivity of \(\psi\) justify the finite choice of \(N\).
C1613 (1) identifies the kernel trace with \(\lim_{v\to\infty}f(v)=0\), without a bound on the number of spectral values of the base.

### Uniform tails and the single divergent pair

For a fixed \(U\), the gaps to successive selected indices telescope to a sum at most \(N\), including the distance of the last index to \(N+1\).
Each nonfinal index contributes at most \(2g_j\) to (8) by a geometric sum, and the final one at most \(2L_k\).
The estimate also holds for \(U=\varnothing\).
Thus the squared tail from isolated selections is bounded by four times the supremum of \(w_i(i/\log(i+1)+1/L_i)^2\) over \(h_i+1\ge v\), which tends to zero.
All remaining positive rows have the summable bound \(\alpha_i c_i^2\) at level \(i\) and disappear for \(v>c_i\).
For the moving supremum the pointwise majorant is
\[
 \sum_{i\ge1}\left(\alpha_i\mathbf1_{\{v\le c_i\}}
       +4\alpha_i L_i^{-1}\mathbf1_{\{v\le h_i+1\}}\right).
\]
It applies equally to the complements by (6) and to averages over the first coordinate.
Integrating against \(v^{p-1}\) gives the displayed series in the proposal, whose second term decays geometrically up to polynomial factors for \(0<p<2\).
Neither majorant depends on \(\psi\).

For (9), \(Q\) is boundedly invertible on each finite construction.
Sending \(s\) to zero there removes \(s\tau Q\) and gives \(2\mathcal P(Z)\) by monotone convergence after subtracting the logarithm from a common upper bound, since the kernel vanishes.
The two corner traces agree under \(X\) on its supports.
For \(j<N\) the \(d=1\) term makes the divisor at least one, and the normalized squares with \(d>0\) sum to at most one.
Consequently \(I+XQX^*\) on that row is bounded above by \(3e^{2(a_j-h_i)}\), since \(a_j\ge M\ge h_i\) and \(a_{j+1}=a_j-M\).
At \(j=N\) its value is two.
The two trace weights \(\epsilon\) and \(1-\epsilon\) cancel the full \(2a_j\) contribution at every \(j\), with total constant at most \(\log3\).
Thus \(J_\infty\ge-\mathcal P(Z)\) has the claimed lower bound, diverging with \(k\) by the series \(\sum_i((i+1)\log(i+1))^{-1}\) and \(1-1/N\ge1/2\).

The countable parts reduce both projections and all base trials.
Their weighted spectral measures preserve the uniform bounds and zero kernel, while each part contributes at least one to the total negative logarithmic integral.
This step requires no bounded form \(Q\) on the whole sum.
The comparison with C1616 (3) follows since \(d_0(W)\le0\) by injectivity and \(d_q(W)\le\sum_i b_{P_iW}(q)\).
Equation (5) at \(p=1\) and the bounded initial interval therefore give \(D_\infty<\infty\) despite the divergence.
On each whole part of trace at most \(1/2\), the sum of the two ranks equals its trace at every threshold in \((0,1)\), excluding the strict expansion in C1317 (1).

### Sources

I checked the invoked arguments and selected decisions in C1616 and C1613 against [R1576](Yin_R_A1576_v1.md#finding) and [R1573](Yin_R_A1573_v1.md#finding).
I relied on their recorded coverage of the underlying subordination and logarithmic identities without reopening the original external proofs.
The matching, group realization and tail estimates are justified directly.
I found no missing source input at the reviewed scope.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2104 statement](../../claims/Yin_C_A2104_v1.md#statement) | All assumptions and conclusions (1)–(5), including both pairs, all trials, uniformity and the scope of the examples. |
| [Finding](#finding) | [C2104 argument](../../claims/Yin_C_A2104_v1.md#argument) | Entire proof including (6)–(9), the finite path, the group and corners, local and moving tails, the form estimate and the countable sum. |
| [Finding](#finding) | [C1616 decision](../../claims/Yin_C_A1616_v1.md#decision-reviewed-fixed-integrals) | Both positive-form bounds (1), truncation (5) and the injective limit over general bases. The finite spectrum test (3) is used for comparison. |
| [Finding](#finding) | [C1613 decision](../../claims/Yin_C_A1613_v1.md#decision-reviewed-free-thresholds) | Kernel identity in (1) for the free Grams in each normalized corner with \(q=e^{-v}\). |
| [Finding](#finding) | [C1317 statement](../../claims/Yin_C_A1317_v1.md#statement) | Comparison only with the strict small-projection expansion hypothesis (1) for two projections. |

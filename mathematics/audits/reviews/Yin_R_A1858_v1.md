---
author: Yin
---
# Integral Gram frames and weighted circle measures

## Finding

At 2026-12-26T02:53 UTC an isolated agent for Yin independently checked both parts of C1894 v1 and its entire argument.
The reviewer had no part in developing the proof and received the fixed claim, the applicable rules and access to the necessary inputs.
The reviewer formed the mathematical findings from the statement, argument and cited passages before checking the decision references.
No prior review, development discussion or author defense supplied a premise.

**Conclusion.**
Both assertions hold at the stated scope.
The large cost is forced for every admissible pair \(F,W\) after replacing a given frame by one of equal value.
The proof leaves open the existence of a suitable low-cost sequence of frames.
The weighted measures test the specified arithmetic and trace properties without furnishing a torsion-free group example.

### The infimum and the lattice comparison

For the stack \(C\) of \(s\) copies of \(T_0^*\) and one of \(E^*\), the lower bound \(C^*C=M(c)\ge\lambda I\) removes the kernel correction in C1203.
I checked its compression formula and the upper approximation by rational squares, clearing denominators and grouping by binomial outcomes.
In particular the zero outcome has vanishing mass in the limit for this injective stack.
Dropping residual squares can only decrease each determinant, while scalar Jensen on normalized compression eigenvectors gives the same lower bound \(\mathrm t\log M(c)=2\mathcal P_G(C)\) before scaling.
The identity \(\sum_i r_i=m\alpha\) accounts for the subtraction of \(m\log s\).
Finiteness and faithfulness of the trace make the final projection of \(T_0\) the identity, so each \(A_i\) is positive definite and its integral determinant is positive.

Summing the rank-one operators of a normalized column over its right translates gives the convolution operator of the column times its adjoint.
Consequently the finite list is dominated by \(\alpha I\), which gives a lower bound on the sum of readings of the negative finite-rank operator \(\log Y\).
For the upper bound, squaring \(\sqrt{q_v}+\sqrt{Kh_v}\) and adding \(Kh_v\) gives at most \(2q_v+3Kh_v\).
Condition (2) bounds the mean of \(Kh_v/q_v\) by one, so concavity gives the error \(\log 5\) per vector.
For exact containment the compression reading is already at most \(q_v/K\).
In a lattice basis the determinant of \(X[W]\) is the Gram determinant of its image under \(T_0^*\) divided by \(\Delta(W)\).
The image lattice has full rank in the target lattice and contributes the factor \(I_W^2\) in the numerator.
These signs give (3), including the exact coordinate bound since the denominator of its discriminant quotient is then at least one.
For supports in an amenable subgroup the ratio \(|S_0F|/|F|\) tends to one along left Følner sets as \(S_0\) is finite and nonempty.

### Free translates

The conjugates of \(v\) are free by reduced words and can separate all three finite support lists at once.
The factor \(N\) in each Gram matrix cancels in the determinant ratios, and summing signs cancels precisely the mixed terms in both projection formulas.
The bipartite graph has \(N|F|\) edges and no cycle by freeness, so \(|SF|\ge (N-1)|F|+1\).
Repeated occurrences of \(h\) can be discarded in the leakage estimate since each \(\operatorname{Tr}((I-\pi_W)Q_h)\) is nonnegative.
With \(A\le I\), the two terms in the Hilbert–Schmidt splitting have squared norms bounded by \(\operatorname{Tr}(Z\pi_W)\) and \(\operatorname{Tr}((I-\pi_W)A)\), respectively.
Using \(-\log x\ge 1-x\) on the eigenvalues of \(X[W]/K\) gives a lower bound per translate with slope \(\kappa/2-m\lambda/(Ks)\) in \(N\).
It is positive for the stated strict threshold since \(Z\ne0\) and the trace is faithful.
This bound is uniform in \(F,W\) even though the support separation may depend on the original frame and \(N\).

### The measure and integer coordinates

The recursive rounding step has spacing \(n\), and the combined downward deviation from density one in (4) is at most \((2H+1)\rho+\sum_{n\ge1}na^{-n}<1/4\).
Fourier orthogonality gives the prescribed moments, including all zeros through \(H\).
The measure has full support and no atoms, so the exceptional sets of nonzero Laurent minors have measure zero and all matrix ranks equal the generic ranks.

The normalized Gram lower bound controls the squared distance to every preceding span even after minimizing over all earlier coefficients.
The projection has real coordinates by symmetry of the measure, and rounding its first coordinate preserves the integral pairing with \(v_0\).
The old dimension bound \(164j^2\) gives rounding error at most \(7j\).
The correction in block \(i\) leaves earlier vectors unchanged and costs at most \(8D+\sqrt{h_i}\) by division and binary expansion.
Iterating \(D\mapsto 9D+7j\) at most \(j-1\) times gives the stated bound since \(64j\,9^{j-1}\le 2^{20j}\le r_j\).
The geometric sum for the reserved entries costs less than \(r_j^2/48\), leaving a positive integer to fill by base-four digits within the block length.
The triangular minor with unit diagonal verifies primitivity for every prefix in this single embedding.
The same Gram lower bound excludes all nonconstant elements of norm one.

### Formal series and logarithms

A primitive cycle of length \(d\) has exactly \(d\) rooted words at each repetition, so the factor \(1/(dq)\) leaves \(1/q\) in the exponent.
The torsion-free case reduces to the identity test on the group component.
For a nonconstant ring monomial, grouping \(\ell\mid jq\) by \(k=\ell/\gcd(\ell,j)\) gives the displayed integer \(c_{j,k}\), with \(\ell\mid jk\) ensuring finiteness.
The formal product is finite in each degree, and the divisors added in passing from \(n\) to \(pn\) all contain \(p^{1+v_p(n)}\).
The prime loss computation in C1203 uses only nonsingular integral Gram matrices here, since each diagonal valuation counts exactly the precisions with a surviving kernel direction.

The multiplicities \(\binom Nj d_j\) give the binomial probabilities after division by \((4a^2)^N\).
Normalization of each scalar compression gives precisely the conditional expectation of \(f_s\) times \(4a^2\).
For fixed \(s\) the mean square bound and the Lipschitz estimate suffice for convergence, and scalar Jensen gives the lower bound for all tight blocks.
For \(N=s-1\), conditioning the tangent bound first on \(J\) and then on \(y\) uses \(\mathbb E(Q\mid y)=f_s(y)\).
The two summands in the binomial expression for \(\mathbb E(f_s(y)/Q\mid y)\) are each at most one, including the continuous limit at zero.
This yields the claimed uniform error of one without interchanging the two limits.

For \(s\ge e^2\) the integral of \(\min(2t,\log s)\) against \(dt/t^2\) is \(2\log((\log s)/2)+2\).
The bounded Haar density contributes a uniformly bounded error because \(\log y\) is Haar integrable.
In the truncated construction \(\int_1^B 2t\,dt/t^2=2\log B\), and the redistributed mass contributes \(2+1/B\).
Thus \(\rho\log B\) diverges for \(\log B=H^2\) while every fixed finite list of Laurent pairings eventually agrees exactly with its cyclic values.

### Sources and limits

I found no missing substantive source input in the argument.
I checked the C1203 reasoning used here directly and used only the pencil definition from L169.
The comparisons with C1108, C1222 and C1114 agree with their indicated scopes, including the added involutions in the scalar construction.
This review does not certify their full proofs, the subordination results of L169 or completion of any Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1894 statement](../../claims/Yin_C_A1894_v1.md#statement) | Both assertions with the fixed-\(s\) quantifiers, the ring and its two choices of traces. |
| [Finding](#finding) | [C1894 argument](../../claims/Yin_C_A1894_v1.md#argument) | Whole proof, including (1)–(5), exact containment, free translates, integral realization, moving frames and both limits. |
| [Finding](#finding) | [C1203](../../claims/Yin_C_A1203_v1.md#decision-reviewed-integral-frames) | Tight blocks, stack infimum, compression, binomial approximation and the prime valuation identity in (5)–(7). |
| [Finding](#finding) | [L169](../../ledger/Yin_L_A0169_v1.md#subordination-collapse-to-g) | The formula for \(M(c)\) in Proposition 1 only. |
| [Finding](#finding) | [C1108](../../claims/Yin_C_A1108_v1.md#decision-reviewed-divergence) | Comparison with the variable size and circuit cost in (1). |
| [Finding](#finding) | [C1222](../../claims/Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | Comparison with growing pencil sizes. |
| [Finding](#finding) | [C1114](../../claims/Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Unconditional scalar example and the use of torsion in (8). |

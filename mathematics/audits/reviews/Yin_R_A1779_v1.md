---
author: Yin
---

# Independent review of the two determinant formulas over a tracial base

## Finding

At 2026-12-25T00:53 UTC I found the full [C1816 proposal](../../claims/Yin_C_A1816_v1.md#decision-initial) correct, including attainment and uniqueness under the stated invertibility hypotheses.
I reviewed the statement and argument in an isolated agent context for Yin, outside proof development, then checked the cited mathematical inputs at their uses.
I received no development discussion, author defense or earlier review of this proposal.
This finding concerns the two variational formulas and their stated consequences only.

### Fixed points and the source of the logarithm identity

In (4) the difference from the proposed minimum is \(E((Y-Y_0)^*(Z+H)(Y-Y_0))\) for the indicated trial \(Y_0\), by bimodularity and \(E(Y-Y_0)=0\).
In particular \(E(Y^*ZY)\ge cI\) for every feasible trial.
The resulting subtraction of \((\lambda-1)cI\) in the scaling bound reduces either comparison factor to \(1+(1-c/d)(\lambda-1)\) since \(Q_Z\le dI\).
On a bounded positive interval away from zero the logarithmic ratio is uniformly below one, including its limit \(1-c/d\) at one.
Inversion and exchange of coordinates preserve the respective distances.
The image bounds therefore give uniform convergence in operator norm for each iteration in (5).

For either iteration \(F\), let \(L\) be its Lipschitz bound in the trace \(2\)-norm on an invariant interval containing the starting points.
This bound follows by factoring inverse differences and using the orthogonal projection \(E\) in that norm.
For fixed \(k\) the distance from \(X\) to \(F^k(X)\) in this norm is at most \(\sum_{j=0}^{k-1} L^j\|F(X)-X\|_2\), with the maximum norm for pairs.
First taking the residual to zero and then \(k\) to infinity works even for \(L>1\), by uniform operator norm convergence and finiteness of the trace.
Finite iterates are uniformly norm continuous in parameters with common bounds, so their uniform limits have this property too.

I checked [C1287 (3)](../../claims/Yin_C_A1287_v1.md#the-cost-of-the-shared-inputs) through [C515 (4)](../../claims/Yin_C_A0515_v1.md#the-logarithm-of-a-free-sum).
For \(s>0\), the conditional resolvents at \((-s+i\varepsilon)I\) tend in norm to negatives of operators bounded below by \((\|A_1+A_2\|+s)^{-1}I\).
Thus inversion in the interior subordination identity gives the base elements in C515 for any base here.
The common inverse expectation makes the derivative of the logarithmic combination \(\tau((A_1+A_2+sI)^{-1})\), and scaling by \(s\) at infinity fixes the integration constant.
For invertible summands the shifted equations give \(H_i\in[(c+s)I,(d+s)I]\) and residual \(sI\) in each coordinate of (5).
This proves the passage to (6) with no kernel hypothesis.

### The two extrema

For the inner problem the gradient comparison on a lower spectral value \(x\) uses \(1/(d+x)\ge x/(1+x^2)\) precisely when \(dx\le1\).
The upper comparison reverses with \(cx\ge1\).
The clipping velocity commutes with the spectral projections, so only these compressions contribute to the derivative.
For singular \(Z\), (1) follows by factoring out the inverse trial.
Interchanging the Gram products converts its first term to \(\ell(I+Z^{1/2}G Z^{1/2})\), increasing in the trial.
Thus each end costs at most \(\tau(I)\log(1+\delta^2)/2\) in the uniform clipping argument.
The bound by the scalar problem with \(Z=\|Z\|I\) gives finiteness, and the clipped suprema are Lipschitz in \(Z\) with constant \(\tau(I)/\delta\).

For the outer problem, expansion about \(I\) gives the lower bound \(E(Y^*B^{-1}Y)\ge B^{-1}\) required for (7).
The change of variables in (8) keeps \(H_i\) fixed during differentiation.
The factor \(B(s)^{-1/2}B^{1/2}e^{sL/2}\) is unitary, so cyclicity gives \(+\tau(M(G_i)L)\) for each negative penalty and \(-\tau(L)\) for the remaining logarithm.
The bounds by increments at the two optimizers give the same derivative after optimization, by continuity of the optimizers and of the fixed-trial derivative.
The two scalar bounds on \(M\), combined with (7), give the stated signs against the positive and negative spectral parts of the clipping direction for \(B\).

Both improvement arguments can move outside the clipped interval while staying uniformly inside the admissible cone.
The bounded directions and uniform norm continuity there control the change of the trace derivative uniformly, including the recentered direction in (8) by the displayed unitary.
Hence a positive lower bound on the squared gradient norm would give a fixed improvement over a fixed step, contradicting extremality of the sequence.
For the inner residual, \((G+Q_Z(G))D(G+G^{-1})=G^{-1}-Q_Z(G)\).
Multiplication by \(Q_Z(G)^{-1}\) on the left and \(G\) on the right gives \(Q_Z(G)^{-1}-G\), with all factors uniformly bounded on the clipped interval.
This gives convergence to the unique inner fixed point and continuity of the traced objective by the derivative bound.

For the outer residual, \(M(G_2)-M(G_1^{-1})=D_B\).
Polynomial telescoping on a compact spectral interval in \((0,1)\) justifies applying \(M^{-1}\) in the \(2\)-norm comparison without commutation.
By (7) the resulting inverse pair up to vanishing error gives exactly the residuals in the second iteration after congruence.
The equation \(BH_1^{-1}B=K\) reduces to a unique positive square root by congruence with \(H_1^{-1/2}\).
Taking \(K=BH_1^{-1}B\) keeps all spectra uniformly away from zero, so the same polynomial argument yields convergence of \(B\) to \(B_0\).
Stationarity forces any actual minimizer to give that same pair and \(B_0\), by faithfulness.
The two penalties then sum to \(\ell(G_1^0+(G_1^0)^{-1})\), giving the claimed value by (6).

### Products and limiting cases

For \(Q>0\), \(P,Q^{-1}\) remain free and the inverse of \(B^{-1/2}Q^{-1}B^{-1/2}\) is \(B^{1/2}QB^{1/2}\).
The identity \(f_Z(G)=\ell(Z)+f_{Z^{-1}}(G^{-1})\) therefore cancels both extra logarithms in passing to (3) and preserves the minimizing \(B\).
For invertible \(P,Q\) with identical base-valued laws, polynomial approximation of the logarithm gives equality of the two trial functions, so the reciprocal pair at \(I\) realizes (6).
Common positive regularization preserves these laws and freeness.
At each fixed \(B\) the objectives decrease to the asserted limits, permitting exchange of infima.
The sum uses monotone spectral integration including \(-\infty\), while the product logarithm is norm continuous with its argument bounded below by \(I\).
Thus \(2m(P+\epsilon I)\to2m(P)\) also gives the identical law formula for singular inputs.
As a boundary check, \(m(0)=0\) by (1), and for two zero inputs the sum infimum is \(-\infty\) whereas the product value is zero.

### Source scope

The cited sources suffice at the invoked scope.
I used the recorded checks of BBL21, arXiv v2, p. 8 (3.7), and FK52, pp. 522–524, with its finite-tracial adaptation.
Normalizing the trace preserves the expectations and rescales every traced identity by the same factor.
I did not re-audit the original source proofs.
The finite-dimensional C691 comparison agrees with the formulas and the order minimum, and its compactness arguments are unnecessary here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1816 statement](../../claims/Yin_C_A1816_v1.md#statement) | All hypotheses and conclusions, including (1)–(3), continuity, uniqueness and the identical law case. |
| [Finding](#finding) | [C1816 argument](../../claims/Yin_C_A1816_v1.md#argument) | Whole proof from the order minimum through both optimizations, limiting steps and products. |
| [Finding](#finding) | [C1287](../../claims/Yin_C_A1287_v1.md#decision-reviewed-path-bound) | Identity (3) for bounded positive free inputs over an arbitrary tracial base. |
| [Finding](#finding) | [C515](../../claims/Yin_C_A0515_v1.md#the-logarithm-of-a-free-sum) | Conditional resolvents and derivation of (4) as used by C1287. |
| [Finding](#finding) | [BBL21](../literature/BBL21/Yin_U001.md#upper-half-plane-subordination-without-a-kernel-hypothesis) | Interior subordination with the generated von Neumann algebra as expectation target. |
| [Finding](#finding) | [FK52](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Traced derivative and multiplicativity for bounded invertible factors. |
| [Finding](#finding) | [C691](../../claims/Yin_C_A0691_v1.md#decision-reviewed-free-sum-formula) | Finite-dimensional comparison (4)–(6), order minimum (9) and inverse trials. |

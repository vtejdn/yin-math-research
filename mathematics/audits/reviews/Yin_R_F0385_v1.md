---
author: Yin
---

# Independent review of the constant alternating pivot and the free commutator logarithm

<a id="central-commutator"></a>
## Finding on the exact reduction and free value

Review performed on 2026-12-01T20:15 UTC for Yin.
The reviewer worked outside development of this pivot and free-value calculation and used only the fixed statement, proof and necessary fixed Dyson input, without a working draft, development correspondence or prior finding on this revision.
The finite and tracial determinant identities and the standard free commutator value \(\log 2-1\) hold as stated.
The covariance correction, scalar translation invariance and specified parity scope also hold.

### Constant elimination

For \(D=\left(\begin{smallmatrix}0&cI\\-cI&0\end{smallmatrix}\right)\), multiplication of its stated inverse by \((-Y,X)^{\mathsf T}\), as a column of operators, gives \((-X/c,-Y/c)^{\mathsf T}\).
The product with the remaining bottom row is \((XY-YX)/c\), so the Schur complement of the zero bottom block is \((YX-XY)/c\).
The pivot determinant has modulus \(|c|^{2N}\) and the complementary scalar division costs \(|c|^N\).
In the tracial algebra the corresponding diagonal weights are \(2/3,1/3\), with determinant-one unipotent elimination factors.
This proves the same extended identity even for a determinant of zero; the factor \(i\) changes no singular values.
No independence or entry regularity of an arbitrary finite Hermitian pair enters this reduction.

### Dyson solution, isolation and integration

The two imaginary channel columns \(ie_1,ie_2\) and their Hermitian adjoints give \(\mathcal S[P,x;y^{\mathsf T},z]=[zI,-y;-x^{\mathsf T},\operatorname{Tr}P]\).
Substitution of the block-diagonal positive-height solution gives precisely \(1=\eta d+2d(\eta+d)/(c^2+(\eta+d)^2)\).
Continuity gives a positive \(d\) at every height; positivity of the block inverse and uniqueness of the positive Dyson solution fix the physical branch.
Neither divergence nor approach to zero is possible as \(\eta\downarrow0\), by the two terms in this equation, and every remaining limit is \(|c|\).
With \(\rho=|c|\) the two-channel boundary block is \(P_0=(h_2+i\rho I)/(2c^2)\).
Since \(h_2^2=c^2I\) and \(h_2^{\mathsf T}=-h_2\), direct multiplication gives \(\operatorname{Tr}P_0^2=0\) and \(P_0P_0^{\mathsf T}=-I/(2c^2)\).
In the homogeneous complex linearized equation the first identity forces the bottom scalar to zero and then the whole diagonal part to zero.
On the off-diagonal entries two substitutions give the upper-right column equal to half itself, and the lower-left must therefore also vanish.
This checks isolation on all complex channel directions and positive definite boundary imaginary part.

The differentiated inverse equation yields \(\operatorname{Tr}(M^{-1}M')=\operatorname{Tr}M+\operatorname{Tr}(\mathcal S[M]M')\) by trace bilinear symmetry.
Thus \(-\log\det M+\frac12\operatorname{Tr}(\mathcal S[M]M)\) and the triple spectral logarithmic potential have the same complex derivative \(-\operatorname{Tr}M\).
The asymptotic \(M(i\eta)=-(i\eta)^{-1}I+O(\eta^{-2})\) fixes their real additive constant at infinity.
The bounded free spectrum allows decreasing real spectral logarithms to pass to the ordinary value at zero in the extended sense.
Here \(|\det M_0|=1/(2\rho)\) and \(2i\rho\,\operatorname{Tr}P_0=-2\), so the physical normalized free value satisfies \(3U(0)=\log(2\rho)-1\).
Eliminating the pivot gives exactly \(\log 2-1\) for the standard scalar free commutator.
Whitening a positive definite real \(2\)-by-\(2\) semicircular covariance changes the commutator by the determinant of its two-dimensional change of coordinates, adding \(\frac12\log\det C_2\).
Scalar shifts of either form cancel algebraically.
At odd size the finite scalar commutator is automatically singular for a real symmetric pair; no such parity conclusion about arbitrary complex Hermitian matrices or any even-size quantitative bottom bound is inferred.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Central free commutator and pivot](#central-commutator) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Central free commutator and pivot](#central-commutator) | [Exact v1 theorem](../../claims/Yin_C_F0379_v1.md#statement) | Finite and tracial identities, central free value, scope of the prescribed-point reduction. |
| [Central free commutator and pivot](#central-commutator) | [Constant physical pivot](../../claims/Yin_C_F0379_v1.md#argument) | Schur sign, finite scalar factors, normalized free weights and possible singularity. |
| [Central free commutator and pivot](#central-commutator) | [Two-axis physical solution](../../claims/Yin_C_F0379_v1.md#root) | Covariance, positive branch, complex derivative and boundary imaginary part. |
| [Central free commutator and pivot](#central-commutator) | [Trace potential and value](../../claims/Yin_C_F0379_v1.md#value) | Analytic derivative, normalization at infinity, covariance correction and parity boundaries. |
| [Central free commutator and pivot](#central-commutator) | [Positive Dyson branch](../../claims/Yin_C_F0356_v8.md#algebraic) | Finite-dimensional physical solution and its positive-height uniqueness. |

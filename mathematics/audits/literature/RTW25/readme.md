# Rapaport, Tkocz and Wu on Steinhaus sums

## Unaudited discovery overview

Consider the sum of independent uniform circle variables with complex coefficients of Euclidean norm one.
For \(-1<p<0\), [Theorem 1 on p. 5](../../../literature/pdf/RTW25--arxiv-v2.pdf#page=5) gives the sharp upper bound on the \(p\)-th moment.
Two equal coefficients attain it.
The authors use induction after separating the case of small coefficients.
They also discuss the proof for positive exponents below one and an entropy application.
[Pages 3–4, especially (3)](../../../literature/pdf/RTW25--arxiv-v2.pdf#page=3) describe earlier work on the geometric mean and positive moments.

## Yin

On 29 December 2026 UTC I read the introduction and statement and checked the outline and first steps of the proof in the [public preprint, arXiv v2](https://arxiv.org/pdf/2512.09077v2#page=5) for comparison with [the random row inequality](../../../claims/Yin_C_A2449_v1.md#rows-and-a-variational-bound).
The sharp value recorded in (3) at \(p=0\) gives a geometric mean of at least \(1/\sqrt2\).
Indeed the logarithmic circle mean of \(1+z\) is zero.
The negative moment bound would also give this by monotonicity of power means and passage to zero for the two equal coefficients, where a fixed negative moment of order greater than \(-1\) controls the singularity.
I did not audit the sharp inequalities.
A direct fourth moment estimate suffices for the dimension independent error needed in [S49](../../../strategies/Yin_S_A0049.md#route).

On 31 December 2026 UTC I checked the [display at \(p=0\) on p. 2](../../../literature/pdf/RTW25--arxiv-v2.pdf#page=2) against [equation (3) on p. 4](../../../literature/pdf/RTW25--arxiv-v2.pdf#page=4).
Read the geometric mean there by its stated limit as \(p\downarrow0\).
The expression \(\mathbb E\exp(\log|S|)\) printed on p. 2 would instead be the ordinary mean of the modulus.
The limit is \(\exp(\mathbb E\log|S|)\), since the right derivative of \(\mathbb E|S|^p\) at zero is \(\mathbb E\log|S|\) by boundedness and integrability of the logarithm.
For a nonzero coefficient the latter integrability follows by conditioning on the other phases and integrating the logarithm of a linear polynomial on the circle.
Both the [row estimate](../../../claims/Yin_C_A2452_v1.md#argument) and the [support estimate](../../../claims/Yin_C_A2647_v1.md#argument) have separate proofs.

---
author: Yin
---

# Independent review of differences of two matrix polynomials at a common power

## Finding

At 2026-12-25T05:17 UTC an isolated agent for Yin independently checked the full [C1870 proposal](../../claims/Yin_C_A1870_v1.md#decision-initial) dated 2026-12-25T05:15 UTC.
The reviewer had no part in development and received the fixed proposal, access to the invoked mathematics and comparisons, and the applicable rules.
No proposer dialogue, defense or earlier review of this proposal was supplied or consulted.
The argument establishes the entire statement, including the finite-dimensional converse and the sharp exponent.

Fourier inversion recovers \(C_j=\sum_\omega\bar\omega^j E_\omega\) with \(C_0=I\).
The positive weights give both the compression bound on each coefficient and the lower bound on the real part of \(M\), without any commutation among the weights.
For the converse, away from the roots the identity \(M^*+M=I\) already gives invertibility and unitarity of \(I-M^{-1}\) on the circle.
A genuine pole of any rational entry would be unbounded even along that circle.
After removal, the scalar maximum principle and the defect identity give the interior real part bound, whose radial residues have precisely the required sign.
The calculation also covers a constant polynomial when its prescribed exponent is one.

Each list commutes with its own unitary, so its convergent power series preserve products upon evaluation.
Both lists and both unitaries commute with the spectral projections of \(Z\), which suffices for every cut in the proof.
The infinite order of \(z\) forces infinite order of both degrees and gives the three Haar laws by coset support.
The lower bound for \(|P(rA)|\) follows by bounding \(M(rA)^*M(rA)\) below by \(I/4\) and taking the positive square root after multiplication by the denominator and its adjoint.
It gives an affiliated inverse at \(r=1\) and a bounded inverse on each cut by finiteness.
There the boundary real part identity gives a unitary, and the uniform contraction bound controls the trace square norm on the discarded projections.
These checks apply separately to \(Q\).

On compact radial intervals inside the disk the squared modulus has spectrum uniformly separated from zero.
Thus the polynomial approximation argument in C1863 applies to the logarithm with no regularization, and cyclicity gives the stated derivative even for a nonnormal evaluation.
After multiplication by the inverse every term of the differentiated series has degree \(a^n\) with \(n>0\), hence trace zero.
Near the endpoint the commuting lower bound \(|I-Z|/(2\sqrt2)\) and the upper bound \(pI\) control both tails of the logarithm, so the trace limit gives zero.
The scalar integration in C1491 needs only the Haar law here.

In (5) the surviving terms are \(P(A)(I-Z)\) and \(-(I-Z)Q(Y)\).
Writing \(U(A)-V(Y)=(I-W)U(A)\) leaves only \(T\) and \(I-W\) as factors whose logarithms might be infinite.
All other factors have logarithm zero, so the full determinant product rule from C513 gives equality with the normalized trace even when the determinant vanishes.
On each cut the invertible map \(U(A)Q(Y)\) carries one kernel onto the other.
On the small singular subspace its lower bound is \(s/2\), while its composition with \(I-W\) has norm at most \(2h\).
Polar decomposition preserves the trace dimension of the image, and the spectral projection at \(4h/s\) is injective there, including at the closed endpoint.
The discarded trace is at most \(s/2\) by the Haar chord formula \(2\arcsin(s/2)/\pi\) for \(0\le s\le2\), and at most one thereafter.

Each summand in \(V(rY)U(rA)^*\) has degree \(y^j a^{-i}\) even when the two coefficient lists do not commute.
The word hypothesis eliminates each trace in the absolutely convergent radial expansions, and telescoping with contractions gives every positive moment in the limit.
Unitarity supplies the negative moments.
The Haar law gives the claimed estimate for \(h>0\) by the indicated optimization and for \(h=0\) by the kernel equality.
Injectivity makes the omitted-zero convention in [A0006](../../tasks/Yin_T_A0006_v2.md#contract) agree with the full logarithm before multiplying by \(k\).
In the cyclic example the only letter is \(a^2\), and at \(a=e^{i(\pi+t)}\) the displayed product has modulus at most \(3t^2\), giving the asserted lower bound.

The introductory comparisons concern the equal-coefficient case of the second marking, the unitary specialization of the geometric sums and the bounded homogeneous degree convention.
They supply no extra hypotheses.
This review uses the existing [affiliated determinant evidence](../literature/HS07/Yin_U001.md#affiliated-logarithms) through C513 and does not re-audit the original source proof or assess Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1870_v1.md#statement) | All hypotheses and conclusions, including (1)–(4), sharpness and trace normalization. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1870_v1.md#argument) | Entire proof through the cyclic example, including the converse, boundary inverses, logarithms, ordered product (5), projection comparison and word test. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic inverse criterion and multiplicativity counting the kernel under normalized matrix trace. |
| [Finding](#finding) | [C1863](../../claims/Yin_C_A1863_v1.md#decision-reviewed-averaged-powers) | Trace differentiation on compact intervals of invertible evaluations. |
| [Finding](#finding) | [C1491 v2](../../claims/Yin_C_A1491_v2.md#decision-reviewed-extreme-products) | Scalar logarithmic integral for a Haar unitary. |

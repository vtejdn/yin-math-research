---
author: Yin
---

# Independent review of the dyadic affine tensor product example

## Finding

At 2027-01-01T00:21 UTC an isolated agent outside proof development reviewed the entire statement and argument of [C2854 v1](../../claims/Yin_C_A2854_v1.md#statement) for Yin.
The reviewer received the fixed mathematical text and the selected inputs below, without development dialogue, author defenses or earlier assessments.
All four assertions and the failure of tensor product stability follow at the stated scope.
The coefficient representation has no asserted realization by integral group-ring matrices, so this finding does not decide the [A0006 v2 lower bounds](../../tasks/Yin_T_A0006_v2.md#contract).

### The two factors

The doubling law gives \(g_0g_1=(2,2)=txt\), hence \(g_2=(-1/2,-2)\), in agreement with both pencil inputs.
A finite-order element has height zero and then vanishes in the torsion-free translation group.
A nontrivial finitely generated subgroup maps onto its nonzero cyclic height image or lies in a single \(2^{-m}\mathbb Z\) and is itself infinite cyclic.
Thus C513 applies with complex coefficients, including rectangular and singular matrices, and C2849 supplies amenability.

Every retained tree has positive depth.
For each fixed letter the selected children are distinct, and inputs there with root input zero fill exactly the nonleaf space.
Its trace in a block is \((b_r-1)/(3b_r)\), so the probability average and the rank after invertible similarity both lie strictly between zero and \(1/3\).
In a block deep enough, the matrix entry from \(vi_1\cdots i_d\) to \(v\ne o\) reads the coefficient of \(B_{i_1}\cdots B_{i_d}\) in any polynomial of degree at most \(d\).
No shorter word contributes, and the root term never acts along this path.
Such blocks have positive weight for every \(d\), including zero.
Taking adjoints reverses the words and conjugates the coefficients, giving freeness of the other copy.
In the tracial free product with the uniform probability space on \([1,2]\), C2852 sends the two distinguished copies to the indicated similarity and its adjoint.
Its injectivity therefore gives all six free letters.
Each matrix over the restricted \(R\) lifts by its polynomial expressions to the full product in C2851.
Restriction and renormalization preserve its finite inverse moment off zero, which bounds the negative logarithm by \(\alpha^{-1}M_\alpha\).
This checks the rectangular determinant hypothesis of C2852, and boundedness controls the positive logarithm on each side.

### The affiliated expressions

On affiliated columns the image of \(a^*\) is the initial support module of \(a\).
The equation \(a^*(ay-v)=0\) then forces \(ay\) to be the range projection applied to \(v\), giving exactly \(y=a^\dagger v\), including for rectangular \(a\) with kernel.
Recursion through the finite expressions and their adjoints leaves a bounded system over the original star algebra.
The graph isometry \(\binom{I}{X}(I+X^*X)^{-1/2}\) has the prescribed affiliated image since the right factor is invertible there.
Thus the coordinate compression of the system kernel has the graph as support, and compressing both positive operators to either diagonal block preserves equality of kernels.
The smaller form then has at least as many small positive singular values after taking square roots.
Restricting either stack to the system kernel retains its entire kernel, so the dimension comparison for \([0,a]\) survives subtraction of the zero mass.
The thresholds of C516 (1) at \(t=e^u\) for the input and \(t=e^{-u}\) for the output are both \((1+e^{2u})^{-1/2}\le e^{-u}\).
Integration for \(u>0\) bounds both tails by finite negative logarithms of bounded stacks without any group-specific step or rank completion.

### The two substitutions

For each fixed ordinary tuple the root is invertible almost everywhere by C2850, including in the exceptional finite set of blocks where the nonzero Laurent determinant can have circle zeros.
Triangularity with identity on the other diagonal blocks gives injectivity on the product.
The tensor flip gives a matrix over \(R\) with summed external trace, so the omitted-zero moment of C2851 is the full inverse moment for this tuple.
For the regular tuple each deleted block has finite logarithm.
The retained normalized block logarithms are at most \(-N_r^{7/32}/2\) with weights proportional to \(N_r^{-1/8}\), forcing divergence since \(N_r^{3/32}\) grows, while the pencil is bounded and each block is injective.
The trace-preserving inclusion into the free extension preserves these distributions.
For invertible bounded \(S\), the Gram form of \(ST\) lies between \(\|S^{-1}\|^{-2}T^*T\) and \(\|S\|^2T^*T\) with the same kernel.
Applying the same comparison to adjoints handles right multiplication because their positive singular measures agree.
Consequently similarity changes inverse moments by bounded factors and logarithmic tails by at most finite additive constants, in both directions.

The cited project inputs cover the uses identified here.
The review checked their interfaces and the indicated construction and graph passages, taking the other results as stated.
It did not re-audit their underlying proofs or external sources.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2854 statement](../../claims/Yin_C_A2854_v1.md#statement) | All four assertions, traces, quantifiers and tensor product consequence. |
| [Finding](#finding) | [C2854 argument](../../claims/Yin_C_A2854_v1.md#argument) | Whole construction, both closures and both substitutions. |
| [Finding](#finding) | [C2851 statement](../../claims/Yin_C_A2851_v1.md#statement) | Rectangular inverse moments and the regular pencil. |
| [Finding](#finding) | [C2851 trees](../../claims/Yin_C_A2851_v1.md#the-root-and-the-edges) | Edges, depths, weights, restriction and normalized logarithms. |
| [Finding](#finding) | [C2852 statement](../../claims/Yin_C_A2852_v1.md#statement) | Free product embedding and determinant class transfer. |
| [Finding](#finding) | [C2850 statement](../../claims/Yin_C_A2850_v1.md#statement) | Ordered triple and arbitrary finite substitutions. |
| [Finding](#finding) | [C2850 roots](../../claims/Yin_C_A2850_v1.md#inverse-moments-at-finite-substitutions) | Almost everywhere injectivity for every block at a fixed tuple. |
| [Finding](#finding) | [C516 estimates](../../claims/Yin_C_A0516_v1.md#regular-closure-and-scalar-extension) | Equation (1) with zero omitted. |
| [Finding](#finding) | [C516 graph](../../claims/Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | Graph construction and spectral comparisons for a general bounded star algebra. |
| [Finding](#finding) | [C513 statement](../../claims/Yin_C_A0513_v1.md#statement) | Complex group-ring matrices for a locally indicable group. |
| [Finding](#finding) | [C2849 statement](../../claims/Yin_C_A2849_v1.md#statement) | Doubling group law and amenability. |

---
author: Yin
---

# Independent review of the nine-term element and the ball-matching traces

## Finding

At 2027-01-01T00:30 UTC an isolated agent for Yin independently checked the full statement and argument of [C2856 v1](../../claims/Yin_C_A2856_v1.md#statement).
The agent had no part in development and received the fixed mathematics and the inputs listed below without prior findings or development discussion.
The argument establishes all the stated conclusions with the indicated results of C2854, C2855 and C1744 taken as given.
This review checks their use here and makes no independent finding on their underlying proofs.
The divergence occurs for a changed trace, so it leaves the [regular representation questions](../../tasks/Yin_T_A0006_v2.md#contract) open.

### Group and polynomial

Conjugation by \(t\) and its inverse preserves the union of the increasing cyclic subgroups, and the dyadic image of the resulting normal form detects the identity.
This proves the claimed presentation, with four cross commutators for the direct product.
In a free group the reduced loops at the subgroup coset identify with the subgroup, and collapsing a spanning tree leaves freely generating edges.
Thus any nontrivial finitely generated subgroup of the product has a nontrivial finitely generated projection mapping onto \(\mathbb Z\).
Torsion-freeness follows coordinatewise.
The eight nonconstant free words are \(v^a u v^j u\) for \(a=4,8\) and \(0\le j\le3\).
They remain distinct at \(j=0\), and each pair of opposite signs cancels in the augmentation.
The identity coefficient and positivity of the words allow the full-logarithm estimates of C2855 with \(B=3+2\sum_i\|Y_i\|\).
The regular logarithm is at least zero, and the lower bound for \(\sigma\) is finite for every bounded independent substitution.
Faithfulness excludes a kernel in each case.

### The fixed representation

Multiplying out the inverse of \(I+L\) gives the displayed top row and bottom row \((A^*D,I-A^*DA)\).
All entries belong to the separate coefficient closure since the one-by-one block \(I+AA^*\) has a bounded inverse.
Skew-adjointness gives the unitary Cayley transform, hence the two block matrices define a unitary representation.
The phase difference in \(E\) equals one on the first coordinate and vanishes on the remaining seven.
Since \(W^j e_0=e_j\) for \(0\le j\le3\), the first entries of \(UW^j\) are \(2D-I\) at zero and \(-2DC_{j-1}\) otherwise.
Adding the identity therefore gives (3) with the common factor on the left.

For upper row \((2DP(Y),B')\) and lower row \((0,I)\), subtracting \(B'\) times the lower row and scaling the first row by \((2D)^{-1}\) are bounded invertible left operations.
For each such multiplier \(H\), the form bounds
\[
 \|H^{-1}\|^{-2}T^*T\le T^*H^*HT\le\|H\|^2T^*T
\]
compare the singular distributions by spectral subspace dimension, with identical kernels.
The resulting diagonal operator has the distribution of \(P(Y)\) weighted by \(1/8\) plus the identity on the complement, retaining the external matrix trace sum.
Thus C2854 gives injectivity and divergence at the group triple and a finite inverse moment at each complex matrix triple.
Its closure result also covers every rectangular coefficient matrix after expansion of the eight coordinates.

### Quantifiers and traces

For a fixed rectangular \(T\) over the regular free group, C1744 gives semialgebraicity even after specializing arbitrary complex coefficients and subtracting the constant kernel trace.
The integrand on positive singular values is \(s/(s+v^2)\), bounded by one and tending to zero.
For \(T\ne0\) the graph has empty interior, so each nonempty piece in a finite union of basic sets with equalities and strict inequalities requires a nonzero polynomial equality.
Their product gives the needed relation.
After removing the common power of \(s\), its specialization at \(s=0\) is nonzero and vanishes at \(f=0\).
If this root has order \(h\), the bounded remainder gives \(f(s)=O(s^{1/h})\).
The mass in \((0,r]\) is at most \(2f(r^2)\), so dyadic summation works for \(0<\alpha<2/h\).
The zero matrix has no positive singular mass.

For a complex matrix triple, \(Z(Y)\) is itself a matrix over \(\mathbb CF\), so the inverse moment off zero from C2855 applies to \(\sigma\) together with the kernel exclusion above.
One may take a common smaller exponent for the three laws after fixing \(R,Y\).
All three give finite logarithmic tails off zero on arbitrary bounded coefficient matrices over the group algebra.
The graph argument of C2854 applies to that unital star algebra because its two bounded stacks are again such rectangular matrices.
The assertion for the separate \(K\) closure is covered directly by C2854.
For the group substitution the positive \(\rho\) weight preserves divergence because the whole operator is bounded and each summand is injective.

The correcting trace in parentheses in (4) matches every word on the ball, including the identity.
Tensoring preserves agreement for all the indicated \(K\) coordinates.
The regular product weight \(1-\gamma/2\) gives faithfulness, and subtracting the regular product trace gives \(\gamma\) times a difference of states, hence the bound \(2\gamma\|a\|_{\max}=2^{-R}\|a\|_{\max}\).

### Both weight bounds

The two integer shears alternate the strict cones as stated.
After cyclic reduction a mixed alternating word beginning with the first shear and ending with the second sends \((1,0)\) to a vector with nonzero second entry, while pure nonzero powers are visibly nonidentity.
Each generator and inverse has maximum absolute row sum three.
The modulus exceeds every absolute entry of the difference from the identity for lengths at most \(2R+2\).
Thus the new right regular graph has the required absence of short reduced closed walks.
With \(q=3^{2R+2}+2\), the cycle construction gives \(n_w\le R+2Rq^4\) and \(l\le 2(3^R-1)\) by counting nonempty reduced words.
The first Fourier coefficient of the tilted Haar density still gives \(m_wc/n_w\), including for proper powers.
Hence \(\eta\ge 1/(8(3^R-1)(R+2Rq^4))\), and \(\epsilon/(1/2-\epsilon)=\eta\) allows all required prescriptions.
Since \(\eta\le1/4\), we have \(\gamma\epsilon\ge 2^{-R-1}(2\eta/5)\ge e^{-cR}\) for an absolute \(c\) and every \(R\ge1\).

For the converse, the two words killed by \(\rho\) freely generate by the surviving alternating blocks.
For any two of the \(2^n\) distinct positive words \(w,w'\), the length of \(w^{-1}w'\) is at most \(52n\le R\).
For their average \(a\), only the \(2^n\) diagonal pairs contribute to the trace of \(a^*a\), giving \(2^{-n}\) even when \(n=0\).
Since \(\rho(a^*a)=1\), positivity bounds any weight of \(\rho\) by this quantity.
The regular law gives positive rank to \(1-v^{24}\) by faithfulness, whereas \(\rho\) gives rank zero.
Their positive weights give strict fractional rank.

### Source scope

The supplied project inputs cover the nonlocal mathematical steps.
The subgroup argument and the freeness of the two integer shears are local proofs of familiar results associated with Nielsen–Schreier and Sanov, respectively.
The reviewed text supplies no bibliographic locators for those identifications.
Verification of those attributions remains separate from the mathematical finding and outside the supplied inputs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2856 statement](../../claims/Yin_C_A2856_v1.md#statement) | All hypotheses, substitutions, trace conventions, quantifiers and conclusions. |
| [Finding](#finding) | [C2856 argument](../../claims/Yin_C_A2856_v1.md#argument) | Whole proof, including both weight estimates and all uses of the given inputs. |
| [Finding](#finding) | [C2854 statement](../../claims/Yin_C_A2854_v1.md#statement) | Given group, coefficient triple, inverse moments, divergence and separate determinant classes. |
| [Finding](#finding) | [C2854 graph argument](../../claims/Yin_C_A2854_v1.md#both-logarithmic-tails) | Applicability to the represented bounded group algebra. |
| [Finding](#finding) | [C2855 statement](../../claims/Yin_C_A2855_v1.md#statement) | Given interpolation, inverse moments off zero and logarithmic bounds. |
| [Finding](#finding) | [C2855 cycle construction](../../claims/Yin_C_A2855_v1.md#isolating-one-cyclic-word) | Short walks and size after replacing the auxiliary graph. |
| [Finding](#finding) | [C2855 trace adjustment](../../claims/Yin_C_A2855_v1.md#adjusting-a-single-trace) | Fourier coefficient, normalization and admissible weight. |
| [Finding](#finding) | [C1744 statement](../../claims/Yin_C_A1744_v1.md#statement) | Given semialgebraicity of the regular resolvent trace in (1). |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Comparison with the required regular law only. |

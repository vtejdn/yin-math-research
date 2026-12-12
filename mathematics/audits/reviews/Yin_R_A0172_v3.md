---
author: Yin
---

# Independent review of subgroup intersections and multiplication over the normal subgroup

## Locally indicable quotients

At 2026-12-12T21:12 UTC I independently reviewed for Yin the entire [statement](../../claims/Yin_C_A0158_v3.md#statement) and [argument](../../claims/Yin_C_A0158_v3.md#argument) of the [21:09 UTC candidate](../../claims/Yin_C_A0158_v3.md#decision-locally-indicable-quotients) in the working tree.
I had no part in developing or repairing the proof.
I received the fixed candidate and the review assignment without drafts, development dialogue, author defenses or prior verdicts on this argument.
I reconstructed the proof from its hypotheses and mathematical inputs before consulting the earlier project reviews of the inputs.

Both directions of (1), the two specializations, (2) and the equivalence for every \(L\le N\) are established under the stated assumptions.
I found no unresolved mathematical dependency or missing attribution in the uses checked below.

### Actual ambient rings and source conventions

The [subgroup inclusion](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) acts by identical copies on the right cosets, preserving spectral projections and reflecting triviality of kernels of an operator and its adjoint.
This verifies reflection of affiliated units and agreement of all scalar inversion steps.
For (3), the Fourier vector of the bounded transform is supported in both subgroups.
The trace-preserving expectation onto their intersection therefore fixes the transform, since \(\delta_e\) is separating.
The inverse transform is defined in that affiliated algebra because \(1-F(x)^*F(x)=(1+x^*x)^{-1}\) has full support.
This argument applies to arbitrary discrete groups, including the auxiliary group with torsion.

I checked [JZLA20, arXiv v4](../literature/JZLA20/Yin_U001.md#atiyah-proof), p. 2 and Proposition 6.5 on pp. 31–32, and [LL18, arXiv v3](../../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface), pp. 9–10, Definition 2.2 and Theorem 2.3(3), against the originals.
On Hilbert space, inversion of the group basis and transposition of the matrix indices convert row right convolution to column left convolution with the group elements inverted.
This bijection on matrices preserves the kernel trace, and the rank is the domain size minus that trace.
For the algebraic row convention the kernel of right multiplication by \(A\) consists of rows fixed by right multiplication by the kernel projection of \(AA^*\), by taking adjoints.
Its module dimension is the same unnormalized projection trace.
Inversion of the group basis exchanges the two regular representations and carries the generated group algebras and affiliated closures to each other.

Local indicability rules out finite nontrivial cyclic subgroups of \(G/N\), so every element of finite order in \(G\) lies in the torsion-free kernel \(N\).
For every finitely generated \(P\le G\), the subgroup \(P\cap N\) inherits the complex rank assertion by the coset decomposition, and \(P/(P\cap N)\) embeds into \(G/N\).
Proposition 6.5 thus applies with field \(\mathbb C\), and LL18 gives a division ring for \(P\).
Every scalar rational expression and every group-ring matrix involves finitely many group elements.
Reflection of units and preservation of ranks therefore give the required conclusions in the full affiliated rings even for uncountable groups.
This reduction imposes no finite support condition on the later \(u_i\in U_N\).

### Cyclic fractions and minimal expressions

In any cyclic quotient used here, the common right multiplier \(b\) in the proof is a unit of the affiliated coefficient ring.
The inequalities \((a_i b)^*(a_i b)\le 1\) give bounded coefficients whose translates have disjoint Fourier supports.
Cancellation of \(b\) proves the stated right independence, including over \(U_{K'}\) for the quotient of \(AN\).
Conjugation supplies the skew relation.
Right multiplication by a fixed nonzero polynomial is injective and left linear over the coefficient division ring.
The two spaces in the common multiple argument therefore have total dimension \(2m+2>2m+1\), also for \(m=0\).
Shifting each Laurent polynomial on the left first gives the same conclusion.
Common left multiples allow both addition and multiplication of left fractions, and taking the inverse exchanges numerator and denominator for a nonzero fraction.
Minimality of the division closure and containment in \(D_P\) identify this ring with \(D_P\).
The lowest monomial is invertible, so geometric inversion of the remaining positive-degree perturbation embeds these fractions faithfully into the skew series ring.

I checked JZLA20, pp. 20–29, in particular [Lemma 4.3 and Theorem 4.4](../literature/JZLA20/Yin_U001.md#rational-complexity) and [Proposition 5.1](../literature/JZLA20/Yin_U001.md#key-induction).
The tree is invariant under enlargement for a fixed expression, giving \(T_G(x)\le T_P(x)\) for \(x\in D_P\).
Multiplication back by a homogeneous unit's inverse proves equality of the minima under right translation.
The fraction embedding preserves all evaluations, including the zero convention, and identifies the division closure in the series ring with its image.
For a finitely generated \(P\) surjecting onto \(\mathbb Z\), take \(E=\mathbb C\), the regular coefficient ring \(D_K\), the automorphism \(\operatorname{Ad}_t\), and the ambient ring \(D_K((t;\operatorname{Ad}_t))\).
The lower-complexity invertibility hypothesis holds for any chosen comparison element in the embedded division ring.
The equality clause on p. 26 applies to **every** minimizing expression for a nonzero homogeneous element.
Neither local indicability of \(P\) nor finite generation of \(K\) is required.
The inverse step uses the [recorded corrections](../literature/JZLA20/Yin_U001.md#source-corrections) on pp. 28–29, in particular \((a t^k)^{-1}=\operatorname{Ad}_{t^{-k}}(a^{-1})t^{-k}\).
I accept the established source results with the [recorded foundational scope](../literature/JZLA20/Yin_U001.md#external-foundations), without a fresh recursive proof audit of the tree and source theorems, the rank extension results or LL18.

### The two graph maps

For any \(C\le P\), translation of the lamp at \(C\) by \(P\) generates the entire direct sum.
Thus \(J\) is finitely generated when \(P\) is, even for infinite index and infinitely generated \(C\).
Projection to \(P\) first forces equality of the two group arguments, and cancellation of the two lamps then means \(aC=C\).
This gives exactly the common copy of \(C\).

I checked the [specialization argument](../../claims/Yin_C_A0143_v1.md#preservation-of-formal-identities) and reused its [independent review](Yin_R_A0169_v1.md#analytic-specialization) for the unchanged injectivity theorem.
It applies with coefficient group \(J\) and central variable \(z\), with no division ring assumption on \(D_J\).
In the map of series, the factor \(t^j\) in each coefficient implements the twist, and only finitely many pairs contribute to any product coefficient.
The group ring maps into Laurent polynomials and \(z^{-1}\) belongs to the scalar division closure of \(\mathbb CJ[z]\).
Every required nonzero rational inverse already has a formal inverse under the series map.
Thus both images of \(D_P\) lie in the same specialization domain.

On \(D_P\) each composite agrees with the affiliated graph inclusion by equality on the group ring and uniqueness of inverses.
The graph inclusions agree on all of \(U_C\) by their common subgroup representation.
For \(y\in D_P\cap U_C\), injectivity gives equality of the formal series, then equality of each pair of coefficients in \(U_J\).
Applying (3) and pulling back by the first inclusion yields (4).
No convergence of the series of operators is required.
Indeed the terms \(2^jt^j\) in the example have modulus \(2^j\) and fail to tend to zero in measure.

### Simultaneous induction and recovery of the fraction

The [bounded transform translation](../../claims/Yin_C_A0148_v1.md#a-cyclic-intersection-in-a-locally-indicable-group) follows from unitary covariance of functional calculus and works for any \(H\).
For \(x\ne0\) the Fourier vector of \(F(x)=F(b)g\) is nonzero, giving \(h=sg\in H\cap Ag\).
Then \(y=xh^{-1}\in D_A\cap U_{A\cap H}\) and \(\gamma=\beta\lambda s^{-1}\) is over \(V_A\).
The two comparisons in (5) prove its minimality there.
If \(A\le N\), then \(A\cap H\le B\) and the premise for \(B\) suffices.
This includes the trivial source image.

Otherwise the quotient map \(AN\to AN/N\) is already surjective on \(A\), so the induced height has the same image on \(A\) and \(AN\).
The inclusion \(D_K\subseteq D_{K'}\) is compatible with conjugation by \(t\), so the two formal expansions agree.
Equality in (6) at the \(A\)-level would put \(\gamma\) in \(\operatorname{Rat}(V_K)t^j\).
Consequently \(\alpha=\gamma h\) belongs to \(\operatorname{Rat}(V_K)V_G\), forcing its original source into \(V_K\) by Theorem 4.4(iii).
This contradicts surjectivity on \(A\).
The resulting strict decrease is in the global well-order even if the subgroup changes.

By (4) and the Fourier support of \(F(y_j)\), every nonzero term has degree in \(\chi(C)\).
The zero image would force \(y=y_0\ne0\), contradicting strict decrease.
For image \(d\mathbb Z\) with \(d>0\), the lift \(w\in C\) gives \(y_{dm}w^{-m}\in D_K\cap U_{H\cap K'}\) for every integer \(m\).
Since \(N\le K'\), the new subgroup \(L=H\cap K'\) still satisfies \(L\cap N=B\).
Right translation preserves complexity, so the simultaneous induction applies to each nonzero coefficient separately.
No equality \(A\cap B=B\) or common bound below the current tree for all these coefficients is needed.

After shifting the denominator on the left, its nonzero constant survives restriction to degrees divisible by \(d\).
Those degrees of the product involve only retained terms because the series of \(y\) has support in \(d\mathbb Z\).
Rewriting in powers of \(w\) preserves independence by their distinct heights.
The element \(w\) normalizes \(K'\) and \(L\), hence also \(D_L\).
Thus the factors \(\rho^i(c_{n-i})\) on the right of \(p_i\) lie in \(D_L\).
A right \(D_L\)-linear functional taking \(p_0\) to \(1\) can be applied to each finite coefficient equation.
This step requires neither multiplicativity nor commutation with \(\rho\).
The resulting identity (7) holds in the faithful series representation of \(D_{AN}\), with both polynomials in \(D_H\) and nonzero denominator.
Inverting in \(D_H\) gives \(y\in D_H\) and then \(x=yh\in D_H\).

The right-to-left implication of (1) gives the normal case by \(H=N\), since then \(B=N\).
Applied to \(B\lhd H\), it gives \(D_H\cap U_B=D_B\) since \(B\) inherits the kernel hypotheses and \(H/B\) embeds into \(G/N\).
If \(D_G\cap U_H=D_H\), we now have \(D_N\cap U_B\subseteq D_H\cap U_B=D_B\).
The other inclusions follow from the subgroup maps, and \(N=\{e\}\) gives the locally indicable case.

### Multiplication and its scope

Expansion in a left \(D_N\)-basis of \(U_N\) gives a finite independent family from any nonzero tensor in the kernel.
A shortest dependent family over \(D_G\) has every coefficient nonzero, and cancellation of the first coefficient after left normalization forces uniqueness of the normalized relation.
The family of size one is impossible since a nonzero coefficient is a unit.
The finitely generated \(A\) contains each source image and each residual group element \(g_i\), so every chosen \(\alpha_i\) remains minimizing over \(V_A\).
For \(A\le N\) the relation already contradicts independence.

Otherwise clearing one common left denominator and writing right coefficients puts \(\sum_i a_{ni}u_i\) in \(U_{K'}\), since \(N,K\le K'\).
Independence of the powers separates the finitely many heights.
Some \(a_{n1}\ne0\) because \(x_1=1\), so uniqueness gives \(x_i=a_{n1}^{-1}a_{ni}\in D_K\).
The degree-zero case of Proposition 5.1 puts the chosen \(\alpha_i\) over \(V_K\).
The least-source property forces each \(A_i\le K\), and cancellation of the nonzero value of \(\beta_i\lambda_i\) puts \(g_i\) in \(D_K\cap G=K\) by Fourier support.
This contradicts the choice of height on \(A\) and proves (2).

For \(L\le N\), associativity identifies the multiplication map with extension of the map into \(U_N\) followed by (2).
As a nonzero free right \(D_N\)-space, \(D_G\) preserves and detects injectivity by direct sums.
This proves the asserted equivalence.
The separation of heights depends on \(N\le K'\) and supplies no general injection for an arbitrary subgroup \(H\).
For \(N=G\) the kernel hypothesis already assumes the [Atiyah assertion](../../tasks/Yin_T_A0001_v1.md#contract) for \(G\).
The earlier [countable support criterion](../../claims/Yin_C_A0158_v2.md#statement) is contextual only.
This finding addresses the fixed intermediate Claim and leaves the unrestricted Task open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Locally indicable quotients](#locally-indicable-quotients) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Locally indicable quotients](#locally-indicable-quotients) | [Statement](../../claims/Yin_C_A0158_v3.md#statement) | All stated groups and subgroups, both directions of (1), its special cases, (2) and the equivalence for subgroups of the kernel. |
| [Locally indicable quotients](#locally-indicable-quotients) | [Argument](../../claims/Yin_C_A0158_v3.md#argument) | Whole proof, including subgroup and cyclic coordinates, the graph comparison, simultaneous induction, fraction recovery and the shortest relation. |
| [Locally indicable quotients](#locally-indicable-quotients) | [Subgroup inclusions](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Affiliated embeddings, unit reflection and scalar division closures. |
| [Locally indicable quotients](#locally-indicable-quotients) | [Division criterion](../../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) | LL18, Theorem 2.3(3), for the complex matrix convention and torsion-free subgroups. |
| [Locally indicable quotients](#locally-indicable-quotients) | [Quotient theorem](../literature/JZLA20/Yin_U001.md#atiyah-proof) | Proposition 6.5 with torsion-free kernel satisfying complex strong Atiyah and locally indicable quotient. |
| [Locally indicable quotients](#locally-indicable-quotients) | [Rational complexity](../literature/JZLA20/Yin_U001.md#rational-complexity) | Well-order, formal evaluation, subgroup and unit comparisons and the least finitely generated source. |
| [Locally indicable quotients](#locally-indicable-quotients) | [Coefficient complexity](../literature/JZLA20/Yin_U001.md#key-induction) | Proposition 5.1 in the skew series division ring, including every minimizing expression in the equality case. |
| [Locally indicable quotients](#locally-indicable-quotients) | [Central specialization](../../claims/Yin_C_A0143_v1.md#decision-analytic-laurent-specialization) | Injectivity on the scalar division closure of central polynomials over the auxiliary group ring. |
| [Locally indicable quotients](#locally-indicable-quotients) | [Cyclic intersection](../../claims/Yin_C_A0148_v1.md#a-cyclic-intersection-in-a-locally-indicable-group) | Bounded transform and coset translation, checked for the present arbitrary subgroup. |

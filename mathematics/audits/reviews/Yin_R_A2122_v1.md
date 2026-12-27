---
author: Yin
---

# Triangular changes of signed incidence equations

## Finding

At 2026-12-27T22:35 UTC I independently reviewed the [initial decision of C2153 v1](../../claims/Yin_C_A2153_v1.md#decision-initial) dated 2026-12-27T22:32 UTC for Yin.
I was a separate agent outside proof development and received the fixed proposal without development discussions, defenses or prior findings on it.
I formed my mathematical judgment from the statement, argument, relevant contracts and mathematical inputs before consulting the selected decisions and review coverage of the five dependencies.
I find the entire statement proved, with the input width taken in the orientation to which the path hypothesis applies.
This covers special classes relevant to [A0001](../../tasks/Yin_T_A0001_v1.md#contract), [A0003](../../tasks/Yin_T_A0003_v3.md#contract) and [A0006](../../tasks/Yin_T_A0006_v2.md#contract).
The general integrality, finite-rank criterion and lower-bound questions remain outside this finding.

### The two kernels and the finite components

A tree edge determines either unknown from the other by a scalar times a left translation.
A singleton equation kills its component, and each remaining constraint, including a loop, acts on the common root value by \(hx=c_hx\).
On a nonzero solution unitarity gives modulus one and applying any relation to that solution gives the character law.
The absolute values are constant on each \(H_i g\), so square summability forces \(H_i\) finite.
Conversely the conjugated character average fixes exactly the required vectors, with trace \(1/d_i\).
Writing \(a_i=W_i^*W_i\), the component projection is \(W_i p_i W_i^*/a_i\), since \(a_i\) is a positive scalar.
Disjoint supports give nullity \(\sum_i 1/d_i\), including isolated columns, so torsion-freeness gives integer rank.

For \(F=L^{-1}\) and \(P=\pi_{\ker D}\), the projection onto \(\ker T\) is
\[
  Q=FP(PF^*FP+I-P)^{-1}PF^* .
\]
Triangular substitution puts \(F\) over the group ring and gives a bounded isomorphism on the two kernels.
The filled compression is bounded below, and \(T^*T+Q\) is injective even when \(T\) has nonclosed range.
The Gram inversion argument checked in [R1952](Yin_R_A1952_v1.md#finding) puts both inverses in matrices over the actual division closure, the second as an affiliated inverse.
Thus \(T^\dagger=(T^*T+Q)^{-1}T^*\) and \(I-TT^\dagger\) give the asserted relative inverse and adjoint kernel projection.
All label calculations extend from the countable support subgroup by identical copies on right cosets, preserving the trace at the identity and the rational operations.

In the signed case \(a_i=s_i\) and all consistent character values are signs.
After the tree changes all entries belong to \(\mathbb ZH_i\), with one kernel dimension in the finite regular representation and no zero coordinate in its generating vector.
For \(a=s_i d_i\), any \(a-1\) columns are independent because a dependence would give a nonzero kernel vector with a zero coordinate.
Each column deletion therefore contributes the square of at least one nonzero integer minor of size \(a-1\) to the product of nonzero Gram eigenvalues by Cauchy–Binet.
The product is at least \(a\), also for \(a=1\).
The trace divides the finite regular matrix trace by \(d_i\), yielding \((\log a)/(2d_i)\) after passing to singular values.
The kernel-free components use C1881 (1) with trivial stabilizers, as verified in [R1844](Yin_R_A1844_v1.md#finding).
These estimates give (3), including the case of no retained components.

### The compressed determinant

Permuting the intermediate coordinates only relabels components.
In the selected first rows, lower triangularity of \(F\) and disjoint supports of \(W_i\) give a lower triangular \(B\) with unitary diagonal.
Thus \(pW^*F^*FWp+I-p\) dominates the boundedly invertible \(pB^*Bp+I-p\).
For the last column write \(Bp=[X,Y]\) and let \(E\) project onto the last output row.
Then \(Y^*Y=p_{\rm last}\) and \(YY^*\le E\).
The last diagonal block of the filled Gram is the identity, and its Schur complement is
\[
 X^*(I-YY^*)X+I-p_{\rm prev}
 \ \ge\ X^*(I-E)X+I-p_{\rm prev},
\]
where \(p_{\rm prev}\) is the sum of the preceding domain projections.
The right side is exactly the smaller filled Gram.
Both eliminating shears have logarithm zero by conjugacy to their inverses, and logarithmic monotonicity now gives (4) by induction from dimension zero.

In C2149 (4) take \(Y=D^*\), multiplier \(L^*\) and \(q=I-P\), the projection onto the closure of the range of \(D^*\).
The complementary multiplier is \((L^*)^{-*}=F\), and \(\mathcal P(L^*)=0\) by triangular elimination.
The identity checked in [R2118](Yin_R_A2118_v1.md#finding) uses the Gram filled on the kernel, so no closed-range assumption or product rule for singular omitted-zero determinants enters.
The isometry \(J\) transfers the remaining compression from \(P\) to \(p\).
On the filled Gram the two factors from the normalization of \(J\) are both \(\operatorname{diag}(s_i^{-1/2}p_i)+I-p\).
Together they subtract \(\sum_i(\log s_i)/(2d_i)\) after taking half the trace logarithm, leaving exactly the lower bound in (1).

### Positive spectrum and paths

The inverse image by \(L\) of the \(D\)-subspace above \(u\) has dimension \(\operatorname{rk}D-b_D(u)\).
Since \(L\) is invertible, intersecting with its subspace above \(v\) costs at most \(b_L(v)\).
Every nonzero \(x\) in the intersection satisfies \(\|Tx\|>u\|Lx\|>uv\|x\|\).
Projection onto the \(T\)-subspace above \(uv\) is therefore injective there, so equality of ranks gives \(b_T(uv)\le b_D(u)+b_L(v)\).
C1881 (1) applies to \(D\) with \(M=n\) and, under the extra incidence assumption, to signed \(L\) with the same \(M\).
Taking \(u=v=\sqrt t\) gives the constant \(8n\).
For \(D=L=I-J_n\) each factor differs from \(I-S_n\) by rank one, hence the squares differ by rank at most two.
The cyclic low subspace at fixed \(0<t<1\) has limiting fraction at least \(\sqrt t/\pi\) by the stated arc.
Its intersection with the kernel of the difference loses at most two dimensions and maps injectively to the triangular low spectral subspace by projection.
All triangular singular values are positive, so taking \(n\) to infinity first excludes any uniform \(Cn t^\alpha\) bound with \(\alpha>1/2\).

An excess-output path allowed on the right has two outputs and one input, or is an isolated output.
Moving its column or zero row to \(B\) leaves at most one term per row of \(B\), preserving the two-term bound for \(N_1B\) before collection.
Every remaining nontrivial block is square starting at an output, or becomes square by extracting the first input of an excess-input path.
The same extraction supplies the diagonal for an isolated input.
Ordering from the chosen endpoint gives a monomial diagonal with at most two entries per row, and adjoining zero columns at the new rows leaves the product unchanged.
This proves (2) with the original input width.
Polar decomposition preserves the positive singular law under adjunction, exchanging the widths and kernel roles.
For path factors the two excluded excesses each first occur at four edges.
In the construction checked in [R2119](Yin_R_A2119_v1.md#finding), a binary sum gives the three-row block of \(U\) and a defined quantity used twice gives the transposed block of \(V\).
For example the circuit computing \(q=x+x\) then \(q+q\) has both features even after allocating the separate signed slots.
This verifies simultaneous occurrence without asserting a failure for that particular circuit.

### Source coverage

I found no missing substantive source input.
I checked the bounded square multiplicativity used in C513 against [R456](Yin_R_A0456_v1.md#finding), the [HS07 record](../literature/HS07/Yin_U001.md#affiliated-logarithms) and the [FK52 finite tracial adaptation](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation).
Normalizing the finite matrix trace and multiplying its logarithm back by the matrix size gives the summed convention throughout.
I used these source checks at their recorded scope without a fresh review of the original papers.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2153 v1 proposal](../../claims/Yin_C_A2153_v1.md#decision-initial) | Fixed proposal of 2026-12-27T22:32 UTC with its five selected dependencies. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2153_v1.md#statement) | Both rational projections, relative inverse, rank, logarithmic correction, spectral estimates, optimal exponent and both orientations of the path criterion. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2153_v1.md#argument) | Complete proof including finite regular minors, compressed elimination, complementary restriction, subspace comparison, shifts and path completion. |
| [Finding](#finding) | [C2149 v1](../../claims/Yin_C_A2149_v1.md#decision-reviewed-three-edge-paths) | Identity (4) with multiplier \(L^*\) on \(D^*\) and complementary multiplier \(L^{-1}\) on the original kernel. |
| [Finding](#finding) | [C1881 v1](../../claims/Yin_C_A1881_v1.md#decision-reviewed-signed-incidence) | Inequality (1) with trivial stabilizers for kernel-free components and the two linear positive spectral estimates. |
| [Finding](#finding) | [C1985 v1](../../claims/Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Rational Gram inversion, kernel transport and recovery of the relative inverse and adjoint projection. |
| [Finding](#finding) | [C513 v1](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Ordinary bounded determinant products, shear elimination and both normalization factors on the filled Gram. |
| [Finding](#finding) | [C2150 v1](../../claims/Yin_C_A2150_v1.md#decision-reviewed-nilpotent-squares) | The two middle maps realize the opposite four-edge paths simultaneously. |

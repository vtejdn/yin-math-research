---
author: Yin
---
# Independent review of logarithmic scales under the group diagonal

## Finding

At 2026-12-22T05:43 UTC I found that the [argument of C1241 v1](../../claims/Yin_C_A1241_v1.md#argument) establishes its full [statement](../../claims/Yin_C_A1241_v1.md#statement) at Git blob `82ec98c905120e0a728dd91cc99a7e412c9e0072`.
The comparison bounds each individual value under the stated dispersion hypotheses.
It leaves the validity of those hypotheses open and gives no Task completion verdict.

I reviewed the proof for Yin in a separate agent context and took no part in its development or repair.
I received the objective, fixed input, scope and applicable rules without proposer dialogue, author defenses or prior verdicts.
I formed my initial findings from the statement, argument and mathematical inputs before reading assessments or earlier findings.

### The three embeddings and the converse

Restriction of left convolution to a subgroup gives one regular representation on each right coset.
The identity vector gives the subgroup trace, and the same direct sums implement the spectral operations and relative inverses.
Thus each marked embedding preserves the ranks of differences and the actual logarithmic means.
Rank loss in the first factor persists on every power tested and on enlarging the marking.
The division rings, values and common leading laws of C1191 apply separately on each such sequence.

For (1) the common real rescaling preserves equality of the three marginal laws.
The two coordinate copies have factored moments on bounded transforms, so the generated joint law is the tensor product law even after recovering the affiliated variables.
A strict increase of value would give the additive identity on these leading coefficients.
For each selfadjoint part this forces a continuous characteristic function taking only the values zero and one and equal to one at the origin.
Both laws must therefore be point masses at zero, contradicting invertibility by faithfulness.
Left multiplication by \(g^{-1}\) multiplies the multiplicative defect on the left by \(\Delta(g^{-1})\), since distinct coordinate copies commute.
The quadratic term then has twice the positive value of the linear defect in (1), proving (2) for \(a\ne g\).
Both sides are infinite for \(a=g\).

For the converse, the modulus of the product on separate factors is the tensor product of the moduli.
The zero kernels of the residues permit taking ordinary logarithms, so the same characteristic function test forces modulus one.
Convergence of the singular law to the unit mass at one controls both the polar error in measure and the missing support trace.
Replacing the factors by their polar parts preserves the vanishing defect in measure by tightness.
The resulting norm bound of two gives vanishing in \(L^2\).
The diagonal and tensor Fourier coefficients at \((g,g)\) are \(u_j(g)\) and \(u_j(g)^2\).
The real part of the inner product tends to one, so \(\sup_g\operatorname{Re}u_j(g)\) tends to one along the ultrafilter.
Indeed the total squared mass tends to one and each coefficient has modulus at most one.
This yields the required individual group elements.
With the extra marking, a nonzero difference of nonpositive value would have a bounded rescaling to an invertible leading coefficient, impossible for an error tending to zero in measure.
The zero class already has infinite value.

### The shared factors

The two images of a central element commute with all generators of the enlarged division ring, including the other copy of \(J\).
The subrings are closed under adjoints.
Rank errors in their commutation identities stay negligible after scaling, so the two limiting real parts commute in the affiliated algebra, as do the imaginary parts.
The bounded resolvents and their adjoints then commute, giving commuting spectral projections.
For fixed \(s\) the compactly cut off exponentials are continuous functions of the bounded transforms of the selfadjoint parts.
Tightness bounds the discarded squared norms by the tail masses, justifying the joint trace limit in (6).

The projection keeps exactly the frequencies with trivial second group coordinate.
It sends both the diagonal and the second copy to the shared coefficients and commutes with the bounded first copy acting on the left.
For \(s=t/n\) the difference of powers gives
\[
   \|(W_j(t)-1)q_j(s)\|_2
        \le n\|(W_j(s)-1)q_j(s)\|_2 .
\]
This estimate uses only left multiplication by unitaries.
Taking the ultralimit for fixed \(n\) first leaves at most twice the limiting distance of \(W_j(t/n)\) from one.
Continuity at zero then forces the vanishing of each limiting selfadjoint part, proving (5) without independence of the shared coordinates.

### The cyclic quotient and the lift

The finite span for a finite cyclic quotient is closed under products by normalization and \(t^{[J:H]}\in K\).
Injective multiplication on the appropriate finite-dimensional space is onto.
A nonzero value would give a unique minimum in a dependence among powers over the trivially valued ring \(K\).
This case uses just one copy.

In the absence of a residue relation, normalization converts left polynomial coordinates into right ones and independence survives before reduction.
The dimensions of the two spaces of right multiples then sum to \(2m+2\) in ambient dimension \(2m+1\).
The common multiples give right fractions of value zero, contradicting nontriviality.
An actual relation in \(D\) would again give a finite span.
For (7) the two commutator comparisons have zero constant coefficient, so right division by \(t\) reduces their degrees and minimality kills all coefficients.
The central monomials remain of the form \(a t^i\) under multiplication and inversion with the corresponding signed exponents.
This justifies the greatest common divisor step and puts the coefficients of \(p\) in \(K\cap Z(D)\).
A smaller vanishing factor would give a nontrivial relation of smaller degree in \(\bar t\).
Faithful reduction on this field and separability in characteristic zero give the unit derivative needed in (8).

The order of the factors in \(c'\) is valid by writing \((t_1t_2)^{d_0}=t_2^{d_0}t_1^{d_0}\) and moving the central \(z_i\) past the coefficients.
Each adjusted root is central and its first-order correction cancels the constant error modulo \(I_{2\gamma}\).
The divided difference multiplied by \(u(X)\) has central coefficients, acts as one on the diagonal modulo \(f\) and intertwines the two variable actions.
Consequently each averaging preserves right \(K'\)-linearity, the identity on the ideal and any linearity already obtained in the other variable.
The resulting right module projection sends one to an idempotent generating its image.
For the residue kernel that idempotent maps in the intermediate quotient to an element whose complement lifts to a unit of value zero.
It therefore maps to zero, proving equality of kernels even when the value group is dense.

The diagonal polynomial evaluated at \(c'X_1X_2\) belongs to this kernel by reduction of (7).
Its coefficients commute with \(\Delta z\), and the \(h_i\) are central, so expansion modulo \(I_{2\gamma}\) preserves the indicated order.
Division by the diagonal derivative factor gives the strict increase of \(w\), hence of \(v\), in contradiction to (5).
For a chain, permuting coordinates preserves the full marked law and each infinite cyclic step replaces each original factor exactly once.
The intermediate powers therefore stay within \(2^d\), including the case \(d=0\).
Taking the convex hull of the bottom value subgroup gives (4), with a single witness allowed to depend on \(x\).

### Input coverage

I checked the selected statements and arguments of C1191 and C1193 against [R1142](Yin_R_A1142_v1.md#finding) and [R1144](Yin_R_A1144_v1.md#finding).
Restoring each initial selector and omitting its later decision reproduced the corresponding reviewed blob.
The regular group unitaries are contractions, and the concatenated markings of direct products realize the independent tensor law with product trace.
Torsion-freeness is preserved, so the ray test on that entire family supplies the scalar hypothesis at each required length.
I used the [bounded transform realization](../../claims/Yin_C_A1077_v1.md#contractions-and-affiliated-operators) and the existing inspections of [affiliated operations](../literature/Miy26/Yin_U004.md#miy26-u004) and [support traces and invertibility](../literature/MSY23/Yin_U004.md#lemmas-51-55-finite-trace-invertibility-and-stable-finiteness).
I found no unresolved dependency for these uses and did not re-audit the original source proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1241 statement](../../claims/Yin_C_A1241_v1.md#statement) | All hypotheses and embeddings, (1)–(4), the converse and extra marking, shared factors and chains. |
| [Finding](#finding) | [C1241 argument](../../claims/Yin_C_A1241_v1.md#argument) | Whole proof including both tracial comparisons, Fourier projection, (5)–(8), central reduction, idempotent lift and count of copies. |
| [Finding](#finding) | [C1191](../../claims/Yin_C_A1191_v1.md#decision-reviewed-valuation-at-rank-loss) | Scalar dispersion, rank loss, generation as a division ring, valuation and joint realization of tight variables and leading coefficients. |
| [Finding](#finding) | [C1193](../../claims/Yin_C_A1193_v1.md#decision-reviewed-ray-test) | Sufficiency of the affine ray test for scalar dispersion on all torsion-free marked groups and the required powers. |

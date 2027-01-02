---
author: Yin
---

# Correlated paths and forced agreement for the two cubic templates

## Finding

At 2027-01-02T07:36 UTC an isolated agent who had no part in developing the proof independently checked the full statement and argument of C3047 v1 for Yin.
The initial inputs were the fixed mathematics listed below, the review instructions and the governing rules.
No development discussion, prior verdict or author defense entered the review.

**Verdict.** The proof establishes the two template transfers, the simultaneous estimates (1)–(3) in their respective ranges and the extended limit (4).
The assertion in (5) uses the restriction of the orthogonal projection onto the low spectral space of the full diagonal.
This restriction is injective into that space.
No surjectivity of the restriction follows or is needed.

### Template transfer

The graph before the final replacement in C2957 has the degrees, connectivity and size needed by C3046.
The free pair and the conjugate pairs come from the same amalgam in C2929 and C2953, independently of the marked input.
C3046 therefore gives both orientations, including the selections and the pair gap, with the additional size factor \(C_g(1+d)M^2\).
The changes in C2957 (5) compose with the new ones after identity stabilization.
A common bound \(D_1\) on the products of the two norms and of the inverse norms costs at most \(p\log D_1\) in the summed omitted logarithm, since the quantiles are comparable by this factor with coincident zeros.
This keeps both encoding multipliers \(1,2\), the first encoding's singular comparison and the second's injectivity.
The row and column estimates preserve the coefficient left inverses by composition.
Prime-field injection in both orientations survives the replacement, composition and tensoring over separate groups.

For the second encoding the approximated right change stays bounded below for large \(t\), also for the adjoint, and maps the test space into at most \(C(1+t)^c |S|\) coordinates.
C2957 (6) at \(t-\log C'\) and exponent \(2\beta\) thus costs at most a constant times \((1+t)^c e^{-2\beta t}|S|\).
This implies the required exponent \(\beta\) with the bounded initial interval absorbed.
Each product step increases support size by at most a factor of three.
Integration at moment order \(\sigma/\epsilon\) with \(\beta>2\sigma/\epsilon\), followed by concavity of the \(\epsilon\)-power, gives the full inverse moment range.

At fixed \(M,d\), \(N\le p=O(N+1)\) gives \(f(p)=o(N)\) for the short-test cutoff.
The strict C2929 inequalities and the terminating search in C2957 survive.
The changed costs are computable at fixed parameters, so the two directions of the individual and uniform reductions, including the injective reduction for the finitely presented class, use the same quantifiers.
The divergent input with torsion also transfers.

### One comparison for every path law

With \(0<c_g\le1\) and \(\alpha=c_g^2/10\), division by \(R\le10\) gives the lower bound \(\alpha M^{-7}\) on the zero-sum subspace.
Below \(\alpha\) each full block uses only \(|Z|\le c_g\), after translation.
The projection described above has trivial kernel by the strict Rayleigh inequality.
Its polar decomposition bounds the compressed low mass by \(m/(1+d)\) in summed index trace.
Hence at \(u=\tfrac12\log(1/\alpha)\) the excess over \(u\) in the bound of C3008 (1) is at most \(7m\log M/(2(1+d))\le7/2\) in both stated regimes.
For powers the difference of two exponents cannot be in the subgroup of forced powers from C2966.
This verifies the residue hypothesis in C3008, whose extra cost is less than \(1/2\).

For general words, negating forced agreement gives a separating sequence for each pair.
The finite tensor amplification and real vector selection in C3011 (3) work at \(r=16M^4\ge16m^4\) with arbitrary further repetitions before selection, so \(rp\mid D\) is available.
The first \(D/r\) ordered cells contain the entire possible low part for every function, including split atoms.
For \(x_i=P_i\xi_i\), the coefficient in the lower bound for \(\|\sum_i x_i\|^2\) is at least \(1-(m-1)/\sqrt r\ge1/2\).
The zero-sum condition gives the ideal gap \(\alpha/(1+2m)\), with low mass at most \(m/r\).
In the bound for the ideal tuple the term added to \(u\) is at most \(m\log(1+2m)/(2r)\le m^2/r\).
Both values of \(E\) in C3007 therefore lie in \([0,u+4]\), so their difference costs only \(u+4\).

The remaining separate-law errors sum over the fixed list by C3007.
Uniform cell convergence uses compactness and the positive floor, with sorting after averaging.
Reversing the cell order in C3006 v2 takes just a common permutation.
The column approximation uses \(D/p\) copies, with no phase matching in the general-word case.
After fixing the operator tolerance for all the finite words and table defects, C2962 (2) permits arbitrarily large common amplification, making even the sum over defects small since each has length at most three.
Exact transport uses the final assignments.
C3006 v2 (4) and list stability give arbitrarily small extra errors uniformly over the allowed weights and functions.
Common congruence and rescaling change the two volumes equally.
At every replacement in a path mixture the remaining weights sum to at least \(\kappa^{n-1}I\) in the original scale.
Thus one choice works for every order and law, reserving part of the tolerance for the mean list error of a subtracted path.
The arithmetic conclusions remain finite in order and concern only the specified differences.

### Forced agreement

With maximum transport error \(\xi\), the two compressions differ in normalized square norm by at most \(20(2\xi+\|L_i-L_j\|_{2,D})\).
The relative element \(s_j s_i^{-1}\ne e\) gives \(J_n\ge\delta_g I/2\).
With \(c=4\) in C2951 the single volume decreases to \(\mathcal P_\Delta(Y)/p\), including for the adjoint, while the pair logarithm converges on a fixed positive interval.
For the ordinary mean and the single compression, balance bounds each shift cost between zero and \(\delta_n(t)\).
Their shifted difference vanishes at fixed \(t>0\) by C3011 (4).
Taking the precision limit first and then \(t\downarrow0\) gives zero ordinary difference for finite loss.
For infinite loss the lower limit of the expression in (4) is at least \(v(J)-v(X+\pi_{\ker Z}+tI)\) for every \(t>0\), hence is infinite.
No rate assumption enters.

The two additional marks retain the fixed factor \(V\) of C2964 without changing the original regular law.
Irrational rotations separate the powers on the cyclic table, and the added finite tests force the generator and thus its fixed powers to identity.
Trivial assignments with translated columns witness nonemptiness.
At fixed template parameters the bounded term \(v(J)\) and the factor \(p\) transfer an upper bound on the limit in both directions with the stated dependence.

**Source scope.** The fixed inputs below supply the cited mathematical steps at their uses.
I found no missing source for a new step.
I checked the applicability of the upstream arguments without auditing their full dependency chains or their external sources.
This review establishes no general lower bound and makes no completion finding for A0006 v2.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C3047 v1 statement](../../claims/Yin_C_A3047_v1.md#statement) | Both templates, all quantifiers, both table regimes and the forced limit. |
| [Finding](#finding) | [C3047 v1 argument](../../claims/Yin_C_A3047_v1.md#argument) | Entire proof and all cited interfaces. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Omitted-zero convention, normalization and scope of the reductions. |
| [Finding](#finding) | [C3046 v1](../../claims/Yin_C_A3046_v1.md#enlarging-the-paths-of-a-cubic-cover) | Graph replacement, changes, selections and (2)–(3). |
| [Finding](#finding) | [C2957 v1](../../claims/Yin_C_A2957_v1.md#argument) | Encodings, graph before completion, (5)–(6), inverse moments and transfer quantifiers. |
| [Finding](#finding) | [C2957 v1](../../claims/Yin_C_A2957_v1.md#statement) | Inherited conclusions, pair gap and determinant bounds. |
| [Finding](#finding) | [C2929 v1](../../claims/Yin_C_A2929_v1.md#statement) | Marking, embeddings, presentation and short tests. |
| [Finding](#finding) | [C2953 v1](../../claims/Yin_C_A2953_v1.md#commutators) | Freeness for both letters in the same amalgam. |
| [Finding](#finding) | [C3008 v1](../../claims/Yin_C_A3008_v1.md#statement) | One trace unit, powers and path comparisons. |
| [Finding](#finding) | [C3007 v1](../../claims/Yin_C_A3007_v1.md#passing-between-two-tuples) | Separate laws, normalization and operator weights. |
| [Finding](#finding) | [C3006 v2](../../claims/Yin_C_A3006_v2.md#argument) | Common spectral cells, compact families, transport and stability. |
| [Finding](#finding) | [C3011 v1](../../claims/Yin_C_A3011_v1.md#argument) | Projection (3), word transfer, shifted estimate (4) and table enlargement. |
| [Finding](#finding) | [C2966 v1](../../claims/Yin_C_A2966_v1.md#a-finite-table-and-the-order-seen-by-ordinary-matrices) | Table order and forced powers. |
| [Finding](#finding) | [C2962 v1](../../claims/Yin_C_A2962_v1.md#statement) | Binary indices and simultaneous dyadic approximation. |
| [Finding](#finding) | [C2951 v1](../../claims/Yin_C_A2951_v1.md#comparing-the-volumes) | Balanced columns and omitted-zero limit (4). |
| [Finding](#finding) | [C2951 v1](../../claims/Yin_C_A2951_v1.md#controlling-the-change-under-regularization) | Shift costs for both compressions and their average. |
| [Finding](#finding) | [C2964 v1](../../claims/Yin_C_A2964_v1.md#statement) | Fixed torsion-free factor and finite forcing tests. |

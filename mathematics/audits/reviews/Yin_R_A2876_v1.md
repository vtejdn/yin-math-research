---
author: Yin
---

# Finite rows on the common Hilbert kernel for free placements

## Finding

On 2027-01-01T06:53 UTC an isolated agent who had no part in developing the proof independently checked the full statement and argument of C2887 v1 for Yin.
The initial inputs were the fixed mathematics identified below, the Task contract for comparison and the applicable rules.
The reviewer saw no earlier assessments, reviews or development discussion.
The argument establishes the parity obstruction and the free product assertion, including exclusion of a real predecessor in every allowed overgroup for the specified placements.

### The parity obstruction

The top eigenspace formula in C2532 v2 uses the commutation of \(zI\) with \(H_1\) and requires both components of \(D(a)u_*\) to be nonzero.
With these hypotheses the formula identifies the range of \(p_7\oplus p_8\) over \(G\) with that eigenspace via \(W\).
Thus C2884 (1) applies before any descent or rank assumption on the overgroup.
Right multiplication by \(M\) preserves the rows killing that range, and \(M^2-(1-\Lambda)I\) maps every row into this annihilator.
The projections act separately on \(Dg\), whereas multiplying one of them on the left by a row supported on \(gD\) leaves its Fourier support in \(gD\).
Disjointness of these latter supports gives exactly the induced left module quotient.

Restricting the free right resolution to \(A\) and using tensor associativity transports the negative square to real homology even when \(M\) has labels outside \(D\).
The free row module has zero first Tor, and the augmentation of a placed block is the identity.
The connecting map therefore identifies first Tor with the kernel of the surjection from the coinvariants of \(Z\) onto \(\mathbb R^{15}\).
Its dimension \(c_7+c_8-15\), when finite, must be even by the determinant of the negative scalar square.

### Separating the factors

The summed rank bound \(t<n\) ensures \(p\ne0\).
Appending a row killing \(p\) preserves the kernel, so forgetting the last output on the closed range of \(L\) has dense image in the closed range of \(P\) of the same trace dimension.
Polar decomposition and faithfulness make this restriction injective.
The squared norm of \(q(0,\xi)\) is \(\langle d\xi,\xi\rangle\), so \(d\) is injective as well.

The factor derivation respects products within each factor and hence the free product relations.
C923 (2) applies to the rectangular \(L\) and this complex derivation.
In the second tensor factor \(p_{jk}^{\rm op}(P_i)_{\ell j}^{\rm op}=((P_i)_{\ell j}p_{jk})^{\rm op}\), so summing over \(j\) kills precisely the term involving \(P_i p\).
For a scalar \(x\), a functional nonzero on one row of \(p\) now gives a nonzero \(v\) with \(Y_iP_i v=0\) for each \(i\).
Equality of the range closures in (3) forces \(Y_iP_i=0\), and (5) forces \(x=0\).
This proves the independence needed to take coordinate functionals in (6) for arbitrary \(x\).
The tensor sums are finite, so these functionals give \(Y_iP_i=d x_i\) with \(x_i\) finite.
Injectivity suffices to cancel \(d\) both on \(x_i p_i'\) and in (5).
For directness, cancellation at a longest nonidentity label requires a summand from a factor different from its final syllable.
All other labels in that coset are longer, leaving a forbidden scalar row after translation.
The identity alone is excluded by the same scalar condition, and real parts give the real decomposition.

### Applying the decomposition

The factorization before congruence gives \(L_ne_1=1\) and \(\ker S_n=\ker L_n\).
Multiplication by \(\beta\) verifies independence of \(1,Z_*\), which persists for the subset products on distinct tensor factors.
Formula (7) thus excludes scalar rows and makes the eighth entry unique.
Its order of multiplication is \(b=-u_{(j)}\alpha_j\beta_j^{-1}\).
Two different positions already restrict its support to the intersection of two finite unions of cosets with pairwise intersections of size at most one.
This proves surjectivity on finite rows.

The presentation and generating pair in C560 and C2013 give a finite presentation on \(x,y\).
The invertible change of the difference column carries its finite relations to those for \(d_0\).
Finite cycles decompose into loop chains, and conjugation of a relator translates its chain because the two connecting paths cancel.
This yields finite generation as a left module.
The three contractions on finite rows are exactly the equations from the three Hilbert kernel positions.
Splitting each row space over \(\mathbb R\) along its contraction kernel leaves only the tensor cube of the relation module in their intersection.

Finally \(P_i v\) has nonzero augmentation for every nonzero complex \(v\), and C2884 gives integral complex ranks on \(\Gamma^6\).
The closure of its range therefore has dimension one and equals \(\overline{\operatorname{ran}P_i}\).
After removing identical embeddings, induction preserves each deletion isomorphism and finite generation, including for a single remaining factor.
Equal finite coinvariant dimensions violate the required parity.

### Sources and limits

The cited fixed inputs support their uses, with no missing direct source identified.
The review took the upstream results as given and checked their applicability, without auditing their further dependencies.
It does not cover different markings of one image as repeated embeddings, general placements or completion of either lower-bound question in A0006 v2.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2887 v1 statement](../../claims/Yin_C_A2887_v1.md#statement) | Both assertions with their hypotheses, real form and placement restrictions. |
| [Finding](#finding) | [C2887 v1 argument](../../claims/Yin_C_A2887_v1.md#argument) | Entire proof and direct input applications. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Comparison of scope only. |
| [Finding](#finding) | [C2882 v1 setup](../../claims/Yin_C_A2882_v1.md#setup) | Placement convention and coordinate deletion. |
| [Finding](#finding) | [C2882 v1 homology](../../claims/Yin_C_A2882_v1.md#passing-to-a-right-module-and-its-homology) | Restriction of resolutions and exact sequence with sides exchanged. |
| [Finding](#finding) | [C2884 v1 statement](../../claims/Yin_C_A2884_v1.md#statement) | Common kernel and finite column observation. |
| [Finding](#finding) | [C2884 v1 compression](../../claims/Yin_C_A2884_v1.md#compression-and-descent) | Equation (1) before descent. |
| [Finding](#finding) | [C2884 v1 ranks](../../claims/Yin_C_A2884_v1.md#locally-indicable-preimages-and-the-rank-conclusion) | Complex matrix ranks on the single factor. |
| [Finding](#finding) | [C2532 v2 statement](../../claims/Yin_C_A2532_v2.md#statement) | Particular construction and predecessor equation. |
| [Finding](#finding) | [C2532 v2 argument](../../claims/Yin_C_A2532_v2.md#argument) | Factorization, top eigenspace and intersection formulas. |
| [Finding](#finding) | [C923 v1 extension](../../claims/Yin_C_A0923_v1.md#extension) | Bimodule convention and rectangular identity (2). |
| [Finding](#finding) | [C923 v1 argument](../../claims/Yin_C_A0923_v1.md#argument) | Applicability of the kernel identity to group-ring derivations. |
| [Finding](#finding) | [C2013 v1 generators](../../claims/Yin_C_A2013_v1.md#a-perfect-direct-product-on-two-generators) | Marking of the direct product. |
| [Finding](#finding) | [C2013 v1 rows](../../claims/Yin_C_A2013_v1.md#integral-rows-with-a-gap-on-the-complement-of-the-kernel) | Kernel and invertible entries before congruence. |
| [Finding](#finding) | [C560 v1 presentation](../../claims/Yin_C_A0560_v1.md#a-relator-matrix-with-unimodular-augmentation) | Finite lifted triangle presentation. |

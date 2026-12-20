---
author: Yin
---
# Compactness of solution projections and the Borel description in C973

## Finding

At 2026-12-20T15:23 UTC an isolated Codex reviewer for Yin checked the complete [statement](../../claims/Yin_C_A0973_v1.md#statement) and [argument](../../claims/Yin_C_A0973_v1.md#argument) of [C973 v1 as registered at 2026-12-20T15:20 UTC](../../claims/Yin_C_A0973_v1.md#decision-initial).
I had no part in proof development.
I read the claim, its mathematical inputs and the relevant [A0009 contract](../../tasks/Yin_T_A0009_v1.md#contract) for scope, formed my findings and then checked the existing reviews of the dependencies at the uses below.
I received no proposer discussion, defense or earlier review of C973.

**Mathematical conclusion.**
All four assertions hold with the indicated summed traces and fixed shapes.
The result covers arbitrary affiliated generators, extending beyond the bounded generators of the contract.
It gives no general discreteness of ranks or completion of A0009.

### Graph limits and inner approximation

For the constant tuple all fixed tests of [C972](../../claims/Yin_C_A0972_v1.md#subspaces-approximating-an-arbitrary-sequence-of-graphs) agree identically.
In its [coefficient system](../../claims/Yin_C_A0972_v1.md#a-fixed-coefficient-system), the input inclusion gives rank \(bh\) and telescoping gives a slot with dimension at least \(bh/H\ge bm/(m+s)\).
Its equations \(y=T_i u,\ T_{<i}u=0\) have \(bh\) witnesses and \(i(a+b)\) rows, so both size estimates follow from \(h\le H\le\binom{m+s}{s}\).
The ordered coefficient ratios suppress the later slots of the bounded compressed lift, and the support cutoff gives (4) for a fixed \(Q_m\) on the subsequence.
This includes the constant family with \(s=0\).

For projections the exact identity is
\[
 \|P_j-Q_m\|_2^2=b-{\rm t}(Q_m)+2\|(I-P_j)Q_m\|_2^2 .
\]
Each fixed \(m\) controls the tail of the diagonal sequence, with limiting distance at most \(\sqrt{bs/(m+s)}\).
This gives a Cauchy subsequence in the trace Hilbert space.
Convergence there implies convergence in measure by the spectral tail bound.
The projection identities pass to the limit in measure, and trace passes by Cauchy–Schwarz.
Thus \((I-P)Q_m=0\) for each fixed \(m\), making the trace error the rank error.
Starting with a convergent sequence preserves its prescribed limit through extraction.
The approximants need no nesting.

### Compression and the algebraic closure

Introducing the intermediate products of the finitely many allowed words bounds both sizes without adding adjoint letters to an unstarred system.
At fixed \(\delta>0\) and \(A=[B\ \delta^{-1}C]\), the input compression is \((I+t^2 A^*A)^{-1}\), which tends to the kernel projection in \(L^2\) by bounded spectral calculus.
In [C958](../../claims/Yin_C_A0958_v1.md#removing-the-auxiliary-variables) the scaled graph on \(W\) has auxiliary component \(-\delta C^\dagger Bv\) orthogonal to \(\ker C\).
Its retained compression tends to \(P_W\), and the extra kernel summand has zero retained compression.
This covers vanishing or absent auxiliary columns.
One may choose \(\delta\) first and then \(t\) separately for each index.

The compression of a graph limit \(P'\) obtained this way is the \(L^2\) limit \(P\) of projections, hence is a projection.
The off-diagonal block \(F\) satisfies \(FF^*=P-P^2=0\).
Consequently \(\pi P'\) has image \(PU^k\) for \(k\) retained coordinates.
For \(Q'\le P'\) the image of \(\pi Q'\) lies inside it and
\[
  0\le {\rm t}(P-Q)=\operatorname{rk}(\pi P')-\operatorname{rk}(\pi Q')
       \le \operatorname{rk}(\pi(P'-Q'))\le {\rm t}(P'-Q').
\]
The discarded graph coordinates become witnesses, adding only \(a+b-k\) to their number.
The choice \(bs/(m+s)<\epsilon\) therefore suffices uniformly.

The [C837 construction](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) uses only affiliated column identities for this application.
Orthogonal column remainders give matrix supports over \(R\) and the two supports give the matrix relative inverse there.
The equations \(y=T^*w,\ T^*(Ty-v)=0\) force \(y=T^\dagger v\) even for singular \(T\), with a witness for every input.
The induction thus gives bounded system sizes for each fixed template with adjoints available.
Kernels and coordinate images have projections over \(R\).
Compression bounds each entry rank by matrix rank, and the sum of entry ranks bounds matrix rank.
This puts the limits over \(E\).
In a discrete trace subgroup the limiting trace still belongs to the subgroup by (2).
It contains the scalar identity trace, so taking the error below its positive generator forces equality by faithfulness.

### Recovering the matrix and testing tightness

The [graph isometry](../../claims/Yin_C_A0837_v1.md#graph-coordinates) gives exactly \(D_j,C_j\) with input first.
The contraction bounds and \(L^2\) convergence give weak convergence of the \(D_j\) laws by polynomial approximation.
For \(0<\delta<1\) their mass below \(\delta\) equals the singular mass above \(\sqrt{\delta^{-1}-1}\).
Uniform tightness and continuous cutoffs at zero therefore imply \(\ker D=0\).
Clipping the reciprocal changes it on a projection of that small trace, also for the limit as \(\delta\downarrow0\).
This justifies convergence of the inverses in measure and of \(A_j=C_jD_j^{-1}\) to \(CD^{-1}\).
For a uniform operator bound \(M\), the common lower bound \((1+M^2)^{-1}I\) permits the same argument directly in \(L^2\).

In [C417, (8)](../../claims/Yin_C_A0417_v1.md#operations-and-limits) the two correction terms reduce to \(A^\dagger(I-BB^\dagger)\) and \(-(I-A^\dagger A)B^\dagger\).
Expansion gives the claimed difference, with rank at most \(3\operatorname{rk}(A-B)\).
No group assumption enters these identities.
Together with the fixed-size rank bounds this proves closure of matrices over \(E\) under relative inversion, in particular \(D^{-1}\in M_b(E)\).

In the converse the trace tolerance is fixed and the cut for the difference can depend on the index.
For each sufficiently large index intersect that cut with a fixed spectral cut for the limit.
The two discarded traces bound the trace of the complement, hence also the singular tail beyond the sum of the two norm bounds by the zero intersection argument.
Adding finitely many initial terms preserves tightness.
Failure of uniform tightness would give a sequence with uniformly positive tails beyond thresholds tending to infinity, precluding a convergent subsequence.
Metrizability makes the subsequence criteria sufficient in both directions.

### Closed sets in the measure topology

Finite expressions on finite subtuples have countably many templates with free scalar slots.
Iteration of the relative inverse generates \(R\), and each finite subtuple has rank closure inside \(E\), giving \(K_l\subset M_2(E)\).
The [C964 graph estimates](../../claims/Yin_C_A0964_v1.md#perturbations-of-graphs) use the common inputs in the kernel of a difference and the two inverse shears for a bounded difference.
The first gives graph rank cost at most twice the original rank, proving the forward inclusion of (3) by approximation within \(1/(2h)\).
Conversely one witness for each \(h\) gives a rank limit in \(M_2(E)\).
The graph of the given affiliated scalar has injective input block, so relative inversion and the lower left block recover the scalar in \(E\).
This argument does not require every member of \(K_l\) to be a graph.

Splitting a difference at a measure cut gives one part of small norm and one of small rank.
The shear estimate controls the first in operator norm and the graph rank estimate controls the second in \(L^2\) since the projections are bounded.
For rank lower semicontinuity the intersection of \(1_{[\delta,M]}(|B|)\) with a cut of error at most \(\delta/2\) loses at most the discarded trace and excludes the approximant's kernel.
Exhausting the support gives the claimed lower bound.
Each fixed \(h,l\) therefore gives a closed set by subsequential compactness of the witnesses, proving the exact countable intersection of countable unions in (3).

### Source coverage

I found no unresolved source input at these uses.
I checked the corresponding arguments and the fixed findings [R930](Yin_R_A0930_v1.md#finding), [R916](Yin_R_A0916_v1.md#finding), [R791](Yin_R_A0791_v1.md#finding), [R359](Yin_R_A0359_v1.md#rank-filtrations) and [R922](Yin_R_A0922_v1.md#finding) at the interfaces above.
The [BS15b source note](../literature/BS15b/readme.md#yin) supplies the attribution raised in R930 by homogenization for Theorem 2.1, and R359 records the attribution for (8) to Li, Lemma 13.
Both estimates have local proofs.
I accepted [JZ19, Propositions 3.2 and 3.4](../literature/JZ19/Yin_U001.md#regular-closure-definitions) for relative inverses and iteration in the proper regular affiliated ring and [FK86, Sections 1.2 and 1.4–1.5](../literature/FK86/Yin_U001.md#measure-topology-interface) for the measure topology at the recorded inspection depths.
The matrix traces remain finite, and the infimum of the common tolerance for norm and discarded trace defines a metric for those neighborhoods by intersection of the cuts.
I did not re-audit the original source proofs.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0973_v1.md#statement) | All four parts, including shapes, alphabets, inner approximation, the discrete hypothesis, the two compactness topologies and countable generation. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0973_v1.md#argument) | Whole proof, including extraction, both compressions, uniform sizes, all limits, reconstruction and both directions and closed sets of (3). |
| [Finding](#finding) | [C972](../../claims/Yin_C_A0972_v1.md#decision-reviewed-pointwise-uniformity) | Constant tuple specialization of (4), slot dimension, asymptotic inclusion and system sizes. |
| [Finding](#finding) | [C958](../../claims/Yin_C_A0958_v1.md#decision-reviewed-uniform-slopes) | Affine substitution, kernel compression and elimination of auxiliary coordinates at fixed index. |
| [Finding](#finding) | [C837](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Regular generation, rectangular inverse closure, image projections and graph systems on affiliated columns. |
| [Finding](#finding) | [Graph coordinates](../../claims/Yin_C_A0837_v1.md#graph-coordinates) | Graph isometry, input block and lower left block for unbounded matrices. |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#operations-and-limits) | Formula (8) and rank continuity in each finite size. |
| [Finding](#finding) | [C964](../../claims/Yin_C_A0964_v1.md#perturbations-of-graphs) | Graph rank and norm estimates for affiliated matrices. |
| [Finding](#finding) | [FK86](../literature/FK86/Yin_U001.md#measure-topology-interface) | Finite trace measure neighborhoods and continuity of the affiliated star algebra operations. |
| [Finding](#finding) | [JZ19](../literature/JZ19/Yin_U001.md#regular-closure-definitions) | Algebraic relative inverse identities and generation of the star-regular closure. |

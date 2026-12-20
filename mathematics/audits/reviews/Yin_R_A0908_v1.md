---
author: Yin
---

# Eigenvalue limits at the prescribed matrix sizes

## Finding

At 2026-12-20T13:14 UTC a separate agent for Yin independently checked the full statement and argument of [C950 v1](../../claims/Yin_C_A0950_v1.md#statement) in the revision registered at 2026-12-20T13:10 UTC.
The reviewer had no part in proof development and received the fixed claim, the applicable rules and the scope of the initial review.
The reviewer read the needed dependencies directly, including the argument of C949 independently of its assessment, and used the [Task contract](../../tasks/Yin_T_A0009_v1.md#contract) for scope.
No proposer discussion, defense or earlier review of this claim was provided or used.

**Mathematical finding.**
The equivalence and the additional conclusions hold under the stated assumptions.
The checks below concern the entire argument, including the choice of a single deterministic pair at each original size.

### Necessity and selection of the Brown law

For a fixed positive threshold the norm cutoff on the difference costs at most the threshold in every singular quantile by C944.
The remaining rank divided by size is at most the squared normalized Hilbert–Schmidt error divided by the squared threshold.
Restriction to the kernel of this remainder bounds the change in either singular count by that rank.
Taking the limit first in the size and then in the threshold gives weak convergence at every translate originally tested.
The triangle inequality preserves the norm limit.
C947 therefore applies in the separate matrix algebras, since normalized log determinant gives precisely the potential counting algebraic multiplicities.
Its local potential comparison passes to every point by disk means, including infinite negative values.
Its second moment conclusion uses the equality of the limiting trace costs in [C946 (2)](../../claims/Yin_C_A0946_v1.md#a-sum-over-scales) and the lower bounds from local convergence of the nonnegative densities and weak convergence of the probabilities.
This rules out loss of second moment at infinity.
The same quantile inequality makes the translated tests equicontinuous for bounded Lipschitz functions, so the dense set in (1) suffices at zero.
Together with the norm limit this gives uniform integrability of the squared singular values of both \(A_j\) and \(A_j^*\).

C948 supplies a deterministic sequence at the given sizes with vanishing operator norm error.
In its argument the limiting logarithm is integrable for almost every translate by the affiliated Brown formula, so cutting the lowest fixed fraction first and decreasing that fraction afterwards is valid.
The positive logarithmic tails are controlled by the local second moment bound and the negative parts in area by the translated scalar logarithmic singularity.
The resulting slow choice of fractions gives local \(L^1\) convergence to the Brown potential.
The phase estimate in C948 uses a minor selected by all the designated row phases and exactly the designated column phases.
Its integrated error bound tends to zero since \(k_j\log(en_j/k_j)/n_j\to0\) with the zero convention.
Thus one realization per index suffices for the whole plane whenever \(n_j\to\infty\), even with repeated sizes and without summability.
Necessity already gives second moment convergence for this selection.

### Endpoint approximation and matching

In [C949](../../claims/Yin_C_A0949_v1.md#argument) the circular mean identity gives total mass \(m_2(\mu)-m_2(\lambda)\) for \(D=(2/\pi)(U_\mu-U_\lambda)\).
Its distributional Laplacian is \(4(\mu-\lambda)\).
For compact disk support of \(\mu\), exterior means force the same support bound on \(\lambda\) and zero difference almost everywhere outside.
These facts justify the cutoff tests of the smoothed subharmonic envelope.
On the plane the quadratic coefficient of the terminal separating test must be nonnegative by one arbitrarily large step.
The envelope differs from this quadratic by a bounded function, so for fixed smoothing the cutoff Laplacians stay uniformly bounded and the mass identity controls the limit.
On an enlarged disk the two endpoints lie inside the smoothing region.
The discrete induction rounds the same uniform angle and uses reverse Fatou on a bounded one-step region for each fixed depth.
Taking the branching number large at that depth meets both numerical constraints before decreasing the envelope.
Consequently the separation applies to both laws with second moments, with the claimed disk and depth bounds.

Each fixed finite mixture loses fewer than the sum of its tree sizes in positions when rounded down.
The endpoint values are bounded for that mixture, so a slow diagonal choice controls both moment errors even for unbounded limiting support.
A cell matching leaves only vanishing unmatched proportions inside each fixed square, and uniform integrability controls both tails.
This gives \(e_j\to0\) and a bad proportion at most \(e_j^2/(\sqrt{e_j}+1/j)^2\).
The Schur ordering is available with arbitrary repeated eigenvalues by successive restriction to the complementary diagonal block.
The good changes cost at most the threshold in operator norm.
For the bad projection \(F\), deleting the affected rows and columns and inserting the terminal scalars costs at most \(2\operatorname{rank}F\) in rank.
Both \(\|F C_j\|_2\) and \(\|C_j F\|_2\) tend to zero by the two singular tail bounds and the norm approximation.
The inserted squared moduli have vanishing normalized sum by the terminal moment convergence.

### The simultaneous compressions

For distinct eigenvalues the sphere maximum is positive.
Real differentiation in all complex directions gives the vector identity with denominators \(v^*x_i\), hence equal resolvent weights even for nonorthogonal eigenvectors.
The first cofactor gives the characteristic polynomial \(p'/k\) on the orthogonal complement.
For positive radius this is \((z-a)^{k-1}\), and the restored direction supplies the last copy of \(a\).
Zero radius already gives all copies, irrespective of Jordan structure.

After \(t\) stages in a tree of depth \(d\), each vertex at level \(d-t\) has \(k^t\) copies.
Taking one copy of each sibling per group partitions the positions into \(k^d/k\) groups at every active stage.
Reordering within the tree and transporting the compression back preserves triangularity across trees.
With \(F=I-Q\), the difference from \(X\) is the sum of a term mapping into the range of \(F\) and \(-QXF\).
This controls rank even for the off-diagonal blocks.
The global orthogonal direct sum bounds the new norm by the maximum of the old norm and the restored scalar moduli.

In a tree the sum of squared restored moduli at one stage is at most the terminal sum divided by \(k\), by the mean inequality at each group and the uniform multiplicities.
Summation gives \(\operatorname{rank}(B_j-D_j)/n_j\le 2\delta_j\) and squared norm increase at most \(\delta_j n_j^{-1}\sum_i|y_i|^2=o(1)\) in normalized Hilbert–Schmidt norm.
On the initial support \(P_j\) of the total change from \(D_j\), equation (3) and the approximation of \(A_j\) give \(\|D_jP_j\|_2=o(1)\).
The common complementary squared norm cancels, yielding \(\|B_jP_j\|_2=o(1)\).
This verifies closeness without any bound on the largest input singular value.
The final root law and the bad-position rank bound give condition 3, which includes condition 2.

### Bounded models and rank tests

The selected Brown approximation puts the limiting support in the radius \(R\) disk, so the enlarged disks bound every inserted scalar.
Rescaling to the exact norm ball costs \(o(1)\) for condition 2 alone and preserves the weak limit by scalar rescaling of eigenvalues.
At \(R=0\) the disk support conclusion forces \(\delta_0\).
Telescoping with bounded factors preserves all star moments, and compactly supported singular laws of uniformly bounded models are determined by the corresponding moments.

The kernel estimate is uniform in the translate.
At fixed polynomial sizes and degree there are finitely many possible words and the telescoping rank bound is independent of coefficients.
For rectangular inverses the displayed three terms expand to \(X^\dagger-Y^\dagger\).
The last two factor through the adjoint difference by the orthogonal support projections, so each term costs at most the original difference rank.
Iteration works for fixed expressions, with normalization by \(n_j\) throughout.
These are comparisons between the pair and impose no convergence to the limiting operator's ranks.

### Source scope

The [Per03 inspection](../literature/Per03/readme.md#yin) identifies Pereira's Theorems 2.5 and 2.10 for attribution.
The local simple-spectrum calculation is complete independently of the reported transcription issue in Lemma 2.9.
The [GKL20](../literature/GKL20/readme.md#yin) envelope method and [Śniady's bounded selection](../literature/Sni02/readme.md#yin-on-deterministic-matrix-sequences) are comparisons at their recorded scope.
The quantitative polygon and arbitrary square integrable selection arguments were checked in the local claims.
The [affiliated Brown formula](../literature/HS07/Yin_U002.md#affiliated-brown-probability) applies since the positive logarithm is integrable, and the [measure topology operations](../literature/FK86/Yin_U001.md#measure-topology-interface) apply in finite trace.
I used these recorded source inspections without a new audit of the originals.
I found no unresolved source dependency for this argument.
This finding covers C950 and the inputs used there, without a completion assessment of the larger Task.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C950 statement](../../claims/Yin_C_A0950_v1.md#statement) | All three conditions at the given sizes, second moments, bounded models and uniform comparisons of normalized ranks. |
| [Finding](#finding) | [C950 argument](../../claims/Yin_C_A0950_v1.md#argument) | Whole proof including the unbounded case, deterministic selection, grouping, compression and relative inverses. |
| [Finding](#finding) | [C949](../../claims/Yin_C_A0949_v1.md#statement) | Forward endpoint approximation with second moments, depth divided by branching number and enlarged disks. |
| [Finding](#finding) | [C948](../../claims/Yin_C_A0948_v1.md#decision-reviewed-two-budgets) | Deterministic Brown approximation in vanishing operator norm and the singular count inequality. |
| [Finding](#finding) | [C947](../../claims/Yin_C_A0947_v1.md#decision-reviewed-scale-zero) | Extension to all translates, potential order and second moment convergence. |
| [Finding](#finding) | [C944](../../claims/Yin_C_A0944_v1.md#removing-boundedness) | Quantile perturbation bound in the probability trace. |
| [Finding](#finding) | [Per03](../literature/Per03/readme.md#yin) | Differentiator attribution and limits of the recorded transcription. |

---
author: Yin
---

# Independent review of the singular evaluation limit with arbitrary upper phases

<a id="finding"></a>
## Scope and verdict

At 2026-12-27T13:48 UTC an isolated reviewing agent for Yin checked the full statement and argument of [the candidate](../../claims/Yin_C_F0761_v1.md#statement) dated 2026-12-27T13:39.
The reviewer had no part in developing the proof and received the fixed candidate, its specified mathematical inputs and the review instructions, without development dialogue, author defenses or prior findings.

**Verdict.** The argument establishes the stated limit in probability and the centered norm and moment conclusions.
I found no mathematical gap requiring repair at these inputs.
The result concerns the actual Moore–Penrose sampling rule through all sizes with zero diagonal and noise on every strict layer.
The off-diagonal directions may depend on the pair, letter and size, with a centered real coefficient of variance \(1/n\) in each direction and the matrix-average Lindeberg condition.
No conditioning on invertibility of a sampled denominator or restriction on the coupling over sizes is needed.
This covers part of Axis B and leaves the broader Task, including almost sure questions, open.

**Source scope.** I checked the fixed results at their uses below, including the adaptations of the two changes, the active coordinates and the volume comparison.
I found no missing substantive source for these steps.
The earlier single-phase theorem serves only to compare hypotheses.
I took the cited project estimates and free determinant identities at their stated scopes, without independently re-auditing their full ancestry or the original external proofs.

### What the two exchanges measure

Suppress \(j\) in the scalar phases and put \(c=h(\lambda)/h(h_0)\).
The drives at a primary edge are \(\bar d,\sigma_j d\).
Transposing the second response without conjugating the axis parameter gives \(\sigma_j c A_j(K^-_{i\lambda})^{\mathsf T}\), while the first gives \(K^+_{i\lambda}A_j\).
In the two orders of the resolvent identity the common homogeneous equations remove the unperturbed terms at the alternative.
The two extra equations remove the products with the other half of the secondary star.
The surviving coefficients at \(k\) are therefore \(\bar d_{ik}\) on \(U_{i,k}\) and \(\sigma_j c d_{ik}\) on \(V_{i,k}\).
Multiplication by \(\sigma_j\) gives (38) in either order of the sites.
The grouped primary changes still have a single block row and column at each center, so the determinant and cofactor degrees and the common equation counts are independent of packet length.

In (38) divide by \(d_{il}\), multiply by \(h(i)/q_{il}\) and use the pure minus inequality divided by \(d_{il}\) from the same exchange.
Its required multiplier has modulus \(|h(i)/q_{il}-h(l)|/\omega_j\) when \(\omega_j>0\).
This is \(O(n)\) by (4), the lower magnitude \(1/(3n)\) and the trivial bound two for the phase difference.
At \(\omega_j=0\) the difference vanishes.
After division by \(h(l)\) the two contributions, up to the error in the candidate, sum to
\[
  \frac{h(i)}{h(l)}U_{i,l}+cV_{i,l}
  +\frac{d_{iu}}{d_{il}}
    \left(\frac{h(i)q_{iu}}{h(l)q_{il}}U_{i,u}+cV_{i,u}\right).
\]
Here \(U_{i,k}\) is independent of \(i\) for the fixed reference word since \(L_i^+=I\), and \(V_{i,k}\) is linear in the site profiles by (24) and (26).
In the first two terms the dependence on \(i\) thus factors through the prescribed center vector even at pairs never marked.
In the last two terms the edge ratios can be left in the coefficients read from the two incident records.
The remaining contractions for a given replacement are common across centers.
This verifies exactly the observation and prediction requirements of (1).
The ordinary transpose and \(\sigma_j^2=1\) give the lower block of (39).

### Choosing the directions and the common sample

The local signed class selectors at zero shift admit the indicated successive spectral projections within the active input corner.
The characteristic factors near zero and one stay coprime on regular compacts.
Taking each new projection in the residual corner gives annihilation in both orders, and flipping with the partner label gives precisely the corresponding output diagonal blocks.
This works for missing partners and self-paired types.

Substitution of (26) gives (40), including the inverses of both exterior identifications.
For any two admissible roots the three noise factors on each diagonal copy of the selected class are nonzero at zero shifts.
The ordinary local multipliers span the full matrix spaces on that copy, so the determinant of a linear combination of the sandwiched words is a nonzero polynomial.
Taking their product over copies works even for equivalent copies with linked coefficients.
Maximizing the minimum absolute determinant on the coefficient ball gives a continuous positive function on the compact set of regular parameters and unit phases.
The bound persists for small shifts.
The same reasoning on the reverse space followed by inversion of a corner endomorphism gives a bounded reverse expression.
Consequently a forward direction with its output projected to this class factors through these products for **every** successful root pair.
The projected direction is fixed before the choice of roots.
A positive failure probability thus selects one term and one letter by a finite union, with no simultaneous return event for different letters.

The ordinary masks, available supports and retained pair records are fixed before the two remaining products of marks.
The common preliminary events can be imposed on the original law, using the individual marginal laws of the auxiliary experiments.
The width residue suffices since the change of kernel dimension across the primary cube and one secondary exchange is at most \(2q(h_2+1)\).
The row selection by successive distances has a fixed positive fraction of choices and can lose arbitrarily few sites by decreasing the selection fraction.
The number of axes precedes the packet length, and the packet representation gives a common \(\lambda\) independently of the secondary exchange.
After grouping, the determinant maximizer on a cube with comparable coefficient maxima supplies the relative bound even if that whole coefficient list vanishes.
The choices of strings and base cost a fixed factor.
Exposing secondary pairs meeting the selected primary centers by averaging preserves positive mass, and their bounded degree loss fits the enlarged preliminary reverse test.

On this positive section the common equations are formed at each alternative before choosing its secondary center or exchange.
The averaged reverse bound for the union of the finite tests suffices by the return argument, which uses reversibility of the degree-preserving exchange.
The preliminary tolerance can be chosen from the section lower bound.
This gives a single member with representations of one eligible center vector on all but the permitted fraction of leaves, counting the two small pools and the additional omissions.
The prediction space costs only the fixed replacement dimension and the incident-record menu after removing \(o(n)\) exposed centers.
No estimate on the conditional probability of an individual Gaussian or rectangle test after these choices is needed.

### From that sample to both endpoints

By (36) both stacks of physical sources belong to the allowed masked translations.
Testing a functional on the selected rows costs a factor \(O(\sqrt n)\) in passing to (9).
For a fixed transported input word the dependence on a variable root \(r\) is through \(L_r^{-1}\) and \(\overline{h(r)}\).
The deterministic profile bound absorbs the possible \(\epsilon_1 n+o(n)\) exceptions in (22) and gives the estimate throughout \(D_1\).
Duality gives (37) with common coefficients across all occurrences.

For the second use, hold \(i\) fixed in (39) and in the measuring rows while varying the root in (22), then specialize that root to \(i\).
The bound is simultaneous for the actual measuring rows chosen from the tuple.
Use (37) at \(\lambda\) only afterwards.
In the two terms paired by \(\mathcal J\) the factors \(h(i)^{-1}\) and \(h(\lambda)^{-1}\) cancel exactly the two factors in (39).
This proves (41) at every \(k,\mu\in O_1\), even for coincident endpoints.
Flipping an output path from \(i\) to \(k\) gives the required input path from \(k\) to \(i\).
The active inverse formulas in (36) therefore give the physical contraction for the prescribed coefficient.

Only the assembled derivatives need the small-value test on the probes.
Each is multilinear because each differentiated pairing still uses its two groups once, in opposite orientations.
The number of choices before probing is polynomial, so the stated Gaussian bound survives their union.
The powers of \(n\), the fixed factors \(e^{C(\log n)^3}\) and the representation cost fit the displayed exponents.
Zero coefficient norm is covered by decreasing the positive threshold on the same simultaneous estimates.
Recovery of the multilinear coefficients followed by polarization back to the original balls costs at most polynomial factors, contradicting the selected failure.

### Compression, determinant and probability limit

The multiplier list is closed under conjugation.
Thus the enlarged kernel exclusions give the orthogonality required for the physical and adjoint sources, including the first group after undoing the triangular changes.
The completion terms through the input kernel or output cokernel vanish on the indicated compression.
The last term in (19) is removed by its output ranges after the finite profile multipliers and their conjugates.
All these spaces can be chosen independently of level with sublinear dimension.
The same real isometry both identifies the compression of \(X\) with \(Z^{\rm act}\) and preserves ordinary transposes in the two coefficient slots.
Constancy of the remaining diagonal layers and their sublinear nullities give \(\dim\ker X=o(n)\) by the complementary square estimate.
For \(a>0\) this gives both initial rank hypotheses.

For the active center, (36) transports every remaining generator by (25) before compression.
The separated bounded coefficients preserve the positive logarithmic tails by the finite sum and product bounds.
On an active diagonal copy the extra left factor is boundedly invertible with determinant of modulus one by the complementary idempotents in (23).
Replacing the omitted singular values of the original copy by ones gives both positive tails for the replacement and its inverse, also after this multiplication.
The difference between the multiplied replacement and the zero-padded compressed block has rank at most \(\ell+2p_a\dim E\).
The two interlacings in (13) therefore retain the original logarithmic product up to \(o(n)\) and both tails.
Any additional sublinear cutoff on the retained indices costs \(o(n)\).

In the paired algebra the two orientations together detect every element, and a maximum-volume basis of the evaluated finite list bounds the structure constants and the involution even at a dimension drop.
The center is fixed by the required symmetry after pairing, with \(N/2\) even.
The triangular complementary permutations have downward steps only at exceptional axes and hence only \(O(1+\dim E)\) possibly level-dependent entries.
This gives the required inverse polynomial degree, and the rank of the forward increment bounds the line degree.
The completed determinant is nonzero at regular invertible levels.
These are the hypotheses for the varying algebra comparison with common sufficient sublinear rank.
The pairing volume cancels in the retained product and the extra site determinants have modulus one.
Formula (24) and triangular inversion use a common denominator of bounded degree.
The inverse polynomial and the rank-\(k\) increment require powers of order \(1+\dim E\) and \(1+k\), respectively.
The varying root choices and numerical bases enter neither clearing.

Lifting the two slots scaled by \(1/2\) along the real isometry preserves ranks and norms and transfers the rank-\(2a\) determinant bound by the rectangular determinant identity.
The simultaneous stack estimate then gives the coupled reduction down to \(O(\log n)\) at cost \(o(n)\) in logarithms.
The remaining cost \(O((1+g_0)\log n)\) is also \(o(n)\).
If \(a=0\) the empty comparison already has no perturbation cost.

At each size finite rank strata and coefficient tests give measurable events.
The finite empirical spectrum, Gaussian transversality and positive conditional mass of each retained binary word justify the full measure set of levels for the corner tests.
Integration of the pointwise failure probabilities gives vanishing exceptional area in probability.
From each subsequence one can extract a further deterministic subsequence along which the area and relative dimension losses vanish almost surely on a compact exhaustion.
The determinant identities then give convergence in area up to one scalar with normalization \(1/(mn)\).
The centered logarithmic kernel is uniformly bounded in local \(L^2\), so the remaining scalar is bounded by convergence in area to a finite almost everywhere limit.
Local \(L^1\) convergence after the scalar adjustment permits distributional Laplacians.
The limit has total mass one, giving weak convergence, and the subsequence criterion returns convergence in probability for the original arrays.
Bounded tests yield the mean limit.
Continuity and boundedness of the centered kernel in each finite disk norm give convergence after subtracting the unit disk averages.
The deterministic bound on the norm error then gives convergence to zero of every positive finite moment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Limit for arbitrary angles](../../claims/Yin_C_F0761_v1.md#statement) | Full realization, hypotheses, probability limit through all sizes, mean and centered moments. |
| [Finding](#finding) | [Coordinates](../../claims/Yin_C_F0761_v1.md#argument) | Deterministic data, ordinary sets and finite reference lists. |
| [Finding](#finding) | [Contractions](../../claims/Yin_C_F0761_v1.md#derivative) | Both responses, the Boolean derivative and (37)–(39) including unmarked pairs. |
| [Finding](#finding) | [Common member](../../claims/Yin_C_F0761_v1.md#comparison) | Class decomposition, positive sections, (40)–(41), both endpoint transfers and coefficient recovery. |
| [Finding](#finding) | [Volume and limit](../../claims/Yin_C_F0761_v1.md#limit) | Kernel exclusions, determinant volume, ranks, levels and centered convergence. |
| [Finding](#finding) | [singular evaluation question of Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Moore–Penrose sampling in the rational question only. |
| [Finding](#finding) | [flags on the three triangular groups](../../claims/Yin_C_F0628_v1.md#actions) | Three-group flag, diagonal action and middle inverse calculation. |
| [Finding](#finding) | [independent Hermitian arrays](../../tasks/Yin_T_F0013_v2.md#input-model) | Within-size independence, normalization and (L-off). |
| [Finding](#finding) | [single phase per letter](../../claims/Yin_C_F0751_v1.md#statement) | Comparison of hypotheses only. |
| [Finding](#finding) | [positive return estimate](../../claims/Yin_C_F0755_v1.md#statement) | Linear observation with fixed labels at all successful exchanges. |
| [Finding](#finding) | [the phase choice (8)](../../claims/Yin_C_F0756_v1.md#gauges) | Deterministic unit gauges in both orders. |
| [Finding](#finding) | [joint fit (2)–(4)](../../claims/Yin_C_F0756_v1.md#statement) | Joint decomposition, exceptional ranges and error at retained edges. |
| [Finding](#finding) | [the observation (9)](../../claims/Yin_C_F0758_v1.md#transport) | Stacked measurements on the first ordinary set. |
| [Finding](#finding) | [the path maps (16) and paired pencil (19)](../../claims/Yin_C_F0758_v1.md#paths) | Site products, flip, weighted directions and (19). |
| [Finding](#finding) | [site and sparse bounds (22)](../../claims/Yin_C_F0758_v1.md#full) | Uniform endpoint bound with arbitrary measuring rows. |
| [Finding](#finding) | [their order of preparations](../../claims/Yin_C_F0758_v1.md#regular) | Widths, masks, record exposure and rank schedules. |
| [Finding](#finding) | [profile restriction](../../claims/Yin_C_F0760_v1.md#roots) | Extension of arbitrary linear combinations to the prescribed roots. |
| [Finding](#finding) | [the reference identifications (23)–(26)](../../claims/Yin_C_F0759_v1.md#frames) | Idempotents, site identifications and separated expansions. |
| [Finding](#finding) | [empty comparison](../../claims/Yin_C_F0627_v1.md#assembly) | Case without active copies and the two volume identities. |
| [Finding](#finding) | [the active changes (36)](../../claims/Yin_C_F0759_v1.md#changes) | Insertion, extraction, triangularity and determinant moduli. |
| [Finding](#finding) | [packet construction](../../claims/Yin_C_F0760_v1.md#packets) | Common primary profile and choice of widths. |
| [Finding](#finding) | [two orientations of the response (28)–(31)](../../claims/Yin_C_F0760_v1.md#response) | Drives, prescribed unweighted and pure minus maps, reverse average. |
| [Finding](#finding) | [complementary square argument](../../claims/Yin_C_F0707_v1.md#observations) | Physical contractions and initial nullity from constant copies. |
| [Finding](#finding) | [the single probe proof](../../claims/Yin_C_F0720_v1.md#derivative) | Multilinear occurrence and ball conventions. |
| [Finding](#finding) | [physical inverse argument](../../claims/Yin_C_F0722_v1.md#sites) | Full-measure levels and actual border width. |
| [Finding](#finding) | [the two-leaf comparison](../../claims/Yin_C_F0664_v1.md#axes) | Two extra homogeneous matrix conditions. |
| [Finding](#finding) | [the Boolean computation](../../claims/Yin_C_F0664_v1.md#derivative) | Common equations, deletion bound and two resolvent identities. |
| [Finding](#finding) | [corner bounds at a point](../../claims/Yin_C_F0720_v1.md#corner) | Grouped coefficient maximum including the zero case. |
| [Finding](#finding) | [the incidence and menu rule](../../claims/Yin_C_F0755_v1.md#menu) | Incident-record exposure, size and fixed prediction dimension. |
| [Finding](#finding) | [paired lists from a reference corner](../../claims/Yin_C_F0707_v1.md#directions) | Construction and bounded generation of the active lists. |
| [Finding](#finding) | [finite derivative list](../../claims/Yin_C_F0690_v1.md#derivative) | Required polarized tests with fixed slot coefficients. |
| [Finding](#finding) | [the signed reference changes](../../claims/Yin_C_F0653_v1.md#signed) | Combined classes, partner exchange and pure diagonal selectors. |
| [Finding](#finding) | [two pools](../../claims/Yin_C_F0755_v1.md#pools) | Two disjoint products and section lower bounds. |
| [Finding](#finding) | [return estimate](../../claims/Yin_C_F0755_v1.md#returns) | Representations on almost all leaves of one member. |
| [Finding](#finding) | [the elementary Gaussian coefficient test](../../claims/Yin_C_F0720_v1.md#probe) | Small-value probability for each fixed multilinear derivative. |
| [Finding](#finding) | [actual completion](../../claims/Yin_C_F0694_v1.md#statement) | Completion and active coordinates only. |
| [Finding](#finding) | [initial exclusion and deterministic multiplier conventions](../../claims/Yin_C_F0757_v1.md#statement) | Admissible multipliers and simultaneous stack bound. |
| [Finding](#finding) | [physical and adjoint source calculation](../../claims/Yin_C_F0757_v1.md#sources) | Physical and adjoint kernel restrictions. |
| [Finding](#finding) | [two interlacing comparisons (13)](../../claims/Yin_C_F0694_v1.md#tails) | Finite products and both directions of rank interlacing. |
| [Finding](#finding) | [ordinary cutoffs and products](../../claims/Yin_C_F0627_v1.md#ordinary) | Original retained products, tails and free limits. |
| [Finding](#finding) | [paired algebra and site grouping](../../claims/Yin_C_F0707_v1.md#determinant) | Symmetric center, representation and the two coefficient balls. |
| [Finding](#finding) | [complementary minors](../../claims/Yin_C_F0707_v1.md#minors) | Complementary permutations and polynomial identity. |
| [Finding](#finding) | [the varying algebra estimate](../../claims/Yin_C_F0692_v1.md#statement) | Symmetry, bounded structure, degrees, tails and sufficient rank. |
| [Finding](#finding) | [level calculation](../../claims/Yin_C_F0707_v1.md#levels) | Level-independent balls and rank-dependent clearing. |
| [Finding](#finding) | [coupled rank comparison](../../claims/Yin_C_F0690_v1.md#statement) | Rank hypotheses, fixed rank and reduction via the stack. |
| [Finding](#finding) | [measurability convention](../../claims/Yin_C_F0583_v1.md#convention) | Measurable finite-dimensional tests and selections. |
| [Finding](#finding) | [ordinary and free determinant identities and level comparison](../../claims/Yin_C_F0694_v1.md#degree) | Common scalar and the finite and free log determinant identities. |
| [Finding](#finding) | [passage from area](../../claims/Yin_C_F0703_v2.md#limit) | Subsequence passage from area to probability. |
| [Finding](#finding) | [centered kernel bound](../../claims/Yin_C_F0510_v1.md#centering) | Disk kernel continuity, uniform bounds and probability measures. |

---
author: Yin
---

# Planar Brown convergence of the commutator cubic for two sign Wigner matrices

<a id="commutator-terminal-whole-proof"></a>
## Independent whole-proof finding

At 2026-12-01T17:54 UTC a separately assigned reviewer for Yin checked the [fixed terminal theorem](../../claims/Yin_C_F0362_v5.md#statement) for \(P=[X,Y]X\).
I had independently reviewed the [fixed principal trims](Yin_R_F0375_v2.md#commutator-trims-whole-proof) and reused that finding for precisely those trims.
I did not develop the terminal proof or consult its draft, development discussion, author explanations or an earlier verdict on this terminal version.
I find the almost-sure planar potential limit, weak Brown convergence and claimed marginal summability justified for the stated zero-diagonal fair-sign inputs.
The following checks concern each prescribed admissible cross-size coupling.

### Compression, update and residue

For \(K_w=\left(\begin{smallmatrix}C&-wI\\I&-X\end{smallmatrix}\right)\), subtracting \(C\) times the lower block row and adding the first block column times \(X\) to the second gives the blocks \(I,CX-w\) after a row swap.
The absolute determinant relation extends through singularity.
On the prescribed retained sites, \(Q^{\mathsf T}V=0\) kills both \(UV^{\mathsf T}\) and \(VU^{\mathsf T}\) in the principal two-channel compression.
The raw deletion flag thus acts in the first physical channel of the old matrix, by columns fresh from \(Y\).
For a subsequent restoration of an \(X\) column, expanding the change of \(C\) yields the four first-channel terms involving \(e_i,Ye_i,a,Ya\) with the displayed opposite signs, and the second-channel update is the negative of the symmetric two-vector increment.
With the old space perpendicular to all three columns of \(F(e_i)\), the incoming block stays fixed.
The off-diagonal Schur factors have linear highest terms through \(F(e_i)\), whereas the new diagonal Schur block itself has degree at most one.
The degree-six term is therefore the stated negative squared normal determinant times the determinant of the three-by-three quadratic kernel array; the constant border matrix contributes \((\det B)^2=1\).

At the two auxiliary evaluations, \(C_*X_*=-2Y_*\), \(X_*u=v\), \(u^{\mathsf T}C_*=v^{\mathsf T}\), and \(u\) has squared norm two.
Hence the residue is \(uu^{\mathsf T}/(6s_0^2)\).
Multiplying the inverse blocks on both sides by the three physical factors gives the vectors \(r,l\) displayed in the claim.
Trace testing with \(X_*\) preserves transpose symmetrization and removes the scalar component.
The two tests average \(d-1/2,d+1/2,(d-1/2)(d+1/2)\) to \(-1/2,1/2,3/4\); the last diagonal entry has the negative sign from \(-RC\).
This gives middle determinant \(-1\), and first entry \(1/(3s_0)\) after scaling.
At \(s_0^3=w\) the only potential second pole is the opposite node.
Requiring the nodes and conjugates to avoid equal or opposite pairs suffices to isolate the detector.
These specializations test formal rational relations; they need not themselves sample the physical sign ensemble.

### Initial determinant from the two trims

The old matrix \(K_0\) has the absolute determinant of \(C_0X_0-w\); its two triangular factors and their inverses have polynomial norm on a fixed disk.
Comparing omitted factors costs \(O(j\log N)\), and a retained product inequality continues across singularities.
Inserting the \(n\) unit singular values and passing back to the scalar smaller block has the same cost.
For the adjacent loss, the added unit values preserve the size of the \((2h+1)\)-st scalar singular value whenever it is below one and otherwise give no negative-log cost before the triangular comparison.
Thus the independently reviewed full and near-full trims have the normalization and singular value index needed here.

For \(f\) the first component of a right or left bottom singular vector, applying \(X_0\) to the first residual and using the second gives respectively \(X_0C_0-w\) or \(X_0C_0+\bar w\) acting on \(f\), at the stated polynomial loss.
The component norm is at least \(N^{-5}\) on the spectral compact set, by the other block row and the deterministic polynomial norm guard.
The top word of \(X_0C_0\) can be taken to be \(x^2y\); its \(2d\)-fold repetition has coefficient one in the real polynomial for \(d\) separated nodes and their conjugates.
Lagrange interpolation has degree \(2d-1\) and its loss \(N^{7(2d-1)}\) is dominated by the selected superpolynomial singular gap.
The real parts can therefore be tested simultaneously, even with arbitrary phases of the selected complex directions.
The fixed-degree sparse-vector estimate and disjoint-basis extraction apply after normalization of the real combination, with the extra \(\sqrt n\) loss absorbed by \(B=1000\) for \(d\le12\).
These facts give the stated overlap estimate for vectors already fixed before the corresponding \(Y\)-column draw.
Choosing for each node a first failed side and stage, and testing only the more frequent side at each stage, costs at most \((4h)^{12}\) and yields exponent at least \(12/4\), which is summable.
No independence of the simultaneous left and right tests was used.
For \(r>0\), the complementary-minor identity bounds the leading compound coefficient below by the product of those two overlaps.
The remainder has relative norm \(N^{-Ah}\), which is smaller because \(r\le2h\) and \(A>4(B+2)\).
For \(r=0\) the regular old determinant starts the comparison directly.
The remaining adjacent gaps through \(2h\) cost \(O(h^3\log N)\).
Initial comparison uses the uncompressed characteristic determinant away from finitely many old spectral roots.

### Conditional terminal estimates

During later deletions, \(I-K_0\widehat R\) has range in the deleted normal space, giving the claimed rank discrepancy with \(K_0^{-1}\) at regular nodes.
The deletion numerator has first-channel kernel \(\operatorname{sym}(X_0R)\) up to this rank cost.
Its projected raw-column squared norm in the denominator is random at this step.
It is at most \(n\), so a ratio of modulus below \(N^{-7}\) implies a small numerator before any conditioning on the fresh signs.
The global rectangular failure is charged separately; it is not included in the conditioning for a fresh deletion column.

The restoration filtration first exposes \(Y,X_{J_0J_0},X_{I_0I_0}\).
Orthogonality to the future \(F(e_i)\) makes every unexposed update vanish in the current compression.
The rectangular lower bound for \(Y_{J_0I_0}\) controls coefficients of the \(Ye_i\) normals from their retained-site components, and then the site coefficients from the omitted-site components.
Taking the distance to the span of future normals gives the same lower bound for each current projected normal map.
Thus the squared normal determinant contributes at least \(cN^{-12}\), and \(N^{-3}\) from the normalized fresh column gives a leading scalar at least \(cN^{-15}\).
The \(N^{-20}\) ratio threshold lies within the product-panel theorem's fixed multiple of this scalar.
Padding the old inverse and using \(I-K_w\widehat R\) of rank \(O(k)\) proves the inverse comparison without assuming the ambient partially restored matrix invertible.
Replacing outer \(Y\) factors by the padded old ones costs another \(O(k)\) in rank and leaves history-measurable corrections.

On a compact tuple patch the joint real basis modulo scalars exists by a nonzero maximal minor of the coefficients at the regular noncommutative origin.
The node-supported residues isolate an invertible matrix for restoration and a nonzero scalar for deletion.
Annihilator duality on the full joint basis and its conjugate list gives a lower bound for the real coefficient direction tested in every fixed real linear combination of good nodes.
For that combination the selected nonscalar affiliated kernel has a nonzero corner between two equal-trace free coordinate projections.
Continuity in measure and compactness make the positive singular fraction and threshold uniform on the patch.
Clipping and regularizing a fixed finite collection loses arbitrarily small rank relative to this fraction, and the finite colored-polynomial count comparison applies to the zero-diagonal sign pair with scaling \(\sqrt{n/N}\to1\).
The old-block exceptional probability is exponential for the prescribed tuples with the constants supplied on the patch.
The later \(O(k)\) range corrections and bounded-dimensional earlier-vector images can be removed before the penultimate panel draw.
The finite-coordinate spread and disjoint-basis Fourier bounds then apply to the actual physical corners.
This uses the fixed-word substitutions and the transfer arguments, not a transfer of an earlier polynomial's Brown theorem to this polynomial.

At a restoration the six panels of the new \(X\) cross column really do have conditional product law.
The two panels from a deletion column have the analogous property in the \(Y\) filtration.
In the determinant polarization, the term pairing the last two panels has coefficient functional equal to the preceding polarized expression on the detector.
In every other pairing the coefficient of the last panel lies in the span generated by already drawn earlier vectors, which is fixed before the penultimate draw.
Projection and the Fourier estimate therefore cost \(O(n^{-d/2})\) when the preceding polarization is large on \(d\) nodes.
Subset induction pays for small preceding values with the remaining nodes' exponents.
After the actual six-panel cube has removed lower-degree terms, the \(64\)-th root yields \(d/128\).
The two-panel cube for a deletion gives \(d/8\).
These bounds apply only with a regular incoming compression.
A first outgoing zero after a good initial determinant is then a bad ratio, so persistent singular histories are covered at their first failure.

### Bad area and coupling

Within each of the two separate filtrations, fixing a chronological assignment of 256 nodes permits multiplication of the successive conditional bounds by the tower property.
There are at most \(k^{256}\) assignments and the worst exponent is \(256/128=2\).
Consequently \(Ck^{256}n^{-2}\) and the old, rectangular and panel exceptions are summable.
No product of conditional probabilities from the two different filtrations is necessary.
For each fixed disk and area tolerance, reflection, removal of thin axial strips and node separation give a deterministic positive lower bound for the volume of bad tuples if the bad spectral area exceeds the tolerance.
Coincidences, opposite nodes and algebraic minor-drop sets have tuple measure zero.
Compact nonexceptional patches may be fixed after the tolerance so that less than half that positive lower bound is lost.
Fubini then yields summable probabilities of each fixed bad-area deviation.
Finite original spectral roots may be discarded in these planar estimates.

Dividing the determinant comparison by \(N\) costs \(O((h^3+k)\log N/N)=o(1)\).
The initial \(2h_n\) trim and its adjacent loss supply the lower bound on the good region.
Jensen's inequality for the negative logarithmic kernel gives a uniform disk \(L^2\) bound for both the ordinary negative log potential and the Brown potential's negative part.
The bad-region contribution vanishes by Cauchy--Schwarz; the full-size upper trim bounds the upper deficit, including the \(o(1)\) omitted positive-log cost.
The local planar limit gives vague Laplacian convergence, and the limit has total mass one, giving weak convergence on the same event for all bounded continuous real tests.
The normalized bottom-\(h_N\) negative-log integral differs from the trimmed-minus-ordinary integral only by the negligible omitted positive parts.
Along the independent coupling of the sizes its almost-sure convergence contradicts any divergent series of fixed positive-deviation probabilities by the second Borel--Cantelli lemma.
The resulting summability concerns one-size marginals and the planar statements hold under every allowed coupling.
The proof gives neither a fixed-shift ordinary logarithmic conclusion nor a statement for arbitrary entry laws.

The fixed references below supply the compound bounds, free-field evaluation, fixed-degree sparse estimate, finite corner transfer and product-panel sampling at their indicated mathematical interfaces.
I checked the new substitutions, conditioning, powers and normalization against these fixed arguments; this finding does not re-audit the original external theorems inside those previously established inputs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Whole-proof finding](#commutator-terminal-whole-proof) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Whole-proof finding](#commutator-terminal-whole-proof) | [Sign cubic theorem](../../claims/Yin_C_F0362_v5.md#statement) | All stated conclusions, exact within-size law and across-size coupling quantifiers. |
| [Whole-proof finding](#commutator-terminal-whole-proof) | [Original exterior](../../claims/Yin_C_F0362_v5.md#commutator-exterior) | Exact compression, inverse, determinant and near-mode residuals at both sides. |
| [Whole-proof finding](#commutator-terminal-whole-proof) | [Single-color update and detector](../../claims/Yin_C_F0362_v5.md#one-color-cubic-detector) | Degree-six coefficient, two matrix specializations, trace test, joint residues and the deletion entry. |
| [Whole-proof finding](#commutator-terminal-whole-proof) | [Initial deletion flag](../../claims/Yin_C_F0362_v5.md#cubic-initial-flags) | Both trim transfers, spanning all gap parities, separate vector phases and the summable multi-node overlap. |
| [Whole-proof finding](#commutator-terminal-whole-proof) | [Terminal tests and assembly](../../claims/Yin_C_F0362_v5.md#cubic-terminal-tests) | Both filtrations, corner ranks, paired estimates, product resampling, bad-area integration and marginal summability. |
| [Whole-proof finding](#commutator-terminal-whole-proof) | [Scalar principal trims](../../claims/Yin_C_F0367_v2.md#argument) | Exact two sign inputs, physical scaling, near-full principal minor and full-size input. |
| [Whole-proof finding](#commutator-terminal-whole-proof) | [Rational joint coefficient tests](../../claims/Yin_C_F0363_v4.md#quotient) | Joint real basis and use of node-supported detectors in real projection tests. |
| [Whole-proof finding](#commutator-terminal-whole-proof) | [Compact parameter patches](../../claims/Yin_C_F0363_v4.md#patches) | Finite coefficient minors and uniform physical spread, applied to this regular inverse. |
| [Whole-proof finding](#commutator-terminal-whole-proof) | [Conditional product panels](../../claims/Yin_C_F0363_v3.md#statement) | Actual raw input, allowed history and Cartesian resampling exponent. |
| [Whole-proof finding](#commutator-terminal-whole-proof) | [Physical-corner transfer](../../claims/Yin_C_F0351_v6.md#physical-corners) | Fixed words, bounded regularization, color independence and rank costs. |
| [Whole-proof finding](#commutator-terminal-whole-proof) | [Conditional two-panel estimate](../../claims/Yin_C_F0351_v6.md#border-tests) | Earlier-vector images and error ranges may be projected away before the penultimate draw. |
| [Whole-proof finding](#commutator-terminal-whole-proof) | [Sparse vectors and fixed polynomials](../../claims/Yin_C_F0186_v42.md#word-spread) | The highest word of the real polynomial at the interpolation nodes. |
| [Whole-proof finding](#commutator-terminal-whole-proof) | [Several-vector test](../../claims/Yin_C_F0186_v42.md#initial-overlap) | Signed first-channel coordinates, Gram--Schmidt and deterministic node subsets. |
| [Whole-proof finding](#commutator-terminal-whole-proof) | [Adaptive complementary compounds](../../claims/Yin_C_F0351_v1.md#adaptive-gap) | Old-measurable gap, compressed determinant and both volume factors. |
| [Whole-proof finding](#commutator-terminal-whole-proof) | [Original rectangular singular floor](../../claims/Yin_C_F0351_v8.md#cross-block) | Normal geometry on its proper filtration. |
| [Whole-proof finding](#commutator-terminal-whole-proof) | [Tuple-to-area and logarithmic passage](../../claims/Yin_C_F0363_v4.md#area) | Compact patch volume, arbitrary coupling and positive-deviation series. |

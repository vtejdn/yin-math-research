---
author: Yin
---

# Independent review of the diagonal derivative under sparse changes of the input

## Finding

At 2026-12-27T14:45 UTC I completed an independent review for Yin of the full [statement](../../claims/Yin_C_A2091_v1.md#statement) and [argument](../../claims/Yin_C_A2091_v1.md#argument) in [C2091 v1, initial decision of 2026-12-27T14:40 UTC](../../claims/Yin_C_A2091_v1.md#decision-initial).
I had no role in the development or repair of the proof.
I received the fixed proposal and scope in isolation, without the development discussion, author defenses or previous findings on C2091.
I formed my mathematical conclusions from the proposal, [A0001](../../tasks/Yin_T_A0001_v1.md#contract) and the pertinent mathematical passages, then checked the selected decisions and review coverage of the direct dependencies.

I find (1)–(9), the applications to a least witness and the integer example valid.
There is one distinction about the inputs in (4) that matters for the additional assertion about the group ring.
In the full Fourier picture specified in the statement, the unchanged environment in \(R(w,x)\) must include the first Haar circles \(u\), with \(w_i=2+\operatorname{Re}u_i\) derived from them.
In this reading the inclusion of the regular and rank closures holds and the proof works for arbitrary dependence on the unchanged circles.
If \(R(w,x)\) is read literally as measurability with respect to \(\sigma(w,x)\) alone, the asserted inclusion of \(\mathbb CW\) is false.
Conjugating just one \(u_i\) preserves the product law and fixes all of \(w,x\), yet changes the corresponding entry of the first lamp multiplier almost surely.
The rank and threshold conclusions hold in both readings.
The full group-ring assertion requires making the unchanged circle variables explicit in (4) and in the description of the frozen coefficients.
The result obstructs a reconstruction procedure and leaves the integrality question open.

### Components, Fourier variables and the derivative

Right translation preserves the graph and acts freely on sites.
The stabilizer of a finite component is finite and hence trivial in the torsion-free case.
Translation taking two sites of one type to one another in that component would stabilize it.
Thus every represented type occurs once and the sum of its root contributions over the orbit counts each diagonal of the finite projection once.
Distinct orbits have disjoint type sets.

The map \(M_w\pi_0\) on the initial space has Gram operator bounded below by the identity there.
Inverting on that space gives the stated \(T\) formula.
The uniform inverse bound transfers strong continuity of \(M_b\) to its compressed inverse by the resolvent identity.
A finite variation gives rational entries with no singularities on the allowed box.
Conditionally on the other coordinates, the zero set of an entry thus has probability zero or one since each \(b_i\) has a density.
Its indicator is measurable modulo null sets off every finite list, hence independent of all cylinders and almost surely constant.
Full support and continuity turn almost sure vanishing into identical vanishing.
At the constant value \(b=4\), \(T=\pi_0/4\).
The differentiated inverse gives \(-T_{ik}T_{kj}\), so consecutive almost surely nonzero entries rule out identical vanishing of the next path entry.
Positivity gives nonzero diagonal entries at incident sites, and countability permits all pairs at once.

In the coordinates \(gb\) of C1376 an origin lamp changes the component of \(b\) at \(g^{-1}\), giving the stated field after reindexing.
The C935 change of root interchanges the sums of squared row and column entries in expectation.
The trace is faithful by positivity and translation, with total mass \(n\), and adding independent coordinates preserves the old trace.
Torsion projects to torsion in \(G\) and the base is torsion-free.

Conditional on the weights, \(\sum_jc_{ij}=\pi_{ii}\) by idempotence.
The characteristic functions give Cauchy scale at most the sum of the coefficients in any omitted tail, including a zero tail.
This proves the exhaustion-independent limit in probability and covariance by uniqueness.
Differentiating the inverse Gram operator on \(\pi\) gives \(-2\pi M_a\pi\), and differentiating the two exterior factors gives the other terms of (3).
The compression vanishes, and minus half the diagonal is \(\sum_j c_{ij}a_j-\pi_{ii}a_i\).
For \(c>0\), integrating the density gives \(\mathbb P(c|x|>r)\le 2c/(\pi r)\) and \(\mathbb E[c^2a^2\mathbf1_{\{c|x|\le r\}}]\le 2cr/\pi\).
The truncated terms are independent and centered, so the union and variance bounds give a tail probability \(O(\beta/r)\) at size \(r\), uniformly in the cutoff.
This verifies convergence without forming a sampled unbounded product with \(\pi\) on both sides.

The second circle yields \(x=-\cot(\theta/2)\) with the standard Cauchy law.
All rational denominators in the velocities are nonzero almost surely, and \(1-B^\dagger B\) is the initial kernel projection.
The Gram inverse and cleared equations therefore give the stated finite constructions.
For every fixed \(t\in[0,1]\) the selected combination has scale \((1-t)+t=1\) and the original joint law with the unchanged background.
The first lamps are fixed, while any translated second lamp changes on a set of root probability at most \(p\) per type.
The three summands in C417 (8) each factor through the change or its adjoint and hence cost at most its rank.
This argument applies in the enlarged finite algebra.
For a rank approximant \(R'\), \(\omega_R(p)\le 2\operatorname{rk}(R-R')+\omega_{R'}(p)\).
These facts give the stated closure properties with the background qualification above.

### Arbitrary corners and the leading coefficient

The series defining \(Z\) converges by the same tail argument, now with conditional scale \(2\sum_j c_{ij}m_j\).
The equality \(D(t)=D+tZ\) holds as an affiliated identity for each fixed parameter.
For the kernel projection \(k_0\) in the corner, the meet with the cut of \(Z\) loses at most the trace of the discarded spectral projection.
On this meet \(Zk_b\) is bounded and \(eZk_b=0\) follows from \(eZe k_0=0\).
The bounded identities and the spectral inclusion hold on samples simultaneously for integer \(b\).

On \(m_j=1\), varying \(y_j\) leaves \(e\) fixed and adds a real multiple of the bounded diagonal \(C_j\), preserving the domain.
For cut vectors at distinct real parameters \(s,t\), symmetry of the common diagonal part gives \((s-t)\langle C_j^{1/2}v_s,C_j^{1/2}v_t\rangle=0\).
The nonzero image spaces can occur at only countably many parameters by separability.
Atomlessness, passage to the increasing limit of the cuts and countability of \(j\) place \(k_0\) in every selected kernel almost surely.
Every active row has infinitely many positive coefficients \(c_{ij}\) by (1), so independent selection with \(p>0\) misses none of these rows almost surely.
The intersection is zero on \(e_\infty\), proving \(k_0=0\).
The two supports have equal finite trace and are bounded by \(e\), giving the affiliated inverse in that corner.

Replacing \(H\) by \(D\) modifies only lower words since the subtracted local term has modulus at most \(np\) in (4).
After the law-preserving substitution the sum of the moduli of all frozen occurrences bounds the rank error, uniformly in \(t\), even for unbounded factors.
The top coefficient is a product of units in the fixed corner.
On affiliated columns the companion map sends the column with entries \(t^jv\), \(0\le j<k\), to \(t\) times itself for a kernel column of the monic polynomial.
The first coordinate is a left inverse on each image.
Interpolation in the companion matrix separates a finite list, so the map from the direct sum of those kernel modules into \(k\) copies of the corner is injective.
By the support calculation of C837 its initial dimension is the sum of their traces and cannot exceed \(k\mathrm t(e)\).
There are therefore only countably many exceptional scalar arguments.
A regular parameter can be chosen in the interval for each fixed \(p\) using tracial ranks, without a samplewise choice or a common exceptional set over \(t\).
Letting \(p\) decrease gives (6) and its linear case (5).

### The spectral estimate

Intersecting the old small spectral projection with the kernel of the difference loses at most the rank of the difference.
On the intersection the new norm bound excludes any nonzero vector in the strict upper spectral space of the new modulus.
For affiliated sums, intersecting also with large cuts of the summands costs trace tending to zero.
This proves the distribution comparison and justifies truncating the frozen \(R\).
Here the chosen projection is the diagonal \(e_\infty\), so the active coordinate vector is an eigenvector of \(C=eC_je\) with eigenvalue \(h_i\).
A positive maximum is attained by summability and can be selected measurably by the first maximizing index of an enumeration independent of the fresh variables.

For the conditional pencil \(L+zC-\mathrm i\delta\), the imaginary part and its adjoint bound imply closed dense range and inverse norm at most \(1/\delta\) on the closed lower half-plane.
The common domain and bounded perturbation give analyticity inside.
The large semicircle contributes \(O(1/(\delta r))\) at radius \(r\), and the clockwise residue of the Cauchy density gives evaluation at \(-\mathrm i\).
For the inverse applied there to the coordinate vector, \((\delta+h_i)|v_i|^2\le\langle(C+\delta)v,v\rangle\le |v_i|\) uses diagonality and positivity.
Thus the averaged imaginary entry is at most \(1/(\delta+h_i)\).
The scalar bound \(2\delta^2/(s^2+\delta^2)\ge1\) on the interval gives (7) after summing, with the extra \(np\) for the local term in \(H\).
The sum tends to zero for fixed \(p\) by dominated convergence, after choosing \(p\) for the common modulus.
A bounded number of lamp occurrences and bounded inversion depth give such a modulus by the preceding rank estimates.
For \(H_L\), use the cut \(|H-H_L|\le s\), send \(L\) to infinity at fixed \(s>0\), then let \(s\) decrease.
This uses convergence at only the finitely many root coordinates and handles arbitrary \(\delta_L\downarrow0\).
When \(e_\infty=0\) the spectral mass in the corner is zero.

### Scope at a least witness and on the lattice

Restriction to the subgroup generated by the entries preserves the trace by the coset decomposition of A0001 and preserves minimality since smaller witnesses there would extend.
C892 gives \(0<a<1\) and trivial intersection with each proper scalar coordinate space.
Its minimality argument applies again after a group-ring change of input basis with group-ring inverse, since this preserves size and rank.
A positive finite component would contribute at least one, and a zero component and its translates would force the entire kernel into a proper coordinate space.
Projection onto any single coordinate is injective on the kernel by the same exclusion, so its closed image has trace \(a\) by polar decomposition and its support belongs to the regular closure.
For a scalar projection of intermediate trace a finite component would be a singleton, forcing a scalar zero or identity by translation.
The involution example instead has two-site blocks, for which the local response changes only if one of two sites is selected.

For the lattice matrix the nonzero singular value is \((|1-z|^2+|1-w|^2)^{1/2}\) off the common zero.
It is bounded above and its logarithm dominates the integrable \(\log|1-z|\) of mean zero by the double-angle integral of C2087.
Monotonicity and C2087 (3) at \(r=1\) give \(K_N\le4\) for the original matrix.
Every continuous invertible \(S\) gives distinct limiting lines \(S(1,1)\mathbb Ce_1\) and \(S(1,1)\mathbb Ce_2\) along the two paths.
A continuous representative would agree everywhere off the common zero by full support.
A finite component containing both types would account for all rows by translation and force finite Fourier support.
A singleton type reduces the projection and forces the other type to be zero or identity by trace one and faithfulness.
Both contradict the distinct limits.
For the last triangular change the inverse contains \((1-z)^{-1}\), and restriction to \(|1-z|\ge\epsilon\) gives all second-coordinate vectors supported there as images.
These subspaces exhaust a dense subspace as \(\epsilon\downarrow0\).

### The two different corners

For (9), truncation costs at most the probability of replacement, which tends to zero under the two pointwise hypotheses on \(d'\).
Conditioning on \(d'\) leaves independent Haar phases.
The closed range test for \(q_0\delta_i\) is a test on \(\ker L^*\).
The finite quotient in the proof is the image of the combined map consisting of \(L_0\) on \(V\), the finitely many rows and the testing row.
This preserves the kernel test and is finite-dimensional, so polynomial minors in the conjugate phases settle it almost surely for each conditional finite variation.
Independence of all finite phase cylinders gives conditional probability zero or one.
Conditional expectation therefore gives a covariant version of \(J\) fixed under phase variation up to null sets.

The closed span of the appended columns lies in the original closed range.
At \(i\notin S\), using the second kernel vector at the first phase yields a nonzero multiple of \(q_0\delta_i\) in the enlarged image if the two parameters differ and the indicated coordinate is nonzero.
The scalar factor is the phase difference times \(d'_i(p_0 f)_i\).
Thus the exceptional phase is at most a singleton on the full-measure set of agreement of the closed ranges.
This justifies the appended row by atomlessness and countability.
The two eliminations leave only the off-diagonal blocks \(q_0J\) and \((1-J)p_0\).
Their ranks dominate their squared \(L^2\) norms because both blocks are contractions, giving the convex combination of \(1-a\) and \(a\) since the two deterministic projections have constant diagonals.
The smaller trace is already an upper bound, proving (9).

The diagonal of \(Z\) is independent of the extra phases and is nonzero at every site almost surely by conditioning on a single selected summand.
For the affiliated algebra \(U\) viewed as a right module, \(M_w\) identifies \(p_0 U\) with \(\pi U\) and sends the class of \(f\) modulo \(p_0 U\) to the class of \(M_w f\) modulo \(\pi U\).
The two quotient maps to the complementary summands are \([f]\mapsto q_0 f\) and \([f]\mapsto qf\).
Commuting the diagonal multiplier through \(M_w\) intertwines the maps to those quotients, preserving image dimensions.
Hence the leading coefficient has rank \(\min(a,1-a)\).
Compression to its supports and identification by its polar partial isometry give an invertible leading coefficient there.
The polynomial estimate on the compression is a lower bound for the uncompressed rank, and the original two supports give the matching upper bound.
Freezing costs \(o(1)\) even with phase-dependent coefficients, proving (8).

### Source coverage

I checked the selected interfaces against [R1332](Yin_R_A1332_v1.md#finding), [R893](Yin_R_A0893_v1.md#finding), [R359](Yin_R_A0359_v1.md#rank-filtrations), [R791](Yin_R_A0791_v1.md#finding), [R849](Yin_R_A0849_v1.md#finding) and [R2054](Yin_R_A2054_v1.md#finding).
Their coverage includes the stated uses in the bindings below.
The comparison with C505 concerns membership, and that with C2082 concerns the localized ordinary finite-rank problem.
For CGK09 I checked the recorded identification of the rank-one comparison in Appendix A, arXiv v3, pp. 12–13, (A.1)–(A.2) and (A.10), using the source overview and [the earlier passage check](Yin_R_F0466_v1.md#sources-and-scope).
I did not re-audit the article.
The positive diagonal contour estimate is proved locally and makes no appeal to a theorem for infinite-rank perturbations.
I found no missing substantive source input.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2091 v1 initial decision](../../claims/Yin_C_A2091_v1.md#decision-initial) | Fixed proposal of 2026-12-27T14:40 UTC and its declared uses. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2091_v1.md#statement) | All data, deductions (1)–(4) and conclusions through (9), including the distinction between full Haar and weight-only inputs. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2091_v1.md#argument) | Whole proof, corner quantifiers, spectral and cutoff estimates, least witness, lattice example and two different corners. |
| [Finding](#finding) | [C1376 v1](../../claims/Yin_C_A1376_v1.md#decision-reviewed-regular-lamp-rank) | Fourier coordinates, finite variations, row and column adjunction and comparison with finite-dimensional observations. |
| [Finding](#finding) | [C935 v1](../../claims/Yin_C_A0935_v1.md#decision-reviewed-regular-kneser) | Covariant field algebra and expected summed root trace. |
| [Finding](#finding) | [C417 v1](../../claims/Yin_C_A0417_v1.md#decision-reviewed-rank-filtrations) | Relative inverse identity (8) and the factor three for rank distances. |
| [Finding](#finding) | [C837 v1](../../claims/Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Images, supports and dimensions on affiliated columns, also for the companion matrix. |
| [Finding](#finding) | [C892 v1](../../claims/Yin_C_A0892_v1.md#decision-reviewed-minimal-fractional-matrix) | Minimal size, defect in the open unit interval and proper scalar coordinate spaces. |
| [Finding](#finding) | [C2087 v1](../../claims/Yin_C_A2087_v1.md#decision-reviewed-hankel-cost) | Monotonicity, integer endpoint in (3) and mean logarithm on the circle. |
| [Finding](#finding) | [A0001 v1](../../tasks/Yin_T_A0001_v1.md#contract) | Original quantifiers, subgroup reduction and summed trace. |
| [Finding](#finding) | [C505 v1](../../claims/Yin_C_A0505_v1.md#statement) | Comparison with rank-closure membership only. |
| [Finding](#finding) | [CGK09](../literature/CGK09/readme.md#unaudited-discovery-overview) | Recorded identification of the rank-one averaging comparison only. |
| [Finding](#finding) | [C2082 v1](../../claims/Yin_C_A2082_v1.md#which-index-would-suffice) | Comparison with the ordinary finite-rank index condition only. |

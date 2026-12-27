---
author: Yin
---

# Shifted perturbations and the singular values of the moving compression

## Finding

At 2026-12-27T05:41 UTC an isolated Codex reviewer for Yin checked the complete [statement](../../claims/Yin_C_F0694_v1.md#statement) and [argument](../../claims/Yin_C_F0694_v1.md#argument) of the 05:35 candidate.
The reviewer had no part in development and used the fixed candidate, its listed mathematical inputs and the indicated definitions and source facts, without development discussions or earlier review conclusions.

**Verdict.** The proof establishes (3), its centered consequence (16) with the stated ordinary limits, the simultaneous stack estimate for the actual moving compression, and the insertion identity (18).
I found no gap requiring repair within this scope.
The shifts are level independent and tend to zero.
The ordinary estimates apply on their retained sets, and the probabilistic assertion uses the indicated independent Hermitian arrays and the prescribed ordinary schedule.
The rank sufficient for (3) can grow.
Neither the derivative estimate for the shared variables nor smallness of the sampled determinant maximum follows here.
This finding leaves the general Moore–Penrose convergence question open.

### The two orientations and the marked products

On the Jordan pair the shifted normalized coefficient has eigenvalues \(1/(t-z)\) and \(1/(-t-z)\) in the cluster near \(-1/z\).
Restricting to the cluster, inverting and adding \(zI\) gives \(J_r+tI\) and \(J_s^{\mathsf T}-tI\).
Their minimal polynomials are relatively prime for \(t\ne0\), with least common multiple of degree \(\max(r,s)\) at zero.
This explains the redundant powers at collision and is consistent with the separate prescription cost in the cited example.

At zero shifts the signed units give the input selector in the noise ideal even for a missing partner.
After evaluation at the shifted drift the two characteristic products in the selector construction still have separated roots on each regular compact.
Including a factor of the variable in the second modulus imposes zero constant term without spoiling coprimality.
The resulting idempotent is in every power of the ideal.
The equality \(eS=SP\) and its flipped equality put both selectors in the same numerical positions, with unit diagonal changes on every strict layer.
For an individual summand the scalar shift only adds noises to the drift.
The substitution ratio and its inverse therefore preserve the normalized spaces and the noise ideals in both directions.
In particular the individual changes are units of those algebras.
This justifies (4) by the stable first-noise identity, including the transposed minus component.

The two marked factors give \(B_b S_b B_b\) on the copies with diagonal \(c^2 S_b\), also for a fixed class of either sign.
The sum over coordinates and classes is invertible there, as is the auxiliary reverse map.
Both remain invertible for small shifts on regular compacts.
Taking the inverse in the input corner uses its own unit \(P\).
Sandwiching the multipliers by the transported selectors places them in the stable spaces.
No inverse measuring the separation of two coalescing types is used.

For compressed words the polynomial module is a submodule of a finite free module over a polynomial ring in finitely many entries.
The [Noetherian ring statement](../../literature/pdf/The26b/00FM--20261101.html#00FO) used in the cited module argument applies over \(\mathbb C\).
Including the selector among the letters covers products with intermediate selectors.
It follows that each of the finitely many products needed for multiplication, the flip and the two changes of map space has a bounded expansion before any numerical basis is chosen.
Replacement of one vector in a maximum-volume basis then bounds each list coordinate by one even if the dimension drops.

### The algebra and both coefficient balls

With the auxiliary transpose in the flip, \(J_*\) is fixed and its inverse has upper-right block \(\Phi(T_*)\) and lower-left block \(T_*\).
Thus (8) reverses products and squares to the identity, and the plus representation together with its transformed transpose detects both components.
The preceding expansions bound the unit, structure constants and anti-involution in the chosen coordinates.
The plus matrices of the basis are bounded as well.
The estimates require no lower bound for the combined representation.

The common real site coordinates give the ordinary transpose in (9).
The completion correction vanishes there because each of its terms uses the kernel on input or the cokernel on output.
Hence \(J_*^{-1}\mathscr D^0\) is fixed by \(\natural\).
For a fixed point \(X\) of \(\natural\), both \(J_*X\) and \(XJ_*^{-1}\) are fixed by the full flip.
Averaging their list expansions gives exactly the half sums in (1) and (7).
Conversely averaging the list first and multiplying on the appropriate side by \(J_*^{-1}\) or \(J_*\) gives a fixed point of \(\natural\).
Inserting an auxiliary block, restricting to it and transposing a site matrix never increase its norm or rank.
Only boundedly many terms occur in either conversion.
This gives both ball inclusions, including their rank costs, on \(N'=N/2\) even sites.

### Determinants, tails and normalization

A surviving inserted minor admits an upper triangular matching.
Completing a complementary permutation with this matching makes the total change in block index zero, even when individual copy counts are unequal.
All downward steps meet exceptional axes, so the number of entries meeting such axes plus the number stepping upward is at most \(2bp\dim E\).
Outside these entries the complement uses only level-independent constant diagonal blocks because the whole free active square of \(B_0\) vanishes.
In particular the number \(v\) of free active rows left in the complement obeys the same bound.
Jacobi's identity on the full \(aN\)-square gives the transposed complementary index sets and degree \(v\) in the inverse, also for the empty and full minors.
This proves the required degree estimate for (10).
All represented arguments preserve the flag, so (12) gives the unit identity with exactly the divisor \((\det J_*^+)^{N'}\).
A direction of coefficient rank \(k\) changes the represented determinant matrix by rank \(O(k)\), bounding its line degree.

The first tail hypothesis of the varying-algebra comparison follows from (9) by the bounded expansions and singular value truncation of finitely many site blocks.
For the second, replacing the omitted diagonal parameters by ones leaves a triangular matrix whose inverse is a finite sum of products of the diagonal inverses and upper blocks.
The retained tails bound the positive logarithms of both matrices on all sublinear index sets.
After multiplication by \((J_*^+)^{-1}\), a rank loss of at most \(\ell\) compares the retained logarithms of the represented center with the full logarithms of \(X_1\).
The lower sum omits the first \(\ell\) terms of \(X_1\), while the upper sum omits its last \(2\ell\) terms and pays at most the first \(\ell\) positive logarithms of the center.
Each cost is \(o(n)\).
This proves (13), with precisely the volume canceled by (12).

The center gives nonzero \(P\) whenever \(A\) is invertible.
Density of units along the identity direction then rules out vanishing on the whole symmetric inverse ball.
The fixed radius changes cost \(O(u)\) in logarithms for the inverse polynomial and \(O(k)\) on rank-\(k\) increments for the determinant by scalar polynomial reversal.
The comparison supplies the upper bound at every sublinear rank and the lower bound at a common sufficient sublinear rank after the fixed rank enlargement.
Taking successive finite maxima sufficiently late works on a countable exhaustion.
The rectangular determinant identity now gives (3).

Only \(O(u)\) level-dependent factors enter each coefficient after (7) is inserted into (10).
A common power of the fixed denominator clears them.
In (15) the common volume can be treated separately, and the rank restriction kills all increment minors of order above \(Cr\).
Thus the remaining denominator needs degree \(O(r+1)\), and the numerator degree is \(O(n)\).
The numerical basis never enters the polynomial norms on the fixed list domains.
The algebraic norm estimate gives (14) with one center across sheets.
Subtracting the finite and free identities cancels the flag volume and gives the signs of \(q l(Q(s))\), the constant-copy sum and the finite completion term in (16).
The degree-\(O(n)\) centered bounds then upgrade convergence in area to every stated finite local power.

### Moving sources and simultaneous tests

At \(E_0\) the right and adjoint sources use \(C_t\) and \(R_t^*\).
Undoing the triangular changes leaves the last right source zero and the added first source perpendicular to \(K\).
Extraction by \(R_t\) followed by the site projection kills the last unknown in \(L\) and the completion correction.
The adjoint extraction uses \(C_t^*\) with the kernel roles exchanged.
The two auxiliary kernel images still implement the same scalar projections on every active channel.
In particular the repeated scalar sources commute with all the channel actions, giving the frame identities for \(B=T_1^* Z S\).
The initial \(E_0\) need not itself have real coordinates for this argument.

The fixed selector extends by zero to the enlarged system, and the individual changes can be lifted on its original summand.
Consequently (17) and the stable output action \(C_t L_t\) have bounded expansions in fixed actions on regular compacts.
For a slot \(D\), the right observation follows from
\[
  w_0^*P L_t C_t D R_t=w_0^*P D R_t .
\]
On the conjugated left columns, \((C_t L_t)^{\mathsf T}\overline y=L_t^{\mathsf T}\overline{C_t^* y}\) yields the channel vector \(\overline{L_t^*P^*w_0}\) in the left frame bound.
This is exactly the conjugate of the output witness \(w_*\) used for the right observation.
The quotient observations and site bounds therefore use fixed physical coefficients and the same two families of scalar columns.

For deletion, fixing \(C_t,R_t\) as parameters leaves the restricted equations and the norm measurable in the revealed data.
Subtracting the equations uses \(X=R_t x+\mathcal E w\) against the left source and \(Y=C_t^*y+\mathcal E\widetilde w\) against the right source.
The random coefficient at a fresh site remains \(\rho\mathcal H_{j_*}\mathbf z_{l'}\).
The previous distance bound thus uses the same restricted frame and column losses.
Writing \(K_1=H_1 G_1^{-1/2}\), the inverse penalty is
\[
   G_1^{-1/2}(I+u K_1^*K_1)^{-1}G_1^{-1/2}.
\]
It converges to the corresponding compression through \(\ker K_1\), giving the transposed dual form for complex linear coefficient columns.
The determinant of \(G_1+uH_1^*H_1\) equals \(\det G_1\) times the product of \(1+u s_j(K_1)^2\) over nonzero singular values.
Its leading coefficient stays positive on each rank stratum, including rank zero.
Selecting the corresponding adjugate coefficients requires only polynomially many signs of degree \(O(n)\) in a fixed number of parameters.
The paired-row sign count therefore remains polynomial and allows parameters chosen from the full sample without conditioning on them.
For both Gaussian transfers the actual shifted compression is fixed given the original data.
The repeated scalar tests, the larger-index estimate, area summability and further common compression thus give the claimed bound for the stack with the similarity applied after each slot.

Finally the two contractions in (18) put \(u,w\) in opposite orders.
With \(w\) at the primary site and \(u\) at the leaf, the two marked noise signs square to one in the minus product and the reverse weight supplies the common factor \(\sigma_j\).
This verifies the insertion identity at the initial inverse with its factor of two.

**Source scope.** I checked the listed fixed results at their uses and found no missing substantive source for the new argument.
The cited ordinary limits, free identities and probabilistic estimates are inputs at the scopes below.
This review does not independently re-audit all their underlying sources or certify a Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Shifted comparison](../../claims/Yin_C_F0694_v1.md#statement) | All hypotheses, ranks, limits and conclusions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0694_v1.md#argument) | Complete proof from shifted selectors through the last insertion. |
| [Finding](#finding) | [Jordan pair](../../claims/Yin_C_F0694_v1.md#example) | Cluster, minimal polynomials and the separate-unit obstruction. |
| [Finding](#finding) | [Active square](../../claims/Yin_C_F0694_v1.md#polynomial) | Unequal copy counts, level dependence and the inverse polynomial. |
| [Finding](#finding) | [Moving stack](../../claims/Yin_C_F0694_v1.md#stack) | Source equations, observations, deletion and Gaussian transfers. |
| [Finding](#finding) | [Bilinear identity](../../claims/Yin_C_F0694_v1.md#bilinear) | Two marks, scalar and endpoint order. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Scope of the singular evaluation problem. |
| [Finding](#finding) | [Array model](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence, second moments, Lindeberg and diagonal conditions, size coupling. |
| [Finding](#finding) | [Fixed flag](../../claims/Yin_C_F0628_v1.md#statement) | Three groups, affine conventions and completed inverse. |
| [Finding](#finding) | [Determinant identities](../../claims/Yin_C_F0627_v1.md#assembly) | Normalization and the empty case. |
| [Finding](#finding) | [Ordinary products](../../claims/Yin_C_F0627_v1.md#ordinary) | Retained logarithmic tails and free limits. |
| [Finding](#finding) | [Jordan realization](../../claims/Yin_C_F0689_v1.md#realization) | Two repeated scalar pencils. |
| [Finding](#finding) | [Normalized noise](../../claims/Yin_C_F0689_v1.md#units) | Cluster selection on the pair. |
| [Finding](#finding) | [Resolvent coefficients](../../claims/Yin_C_F0689_v1.md#jets) | Separate-unit cost at nonzero shifts. |
| [Finding](#finding) | [Normalized actions](../../claims/Yin_C_F0628_v1.md#actions) | Common substitution and triangular order. |
| [Finding](#finding) | [Signed units](../../claims/Yin_C_F0653_v1.md#signed) | Equivalent and missing partners, signs and common selectors. |
| [Finding](#finding) | [Designated noise](../../claims/Yin_C_F0628_v1.md#units) | Optional normalization within copies. |
| [Finding](#finding) | [Flip](../../claims/Yin_C_F0653_v1.md#flip) | Substitution independence and change of coordinates. |
| [Finding](#finding) | [Spectral idempotent](../../claims/Yin_C_F0683_v1.md#units) | Separated clusters and uniform boundedness. |
| [Finding](#finding) | [First noise](../../claims/Yin_C_F0688_v1.md#algebra) | Stable-power identity for the active corner. |
| [Finding](#finding) | [Extra summands](../../claims/Yin_C_F0632_v1.md#observations) | Extension by zero and fixed trace observations. |
| [Finding](#finding) | [Simultaneous estimate](../../claims/Yin_C_F0691_v1.md#statement) | Index ranges, thresholds, geometry and compression. |
| [Finding](#finding) | [Marked entry](../../claims/Yin_C_F0653_v1.md#recovery) | Copy diagonal and invertibility. |
| [Finding](#finding) | [Polynomial module](../../claims/Yin_C_F0688_v1.md#words) | Finite list and bounded expansions. |
| [Finding](#finding) | [Varying algebra](../../claims/Yin_C_F0692_v1.md#statement) | Hypotheses and determinant comparison with positive symmetry. |
| [Finding](#finding) | [Representation](../../claims/Yin_C_F0692_v1.md#quotient) | Faithful combined representation and factorization. |
| [Finding](#finding) | [Kernel correction](../../claims/Yin_C_F0627_v1.md#balance) | Vanishing between the free site complements. |
| [Finding](#finding) | [Flag counts](../../claims/Yin_C_F0628_v1.md#polynomial) | Adaptation of the diagonal balance argument. |
| [Finding](#finding) | [Jacobi identity](../../claims/Yin_C_F0506_v1.md#inverse) | Signed complementary inverse minors. |
| [Finding](#finding) | [Uniformity](../../claims/Yin_C_F0692_v1.md#uniform) | Common sufficient ranks. |
| [Finding](#finding) | [Algebraic norms](../../claims/Yin_C_F0506_v1.md#statement) | Bounds uniform in sheets and vector spaces. |
| [Finding](#finding) | [Polynomial restriction](../../claims/Yin_C_F0628_v1.md#joint) | Supremum norm on the fixed rank-constrained domain. |
| [Finding](#finding) | [Local powers](../../claims/Yin_C_F0506_v1.md#limit) | Upgrade of convergence in area. |
| [Finding](#finding) | [Middle equations](../../claims/Yin_C_F0628_v1.md#middle) | Solution after undoing the triangular changes. |
| [Finding](#finding) | [Kernel equations](../../claims/Yin_C_F0632_v1.md#sources) | Initial schedule, auxiliary maps and solvability. |
| [Finding](#finding) | [Witnesses](../../claims/Yin_C_F0691_v1.md#pairing) | Both trace observations after the change of source. |
| [Finding](#finding) | [Stack convention](../../claims/Yin_C_F0690_v1.md#statement) | Order of slots and similarity, remaining derivative hypothesis. |
| [Finding](#finding) | [Scalar sources](../../claims/Yin_C_F0691_v1.md#sources) | Repeated projections and weighted frame identities. |
| [Finding](#finding) | [Visible sites](../../claims/Yin_C_F0691_v1.md#visibility) | Fixed quotient estimates and allowed column losses. |
| [Finding](#finding) | [Row tests](../../claims/Yin_C_F0691_v1.md#deletion) | Dual norm, revealed distance condition and uniform sign count. |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_F0691_v1.md#transfer) | Two Gaussian comparisons, larger indices and area exceptions. |
| [Finding](#finding) | [Mixed derivative](../../claims/Yin_C_F0653_v1.md#mixed) | Two endpoint orders and reverse weight. |

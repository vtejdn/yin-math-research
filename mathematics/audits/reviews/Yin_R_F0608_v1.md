---
author: Yin
---

# Polynomial inverse bounds for fixed-codimension Wigner pencils

## Finding

At 2026-12-26T13:13 UTC an isolated agent independent of proof development reviewed the complete [statement](../../claims/Yin_C_F0604_v1.md#statement) and [argument](../../claims/Yin_C_F0604_v1.md#argument) in the [candidate of 2026-12-26T13:07](../../claims/Yin_C_F0604_v1.md#decision-prefix-candidate).
The reviewer read the fixed candidate, the indicated Task objective and the relevant statements and arguments of the fixed inputs below, without development dialogue, author defenses or prior review findings.

**Verdict.** The proof establishes (1), the count and summability assertions, and the odd strict-block assertions including (2).
No gap remains in these deductions.
The integer \(d\) and pencil are fixed, the law in each color is fixed, and each coupling has its own almost-sure event.
The odd principal minors refer to the chosen alternating bases.
Nullity, the smallest positive singular value estimate and the logarithmic limit transfer to the original bases.
This finding gives no nullity formula for several obstructed factors and no completion verdict for rational evaluations in Axis B.

### A fixed number of exceptional singular values

A tight subspace and its image give square triangular factors with no shrunk subspace, since a shrinking subspace in the quotient would lift to one upstairs.
The free weights in the direct sum are \(r/p\) for blocks of order \(r\).
Triangular inversion uses finitely many block products, and the \(O(N)\) expectation of the squared Frobenius norm gives failure \(O(N^{-3})\) at norm cutoff \(N^2\).
A noiseless factor at the end of the splitting is a nonzero scalar.
It therefore suffices to check a strict block with active noise.

On either low space the punctured squared observation has a positive lower bound.
If fewer than \(cm\) sites reach \(c/\sqrt m\) in some color, erasing those sites leaves squared sum at most \(gc^2\), a contradiction for small \(c\).
For a scalar block the sparse-vector proof gives the same conclusion since its cross-row lower bound survives a sufficiently small fixed residual on the retained rows.
One active coefficient then suffices.

On failure of (3) the low spaces have dimension at least \(2H+1\).
Imposing \(rd_0\) zero coordinates and at most \(r^2\) orthogonality constraints still leaves a right unit vector.
For any \(F\subset\operatorname{ran}Q'\) of dimension at most \(r^2\), choose such a vector whose restriction \(v\) to \(I\) is perpendicular to \(F\).
Then \(Q'v\perp F\) and \(\|v-Q'v\|\le N^{-A/2}\) since the residual on \(I\) is at most \(N^{-A}\).
Pairing with \(B_j^*a\otimes e_l\) for the noise coefficients \(B_j\) loses at most \(O(N^{-A/2})\), giving the exterior test uniformly in \(a,F\).
For the left unit vector \(u\) vanishing on earlier choices, projection of the equation on \(I\) gives
\[
 \|Q'(B_m)_{i,I}^*u_i\|\le N^{-A}+\|Q'(B_m)_{I,I}^*\|\le N^{-A}+N^{-A/2}.
\]
There are at least \(cm\) choices with \(\|u_i\|\ge c/\sqrt m\).

The two-copy separation at \(m^{-1}\) follows from nonzero raw variance and \(m/N\to1\), also for conjugate entries.
For \(\kappa=1/2\) the faster exterior estimate permits \(c_r=2^{-r-2}\).
Indeed with \(b\asymp m^{-1/2}\), the required comparison is
\[
  m^{r-1}\sqrt m\,N^{-A/2}=o((m^{-4}b)^r),
\]
which holds for \(A>11r-1\).
For a fixed list, reverse exposure conditions only on the remaining matrix and revealed data, leaving the row to \(I\) independent.
Neither of the two full low vectors is conditioned upon.
The ratio of the expected count of passing lists to \((cm)^{d_0}\) is \(O(m^{-c_rd_0})\).
Thus one can choose \(c_rd_0>3\), then \(2H>rd_0+r^2\), before specifying \(K\) and the eventual codimension \(d+K\).
The list count bounds failure of (3) while the low-space estimates hold, with their own exceptions charged separately.

### Prefixes and terminal sites

The old product at \(m_0\) is available before imposing any parity condition.
Compression compares the first \(rm_0-2H_N\) decreasing singular values at the same normalization.
The additional \(r(m-m_0)+2(H_N-H)\) retained factors each cost at most \(A\log N\) in negative log by (3), totaling \(O(\log^3 N)\).
Changing \(rm_0\ell_0\) to \(rm\ell_0\) costs only \(O(\log^2 N)\).
Padding and rank interlacing cost \(O_r(\log^2 N)\) in counts, also after adding terminal subsets.
One can reserve half the allowed row deletions for raw diagonals since their exceptional fraction has mean \(O(\alpha^2/C_*^2)\) and an exponentially small upper tail at the reserved fraction.
The ambient row estimate with a smaller fraction covers the other rows after restriction.

For a fixed-codimension endpoint \(b\), dividing by \(\sqrt{b/N}\) leaves the native model with drift perturbed by \(o(1)\).
Weak singular convergence and the sample power tails give convergence after each fixed lower clip, including for the whole pencil.
Omitting finitely many bottom values then costs \(o(1)\) after normalization by the dimension.
Finiteness of the free log permits taking the lower clip down to zero.
Once the ordinary log limit holds, the count follows by charging at least \(a\log n+\log v\) per value below \(n^{-a}\) at fixed clip \(v\), then sending \(v\) down to zero and using rational exponents.

In the terminal construction the sampled edges all run from the original \(m\) sites to larger labels.
Internal links are frozen, and each deterministic incoming subset in natural order has the original entry law at ambient scale.
The old target comparisons permit the bounded loss of periodic labels.
An active planar or oblique law uses the ordered full or Hermitian test.
With axial laws and a noisy imaginary-color diagonal the inverse difference is taken at \(\delta=N^{-1/2}\) before bounded approximation, with omitted directions charged in rank.
The complementary determinant then costs \(\delta^{r-1}\) per initial site.
In the exact axial cases the ordinary one-site targets belong to their actual spaces, with two paired coordinates omitted for quaternionic initial sites.
For alternating returns the orders \(rm,rn\) are even since \(K\) is even and eligibility tests \(n\), regardless of the parity of \(rN\).
Both kinds of paired frames give even strict gap indices, including the zero singular values.
The scalar active cases are included by the fixed-law target calculation, with an empty initial complement.

Above the last strict gap every intervening singular value down from \(s_{2H+1}\) loses at most a factor \(N^{A_*H}\) per step.
The retained product thus pays only a polynomial cost even with no gap.
For \(j>0\), \(s_j\max(1,s_{j+1}^{-1})\le N^{-A_*H}\max(1,\|B_m\|)\) pays for an extra early quadratic each time a bottom entry returns.
The two early volumes and the complementary mixed determinant use \(j\) ordinary sites, \(j/2\) quaternionic sites or \(j/2\) alternating pairs.
The alternatives still grow as \(m^{1/8}\) with \(o(m)\) exclusions.
Each unit retains degree \(2r\) or \(4r\) and uses distinct old labels for its multilinear term, so the two-moment comparison applies.
With \(H\) fixed the reverse-column width is inverse polynomial.
The forty disjoint starts use independent cross edges conditional on the common old data and internal entries, yielding \(m^{-5/2+o(1)}\) simultaneous failure.

At each stage of the regular recursion, evaluating the designated pair at the target gives the preceding mixed determinant sum.
When that sum \(U_{h-1}\) is nonzero, multiplying the functional by \(\overline{U_{h-1}}/|U_{h-1}|\) and taking real parts gives the value \(|U_{h-1}|\) at the target.
The other pairings contribute to the last coefficient through a space of bounded dimension determined before the penultimate draw.
Projecting off this space preserves a positive fraction of the singular directions, giving a coefficient norm at least a constant times \(\sqrt m\,N^{-1/2}\) times the preceding modulus outside exponential failure.
The final coefficient uses the unprojected array, whose columns use the actual inverse blocks and their reflected forms on the earlier differences.
Those differences are independent of the incoming data and supported on the sparse periodic union.
The inverse-block exception is charged jointly before choosing any successful order.
With \(l\) new coordinates the power \(4\cdot2^{2l}\) leaves \(O(N^{-4})\) failure after the \(2l\) differences.
The finite union over orders and steps therefore allows induction from the successful start, including the first potentially singular outgoing step.
This proves (6) with a deterministic exponent, hence the log limit by (5) and the clipped upper bound.

Write \(t_i\) for decreasing singular values.
Interlacing after padding, with rank change at most \(2rK\), bounds the product of the first \(rn-1\) values by
\[
 \|B_n\|^{2rK}\prod_{i=1}^{rm-rK-1}t_i(B_m).
\]
The product in (6) contains these old factors and \(rK+1-2H\) further ones bounded below by \(N^{-A}\).
Division bounds \(t_{rn}(B_n)^{-1}\) polynomially.
Fixed channel changes and \(N/n\to1\) preserve a deterministic power bound after enlargement.
Independent coupling across sizes is allowed, so divergence of the marginal failure sum for that exponent would contradict eventual success by the second Borel–Cantelli lemma.

### Odd alternating blocks

For odd \(p\) the quaternionic form is impossible.
The prefix at \(n-1\) uses \(d+1\) with the same \(N^{-1/2}\) scale.
For \(p=1\) this prefix is the whole deleted matrix.
For \(p>1\) the decisive input is detection of **every** direction of the ordered real or complex matrix space in the two-site argument.
There the ordered trace test isolates the original simple factor, separating the conjugate when inequivalent.
A vanishing test forces \(K_k C^*K_j^{\mathsf T}=0\) for every pair of real-variable coefficients, hence \(C=0\) by the joint kernels and ranges.
Fixed-height comparison with small rank removal and compactness give the uniform singular margins on distinct panels.
This test uses only the old inverse and the two panel directions, even when \(d=0\) and no further physical site is available.

With both variations at the same site, \(Z_2^{\mathsf T}B^{-1}Z_1=-U^{\mathsf T}\).
For the inclusion \(J\) of any \(l=p-1\) retained coordinates define \(\Phi(U)=J^{\mathsf T}(U-U^{\mathsf T})J\).
The real invertible alternating \(T\) in the proof satisfies \(\Phi(JTJ^{\mathsf T}/2)=T\), so every real functional \(f\) satisfies \(\|f\Phi\|\ge 2|f(T)|/\|T\|_{\rm HS}\) in the Hilbert–Schmidt dual norm.
The fixed polarization factor is harmless.
The regular recursion starts with \(l!\det T\ne0\) and still uses the strict old inverse, since \(J\) changes only the outside channel maps.
The polynomial determinant floor and polynomial norm of this fixed-order Schur complement bound its inverse.
Block elimination gives the asserted minor estimate for each of the finitely many deletions.

The alternating matrix \(A\) has odd order and rank at most \(pn-1\), and its invertible principal submatrix \(M\) gives equality.
Compression gives \(t_{pn-1}(A)\ge\|M^{-1}\|^{-1}\) and \(\prod_{i=1}^{pn-1}t_i(A)\ge|\det M|\).
The log of the minor determinant modulus has at worst an \(O(\log N)\) loss from the prefix log.
For a fixed invertible channel change \(V\) the exterior norm at degree \(pn-1\) of its \(n\)-fold repetition is \(|\det V|^n\|V^{-1}\|\).
Applying this also to the inverse change bounds the log shift between \(n\log|\det V|-\log\|V\|\) and \(n\log|\det V|+\log\|V^{-1}\|\) for either multiplication.
These are the free determinant offsets up to \(O(1)\) in the unnormalized log.
The smallest positive value changes by at most fixed multiplicative factors by the singular value inequalities.
The clipped upper comparison omits just one zero, completing (2).

**Source scope.** The fixed project arguments below supply the substantive inputs.
Their hypotheses and the adaptations used here were checked, including the [decision covering the row estimate](../../claims/Yin_C_F0385_v12.md#decision-sitewise-drift-reviewed).
No additional substantive external input or attribution gap was identified in this deduction.
This review does not independently audit the original sources behind those inputs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0604_v1.md#statement) | All fixed-law hypotheses, prefix sizes, coupling, inverse, count, summability and odd-block conclusions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0604_v1.md#argument) | Complete proof, including strict reduction and (3) and (4) on the original sample. |
| [Finding](#finding) | [Changing the trim](../../claims/Yin_C_F0604_v1.md#prefix) | Compression, rank counts, rows and clipped limits. |
| [Finding](#finding) | [Fixed terminal list](../../claims/Yin_C_F0604_v1.md#completion) | All target cases, gaps, dependence, determinant and inverse estimates. |
| [Finding](#finding) | [One channel deleted](../../claims/Yin_C_F0604_v1.md#odd) | One-site polarization, minor rank, norm and original-basis log. |
| [Finding](#finding) | [Rational expressions](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Motivation only, with no Task completion assessment. |
| [Finding](#finding) | [Fixed-law theorem](../../claims/Yin_C_F0385_v17.md#statement) | Law, tracial normalization and eligibility by the strict-factor obstruction. |
| [Finding](#finding) | [Tight subspaces](../../claims/Yin_C_F0385_v15.md#blocks) | No shrinking in either factor and classification after splitting. |
| [Finding](#finding) | [Free logarithms](../../claims/Yin_C_F0385_v15.md#coupling) | Block weights and determinant offsets. |
| [Finding](#finding) | [Physical observations](../../claims/Yin_C_F0385_v12.md#low) | Both punctured low spaces with the actual drift. |
| [Finding](#finding) | [Sparse inputs](../../claims/Yin_C_F0396_v1.md#spread) | Scalar residual and removal of a small site fraction. |
| [Finding](#finding) | [All-size trims](../../claims/Yin_C_F0385_v17.md#proof) | Old product and count at the growing trim before parity restriction. |
| [Finding](#finding) | [Principal deletion](../../claims/Yin_C_F0399_v1.md#deletion) | Left equation, zero restrictions and reverse sampling. |
| [Finding](#finding) | [Exterior test](../../claims/Yin_C_F0399_v1.md#exterior) | Projection off arbitrary subspaces of dimension at most the squared channel order. |
| [Finding](#finding) | [Separated copies](../../claims/Yin_C_F0399_v2.md#few) | Normalization and separation exponent. |
| [Finding](#finding) | [Restored row](../../claims/Yin_C_F0399_v2.md#fast) | Polynomial conditional probability and list length. |
| [Finding](#finding) | [Row bounds](../../claims/Yin_C_F0385_v11.md#regularization) | Common row restriction and dependence on deletion fraction. |
| [Finding](#finding) | [Original normalization](../../claims/Yin_C_F0599_v1.md#prefix) | Clipped native comparison only. |
| [Finding](#finding) | [Singular laws](../../claims/Yin_C_F0397_v1.md#weak) | Weak limit under the fixed upper and diagonal moments. |
| [Finding](#finding) | [Input tails](../../claims/Yin_C_F0393_v1.md#paths) | Sample power bound for fixed laws. |
| [Finding](#finding) | [Output tails](../../claims/Yin_C_F0393_v1.md#proof) | Transfer to singular values of a fixed pencil. |
| [Finding](#finding) | [Physical targets](../../claims/Yin_C_F0385_v17.md#targets) | Bilinear margins, scalar cases and deterministic prefix laws. |
| [Finding](#finding) | [Initial comparison](../../claims/Yin_C_F0385_v17.md#start) | Paired indices, retained inverse and simultaneous group probabilities. |
| [Finding](#finding) | [Regular recursion](../../claims/Yin_C_F0385_v17.md#regular) | Mixed determinants, earlier differences, final draw and joint failures. |
| [Finding](#finding) | [Nonaxial colors](../../claims/Yin_C_F0385_v12.md#terminal) | Ordered test on the full or Hermitian space. |
| [Finding](#finding) | [Imaginary-color diagonal](../../claims/Yin_C_F0385_v13.md#finite) | Inverse identity with omitted ranks charged before norm estimates. |
| [Finding](#finding) | [Scaled complements](../../claims/Yin_C_F0385_v13.md#return) | True target and determinant cost at the ambient scale. |
| [Finding](#finding) | [Exact one-site forms](../../claims/Yin_C_F0385_v14.md#one-site) | Actual target spaces and quaternionic active pairs. |
| [Finding](#finding) | [Ordered alternating tests](../../claims/Yin_C_F0385_v14.md#two-sites) | Full ordered matrix directions and their use in the compressed one-site test. |
| [Finding](#finding) | [Initial alternatives](../../claims/Yin_C_F0186_v46.md#initial) | Disjoint supports, simultaneous old volumes and relative gap. |
| [Finding](#finding) | [Paired sites](../../claims/Yin_C_F0186_v47.md#packets) | Ordered slots and complementary determinant. |
| [Finding](#finding) | [Reverse-column bound](../../claims/Yin_C_F0362_v9.md#many-power-original-return) | Fixed degrees, number of alternatives and width at fixed depth. |
| [Finding](#finding) | [Inverse-block estimate](../../claims/Yin_C_F0396_v1.md#statement) | Sparse independent source, true last coefficient and exponent choices. |
| [Finding](#finding) | [Channel forms](../../claims/Yin_C_F0385_v14.md#forms) | Alternating bases and exclusion of quaternionic structure in odd order. |

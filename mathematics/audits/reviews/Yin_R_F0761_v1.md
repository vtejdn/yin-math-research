---
author: Yin
---

# Simultaneous singular value tests with deterministic diagonal multipliers

## Finding

At 2026-12-27T13:18 UTC an isolated Codex reviewer for Yin checked the full [candidate](../../claims/Yin_C_F0757_v1.md#decision-site-multipliers-candidate) of 2026-12-27T13:13 UTC.
The reviewer had no part in development and received the fixed claim, its specified mathematical inputs and the review instructions, with no development discussion, author defenses or prior review findings.
The review covers the whole argument for (3), taking the established inputs below at their indicated scopes and checking their applicability and the changes to their proofs.

**Verdict.** The proof establishes (3) for each prescribed deterministic sequence of multiplier lists under the stated zero-diagonal hypotheses.
The same exceptional sets work across the allowed sample-dependent changes, slots, further common compressions and indices on the indicated sheets.
The choice of the ordinary omission can depend on the deterministic lists.
I found no mathematical gap or outstanding source issue in this extension.
The scope excludes a resolution of the broader convergence question in Axis B and any estimate on the discarded levels.
It does not independently reprove the full antecedent chain or cover a list of multipliers chosen from the random sample.

### Uniform control of the profiles

For each truncation the determinant with a basis vector replaced by an admissible element is bounded in absolute value by the supremal volume.
Division by the chosen volume gives the coefficient bound two in the actual span, including when its dimension is smaller than the list length.
Along a subsequence the removed set is fixed because there are only finitely many subsets at a given size.
Every fixed admissible vector eventually belongs to the truncations.
Scaling gives the assertion for positive thresholds and taking them down to zero handles exact support on at most \(r\) sites.
For every unit functional the scalar profile exceeds \(q_0\) on fewer than \(r\) sites, so the same removal works in (4) for all columns and all functionals.
In particular \(q_0=0\) forces the left side of (5) to vanish.
For the upper estimate at positive \(q_0\), use the basis of **rows** on the retained set.
Writing each row in this basis gives at most \(k\) diagonal contractions multiplying the vectors \(G_0|_B a(i_t)\), with \(\|a(i_t)\|\le 2k q_0\).
This explains why the upper estimate has no condition number.

### Ordinary omissions and the two widths

For the small exterior range one can use a fixed initial fraction of size \(\lfloor\sigma n/2\rfloor\) inside the retained reserve after a deterministic permutation.
Its estimate implies the estimate on all retained reserve rows by increasing the output norm.
The initial omission of \(\lfloor m_n/8\rfloor\) sites fits, and the selection of \(T\) uses only edges meeting the reserve.
In the full range the scalar test on the complement of a support of size at most \(6l\) leaves a fixed positive fraction of rows above a constant times \(\sqrt{l/n}\) even after the exterior input loss.
Deleting at most \(k\lceil\eta n\rceil\) of those rows still leaves a fixed fraction for sufficiently small fixed \(\eta\).
The Gaussian combination in the matrix test uses this same retained output.
Thus the second exterior constant remains independent of the reserve fraction, uniformly over \(|T|\le 2m_n\).

Condition on the arrays for (5).
Restriction of the left singular spaces followed by orthogonal projection kills every contribution with singular value above three.
The extra column constraints kill the inputs on \(F\).
On \(I\) the Gaussian rows are unmasked.
For \(q_0=1\) and \(|F|\le\eta b/2\) at least \(\eta b/2\) large rows remain here, including any in \(D_B\).
The shift \(w=-(1-\Pi_F)Y|_I\) for one column explains the use of the whole \(I\) on the right of (5).
A small projected norm forces the relaxed component tests on \(h=\lfloor\eta b/4\rfloor\) large rows by the sum of squares.

On a fresh copy with the dense witness fixed, the variance is at least \(1/(4n)\), so a square of side \(4c_1/\sqrt n\) has probability at most \(64c_1^2/\pi\), uniformly in the shift.
After the original row choices the expected number of additional successes is at most \(h/2\).
With at most \(2h\) total successes, the product of the row success fractions is at most \((2/M)^h\) by arithmetic and geometric means.
For \(p=4ks+2\dim\ker\Pi_F\) real variables the logarithm of the number of patterns is at most \(O(p\log(eMb/p))\).
A slight common contraction disposes of output threshold equalities when counting patterns.
Only the fixed witness probability uses the lower bound on the inputs.
Choose \(M\) first, then make \(p/b\) small using the high singular count, the support fractions and the widths.
This pays for the row choices and the full-range union over \(J'\).
For the reserve the additional logarithmic cost \(O(\theta_0\log(e/\theta_0)n)\) is small relative to \(b\) at each fixed stage.
There is just one \(T\) given the arrays.
The ordinary Gaussian upper norm bound costs one test per rectangle.
Projection and subtraction on the retained rows now give the required exterior inequality, also for the conjugated equations.
The comparison constants in (5) are uniform in \(\sigma\).

### Source and adjoint

Put \(H_0'=\mathcal K+\mathcal L\) for the scalar site space.
For \(f\perp E_*\) and \(u\in H_0'\), both \(\langle D_t f,u\rangle\) and \(\langle D_t^* f,u\rangle\) vanish because \(D_t^*u,D_tu\in E_*\).
Fixed channel maps preserve these orthogonality conditions componentwise.
In the original three groups the last source is zero, the first is perpendicular to \(K\), and the last unknown belongs to \(L_Q\).
Consequently the middle constraint is \(P_0c\perp K\) in the notation of the middle calculation.
The extracted last unknown and the range of the correction \(P_0^*F_0^*J_0^*\) land in \(E_*^m\) after the channel maps and \(\mathcal R\).
For the adjoint, insertion by \(\mathcal R^*\) gives zero first source and last source perpendicular to \(L_Q\).
The first unknown belongs to \(K\), the middle constraint is \(J_0^*c\perp L_Q\), and the adjoint correction lands in the denominator copy of \(L_Q\).
Extraction by \(\mathcal C^*\) after the fixed changes sends both unwanted contributions into \(E_*^m\).
This proves the two compressed identities without moving a projection across a multiplier.

Each independent denominator copy gives its chosen channel image multiplied by \(D_t\) in the auxiliary extraction.
The direct sum with the adjoint gives the same image \(\mathcal M_*^m\) for either kernel.
Taking the actual adjoint in the inhomogeneous equations therefore enforces exactly the two source constraints after masking.
For example \(T_0^*\mathcal M_*=\ker\Pi_T\) on scalar source coordinates, so the homogeneous solution can cancel precisely the unwanted part of the unprojected observation.
The same argument works for \(S_0\).

### Pairing, deletion and transfer

The bimodule action and stable output ideal allow the two products with the reference site \(o\) independently of the diagonal layer values.
The first uses \(L_o C_o=I_m\) after expansion in the fixed basis.
The second acts by \(L_o^{\mathsf T} C_i^{\mathsf T}\) on the conjugated left solution.
Both use the same \(L_o^*P^*w_0\), with bounded observation maps at each site.
No other site needs to have the same changes as \(o\).

Conjugation closure includes the adjoint sources among the allowed translations.
For each candidate erasure the scalar translation dimension is at most \(2ks+g|T|\), and the data depend only on the independent draws and edges incident to that erasure.
The simultaneous rectangular test therefore applies to the actual \(T\) chosen from the reserve edges before the Gaussian draws, even though some of those edges need not meet \(T\).
The deleted row experiment instead reveals reserve edges, \(T\), its incident edges and source draws, leaving the tested edges independent.
It uses unrestricted source parameters on the restricted system.
Neither the kernel projections nor a full-sample visibility event is conditioned on there.
The adjoint source term supplies the dual extraction after restriction, and (1) leaves a fixed number of real parameters for the polynomial signs.

For transfer, condition separately on the arrays and Gaussian domain projections.
On \(T^c\) the determining Gaussian rows occupy the projection of \(\mathcal M_*\) onto those sites, of dimension at most \(2kq\dim K=o(s)\).
The complementary rows remain independent on both sides with variance \(1/n\).
The middle restrictions in (1) suffice to parametrize both outside factors of the fixed inverse by bounded-degree polynomials.
The repeated scalar tests give a factor \(c s/n\) uniformly before the infimum over similarities.
The smaller width reaches a fixed fraction of \(m_n\) and extends by monotonicity to \(R_*m_n\) with the fixed logarithm constant enlarged.
For \(R_*>8D_{\rm q}/\gamma\) the larger width starts its recurrence at or beyond \(m_n\), hence needs only the full exterior range.
Taking \(\kappa_0\) sufficiently small after \(\xi_*\) ensures the translation and rank bounds while reaching a fixed fraction of \(n\).
The slow stages preserve \(C_n=O(\log n)\), \(C_nm_n=o(n)\) and \(s/\log n\to\infty\) for both tests.
The summable pointwise bounds give the stated area exception on each regular compact by integration and Markov's inequality.
Finally the common isometry for a further compression intertwines every similarity and slot, so the bound survives the infimum and zero padding.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0757_v1.md#statement) | All hypotheses and the simultaneous estimate (3). |
| [Finding](#finding) | [Profiles](../../claims/Yin_C_F0757_v1.md#profiles) | Common removal at arbitrary rank and threshold. |
| [Finding](#finding) | [Gaussian widths](../../claims/Yin_C_F0757_v1.md#gaussian) | Both exterior ranges, (4) and (5), conditional counts and constants. |
| [Finding](#finding) | [Sources](../../claims/Yin_C_F0757_v1.md#sources) | Both projected equations and solvability without invariant exclusions. |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_F0757_v1.md#transfer) | Stable actions, observations, deletion, Gaussian transfer, indices, area and compression. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular rational evaluations as the application only. |
| [Finding](#finding) | [Stack estimate](../../claims/Yin_C_F0705_v1.md#statement) | Inherited physical assumptions, allowed slots, statistic and regularity. |
| [Finding](#finding) | [Ordinary sites](../../claims/Yin_C_F0502_v1.md#ordinary) | Reserve selection, (4) and slow stages. |
| [Finding](#finding) | [Full range](../../claims/Yin_C_F0416_v1.md#choice) | Scalar row counts and matrix test after deterministic deletions. |
| [Finding](#finding) | [Exterior tests](../../claims/Yin_C_F0705_v1.md#exterior) | Both support ranges, widths and required conclusion (9). |
| [Finding](#finding) | [High singular count](../../claims/Yin_C_F0399_v1.md#proof) | Left spaces above three at fixed fractions. |
| [Finding](#finding) | [Gaussian estimate](../../claims/Yin_C_F0623_v1.md#certificates) | Net upper bound and Gaussian projections. |
| [Finding](#finding) | [Copies](../../claims/Yin_C_F0700_v1.md#cap) | Conditional witnesses, permutation and dimension order. |
| [Finding](#finding) | [Linear patterns](../../claims/Yin_C_F0401_v1.md#linear) | Count of output tests with ties. |
| [Finding](#finding) | [Projected equations](../../claims/Yin_C_F0705_v1.md#sources) | Auxiliary copies and constrained observations (3)–(4). |
| [Finding](#finding) | [Middle solution](../../claims/Yin_C_F0628_v1.md#middle) | Zero perturbation, kernel correction and adjoint. |
| [Finding](#finding) | [Pairing](../../claims/Yin_C_F0705_v1.md#pairing) | Common witnesses and pointwise actions in (5)–(7). |
| [Finding](#finding) | [Visibility](../../claims/Yin_C_F0705_v1.md#visibility) | Translation space, recurrence and simultaneous rectangular test. |
| [Finding](#finding) | [Deletion](../../claims/Yin_C_F0705_v1.md#deletion) | Revealed data, dual row identity and bounded parameter count. |
| [Finding](#finding) | [Return to the inverse](../../claims/Yin_C_F0705_v1.md#transfer) | Conditional stretch, range transitions, area and further common compression. |

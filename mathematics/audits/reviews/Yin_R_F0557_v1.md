---
author: Yin
---

# Independent review of phase recovery for a diagonal chosen from the full sample

## Finding

At 2026-12-26T05:23 UTC an isolated agent outside proof development reviewed the whole [F0554 v1 statement](../../claims/Yin_C_F0554_v1.md#statement) and argument in the candidate dated 2026-12-26T05:19.
The initial inputs were the fixed candidate, its listed mathematical inputs and Task scopes, the cited Coste passage and the governing rules.
The reviewer received no development discussion, author defense or prior review finding.

**Verdict.** The proof establishes (3) from (2) with the stated simultaneous quantifiers, including \(t=0\).
No gap remains in this implication.
This review takes the fixed diagonal uniqueness theorem as an input, checks its use and the changed rectangular estimates, and does not recertify its whole dependency chain.
The conclusion is a conditional comparison under (1).
The planar convergence problem in F0012 remains outside this finding.

### The two sets of rows

The normalization gives \(\mathbb E|\Delta|^2=2/n\) for the independent difference.
The lower cutoff loses at most \(n^{-2}\) in mass.
Above \(2\eta_n\) at least one original entry exceeds \(\eta_n\) in modulus, and the squared difference is bounded by four times the larger squared modulus.
Thus the upper cutoff loses \(o(1/n)\) uniformly on the good pairs furnished by (L-off).
The weighted squared distance of \(-\bar\omega^2\) from one has numerator bounded by \(\mathbb E|\Delta+\bar\Delta|^2\).
By (1) this is \(o(1/n)\) outside \(o(n^2)\) pairs, so the claimed median concentration holds in both orientations.

For the lower singular counts let \(\theta n\) be the allowed loss and \(k\) the row count.
If the bad space has dimension above \(\theta n\), its projection has at least \(\theta n/2\) diagonal entries at least \(\theta/2\), using \(k\le n\).
The Gaussian test in F0553 therefore yields a fixed positive coordinate fraction for each of the losses \(\beta n\) and \(\rho n/10\).
For a column fraction \(f\) the copied-column estimate has a power of the copy count at most \(2k\) against \(\lfloor fn/2\rfloor\) in the denominator.
There is strict linear slack for \(S,S^c\), \(I,J_I\) and every tested subrectangle of \(I,H\).
The lower estimate allows arbitrary fixed translations, so conditioning on the second copy is legitimate even if that copy has large norm.
All fractions can be chosen before \(K,M_n\), since the width condition in F0553 depends only on the exception fraction.

Condition on \(C\) and work one cell at a time.
The training data use only unordered edges incident to \(S\) and the edges between \(I\) and \(J_I\).
In particular \(V_0P^0R\) uses only training edges since \(R\) is supported on \(J_I\).
Neither the success of (2) nor the norm restriction is imposed in taking conditional probabilities.

For \(q=\operatorname{rank}Q\) the identities \(AR=I-Q\) and \(RQ=0\) give the displayed block elimination exactly.
Removing \(QA\) costs at most \(q\), and the \(k-q\) unit singular values then give residual rank cost \(b+2q\) once the norm error is below one.
Restriction to \(S^c\) makes the actual diagonal feasible for the minimization at error \(t\).
The two fits through the same \(U_{S,S^c}\) thus cost at most \(|S|+6\beta n<3|S|/2\) together.
After right multiplication by \((P^0)^{-1}\), F0553 applies to the ratio diagonal on the conjugated rectangle translated by \((C^{\mathsf T})_{S,S^c}\), removing a common minus sign.
Its simultaneous bound gives (4), and any retained ratio has modulus between \(M_n^{-2}\) and \(M_n^2\).
The error is \(o(M_n^{-2})\), justifying division by \(z_I\).
The second elimination now costs at most \((\rho+3\beta)n<2\rho n\).

### Conditional tests and loss of rank

The maximizing cut is fixed under training.
Resampling \(I_2,H\) leaves the \(I_1,H\) entries of \(V\) fixed, including their transposed dependence on \(X\).
On the leading \(j\) left singular directions of the cut, requiring the adjoint image to be orthogonal to the bad left singular space of the difference rectangle costs at most \(\rho n/10\) dimensions.
The remaining dimension exceeds \(2r\), and the adjoint product stretches there by at least \(c_1u\).
Two failures of (6) would give error below \(c_1u/2\) at rank \(2r\).
Their joint probability dominates the square of the single failure probability by conditioning on the shared entries, so the single failure bound is still exponential.

For a nonempty maximizing pivot the cofactor bound gives least singular value at least \((|I|+1)u/k'>u\) when \(u>0\).
At \(u=0\), maximal nonzero order gives the same order bound \(k'<j\) and exactly vanishing off-diagonal Schur entries away from the pivot sites.
The pivot and its sites cost at most \(5k'\).
Once the off-diagonal norm error is below one, any larger number of diagonal entries above \(\|L\|+1\) contradicts singular value comparison with \(L\).
Thus clipping and (5) together give total cost at most \(10k'+2\rho n<110\rho n\).

On a validation edge the absolute difference is \(|\Delta|\,|(D_I)_i+\bar\omega^2p_l^0|\).
On a tested pair with \(v>0\), if more than three quarters of the weighted directions had discrepancy at most \(v/10\), the coordinate box and unit projection would give median discrepancy at most \((1+2\sqrt2)v/10<v\).
Hence on the tested pairs the unweighted success probability is bounded below by \(c'/(n\eta_n^2)\).
The endpoint union bound is exponentially small since \(\eta_n\to0\).
The matching may depend on the copies because it is fixed before sampling the bits.
Given both copies and the off-matching bits the two assignments are independent with the same conditional law, so the square bound applies again.
Except with exponential failure, more than \(220\rho n\) matching bits change, giving separate singular values above \(v/(10n)\) against combined error below \(v/(15n)\).
The cases \(u=0\) and \(v=0\) require no division by the tested scale.
No validation event depends on a chosen \(P,t\).

### Phases, scale and exceptional sets

Restoring (4) and the \(S\) columns adds at most \(2\rho n\) per cell.
The omitted, exceptional and quantile pairs together fit the \(6\epsilon n^2\) budget in (8).
For instance \(\sqrt\epsilon<\min(1/3000,\delta/20)\) suffices for the final density and rank margins.
The retained ordered edge density is at least \((1-4\sqrt\epsilon)(1-8\sqrt\epsilon)>0.995\).
On each triangle the three pair products give \(r_i^2=1+O_*(t)\) by multiplying two and dividing by the third.
The roots are separated, so factoring preserves linear error.
Adjacent signs agree, and a negative common sign would put the product of three edge phases near minus one despite each lying within \(1/100\) of one.

Two-step paths control all retained moduli.
Intersecting the phase relation with the minimizing quantile gives a row with at least \(0.98n\) agreeing ratios.
Every retained vertex has at least \(0.97n\) neighbors in this set, sufficient for both coordinate medians.
The chosen scalar has modulus in \([M_n^{-1},M_n]\).
The discarded rows and columns add at most \(8\sqrt\epsilon n\) to \(112m\rho n\).
The deterministic upper bounds for the norm factors have logarithm \(o(n)\) and the estimates give zero error at zero threshold.
Multiplication of the defect on both sides by \(D_n^{-1}\) gives the negative of the stated transpose sum.

I checked and accept Coste, October 2002, Theorem 2.6 on printed p. 28 (PDF p. 29), for real formulas with parameters.
The displayed deduction from projection and complementation applies here without a separate audit of the projection theorem.
Ordered singular values admit finite real formulas via singular value decompositions.
Compactness gives the lexicographic minimizer, and quantifying the competitors and projecting the graph over open boxes gives Borel measurability.
The full implication permits the same real quantifiers.
For each jointly measurable field of translations with pointwise independence and common bound, integration over the finite sheets gives a summable expected exceptional area on the norm event.
The common norm failure costs at most \((n-1)/n^4\) by Markov.
This proves the area assertion for arbitrary cross-size coupling, also on the indicated deterministic subsequences.
The probability estimate is for each independent translation, with simultaneity over \(P,t\) only.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0554_v1.md#statement) | Full implication, deterministic choices, exceptional probability, subsequences, area and transpose identity. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0554_v1.md#argument) | Direction law, cells, constants and both rectangular estimates. |
| [Finding](#finding) | [Independent specification](../../claims/Yin_C_F0554_v1.md#independent) | Training, measurability, both eliminations and uniqueness at all scales. |
| [Finding](#finding) | [Cuts](../../claims/Yin_C_F0554_v1.md#cuts) | Conditional resampling, pivot and clipping costs. |
| [Finding](#finding) | [Validation](../../claims/Yin_C_F0554_v1.md#validation) | Weighted comparison, matching switches, rank and pair losses. |
| [Finding](#finding) | [Gauge](../../claims/Yin_C_F0554_v1.md#gauge) | Sign, common phase, error and rank margins, coupling and area. |
| [Finding](#finding) | [Model](../../tasks/Yin_T_F0013_v2.md#input-model) | One zero-diagonal array with the specified normalization, independence and (L-off). |
| [Finding](#finding) | [Task](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Scope of the planar question and coupling, without a completion assessment. |
| [Finding](#finding) | [Direction law](../../claims/Yin_C_F0414_v1.md#directions) | Cutoffs, orientation and concentration of the conjugated direction medians. |
| [Finding](#finding) | [Gauge quantiles](../../claims/Yin_C_F0412_v2.md#gauge) | Deterministic two-stage construction at the stated densities. |
| [Finding](#finding) | [Uniqueness](../../claims/Yin_C_F0553_v1.md#statement) | Hypotheses, translated conjugate, ratio scale and exceptional fraction. |
| [Finding](#finding) | [Large restrictions](../../claims/Yin_C_F0553_v1.md#argument) | Lower count with changed dimensions, losses and translations. |
| [Finding](#finding) | [Pivot](../../claims/Yin_C_F0414_v2.md#pivot) | Disjoint minor argument for positive and zero scales. |
| [Finding](#finding) | [Matching](../../claims/Yin_C_F0414_v2.md#validation) | Relative test with the new weights, fixed rank fractions and exponential failure. |
| [Finding](#finding) | [Real formulas](../literature/Cos00/readme.md#ordered-real-field) | Coste, October 2002, Theorem 2.6 and its applicability to selection and quantified tests. |

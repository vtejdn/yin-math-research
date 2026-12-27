---
author: Yin
---

# Independent review of the single-rectangle comparison for singular evaluations

## Finding

At 2026-12-27T20:13 UTC an isolated Codex reviewer for Yin checked the complete [candidate of 2026-12-27T20:06](../../claims/Yin_C_F0817_v1.md#decision-single-rectangle-candidate).
The reviewer took no part in development and received the fixed candidate, its input locators and the scope of the initial check.
No proposer discussion, defense or earlier review was consulted.

**Verdict.** The proof establishes the stated sufficient conditions, including the integer-vector variant.
I found no remaining mathematical gap requiring repair at these inputs.
The result treats the Moore–Penrose evaluations on every size under the additional signed and column hypotheses.
The general feasibility boundary in [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators), eventual ordinary invertibility and convergence of uncentered potentials remain outside this finding.

**Sources.** I checked the fixed project inputs listed in the candidate decision at the uses below, including the changes of hypotheses in the borrowed arguments.
I found no additional unresolved source requirement for these steps.
The earlier project results are used at their stated scopes.
This review does not certify their entire transitive proofs or audit external literature anew.

### Actual solutions and two exterior tests

The common deterministic diagonal unitary conjugation preserves the [array assumptions](../../tasks/Yin_T_F0013_v2.md#input-model) and conjugates the finite pseudoinverse and output by the corresponding site unitaries.
All probability estimates use independence within a size.
The [truncated difference](../../claims/Yin_C_F0441_v1.md#sampling) has second moment at least \(1/n\) off \(o(n^2)\) pairs.
Since \(2e^{-v_n}<1/n\), the union bound on the two copies gives \(p_{ilj}\ge 1/(8nu_n^2)\) there.
Only \(o(n)\) columns can lose over a quarter of their pairs for any letter, so \(\lambda_n\) can grow slowly enough for (4) with \(t_n=\sqrt{\lambda_n}\).
This argument leaves (5) as a separate assumption.

For the [signed flag](../../claims/Yin_C_F0653_v1.md#signed), the nonzero marked coefficient on a selected strict block acts nontrivially on a pure linked map, including a self-pair or absent partner.
The [ideal calculation](../../claims/Yin_C_F0681_v1.md#targets) gives drift inclusion, a square restriction with invertible substitution and activity on every simple quotient.
The [translated selectors](../../claims/Yin_C_F0681_v1.md#levels) separate almost every tuple of levels, hence the lower bound \(hb\) for the image dimension.
The unmasked lists in the [full equations](../../claims/Yin_C_F0724_v1.md#system) come from \(U\) and \(\bar V\) in the two orders of the border.
Only the exceptional diagonals need a new arbitrary force for (7).
By (5) these sites have size \(o(n)\), and on the ordinary rows the omitted ranges, prescribed identity drives and least stretch survive.
Thus the [scalar test](../../claims/Yin_C_F0681_v1.md#population) applies to \(f\theta_*\mathbb H_*\) with an exceptional fraction smaller than \(c/4\).
A fixed right inverse of \(\theta_*\mathbb H_*|_{\mathscr T}\) on \(\mathscr C\) compares the restricted norm of this row to that of \(f|_{\mathscr C}\), giving (6) on \(J_*\) after the omissions.

For the first test, a coefficient above \(H_n\) pulls the relaxed square back into a disk of radius \(2\sqrt2/H_n\).
On \(D_j\) this gives at least \(cn-|F|\) expected failures.
For a large Gaussian coefficient the scale exceeds \(H_n/\sqrt n\) on each row.
In both cases [independent copied rows](../../claims/Yin_C_F0719_v1.md#rectangle) are available because the input and tested sites are disjoint.
One may select a rational witness after relaxation, count passes with closed thresholds and contract slightly to remove boundary equalities.
The \(o(n)\) Gaussian variables add \(o(n)\) to the logarithm of the pattern count.
The cost of the sets and patterns is absorbed by the exponential cost of assigning all failures to the second copy.

For the second test, the first pair separated by more than \(e^{-v_n}\) is selected by a swap-invariant rule.
Its weighted difference exceeds the diameter of the relaxed square.
The failure bound \((1-e^{-s_i})/2\) follows even with the remaining summands present.
Deleting the excluded rows costs at most \((2l+|P|+|J_{\rm bad}|)\lambda_n/n\) per selected site.
This gives the claimed sum and maximum of \(s_i\), hence a lower bound of order \(\min(\lambda_n l,n)\) on total failure probability.
Independence gives at least a fixed proportion of this many failures in the second copy with probability at least half for large \(n\).
The [two ranges of the count](../../claims/Yin_C_F0800_v1.md#quantile) absorb \(O(l\log(en/l)+\log n)\) by \(t_n=o(\lambda_n)\) or by small \(\zeta\).
Conditioning on the diagonal data at that size leaves the crossing pairs independent, and the bound is uniform under the stated diagonal count.
The simultaneous tests therefore allow coefficients chosen from the sample and need no summable rate for (5).

### Restoration and normalization

In the [trace reduction](../../claims/Yin_C_F0715_v1.md#cap), the copy multipliers carry the arbitrary row and leave the observation map fixed.
A nonzero vector in \(K_1\) killed by the observation would give a smaller equal pair by annihilating the vector and its drift image.
On \(\lfloor cn/3\rfloor\) good observed sites use the full [dual evaluation](../../claims/Yin_C_F0622_v1.md#reconstruct).
On the complement, restriction to the noise rows leaves each noise image unchanged and the output projection kills the lost drift.
Both fractions exceed the chosen lower threshold.
In the [vector estimate](../../claims/Yin_C_F0494_v1.md#statement) the residual vanishes modulo [omitted inputs](../../claims/Yin_C_F0495_v1.md#omissions) and the [Gaussian columns](../../claims/Yin_C_F0631_v1.md#gaussian).
Scaling the \(O_h(\sqrt n)\) observed norm gives a constant bound on the first quotient off an arbitrarily small fixed fraction.
Injectivity on \(K_1\) then bounds the full input on the good observed rows.
The first exterior test at scale \(C_h n^4\) bounds all Gaussian coefficients and the actual noise images on \(D_j\), including those inside \(F\).

Every subsequent noise output is the quotient of that original image.
In the final nonempty quotient joint injectivity detects at least \(l/2\) nonexceptional large sites among the top \(l\) when \(l\ge2a_n\).
Pigeonholing the output coordinate allows a separate letter at each site.
On the exterior of the top \(2l\), the remaining inputs cost at most \(r_{2l+1}\) each, the diagonal costs at most \(e^{v_n}\), and the already bounded Gaussian term fits the displayed bound preceding (10).
The second test thus bounds \(r_l\) by that bound times \(H_n/c_h\).
Doubling stops once \(2l>|F|\), within \(O(\log n)\) steps and the permitted range.
An empty quotient needs no large sites.

The [length estimate](../../claims/Yin_C_F0725_v1.md#length) uses physical blocks of order at most \(d\) even after all repetitions.
During [reverse substitution](../../claims/Yin_C_F0725_v1.md#restoration) a lift reproduces the exact noise images since the deleted kernel is annihilated.
Consequently the \(D_j\) contributions can be bounded before splitting the other inputs.
On bounded inputs the sum \(S_j+T_j+\widetilde D_j\) has norm at most \(n^3+e^{v_n}\) regardless of cancellation.
On arbitrary inputs \(T_j\) starts a new range vector, while \(S_j+\widetilde D_j\) extends a word or enlarges a support by one edge.
The part propagated from exceptional sites without any range term stays in the \(d\)-neighborhood in (5) with \(2a_n+O(1)\) initial sites besides the bad diagonals, allowed by partition.
The range words cost at most \(K\) common directions independent of \(h\).

After the small span losses (6) still forces \(\mathscr C\subset B_0\).
The remaining quantile is positive on the unit sphere of rows, so a determinant maximizer exists.
Replacing one row gives the lower quantile \(\|u\|_\infty\) for \(uA_0\) and (6) gives the upper restriction bound on each row.
The lower Gram bound persists after \(o(n)\) deletions and [orthogonal projection](../../claims/Yin_C_F0725_v1.md#columns) losing at most \(K\) dimensions.
The augmented log determinant can pay for only \(O_h(n^{1-\kappa'}(v_n+\log n)\log n)=o(n)\) high-leverage deletions.
Whitening the remaining Gram matrix gives unit total mass and maximum mass \(O(n^{-1+\kappa'})\) in each direction.
The same order bounds the variance under sampling without replacement.
A fixed net gives (11), including the restriction bound since the selected Gram matrix dominates a fixed multiple of \(nI\).

### Correction with prescribed zeros

The [localized inverse](../../claims/Yin_C_F0681_v1.md#local) applies to the single-level restricted tuple and the positive fraction \(I_*\).
Separate diagonal clipping preserves the independent model.
Changing to the common exceptional set and repairing the two singular spectra each cost \(o(n)\) rank by (5) and free injectivity with weak singular convergence.
The difference of repaired inverses has the same rank bound by the inverse identity.
Taking the increasing measurable sets of levels with admissible fractions \(1/j\) gives one fraction on the required large-area subset before fixing \(h\).
Direct sum adds only finitely many \(o(n)\) defects.

A bad assignment retains at least \(\epsilon_0/2\) relative failure area there.
The [incidence count](../../claims/Yin_C_F0725_v1.md#incidences) gives the stated probability \(\theta\) and at least \(\theta n/2\) sites with \(\theta h/2\) failures each, with different level sets allowed.
The sampling pool size and Markov bound permit simultaneous Gram retention and avoidance of centers and leaves for at least \(\theta n/4\) sites.
The induced degree bound gives the disjoint selection \(S\).
With the indicated order of \(\tau,h,\lambda_0\), the whole set \(H\) fits (12).

Separation of the constrained ball and normalization on a basis element give [the dual residual](../../claims/Yin_C_F0715_v1.md#levels) with \(d_*-1\) free row coordinates.
In (15) the map from the \(r_i\) into the prescribed data on \(H\) already includes zeros on \(J_1\), every leaf and all untested slots.
Requiring these data to be orthogonal to the discarded left singular vectors costs at most \(o(n)\) equations, even after restriction to this prescribed subspace.
The retained inverse and \(G_P\) each cost at most \(n\), and annihilating the repair on the resulting lift costs another \(o(n)\) linear conditions.
For an isometry \(V\) onto the remaining parameter space and a maximum row minor \(B\), the entries of \(VB^{-1}\) have modulus at most one by row replacement.
Hence \(\|B^{-1}\|=\|VB^{-1}\|=O_h(n)\).
Dropping sites touched by missing coordinates loses only \(o(n)\) sites and leaves \(c_*|\mathcal F|\ge\mu n\).
The assignment \(-\Psi_i\) gives the required exponential accuracy after these polynomial costs.
The same lift with free rows varies all retained residuals independently since \(\rho_i v_i'=1\) and the leaf changes vanish exactly.

### Conditional experiment and rank count

With sets fixed, only \(I_*\times J_1\) in the chosen letter and its reflections are fresh.
Every assigned edge is old.
The [conditional row estimate](../../claims/Yin_C_F0724_v1.md#table) uses the nominal real covariance of the single normalized list.
The discarded trace is at most \(2r n^{-4a}\), so \(LL^*\ge(1-2r n^{-4a})I_r\) over the complex numbers.
The coefficient cap times the fluctuation cap is \(O(n^{-3a})\).
Each weighted conditional variance summand is \(O(n^{-6a})\), and its expectation uses the unconditional bounds in (1).
Thus a fixed fractional loss of rows has record failure probability at most \(2^n\exp(-c'n^{1+6a})\) for a fixed list.
On passing rows the independent-copy cosine bound up to frequencies of order \(n^{3a}\) and Gaussian integration give cube probability \(O((L_n')^{-R})\).
The exponential moment bound at logarithmic frequency and binomial occupancy bound give per-row failure at most \(\exp(-c''\log^2 n)\), including the polynomially many copies.
Both fractional-loss bounds absorb the \(\exp(O_h(n\log n))\) net.
Mesh \(n^{-4}\) perturbs sums by \(O(n^{1-\delta/2-4})\), within the grid and error allowances.
This permits adaptive lists without conditioning the draws on a witness.

In (16) the change from the full pencil to the old pencil applied to \(E\) vanishes on \(I\) because \(E\) vanishes on \(J_1\).
The residual therefore changes by \(-u_i\) on sampled rows and by zero on the other old rows.
The error after \(A/\eta_n\) is at most \(\exp(5\log^3 n+v_n-\gamma n/300)\), which fits (17).
The right inverse of \(L\) handles the discarded coordinates and \(P_1\) handles the kernel.
Deleting rows outside \(I'\) and columns in \(J_1\) from the true square loses at most \(D'(n-|I'|+|J_1|)\) rank.
The retained matrix is old.
Since \(\operatorname{ran}[P_0\ P_1]=B_0\) contains \(\mathscr C\), all the lifted variations can be canceled in (16) by the auxiliary variables.
This proves the extra \(b|\mathcal F|\) differential rank even for unbounded multipliers.

The common matrices and common equations have bounded size, and the arbitrary Gaussian and exceptional forces cost \(o(n)\) parameters.
The normalized dual variables cost \(b-c_*\) per pair.
In the [polynomial evaluation argument](../../claims/Yin_C_F0715_v1.md#rank) each witness uses its own list for all the real centers.
The near-diagonal error times \(L_n'\) tends to zero.
Cube occupancies bound the normalized squared row sums by \(\exp(O_h(n\log\log n))\).
Trace versus Frobenius norm then gives independent evaluations up to this factor.
Multiplying by powers of the common equations preserves independence by the least total order and the independent differentials.
Counting monomials gives the exponent \(m'-q'\).
Subtracting \(R|I_0|\) for the restricted words leaves at most
\[
 -c_*|\mathcal F|+k|I_0|+D'|I_*\setminus I_0|
 +(2D'+R)|J_1|+o(n).
\]
In particular no fraction of rows outside \(I_*\) must be charged.
With (13) and small \(\delta_1,\lambda_0\) this gives the claimed summable bound after counting the leaf sets once and the finite menus at each level.
Each word alone realizes the conditional law before imposing any witness conditions.

### Area and spectral transfer

The [product-area test](../../claims/Yin_C_F0681_v1.md#area) quantifies over separate finite-dimensional solutions at the sampled levels with a common primary list.
Fubini and dominated convergence make its relative area tend to zero almost surely, contradicting the lower bound \(\theta\) for every disk failure.
This gives the [simultaneous prescription](../../claims/Yin_C_F0681_v1.md#width) on the original disk with a separate exceptional area per change.

In the [ordered comparison](../../claims/Yin_C_F0681_v1.md#ordered) the [two cuts](../../claims/Yin_C_F0681_v1.md#cuts) use the original Lindeberg candidates on all eligible edges.
Their exposure never requires the interpolation records.
The [primary cube](../../claims/Yin_C_F0681_v1.md#disk) and [packet selection](../../claims/Yin_C_F0681_v1.md#packets) fix the widths before \(h\).
At equal nullity residue the bounded star rank changes force equal border widths.
The [full equations at the alternatives](../../claims/Yin_C_F0724_v1.md#comparison) thus use the same lists and both orientations, with the original diagonals.
The [positive label](../../claims/Yin_C_F0715_v1.md#conclusion) applies to the actual change and all allowed deletions.
Both leaf sums vanish for one direction, so the two [resolvent identities](../../claims/Yin_C_F0681_v1.md#prediction) leave the base observation with \(\bar d_{il}=\sigma_*d_{il}\).
Subtracting the alternatives isolates the distinguished weight, of modulus at least \(1/(3n)\).
The cleared holomorphic expressions permit the common disk estimate despite separate exceptional areas.

With \(A_n=\lfloor\sqrt n\rfloor\), the [integrated failures](../../claims/Yin_C_F0681_v1.md#limit) cost a summable \(O(k_n A_n^{-12})\).
The [probe transfer](../../claims/Yin_C_F0681_v1.md#filters) loses \(O(k_n n A_n^{-1/6})=o(n)\) individual dimensions, with \(k_n/\ell_n\) and \(\gamma\ell_n/\log A_n\) both diverging.
Partner exchange handles endpoint reversal.
The [paired determinant argument](../../claims/Yin_C_F0681_v1.md#determinants) applies after common compression, with no need for a matching of the initial full solutions.
For an empty type list the comparison maximum is one.
Countable tolerances and exhaustion give the all-size conclusion on the extension and hence on the original coupling.
The [centered kernel](../../claims/Yin_C_F0510_v1.md#centering) is bounded and continuous into every finite disk norm.
Unit-disk subtraction removes the scalar, so bounded convergence gives each positive finite moment and the weak mean assertion.

### Integer-vector extension

Selecting \(\lceil n^{1-\alpha}\rceil\) offending pairs in (20) gives capped row sums at most two and total at least \(cn/2\) after deleting \(F\).
The swap estimate therefore gives a linear expected failure count.
Taking the union over finitely many reduced coordinates and normalization rows costs \(O_h(n^{1-\alpha})\) exceptional pairs.
Each such column or \(T_j'\) range term first enters during a restoration and can undergo at most \(d-1\) subsequent multiplications.
Another \(T_j'\) starts a new range term.
The restrictions in (21) are needed only on \(J_*\).

In the [augmented Gram calculation](../../claims/Yin_C_F0719_v1.md#gram) the shear leaves the added identity unchanged and removes the unrestricted coefficient matrix.
Leverage in the augmented space dominates the tested leverage by restriction to the last coordinates.
At each range drop the determinant before deletion equals that after deletion times the squared distance to the smaller range.
Rebuilding a basis in reverse gives squared volume at least one by an integer minor, so no individual distance lower bound is needed.
The total deletion count is
\[
 O_h\!\left(n^{\kappa_0}
 +n^{1-\kappa'}\big(n^{\kappa_0}\log n+(v_n+\log n)\log n\big)\right)=o(n).
\]
The word count therefore retains the same \(K\).
The example uses at most \(d\) factors including the initial column, giving exponent \(1-\alpha+d\ell\).
The fixed-alphabet specialization here concerns both the indicated columns and the matrices \(M_j'\), with the other hypotheses retained.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0817_v1.md#statement) | All hypotheses (1)–(5), signs, working subsequences, weak convergence, means and centered finite powers. |
| [Finding](#finding) | [Full solutions](../../claims/Yin_C_F0817_v1.md#argument) | Signed targets, primary drives, all assignments, stacked levels and (6)–(7). |
| [Finding](#finding) | [Exterior estimates](../../claims/Yin_C_F0817_v1.md#exterior) | Both uniform coefficient tests and their probability costs. |
| [Finding](#finding) | [Restoration](../../claims/Yin_C_F0817_v1.md#restoration) | First quotient, two quantiles, actual dense contributions and exceptional supports in (8)–(10). |
| [Finding](#finding) | [Columns](../../claims/Yin_C_F0817_v1.md#columns) | Determinant maximization, projection, deletion and sampling in (11). |
| [Finding](#finding) | [Corrections](../../claims/Yin_C_F0817_v1.md#corrections) | (12)–(15), order of choices, prescribed zeros and independent variations. |
| [Finding](#finding) | [Tables](../../claims/Yin_C_F0817_v1.md#tables) | Conditional draws, occupancy, corrected equations, differential rank, polynomial count (16)–(19) and area transfer. |
| [Finding](#finding) | [Spectral limit](../../claims/Yin_C_F0817_v1.md#limit) | Actual alternatives, rare sections, signed comparison, countable limits and centered norms. |
| [Finding](#finding) | [Integer columns](../../claims/Yin_C_F0817_v1.md#integer) | Complete variant (20)–(21), determinant losses and polynomial-height example. |

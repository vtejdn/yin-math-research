---
author: Yin
---

# Independent review of the derivative criterion for rank residues

## Finding

At 2026-12-27T15:19 UTC I independently checked for Yin the entire statement and argument of [C2097 v1 as proposed at 15:15 UTC](../../claims/Yin_C_A2097_v1.md#decision-initial).
I find (1), (2), the kernel projection criterion and the alternative for rational functions proved under the stated failure of complex strong Atiyah.
I worked in a separate context outside proof development, with no draft, development discussion, defense or earlier finding on this proposal.
I formed my mathematical judgment from the fixed text, the Task contracts and the necessary mathematical inputs before checking the selections and review coverage of the dependencies.
The result leaves the truth of [A0001](../../tasks/Yin_T_A0001_v1.md#contract) and the universal deletion question of [A0003 v3](../../tasks/Yin_T_A0003_v3.md#contract) open.

### Choice of the ranks

Restricting a counterexample to its support subgroup preserves the regular trace by the right coset decomposition, and rank is the input width minus nullity.
Thus C2090 applies with the first power of this finitely generated group.
In (7) the tail from index \(n\) is bounded by \(\delta\beta^n\).
The finite initial tests \(q_l<s\) give left continuity everywhere and continuity at irrational parameters, while every nonempty open parameter interval contains a positive increment.
The countable preselection in C2096 and the simultaneous projections of C248 v2 can therefore be included in the fixed oracle before any row is chosen.
For each polynomial on each rational box the simple branches inject into the finite set of simple roots at an interior rational point by local uniqueness and continuation.
The enlarged family and all its compact approximation data still require only countably many choices.

At a finite stage two completions of the chosen row can straddle a rational \(q\), since a free digit outweighs its tail.
An enumeration of \(q\) can be forced by finitely many bits of the other rows if it is possible at all.
The chosen row is free to force \(\xi_i>q\) in that case and \(\xi_i<q\) otherwise.
Every later extension preserves the error.
This excludes rational parameters, including zero.
The other rows compute the other ranks relative to \(X\), while a computation of \(r_i\) in \(X_i\) would allow comparison with every \(R(q)\) by strict separation.
Any irrational algebraic root over the field of the others has a simple minimal polynomial and a fixed isolating interval on which bisection tests only nonzero values at rational points.
This would compute \(r_i\) in \(X_i\), proving the required algebraic independence by contradiction.

For a zero at a tuple of distinct ranks, fixing the other coordinates gives an \(X_i\)-computable continuous slice on a compact rational subinterval.
An isolated zero would be computable regardless of its multiplicity.
Indeed compactness gives finitely many certified zero-free relative neighborhoods covering the complement of any small open interval about the unique zero in a fixed isolating interval.
The finite cover test therefore locates the zero to arbitrary precision.
Analyticity now forces the entire one-dimensional slice to vanish.
At each rational first coordinate the induction hypothesis gives vanishing near the remaining tuple, which extends along segments throughout their box.
Continuity in the first coordinate completes the induction.
Distinct indices are needed to compute all the frozen coordinates.
Applying the result to the partial derivatives on a common smaller box shows that all variables with zero derivative may be dropped simultaneously.

### Preservation and exclusion

A finite matrix over the restricted direct sum uses a finite subproduct, and each listed group embeds into the sum.
Ranks are preserved by both inclusions, and the sum admits a numbered marking.
C2095 v2 thus gives the prescribed two-generator group with the same union of residues and the representation restriction.
Inclusion preserves the positive integral rank witnesses themselves.
No uniform word problem for the final overgroup is needed.

For the comparison with bounded \(\mathcal N(B)\) coefficients the windows in C2090 (4) still contain the full output over \(SF\).
Right equivariance gives the same trace per coset for the global kernel and range projections.
The two window ranks divided by \(\lvert F\rvert\) converge to their global ranks along common Følner sets.
Before taking limits, deleting the finitely many additional central coordinates used by the window specializes a Laurent matrix at the identity, so C12 v2 gives the inequality in the required direction.
For products one can change repeated occurrences successively, including every fixed factor in the coefficient algebra.
For a wreath product each shift window uses only finitely many lamp factors, so the same comparison applies before the boundary ratio tends to zero.

For a free product the two vertex algebras are free over \(\mathcal N(B)\) by normal form.
The shears and identity summands of C398 can be chosen on formal words before evaluation.
They require no lifting of edge projections.
For any edge projection \(p\) the rank on its complement is at most \(h-\mathrm t(p)\), while the rank on \(p\) is bounded by the sum of the two row ranks there.
C7 v13 (4) gives equality in the resulting upper bound at the expected support of the common kernel.
Each fixed \(p\) merely changes bounded coefficients on the first row and leaves the second rank independent of the parameter.
Thus the minimum over the same projections is nondecreasing even if the minimizer changes.

With one negative partial, continuity of \(R\) at \(\xi_i\) keeps the entire nearby image inside a region of strict decrease in that coordinate.
Jumps elsewhere do not affect strict decrease of \(g\).
For a fixed matrix template, finite word tests stabilize from the left under all three operations.
Each trace approximant in C2093 (9) then stabilizes at fixed coefficients, with one common squared norm bound.
Taking the supremum gives lower semicontinuity, and monotonicity gives the reverse bound on the left limit.
Consequently the sublevels of \(\operatorname{rk}B_s(z)-g(s)\) decrease to the exact sublevel at \(\xi_i\) along a rational sequence from below.

At each \(s\) the template is polynomial in the complex coefficients, so C128 applies with the real threshold \(k+g(s)\).
Noetherianity gives stabilization at one rational \(s_0\).
For rational \(s\) in the chosen interval, \(X_i\) computes the threshold and decides the word tests.
On bounded boxes strict excess over the threshold is witnessed by a finite trace approximant and certified on smaller rational boxes using an upper approximation to the threshold.
Thus C446 gives a uniformly \(X_i\)-computable Zariski-dense sequence in the nonempty stabilized set, with \(s_0\) and finitely many chart choices fixed.
For \(s>\xi_i\) the original equality point is lost by strict increase, so the smaller closed set misses some sequence point.
For \(s\le\xi_i\) it retains them all.
Dovetailing the strict excess tests and including the rational upper endpoint and larger rationals enumerates the forbidden upper cut.
The equality point itself need never be computable.

### Realization and the algebraic extension

The list meets all three closure requirements in C2096, and the input residues are available there before embedding.
After the variables with zero partials are removed, C2096 realizes the value modulo integers using the remaining positive partials, or a preselected trace if no variables remain.
Applying (1) also to \(-f\) shows that both signs occur exactly when all partials vanish, equivalently when \(f\) is locally constant.
Schur realization puts the residue of every matrix \(A\) over \(D_J\) in the monoid.
If that residue is \([f(r)]\), C2095 v2 makes rationality of the kernel projection equivalent to membership of \([-f(r)]\), giving the asserted criterion.

Clearing the finitely many denominators of a separable minimal polynomial preserves the simple root.
The indicated iteration preserves a closed disk and contracts by at most \(1/2\) uniformly on a small parameter polydisk.
Its polynomial iterates converge to a real branch on real inputs.
For the analyticity step, integrating the polynomials against the coordinate Fourier characters on a smaller distinguished boundary extracts each coefficient times the corresponding radius power.
Uniform convergence gives convergence of these coefficients, and the common bound divided by the radius powers gives an absolutely summable majorant on every still smaller polydisk.
The branch remains simple after shrinking.
Differentiating its equation gives the unique extension of each derivation since the formal differentiated relation vanishes modulo the minimal polynomial with the prescribed image of the root.
Unused generators give zero derivatives.
A locally constant branch takes its value at a rational tuple where the specialized polynomial still has nonzero derivative in the root variable.
This proves algebraicity, and separability kills the derivatives of every algebraic constant, proving both directions of (2).

### Rational functions with fewer starting groups

Algebraic independence excludes accidental zeros of nonzero rational partials and integer values of nonconstant rational functions.
After clearing denominators the linear coefficients are \(mN^{d-1}\partial_i f(b/N)\).
For each variable used these grow at least as \(cN^{d-1}\), whereas the sum of its multiplicities in all negative higher terms is \(O(N^{d-2})\) by the binomial expansion and is zero for \(d=1\).
The scalar representatives from C2011 can be made positive contractions by \(x\mapsto 1-(1+x^*x)^{-1}\).
On separate factors the elementary symmetric polynomials of orders \(1,\ldots,l-1\) count \(k-\mathbf1_{\{k=l\}}\) when \(k\) of the \(l\) factors are positive.
Thus the constructed rank is exactly \(P_0(u)-P_0(0)\).
One can scale this actual rank by \(1/(mN^d)\) and add the fractional constant before the Schur step.

For the quotient, \(0<g(r)<1\) and \(q(r)>0\) allow the prescribed first derivatives of \(h=aq\) with arbitrarily small negative magnitude.
Then \(\partial_i(hg)=h\partial_i g+g\partial_i h>0\), and rational approximation preserves all strict inequalities.
The polynomial construction and scalar realization therefore give contractions of ranks \(v(r)\) and \(b=2(1-h(r))\), both in \((0,1)\).
The shift stops at closed edges, so triangular inversion on finite intervals gives an affiliated inverse with no uniform bound required.
The compressed operator carries a start to the end by a product of contractions.
The empty product contributes one, and an interval with \(l\) open edges contributes at a prescribed start with probability \(2^{-l-2}b^l\).
Summing gives \(1/(4h)\), with a single input per interval.
Four copies after tensoring with the independent rank \(v\) give exactly \(g(r)\).

### Source coverage

I found the declared inputs sufficient at the scopes below.
I checked the selected Claim decisions and the coverage of their fixed findings, using the recorded primary-source check of Stacks, Lemma 10.31.3, tag 00FM, in F91 for the finite polynomial algebra of coefficients.
The comparison and interval arguments above check the changes to the earlier applications.
I did not re-audit the original external proofs or make a priority assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2097 v1 proposal](../../claims/Yin_C_A2097_v1.md#decision-initial) | Fixed selection of 2026-12-27T15:15 UTC and the stated use of each input. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2097_v1.md#statement) | All quantifiers of (1) and (2), the group and positive integral witnesses, local independence, both signs and the kernel projection test. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2097_v1.md#argument) | Whole proof including the oracle construction, repeated occurrences, varying thresholds, branches, field derivations and the alternative rational construction. |
| [Finding](#finding) | [C2090](../../claims/Yin_C_A2090_v1.md#decision-reviewed-universal-deletion) | Independent centers, finite word tests, coset bounds and the strictly increasing positive integral matrix rank (2)–(7). |
| [Finding](#finding) | [C2096](../../claims/Yin_C_A2096_v1.md#decision-reviewed-analytic-ranks) | Preselection before the rows and realization on the closed list for positive partials, discarded variables and constants. |
| [Finding](#finding) | [C248 v2](../../claims/Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) | Part 2 supplies simultaneous projection traces in the division closure of a single finitely generated torsion-free group under failure. |
| [Finding](#finding) | [C2095 v2](../../claims/Yin_C_A2095_v2.md#decision-reviewed-numbered-embedding) | Numbered countable input in (1), preservation of residues, exclusion of finite-dimensional linear images and recovery of kernel projections. |
| [Finding](#finding) | [C12 v2](../../claims/Yin_C_A0012_v2.md#decision-reviewed-generic-rank) | Integrated Laurent rank dominates identity specialization with finite tracial bounded coefficients. |
| [Finding](#finding) | [C398](../../claims/Yin_C_A0398_v1.md#decision-reviewed-graph-localization) | Word splitting and stacking by shears with fixed identity additions only. |
| [Finding](#finding) | [C7 v13](../../claims/Yin_C_A0007_v13.md#decision-vertex-graph-ranks) | Formula (4) and maximization of the common nullity over all edge projections. |
| [Finding](#finding) | [C2093](../../claims/Yin_C_A2093_v1.md#decision-reviewed-cyclic-center) | Approximation (9), left convergence and upper cut test adapted to a moving threshold. |
| [Finding](#finding) | [C128](../../claims/Yin_C_A0128_v1.md#decision-rank-strata-at-fixed-support) | Zariski closedness for the fixed complex template at each real threshold. |
| [Finding](#finding) | [F91](../../claims/Yin_C_F0091_v1.md#reuse-and-accepted-source-inputs) | Stacks 00FM only, for stabilization of the descending chain. |
| [Finding](#finding) | [C446](../../claims/Yin_C_A0446_v1.md#decision-reviewed-computable-traces) | Effective closedness and a relatively computable dense sequence with fixed finite chart data. |
| [Finding](#finding) | [C2011](../../claims/Yin_C_A2011_v1.md#decision-reviewed-opposite-derivatives) | Fractional scalar representatives, dominant linear coefficients and tensor realizations of the signed polynomial terms. |
| [Finding](#finding) | [C1985](../../claims/Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Schur borders preserve rational matrix ranks modulo integers after exact scaling. |
| [Finding](#finding) | [C2024](../../claims/Yin_C_A2024_v1.md#decision-reviewed-many-changes) | Independent lamp law, interval inversion and trace per start for the weighted quotient. |

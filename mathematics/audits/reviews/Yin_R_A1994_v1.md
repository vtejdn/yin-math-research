---
author: Yin
---

# Finite-site approximation, orbit growth and mixed conjugacy classes

## Finding

At 2026-12-27T05:27 UTC I independently reviewed for Yin the entire [C2027 v1 submission of 2026-12-27T05:23 UTC](../../claims/Yin_C_A2027_v1.md#decision-initial).
I had no part in the proof development.
I formed my findings from the fixed statement, argument, [A0001 contract](../../tasks/Yin_T_A0001_v1.md#contract) and necessary mathematical inputs, without drafts, development discussions, defenses or prior verdicts on this submission.
I then checked the decisions and review coverage of the direct dependencies.

**The argument establishes the statement, including the conditional constructions and the stated order of the limits.**
The simultaneous construction uses one inverse involving the tested free letter.
The additional uniform estimates in (21) concern the combined derivations for the free letter alone and use the separate inverses specified there.
No example of fractional rank on a torsion-free group or exclusion of such rank follows.

### Rates and construction

Moving the shifts left places the factors at distinct negative sites.
Each infinite-order label has Haar law by its moments.
For \(X=\log|1-e^{i\theta}|\) the radial expansion gives mean zero, and the logarithmic singularity has finite second moment.
Thus the exceptional trace for the first \(N\) factors outside the band in (1) is \(O(N/(\epsilon n)^2)\).
The difference of the two positive contractions has squared \(L^2\) norm at most \(e^{-cN}\), so \(\|E_N Z_N\|_2\to\sqrt{\tau\pi}>0\).
On the band, the last \(n-N\) sites contribute \(2^{(n-N)/2}\) in trace square norm to the approximant and at most \(2^{n-N}\) in operator norm to the error.
The ratio of the error bound to the main term has upper logarithmic rate
\[
  \tfrac12\big(\alpha\log 2-c(1-\alpha)\big)+2\epsilon<0
\]
for the indicated \(\alpha\) and sufficiently small \(\epsilon\).
Taking the two parameter limits gives (1).
The ceiling in the subsequence argument puts \((1-\alpha)n\) in \([N,N+1)\), giving the asserted upper-limit obstruction.

A nonintegral matrix rank persists on \(L\) by the coset decomposition.
Without a proper nonzero scalar support the regular ring would be a division ring, contradicting that rank by elimination.
Tensor powers of a proper nonzero support have positive traces tending to zero.
The graph dimension difference would put these on a fixed grid if the additive residue monoid were finite.
Strict comparison on the countable direct sum and the infinite-residue case of C1981 therefore yield the approximation required in (3).
The error in rank bounds the change in rank, and the normalized Gram square preserves the approximant's rank.
All operations restrict to its finite set of sites by the same coset decomposition.

For (4) the word alternating a fixed nonidentity \(J\)-syllable with powers of \(b\) has no eventually periodic tail because the gaps between the occurrences of \(b^2\) are unbounded.
A stabilizer would induce either an impossible nonzero shift or equality of a long prefix with its own translate, forcing identity.
Consequently even a finite set involving \(g\) is separated by a long prefix.
The distinct equal-length extensions ending in \(J\) and the separator \(b\) keep every translating word in \(L\).
The projections in C1982 can still act on the whole group basis, and only the translations enter the resulting matrix.
This proves the restriction on the entries in (4), also after norm approximation of the two test matrices.

The second-order bound for \(e^{sX}\) uses only the bounded positive part and the second moment.
Since \(t=o(m)\), the chosen parameter tends to zero and the tail bound is at most \(a^t/64\) for one fixed sufficiently large \(C\).
A continuous majorant with trace at most \(a^t/16\) leaves a margin of \(3a^{t/2}/4\) before the error in (4).
Distinct eigenvalues give an injective summation map on any finite direct sum of eigenspaces by polynomial interpolation.
Its initial dimension is at most one by polar decomposition, so an arbitrarily small scalar perturbation avoids all nonzero kernels while retaining the stated bounds.
The two injective factors have dense range in the finite algebra, giving rank \(p^t\).
On the kernel of \(W\) the upper spectral part of \(A\xi\) has norm at most \(6a^{-t/2}e^u\|\xi\|\) by cancellation against the complementary part.
This suffices for (5) uniformly in the chosen infinite-order label.

In (6) the overshoot in \(q p^k\) is positive and at most \(p^k<\delta\), including exact divisibility.
The two continuous cutoffs thus allow a strict trace inequality.
A sequence of unit vectors on which both \(W^*\) and \(XU\) tend to zero approaches the range of \(E\), contradicting the lower bound there.
The Schur complement is \(-D\), and \(1-CC^*\) has rank \(\operatorname{rk}B\) by invertible congruence.
Matching the eigenprojections at one gives \(\operatorname{rk}Z=1-l+\operatorname{rk}B\).
The kernel projection of \(W\) reduces \(Z\) to the identity, proving (8).
Scalar Gram elimination preserves bounded invertibility at each pivot by minimization of the quadratic form.
Neither the comparison cutoffs nor the square roots enter the matrix to be inverted.

The running supremum in (9) tends to zero and the term lost at the next index is dominated there by \(d\,t(N+1)\).
This gives the required integer increments eventually.
The block length dominates both the number reserved in the block and its \(t_j\), while remaining \(o(N)\).
Since \(\sqrt{n_j}-\sqrt{n_{j-1}}\to\infty\), the number of rows through block \(l\) is at most \(l(l+1)/2=o(N)\).
Only the row for \(g\) in its own block uses a given tested \(g_i\), once with the adjoint occurrence in the opposite block of the matrix.
The size of the auxiliary rectangular comparison need not satisfy this bound.
For every omitted endpoint \(n_j>N\),
\[
 j p^{t_j}\le e^{-4-h(N)}(n_j+1)^{-3}.
\]
The summable tail and (8) prove the accuracy and give actual rank convergence even for bounded \(h\).
Increasing the starting endpoint makes the trace loss arbitrarily small.
Each fixed letter eventually occurs on every block since \(J\) is countable.
Products on other tested blocks preserve its row kernel, even with repeated auxiliary sites.
Thus the sum of the logarithmic costs is \(o(N)\), including initial, reserved and unfinished sites.
The typical spectral band gives the lower rate one in \(L^2\), hence also in operator norm.

### Support and trace estimates

For the single type in C1646, \(a=p\) in its notation and \(b=c=0\).
Subtracting its deficit \(p/160\) from the column square mass \(p\) and multiplying by \(p^2\) gives the fourth moment at most \((159/160)p^3\).
When \(J\) is torsion-free, the same holds for \(L^d\) by free product normal form, and extension by zero to the larger group preserves the sum.
Tensoring, counting at most \(|F|\) columns and applying Cauchy–Schwarz to the \(|F|^2\) entries gives (10) after taking the Hilbert–Schmidt bound for \(1_F Q1_F\).
The vector \(W\delta_e\) is nonzero by faithfulness.
Relative error at most \(1/2\) forces at least \(3/4\) of its squared mass on the chosen labels, giving (11).
For a finite subgroup its normalized tensor indicator has support \(p^{-t}\).

In (13), \(\|C_i\|_2^2\le |F_i|\) by contractivity of taking real parts.
In the radial logarithm of \(|1-u_i|^2\) the coefficient at the \(k\)-th nonzero power tends to \(-1/|k|\), with an integrable majorant from \(|1-rz|^2\ge r|1-z|^2\).
Thus the required term contributes \(-1\) and all others are nonpositive.
The tilted state is a product across sites.
For either sum separately its centered summands have a uniform exponential second-moment bound at \(1/8\) by the integrable singularity \(|\theta|^{-1/4}(1+|\log|\theta||^2)\).
This gives exponential deviations for the two spectral cuts.
Their projections need not commute, since \(E\rho E\le\rho\) bounds the second discarded square norm by \(\tau(\rho(1-F))\).
On the retained part \((a_n-d_n)/2\le-3\sigma|I|/8\), giving (14).

Finiteness at each selected site gives finite support on \(K^I\) with bounded coefficients in the group von Neumann algebra on the remaining sites by taking partial Fourier coefficients.
The elements of \(K^I\) commute with that coefficient algebra.
For each fixed sign pattern on a nonempty subset, inversion in the trace pairing and the symmetry of each \(S_i(P)\) include all potentially nonzero coefficients of the corresponding product class.
That class has infinite order in a selected coordinate, so C400 (1) kills the sum after applying the remaining trace.
This remains valid if opposite signs give the same class.
Thus \(\tau(\rho P)=\tau P>0\), so taking logarithms in (14) after subtracting the exponentially small term gives (12) with \(3\sigma/8=3/(32M)\) along every subsequence.
Rank convergence with a common norm bound implies coefficient convergence, so finite witnesses pass the cardinality tests.

For (15) the terminal exponent can cross the positive boundary under left multiplication by \(g\) only at the identity, and left \(L\)-translations preserve the cut.
The one contributing row thus has commutator rank at most one for the trace on the other sites with counting trace at \(i\).
The kernel inclusion in the argument bounds \((1-\pi)Q_i\pi\) by the same rank even for the infinite meet.
Adding its adjoint costs rank at most two in total, as does the matrix calculation for (7) by the inverse rule and compression.
The norm bound \(1/2\) gives trace norm at most one.
Right translation produces exactly \(|\ell|\) diagonals per conjugate with sign \(\operatorname{sgn}\ell\), since a nonempty reduced prefix ending in \(L\) cannot centralize \(g^\ell\).
Testing finite diagonal phases proves absolute summability.
For \(\pi\) the translated commutator is off diagonal relative to \(\pi\), giving trace zero.
This argument gives only the claimed absolute bound for \(Z_N\).
At untested sites there is no crossing.

### Derivations and mixed limits

Right multiplication by \(w^{-1}\) after the cut gives \([D,w]=P_e\).
If an expression evaluates to zero, its commutator vanishes, so the sum with \(P_e\) inserted in each differentiated term vanishes.
Indeed the \((x,y)\) matrix entry is the sum of products of coefficients at \(x,y^{-1}\) in that order.
For the product without \(P_e\) the intermediate index \(v\) at entry \((a,b)\) uses \(x=av^{-1}\) and \(y=bv^{-1}\).
Finite coordinate projections increase strongly to the identity, so vanishing passes to this product sum.
The same reasoning with outer factors \(1-p_0,1-q_0\) leaves only the two supports of dimension \(\operatorname{rk}Z\), proving (16).
Completeness follows from the graph argument of C714 independently of its determinant hypothesis, and the rank product bound preserves the Leibniz rule.

On group words a trace contribution from deleting \(w\) or replacing \(w^{-1}\) by \(w^{-2}\) requires a conjugate of \(w\).
On \(xwx^{-1}\) cyclicity cancels the two derivatives of the conjugating factors.
Different sites commute under differentiation by checking the generators and inverse rule, giving (17).
Adjunction interchanges the signs of the chosen derivations in the sense \(\partial_+(X^*)=(\partial_-X)^*\).
The geometric remainder with derivatives of order at most \(s\) is bounded by a constant times \((1+m)^s r^{m-s}\) with \(r<1\).
Truncation followed by simultaneous approximation of the preceding expressions therefore suffices.
For \(A=Z^2-Z\), subtraction of \(P^2-P\) costs at most \(3d\) in rank.
Cyclically moving factors turns \((2Z-1)\partial_i A\) into \((2Z-1)^2\partial_i Z\) modulo commutators.
After subtracting \(4A\partial_i Z\) and differentiating, every trace term has a derivative of \(A\) of rank at most \(3\cdot 2^s d\) and product norm \(O_s(M_S(Z)^3)\).
This proves (18) without differentiating \(P\).

Enlarging \(h\) as allowed gives \(k\to\infty\) and a total low-order error at most \(k e^{-h(N)/2}\to0\).
Every nonempty late product has zero trace against the first \(N\) sites.
Since (14) forces the full expectation to zero, some larger subset has a nonzero finite sum, even after grouping signs.
With this subset fixed, failure of the first alternative in (20) forces the full derivative trace to vanish in the limit by (18).
The finite sum converges by norm approximation first and rank convergence of contractions second.
Subtracting it gives precisely (20).

For (21) the new row kernels commute by disjoint intervals.
Only \(o(N)\) sites are lost, and comparison for the corrections may reuse sites because \(X,U\) involve only \(L\).
The bound \(p^{t(N)}< e^{-h(N)}/(8(N+1))\) allows the separate corrections.
Telescoping twice costs at most twice the sum of their errors even if they do not commute.
The combined derivation respects adjoints and sends \(1-g_i\) to \((1-g_i)R_i\).
Differentiating \(D^{-1}\) gives the middle term \(-(1-Z)(R_i+R_i^*)(1-Z)\) in the derivative of \(1-Z\), yielding (22).
Other sites do not differentiate \(R_i\), and each site can act on at most two factors of \(T_N^*T_N\).
The product rule therefore bounds all mixed norms in terms of the order alone.
The rank Lipschitz bound \(4^{|S|}\) and uniform norms give the same limit in rank and in \(L^2\), with the uniform bound retained by strong convergence on a dense subspace.
Equation (18) for the combined derivations gives zero trace.
The exponent map distinguishes the sign classes, so their union contributes the common factor \((-1)^{|S|}\) in (17).
The same ordered subtraction gives (23) without interchanging an infinite Fourier sum with a rank limit.

### Source coverage

I checked the ten decisions below against their selected independent findings at the uses indicated.
For C400 I used [R342](Yin_R_A0342_v1.md#controlled-trace) for the coefficient extension and [R308](Yin_R_A0308_v1.md#support-theorem) for the sparse-chain input of the 24 September 2026 edition.
The module calculation and the support estimate here are direct, so neither the free-group characterization in C406 nor the tree hypotheses in C417 are required.
I found no missing substantive source at these scopes.
I did not repeat the underlying literature audits or review Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2027 v1 submission](../../claims/Yin_C_A2027_v1.md#decision-initial) | Fixed input, its stated scope and its ten declared dependencies. |
| [Finding](#finding) | [C2027 v1 statement](../../claims/Yin_C_A2027_v1.md#statement) | Both rates, quantifiers, simultaneous tests, size and occurrence restrictions, support and mixed class conclusions. |
| [Finding](#finding) | [C2027 v1 argument](../../claims/Yin_C_A2027_v1.md#argument) | Whole proof through (23), including both site allocations, rank and norm estimates, commutators, bounded inverse derivatives and iterated limits. |
| [Finding](#finding) | [C2018 v1](../../claims/Yin_C_A2018_v1.md#decision-reviewed-orbit-growth) | Shift and product trace, conversion to scalar regular supports, graph dimension differences and the discrete grid obstruction. |
| [Finding](#finding) | [C1698 v1](../../claims/Yin_C_A1698_v1.md#decision-reviewed-single-inverse) | Bounded Gram elimination for matrix inverse entries. |
| [Finding](#finding) | [C1982 v1](../../claims/Yin_C_A1982_v1.md#decision-reviewed-permutation-comparison) | Direct sum comparison for (3) and prefix and compression argument with translations restricted to powers of \(L\) for (4). |
| [Finding](#finding) | [C1981 v1](../../claims/Yin_C_A1981_v1.md#decision-reviewed-norm-costs) | Rank density of bounded inverse expressions under strict comparison and infinite residues. |
| [Finding](#finding) | [C1646 v1](../../claims/Yin_C_A1646_v1.md#decision-reviewed-entropy-gap) | One-type deficit (6) at trace at most one half on the torsion-free auxiliary group. |
| [Finding](#finding) | [C451 v1](../../claims/Yin_C_A0451_v1.md#decision-reviewed-determinants-and-center) | Radial logarithm and Haar integrability for each infinite-order label. |
| [Finding](#finding) | [C400 v1](../../claims/Yin_C_A0400_v1.md#decision-reviewed-controlled-trace) | Infinite-order class trace (1) with noncommutative coefficients for the finite-support step in (12). |
| [Finding](#finding) | [C406 v1](../../claims/Yin_C_A0406_v1.md#decision-reviewed-hankel-crossings) | Counting trace tensored with the remaining group trace and kernel crossing argument for (15). |
| [Finding](#finding) | [C714 v1](../../claims/Yin_C_A0714_v1.md#decision-reviewed-scalar-parameters) | Graph proof of completeness of the affiliated algebra for rank distance. |
| [Finding](#finding) | [C417 v1](../../claims/Yin_C_A0417_v1.md#decision-reviewed-rank-filtrations) | Product continuity in rank and the two-support estimate checked directly for (16). |

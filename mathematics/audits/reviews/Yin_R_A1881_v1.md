---
author: Yin
---

# Independent review of recovery for a lamp recording a return time

## Finding

At 2026-12-26T06:16 UTC I verified the full [initial submission of C1916 v1](../../claims/Yin_C_A1916_v1.md#decision-initial) dated 2026-12-26T06:14 UTC in the working tree.
I was the isolated reviewing agent for Yin and had no part in developing the proof.
I formed my mathematical findings from the fixed statement, argument, relevant Task contract and direct mathematical inputs before consulting their selected decisions and review evidence.
I used no development drafts, proposer dialogue, author defenses or previous verdict on this submission.

**The claim holds as stated.**
The two ambient inclusions in (2) hold with actual affiliated inverses, also when the maps in (1) are unbounded.
The torsion-free construction is conditional on failure of complex strong Atiyah.
The result concerns this return law in its specified ambient groups and leaves the universal deletion question of [A0003](../../tasks/Yin_T_A0003_v3.md#contract) open.

### Reading the observation

The inverse module maps in (1) give equal traces for the complementary supports, hence trace \(1/2\) each.
The relations also give algebraic matrix units, including both orders of the off-diagonal products.
Taking products on distinct sites therefore gives exact word changes with the reversed change as inverse between the two cylinders.
This uses no adjoint relation between \(x\) and \(y\).
The affiliated embeddings preserve products, supports and actual inverses at each wreath step.
For an invertible matrix over either scalar closure, the first column has zero kernel, so the first Gram pivot is an affiliated unit.
The Schur complement is again a unit, giving matrix inverse closure by induction.

For \(T=Ub\) a cylinder specifying the next \(f\) at distance \(d\ge0\) is killed by \(T^{d+1}\).
These cylinders exhaust one.
For any transition matrix \(A\), the identity \((I-A)\sum_{j=0}^{m-1}A^j P=P\) when \(A^mP=0\) puts \(P\) under the range support of \(I-A\).
Exhaustion gives full range support and hence full initial support by finiteness, proving invertibility and the indicated geometric action.
On the initial cylinder \(f b^n f\), the left \(f\) in \(V,Z\) selects degree \(n\) after \(U\).
There are \(n+1\) pairs of nonnegative degrees summing to \(n\) in the squared inverse.
The outputs of \(V\) partition the terminal \(f\) according to its unique preceding \(f\), so \(V^*Z\) acts by \(n+1\) on each initial cylinder.
Thus \(b+V^*Z\) has zero kernel and its inverse times \(f\) has the claimed law, including mass \(1/4\) at one.

### The finite test and the kernel

The affine reduction uses bounded inputs and triangular auxiliary equations with diagonal entries \(1\) or \(S\), also for a backward shift imposed by \(Sy=x\).
Independence and vanishing trace for nonzero outer shifts give the stationary height representation with the current datum at height \(i\) and the preceding unknown at \(i-1\).
For any finite earlier word \(v\), monotonicity of the terminal subspace gives \(T_w(0)\subseteq T_w(T_v(0))\) in the notation of C1914.
Maximality forces equality, including when both dimensions are zero.
An aligned \(w w\) has positive probability and its first copy ends strictly before the current site even if the second ends there.
The most recent such block exists almost surely by independent trials.
Padding later starts by zeros and replacing earlier histories at that first copy give the exact finite-support test.
After setting later coordinates at \(i\) to zero and imposing \(Cv_i=0\), the added equation \((v_i)_j=0\) raises rank exactly for a mark.

For unary input length \(m\), clearing a row by \(n+1\le m+1\) is rank preserving and introduces only integer multipliers of that size on fixed coefficients.
Restriction of scalars multiplies both ranks by the same fixed degree.
Clearing the fixed polynomial denominators leaves bounded degrees per entry and \(O(m+1)\) degrees per minor, so each rank is attained somewhere on the polynomial grid of C1914.
The specialized integral Gram matrices have bounded bandwidth and polynomially bounded entries.
The determinant coefficients are bounded by \(\exp(O((m+1)\log(m+2)))\), within the prime product bound there.
The bounded window of used columns suffices for all new inversion signs, and counters and residues use \(O(\log(m+2))\) bits in polynomial time.
The finite program may depend on the fixed complex coefficients.

Once the diagonal mark projection \(E\) is available, the finite nullity counts marks by the filtration by last coordinate.
Stationarity and increasing finite pasts give its expected density \(\mathrm t(E)\).
The compression of the full kernel projection \(P\) has trace between that nullity and the nullity plus twice the output width, since only the two boundary rows are lost.
Taking expectations and dividing by the interval length gives \(\mathrm t(P)=\mathrm t(E)\) in the limit.
Adding \(Ex=0\) leaves zero finite nullities by the last nonzero coordinate, so the same estimate gives \(P\wedge(1-E)=0\).
Thus the restriction \(A(1-E)\) of the pencil has kernel projection \(E\) and the same range support as \(A\) by trace equality.
Adding the complementary support to each Gram matrix in the two recovery formulas of C1914 gives an affiliated unit.
The coordinate images of solution modules follow by subtracting the kernel with the selected coordinates set to zero.
For a relative inverse, \(y=A^*z\) puts \(y\) on the initial support and \(A^*(Ay-x)=0\) determines its image uniquely.
Consequently finite systems also give the graph projections through every relative inverse layer, and the graph blocks recover the operator by right division by \((I+T^*T)^{-1}\).
These steps use the finite test below in place of the finite-alphabet hypothesis in C1914.

### Encoding and reading variable lengths

The clock, work and head tracks can be fixed before choosing \(L,T_0,N\).
For each \(E\ne B\), excluding \(B,E\) leaves at least \(2|\Sigma|\) choices of tail code, enough for the symbol and first-position flag.
In a long prefix the \(T_0-1\) known repetitions, the \(kL\) further repetitions and \(j(E)\) account for exactly the entire run, also when \(k=0\).
At each long site only \(E\) and the emptiness bit are needed in the header beyond the raw prefix.
The marker uses no long prefix, so weighting every long prefix by \(J_0\) gives the ordinary fraction bound \((1+(J_0-1)2^{-T_0})^h-\delta\).
It tends to \(1-\delta<1\).
After fixing \(T_0\) with both required strict inequalities, the sum
\[
 |\Sigma|\rho^N+|\Sigma|(J_0/2^{T_0})^{hN}
       +(1-\delta)^N+3\,2^{-T_0hN}
\]
is eventually below one.
This accounts for both kinds of codes, all forbidden raw lists, both endpoints and an unused list, uniformly in the chosen endpoints.

Each \(L\)-bit word is full since its word changes to every other word and back generate all diagonal word projections in its ideal.
With reversed shift \(U^{-L}\) and reference position \(T_0-L\), the negative sites of C1913 start at \(T_0\) and proceed to the right in steps of \(L\).
Ignoring the reference parameter gives precisely the tests up to the first \(E\), in reversed reading order.
The raw, valid and blank versions are finite-state tests with no condition beyond that \(E\).
An empty tail passes its state unchanged.
For a nonempty one, the forward scans cannot continue at \(E\), and the backward scans stop at a first-position code with any final write performed there.
Each direction has a common forbidden set of positive probability on independent unvisited blocks.
The local vanishing criterion therefore applies on the whole space before restricting the entry to a valid input.
On each refined cylinder the return cancels the outward shift and the surviving product consists precisely of the specified word changes.

Each segment contains its header even when there are no tail positions.
The header identifies the long sites, the empty tails and the order of the remaining ones, whose starts are flagged.
For \(s\) total positions there are at most \(s\) headers, at most \(H\) data per header and at most \(s\) copies of the repeated \(L\)-bit block.
Thus the unary input has length \(O(s)\), even counting unused data before the chosen marker.
Scans with logarithmic counters recover every requested symbol in polynomial time.
The finite control can retain an initially tested header throughout the reverse processing of its tails.
Pending head flags cross segment boundaries in the control, so the directed passes operate on the concatenation with the same working alphabet.
The space and time bounds fit \(s\) work positions and \(s\) clock bits for large \(s\).
Bounded \(s\) bounds every relevant length and the number of segments, so a finite union of cylinders removes exactly the short cases for separate evaluation.

### Global termination and restoration

The two validity projections depend only on the bits of their own larger block.
Their sum has trace strictly below one by the unused list.
Independent trials therefore bound every component almost surely in both directions, with a further cut immediately before each valid first block.
This includes singletons and components without a first block.
At fixed headers, lengths and working symbols, moving shifts to the left puts each word change at its actual site.
Incompatible visits multiply to zero, while compatible visits preserve all lengths, immutable records and endpoint tests.
Thus every nonzero transition product follows an allowed path, including from arbitrary intermediate states.
An incomplete pass ends or stops in at most \(s\) segment visits.
After at most a fixed number of passes the control halts, finishes cleanup or reaches a loop boundary.
Each full iteration increments the clock or stops, so a bound of order \(s(2^s+2)\) suffices on each such interval.
The invalid sector has no outgoing step.
This proves local vanishing on an exhausting partition for every control state and justifies the inverse \((I-T_{\rm out})^{-1}\).
On a correctly initialized input its entry \(M\) vanishes on rejection.
On acceptance the unique contributing path restores all blank symbols and returns the head to the left endpoint.

In (4) let \(r\) be the number of intervening ordinary blocks.
The operators \(1-V_0^{-1}X_D\) and \(1-V_0Y_D\) are affiliated units since the two scans consume fresh blocks with continuation probabilities strictly below one.
Only degree \(r\) in the leftward scan reaches the first nonordinary block, and \(X_E\) also checks its exact prefix list.
The encoded first block cuts off any interval to its left, and the untouched \(F_0\) is outside the code on the right.
After acceptance, \(Y_E\) restores the first block and each \(Y_D\) restores one ordinary block.
Earlier terms fail the final \(F_0\) test on a still coded block and further terms vanish at \(F_0\).
The net displacement in larger blocks is \(-1-r+1+r=0\), including \(r=0\) and coinciding endpoint lists.
All word changes cancel on the original cylinder with coefficient one.
Equality there and on all other members of the exhausting partition implies affiliated equality by the kernel support of the difference.
Summing endpoint cases and short exceptions yields the accepting projection.

### Scope and source coverage

The law has infinitely many atoms.
On any commuting finite partition the positive conditional measures are still concentrated on that countable set.
Testing \(q(t)=t-c\) at each atom would force each part satisfying C1915 (1) to be concentrated at just one point, an impossibility for finitely many parts.
The shift group \(\mathbb Z\) is amenable and locally indicable, and its translates of \(a\) generate exactly the observed lamps of C1611.
The absence of zero divisors there excludes every nontrivial scalar idempotent, whereas \(1-aa^\dagger=b\) belongs to the regular closure.

Under failure of complex strong Atiyah, C414 gives a successful index and hence a least one, so its (4) supplies the rational half projection in a finitely generated torsion-free group.
The free conjugate meet has trace \(\max(0,1/2+1/2-1)=0\), making \(fub\) injective on \(b\).
Its final support under \(f\) has the same trace as \(f\), hence equals \(f\).
The displayed Gram inverse in C1916 then gives both identities in (1).
Free product normal form and the torsion-free base and height quotient at each wreath step preserve torsion-freeness.
At each wreath step the shift and a finite generating set of the origin lamp generate the group.

I checked the six selected decisions and the matching independent findings in [R312 v2](Yin_R_A0312_v2.md#local-block-recovery), [R356](Yin_R_A0356_v1.md#fixed-word-problem), [R1571](Yin_R_A1571_v1.md#finding), [R1878](Yin_R_A1878_v1.md#finding), [R1879](Yin_R_A1879_v1.md#finding) and [R1880](Yin_R_A1880_v1.md#finding) at the uses below.
I found no missing substantive source at these interfaces.
I relied on the established inputs at their recorded scopes without repeating the underlying literature audits.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1916 v1 statement](../../claims/Yin_C_A1916_v1.md#statement) | All hypotheses in (1), the return law, both inclusions in (2), matrix kernels, the intrinsic obstruction and the conditional torsion-free construction. |
| [Finding](#finding) | [C1916 v1 argument](../../claims/Yin_C_A1916_v1.md#argument) | Entire proof including the exact rank test, capacity, variable tails and segments, termination on arbitrary inputs, all inverse domains, both scans in (4), short cases and regular closure. |
| [Finding](#finding) | [C379 v3](../../claims/Yin_C_A0379_v3.md#decision-reviewed-local-blocks) | Affiliated embeddings, disjoint sites, shift orientation and matrix inverses at both levels, and the free conjugate meet at trace one half. |
| [Finding](#finding) | [C414 v1](../../claims/Yin_C_A0414_v1.md#decision-reviewed-fixed-word-problem) | Failure of complex strong Atiyah gives a selected index and a rational projection of trace one half in a finitely generated torsion-free group by (4). |
| [Finding](#finding) | [C1611 v1](../../claims/Yin_C_A1611_v1.md#decision-reviewed-atomless-replacement) | Infinite spectral support and translation by the amenable locally indicable group of integers exclude nontrivial scalar idempotents in the observed division closure. |
| [Finding](#finding) | [C1913 v1](../../claims/Yin_C_A1913_v1.md#decision-reviewed-marker-program) | Grouped inner sites with reversed shift, full terminal marker, fixed work tracks, directed passes, arbitrary starts and the local criterion for actual inverses. |
| [Finding](#finding) | [C1914 v1](../../claims/Yin_C_A1914_v1.md#decision-reviewed-full-alphabet) | Affine reduction, terminal subspaces, finite rank computation with row scaling, interval trace bounds, Gram recovery and graphs of all relative inverse expressions. |
| [Finding](#finding) | [C1915 v1](../../claims/Yin_C_A1915_v1.md#decision-reviewed-commuting-parts) | Comparison only with the conditional polynomial zero-set criterion (1) in one variable for infinitely many atoms. |

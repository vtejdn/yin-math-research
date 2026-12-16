---
author: Yin
---

# Independent review of the integral corrections on many prime grids

## Finding

At 2026-12-16T13:30 UTC I found the full [statement of C786](../../claims/Yin_C_A0786_v1.md#statement) proved, including the sizes of both parts of the decomposition and the restriction on repeated uses of each named edge.
I reviewed [the initial decision](../../claims/Yin_C_A0786_v1.md#decision-initial) at Git blob `8831f7dfae12205d492fbdd0fe5d456b996f8236` as an isolated agent for Yin with no part in developing the proof.
I received the fixed target, scope and applicable instructions, without development dialogue, defenses or prior review conclusions.
I formed my first findings from the argument and the relevant mathematics of its inputs before consulting earlier reviews for comparison and source checks.
The supporting claims and the Task contract below were read at `3d9b2de66f1fcc64e4f7a446c9d15030c9c6f55e`.

The identity holds for every assignment satisfying (1), including assignments that identify distinct edge symbols or send \(\zeta\) to one.
Girth and the last multiplicity bound concern the original named edges.
The proof supplies no guarantee of distinct group elements, an infinite central element, a determinant estimate or a cost for realizing all the edge labels by translations.
This is an intermediate result for [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract).

### Prime count, size and matchings

With \(N=16P\), each prime power contributes either zero or one to the corresponding valuation of \(\binom{N}{N/2}\).
Thus primes at most \(\sqrt N\) contribute at most \(\sqrt N\log N\) to its logarithm, and larger primes contribute at most once each.
The central coefficient is at least \(2^N/(N+1)\), giving the lower bound \(N/2\) in C480 for the sum of the logarithms of the larger primes.
For each dyadic endpoint \(2^i\le P\) the primes in \((2^{i-1},2^i]\) divide the corresponding central coefficient, so \(\vartheta(P)\le 2P\log 2\).
Subtracting leaves more than \(N/3\) for \((P,N]\), as used in C608.
Division by \(\log N\) gives more than \(h\) primes eventually, and any selected \(h\) give \(\log Q\sim P\).
The ratio \(n/m\) tends to \(2^{24}/96^3>5\).
For fixed \(u,v,p,\gamma\) there are \(p^2\) lines and \(p^3\) faces, so polynomial growth follows once it is checked for \(S\).

The strict cones work even for powers with exponent \(\pm1\), since \(|x+2a y|\ge 2|y|-|x|>|y|\) when \(|y|>|x|\) and \(a\ne0\) is integral.
The other shear exchanges the roles of the coordinates.
The conjugation for different end types can avoid both a zero opening exponent and a zero combined closing exponent.
In a reduced block word in the three conjugates, distinct successive indices separate the nonzero powers of \(A\) by nonzero powers of \(A'\).
Likewise distinct successive \(w\)'s separate powers of \(c\) by nontrivial words in \(a,b\).
This proves freeness before reduction.
There are \(O(P^4)\) required symbols and each letter in \(a,b,c\) uses at most five original letters.
For each nonempty freely reduced word of length at most six in the required symbols, the difference from the identity has entries bounded by \(3^{30(2\ell+1)}+1\) and some entry is nonzero.
Reduction therefore preserves every required inequality, and determinant one gives invertibility regardless of whether the modulus is prime.
The bound on \(S\) is polynomial since \(\ell=O(\log P)\).

For each fixed \(p,z\) the two sheet maps are bijective, so \(\Pi_p\) is a partial permutation.
The initial weighted sum of the inverses is positive, below \(hQ\), and one modulo each prime.
Subtracting \(t_*p\) at one prime changes this sum by \(-t_*Q\) and increases the normalized absolute sum by at most \(t_*<h\).
Consequently the weighted permutations have norm at most \(2hmQ\).

### Circuits in the three links

The physical sheet indices in an apex corner specify the multiplier \(Y_{p,z}X_{p,z}^{-1}\) uniquely by regularity.
Equal multipliers at different primes would give a reduced relation of length four.
At a tip the named line edge fixes the original sheet, even for direction zero.
An identical point edge then forces the same \(z\) and the same prime by the length-two test for \(X\) or \(Y\).
In each case the remaining face data are unique.

At \(V_u\) compose the left multipliers in (6) with the last transition on the left.
They fix the starting sheet and hence multiply to one.
If a transition changes prime its two letters form a reduced pair.
Cancellation between adjacent such transitions requires equality of their prime and point indices at the shared line edge.
Its sheet then makes the two point edges identical, contrary to simplicity of the circuit.
In a cyclic list of two or three transitions every nonempty subset is consecutive after a cyclic cut.
Thus even two changes separated on one side by an empty transition give a nonempty reduced word of length at most six, impossible.

All point transitions preserve prime and sheet, and the line vertices preserve sheet by definition.
Any two direction-zero line vertices in such a circuit would be adjacent through a point, with one prime at this point and therefore the same unique line.
With at most one such vertex, a change of prime at a line cannot be reversed around the circuit.
At one prime and sheet the physical point indices recover distinct points, and \(p>R\) distinguishes all directions as \(v\) varies.
A four-cycle would use two lines through two distinct points.
In a six-cycle each pair of the three lines meets, so their directions are distinct and the three nonzero displacements cannot sum to zero since the determinant is the product of their parameter differences up to sign.
This is precisely the incidence argument in C754, with a subset of the directions.
For \(W_v\) use the same calculation with \(Y\) and vary \(u\), which still gives distinct parameters.

### Identity over the integers

On a line the first coordinate runs over the whole field.
The products of grid weights have degree at most \(6(s-1)<p-1\).
The constant sum vanishes in characteristic \(p\), and for each positive exponent below \(p-1\) a nonzero scalar whose given power differs from one exists by the root bound.
Rescaling the sum proves (7) as in C753.
Every physical index has a unique prescribed residue at each prime, including zero when inactive.
The representatives below \(Q\) give the remaining norm bound \(2nmQ\).
The line sums are divisible entrywise by \(p\), and the grid values give the asserted divisibility for \(K\) even when the integral representatives at the grid are different from the basis columns.

Centrality and (1) give \(\lambda^{-1}\rho=\zeta^\epsilon\xi\).
At a given prime the block sum before multiplication by \((Q/p)c_p\) consists of \(pE\) on each line and the extra \((\zeta-1)(pK+e_{\gamma,z}e_{\gamma,z}^{\mathsf T})\) at each exception, all with the indicated line label.
The projections occur only in the blocks \(u=v\), once per coordinate for every prime.
Their labels agree across primes because the direction-zero edge uses the original sheet and the last two coordinates.
Their common diagonal therefore has multiplier \(\sum_p(Q/p)c_p=1\) after summation, giving exactly (2) and (8).
In the one-prime calculation of C782 the integral grid columns themselves are basis columns.
Here (10) accounts for the additional \(K\) without that assumption.

### Operations and integer lifts on each line

The fixed switches in C482 realize every permutation in \(2\log_2 w-1\) layers for the powers of two used here.
Even a double edge in the bipartite graph of paired inputs and paired outputs can be colored alternately, giving a permutation in each half with the same recursive bit order.
Each extension of a partial matching can therefore be chosen independently, using vertex-disjoint paths at that prime.
For a used edge the transported differences vanish at every prime in \(Q_e\), so the common quotients are integral.
In (9) the mixed terms with factors \(A_{w'}\) and \(B_v\) cancel, and summation leaves the endpoint difference divided by \(p\).
Applying ordinary differences on the two separate grid matchings gives (10).
The right-to-left matching has a unique output residue at each active \(j\), hence the same operation with \(G^0_j\) gives the first sum in (11).

Write \(T=\left(\begin{smallmatrix}1&-M\\0&1\end{smallmatrix}\right)\) with identity diagonal blocks in the order \(I,J_*\).
The interpolation weights give \(A_{0,J_*}=A_{0,I}M\).
The sum of an entry of \(B_0\) times a Lagrange basis polynomial vanishes by the same field argument since \(2(r-1)=6(s-1)<p-1\).
Thus right multiplication by \(T\) kills the last block of \(A_0\), and \(T^{-\mathsf T}\) kills the first block of \(B_0\).

For \(x\in J_*\), taking coefficient \(x\) after convolution of the inputs scaled by \(1/H'(a)\) with the reciprocal sequence uses exactly indices \(1\le x-a<p\).
Multiplication by \(H(x)\) completes the formula for \(M\).
For fixed \(b\) the field has room for \(2b-1\) evaluation points, enough for degree at most \(2b-2\) in the block variable.
Restoring that variable as \(X^{D_*}\) adds overlapping coefficients with at most two contributions at a given degree.
One operand stays fixed at every child, so the variable operations are linear.
The sum of the work bounds over recursive levels is \(O_b(\sum_{i=0}^j (2b-1)^i b^{j-i})=O_b((2b-1)^j)\).
The choice of \(b\) is possible since \(\log_b(2b-1)\to1\), and \(b^j<bp\) gives the required work bound.
At each recursive level fresh destinations keep the degree of the graph of simultaneous additions bounded in terms of \(b\).
Each edge conflicts with at most twice that degree in other edges, so greedy separation costs bounded depth per level and \(O_b(\log P)\) depth overall.

Undoing the auxiliary computation is legitimate because the subtraction into \(J_*\) leaves its inputs and all working positions unchanged.
On row vectors the full operation thus has block form \(\left(\begin{smallmatrix}T&0\\ \star&T_{\mathrm{aux}}\end{smallmatrix}\right)\) in original and auxiliary coordinates, with invertible diagonal blocks.
The inverse transpose of a product has the inverse transposes in the same order.
Its original diagonal block is \(T^{-\mathsf T}\), and the auxiliary part of the final \(A\) is zero, so final supports are disjoint even if the final \(B\) has auxiliary entries.

There are \(p^2 S\) lines per prime and block, each requiring \(O(p^{1+\delta})\) positions.
Their original indices are disjoint and the extra positions, including even padding, fit in a common power of two \(w=O(mP^\delta)\).
After scheduling the active pairs, each line has an even remainder, as does the unused set.
The fixed switches can route these pairs and route back, transporting both columns of data belonging to each single position together.
At a switch crossing two lines, (9) holds separately on both paths.
At an arithmetic operation both positions belong to the same line whenever counted.

At every prime \(A^+=A^-C_*\) and \(B^-=B^+ C_*^{\mathsf T}\) modulo that prime.
This suffices for both integral quotients even if the lifted \(C_*\) has no inverse over \(\mathbb Z\).
Expanding (13) cancels the mixed product \(A^- C_*(B^+)^{\mathsf T}\), leaving four rank-one terms after division by \(p\) with common multiplier \(Q/p\).
At every intervening stage each position of a given line occurs once as an output and once as an input.
Summing the differences for that line therefore leaves its initial sum divided by \(p\) minus its final sum divided by \(p\).
Initially the extra integer columns are zero.
Finally at each position every \(p\in\mathcal P_0\) that does not divide \(Q_f\) divides all entries of \(B_f\).
The factors \(Q_f\) and \(Q/Q_f\) thus divide the respective columns, including the cases when either product is one, and the remaining multiplier is \(Q/p\).

### Counts and grouping

The \(O(\log P)\) arithmetic layers each need two networks of depth \(O(\log P)\), with \(O(w)\) positions per layer and \(O(w)\) terms per prime per layer.
Each network edge is used at most once per prime, and each arithmetic pair gives only four products per prime.
In (10) and (11) a fixed unchanged endpoint can occur once per step of a path, costing \(O(\log P)\) uses per prime.
The extra networks take \(O(m\log P)\) positions and this many terms per prime.
Expansion of \(\zeta-1\) and separate lists for the fixed number of blocks cost constant factors.
Thus (14) follows, with at most \(O(h\log^2 P)\) uses per position.

Each large group on the left has a common left vector, exponent and named edge.
Adding the weighted right vectors preserves the summand total and the column block.
The right-side pass acts only on untouched terms, so all groups set aside are disjoint subsets of the original terms, each of size greater than \(B\).
They give at most \(O(mP^{1+\delta}\log^2 P/B)\) individual terms.
The remaining multiplicity for a fixed position and edge on either side is at most \(2B\) across both exponents.
The \(2B\) copies may be assigned independently on the two sides and reused for other edges.
This gives \(O(mP^\delta B\log^2 P)\) positions per side and the single-use condition without increasing any original use count.

### Source checks

I rechecked the mathematical inputs above directly.
For the routing attribution I used [R424's check](Yin_R_A0424_v1.md#source-coverage) of Leiserson's Lecture 17, §3, Theorem 4.
For the Vandermonde product see [the identification in R690](Yin_R_A0690_v1.md#reused-evidence-and-source-completeness).
The determinant of the three directions here also follows by subtracting the first column from the other two and factoring the two differences.
For Chinese remaindering I used [the statement checked in R614](Yin_R_A0614_v1.md#source-coverage-and-reuse) of [Hungerford, III.2.25, p. 131](../../literature/pdf/Hun74.pdf#page=157).
The ideals \(p\mathbb Z\) are pairwise comaximal and the coefficients \((Q/p)a_p\) already supply the requisite residue selectors.

The candidate left two classical constructions without explicit attribution.
I checked [Morris, Exercises 4.9 #4–5, p. 76](https://deductivepress.ca/IntroArithGrps-FINAL.pdf#page=92) for the two-domain criterion and exactly the displayed Sanov matrix pair.
For polynomial multiplication I checked [Nissim, Schwartz and Spiizer, SODA 2026, §2.3, p. 5244](https://epubs.siam.org/doi/pdf/10.1137/1.9781611978971.190#page=4) for the Toom–Cook construction.
Their block splitting, evaluation at \(2b-1\) points, multiplication, interpolation and substitution apply with evaluation pairs \((x,1)\) for distinct constants in \(\mathbb F_p\).
The inverse interpolation matrix then has entries in \(\mathbb F_p\).
These references identify the methods.
C786 proves the needed freeness, complexity, reversible realization and simultaneous lifts directly.
I found no unresolved external proof input and did not audit the general results of those sources or investigate priority.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0786_v1.md#statement) | All prime choices, sizes, original links, assignment quantifier, (1)–(4), coefficient and vector bounds. |
| [Finding](#finding) | [Sheets](../../claims/Yin_C_A0786_v1.md#permutations-of-the-sheets) | Free generators, modulus, polynomial group size, partial permutations and exact weighted sum. |
| [Finding](#finding) | [Links](../../claims/Yin_C_A0786_v1.md#triangles-and-links) | Simplicity, mixed-prime circuits, direction-zero identifications and both tip girths. |
| [Finding](#finding) | [Interpolation](../../claims/Yin_C_A0786_v1.md#interpolation-and-the-identity) | Line sums, simultaneous representatives, divisibility, signs and common diagonal in (8). |
| [Finding](#finding) | [Permutation differences](../../claims/Yin_C_A0786_v1.md#a-permutation-used-at-several-primes) | Partial paths, common differences, edge divisors, endpoint uses and (9)–(11). |
| [Finding](#finding) | [Shear](../../claims/Yin_C_A0786_v1.md#a-linear-change-of-coordinates-on-a-line) | Interpolation, convolution, recursion, depth, auxiliary positions and inverse-transpose support. |
| [Finding](#finding) | [Integer lifts](../../claims/Yin_C_A0786_v1.md#simultaneous-integer-lifts-of-the-layers) | Width, pairing within lines, routing, (13), telescoping and complementary final divisors. |
| [Finding](#finding) | [Counts](../../claims/Yin_C_A0786_v1.md#counts-and-repeated-uses-on-one-edge) | Both counts in (14), separate endpoints, two grouping passes, copies and both exponents. |
| [Finding](#finding) | [C608](../../claims/Yin_C_A0608_v1.md#primes-and-the-two-targets) | Prime supply for the dyadic interval with upper endpoint \(16P\). |
| [Finding](#finding) | [C480](../../claims/Yin_C_A0480_v1.md#the-same-target-at-many-primes) | Central binomial estimate used in C608. |
| [Finding](#finding) | [C482](../../claims/Yin_C_A0482_v1.md#permutations-and-the-number-of-steps) | Fixed switch layers, alternating colors and simultaneous recursion. |
| [Finding](#finding) | [C753](../../claims/Yin_C_A0753_v1.md#a-finite-set-of-lines-and-marks) | Prime-field interpolation with smaller grid and the strict degree bound. |
| [Finding](#finding) | [C754](../../claims/Yin_C_A0754_v1.md#the-euclidean-example) | Incidence girth for a subset of directions at a single prime and sheet. |
| [Finding](#finding) | [C782](../../claims/Yin_C_A0782_v1.md#integral-corrections-on-the-lines) | One-prime identity for comparison, including its exact integral grid columns. |
| [Finding](#finding) | [Hungerford III.2.25](../../literature/pdf/Hun74.pdf#page=157) | Statement for simultaneous integral lifts via R614, with the selectors verified directly. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Scope comparison only, without a Task completion finding. |

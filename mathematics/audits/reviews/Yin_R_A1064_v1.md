---
author: Yin
---
# Independent review of integral convolution circuits and deterministic signed recovery

## Finding

At 2026-12-21T15:54 UTC I independently checked both statements and their complete arguments for Yin.
I worked in a separate agent context and took no part in developing either proof.
I read the working files with Git blob IDs `75d77762e849e3d7c2456eaff5ec02f3dbd31599` for C1107 and `939451410e0cd677494d676ddb1fe99ee7e7a46c` for C1110.
I formed my findings from the mathematics and necessary inputs before consulting the two assessments or prior project reviews.
Both arguments establish their stated conclusions, including uniform scaling and batching at the indicated scopes.
This finding concerns the two claims only.

### Exact rational multiplication and source coverage

I checked the rational case of [DLSW26, arXiv v1](https://arxiv.org/pdf/2611.09716v1) against the cited source unit, following the proof from Section 2 through Theorem 6.3 on pp. 4–19.
Definitions 2.1 and 2.4 take the infimum of roots of exact ranks over the base field.
In Lemma 2.2 the coefficient of degree \(dN\) in the \(N\)-th power of (2.4) uses only \(\binom{dN+2}{2}\) restrictions over that field.
This overhead disappears on taking roots.
The padding in (2.5) and the restriction using \(a^{N_m}\ge R(\langle 2,2,2\rangle^{\otimes m})\) in Lemma 2.7 give asymptotic rank \(ab^\omega\) for \(a\) copies of the square tensor of size \(b\).

At \(\tau=\omega/3\), this rank bound controls the ratios in Definition 4.3.
I checked the common powers and the diagonal and matrix factors in Lemma 4.6 and the upper bound in Corollary 4.9.
In Lemmas 3.4–3.5 the weight \((i-h)^2\) separates the first spaces before the block permutations, so distinct permutations impose no conflicting maps on a shared space.
For a type of multiplicity \(Q\), the direct sum supplies \(Q\) copies and the extra matrix factor supplies \(Q^\tau\) at cost at most \(2Q\) copies.
The multinomial limit and entropy maximization in Lemmas 4.10–4.12 therefore yield superadditivity of the \(1/\tau\) power.
In Section 5 multiplication by \(x-y\) and evaluation on the diagonal respect the degree bounds, and the two reversals of the middle block in Lemma 5.5 leave the first factor unchanged.
The two secants on p. 19 give the ratio in (6.2), at least \((1+1/a)^{4/3}\).
Combining this growth with Corollary 4.9 and rational interpolation gives \(2a-1\ge a^{4\omega/9}\) for all \(a\), forcing \(\omega\le9/4\).
I accept this rational input without relying on the companion code or the small finite field estimates.

For the interpolation and Vandermonde attributions I reused [R738](Yin_R_A0738_v1.md#source-checks) on NSS26, §2.3, p. 5244 and [R690](Yin_R_A0690_v1.md#reused-evidence-and-source-completeness) on BD10, arXiv v1, p. 2.
I found no missing source support for the uses in either claim.
The determinant application in C482 and the earlier translation count in C787 provide context only.
I checked their stated roles without reassessing their determinant conclusions.

### C1107

The strict slack \(2.26>9/4\) gives a finite exact rank witness at some \(b=2^j\).
Enumerating rational triples of linear maps and testing on matrix units eventually finds one.
Each product keeps the left block before the right block, so the scalar identities apply recursively.
Clearing all three linear maps gives a positive factor \(d^3\) per depth, while the fixed leaf entries gain only \(O(\log P)\) bits.
With padded side \(s\) comparable to the smaller dimension \(m\), flattening gives at least \(b^2\) products per node.
Thus internal work fits the claimed logarithmic overhead, and \(\lceil M/m\rceil\) tiles divided by \(s\) columns yield (4), also for \(m=1\).

I checked the [interpolation and transpose rules](../../claims/Yin_C_A1103_v1.md#simultaneous-integer-operations) directly.
Fixed arity gives \(2b_0-1\) children, uniformly scaled by one positive Vandermonde determinant on interpolation at each depth.
Padding each axis uniformly keeps the loss within any fixed power allowance for polynomial lengths.
Linearity permits the inner component sum at each leaf.
For (1) the two bit matrix dimensions are at most \(O(H_0^{0.775})\), and \(0.775\cdot1.26=0.9765\).
Including doublings and recombination, \(O(1+lH_0^{-0.55})\) batches therefore give the stated bound after absorbing logarithms.
Folding output indices costs linear work.

In (5) expanding the three recurrences gives exactly the four indicated shifts in units \(L,L,L^2,L^4\).
The scalar truncation fits inside \(8H\), and every backward step adds at most \(H\).
Only the initial array discards negative total shifts.
The first bit split shares the shifted input over all tables.
In each coarsening step the residue \(e\) selects an input sequence and the bit \(f\) an output sequence, giving a square matrix of side \(u\) at each of \(O(H/u^2)\) shift positions up to the interpolation allowance.
For the final rectangular multiplication the respective dimension exponents are \(0.626\) and \(0.729\).

The scalar truncation error per coefficient is at most \(P^{O(1)}2^{-3H}\).
Each discarded term has a shift weight below one and digit product of magnitude at most \(2^{2L+L^2+L^4}\).
There are only polynomially many terms and the retained map is integral.
Hence the difference on the requested rows has the stated short integer coefficients.
The fixed intermediate boxes and the fact that only \(D_g\) changes \(y\) preserve dependence on the difference of the spatial indices, including after zeroing unrequested rows.
The correction therefore uses the claimed rectangular matrices, with a single leaf for \(k=0\).
The largest normalized exponent through the first three steps is \(0.968365\), followed by \(0.99176\) and \(0.986\) for the final multiplication and correction.
The stated allowances fit below \(1-10^{-5}\).

For (3a) unfolding enlarges the volume by a bounded factor and (4) applies with both dimensions \(m\).
The common batch size can be the largest required power of two.
Uniform depths and cross multiplication of the two branches use only fixed clearing integers to logarithmic powers.
Reversing the full circuit preserves the scalar and costs at most linear additional work in its gates and terminal counts, which fit all three bounds.

### C1110

The paired subset indicators differ by the indicator of the prescribed entry in each coordinate, even when one subset is empty.
The parity bijections give disjoint labels for different recoveries of one source.
In [C608](../../claims/Yin_C_A0608_v1.md#primes-and-the-two-targets), \(N=16m\) is dyadic.
The central binomial estimate in [C480](../../claims/Yin_C_A0480_v1.md#the-same-target-at-many-primes) leaves logarithmic prime weight at least \(N/2\) above \(\sqrt N\), while the dyadic upper bound through \(m\) is \(2m\log 2\).
Thus a prime \(p>m>K^2\) exists in the required interval.
The cube embeds injectively and each direction has at most \(m\) points per color.
Two distinct sources can share labels in at most one direction.
Three distinct directions have nonzero Vandermonde determinant, whereas repeated directions or repeated sources force a repeated intersection in any proposed six-cycle.

The [copy partition](../../claims/Yin_C_A0785_v1.md#grouping-positions-across-copies) works for the new parameters \(M,q\) independently of the earlier random recovery construction.
The two sums around a four- or six-cycle have absolute values below \(n\), so their vanishing modulo \(n\) gives integer equalities and Vandermonde independence excludes the cycle.
The opposite fixed copy coordinates give uniqueness of a common copy for a left and a right block.
The partial matching permits at most one recovery per block per line.
Distinct occurrences at one position use distinct opposite indices and hence disjoint recoveries in the same copy.
The [incidence argument](../../claims/Yin_C_A0785_v1.md#expansion-and-the-two-incidence-graphs) applies on both sides.
Inside one copy all intersections are original.
Two copies can share at most one block on a given side.
Two common labels for a pair of lines from different copies would give a four-cycle in that block.
Two lines in one copy meeting a third line from another copy at distinct labels would close a six-cycle in the recovery graph through the shared source of the first two lines.
For three copies, three different blocks would close a copy cycle.
Any repeated block contains all three copies, forcing all three intersections into it and giving a recovery cycle if they are distinct.
This verifies girth, matching and pair uniqueness.
The two signed recoveries multiply to (1), and the ordered product \(g_\mu^{-1}h_\lambda\) can be factored out for each assigned pair under the stated condition.

The geometric sum of the subset transform costs is \(O_u(KD)\) per block.
Repeated labels are free on selection and cost at most one addition per label in the transpose.
The label count over the blocks is \(O(TqK^2m^2D/M)\) per side.
On the right the block supplies \(s,b_s\), recovering the left box and color, while on the left \(t,a_t\) recover the right box and color.
Thus the data partition both label sets, with shift \((-sf(r_t),tf(r'_s))\) and coefficient independent of \(U,V\).
The common signed subset across copies is essential here.
The \(O(WK^2m^4D^2)\) padded matrices use C1107 (3a) at volume \(n^4\).
Since \(T=m^6 n^4\), the remaining factor is \(K^2m^{-0.74}=K^{-1.7}\).
Identical shapes give common scaling and batching independently of the signs or assignments.
The two translations are applied separately per column, so varying the group elements does not change the batched integer map.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1107 statement](../../claims/Yin_C_A1107_v1.md#statement) | All three estimates and transposes, including the four-axis use of (3a) in C1110, effectiveness, scale and batch size. |
| [Finding](#finding) | [C1107 argument](../../claims/Yin_C_A1107_v1.md#argument) | Entire proof including the rational formula, interpolation, digit shifts, integral correction and costs. |
| [Finding](#finding) | [DLSW26](../literature/DLSW26/Yin_U001.md#dlsw26-u001) | Rational proof of Theorem 6.3 in arXiv v1 and its implication for exact rank at exponent 2.26. |
| [Finding](#finding) | [C1103](../../claims/Yin_C_A1103_v1.md#decision-reviewed-short-factors) | Recursive integer interpolation, common multiplier and transpose rule. |
| [Finding](#finding) | [C482](../../claims/Yin_C_A0482_v1.md#statement) | Signed addition and left translation convention for both claims and the stated determinant application as context. |
| [Finding](#finding) | [C1110 statement](../../claims/Yin_C_A1110_v1.md#statement) | All graph and matching data, signs, group identities, effective cost, scaling and batching. |
| [Finding](#finding) | [C1110 argument](../../claims/Yin_C_A1110_v1.md#argument) | Entire proof from box recovery and color separation through the partition into cyclic convolutions and the total cost. |
| [Finding](#finding) | [C608](../../claims/Yin_C_A0608_v1.md#decision-reviewed-short-integral-lifts) | Prime supply for the dyadic endpoint \(16m\). |
| [Finding](#finding) | [C785](../../claims/Yin_C_A0785_v1.md#decision-reviewed-signed-recovery) | Two block partitions with degrees \(M,q\), intersection cases and transfer of girth to both graphs. |
| [Finding](#finding) | [C787](../../claims/Yin_C_A0787_v1.md#combining-the-two-incidence-constructions) | Position of the integer matrix between the two translations in the earlier construction. |

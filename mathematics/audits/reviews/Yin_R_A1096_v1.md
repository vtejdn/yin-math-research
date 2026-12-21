---
author: Yin
---
# Independent review of orders at valued parameters for tracial ranks

## Finding

At 2026-12-21T19:36 UTC I found that the [argument of C1145 v1](../../claims/Yin_C_A1145_v1.md#argument) establishes the entire [statement](../../claims/Yin_C_A1145_v1.md#statement), including independence of the representation and continuity for all complex polynomial tests.
I inspected Git blob c2cffbcc1a9b3866a3f2c31a0f021ae620fd0ac6 for Yin as a separate reviewing agent with no role in proof development or repair.
I received the fixed claim, the applicable rules and human scope, with access to the mathematical inputs.
I formed my findings before consulting the assessment tables and earlier project reviews and received no development discussion or author defense.
This finding concerns C1145 alone and makes no Task completion judgment.

### The central test and the regular realization

The relative inverse identity in C417 bounds its rank distance by three times the original distance, using only the support identities, adjoint invariance and the product bounds.
Thus it applies in the present finite tracial algebra and gives the rank-closed star-regular ring required by C1139.
The joint support \(p\) of the row is central since the support inverses of central elements commute with the ring.
The central affiliated coefficients commute also with one another's adjoints, so their bounded transforms generate an abelian von Neumann algebra.
In its measurable model the coefficients of the square vanish simultaneously precisely when the original scalar sum has square zero in \(L\).
Independence over \(\mathbb C\) makes that zero set the simultaneous zero set of the \(z_j\).
There are only finitely many coordinates in each comparison.
This verifies the square identities for every central sum satisfying the tests and hence the use of uniqueness in C1139.

In (8) the least possible dimension of \(W\) is positive since \(p_0=0\).
Fixing a nonzero vector of \(W\) ensures that \(V_i\cap W\) is proper on a set in the ultrafilter.
Each previously chosen proper intersection has limiting overlap zero by minimality and \(p_{V\cap W}=p_Vp_W\).
Finite intersection of the required large sets permits another choice whose projection adds more than \(c/4\) to the trace of the join, contradicting its bound by one.
This uses no condition on atoms of the center.

Each finite list of nonvanishing conditions on the transcendence basis symbols has a simultaneous real solution by applying the root bound to the product polynomial.
The resulting classes are algebraically independent over the constant complex field.
The relative algebraic closure of the field they generate over \(\mathbb C\) in the algebraically closed ultrapower is stable under conjugation and realizes \(L\), with no size restriction on the basis.
The rank quotient of the copies of \(E\) retains coordinatewise inner inverses and has proper involution since \(r(XX^*)=r(X)\).
For the kernel hyperplanes of the scalar representatives the hypothesis of (8) follows from independence in the ultrapower.
The rank deficit from \(r(p)\) is exactly the trace of the corresponding kernel cut.
Consequently this realization attains the upper bound, and the greatest extension of C1028 must attain it too.
Together with uniqueness this proves (7).

### Sections, central sums and changes of height

The residue field is algebraically closed by reduction of monic factorizations, and the lifting argument in C1144 starts with the prescribed copy of \(\mathbb C\).
Both maps to star-regular closures factor through surjections onto star-stable images, so JZ19, Proposition 6.1 applies even with a kernel.
For \(E\otimes k\to J\) the dense map in C1040 is the identity on \(J\).
The scalar algebra is \(A_t\) over the section of \(k\), and \((E\otimes k)\otimes_k A_t=E\otimes A_t\).
Thus C1136 with \(v/t\) fixes the rank on the larger ring and hence on the smaller one.
For \(R\to E\) the actual regular closure has dense image by definition.
The tensor comparisons over \(\mathbb C\) for \(k,A_t,K\) commute with pullback, and order reflection identifies the greatest ranks on the fields.
In particular (1) on \(R\) involves only the original matrix ranks and the scalar data.

For the lifted central sum the square identities give the rank of every positive power by comparison between successive powers of two.
A finite set of scalar lift errors of positive order generates a nilpotent ideal at any fixed height.
Modulo the new sum in the commutative central algebra the old sum is therefore nilpotent.
Its full supporting rank gives the lower bound in (2), and factoring through \(p\) gives the upper bound.
Conversely the tests on any section give (7) there, which proves the assertion for all sections.

In (9) finite dimension bounds the number of distinct orders, and the associated quotient at a value \(s\) embeds in the residue field after division by \(u_s\).
On \(p_s\) all lower coefficients vanish and the coefficients at \(s\) have joint support \(p_s\).
The divided sum thus has full corner rank by the same nilpotent comparison.
Adding the complementary identity gives a full rank multiplier, so the product bound and C1136 (4) yield \(r(p_s)(1-s/t)_+\), including zero for \(s\ge t\).
The cut ranks add by mutual factorization with the block diagonal.

The multiplier \(u_{t-a}\) kills the ambiguity of a lift from height \(a\) to \(t\), and its scalar rank is \(a/t\).
Centrality gives both product bounds after rescaling, and mutual factorization with the image idempotent over \(J\) gives the required restriction by C1136 (4).
Thus uniqueness gives the same compatibility as C1144 (6).

### Distribution, products and lattice

The product bounds with these multipliers give monotonicity and a Lipschitz bound by the smaller matrix dimension.
The triangular comparison of C1144 with diagonal \(u_cY,u_cY\) and upper right block \(Y\) reduces to the two endpoint blocks \(Y,-u_c^2Y\), giving convexity including at zero.
The right derivative specifies the distribution on finite intervals, and the column count fixes the remaining mass at infinity.
For small heights all finitely many scalar coefficients agree with their residue lifts.
At large heights the ratios \(F_X(t)/t\) increase to a limit that preserves the rank axioms and gives every nonzero scalar full rank.
Clearing denominators preserves this rank.
In (9) an invertible complex change of scalar basis preserves the joint support of the row, so the limiting sum of the cut weights gives exactly (7) over \(K\).
The normalized integrands increase to the indicator of the finite half-line, verifying both endpoints in (4).

For the second product inequality at height \(s+t\), the multipliers \(P=u_tI_n\) and \(J'=u_sI_n\) have zero product and ranks summing to \(n\).
The triangular comparison with dependent row \(J'[P\ \ Y]\) and the product lower bound give \(\rho([P\ \ Y])-\rho(P)=\rho(J'Y)\).
The second block elimination in C1144 then bounds \(\rho(XY)\) by \(\rho(XP)+\rho(J'Y)\), assigning \(s\) to \(X\) and \(t\) to \(Y\).
Continuity includes zero heights.
The first inequality is the product lower bound at a single height.
For square matrices these inequalities squeeze the sum of the truncated moments at \(t\) between the product moments truncated at \(t\) and \(2t\).
Monotone convergence includes infinite first moments.

C1040 (3) and closedness of the discrete lattice transfer the rank condition to \(E\), and ultralimits transfer it to \(J\).
Faithfulness there forces the splitting into simple right summands to stop after at most \(h\) pieces.
For any field of definition \(F\), compatible sections of its residue field \(l\) and of \(k\) in the completions can start with \(\mathbb C\), since the algebraic residue extensions are separable.
Approximation preserves finite truncations and the value group.
In each division block \(D\) the least coefficient value in an \(l\)-independent expansion is multiplicative because the scaled residues have nonzero product in \(D\).
The inverse by geometric series in the completion and both integral pivot operations of C1144 thus apply.
The map on integral elements to \(D\otimes_k A_t\) respects \(l\) by the choice of sections, so the pivot operations remain invertible after reduction.
Each finite pivot contributes at a value in \(v(F^\times)\), and a missing pivot contributes at infinity.
With primitive weights \(w_j\) in blocks of sizes \(d_j\), \(h w_j\) is integral and \(\sum_j d_jw_j=1\).
This gives exactly \(nh\) contributions of weight \(1/h\) with repetitions.

### Varying the parameters

The infinite-value ideal of the semivaluation is prime, and the induced valued fraction field contains the original complex scalars.
The least minimizing exponent in the group algebra of the additive reals prevents cancellation in a product.
Extension to an algebraic closure therefore realizes the tests with full real value group.
For two realizations, conjugacy identifies the valued algebraic closures over the fraction field.
The rational basis construction of C1144 then gives distinct value cosets for distinct monomials, so the common enlargement has unchanged residue field and a section over \(\mathbb C\).
This field suffices for (1) since the argument uses algebraic closedness of its residue field and the section.
Residue independence in (2) survives extension, giving equality on restriction.

The ultrafilter test accommodates the uncountable set of complex polynomials.
The finite lower bound on limiting orders passes to a root of a lifted monic polynomial, giving algebraic closedness in the quotient by infinite orders.
The constant complex field embeds, and representatives of any prescribed real order exist at every index.
The scalar kernel at height \(t\) has limiting rank zero.
A common multiplier clearing finitely many negative orders tending to zero has limiting rank one, so passing to the quotient and localizing preserves the rank of every matrix.

After clearing, a nonzero fixed complex vector gives a scalar combination of limiting order zero by residue independence.
Thus (8) applies at every fixed \(0<\epsilon<t\).
In a basis of the span of the representatives adapted to value, vanishing of the coordinates below \(\epsilon\) is precisely membership in \(V_i\), even with relations among the representatives.
The corresponding low-order cuts of (9) have total weight \(r(p)-r(p_{V_i})\) and each scalar factor is at least \(1-\epsilon/t\).
Taking the ultralimit first and then decreasing \(\epsilon\) proves (2) for the limit.
Uniqueness gives convergence of the integrals of \((t-s)_+\) at every \(t>0\), and piecewise linear interpolation with constant tails plus the fixed mass gives weak convergence.

### One variable and comparison with earlier results

For \(u^q=w\) at height \(j/q\), the powers \(1,u,\ldots,u^{j-1}\) have distinct values below the cutoff and \(u^j\) vanishes.
In the grid argument of C1137 the full truncated ring has multiplication space of dimension \(j\) and spacing \(1/j\) in the normalized valuation.
The two bounds of C1136 (3) therefore coincide at the multiplication rank divided by \(j\).
Writing \(j=mq+c\) with \(0\le c<q\) and grouping by exponent modulo \(q\) gives \(q-c\) blocks of length \(m\) and \(c\) of length \(m+1\), including empty blocks if \(j<q\).
Multiplication by \(j/q\) gives the stated interpolation.
The left derivative counts exactly \([0,m)\), and the absence of slope changes between integers excludes all other finite orders.

For the pencil the recursion identifies the kernel with \(\ker A^m\) by the last coordinate, with the displayed inverse on affiliated columns.
The nullity is \(n-r(A^m)\), so successive differences of the triangular ranks give (6), including \(m=1\) with \(r(I_n)=n\).
The tails decrease to zero and their sum telescopes to \(n-\lim_m r(A^m)\).
In general the increments in C1046 now measure the finite initial intervals and converge to the finite mass.
For a full polynomial matrix the nullity at the linear place zero in C1052 is \(mn-a_m\) for size \(n\), whose limit is the first moment by (3).
For the pencil this agrees with the local divisor regardless of the harmless overall sign.
C1078 supplies the exact observation as a rank difference, giving the original matrix rank at empty background.

### Evidence and limits

I checked the cited arguments at these uses and compared the applicable independent findings [R359](Yin_R_A0359_v1.md#rank-filtrations), [R987](Yin_R_A0987_v1.md#finding), [R999](Yin_R_A0999_v1.md#finding), [R1005](Yin_R_A1005_v1.md#finding), [R1011](Yin_R_A1011_v1.md#finding), [R1035](Yin_R_A1035_v1.md#finding), [R1087](Yin_R_A1087_v1.md#finding), [R1089](Yin_R_A1089_v1.md#finding), [R1090](Yin_R_A1090_v1.md#finding) and [R1095](Yin_R_A1095_v1.md#finding).
For the last five, restoring the initial selector and omitting the later decision in memory reproduced the recorded Claim hashes.
I used the [AP18 source notes](../literature/AP18/readme.md#central-spectral-variables) for the bounded transforms, commutative model and affiliated operations, and [R987](Yin_R_A0987_v1.md#source-coverage) for the transcendence basis and algebraic closure facts.
For the simple module decomposition I reused [R776](Yin_R_A0776_v1.md#source-scope) on Hungerford IX.1.10 and IX.3.3.
I checked the uses against the [JZ19 inspection](../literature/JZ19/Yin_U001.md#epic-rank-linearization) of Proposition 6.1 on pp. 491–492 and the [Tem19 record](../literature/Tem19/readme.md#yin) for Theorem 1.8.2 and Corollary 1.8.4 on p. 20, as checked in [R1095](Yin_R_A1095_v1.md#evidence-and-limits).
The latter applies to the real absolute value \(\exp(-v)\) and a normal algebraic extension of a possibly incomplete field.
I found no unresolved source issue at these uses and did not re-audit the original external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1145_v1.md#statement) | All hypotheses and assertions of (1)–(6), products, lattice locations, representation independence and continuity. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1145_v1.md#argument) | Whole proof including (7)–(9), the transfers from C1144 and the one-variable calculation. |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#operations-and-limits) | Relative inverse continuity and preservation of regularity in the tracial rank closure. |
| [Finding](#finding) | [C1028](../../claims/Yin_C_A1028_v1.md#decision-reviewed-maximal-extension) | Greatest extension over the algebraically closed complex base, on both coefficient algebras. |
| [Finding](#finding) | [C1139](../../claims/Yin_C_A1139_v1.md#decision-reviewed-central-rows) | Uniqueness from central element values after verifying the square identities. |
| [Finding](#finding) | [JZ19](../literature/JZ19/Yin_U001.md#epic-rank-linearization) | Proposition 6.1 for the two star-regular closures of the images. |
| [Finding](#finding) | [C1040](../../claims/Yin_C_A1040_v1.md#decision-reviewed-base-change) | Order and restriction through epic and dense maps, tensor factors, and the discrete additive rank group. |
| [Finding](#finding) | [C1136](../../claims/Yin_C_A1136_v1.md#decision-reviewed-valuation-product) | Product rank for regular coefficients over a section, scalar times idempotent and grid bounds. |
| [Finding](#finding) | [C1144](../../claims/Yin_C_A1144_v1.md#decision-reviewed-valued-orders) | Sections, height comparison, convexity, distribution, products, valued division blocks, field realization, comparison and limiting field. |
| [Finding](#finding) | [C1137](../../claims/Yin_C_A1137_v1.md#the-ring-of-moving-scalars) | Finite grid multiplication rank and scalar quotient and localization argument. |
| [Finding](#finding) | [C1078](../../claims/Yin_C_A1078_v1.md#definition) | Exact observation by rank gain with empty background giving the rank itself. |
| [Finding](#finding) | [C1046](../../claims/Yin_C_A1046_v1.md#statement) | Comparison with increasing triangular increments and their limit on polynomials. |
| [Finding](#finding) | [C1052](../../claims/Yin_C_A1052_v1.md#local-orders) | Comparison with nullities at the linear place zero and the local pencil multiplicity. |

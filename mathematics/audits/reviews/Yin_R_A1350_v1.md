---
author: Yin
---
# Independent review of the logarithmic tail with a prescribed finite central subgroup

## Finding

At 2026-12-23T10:19 UTC I independently checked both assertions and the abelian variant of [C1394 v1 through its initial decision](../../claims/Yin_C_A1394_v1.md#decision-initial), dated 2026-12-23T10:17 UTC.
I was the reviewing agent in a separate context and took no part in developing the proof.
I received the fixed proposal, access to the mathematical inputs at their invoked scopes and the governing rules.
I saw no development discussion, author defenses or previous findings on this proposal.

The full conditional argument passes.
In particular, the construction with a recursively presented group and unknown fractional dimension supports the punctured estimate even if the final matrix has a kernel.
The construction using actual inverses gives injectivity, and preserves recursive presentability under the extra computability hypothesis.
Neither assertion supplies a rank counterexample.

### The common character summands

The quotient in C794 is a subgroup of the original torsion-free quotient, so its finite subgroup denominator is one.
The replacement group has a central cyclic subgroup of order \(k\) and retains a lattice violation, including in the finitely presented case.
Subtracting rank from the input dimension converts the violation to one for nullity.
Since the full trace is the average of the normalized character traces, at least one summand has nonintegral nullity.
C793 applies also when that summand is given directly for an arbitrary finite abelian \(C\).
The sum of the orbit projections is rational, and the integral matrix and row in (2) impose the same fractional dimension and injectivity condition on every selected character.
This includes the trivial character and \(k=1\).

On each such summand the product section of the central product gives the tensor trace, while a reduced alternating product of centered terms in an amalgam has no support in \(C\).
Thus the free and commuting constructions have their respective required laws.
New free letters give the pulled back multiplier of C780 because the quotient retracts onto the old quotient and the extension retains \(C\) unchanged.
Permuting sites preserves the central identification.
Nonzero shift height excludes support in \(C\), which also verifies the trace used for the random intervals.

### The two half projections

In the first Schur elimination the Gram pivot is injective by (2).
The scalar complement is a positive contraction of nullity \(\beta\), so positivity and the product trace make the nullity of the independent sum \(\delta=\beta^h\).
In C248 an interval with \(l\) open edges contributes four free endpoint variables and an extra coordinate precisely when \(l\notin\Lambda\), including \(l=0\).
Summing the origin positions gives the block trace with weight \(\delta^2(1-\delta)^l\), hence (3).
The digit choices cover \((0,1-\delta)\cup(\delta,1)=(0,1)\), with discarded remainder bounded by \((1-\delta)^l\) after \(l\) choices.
The strict tests are effective for computable \(\beta\), and the finite support multiplication in \(L_\Lambda\) then decides its word problem.

Both applications of C780 have \(3(p-e)=3/2>1\) in its notation.
The first adjoint estimate gives surjectivity onto \(q\) coordinates and the second gives injectivity on the remaining kernel.
For the resulting scalar \(a\) and a free copy \(b\), freeness makes the kernels of \(a^2\) and \(b\) intersect trivially.
The complement \(1-a(a^2+b)^{-1}a\) fixes \(\ker a\) and has its dimension by elimination, so it is exactly the half projection.
Only the resulting weights and operators used in the interval calculation need boundedness.
Individual affiliated inverses may be unbounded.

In the other construction the range of \(Y(1-A^\dagger A)\) has dimension \(\beta\) by injectivity on \(\ker A\).
The largest product trace tends to zero, so a fixed finite number of factors suffices.
For each product of trace \(t_i\), the two endpoint masses in C429 give the transition density \(t_i^2\sum_{l\ge0}(1-2t_i)^l=t_i/2\).
Summing over the partition gives \(1/2\) without independence between the outputs.
The final row and range projection require no decision procedure for the dimension.

### The integral systems and the simulation

The common rational cut permits extension by the identity off the cut at every actual inversion and at the final square output.
The Schur construction of C347 uses no soficity at this step.
For a possibly unbounded complement \(T=D-HL^{-1}F\), the [affiliated graph argument in C491](../../claims/Yin_C_A0491_v1.md#comparison-of-the-positive-singular-values) extends the bounded-complement estimate of C448.
Indeed with \(P=\mathbf1_{[0,u]}(|T|)\) the column \((P,-L^{-1}FP)^{\mathsf T}\) has right support \(P\) and output \((TP,0)^{\mathsf T}\).
The norm bound by \(u\) times the column norm passes to the closed image, and elimination gives equal nullities.
For C1093 the same auxiliary kernel contributes to the graph over \(P\) and to the graph over \(\ker T\).
Subtracting cancels it, proving (4) on each summand in both cases.
The regular realization need not preserve injectivity.

The two zero-trace reflections have Haar product, giving the sine law and the cutoff loss at most \(d/(16d)\).
In both list extensions the projection to the free factor detects the lifted list word even modulo \(C\), and each label commutes with the fixed subgroup.
Thus the edge groups embed in the base, and the induced maps between their quotients by \(C\) remain injective.
The time and marker factors remain independent of the evaluated data.
The degree characters preserve every central cut, so the countability argument for nonzero eigenprojections gives the global inverses even outside the marker space.
On a sector with \(r>1\) marks in period \(b\), the \(r\)-th power of the return map corrected by \(V^{-b}\) is \(V^{b(1-r)}\), with no fixed vector.
This verifies the [first-return test](../../claims/Yin_C_A0735_v1.md#one-position-per-period) at both stages, the second inside the first corner.

The remaining stack has identity on shorter orbits and a nilpotent correction to the lower identity on full orbits.
Its starting complement is injective by the full affiliated similarity, the infinite order of the auxiliary circle generator and injectivity of the padded input.
On the cutoff the lift has a contractive coordinate inverse, and the norm of the output is at most \((16d)^d u\) times the norm of the lifted input.
The address, time and marker fractions of C1114 give (5) after squaring the threshold.
Its searched inputs have \(d=O((\log P)^2)\), so \(2d\log(16d)=o(P)\) and \(n/N_X\ge P^{-1+9\eta}\) gives (6).
The search is independent of the bit presentation.
Enumerating relators and then their consequences on the fixed marking suffices for uniform recursive presentations.

### Embeddings and the lower tail

In \(V(Q)\) the projected conjugates freely generate on both sides, and substitution of \(a=y^{-1}xy\) recovers every \(h_i\), including the central generators.
The quotient retractions of C447 imply that the neighbors freely generate modulo \(C\) on each side of the interval amalgamation.
Their lifts therefore generate a free subgroup meeting \(C\) trivially, so both sides contain the required direct product.
Normal form embeds the pair groups with the same central subgroup \(C\), and the interval quotients and their shifted union remain torsion-free.
The shift places the second letter at \(2j+1\) as required.

The triangular word equations preserve nullities and the punctured lower bound.
In C448 the endpoint column determines both propagated columns, with squared norm factor \(2(j+1)\), even for an isolated site.
The disjoint boundary outputs give (7) with probability \(2^{-j-2}\) per interval start, followed by the trace factor \(1/k\).
At the first admissible scale \(P_j\asymp t\), its weight costs \(P_j^{-\eta}\) up to a constant.
The resulting exponent \(-1+8\eta\) leaves \(7\eta\) to absorb the logarithmic loss.
Integration gives divergence with zero omitted.
The circle factor preserves a Gram representation and injectivity when present.
Faithfulness gives mass arbitrarily close to the positive norm of \(W\), so the scaled circle laws cover the full positive interval up to Lebesgue null sets.
Only the original kernel can contribute an atom at zero.

The finite presentation argument of C780 applies to the resulting finitely generated recursively presented group.
The first edge coordinates still embed after killing \(C\), and the two conjugacy lists force the old relators as in [C746](../../claims/Yin_C_A0746_v1.md#reaching-finite-generation-and-finite-presentation).
The final finite pair construction preserves finite presentation and all spectral measures.
Every finite subgroup maps trivially to the quotient, so the denominator is exactly \(k\).

### Sources and limits

I found no missing source at the invoked scope.
I used the cited project results at their specified interfaces, including the [free intersection formula](../literature/CK14/Yin_U001.md#ck14-u001), [normal forms](../../claims/Yin_C_A0377_v3.md#normal-form-source) and [embedding input](../../claims/Yin_C_A0746_v1.md#sources-and-scope) at their recorded source scopes.
I checked the uses of the effective small spaces and the corresponding [Schur identity](../../claims/Yin_C_A1108_v1.md#the-integral-matrix-to-be-computed) without reauditing the entire circuit cost proof or the original external proofs.
This finding concerns the implication in C1394 and makes no Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1394 statement](../../claims/Yin_C_A1394_v1.md#statement) | Both classes, prescribed abelian variant, rank implications, injectivity conditions, tail, logarithmic integral and spectral type. |
| [Finding](#finding) | [C1394 argument](../../claims/Yin_C_A1394_v1.md#argument) | Whole argument through (7), the circle factor and the final embeddings. |
| [Finding](#finding) | [C794](../../claims/Yin_C_A0794_v1.md#decision-reviewed-normal-kernel) | Cyclic replacement, quotient and finite presentation. |
| [Finding](#finding) | [C793](../../claims/Yin_C_A0793_v1.md#decision-reviewed-central-integral) | Orbit projection, normalized traces, common fractional dimensions and integral row. |
| [Finding](#finding) | [C780](../../claims/Yin_C_A0780_v1.md#decision-reviewed-small-nullities) | Twisted comparison, central products, shift and finite presentation with central subgroup retained. |
| [Finding](#finding) | [C248 v2](../../claims/Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) | Weighted intervals, auxiliary group, scalar complement and exact projection. |
| [Finding](#finding) | [C124](../../claims/Yin_C_A0124_v1.md#free-conjugates-and-sums-of-positive-operators) | Free kernel intersections and invertibility at complementary rank. |
| [Finding](#finding) | [C429](../../claims/Yin_C_A0429_v1.md#decision-reviewed-recovery-in-overgroups) | Endpoint masses and halving for each product projection. |
| [Finding](#finding) | [C1093](../../claims/Yin_C_A1093_v1.md#decision-reviewed-universal-tails) | Regular half projection and cancellation of the auxiliary kernel. |
| [Finding](#finding) | [C347 v3](../../claims/Yin_C_A0347_v3.md#an-actual-linear-system-and-its-spectral-comparison) | Rational systems with actual affiliated pivots. |
| [Finding](#finding) | [C448](../../claims/Yin_C_A0448_v1.md#decision-reviewed-injective-determinants) | Graph comparison and interval system including both endpoint equations. |
| [Finding](#finding) | [C491](../../claims/Yin_C_A0491_v1.md#decision-reviewed-torsion-free-circuit) | Similarity, cutoff, both lists, power expressions, time strings and unbounded graph estimate. |
| [Finding](#finding) | [C1114](../../claims/Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Effective inputs, return tests, injective stack, lifted estimate, scales and circle law. |
| [Finding](#finding) | [C447](../../claims/Yin_C_A0447_v1.md#decision-reviewed-rank-jumps) | Pair quotients, parity retractions, intervals, shift and fixed linearization. |

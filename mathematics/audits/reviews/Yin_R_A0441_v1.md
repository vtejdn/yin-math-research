---
author: Yin
---

# Independent review of uniformity in complex coefficients and bounds on large rank drops

## Finding

At 2026-12-13T21:46 UTC I concluded for Yin that the complete [argument](../../claims/Yin_C_A0498_v1.md#argument) establishes all four parts of the [statement](../../claims/Yin_C_A0498_v1.md#statement) and the concluding implication.
I inspected the [initial C498 v1 candidate](../../claims/Yin_C_A0498_v1.md#decision-initial) dated 2026-12-13T21:42 UTC with unfiltered Git blob hash `a865c27ba3f8ea6c0fa7260faa6d450fcf2adc98`.
I worked in a separate agent context and took no part in development or repair.
I received the candidate locator and hash, the review scope and instructions, without the development discussion, an author defense or a prior verdict on C498.
I formed my first findings from the candidate, the task contract and the mathematical inputs before consulting the reviews of those inputs.
I used those reviews at the unchanged scopes specified below.

The radius in part 1 compares the same complex specialization on both markings.
The determinant hypothesis in part 3 supplies an integer that can be fixed in an algorithm, without determining its numerical value.
In the torsion-free case this implication and its contrapositive retain the half projection hypothesis.
Neither individual determinant class nor its failure is established for either class in [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract).

### Transfer to all complex coefficients

Restriction to the marked subgroup preserves trace dimensions by decomposing left convolution over right cosets.
The normal subgroup conditions and the implications \(w^n=1\Rightarrow w=1\) for \(n\ge1\) in the torsion-free case are closed on membership bits.
Compactness therefore gives a uniform radius for each continuous integral nullity as in [R389](Yin_R_A0389_v1.md#rank-jumps).
Zero padding adds just the number of new input columns to nullity.
For degree \(d\ge1\), the \(d-1\) auxiliary vector equations prescribe a unique graph even when the leading coefficient vanishes at the chosen specialization.
The matrices still have integral polynomial dependence on the remaining parameters.

For \(l\ge2\) distinct parameters, interpolation of input vectors of degree at most \(l-2\) at \(l-1\) near-maximizers gives rank at least \((l-1)(k-\rho_J-\xi)\) for multiplication by the pencil.
There are enough such points by lower semicontinuity of rank for a norm-continuous bounded pencil, also seen by taking the supremum of the continuous rank approximations from the moments on a bounded neighborhood.
Evaluation of the output at the \(l\) given points bounds the same rank above by the sum of the \(l\) ranks.
Letting \(\xi\) decrease to zero gives (3), with the singleton case immediate.
This verification of the input from [R430](Yin_R_A0430_v1.md#transcendental-rank-finding) uses no arithmetic restriction.

Each added row in C248 v2 acts on a bounded matrix over the preceding group.
A nonzero column of the scalar support in its two-row argument gives a nonzero polynomial in the fresh cyclic generator and thus full row rank, also when the preceding group has torsion.
This checks the use of [R201 v2](Yin_R_A0201_v2.md#all-real-nullities), including nullity exactly one.
The first stack has \(bk\) inputs and \(bk+\ell\) outputs.
Its adjoint has nullity \(\eta_J+\ell\), so the second stack is square with nullity \(\eta_J\).
Taking the adjoint back retains the original polynomial entries and adds constant columns, as in [R439](Yin_R_A0439_v1.md#finding).

Put \(u=1/(16b)\).
The sampled minimum belongs to \([\rho_J,\rho_J+u]\) since \(k/(16bk+1)<u\).
The minima on the two markings differ by at most \(u\), so the one-sided errors give \(|\rho_U-\rho_V|\le2u\).
The integer \(\ell\) chosen from \(U\) satisfies \(1<\ell-b\rho_U\le2\), hence \(1/2<\ell-b\rho_V\le3\).
Every active point consumes more than \(1/(2b)\) in (3).
The union of the two exceptional sets has at most \(4bk\) points, leaving a common \(a\).
Full support on both sides follows from zero nullity of each square \(B_J(a)\) by polar equivalence.

The tensor matrix before inversion is a word matrix polynomial in fewer parameters, even on the two copies of the same group with separately marked coordinates.
Free product reduction tests only concatenations of original letters of total length at most the initial length in each coordinate.
Thus agreement on the original radius suffices on all three products, which remain in the chosen class.
Left multiplication by the tensor inverse gives \(-T_J\otimes I+I\otimes T_K\).
In [R395](Yin_R_A0395_v1.md#tensor-differences) the two traces may be unnormalized and both operators affiliated.
The full kernel formula pairs the same eigenvalue in the two factors, with no conjugation.
Absolute convergence permits subtraction, giving
\[
  0\le \sum_{\lambda,j}(e_{\lambda,j}(U)-e_{\lambda,j}(V))^2
     \le 2u=1/(8b).
\]
For \(z\ne a\) the first increment at \((z-a)^{-1}\) equals \(\eta_J(z)\) by the factorization of \(B_J(z)\).
Thus \(|\eta_U(z)-\eta_V(z)|\le1\) there, and at \(a\) both excesses vanish.
The two residual terms \(\min(b\nu_J(z),\ell)\) differ by at most three, giving \(4/b\).
Taking the maximum over every listed pair \((\ell,a)\) removes any dependence of the radius on the unknown nullities or coefficients.
The recursion decreases the number of parameters, and positive rational errors suffice by taking a smaller one if needed.
Rank follows by subtracting nullity from the fixed input size.

### Large drops and effective radii

Within each realized word pattern the pointwise nullities and their infima each differ by less than \(\delta/4\).
The representative has excess at least \(\delta/2\) at every point contributed by that pattern, hence at most \(2k/\delta\) such points by (3).
Finiteness uses no effective choice of representatives.
The algebraic construction of C347 v3, also inspected in [R239](Yin_R_A0239_v1.md#bounded-outputs-through-arbitrary-actual-inverses), uses parallel equations for sums, an extra intermediate vector for products and the old output equation for an inverse.
Counting the two subsystems separately, sums add their auxiliary sizes and products add those sizes plus the intermediate dimension.
Inverting a square output of size \(j\) adds \(j\) auxiliary coordinates.
This gives a finite computable pencil even if a repeated subexpression is copied at every use.
Each actual inverse gives an invertible enlarged auxiliary block by Schur elimination.
Subtracting \(zI\) only in the final output preserves that block.
The kernel is the graph over \(\ker(Y-z)\), regardless of output boundedness or soficity.
The self-pairing in C453 bounds the sum of squared eigenspace dimensions by the finite tensor trace of the identity.
Consequently this pencil has infimum zero at every allowed marking.

For \(d=\max(1,\lceil\log_2 q\rceil)\), the size factor of C482 is \(O(q(d+1)^2(1+\log(d+1)))\), and that of C491 is \(q(d+1)^2(1+\log(d+1))^4\).
Both are dominated by a constant times \(H(q)\) in (6).
I checked the distinct hypotheses against [R424](Yin_R_A0424_v1.md#fixed-word-matrix-finding) and [R433](Yin_R_A0433_v1.md#finding).
In the torsion-free case C414 supplies the projection from failure of universal complex integrality, and conversely Schur realization adds an integer pivot rank to \(1/2\).
The unrestricted estimate needs no such assumption.

Summing signed translates one term at a time from zero costs at most \(p+k\) gates and \(\|W\|\le p\) even after coincidences of labels.
Monotonicity gives \(b_W(v)|\log v|\le L(W)\), hence \(b_W(v)\le\varepsilon/(4\log 2)\).
On the remaining positive spectrum the moment contributes at most \(k(1-v^2/D_0)^j\), tending to zero even with \(p=0\).
The kernel contributes exactly \(\nu(W)\).
The rational moment determined by words of length at most \(2j\) times the maximum word length therefore puts both nullities in the same interval of width \(\varepsilon\).
All searches use integer or rational comparisons with the fixed \(C\).
This yields the claimed radius without requiring a test for exact equality of complex coefficients.

### The polynomial system and the positive mass

The choice for a drop at \(\alpha\) gives \(\dim E\ge b\delta-2\ge2\).
The candidates for \(a\) are separated by three, so excluding the possible one within distance less than one still leaves an admissible point.
Then \(0<|\lambda|\le1\).
System (7) has \(h(N+1)(n+1)\) scalar inputs and the same number of outputs.
Its first equations impose \(x_{i,j+1}=Tx_{i,j}\), and the next equations impose \(x_{i+1,0}=Sx_{i,0}\).
The last block thus tests \(S^{N+1}x\) on the graph over \(x=x_{0,0}\).

On \(E\) the map \(S^N\) acts by the nonzero scalar \(P(\lambda)^N\).
It takes the preimage of \(E\) onto \(E\) with kernel \(\ker S^N\).
The inverse graph coordinate and the relative inverse identities of C453 give the projection \(\pi\) of trace \(\nu(S^N)+\dim E\).
For the coordinate extraction \(R:x\mapsto x_{N,0}\) on the whole array and the last-block inclusion \(I_{\rm last}\), the identity
\[
                 W_P\pi=P(\lambda) I_{\rm last}R\pi
\]
holds first on affiliated columns and then as an equality of bounded matrices.
Both coordinate maps have norm one.
The range of \(\pi\) meets the spectral space strictly above \(|P(\lambda)|\) trivially, so its projection onto the lower spectral space is injective there.
Subtracting the full zero mass leaves at least
\[
  \dim E-\big(\nu(S^{N+1})-\nu(S^N)\big)
  \ \ge\ \dim E-h/(2h+1)\ >\ 1/2 .
\]
Indeed the \(j\)-th kernel increment equals the dimension of \(S^{j-1}\ker S^j\), and these images decrease while the increments sum to at most \(h\).
This argument includes all other roots and arbitrary chain lengths.

### Circuit size, degree and height

The two sets of appended terms total at most \(2\ell h\), giving the bound \(M\) after adding the \(b\) copies of the original coefficients weighted by \(a\) and the slope.
The \(D\) copies use \(h(2h+1)D^2\) variables.
At each stage they cost at most \(D(D-1)(M+h)\) gates for the consecutive pairs, including the equations implementing the affiliated inverse.
The inputs to those equations are coordinates of the array, so evaluating an inverse as a circuit operation is unnecessary.

The signed digits fit in \(D=n+1\) places even at magnitude \(2^n\).
Expanding C488's seven products gives the ordinary four blocks with the fixed coefficients on the left.
Only five right block additions and eight recombination additions are needed per node, within the allowance of twenty.
The allowance for internal additions in the proof of (9) sums to \((20/3)(7^m-4^m)<7\cdot7^m\).
At a leaf the multiplier has magnitude at most \(2^m\), including either sign and zero within \(2m+2\) gates.
Horner evaluation and subtraction cost at most \(2D^2+D\) per coordinate per stage.
Adding these costs gives (9) since \(h\le r\).
This computes the actual direct sum even though intermediate gates combine inputs from distinct copies.

The left side of (10) is bounded below by an absolute positive multiple of \(8^m\) for \(m\ge6\).
For \(X=2+C+k+p+b\), (9) gives \(q_m=O(X^6(m+1)7^m)\).
Thus the right side is at most a polynomial in \(X\) times \((m+1)^7 7^m\).
Absorbing \((m+1)^7\) into a constant times \((8/7)^{m/2}\) gives success by \(m=O(1+\log X)\).
There are more than \(2^{n(n+1)}\) input polynomials and at most \(2^{2n^2/3}\) boxes.
Their diameter bound follows from \(n+1\le 2^n\) and the loss of at most one in the interval exponent.
For \(n\ge63\), \(2n+3\le n^2/12\).
Under distinctness the nonzero difference value therefore forces \(D L(W_P)\ge D\lfloor n^2/4\rfloor(\log 2)/2\), contradicting (6) by (10), monotonicity of \(H\) and the sum trace.

The powers \((z-a)^{n-j}\) are linearly independent and have coefficient sums \((1+a)^{n-j}\).
This proves nonvanishing and (12) for every listed polynomial, with a root at \(\alpha\) for the chosen collision.
The primitive minimal factor has measure at most the measure of the product and coefficient sum at most \(2^n\) times its measure by the root formula.
Taking logarithms therefore gives a polynomial bound uniform in the labels.
For number field data the multiplication matrices and denominator clearing are effective on the finite linear system.
Scalar extension splits this pencil over the embeddings with \(z\) unchanged.
Since each exceptional set is countable by (3), the sum attains all its separate minima simultaneously, so no drop can be lost under restriction of scalars.
Only the original summand uses the actual inverse condition.
There is no assertion of polynomial cost in the encoding of a rational expression or of equality of the list of roots with the attainable set.

### Consequences and source coverage

Failure of a stated necessary condition under the class assumptions contradicts individual determinant class.
I checked the exact supplement of C461 against [R403](Yin_R_A0403_v1.md#uniform-nullities).
For an input with \(N\) columns and nullity \(d\), the supplement contributes \(N-d\), and \(N\) fresh rows remove the entire kernel while retaining at least the original positive mass up to \(v\) for \(0<v\le1\) after taking the Gram matrix.
The resulting divergence survives restriction to the finitely generated support subgroup within the class.

For part 4 the determinant family on finite powers in C495 is uniformly effectively closed by the rational decreasing tests of C466 and the coordinatewise identity trace.
I checked this use against [R437](Yin_R_A0437_v1.md#finding) and [R440](Yin_R_A0440_v1.md#finding).
Every finite power of a sofic group is sofic by Cartesian products of the finite models, and [ES05, Theorem 5](../literature/ES05/Yin_U001.md#es05-u001) gives the bound with the kernel omitted.
The positive logarithmic part is at most \(k\log\max(1,p)\) on each power, so the common moment intervals now have computable widths without (6).
For each weak constraint, a strict violation eventually places such an interval entirely outside the permitted half-line.
The resulting forbidden patterns together with the family constraints describe the intersection exactly.
Finite Boolean inconsistency recognizes emptiness even for enumerated systems.
Dovetailing over systems would recognize nonhalting since every halting system has a sofic witness and in the opposite case at least one system has no witness in any group.
The diagonal contradiction in C495 suffices independently of its game reduction.

I found no missing substantive source input.
I reused the [source check of Strassen, §2, pp. 354–355](Yin_R_A0430_v1.md#source-coverage) for the seven products and [Luc22 U001](../literature/Luc22/Yin_U001.md#the-determinant-excludes-the-kernel) for Mahler measure including the leading coefficient.
For the affiliated and free projection arguments I used the recorded checks of [AP18, Theorem 7.2.8](../literature/Miy26/Yin_U004.md#miy26-u004) and [BBL21, Theorems 3.2 and 3.5](../literature/BBL21/Yin_U001.md#trace-calculation-in-the-preprint) within the scope of R395 and R201 v2.
I accepted established source inputs at their recorded statements and applicability without a new audit of the original proofs.
This finding concerns the fixed proof of C498 and makes no Task completion decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Initial decision](../../claims/Yin_C_A0498_v1.md#decision-initial) | Open candidate of 2026-12-13T21:42 UTC and the ten selected dependencies. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0498_v1.md#statement) | All four parts, both classes, common complex coefficients, actual inverses, effective bounds, halting quantifiers and concluding obstruction. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0498_v1.md#argument) | Whole proof through (1)–(12), including the two markings, product tests, graph and full kernel, signed gates, scalar restriction and final comparison. |
| [Finding](#finding) | [C447](../../claims/Yin_C_A0447_v1.md#word-tests-and-traces) | Compactness from membership bits with or without the torsion-free implications and the moment convention. |
| [Finding](#finding) | [C488](../../claims/Yin_C_A0488_v1.md#decision-reviewed-one-parameter) | Interpolation for bounded pencils, graph linearization, fixed left multipliers, seven products and measure bounds only. |
| [Finding](#finding) | [C497](../../claims/Yin_C_A0497_v1.md#cutting-out-a-finite-exceptional-set) | Square completion, constant added columns, actual unit and change of parameter. |
| [Finding](#finding) | [C248 v2](../../claims/Yin_C_A0248_v2.md#removing-one-dimension-and-passing-to-a-scalar) | Formula (8) on each preceding bounded matrix, including torsion and the endpoint. |
| [Finding](#finding) | [C453](../../claims/Yin_C_A0453_v1.md#decision-reviewed-tensor-differences) | Affiliated column modules, extensions, unnormalized tensor traces, countability and all kernel increments in (1). |
| [Finding](#finding) | [C347 v3](../../claims/Yin_C_A0347_v3.md#an-actual-linear-system-and-its-spectral-comparison) | Actual auxiliary systems and Schur elimination alone, independent of boundedness of the output and soficity. |
| [Finding](#finding) | [C482](../../claims/Yin_C_A0482_v1.md#decision-reviewed-fixed-template) | Circuit convention and unrestricted uniform logarithmic bound under individual determinant class. |
| [Finding](#finding) | [C491](../../claims/Yin_C_A0491_v1.md#decision-reviewed-torsion-free-circuit) | Half projection equivalence and part 2 with the projection in the torsion-free class. |
| [Finding](#finding) | [C461](../../claims/Yin_C_A0461_v1.md#decision-reviewed-uniform-nullities) | Exact supplement and conversion of individual divergence into an injective positive integral Gram witness in either class. |
| [Finding](#finding) | [C495](../../claims/Yin_C_A0495_v1.md#decision-reviewed-determinant-separation) | Determinant family on all finite powers, sofic inclusion, finite inconsistency and the diagonal contradiction. |

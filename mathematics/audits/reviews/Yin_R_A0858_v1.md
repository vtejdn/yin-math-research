---
author: Yin
---

# Discreteness for a fixed input and all polynomial approximants

## Finding

At 2026-12-20T08:13 UTC I independently reviewed the full statement and argument of [C901 v1](../../claims/Yin_C_A0901_v1.md#decision-initial) in its open revision dated 2026-12-20T08:09 UTC.
I was a separate agent outside proof development.
For this initial review I received the fixed claim, its named inputs and their necessary dependencies, the applicable rules and the scope of the requested check.
I checked the statement against the relevant Task contracts and the argument against the linked proofs and source evidence without proposer discussion, author defenses or prior findings on C901.
I find the proof complete at its stated scope.

**The common stage.**
In [C900, (1)](../../claims/Yin_C_A0900_v1.md#central-zero-sets-and-the-larger-ring) the base on \(e_i\le f\) is the entire compression of \(fR_k\).
The finite stages in [C899](../../claims/Yin_C_A0899_v1.md#finite-sets-of-coefficients) are actual division closures in the primitive corner.
Adjoining the matrix units gives the corresponding division closure in \(e_i U\), since a corner unit can be inverted after adjoining its complementary idempotent and a singular stage matrix has an annihilator there.
The compressed base and its center are stable under adjoints.
Adjoining the adjoints of finitely many field generators and \(e_i\sqrt{-1}\) therefore still gives one finitely generated field over \(e_i F_f\) and an adjoint-stable stage.
This argument works with algebraic matrix units even when they fail to respect adjoints.
Matrix regularity and the [kernel idempotent formula](../../claims/Yin_C_A0783_v1.md#translates-on-a-central-part) give the ambient orthogonal supports in that stage.
Its normalized rank denominator can be taken to be \(b_i=n_f h_{e_i}(K_0)\).
The product contains every \(g\in G\) and every scalar in \(\mathbb Q(\sqrt{-1})\), hence the whole algebra needed for approximation.

**Compression.**
In the expanded division-ring coordinates, the initial projection \(P\) of \(A\) has rank \(b_i r_i(A)\), and \(l\) columns supply \(l b_i\) coordinates.
This verifies the attainable minimum on each cut.
The polar partial isometry \(V_0\) need only be bounded in the ambient algebra.
Finitely supported vectors with coefficients in the indicated dense field approximate each column at the trace vector even for uncountable \(G\).
Since \(PV_0=V_0\), the squared error after projection tends to zero.
The kernel equality follows on affiliated columns from \(P=A^\dagger A\) and \(AP=A\).
On \(e_i\) the trace of the meet of the initial projection of \(V_0\) with the kernel of \(PV_j\) is at least the trace difference in the proof of (2) by the dimension formula, and at most the squared error by isometry on the meet.
A positive difference is at least \(\tau(e_i)/b_i\).
The minimum of these finitely many positive bounds suffices, even with irrational atom traces.
The adjoint argument gives the row version.

**Comparison and isolation.**
The [Schur recursion (13)–(19)](../../claims/Yin_C_A0012_v1.md#rational-expressions-and-explicit-polynomial-schur-realizations) at constant coefficients supplies an actual unit pivot for every finite matrix over \(D\).
Its normalized rank on every cut is the pivot size, which cancels between probability averages.
Testing on the atoms then gives coordinatewise comparison and equality.
In [C412's separation](../../claims/Yin_C_A0412_v1.md#from-comparison-to-a-strict-minimum), a positive vector in the closed cone would already yield a finite combination with all coordinates positive after discarding negative generators and perturbing the nonnegative coefficients to rationals.
Direct sums would give the missing witness.
The separating nonnegative functional therefore gives the forbidden probability comparison against the point mass at the chosen index.

For the converse, clearing normalized ranks makes each strict gap at least one.
Truncation and summation over the other witnesses give \(a\mathbf 1+\mathbf e_i\).
For \(a>0\) the row compression \(B=VA\) has full row rank, and \(B^*(BB^*)^{-1}B\) lies under the initial projection of \(A\).
Removing it subtracts exactly \(a\) on each cut, with zero projection used for \(a=0\).
Two scalar compressions preserve the remaining vector, so the positive products have disjoint full supports on their respective atoms and their sum is a unit.
This verifies [C412's isolation](../../claims/Yin_C_A0412_v1.md#isolating-the-summands-and-recovering-kernels) using (2) afresh at each input.
The single atom is the unit and requires no separation or subtraction.

For each positive cut rank of \(x\), clearing that rank alone makes \(W\) have full column rank on \(e_i\) and the same left support as \(A\) by inclusion and faithfulness.
Adding \((I-e_i)I_p\) to \(W^*W\) gives a unit on every cut.
Both Gram inversions use [C132](../../claims/Yin_C_A0132_v1.md#argument) only at the scalar elimination step, where leading Gram blocks are affiliated units and successive Schur complements are scalar units in \(D\).
Zero cuts contribute zero.
The diagonal supports sum to the left support, and complementation for \(x^*\) gives the kernel projection needed for relative inversion.
The ICC case follows from the scalar center of the group von Neumann algebra.

**Direct powers.**
Clearing rational coefficients preserves rank, and restriction to a coordinate of any power of finite denominator gives \(d_{\mathbb Q}(G)<\infty\).
For fixed \(m\), [C799, (5)](../../claims/Yin_C_A0799_v1.md#consequences-for-group-rings) applies to a nontrivial central projection over \(\mathbb Q\) on \(G^m\) by countability and torsion-freeness.
The [diagonal copies](../../claims/Yin_C_A0799_v1.md#diagonal-copies-and-the-denominator) and [elementary count](../../claims/Yin_C_A0799_v1.md#the-elementary-quadratic-bound) give \(\log_2 d_{\mathbb Q}(G^{m+n-1})\ge n^2-O(n^2/\log n)\) for every sufficiently large \(n\), including infinite denominators.
Since \(n/(m+n-1)\to1\), this contradicts (1) without the sharper conditional count or the nilpotence assumption in C799's later application.

The [finite length argument](../../claims/Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) now gives one simple block over \(\mathbb Q\).
In [C789, (3)](../../claims/Yin_C_A0789_v1.md#passing-to-the-smaller-center), [C96's common left clearing factor](../../claims/Yin_C_A0096_v1.md#alternation-in-actual-affiliated-rings) preserves complex linear independence and reduces nonvanishing to the alternating tensor of independent bounded vectors.
The determinant is central in the smaller regular ring on the power.
It would vanish on the product of the kernel projections of the scalar combination, of trace \(\tau(P)^m>0\).
Only the determinant's own proper kernel projection must lie in that ring, as it does by relative inversion.
This proves the required unit assertion and leaves one Boolean atom in C900, hence a directed union with the same unit.

**The finite-rank equation.**
I checked [C131 v1](../../claims/Yin_C_A0131_v1.md#argument) using the recorded [JZ19 Propositions 4.2 and 6.1](../literature/JZ19/Yin_U001.md#epic-rank-linearization) for the regular subring and its generation from the group algebra.
I accept those inputs at the recorded journal scope without a fresh source proof audit.
Balancing by the marked generators includes their inverses by telescoping.
[Common outer denominators and the finite-rank tensor identification](../../claims/Yin_C_F0068_v1.md#argument) work before any uniqueness assumption.
Taking the negative of the cleared tensors under that identification gives \(sP_e b-aP_e t\), and outer division after balancing reverses the construction.
This yields precisely the existential witnesses for each possibly unbounded input in [A0003, (1)](../../tasks/Yin_T_A0003_v3.md#contract) when the group is finitely generated and the proved equality applies.
There is no uniform size bound here, no conclusion under torsion-freeness alone and no completion assessment of [A0009](../../tasks/Yin_T_A0009_v1.md#contract).

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0901_v1.md#statement) | All four conditions, ICC consequence, strict integral growth test, directed union and commutator equivalence. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0901_v1.md#argument) | Whole argument including simultaneous compression, isolation, recovery of relative inverses and the direct powers deduction. |
| [Finding](#finding) | [C900](../../claims/Yin_C_A0900_v1.md#decision-reviewed-central-extension) | Center, finite stages on each atom, involution, normalized ranks and the single atom case. |
| [Finding](#finding) | [C412](../../claims/Yin_C_A0412_v1.md#decision-reviewed-comparison-of-block-ranks) | Compression, comparison and isolation with only the local rank gaps proved in C901. |
| [Finding](#finding) | [C132](../../claims/Yin_C_A0132_v1.md#argument) | Scalar elimination in positive affiliated unit matrices. |
| [Finding](#finding) | [C789](../../claims/Yin_C_A0789_v1.md#passing-to-the-smaller-center) | Alternation after independently obtaining simplicity over the smaller field. |
| [Finding](#finding) | [C799](../../claims/Yin_C_A0799_v1.md#decision-reviewed-resonance) | Unconditional implication (5) at any fixed power over the rational field. |
| [Finding](#finding) | [C131 v1](../../claims/Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Regular closure detected by the unrestricted equation for each affiliated input. |
| [Finding](#finding) | [A0003](../../tasks/Yin_T_A0003_v3.md#contract) | Equation (1), marking, sign, bounded witnesses and existential quantifiers only. |

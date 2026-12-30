---
author: Yin
---
# Independent review of tensor substitution and the rank supplied by the Brown laws

## Finding

At 2026-12-30T21:21 UTC an isolated agent for Yin reviewed the entire statement and argument of C2612 v1.
The reviewer had no part in development and received the mathematical texts identified below and the applicable rules, without prior findings on this claim, development discussions or author defenses.
I find a gap in the asserted mean of the weight for a purely atomic law.
The inequalities in (1), all three sufficient conditions for rank equality and the integral sign consequences survive this gap.
I cannot endorse the whole statement as written.

### The weight of a purely atomic law

The definition just before (1) gives exactly
\[
 k_i\int w_i\,d\mu_i
   = A_i+\mathbf 1_{\{M_i>0\}}(\beta_i-A_i).
\]
The atomic sum uses the masses before normalization, and the continuous contribution is absent when \(M_i=0\).
In this case the claimed identity requires \(A_i=\beta_i\) for every allowed height.
C2610 proves \(A_i\le\beta_i\), and its continuous inequality (3) then only says \(0\ge-(\beta_i-A_i)\deg q\).
Neither that inequality nor the argument in C2612 establishes the reverse bound.
This is an unresolved implication, with no counterexample to equality established here.
The bound \(\int w_i\,d\mu_i\le\beta_i/k_i\) suffices for the last inequality of (1) because \(w_i\ge0\) and \(0\le r\le\rho\).

### Integration and comparison of singular values

The separate sign assumptions imply determinant class after clearing rational denominators.
C516 therefore gives the positive logarithm required of each actual regular-closure input, and the HS07 ring property applies after tensor inclusion and finite amplification.
C1505 (6) bounds the positive Brown moments.
Summing on the outer matrix and normalizing each inner factor divides the product group trace by exactly \(\prod_i k_i\).

C2610 supplies equal masses on each conjugate orbit and the full scalar tests of C2609 for each normalized continuous component of positive mass.
For each product of these components and independent orbits, C2611 (2) uses the average of the actual ranks, including drops between tuples of conjugates and the cases of no atoms or no continuous coordinates.
The weights are constant almost everywhere on that product.
Polynomial growth bounds the integrated positive logarithms by a constant times \(1+\sum_i\log(1+|z_i|)\).
The summable weighted rank costs just checked thus control the sum of the negative parts as well.

The invariant corner potentials lift unchanged with normalized traces, so C1505 gives the lifted Brown projections and C1510 gives the product law by meets on rectangles.
For the simultaneous flags of C1510, the step approximants to a bounded coefficient \(V\) in the tensor product with the flag algebra converge in trace square norm.
Each \(d_m(Q_i)\) commutes with the matching approximant, and C1508 bounds its mass above \(R>1\) by \(J_1(Q_i)/\log R\) in the notation of that claim.
Hence both products with the approximation error tend to zero in measure.
This proves the required commutator assertion even for unbounded remainders.
Centrality of the normal coordinates modulo the ideal and commutativity of the original tuple give the remaining commutators, including those between remainders.

After square padding, finiteness allows the adjoint polar isometry of \(Y\) to extend to a unitary in the diagonal coefficient algebra.
Each expanded difference term has a factor \(Q_i I\) commuting modulo the amplified ideal with its cofactor and the remaining sum.
C1508 (2)–(3) therefore identify the Brown laws of \(VX\) and \(|Y|\).
C1505 (6) at exponent one and scale \(t\) gives (2) after restoring the outer trace.
The spectral boxes reduce \(Y\), so the bounded polynomial approximation in C1521 identifies the singular measures on each box.
Increasing exhaustion applies separately to the two logarithmic parts off zero and to the support trace.

The stated integrable majorant after division by \(\log(1/t)\) gives the rank inequality.
At an interior quantile the excess above threshold accounts for precisely the largest \(h\) units after including the required fraction of the tie.
At zero mass the positive excess vanishes as the threshold increases to infinity.
At full rank the expression integrates \(\log\max(s,t)\) on \(s>0\), decreasing to the omitted logarithm even if the negative part diverges.
Thus taking infima preserves the comparison and zero padding changes none of these quantities.

### Equality of ranks and scope

After fixing any tuple of atoms, the remaining independent atomless coordinates avoid polynomial zero sets by successive conditioning on a nonzero coefficient.
C1512 gives the scalar maximum almost surely and bounds every commuting substitution from above, also in a normalized invariant corner preserving the coefficient trace.
With no variables left the matrix is constant.
For injective \(X\), C2610 (2) ensures each chosen eigenspace is nonzero, since injectivity of a shift would force injectivity of all its powers.
Their tensor corner preserves injectivity and forces the maximum to equal the column count.
Adjunction conjugates the Brown laws and preserves scalar ranks, giving the dense image case.

Equality of the first two kernels stabilizes all powers, so C2610 (2) and maximality in C1505 identify each atomic projection with the eigenspace projection.
The finite partitions of C1510 give direct sums on affiliated columns, and the images lie in the corresponding separate output summands.
Their dimensions add without orthogonality, with each normalized rank weighted by its cell probability.
The cell maxima stabilize almost surely to the scalar rank as the lists exhaust the atoms, by the countably many choices of fixed atoms and continuous coordinates.
Bounded convergence gives the reverse rank inequality.
If \(r=\rho\) almost surely the universal upper bound of C1512 gives it directly.

For integral inputs C2610 gives \(\beta_i=0\), so negative omitted logarithm forces both excess rank and a strict increase from the first to the second kernel at some atom.
I read this consequence under the preceding integrality assumption.
For general regular-closure inputs the trivial groups, \(T_1=1/2\) and \(P(z)=z\) give negative logarithm at full rank with a normal input.
These conclusions cover the indicated substitutions only and leave the general and torsion-free questions of A0006 v2 open.

### Source scope

I checked the cited mathematical interfaces at the scopes below, including the distinction between the bounded argument of C1521 and its extension here.
The HS07 unit identifies the affiliated ring assertions in the author edition, pp. 3–7, specifically Propositions 2.5–2.6, with the finite trace and matrix conventions needed here.
I found no further source issue in the direct uses.
I relied on the specified source unit and project results without a fresh inspection of the original paper or an independent audit of their transitive proofs.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2612 statement](../../claims/Yin_C_A2612_v1.md#statement) | All hypotheses, weights, quantifiers, inequalities, equality cases and consequences, with the purely atomic gap above. |
| [Finding](#finding) | [C2612 argument](../../claims/Yin_C_A2612_v1.md#argument) | Whole argument including unbounded comparison, integration, corners and limiting cases. |
| [Finding](#finding) | [C516](../../claims/Yin_C_A0516_v1.md#regular-closure-and-scalar-extension) | Positive logarithms of regular-closure matrices. |
| [Finding](#finding) | [HS07 U001](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Ring operations and finite matrix amplification. |
| [Finding](#finding) | [C2609](../../claims/Yin_C_A2609_v1.md#statement) | Scalar tests for continuous laws used through C2611. |
| [Finding](#finding) | [C2610](../../claims/Yin_C_A2610_v1.md#statement) | Trajectory cost, atomic masses, generalized kernels, continuous tests and integral specialization. |
| [Finding](#finding) | [C2611](../../claims/Yin_C_A2611_v1.md#statement) | Formula (2) with independent orbits and the actual average rank. |
| [Finding](#finding) | [C1505](../../claims/Yin_C_A1505_v1.md#statement) | Invariant splitting and maximality of atomic projections. |
| [Finding](#finding) | [C1505 (6)](../../claims/Yin_C_A1505_v1.md#a-decreasing-determinant-increment) | Positive Brown logarithm bounded by the singular logarithm. |
| [Finding](#finding) | [C1508](../../claims/Yin_C_A1508_v1.md#statement) | Diagonal bounds, amplified ideal and removal of remainder products. |
| [Finding](#finding) | [C1508 products](../../claims/Yin_C_A1508_v1.md#passing-to-an-ideal) | Two orders of multiplication in measure. |
| [Finding](#finding) | [C1510](../../claims/Yin_C_A1510_v1.md#statement) | Joint law and simultaneous flags. |
| [Finding](#finding) | [C1510 partitions](../../claims/Yin_C_A1510_v1.md#commuting-decompositions-of-the-right-module) | Invariant algebraic direct sums. |
| [Finding](#finding) | [C1512](../../claims/Yin_C_A1512_v1.md#statement) | Scalar generic rank and upper bound for commuting substitutions. |
| [Finding](#finding) | [C1521](../../claims/Yin_C_A1521_v1.md#coefficients-in-a-separate-algebra) | Bounded polar comparison and spectral approximation. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Omitted-zero normalization and limits of this partial result. |

---
author: Yin
---
# The complex-coefficient Atiyah conjecture for torsion-free groups

## Contract

### Original question

Let \(G\) be any torsion-free discrete group, let \(\lambda_G\) be its left regular representation on \(\ell^2(G)\), and let \(\mathcal N(G)=\lambda_G(G)''\) have canonical trace \(\tau_G(T)=\langle T\delta_e,\delta_e\rangle\).
For \(m,n\geq 1\) and \(A\in M_{m,n}(\mathbb C G)\), let \(\lambda_G(A)\colon\ell^2(G)^n\to\ell^2(G)^m\) act by entrywise left convolution.
Let \(p_A\in M_n(\mathcal N(G))\) be the orthogonal projection onto its kernel.
The question is whether every such \(G\) and \(A\) satisfy
\[
\dim_{\mathcal N(G)}\ker\lambda_G(A)
  =(\operatorname{Tr}_n\otimes\tau_G)(p_A)\in\mathbb Z_{\geq 0}.
\]
Here \(\operatorname{Tr}_n(I_n)=n\).

### Reduction to finitely generated groups

The union of the supports of the entries of \(A\) generates a finitely generated torsion-free subgroup \(H\leq G\).
Left convolution by \(A\) on each right coset \(Ht\) is a copy of the operator over \(H\).
The trace is evaluated at the identity in the coset \(H\), so the kernel dimensions over \(H\) and \(G\) agree.

### Completion criteria

Resolve the question by a proof for all the stated groups and matrices, or exhibit a torsion-free group and a finite matrix over its complex group ring whose kernel has provably nonintegral von Neumann dimension.
Completion requires a review covering the exact contract and the full proof or counterexample.

## Starting references

For torsion-free \(G\), the integrality statement is equivalent to the division closure of \(\mathbb C G\) in the algebra of operators affiliated to \(\mathcal N(G)\) being a skew field. [Lück and Linnell, Theorem 2.3(3)](https://arxiv.org/pdf/1602.06906v3#page=10)
Free groups give a known case over \(\mathbb C\). [Linnell's free-group case](../audits/literature/Lin00/Yin_U004.md#the-division-ring-and-free-field-assertions-are-separate)

## Research preparation

The [known-results synthesis](../ledger/Yin_L_A0001_v1.md) distinguishes published cases, the inspected 2026 preprint, source-reading limits and the remaining bridges.
The [research strategies](../strategies/index.md#task-yin_t_a0001) give the current mechanisms and their discriminating steps.
The [first investigation of route four](../ledger/Yin_L_A0002_v1.md) records direct torsion-free invertibility tests and the remaining rational-kernel obstruction.

### The common orbit equation

For [the ordinary rank-one boundary](../claims/Yin_C_A0157_v1.md#rank-one-commutator-sums-on-one-fixed-marking), [L131](../ledger/Yin_L_A0131_v1.md) uses torsion-freeness in the dimension of a pointwise product and gives an equation with one finite tensor per generator.
[L133](../ledger/Yin_L_A0133_v1.md) shows that the added free directions can force large tails even on a group with torsion admitting such a boundary.
The original finite tensor equation remains open.

### The trace at a single site

The weighted selection in [C1352](../claims/Yin_C_A1352_v1.md#decision-reviewed-weighted-translations) gives a positive trace-class contraction with trace equal to the group rank on every finitely generated group.
It need not be a projection, and the large weight can force exponential growth of the scalar cutoff error even on [the original marking of \(V_*\)](../claims/Yin_C_A1354_v1.md#decision-reviewed-universal-cutoff).
The [damped trace tests](../claims/Yin_C_A1353_v1.md#decision-reviewed-weighted-arrays) distinguish the boundary from zero, but geometric damping along a single infinite cyclic direction sends rank one to infinite rank.
A [correction by commutators](../claims/Yin_C_A1355_v1.md#decision-reviewed-local-correction) succeeds for those cutoff examples.
Obtaining it in general without assuming a basis of translates remains open.
See [S99](../strategies/Yin_S_A0099.md#next-discriminating-step-and-decision-conditions) and the independent checks [R1307](../audits/reviews/Yin_R_A1307_v1.md#finding), [R1308](../audits/reviews/Yin_R_A1308_v1.md#finding), [R1309](../audits/reviews/Yin_R_A1309_v1.md#finding) and [R1310](../audits/reviews/Yin_R_A1310_v1.md#finding).

### Extremality of the regular rank

[L147](../ledger/Yin_L_A0147_v1.md#from-a-single-positive-component-to-the-atomless-alternative) gives an equivalent universal test for extremality using one component of positive weight per group.
[L149](../ledger/Yin_L_A0149_v1.md) detects a prescribed central Fourier coefficient by fixed integral matrices on a direct power.
The vanishing of the nonidentity coefficients would leave scalar rank integrality open.

### The coefficient field

[L155](../ledger/Yin_L_A0155_v1.md) identifies the smallest field of definition of all polynomial rank sublevels on one group, without assuming integer ranks.
For an ICC group its algebraicity is equivalent to maximality of every rational pencil at all transcendental parameters.
[L156](../ledger/Yin_L_A0156_v1.md) gives integral tests of complex rank convergence preserving torsion-freeness.
For an ICC group [L157](../ledger/Yin_L_A0157_v1.md#the-canonical-rank-of-one-icc-group) classifies maximal complex lifts of the rational rank and bounds the change of a finite denominator under any number field extension.
[L159](../ledger/Yin_L_A0159_v1.md#comparing-two-free-copies) tests the entire coefficient orbit of a candidate rank on each countable subgroup by integral matrices with one extra free generator.
In the ICC case a mixed comparison with the canonical rank on a second factor tests actual equality.
[L160](../ledger/Yin_L_A0160_v1.md#what-the-two-kernels-see) recovers the differential span of the coefficient field by linear pencils on the original group.
Vanishing would transfer a given rank lattice from the algebraic numbers.
[L162](../ledger/Yin_L_A0162_v1.md) detects this obstruction in ordinary finite-rank cycles even though all are approximable by finite path sums in Hilbert–Schmidt norm.
The [exact boundary approximation](../ledger/Yin_L_A0162_v1.md#exact-boundary-equations) keeps every ordinary input and output rank on the original marking, with coefficients over the algebraic closure of the rank field.
The field and the smaller rank lattice remain to be determined.

### Universal deletion

[C2090 (1)–(8)](../claims/Yin_C_A2090_v1.md#decision-reviewed-universal-deletion) proves that the original question is equivalent to [complete deletion in A0003](Yin_T_A0003_v3.md#contract).
It suffices that on each finitely generated torsion-free group, every complex group-ring matrix rank have its negative modulo the integers realized on that same group.
One noninteger rank would yield a failure of this requirement on a possibly different finitely generated torsion-free group.
The equivalence also holds under simultaneous restriction to amenable groups.
The common assertion remains open.

### A response at a single translation

[The two walks of A0009](Yin_T_A0009_v4.md#decision-reviewed-marked-walks) reduce the full question to [a finite implication](../claims/Yin_C_A2258_v1.md#equivalent-assertions) on sparse signed matrices over a pair.
In [C2269](../claims/Yin_C_A2269_v1.md#estimates-and-two-scopes) it is equivalent to finiteness of the first cost alone on each test, even allowing the prescribed moment errors.
A single fixed multiplicity suffices here because a failure permits changing the input matrix to place its nullity in a prescribed interval.

[C2273](../claims/Yin_C_A2273_v1.md#decision-reviewed-uniform-cuts) gives simultaneous approximation of ranks for all complex coefficients on a fixed list of words near an amenable marking whose complex group ring is a domain.
[C2274](../claims/Yin_C_A2274_v1.md#decision-reviewed-uniform-walks) shows why even this accuracy and agreement at all times on fixed probes can miss a small fractional nullity in the presence of prime torsion.
On the torsion-free side [C2280](../claims/Yin_C_A2280_v1.md#decision-reviewed-angular-changes) tests the need for the group letters to have their actual finite support.
The remaining issue on [S111](../strategies/Yin_S_A0111.md#next-discriminating-step-and-decision-conditions) is the implication for genuine finite inputs and the regular trace on torsion-free groups.

## Current decision

[Selected decision](#decision-initial)

## Lifecycle and completion

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-11-10T12:19 |
| status | active |
| authority | Yin assigned the complex-coefficient Atiyah conjecture for torsion-free groups as an A-series Task. |
| reason | The group-ring integrality question has its own hypotheses and criterion for resolution. |

| Relation | Target | Scope |
| --- | --- | --- |
| contract | [Contract](#contract) | Integer von Neumann kernel dimension for all finite complex group-ring matrices over torsion-free discrete groups, with the stated trace convention and completion criteria. |

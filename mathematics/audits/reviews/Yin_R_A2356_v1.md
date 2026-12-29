---
author: Yin
---

# Translation costs in the free extension of a restricted direct sum

## Finding

At 2026-12-29T16:50 UTC I independently checked the full statement and argument of [C2386 v1 through its initial decision](../../claims/Yin_C_A2386_v1.md#decision-initial), Git blob 7b5a1c100e082c1e7aaf659ff9eb679e527fadf9.
I was a separate reviewing agent with no role in the proof development.
I read the fixed proposal, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) for scope and the inputs below at their stated uses, without development dialogue, author defenses or prior findings on the proposal.
The proof establishes (2), the eventual square root lower bound in the failure case and the equivalence with a finite uniform charge for arbitrary translations.

### Elimination and the finite comparison

Each equation \(g^{-1}y-x=0\) has its only group label on the new diagonal and uses earlier variables with integer coefficients.
Reversing the circuit sums all contributions before each inverse translation, so the two circuits use \(2s\) labels per copy.
On the kernel of \(Y\) the superdiagonal shift has only ones as positive singular values and one copy of the kernel remains.
On the complement triangularity gives the logarithm \(2j\mathcal P(T)\), allowing negative infinity.
The auxiliary pivot has logarithm zero, and both elimination shears repeat fixed blocks because the shift stays in the original coordinates.
The metric error is therefore bounded independently of \(j\) by a constant times the nullity of \(Y\).
Finite \(d\) first forces finiteness and then gives the bound with the ambient dimensions.
For \((T^*T)^h\) division by \(2h\) leaves only \(d l/(2h)\) beyond \(ds\), proving (3).
The least count is finite, symmetric under adjoints and subadditive under composition and direct sum, with scalar operations free.
This gives (4) and finiteness of both tails on the regular closure.

Negating the finite criterion of C677 gives (5) without assuming the sign on \(\Gamma\).
Finiteness of \(d_G(R_0)\) at a single radius suffices to make \(a\) finite by the preceding argument and subgroup inclusion.
For a reversed action relation take the transported subspace as source and the inverse action.
After repeating these pairs with their integral multiplicities, group completion requires only one common stabilizing summand.
The source needs exactly \(\sum_i l_i\) more zero coordinates than the target, so the prescribed layout preserves the permutation equality.
The common full and zero coordinates force \(0<q<1\).

### Threshold and logarithms

In one position the threshold projection is
\[
 I\otimes P_{\ge r}+P_E\otimes P_{=r-1},
\]
where the two projections on the other positions refer to their respective numbers of successes.
The second has trace \(M^{n-1}x_n\) by the product trace, even with mixed choices at those positions.
The integer \(\lfloor nq\rfloor\) is a mode for \(n-1\) trials, including a tie, so concentration in an interval of length \(O(\sqrt n)\) gives \(x_n\ge c/\sqrt n\).
Right cosets preserve the trace and relative inverses of each subgroup matrix, hence also the projections formed by finite regular operations over the rational group ring.

The full position is taken onto itself by \(L\) with logarithm zero.
On the other selected part only \(L|_W\) enters, so the behavior on \(W^\perp\) imposes no condition.
Adding the restriction logarithms over successive positions gives (6) with a single charge for the tensor map.
For \(\pi\), the kernel lies entirely in the discarded coordinates and the closed image in the retained ones.
On the full position these fill both blocks, and on the middle part they give exactly \(Z\).
Thus their coordinate sum gives the next threshold after deleting zero coordinates and permuting, which justifies the height identity.

On each map summand the graph identification preserves the kernel isometrically and sends \(W_i\ominus K_i\) onto the corresponding orthogonal complement in the graph.
There the projection has zero kernel and dense image in \(V_i\), and its composition with the identification is \(T_i\) on its initial support.
Polar identification of these supports permits bounded multiplicativity with the inherited trace, even when the projection has no bounded inverse there.
Zero supports contribute zero.
This use of the calculation in C675 needs only the available finite tails and multiplicativity, independently of the sign hypothesis of its main theorem.
The other summands contribute zero, giving (7).

### Translations and the shift

The elementary shears use unchanged source coordinates, so a fixed product of scalar and diagonal stages suffices.
Tensoring each stage costs at most \(d M^n\) since any tuple of the finitely many labels has bounded word length at each site and total shift length at most \(2(t+1)kn\) in the indicated generators.
The same linear length bound up to a constant holds for the action words.
The spacing leaves every other chosen site fixed and makes the shift exponents strictly increasing in site order.
On each block of summand choices one word conjugates all entries of the threshold projection, including the complements.
There are no entries across these blocks, so a single diagonal unitary with at most \(M^n\) translations works despite the different words.
For the empty list this unitary can be the identity.

The permutation from \(W\) to \(W'\) tensors to a permutation, yielding \(d\ge a n x_n/((1+C_9)M)\).
All length constants are uniform in \(n\) for the fixed witness and marking.
Taking \(n=\lfloor R/C_8\rfloor\) proves the stated bound at every sufficiently large radius where the price is finite, and infinite prices satisfy it automatically.

Suppose \(D(P_k)\) holds for every \(k\).
Every finite comparison on \(K\), including the relations witnessing equality, descends to some \(J^k\) with the actions of \(P_k\) because the actual regular closure uses finite expressions.
C677 gives a height invariant under all single-site actions.
The shift normalizes their group and acts continuously by reindexing the compact convex family of invariant heights.
The averages have a cluster point fixed by the shift since their coordinate differences telescope to zero.
Invariance under \(v\) persists, so C677 gives \(D(G)\).
The shift generates all sites from one, and torsion projects trivially to the free quotient and hence lies in the base.

Under \(D(G)\) zero price works by padding and \(d_G=0\) since a group label alone attains zero.
A uniform translation price bounds every pencil per coordinate, forcing the vanishing liminf.
For generators alone expanding words gives only a linear upper estimate in \(R\).
I read the qualification about generators as this limitation of the estimate.
The argument gives no example separating finite generator price from the sign, and leaves the bounded-template question open.

### Sources and limits

The declared inputs cover the substantive uses above.
I checked the cited C arguments at the interfaces used and accepted the bounded product formula from the identified FK52 passages and finite-tracial adaptation in the recorded source unit, normalizing each nonzero corner and multiplying back by its trace.
I did not re-audit the original article or the full proofs behind the established inputs.
This finding concerns C2386 alone and does not assess completion of A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2386_v1.md#statement) | All group and marking hypotheses, equivalences, extended prices and growth quantifiers. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2386_v1.md#argument) | Whole proof from circuit elimination to the invariant height and the circuit converse. |
| [Finding](#finding) | [C769](../../claims/Yin_C_A0769_v1.md#decision-reviewed-pencil-height) | Adjoint computation and elimination adapted to one label per paid coordinate. |
| [Finding](#finding) | [C736](../../claims/Yin_C_A0736_v1.md#decision-reviewed-path-bound) | Shifted selfadjoint nullity and logarithm in (6). |
| [Finding](#finding) | [C726](../../claims/Yin_C_A0726_v1.md#decision-reviewed-tracial-limits) | Kernel error under left and right shears in (4). |
| [Finding](#finding) | [C2356](../../claims/Yin_C_A2356_v1.md#decision-reviewed-iterated-cost) | Price hypotheses (1) and existence and properties of the height in (4). |
| [Finding](#finding) | [C516](../../claims/Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Both logarithmic tails from individual finiteness over the integral group ring. |
| [Finding](#finding) | [C677](../../claims/Yin_C_A0677_v1.md#decision-reviewed-free-quotient) | Finite comparisons, invariant heights and free quotients of arbitrary rank. |
| [Finding](#finding) | [C676](../../claims/Yin_C_A0676_v1.md#decision-reviewed-heights) | Stabilization in the monoid and compact convex space of heights. |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#decision-reviewed-rank-filtrations) | Subgroup inclusion on traces, supports and regular operations. |
| [Finding](#finding) | [C2375](../../claims/Yin_C_A2375_v1.md#decision-reviewed-signed-additions) | Binomial mass at the mode for the remaining positions. |
| [Finding](#finding) | [FK52](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Bounded multiplicativity in finite tracial corners after polar identification. |
| [Finding](#finding) | [C675](../../claims/Yin_C_A0675_v1.md#decision-reviewed-formal-compression) | Addition of logarithms on supports for the graph identification and projection. |

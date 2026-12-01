---
author: Yin
---

# Independent review of one-sided invariant-kernel recovery

Review time: 2026-12-01T23:45 UTC.
Human record author: Yin.
The reviewer was outside the substantive development of C193 v10 and read no D30 or proposing-agent development discussion.
The complete fixed statement and argument were read and an initial mathematical judgment was formed before the candidate assessment was read.
The necessary fixed dependency interfaces were then checked at their actual scope.

## Inputs and scope

The target is the complete [statement](../../claims/Yin_C_A0193_v10.md#statement) and [argument](../../claims/Yin_C_A0193_v10.md#argument) of C193 v10.
This includes the arbitrary finite rank on \(h\), the rank bounds on \(g,k\), the actual simultaneous basis, both new module invariance assumptions, the actual character and its FC condition, the ICC instance and every stopping boundary.
The inverse-preservation lemma, all label and fraction formulas, the Fourier argument and the final recovery were inspected in full.

The accepted C193 v9 input is used for the actual original-witness reduction and nonzero common kernel under nonmembership.
The accepted C193 v3 input is used for the ordered label inverse and its actual unit denominator.
The relevant C193 v2 reduction and basis interface were checked through the v9 dependency.
C260, C131 v3 and C171 were inspected only at the elementary comparison or statement interfaces actually cited here.
No unproved conditional conclusion from L84 is used as an input.

## One-sided invariant-kernel recovery

The full conditional statement and its entire argument are mathematically supported under the explicit hypotheses.
No unresolved gap was found.
The argument proves recovery for the specified original rank class and an actual simultaneous basis satisfying both invariance conditions, with the specified character trivial on \(\operatorname{FC}(K)\).
It does not establish that these added hypotheses hold for a general original witness.

### Original-witness and basis scope

The original rank bounds give at most three actual external complex rank-one summands, with label list \((g,g,k)\) in the surviving case.
The accepted earlier reduction already recovers the detected element outside the complementary-plane case.
Inside that case, the fractions arise together by projecting one actual third-plane basis onto the other two planes.
Their non-\(B\) property, right-independent denominator and numerator binomials, and subgroup membership are retained data.

The proof fixes one such actual simultaneous basis.
It neither chooses arbitrary unrelated fractions nor asserts that every basis satisfies (3).
No change of the original finite-rank witnesses, additional primitive term or unsupported complex-rank recombination is performed.
The final conclusion concerns the original detected element \(u\), through the accepted necessary common-kernel theorem.

Under the contradiction assumption \(u\notin D_G\), C193 v9 gives a nonzero common right kernel in \(U_K\).
Its subgroup-kernel identification uses the actual subgroup embedding, so the nonzero projection \(q\) belongs to \(\mathcal N(K)\).
This is a common kernel of the actual simultaneous pair, not an inference that arbitrary nonunits have intersecting kernels.

The equivalence of \(BQ\subseteq Q\) with \(qh=hq\) is valid.
Invariance under \(h\) and \(h^{-1}\) gives both off-diagonal vanishing conditions for \(q\) and the unitary \(h\).
Conversely commutation with \(h\) gives commutation with its actual rational inverses, and hence left \(B\)-invariance.
The condition \(F_3Q\subseteq Q\) is a separate left-action assumption.
Neither is supplied by the right-module structure.

### The finite-trace inverse lemma

For an actual affiliated unit \(A\), the right kernel of \(Aq\) is exactly \((1-q)U\): multiplication by \(A^{-1}\) reduces the equation \(Aqx=0\) to \(qx=0\).
Its right support is therefore \(q\).

Let \(p\) be its left support.
The relative inverse of \(Aq\), extended by zero on the appropriate kernel, is an affiliated element and satisfies
\[
 (Aq)(Aq)^{[-1]}=p.
\]
It follows that \((Aq)U=pU\).
Thus the assumed inclusion in \(qU\) gives \(p\le q\).

Polar decomposition supplies a partial isometry with initial projection \(q\) and final projection \(p\).
Consequently \(\tau(p)=\tau(q)\).
Faithfulness of the finite trace and \(p\le q\) imply \(p=q\).
Hence
\[
 A(qU)=qU,\qquad A^{-1}(qU)=qU.
\]
This covers every projection, including the zero projection, and uses the actual ambient inverse.

The lemma establishes equality of right modules and inverse preservation.
It does not establish that a general module-preserving unit commutes with \(q\).
The proof does not use such a claim.

### Recovering the actual labels in the correct order

For \(v\in Q\), the actual common-kernel equations give
\(F_1v=F_2v=F_3v\).
Since \(F_3v\in Q\) by hypothesis, all three fractions preserve \(Q\).
The left stabilizer of \(Q\) is a subring, and the lemma makes it closed under inverses of those elements which are actual units of \(U_K\).
It is not being declared a division ring.

For \(F_1=(a_0+ga_1)^{-1}(b_0+gb_1)\), direct multiplication gives
\[
 g(a_1F_1-b_1)=b_0-a_0F_1.
\]
The exact C193 v3 input makes \(a_1F_1-b_1\) a unit.
For clarity, when \(a_1\ne0\), its factorization is
\[
 a_1F_1-b_1
   =a_1(a_0+ga_1)^{-1}
                    (b_0-a_0a_1^{-1}b_1).
\]
The final \(B\)-factor is nonzero because its vanishing would put \(F_1\) in \(B\).
When \(a_1=0\), the denominator is \(-b_1\ne0\).
This verifies the exact dependency interface without a division assumption on a subgroup closure.

All factors before inversion preserve \(Q\), and the actual unit inverse preserves \(Q\) by the lemma.
Right multiplication by that inverse yields precisely
\[
 g=(b_0-a_0F_1)(a_1F_1-b_1)^{-1}.
\]
The same argument for the actual third fraction gives
\[
 k=(n_0-d_0F_3)(d_1F_3-n_1)^{-1},
\]
with an actual unit denominator and the stated order.
Thus \(g\) and \(k\) preserve \(Q\).
The elements \(h,h^{-1}\) already preserve it because they lie in \(B\).

For each actual unitary generator \(s\), the left support of \(sq\) is \(sqs^*\).
The module equality from the lemma therefore gives \(sqs^*=q\).
This proves commutation with \(h,g,k\), and hence centrality in \(\mathcal N(K)\).
This is the first point where commutation is concluded for these recovered operators, and it relies on their unitarity.
It does not rely on commutation of arbitrary earlier module-preserving expressions.

### Central Fourier support and the actual character

The character in (1) is a homomorphism on the actual subgroup \(K\), with the specified values on its actual generators.
The corresponding twist is a trace-preserving automorphism of \(\mathcal N(K)\) and extends to \(U_K\).
It can be implemented on \(\ell^2(K)\) by the diagonal unitary with value \((-1)^{\chi(s)}\) at \(s\).

Because \(q\) is a bounded central element, its Fourier coefficients are constant on conjugacy classes.
They are square summable, so every coefficient on an infinite conjugacy class is zero.
The additional assumption that \(\chi\) vanishes on every element of \(\operatorname{FC}(K)\) therefore fixes every remaining coefficient.
This proves \(\alpha_\chi(q)=q\), without assuming \(q\) rational.

The central-Fourier observation is independently supplied in the proof.
The C260 comparison contains that same elementary observation.
No virtual-character, amenability, graph-rank or central-cut theorem from C260 is imported.

The character vanishes on \(L=\langle h,g\rangle\), so the twist fixes \(\mathcal N(L)\), its affiliated ring \(U_L\), and \(D_L\) pointwise.
Its action on \(k\) is exactly \(-k\).
The ICC instance is correct: every nonidentity element of an ICC group has an infinite conjugacy class, so condition (4) reduces to the automatic vanishing at the identity.
No general FC-triviality assertion is made for an arbitrary character of a torsion-free group.

### The final unit denominator and contradiction

The pair \((d_1,n_1)\) is nonzero because the third fraction's coefficient columns are independent.
For the actual \(F_1=s^{-1}t\), right \(B\)-independence of \(s,t\) gives
\[
 F_1-b=s^{-1}(t-sb)\in U_K^\times
                   \quad\text{for every }b\in B.
\]
Here the second factor is a nonzero binomial for the original label \(g\), and the retained binomial-unit hypothesis applies.

Consequently
\[
 V=d_1F_1-n_1
\]
is an actual unit: if \(d_1\ne0\), use the stated factorization by \(d_1\); otherwise \(V=-n_1\ne0\).
Since \(V\in D_L\), subgroup reflection of unit status places \(V^{-1}\) in \(D_L\).
Thus
\[
 T=(n_0-d_0F_1)V^{-1}\in D_L
\]
and \(\alpha_\chi(T)=T\).
The proof does not assume that every nonzero element of \(D_L\) is invertible.

The actual third-fraction relation gives
\[
 k(d_1F_3-n_1)=n_0-d_0F_3.
\]
Multiplication on the right by \(q\), followed by \(F_3q=F_1q\), gives exactly
\[
 kVq=(n_0-d_0F_1)q.
\]
Centrality makes the bounded projection \(q\) commute with all affiliated elements of \(U_K\), including \(V^{-1}\).
Multiplication on the right by \(V^{-1}\) therefore yields \(kq=Tq\).
No inverse or coefficient has changed its side.

The optional module formulation is also valid.
Since \(VQ=Q\), substituting \(v=V^{-1}w\) for \(w\in Q\) in \(kVv=(n_0-d_0F_1)v\) gives \(kw=Tw\).
It establishes the same equality on \(Q\) without presuming general commutation at that intermediate step.

Applying the actual character twist to \(kq=Tq\) gives \(-kq=Tq\).
Subtracting gives \(2kq=0\); the coefficient field has characteristic zero and \(k\) is a unit.
Thus \(q=0\), contrary to the actual nonzero common kernel under \(u\notin D_G\).
The recovery conclusion follows.

### Quantifiers, comparisons and limits

Only the first-side common kernel needs the added invariance assumptions.
The original witness and the two-sided binomial-unit hypotheses remain in force through the accepted complementary-plane and common-kernel reductions.
The phrase that no second-side common-kernel hypothesis is needed does not remove those original inputs.

The argument proves neither that the chosen basis can always satisfy (3), nor that (3) is invariant under every simultaneous basis change.
It does not derive \(F_3\)-invariance from \(B\)-invariance, or the FC condition from the existence of the separating character.
It supplies no result for arbitrary rank or for a character nontrivial on the finite-conjugacy elements.
It invokes no shared fractional transformation between the two endpoint sides.

The comparison with C131 v3 and C171 is accurate at the stated level.
Those criteria use respectively the full local finite-rank test-operator quantifier and tensor closure of the prescribed finite-dimensional witness space.
The present proof instead uses the explicit invariant affiliated module and the actual character.
No equivalence with, or removal of, their conditions for general original witnesses is asserted.

This is a complete finding on the new conditional recovery proof.
It does not inherit correctness merely from v9, does not turn the unproved cyclic-field-only question in L84 into a theorem, and does not settle the unrestricted A0003 contract.
No numerical computation, formal proof verification or new whole-proof audit of the earlier accepted dependencies is claimed.

## Review relationships

| Review | Relationship |
| --- | --- |
| [One-sided invariant-kernel recovery](#one-sided-invariant-kernel-recovery) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [One-sided invariant-kernel recovery](#one-sided-invariant-kernel-recovery) | [C193 v10 statement](../../claims/Yin_C_A0193_v10.md#statement) | Entire conditional statement, actual original rank and basis scope, both module invariance hypotheses, actual character and FC condition, ICC instance and all limits. |
| [One-sided invariant-kernel recovery](#one-sided-invariant-kernel-recovery) | [C193 v10 argument](../../claims/Yin_C_A0193_v10.md#argument) | Whole proof, every unit and multiplication order, finite-trace lemma, label recovery, centrality, Fourier support, character action, final contradiction and boundary. |
| [One-sided invariant-kernel recovery](#one-sided-invariant-kernel-recovery) | [Finite-trace module lemma](../../claims/Yin_C_A0193_v10.md#a-finite-trace-module-lemma-preserves-the-required-inverses) | Principal right ideal, support projections, trace equality, both module equalities and the explicit noncommutation limitation. |
| [One-sided invariant-kernel recovery](#one-sided-invariant-kernel-recovery) | [Actual generator recovery](../../claims/Yin_C_A0193_v10.md#recovering-the-marked-generators-as-module-preserving-operators) | Actual nonzero kernel, subring and inverse closure, ordered formulas (7)--(8), and centrality only at the unitary step. |
| [One-sided invariant-kernel recovery](#one-sided-invariant-kernel-recovery) | [Central Fourier argument](../../claims/Yin_C_A0193_v10.md#the-finite-conjugacy-hypothesis-fixes-this-actual-central-projection) | Fourier support on FC(K), actual finite-character automorphism, fixed q and pointwise fixed U_L without rationality of q. |
| [One-sided invariant-kernel recovery](#one-sided-invariant-kernel-recovery) | [Final contradiction](../../claims/Yin_C_A0193_v10.md#the-common-third-fraction-yields-the-contradiction) | Actual V inverse in D_L, T, ordered right multiplication, alternative module restriction, twist contradiction and original-element recovery. |
| [One-sided invariant-kernel recovery](#one-sided-invariant-kernel-recovery) | [Result boundary](../../claims/Yin_C_A0193_v10.md#boundary-of-the-result) | Explicitly conditional one-sided scope, retained original hypotheses, no arbitrary-rank or automatic-invariance assertion, and accurate criterion comparisons. |
| [One-sided invariant-kernel recovery](#one-sided-invariant-kernel-recovery) | [Accepted C193 v9 dependency](../../claims/Yin_C_A0193_v9.md#decision-reviewed-common-kernels) | Exact declared dependency: original mixed-label reduction and necessary nonzero actual common kernel under nonmembership, not the unrelated finite-index or infinite-character conclusions. |
| [One-sided invariant-kernel recovery](#one-sided-invariant-kernel-recovery) | [C193 v9 actual simultaneous input](../../claims/Yin_C_A0193_v9.md#original-simultaneous-data-and-scope) | Original ranks, simultaneous fractions, coefficient independence, endpoint row and actual 1,u coordinates. |
| [One-sided invariant-kernel recovery](#one-sided-invariant-kernel-recovery) | [C193 v9 common-kernel interface](../../claims/Yin_C_A0193_v9.md#a-nonmember-forces-a-common-kernel-not-just-two-separate-kernels) | Nonzero common kernel for those actual fractions, subgroup-module identification and scalar-Gram inverse sufficient to recover the original element if that kernel vanished. |
| [One-sided invariant-kernel recovery](#one-sided-invariant-kernel-recovery) | [Accepted C193 v3 dependency](../../claims/Yin_C_A0193_v3.md#decision-reviewed-label-recovery) | Exact declared dependency: actual nontrivial binomial-fraction label recovery with a unit denominator; no division property or unrelated pair-subgroup criterion is imported. |
| [One-sided invariant-kernel recovery](#one-sided-invariant-kernel-recovery) | [C193 v3 rational inverse](../../claims/Yin_C_A0193_v3.md#proof-of-the-rational-inverse) | Unit factorization, right multiplication order, and subgroup reflection of actual scalar unit inverses. |
| [One-sided invariant-kernel recovery](#one-sided-invariant-kernel-recovery) | [Accepted C193 v2 reduction](../../claims/Yin_C_A0193_v2.md#decision-reviewed-three-boundaries) | Earlier accepted reduction used through v9, with original complex ranks and two-sided binomial assumptions retained. |
| [One-sided invariant-kernel recovery](#one-sided-invariant-kernel-recovery) | [C193 v2 plane reduction](../../claims/Yin_C_A0193_v2.md#a-necessary-four-dimensional-configuration) | Recovery outside the remaining complementary-plane case and exact surviving three-term geometry. |
| [One-sided invariant-kernel recovery](#one-sided-invariant-kernel-recovery) | [C193 v2 simultaneous bases](../../claims/Yin_C_A0193_v2.md#the-remaining-differences-of-two-subgroup-fractions) | One actual projected basis, unit denominators, non-B fractions, subgroup membership and retained original endpoint relations. |
| [One-sided invariant-kernel recovery](#one-sided-invariant-kernel-recovery) | [C260 central Fourier comparison](../../claims/Yin_C_A0260_v1.md#center-valued-ranks-of-finite-graphs) | Only the elementary square-summable central-Fourier fact used directly in v10; no virtual-character, graph-rank or amenability theorem is invoked. |
| [One-sided invariant-kernel recovery](#one-sided-invariant-kernel-recovery) | [C131 v3 statement comparison](../../claims/Yin_C_A0131_v3.md#statement) | Only the distinct full local finite-rank test-operator criterion and its quantifiers; no application under the new invariance assumptions. |
| [One-sided invariant-kernel recovery](#one-sided-invariant-kernel-recovery) | [C171 statement comparison](../../claims/Yin_C_A0171_v1.md#statement) | Only the distinct tensor-closure condition on the prescribed finite-dimensional original witness space; no inferred equivalence or general deletion. |

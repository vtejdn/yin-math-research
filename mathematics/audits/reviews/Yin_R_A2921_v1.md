---
author: Yin
---

# Independent review of the comparisons for every proper subset of letters

## Finding

At 2027-01-01T16:32 UTC an isolated agent who had no part in developing the proof reviewed the entire statement and argument of C2931 v1 for Yin.
The initial inputs were the fixed mathematics, the relevant contract, the cited mathematical dependencies and the applicable rules.
The reviewer used no development discussions, assessments or earlier review conclusions.

The proof establishes the claim with one template and one pair of groups for each \(S,N\).
For each proper \(Y\) the comparisons hold for all the indicated operators together, with the maps allowed to depend on \(Y\).
The divergent logarithm occurs on the side with an involution.
Under the [contract of A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) this leaves the torsion-free questions unresolved.

### Markings, paths and logarithms

The [scalar construction](../../claims/Yin_C_A2927_v1.md#scalar-construction) uses the unconditional finitely presented input of [C1114](../../claims/Yin_C_A1114_v1.md#statement).
The first group is \(\mathbb Z^2\), and the factor \(\langle h,a\mid h^2=e\rangle\) in the second supplies an involution independently of that input.
Both scalars have augmentation zero, so each list has equally many terms of either sign.
Pairs of opposite signs can include the generators and equalize the two list lengths without changing either scalar.
This fixes \(t\) before \(S,N\) are chosen.

With \(s=t\) and \(\epsilon=1/2\), the prescribed \(\lambda=4M+2q\) in [C2929](../../claims/Yin_C_A2929_v1.md#marking-and-lengths) gives \(L=18M+6q\), where \(M\) here is its length parameter.
The same words work for the two markings even with repeated or trivial entries.
They use every letter, the short-word threshold \(M+\lambda\) exceeds \(N\), and the embedding and conjugacy assertions give the two torsion conclusions.
The [matrix tests](../../claims/Yin_C_A2929_v1.md#matrix-tests) apply with the original \(N\) and their stated size and length restrictions.
There are \(1+(L-1)(t+4)\) types and at most \(t+2\) terms in any row or column.

In the inverse of the upper unitriangular block the first-to-last block multiplies the interior letters in increasing order.
On the four extra types the boundary row and column have disjoint supports.
Thus elimination gives \(-B_i\) on the scalar type, by the unit pivots used in [C1483](../../claims/Yin_C_A1483_v1.md#sparse-signed-equations-and-positive-paths).
The pivot factors into shears, so [C513](../../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) preserves the full logarithm even at \(-\infty\).
Right cosets preserve the scalar law, and injectivity permits omitting zero with the summed matrix trace.

The [single-site bases](../../claims/Yin_C_A2927_v1.md#one-integral-change-of-coordinates-for-all-finite-coefficient-tests) make \(B_i=B_i^*\) multiplication by an indeterminate also after reduction modulo each prime.
The elimination, its adjoint and the coset decomposition therefore give injections on finite vectors over each prime field.
Compositions and tensor products over a field preserve these injections.
For any nonempty finite column selection the maximal minors have no common prime divisor, since all touched rows remain.
An integer combination of those minors is one, and the same combination of the corresponding adjugates composed with row selections gives a left inverse.

### The two intertwiners and the trace

Left prefix conjugation cancels the next letter against the inverse longer prefix and puts the entire signed word in the final column.
It commutes with the right translations.
By [C2929 (2) and the double coset argument](../../claims/Yin_C_A2929_v1.md#proper-subsets-and-short-words), every orbit map \((g,y)\mapsto g b y^{-1}\) is bijective onto its double coset, with countably infinitely many orbits even for \(Y=\varnothing\).
Both actions become left regular actions on separate factors.
Every transformed identity vector is a basis vector in its type up to the common permutation.
The diagonal entry for that type has the same expectation at every group basis vector in every copy.
Consequently the sum in the claim is exactly the faithful normal matrix trace on one copy restricted to the generated algebra, with no multiplicity factor from the orbits.

Stacking \(I,I,V_i\) vertically gives \(H_i\), and \(A_i=2I+V_i^*V_i\) has off-diagonal entries \(B_i\).
Writing the changed triple as \((x,u,v)\) recovers \(z=v+V_i x\) and \(y=u+x-V_i^*v\).
Thus the original \(H_i,H_i^*\) become the first inclusion and the row \([A_i,I,0]\) separately.
This checks the original adjoint as well as the matrix under a nonunitary change.
The interior maps remain \(-I\).
Matching the free bases over \(\mathbb Z[X]\) intertwines every entry since \(X\) acts by \(B_i\).
Taking the identity on the free group coordinate preserves the right action.
Matching the identity basis elements and the identity orbits, with representative one there, fixes the initial identity vector and gives an integral inverse, also after reduction.

For the Hilbert comparison \(A_i\ge2I\) makes \(H_iA_i^{-1/2}\) an isometry onto a closed range.
There the exterior maps use just the common continuous matrix functions \(A_i^{1/2}\) of the old scalar.
Faithfulness makes every cyclic measure absolutely continuous with respect to the identity law, which is equivalent to Lebesgue measure on the common interval.
The identity cyclic summand in each orbit already gives countably infinite multiplicity almost everywhere after summing the orbits.
Separability gives the matching upper bound, and enumerating the measurable supports gives a measurable identification.
The complement has trace \(h-2>0\) in each layer before taking copies.
The same identification of the amplified complements in every layer preserves the connecting maps.
Tensoring both identifications with the identity on the free group factor gives the unitary, hence equal norms and, by faithfulness on spectral projections, equal singular null sets.

### Ranks, arithmetic and separation

On one copy the bounded similarity by \(A_i^{1/2}\) turns the range maps into \(I,A_i\), preserving ranks and traces of powers.
The complement contributes the common factor \(h-2\).
On the other summand the scalar law integrates the free group ranks by bounded approximation of the Gram kernel projection.
For each polynomial matrix the rational sublevels below the supremum are proper algebraic subsets of the complex line by [C1025](../../claims/Yin_C_A1025_v1.md#one-group-and-one-auxiliary-group).
Their union is null for both laws, as in [C2928](../../claims/Yin_C_A2928_v1.md#regular-ranks-in-the-two-rings).
The free group, including the trivial case, satisfies [C1436 (1)](../../claims/Yin_C_A1436_v1.md#statement) with trivial normal subgroup and complex coefficients, giving integer ranks.
Forming \(T^*T-u^2I\) before similarity recovers the atom at each \(u\ge0\) by nullity without requiring similarity to preserve adjoints.

A primitive cycle of length \(m\) contributes zero on every repetition if its free group word is nontrivial.
Otherwise repetition \(a\) gives \(m c^a\tau(B_i^{ja})\).
For \(j>0\) the [scalar congruence](../../claims/Yin_C_A2927_v1.md#the-arithmetic-tests) applies since \(v_\ell(ja)\ge v_\ell(a)\), and \(j=0\) gives moment one.
The powers of \(c\) obey the same congruence by \(c^\ell\equiv c\bmod\ell\) and successive binomial expansion.
The factor \(m\) supplies the remaining valuation, including a cycle first appearing at \(\ell n\) when \(m\mid\ell n\) and \(m\nmid n\).
The [cycle product](../../claims/Yin_C_A2928_v1.md#trace-congruences-after-a-free-extension) therefore gives both integral series, with central monomials absorbed into the cycle variable.

The closed path compressed to type zero gives \((-1)^{L-2}B_i\).
Different logarithms distinguish the compactly supported scalar laws, hence some power traces differ.
A finite preimage of the second scalar identity can be projected to type zero.
Its fixed \(\ell^1\) norm bounds the cost of summing right translates on the first side, whereas the [one-site norm ratio](../../claims/Yin_C_A2927_v1.md#where-the-real-coefficient-cost-enters) grows at least as \(j^{1/4}/(\log j)^{(1-10^{-10})/2}\) up to a positive constant.
This excludes even a bounded complex linear surjection of finite vectors from side zero to side one intertwining just the matrix and projections.
A common bijective right intertwiner for all subsets would preserve the order of every word by the singleton tests, contradicting the involution.

The cited fixed results supply the substantive inputs at the stated scopes.
I found no missing source for a new substantive step.
This review checks applicability of those inputs and the full new argument, without independently recertifying the upstream proofs, their original literature or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2931 v1 statement](../../claims/Yin_C_A2931_v1.md#statement) | All assertions for one pair at each alphabet and length, with separate comparisons for every proper subset and the stated obstructions. |
| [Finding](#finding) | [C2931 v1 argument](../../claims/Yin_C_A2931_v1.md#argument) | Entire proof and cited interfaces, including the two actions, integral and Hilbert comparisons, trace normalization, ranks, arithmetic and distortion. |

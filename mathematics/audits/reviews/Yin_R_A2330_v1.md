---
author: Yin
---

# Independent review of the group structure forced by a coset cocycle

## Finding

At 2026-12-29T15:20 UTC I independently checked the full statement and argument of [C2360 v1](../../claims/Yin_C_A2360_v1.md#decision-initial) for Yin.
I worked in an isolated agent context, took no part in developing the proof and received the fixed proposal and its indicated inputs without discussion of the proof or earlier project review findings.
I find the implication proved, including both the structural alternatives and the common subgroup assertions.

### From the cocycle to a cut

The one-end argument of C2259 concerns only the ambient group.
Its potential identities follow by expanding \(c(l^{-1}s^{-1})\) and \(c(d^{-1}l^{-1})\), so they apply here without any malnormality or restriction on the dimension of a fiber.
In the case left after setting aside virtually polycyclic \(L\), the index of \(D\) is infinite.
An eventual value \(v\) is therefore fixed by every displayed affine map, since \(l\) and \(ld\) are in the same coset.
This gives independence of the representative in \(w_{lo}\), and the sign in the first identity gives \(w_{slo}-\pi_s w_{lo}=c(s)_{slo}\).
The vector would have finite support, contradicting the hypothesis.

Only finitely many orbits of edges leave the deleted set, and every component receives such an edge.
All right translates of a component by \(D\) meet exactly the same \(lD\).
Thus all components meeting finitely many cosets together meet only finitely many cosets.
At least one component remains by infinite index, and a unique such component would force an eventual value.
If two edges in one orbit enter the chosen component, any element of \(D\) taking one to the other preserves that component.
This proves finiteness of the boundary modulo \(K\) even at infinite index in \(D\).
Inversion changes right \(K\)-orbits to \(Kl\) and left generator steps to right steps.
Both sides remain infinite modulo \(K\).

### The external theorem and the quotient

I checked the source identification and application against Scott and Swarup, [arXiv:2502.00256v1](https://arxiv.org/abs/2502.00256v1), in the local 4 February 2025 PDF.
Pages 7, 16, 19 and 28 give the required ends, adaptedness and finite type conventions for the empty family.
The component argument on pp. 70–71 is used for its idea, with the orbit count proved locally.
The least length \(h\) is positive by one-endedness and torsion-freeness.
At each smaller length infinite index makes the constant class nonzero and minimality leaves only that class and zero.
This checks every smaller subgroup required by Theorem 15.2 on p. 125 with \(n=h-1\), including \(n=0\).
The splitting uses the minimal tree convention on pp. 9 and 20–21, consistent with the cases on pp. 125–126.
Definition 12.5 and Remark 12.6 on pp. 90–91 give the infinite discrete Fuchsian quotient excluding two ends.
I accept this theorem as an external input at the stated scope.
I checked its statement and application and read the proof on pp. 125–126 without reauditing the results used there.

The orientation-preserving subgroup would still be infinite, discrete and amenable.
Følner averages give an invariant probability on the compact projective line.
Lifts of diverging norm have a subsequence that after normalization converges to a matrix of norm one and determinant zero.
For a nonatomic measure the kernel line has measure zero, so bounded convergence would make the invariant probability a point mass.
Thus an atom exists and has finite orbit.
In its stabilizer, conjugation by powers of a dilation would shrink a nonzero translation to the identity.
The surviving translation or common-center dilation group is discrete and infinite cyclic, so the two tails in the finite transversal argument give exactly the excluded two ends.

### The tree and subgroup assertions

In C2259 finite generation gives a translation in the absence of a common fixed vertex.
Amenability excludes conjugate translations with disjoint endpoint pairs, and an invariant triple of ends would fix its center.
These arguments apply to the splitting tree without a cyclicity assumption on edge stabilizers.
On an invariant line an edge stabilizer equals the kernel, and its characteristic polycyclic subgroup of finite index is normalized by a lift of the generating translation.
Together they give a polycyclic subgroup of finite index even allowing reflections.
For a fixed end the eventual shifts add on a common tail.
Zero shift fixes a tail pointwise, and every stabilizer of a ray edge fixes its forward tail.
The positive shift of \(t\) selects a cofinal subsequence of those edges as in C2289, giving (1) with an infinite edge group.

The chain bound counts an infinite-index step on the image or on the intersection with the normal subgroup, by the index product formula.
An isomorphic subgroup of infinite index would accommodate a chain with the maximum number of infinite-index steps and allow one more such step.
This proves the finite indices over \(E\) and hence over \(P\).
Taking the core separately for each larger group suffices for both power assertions.
At the first noncyclic term the predecessor is infinite cyclic.
A finite quotient would make the term torsion-free and virtually cyclic, hence cyclic by C2259.
The square of a lift centralizes \(a\) and has infinite order modulo the predecessor.
For cyclic \(E\) the increasing union is abelian, and if cyclic itself it is centralized by \(t^2\), independent of \(a\) by height.
These checks give \(N\) in all cases with precisely the stated normality requirements.

I found no missing source input in this argument.
My review covers the cited interfaces of the earlier Claims and the stated use of SS25.
It does not certify the other conclusions of those Claims or completion of any Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2360 initial decision](../../claims/Yin_C_A2360_v1.md#decision-initial) | The proposal dated 2026-12-29T15:17 and its selected inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2360_v1.md#statement) | All cocycle hypotheses, both alternatives and the common subgroup data including the two power assertions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2360_v1.md#argument) | Whole proof from the potential and cut through minimal length, Fuchsian exclusion, tree action and subgroup construction. |
| [Finding](#finding) | [C2259](../../claims/Yin_C_A2259_v1.md#decision-reviewed-amenable-cyclic-differences) | Ends, virtual cyclicity, potential identities and the tree argument through the invariant line or end. |
| [Finding](#finding) | [C2289](../../claims/Yin_C_A2289_v1.md#decision-reviewed-disjoint-directions) | Fixed end, integer shift and exhaustive union of ray edge stabilizers. |
| [Finding](#finding) | [SS25 U001](../literature/SS25/Yin_U001.md#ss25-u001) | Empty family, component observation and Theorem 15.2 at the first possible length in the 2025 preprint. |
| [Finding](#finding) | [C2332](../../claims/Yin_C_A2332_v1.md#statement) | Motivation from finitely generated free abelian subgroups of varying rank only. |

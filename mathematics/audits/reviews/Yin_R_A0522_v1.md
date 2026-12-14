---
author: Yin
---

# Independent review of soficity of the whole graph group from an exact coloring

## Finding

At 2026-12-14T08:00 UTC I completed the independent mathematical review for Yin of the entire [C577 v1 candidate](../../claims/Yin_C_A0577_v1.md#decision-initial) dated 2026-12-14T07:55 UTC.
Its unfiltered Git blob hash was `0a04f530b8ca65b24dba7e447c74780d0d29c1d9`.
I worked in a separate agent context and took no part in developing the proof.
I received the locator, hash and scope without the developers' dialogue, defenses or prior findings on the candidate.
I formed my findings from the candidate and the mathematical inputs before consulting the supporting project reviews and a format example.

The proof establishes soficity of every \(J_n\) and of the whole group \(P_e\) under the exact finite coloring hypothesis, including the halting case.
It also establishes the two kernel constructions, the epimorphisms and the stated marked convergence.
I found no remaining mathematical gap at this scope.

### Separating the positions and the two kernels

In the halting case [C558 (3)](../../claims/Yin_C_A0558_v1.md#one-choice-of-the-vector-length) gives a nonempty finite model with an action through \(F(B)\times H_7\).
In each deletion of C576, the points witnessing the two color conditions correspond bijectively under \(s\), so no occurring pattern is deleted.
The arguments below allow patterns that never occur.

Use the pairwise differences of the elements in the prescribed ball to test injectivity.
Completing the generator steps on a sufficiently large ball of the free group preserves every tested path from the identity, including inverse steps.
For each nonidentity matrix in the other factor retain a nonzero coefficient of its difference from the identity.
Truncation above the largest required degree and coefficient reduction modulo an integer larger than all the chosen absolute values give a finite ring detecting all these differences.
Taking the joint image with the action on \(X\) preserves the separation and makes the action factor through \(\Lambda_n\).

Since \(s\) stays distinct from the identity, a nonzero \(r_{s,w,i}\) still has a coefficient one at some \(s a_\alpha\) outside the positions \(a_\beta\).
The basis replacement for this one residual and the replacement by \(a\) therefore still work, including for a singleton pattern list.
Thus each incident group maps onto the prescribed group with its shear, doubling or identity automorphism, and the vertex epimorphism extends over the loops.
For a fixed reduced word, separation of the support positions together with \(1\) and the \(s\)'s preserves every complementary coefficient in these basis tests and the even integral test at \(j\).
The vertex retains its full \(\Lambda\)-coordinate.
No new pinch can occur and every nonidentity vertex word survives eventually.
Applying this to pairwise differences proves eventual injectivity on finite sets.

For \(K_n\), the action of \(\Lambda_0\) on \(D_n\) is trivial, giving the direct product in (2).
In the kernels of the quotient in C576 (4), the vertices retain the action of \(\Lambda'\), which need not be trivial.
Projection onto \(L/L'\) and \(\Lambda/\Lambda'\) is defined on \(P_e\) and \(J_n\) since the loops preserve the \(L\)-entry and the incident groups have trivial \(\Lambda\)-entry.
The projections agree under the epimorphism, so every lift of a kernel element belongs to the kernel.
There is no need for the level-three quotient of \(\Lambda\) to factor through \(\Lambda_n\).

In each case moving a representative past a vertex element leaves a correction in the vertex kernel.
Moving it past a signed loop produces the corresponding conjugate, with the \(L\)-representative dropping out because it commutes with the loop and with \(c\).
This proves generation.
For either sign, a pinch in the expansion requires \(c^{-1}vc'\) to belong to the original incident group.
Projection to \(\Lambda_n\) for \(K_n\), or to \(\Lambda/\Lambda'\) for the other kernel, forces \(c=c'\).
Conjugating back and intersecting with the vertex kernel gives exactly \(B(cE_{h,n})\) or \(B'(cE_{h,n})\), respectively.
This tests the translated subgroup even when the original subgroup is moved by \(c\).
It also applies to \(P_e'\) with \(D\) in place of \(D_n\).
Consequently each reduced word with stable letters stays reduced in the ambient group.
For each fixed finite word ball in any tuple in a finite power, eventual equality of the word tests follows in every coordinate, with the extra direct factor unchanged.
This convergence places no soficity requirement on the extra factor.

### State transitions and the finite vertex groups

At \(\eta=s\xi\) the translated indicator sum for \(\alpha(ws)=i\) equals the indicator sum for \(\alpha(w)=i\) at \(\eta\).
Thus (4) kills every residual, while the disjoint indicators sum to \(\mathbf 1\).
Doubling on one support fixes the other indicators, \(P(j)\) and the zero images of residuals.
An empty support simply gives the identity.
The shear adds \(P(j)\) to \(P(a)\), and a shear by a residual acts trivially after applying \(P\).
Equivariance then gives (5) for every translate in (3).

Conjugation by a site permutation permutes the factors of the triangular group of C557.
In its left Følner sets the exponent loss is \(O(1/k)\) at scale \(k\), and a fixed dyadic multiplier times \(2^a\) for \(|a|\le k\) preserves the mesh eventually and costs \(O(2^{-k})\) of each lower-entry interval.
The number of sites is fixed.
For a finite list of multipliers, take a right coset piece whose sum of relative losses is at most the weighted mean of these sums.
Translating the piece into \(M\) and inverting gives the required right Følner tests.
With \(m'=mM_t^{-1}\) the composition \(m'M_t=m\) gives (6) on \(E_t\).
The inverse step goes from \(m'\) to \(m\) by right multiplication by \(M_t\).

One \(q\) covers the original words, the chosen intermediate products and both sides of every pinch, since the list is finite.
The integer column and integral linear action preserve the lattice and its coordinate law.
The second target of (7) can be infinite, but the image of the lattice for each \(m\) lies in a fixed bounded-denominator subgroup modulo \(2\mathbb Z^{2|X|}\) and is finite.
For the finite set of states take one modulus annihilating all these images and divisible by \(b\).
Then \(uv'\), the row action by \(\ell^{-1}\) and the column action by \(\ell\) all descend because the additive images are modules over the integers modulo this common modulus.
The reduced matrix is invertible since its determinant is one.
A sufficiently large multiple of the modulus retains every prescribed nonzero integer difference.
Restriction of a separating finite quotient of \(\Lambda\) to \(\Lambda_0\) supplies the remaining factor independently of the state.

On \(B(E_t^-)\) compare the kernels of \(\pi_m\) and \(\pi_{m'}\theta_t\).
For every dyadic summand, projection along its complement gives \(E_t\cap bD_n=bE_t\), preserved by \(\theta_t\) and its inverse.
For the \(x\)-edge the first component agrees directly since \(\theta_t\) is the identity.
Equation (6) identifies the second components before reduction, and the column and linear tests agree.
This proves equality of the two kernels on the entire indicated subgroup.
Since \(\theta_t\) maps \(E_t^-\) onto \(E_t^+\), (9) is an isomorphism of the finite images.
The cut in (8) needs no global invariance of \(D^{(q)}\) under inverse doublings.

For nonmembership, a nontrivial \(\Lambda_0\)-entry is already detected separately.
Otherwise a nonzero complementary row or central coordinate survives modulo all sufficiently large odd \(b\) after clearing its dyadic denominator.
For the \(x\)-edge this first excludes entries outside \(Rj\).
Inside \(Rj\), every state fixes \(P(j)\), so the second component vanishes on \(\lambda j\) exactly for \(\lambda\in2\mathbb Z\) because \(X\) is nonempty.
These tests exclude membership even in the image of \(B(E_t\cap D^{(q)})\), hence on either restricted side of (9).
The same odd reduction detects nonzero additive entries irrespective of whether a pattern occurs in \(X\).
Only finitely many witnesses are required.

### Reduced words and the sofic approximation

Reading \(tgt^{-1}\) from the right starts at \(m'\), takes \(t_m^{-1}\) to \(m\), uses the \(m\)-factor for \(g\) and returns by \(t_m\).
For a prescribed pinch \(g\in B(E_t^-)\), (10) gives the \(m'\)-factor for \(\theta_t g\).
For \(t^{-1}gt\) one starts at \(m\) and uses (10) backwards on \(B(E_t^+)\).
These inclusions follow from the choice of \(q\) on both sides of each pinch.
Deleting such a pair preserves the state and the value in \(U\), including when \(m=m'\).
Vertex multiplications preserve both by the homomorphism property.

An inverse pair of one indexed letter in \(U\) could pinch only for opposite signs of the same original letter, with the intervening value in the corresponding finite edge image.
The preceding exclusion rules this out for a reduced word.
In all the multiple HNN extensions, induction on loop types applies because an intervening reduced word containing earlier stable letters lies outside the vertex group and hence outside both subgroups of the last loop.
The vertex injection handles words with no stable letters.
Thus each tested identity returns to its starting state with identity value and each tested nonidentity has nonidentity value at every admissible start.

There are finitely many such values for fixed \(\Omega\).
In the union of the visited \(F\)-orbits, if \(p\) and \(t_m p\) are present, then so are \(ap\) and \(t_m a p=\theta(a)t_m p\) for every source element \(a\) of (10), writing \(\theta\) for its finite isomorphism.
The inverse implication holds on the target orbits.
The two remaining sets have equal size and the actions there are free with equal orbit sizes.
Equivariant completion therefore respects the entire conjugation relation, and the inverse permutation preserves the prescribed reverse steps.
Different stable letters have independent choices.
The resulting finite image \(Q\) detects every required nonidentity because each tested path from the identity keeps its endpoint.

For the finitely many right-to-left paths, the proportion of excluded starts is bounded by the sum of the relative right boundary losses for the successive steps, since each prefix acts bijectively on \(M\).
On each remaining fiber the identity tests hold everywhere and a nonidentity acts by a nontrivial left translation in the \(Q\)-coordinate, with no fixed point.
Completing the remaining fibers bijectively preserves those paths in both directions.
Taking words for products and pairwise distinctions gives the finite table test with arbitrarily small error.
Equivalently one can test the entire word ball of a finite tuple at once and invert the left action to obtain the [right action convention](../literature/JZ19/Yin_U001.md#rank-and-approximation-definitions).

The section embedding of C555 applies to \(K_n\triangleleft J_n\) with finite quotient \(\Lambda_n\).
Its cocycle identity follows by cancelling adjacent section terms and the identity coordinate detects each nonidentity kernel element for a normalized section.
One common permutation model for the finitely many kernel coordinates bounds the product error by their sum, and the regular quotient coordinate detects every nontrivial projection.
This argument requires no torsion restriction on \(K_n\).
It proves soficity of \(J_n\) for each fixed \(n\).
For each finite table in \(P_e\) first choose \(n\) separating it, then use an arbitrarily accurate model for its image.
No uniform error estimate over \(n\) is needed.

### Sources and limits

I checked the cited project interfaces directly and compared them with the findings below.
For the normal form I used the recorded inspection of DW13 v3, Proposition 3.3, Corollary 3.9, Example 3.12 and Remark 3.13(ii), taking the oriented letter in the source to be the inverse of the letter in (10).
For the section map I used the [Kaluzhnin–Krasner convention](../../claims/Yin_C_A0377_v4.md#a-wreath-embedding-with-a-fixed-action-convention) with the change of section recorded in [R499](Yin_R_A0499_v1.md#sources-and-limits-of-inspection).
I found no unresolved source or attribution issue for these uses.
I relied on the recorded source inspections without a new audit of the original proofs.
The argument makes no assertion of finite presentability, rank comparison or determinant bounds.
This review does not assess completion of [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract), [A0001](../../tasks/Yin_T_A0001_v1.md#contract) or [A0004](../../tasks/Yin_T_A0004_v1.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0577_v1.md#decision-initial) | Open decision of 2026-12-14T07:55 UTC and the selected inputs at their actual uses. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0577_v1.md#statement) | Exact coloring including halting, soficity of all approximants and of the whole group, graph descriptions, epimorphisms and marked convergence with arbitrary fixed factors. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0577_v1.md#argument) | Whole proof including (1)–(10), both kernel descriptions, both pinch directions, construction of the finite image and the limits. |
| [Finding](#finding) | [C576 on the coloring](../../claims/Yin_C_A0576_v1.md#the-coloring-data) | Exact action and survival through pruning as checked in [R521](Yin_R_A0521_v1.md#finding). |
| [Finding](#finding) | [C576 on the group](../../claims/Yin_C_A0576_v1.md#the-group-and-its-marking) | Dyadic basis replacements, coordinate law, loop maps, marking and multiple HNN normal form as in [R521](Yin_R_A0521_v1.md#finding). |
| [Finding](#finding) | [C576 (4)](../../claims/Yin_C_A0576_v1.md#the-word-problem-and-the-finite-quotient) | Fixed level-three projections and their kernels as in [R521](Yin_R_A0521_v1.md#finding). |
| [Finding](#finding) | [C558](../../claims/Yin_C_A0558_v1.md#a-finite-presentation-and-the-converse-for-its-quotients) | Polynomial truncation and coefficient reduction for \(H_7\), with the exact model of (3) checked in [R502](Yin_R_A0502_v1.md#finding). |
| [Finding](#finding) | [C557](../../claims/Yin_C_A0557_v1.md#soficity-of-the-group-with-the-extra-letter) | Triangular transformations, left Følner sets and subgroup restriction as in [R501](Yin_R_A0501_v1.md#finding). |
| [Finding](#finding) | [C555 on free groups](../../claims/Yin_C_A0555_v1.md#a-uniform-bound-in-the-halting-case) | Finite ball permutations separating finite sets as in [R498](Yin_R_A0498_v1.md#finding). |
| [Finding](#finding) | [C555 on extensions](../../claims/Yin_C_A0555_v1.md#passing-to-systems-on-torsion-free-groups) | Section embedding, finite product errors and the regular quotient coordinate as in [R499](Yin_R_A0499_v1.md#finding). |
| [Finding](#finding) | [HNN normal form](../../claims/Yin_C_A0377_v3.md#normal-form-source) | DW13 v3, pp. 22–25, vertex injection and both orientations as in [R304 v3](Yin_R_A0304_v3.md#compatible-hnn-finding). |
| [Finding](#finding) | [C377 v9](../../claims/Yin_C_A0377_v9.md#separating-the-vertices) | Finite paths and regular orbits for comparison only, with the equivariant extension in \(U\) checked directly above. |

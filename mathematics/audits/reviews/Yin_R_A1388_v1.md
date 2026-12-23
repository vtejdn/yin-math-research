---
author: Yin
---
# Double cosets, multiplication and positive Tor for two subgroup division rings

## Finding

At 2026-12-23T15:36 UTC I independently checked the full statement and argument of [C1432 v1 through its initial decision](../../claims/Yin_C_A1432_v1.md#decision-initial) for Yin.
I was a separate agent outside proof development and received the fixed proposal, the applicable rules and access to its mathematical prerequisites.
I inspected those inputs without proposer discussion, defenses or prior findings on this proposal.
The proof establishes the general kernel reduction and all the asserted consequences under their respective hypotheses.

**Transport and descent.**
In (3), a balancing element of \(R_A\) becomes its conjugate by \(x^{-1}\) in \(R_H\), and one of \(R_C\) becomes its conjugate by \(y\) in \(R_J\).
The product becomes \(x^{-1}aub y^{-1}\).
Under (4) the substitutions \(v\mapsto vx^{-1}\) and \(w\mapsto y^{-1}w\) leave the two source intersections inside \(P\) unchanged.
Together with inverse transport this proves equality of the transported subbimodules, even for twisted multiplication.
Minimization over all pairs therefore permits the change making the first middle unit \(1\).
The preceding balancing is individual to each term, so both formal endpoint sets of every term still contain the identity after conjugation.
Unit multiplication preserves their trees.
The restriction argument of C1431 keeps these trees and sets on passing to \(A,C\).
If the finitely generated \(P\) is exceptional, the displayed sum itself lifts to a relation over \(P\), which suffices without injectivity of the map from the smaller tensor product.

**Degree extraction.**
The intersections \(A,C\) need not be finitely generated.
For \(A\) of nonzero image \(d\mathbb Z\), \(d>0\), write \(t_A=c t^d\) for the chosen degree-one lift \(t\) on \(P\) and a homogeneous unit \(c\in R_L\).
Then \(t_A\) normalizes \(D_{A\cap L}\), and distinct powers occupy distinct degrees in the ambient series ring.
The skew Laurent ring lies in \(D_A\) and contains \(R_A\), so its fraction ring is \(D_A\).
The series substitution preserves lower bounds and agrees on inverses.
The coefficient induction of C1431 uses finite expressions and this cyclic presentation, with no finite generation requirement on \(A\).
It gives the stated bound after rescaling degrees, also for \(C\) with its own scale.
A side with zero image has only degree zero, including on formal labels.

At fixed total degree the lower bounds leave finitely many pairs, and the product vanishes coefficient by coefficient.
The left and right denominators of C1430 can be chosen in the respective endpoint rings, with their terms acting in \(D_H\) and \(D_J\).
Distributing at each end gives exactly \(\sum_{i,j}l_i z_{s-i-j}r_j\) for the chosen presentation.
Only finitely many resulting degrees survive after clearing.
Thus membership of all \(z_s\) in \(M\) would imply membership of \(lzr\), hence of \(z\) by the two outer inverse actions.
No projection on the balanced quotient or infinite sum there is needed.
For a surviving relation outside \(M\), equality of a child's weight forces both formal degree sets to be singletons, hence a unique contribution.
Deleting a child or replacing it by finitely many smaller ones strictly decreases the ordered tree.
Minimality and the endpoint normalizations now force all endpoint degrees to vanish.
The middle degrees coincide and include zero, contradicting surjectivity on \(P\).

**Consequences.**
In the Hughes-free locally indicable case only \(P=1\) is exceptional, with multiplication over \(E\) an isomorphism.
The equality \(h_1gJ=h_2gJ\) holds exactly when \(h_2^{-1}h_1\in K_g\), verifying the summand bases on the indicated sides.
Since \(D_{K_g}\subseteq u_gD_Ju_g^{-1}\), both actions exist, and balancing for \(d\ne0\) at \(a d^{-1},d^{-1}b\) gives balancing for its inverse.
Thus (2) retains all the summands simultaneously.
The identity summand extends a right basis over \(D_{H\cap J}\) to one over \(D_J\) in that tensor product.
Applying independence to \(1,a\) for \(a\in D_H\setminus D_{H\cap J}\) proves the intersection equality without assuming it.
For (1) the same basis of \(R_H\) as a right \(R_{K_g}\)-module makes a restricted free resolution free.
The right and left division-space decompositions reduce each summand to copies of positive self-Tor for \(K_g\), since direct sums are exact.
Every cyclic test there is a test in \(G\), so C1431 applies even for infinitely many cosets and arbitrary subgroup ranks.

**Sources and scope.**
I checked the cited C1430 and C1431 arguments at the interfaces used, including the [tree rules](../literature/JZLA20/Yin_U001.md#rational-complexity), [cyclic condition](../literature/JZLA20/Yin_U001.md#hughes-free) and [Corollaries 6.2–6.3](../literature/JZLA20/Yin_U001.md#atiyah-proof) in the recorded source inspection.
The latter cover the asserted conjugation-stable fields.
For an actual division closure assumed to be a division ring, [subgroup restriction](../../claims/Yin_C_A0513_v1.md#the-rank-reduction) and the [bounded Fourier coset calculation](../../claims/Yin_C_A1305_v1.md#one-free-quotient) give independence of all lift powers for any cyclic quotient.
Hence the exceptional finitely generated subgroups are exactly those with finite abelianization.
The comparisons with C158 and C664 match their statements and supply no premise.
I found no missing source input at this scope.
I did not re-audit the original external proofs or assess completion of a broader Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1432 statement](../../claims/Yin_C_A1432_v1.md#statement) | All subgroup pairs, general kernel generation, simultaneous injectivity, independence, intersection, positive Tor and actual division closures. |
| [Finding](#finding) | [C1432 argument](../../claims/Yin_C_A1432_v1.md#argument) | Full proof from translation and two endpoint normalizations through cyclic descent, double cosets and the restricted free resolution. |
| [Finding](#finding) | [C1431](../../claims/Yin_C_A1431_v1.md#decision-reviewed-positive-tor) | Restriction of labels, homogeneous term bounds and weight, positive self-Tor for the intersections and actual group-ring specialization. |
| [Finding](#finding) | [C1430](../../claims/Yin_C_A1430_v1.md#decision-reviewed-bar-heights) | Skew series and finite common denominators on opposite sides in the detection argument. |
| [Finding](#finding) | [C158 v3](../../claims/Yin_C_A0158_v3.md#statement) | Comparison only with the affiliated intersection statement. |
| [Finding](#finding) | [C664](../../claims/Yin_C_A0664_v1.md#statement) | Comparison only with multiplication for commensurated subgroups in the tree setting. |

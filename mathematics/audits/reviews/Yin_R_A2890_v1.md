---
author: Yin
---

# Total path length, finite actions and the loss of precision in C2900 v1

## Finding

At 2027-01-01T09:43 UTC an isolated agent for Yin independently checked the entire [statement](../../claims/Yin_C_A2900_v1.md#statement) and [argument](../../claims/Yin_C_A2900_v1.md#argument) of C2900 v1.
The reviewer had no part in developing the proof.
The initial inputs were the fixed claim, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), the indicated mathematical sections of C2899 v2 and C2616 v1, and the geometric source and its [source unit](../literature/Ope26g/Yin_U001.md#the-complete-support-proof-mechanism).
These inputs contain references to earlier reviews and the source unit mentions an earlier verdict on Ope26g.
No prior R, development record or author defense was consulted, and no earlier verdict is used here.

The argument establishes both assertions about primitives and the completed path test, including (4) and (5) at two.
I found no unresolved mathematical or source gap in that scope.
The reference to C2616 in the opening paragraph requires the nonzero class sum in the statement, supplied in the torsion-free zero-trace application.
The general exponential norm bound by itself makes no such assertion.

### Geometric inputs

I checked [Ope26g, 24 September 2026, pp. 6–21](../../literature/pdf/Ope26g.pdf#page=6) against the uses in the argument.
The connected-support hypothesis in Theorem 2.1 requires the changes to Sections 3 and 6 made in C2900.
The distance estimate (3.3) finds one nearby support vertex, and the tree bound then controls every vertex of a containing top simplex within a further \(nL\) steps.
This proves that each closed metric ball meets only finitely many simplices and gives the finite set in Lemma 6.1 with graph radius \(\lceil 2R\sqrt n\rceil+nL\) around the original vertices.
Restricting to this finite subcomplex preserves the whole component containing the specified barycenter, so a finite clopen partition determines its label.
Freeness on vertices bounds both simplex stabilizers and the set of translates meeting any fixed compact neighborhood.

The tree basis is unimodular by the triangular change from root paths.
Giving its vectors lengths \(d_i\) multiplies the volume by \(\prod_i d_i\le L^n\) and bounds every unit directional derivative along that orthogonal basis by \(1/\sqrt n\).
All admissible trees together are invariant under the simplex stabilizer.
A traversal along shortest paths with marked positions recovers the prescribed vertex set even when it passes through extra vertices.
Writing \(a=2D+2\), the count \(a^{2nL+1}\) allows termination and the marks.
The volume ratio in (6) is bounded by
\[
 (n+1)D^{\lfloor R\sqrt n\rfloor+1}a^{1-2n}4^{-n}.
\]
Its logarithm tends to minus infinity since \(R=O_D(n^{1/8}\log n)\).
All later estimates may fix this \(n\) before taking the tolerance to zero.

### Separation and the two coefficient rings

The refinements in Lemmas 4.2–4.4 use locally finite cuts and finitely many distance branches on each original simplex.
Avoiding constant levels on the faces of both triangulations ensures dimension drop and zero overlap in the area comparison, including the empty overlap in dimension zero.
The initial covering and the replacement preserve the diameter bound by connectedness across level sets.
For the finite parameter, two translated copies of a singleton times the closed ball could meet only if the relative element fixed the singleton and moved the center by at most \(2R\).
This is exactly the exclusion needed in (5.4).
The compact free parameter of Lemma 4.1 gives the corresponding finite clopen partition in the rational argument.

For each representative \(\sigma\), the map \(h\mapsto h^{-1}\sigma\) has fibers of size equal to the stabilizer order, cancelling the reciprocal weight in (5.2).
The local comparisons therefore count each piece once.
Slicing in each tree metric before averaging preserves (5.8), and iterated dimension drop removes proper original faces from the measured dimensions.
The near-minimum inequality holds against every allowed replacement with the preceding stages fixed.
It thus applies to the clopen event chosen from the final point set, giving \((A_n-V_R)M_0(r)\le\epsilon E_n\) on each atom.
Finite covers and partitions are independent of \(\epsilon\).

Equal levels on nested faces give identical component labels, hence zero exterior product.
A surviving flag starts in \(Z_0\) and its \(i\)-face lies in the unique stage-\(i\) carrier of that point by (4.2).
There are at most two continuations across a facet in this single affine carrier, independently of branching elsewhere.
The \(2^n\) bound and the finite vertex set thus suffice for convergence of evaluations of the real averaged map.
The orientation-weighted stabilizer average of Lemma 6.3 gives equivariance of the homotopy before passage to coinvariants.
Vanishing on rational cycles follows by extending coefficients to the reals, and factoring the rational functional through the rational boundary image gives a rational primitive.

On the finite uniform parameter space every count must vanish once its expectation on each top representative is less than \(1/|\Omega|\).
Condition (2) makes the stabilizer of a parameter together with a component trivial by the component diameter bound, and likewise for a parameter together with a simplex by its barycenter.
Thus component vertices and oriented cone fillers can both be transported integrally.
The maps preserve augmentation, so the residual is a cycle starting in degree zero.
Each top map vanishes because no full flag can start at level zero.
Summing the homotopy identities and applying the cocycle gives the required integral primitive of \(|\Omega|\Phi\).
The connected one-skeleton has finitely many edge choices at the finitely many representative vertices, giving generators of the component stabilizer by lifting paths.
Translating the witness in (2) to a compact representative leaves only finitely many possible conjugated elements.

### Path weights and the application

I used [C2899 v2](../../claims/Yin_C_A2899_v2.md#actual-finite-truncations) for its integral detector and exact evaluation (1) on the completion.
The Pfaffian is formed with \(2\beta\), so the evaluation equals \(\lambda\) without a dyadic denominator.
For fixed length, the increments determine at most one lift orbit.
Boundedness and decay of the coefficients give unconditional convergence for the detector and each projected face coordinate.
The retained list is finite modulo translation and the projected path with its closing edge removed satisfies (1) of C2900 on distinct vertices.
Each omitted trace product has valuation at least \(s_n\), allowing all \(n+1\) factors to lose \(B_0\) each.
For \(s_n>\ell\) the retained evaluation has valuation exactly \(\ell\).

Twisted rotation preserves the cutoff, and shifting the even list of retained vertices past \(i\) positions contributes the deletion sign \((-1)^i\).
This comparison uses all weighted tuples before projection, including repeats.
In the unrestricted first deletion the two adjacent increments convolve to \(E^2=E\), with no orbit multiplicity since a retained lift has trivial translation stabilizer.
Rotation negates the resulting even exterior chain, so it vanishes coordinatewise over \(\mathbb Q_p\), including at two.
Subtracting omitted terms gives precision \(s_n\) for the first deletion.
Projection onto the surviving oriented orbits preserves the image lattice, with sign-reversing orbits zero over the field.
The full boundary gains \(v_p(n+1)\), and applying any primitive gives (4).
The leading term \(\eta nL\) dominates the linear losses in every sufficiently large even dimension.

There are finitely many component orbits, so smaller valuations on all components would give a global primitive with smaller loss by taking the maximum over the direct sum.
This proves (5), allowing the possibility that no such finite action exists on the obstructing component.
When \(H\) is locally finite, its finitely generated component stabilizer is finite.
For order \(q\), averaging the \(q\) lift exponents defines the asserted homomorphism because multiplication permutes the summands.
An element of its kernel has trivial \(q\)-th power, hence is trivial in the torsion-free case.
The image contains \(\mathbb Z\) with index \(q\) inside \(q^{-1}\mathbb Z\), giving the root in the specified preimage.

For [C2616 v1 (1)](../../claims/Yin_C_A2616_v1.md#statement), bounded weighted norm supplies \(B_0\) by taking the nonnegative part of its base-\(p\) logarithm.
Regrouping the trace by conjugacy classes in the support group gives total \(k\ne0\) in \(\mathbb Q_p\) and identity contribution zero under the string hypothesis.
Torsion-freeness makes any nonidentity class so detected eligible.
This use works separately at each denominator prime.
I accepted the stated upstream results as supplied, checking their applications and the modified arguments here without recertifying their full proofs or further references.
The test gives a necessary loss and a conditional obstruction, leaving the string and both torsion-free questions of A0006 v2 undecided.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2900 v1 statement](../../claims/Yin_C_A2900_v1.md#statement) | All geometric and completed path assertions, quantifiers and conditional consequences. |
| [Finding](#finding) | [C2900 v1 argument](../../claims/Yin_C_A2900_v1.md#argument) | Entire proof, source adaptations, finite averaging, boundary precision, stabilizers and roots. |
| [Finding](#finding) | [C2899 v2 statement](../../claims/Yin_C_A2899_v2.md#statement) | Detector normalization, path and lattice conventions, exact evaluation and class sum. |
| [Finding](#finding) | [C2899 v2 argument](../../claims/Yin_C_A2899_v2.md#argument) | Applicability of the lift, rotation, deletion and augmentation arguments. |
| [Finding](#finding) | [C2616 v1 statement](../../claims/Yin_C_A2616_v1.md#statement) | Weighted idempotent and trace hypotheses at the specified positions and primes. |
| [Finding](#finding) | [C2616 v1 argument](../../claims/Yin_C_A2616_v1.md#argument) | Weighted norm, augmentation and trace interfaces used for the string. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Comparison of scope only, without a completion review. |

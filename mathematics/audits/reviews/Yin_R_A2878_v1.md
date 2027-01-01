---
author: Yin
---

# Independent review of the simultaneous orbit tests in C2889 v1

## Finding

On 2027-01-01T07:17 UTC an isolated agent for Yin who took no part in the proof development checked the entire statement and argument of C2889 v1.
The agent received the fixed claim with its introduction, the task contract and the upstream sections listed below, without prior assessments, reviews, development discussions or defenses.
The upstream results were given inputs whose applicability was checked here.

The argument establishes the stated necessary conditions, including the choice of a common label and the example showing insufficiency.
The existence assertion concerns some double coset and some lower position \(j\).
The tests then apply separately to every such choice with nonzero augmentation, without assumptions on intersections of the placements.

### The two quotient actions

Conjugating \(A_1\) from C2532 v2 by \(U\) gives \(D(H_1)\), and conjugating the middle diagonal gives the two indicated placements of \(H_0\).
Thus \(C'\) is supported in \(E\), so commuting with \(C'\) holds separately on each double coset.
At augmentation the two eigenvalues of \(D(1)^*D(1)\) are the roots of \(t^2-3t+1\).
If the entire upper right block vanished, the first diagonal block of the augmented square root would preserve a real space of dimension fifteen and square there to the negative scalar \(1-\lambda_+\).
Its squared determinant rules this out, giving the required nonzero contribution.

For \(j\ne s\) in the lower positions only \(g_j-1\) contributes to the shear correction on the input point mass and the adjoint correction vanishes.
For \(j=s\) the shear correction vanishes and every \(g_i^{-1}-1\) acts first in its adjoint term, annihilating the point mass.
The \(N\) groups in \(K_j\) ensure that \(B_0^*B_0\) acts there by its augmentation on the relevant lower block.
These checks apply in all three placements.
Summation on finite supports commutes with the left action on passing to either quotient, and killing the first fifteen shear generators removes every coupling between the two blocks.
This proves (4) with augmentation preserved and with the asserted map from \(Y_{q_*}\) to \(Y_q\).
For \(b=q_*,q\), the equality \(lx=n x k\) with \(n\in\ker b\) and \(k\in K_j\) is equivalent to \(n^{-1}l\in B_x\) for some such \(n\).
Hence the stabilizer is \(b(B_x)\), even when \(K_j\) is not normal.

### A common orbit and a common label

In \(Q\), augmentation of each tensor matrix gives \(I_{15}\).
The spectrum of \(L_\nu\) lies in \([1/5,1]\), so \(t_\nu\ge I\) with equality space precisely the fixed vectors of the pair.
Using \(\operatorname{tr}(D(s)^*D(s))=s^2-2s+4\) and \(\det D(s)=s\) gives the claimed factorization at \(\lambda_-\).
For \(D(s)^*D(s)-\lambda_- I\) the first leading minor is positive and the determinant vanishes on \(s\ge1\) only at \(1\).
Consequently equality at the lower endpoint forces the first pair to fix the coefficient vector.
Both components after applying \(D(1)\) are nonzero scalar multiples of that vector, forcing invariance under the other two pairs as well.
This comparison needs no commutation across placements.
For the other eigenvalue, \(10^\ell L_\nu^\ell\) has integral entries on labels.
Including every incident output label makes the fixed finite support system exact, so conjugation over \(\mathbb Q(\sqrt5)\) applies to a basis of its real kernel and carries the rational invariance equations back unchanged.

Thus a nonzero orbit of \(Y_q\) has at most \(r\) points.
For every label above that orbit the coset map from \(q(F)/(q(F)\cap q(B_x))\) onto \(Q_0/q_0(B_x)\) is surjective because the pairs generate \(Q_0\).
For \(x\in E\) the latter stabilizer is trivial since \(K_j\le\ker q_0\).
The full inverse image of the chosen orbit in \(W_*\) is invariant under every pair and tensor group, and summation shows that the restricted columns cannot both vanish.
Hence (5) follows from (4) on this same inverse image, with either eigenvalue less than four.

Each \(R_\nu\) has norm at most the sum of absolute coefficients \(K\) and commutes with its own walk by the direct product construction.
Under the proposed small norm bounds on \(S\), factoring \(M_\nu^2/p^2-I\) uses the global bound \(2+K\) for \(M_\nu/p+I\).
The first term of (5) gives \(\|a-b\|\le 2/(p(1-K\eta))\le3/p\), hence \(\|a\|\ge(1-3/p)/2\).
Applying the small norm bound to \(a\) and the global bound to \(d/p^2-a\) gives
\[
 \|M_{0'}d/p^3\|\ge (1-K\eta-1/100)\|a\|-3(1+K)/p^3.
\]
This exceeds \(1/4\) for large \(p\) depending only on \(K\), contradicting (5) without restricting the support of \(d\).
Finite dimensionality on \(S\) gives attainment, and the orthogonal decomposition into pair orbits gives a component meeting (2).
Any supporting label of that component lifts to a member of \(\Sigma\) above the chosen orbit, so (1) holds for the same \(x\).

Positivity gives \(\langle L_\nu^\ell w,w\rangle\ge\eta^2\), and \(\|w\|_1\le\sqrt r\) gives the pointwise threshold \(A\).
The two squared differences total \(10\langle(I-L_\nu)z_*,z_*\rangle\), bounded by \(10/(2\ell+1)\) by the displayed scalar inequality in C2889.
If the orbit has more than \(4/A^2\) points, a shortest exit path from the indicated point uses at most that many edges and repeats no edge.
Its squared endpoint difference is at least \(A^2/4\), so Cauchy–Schwarz gives \((2\ell+1)A^4\le160\).
Substituting \(A=\eta^2/\sqrt r\) gives exactly (3), including the alternative for a small orbit by the same stabilizer calculation.

### Characters, sources and limits

On \(B_x\) the right character vanishes because \(x^{-1}B_xx\le K_j\).
Finite index forces the left character to vanish on all of \(Q_0\) by taking powers, proving injectivity and the trivial intersection of the images.
In the tree example killing the tensor groups removes the edge relations, so after also killing the lower groups and shears the quotient retains two free pairs for the two distinct copies with \(z=e\).
This gives four independent characters and justifies the stated exclusions.

The normal form input in C377 v3 covers the free product and the HNN extension identifying two free subgroups of rank four.
The direction \(xK_sx^{-1}\supseteq F\) gives the claimed singleton tests.
Base injection preserves the two separate tensor factors.
If the least stable-letter length among all conjugates is positive, a reduced word attaining it has reduced positive powers since a pinch at a join would lower that minimum.
This excludes torsion outside conjugates of the torsion-free base.
The two distinct tensor embeddings and the repeated identical embedding therefore meet the free product case of C2887 v1 in this overgroup.
It excludes a real predecessor even though the singleton passes the tests.
The singleton is test data and need not occur in a solution.

The cited input construction, normal form and exclusion cover their uses.
I found no missing substantive source in this argument.
This review uses the normal form at the scope recorded in C377 v3 without a fresh inspection of DW13 or independent certification of the upstream proofs.
It leaves existence for general placements and both lower-bound questions in A0006 v2 unresolved.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2889 v1 statement](../../claims/Yin_C_A2889_v1.md#statement) | All placements, quotient and support quantifiers, simultaneous bounds and insufficiency. |
| [Finding](#finding) | [C2889 v1 argument](../../claims/Yin_C_A2889_v1.md#argument) | Complete proof including the character test and torsion-free example. |
| [Finding](#finding) | [C2532 v2 statement](../../claims/Yin_C_A2532_v2.md#statement) | Group, embeddings, conjugation and real predecessor equation. |
| [Finding](#finding) | [C2532 v2 argument](../../claims/Yin_C_A2532_v2.md#argument) | Tensor matrix, direct factors, shear rows, augmentation and embedding of the input subgroup. |
| [Finding](#finding) | [C2887 v1 statement](../../claims/Yin_C_A2887_v1.md#statement) | Exclusion for two separate tensor factors with one repeated placement in any overgroup. |
| [Finding](#finding) | [C377 v3 normal form](../../claims/Yin_C_A0377_v3.md#normal-form-source) | Applicability of the recorded reduced-word and injection results. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Comparison of scope only. |

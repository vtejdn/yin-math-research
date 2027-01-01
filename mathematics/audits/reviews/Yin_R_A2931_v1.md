---
author: Yin
---

# Moving abelian subgroups under the two order inequalities

## Finding

At 2027-01-01T18:46 UTC I independently checked the entire [statement](../../claims/Yin_C_A2941_v1.md#statement) and [argument](../../claims/Yin_C_A2941_v1.md#argument) of C2941 v1 for Yin.
I worked in a separate agent context and took no part in developing the proof.
I received the fixed mathematics, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), the specified dependencies and the BQ16 passages for an initial review, without prior assessments, reviews or development discussion.
I find the claim proved at its stated scope.
I checked the applicability of the upstream arguments used here and found the source support sufficient.
This finding does not re-audit the full upstream chains or establish either determinant bound in the contract.

### Return products and fixed lengths

Choose one nonempty positive path to the identity from each state in the finite quotient.
Their maximum length and minimum probability give the exponential tail by iteration over blocks.
Independence of the unused letters at each return makes the successive word and length pairs independent and identically distributed.
The transition labels \(b_i^{-1}s b_j\) telescope in the order of multiplication on the left.
Each is a quotient of two positive loops, and inverse edges give inverse labels.
Hence the first returns generate \(H\) as a group, and the finite transition list gives the claimed linear bound on the log norms of a return and its inverse.
In any invariant finite union of nonzero proper subspaces each return would permute the components of maximal dimension, by invertibility and the finite union argument over \(\mathbb R\).
The whole group would then have a finite orbit of a proper nonzero subspace, contradicting irreducibility on its stabilizer.

I accept [Benoist and Quint, BQ16, arXiv:1603.09086v1, Theorem 4.11(a),(c)](../../literature/pdf/BQ16--arxiv-v1.pdf#page=26) as an established input.
I checked reprint pp. 1–2, 20, 25–28 and 30, including the cocycle and operator norm conventions and the distinction in Example 4.15.
I did not audit the complete source proof.
With one real space, strong irreducibility and the second log moment suffice for (4.22)–(4.23), with uniformity in the starting direction in (4.22).
Part (c) gives nondegeneracy for unbounded projective image without an additional proximality or determinant hypothesis.
Rescaling by \(e^{-cL_i}\) preserves the subspace test and adds at most \(|c|L_i\) to \(\log N\).
Equation (4.23) implies convergence of the log operator norm divided by the return count to its drift.
For the rescaled product that limit is \(\gamma-c\ell=0\), fixing the centering in (4.22).

For bounded projective image, division by \(|\det B|^{1/\dim V}\) bounds both norms on passage to the compact projective closure.
Differences of exponents along converging powers give positive powers tending to the identity and hence inverses in the normalized closure.
The uniformly positive compact convex hull of the forms \(B^{\mathsf T}B\) for this group is preserved by congruence, so the unique maximizer of log determinant is invariant.
In its norm the rescaled log ratios add, with mean zero by the drift limit.
Positive variance gives limiting characteristic function modulus \(\exp(-\operatorname{Var}(X)/2)<1\) at frequency one after normalization, excluding a point mass.
Zero variance forces isometries on every first return, giving the asserted ratio for every positive loop, including in dimension one.

The return count need not be independent of the matrices.
The variance of each sum of lengths at the two deterministic endpoints in (4) is \(O(n)\), while the gaps of the means from \(n\) are asymptotic to \(K\ell\sqrt n\) for fixed \(K\).
In (5) the direction at a deterministic left endpoint is independent of future pairs.
Uniform tightness from (4.22) makes an increment over \(l=O_K(\sqrt n)\) steps negligible on the \(\sqrt n\) scale, using the moment bound for bounded \(l\).
At fixed mesh parameter there are boundedly many such grid comparisons.
The sum of \(\log N(M_i)\) on each piece divided by \(\sqrt n\) has variance \(O_K(n^{-1/2})\) and mean at most \((\epsilon+2/\sqrt n)\mathbb E\log N(M_1)\).
Sending the mesh parameter to zero and then allowing \(K\) to grow gives the claimed replacement of the random index.
On the return event the centering is exactly \(cn\).
The joint probability in (3) is bounded by the unconditional mass of a shrinking interval for \(Y_{R_n}/\sqrt n\), uniformly negligible by tightness and continuity of the Gaussian limit even for periodic returns.

### Actual differences and the two classes

The [commensuration argument of C2776](../../claims/Yin_C_A2776_v1.md#the-action-on-rational-vectors) works on the whole class stabilizer by composition on finite-index domains.
Minimal rational dimension forces \(L\cap V'=0\) since \(H\) has finite index and \(V'\) spans its real extension.
Maximality of \(L\) excludes a proper nonzero invariant subspace of the quotient for every finite-index subgroup of \(H\) by taking its inverse image.
Thus one can fix \(z\) before choosing either density or difference constants.
Selecting one quotient state and prefixing a fixed return path costs only a constant factor in density.
At each resulting length a common power gives an additive injection of the commuting subgroup into rational vectors by torsion-freeness.
Its generators map to the commensuration images of \(z\) in \(V'\), so projection preserves every difference and equality.
The [two-word bound of C2773](../../claims/Yin_C_A2773_v1.md#cyclic-stabilizers) uses only the cyclic point stabilizer here, since two distinct equal-length positive words have quotient with exactly two cyclic sign changes after reduction, precluding a proper power.

In (2) each disjoint translate has at least \(|B|/2\) elements of \(B-B\), so at most \(2D+1\) annuli cover the upper half of the radii.
One annulus contains at least \(|B|/(4D+2)\) points, hence a fixed positive fraction of all words since \(|B|\ge c_2 2^{n-1}\), contradicting (3) with \(L=\log 3\).
In the similarity case a nonzero difference on at least \((|B|-1)/D\) pairs gives as many distinct first coordinates on a lower-dimensional sphere, with difference ratio at most \(2D^2\).
The point case terminates the induction, excluding exponential growth on one sphere.

The hypotheses and trace in [C2898 (1)–(3)](../../claims/Yin_C_A2898_v1.md#actual-cosets-and-common-suffixes) agree exactly.
For \(A=xS\) with \(S\) contained in the abelian group \(L_{g,n}\), \(AA^{-1}=x(A^{-1}A)x^{-1}\).
The two generator lists therefore give commuting images with the required difference bound at exponent \(2k_z\) for every fixed \(z\) in the respective groups.
The suffix length is fixed, so the bound remains proportional to the number of possible prefixes.
This applies to the witness in every nontrivial subgroup of either free abelian group.
The [common word in C2898](../../claims/Yin_C_A2898_v1.md#remembering-the-basepoint-of-each-coset) transports exactly these two classes to the first and third coordinates, preserving infinite \(F\)-orbit and giving finite \(\Lambda\)-orbit.

The inclusion \(a^{-i}\Lambda a^i\le\Lambda\) makes each \(E_i\) invariant, and \(a^{-1}b\in\Lambda\) gives the common shift.
An overlap reduces to one with \(E\), where transitivity and equal finite cardinalities give a period and hence a finite \(F\)-invariant union.
For the minimum rank choice, rank one is excluded by the cyclic class stabilizer in C2773 and the noncommuting powers in every finite-index subgroup of \(\Lambda\) in C2776.
A nontrivial intersection is infinite by torsion-freeness and remains commensurable with the intersection after replacing either representative.
Its class therefore has finite orbit from the finite orbit of the pair.
Using representatives inside images of \(J_g\) puts it in the minimizing family, and equal full ranks would make the original classes equal.
This proves trivial intersection for distinct classes of the selected sequence.

Positive limsup would force infinitely many classes with finite \(\Lambda\)-orbit and infinite \(F\)-orbit.
Since \(p(t)\ge0\), either stated restriction gives \(p(t)=o(1/t)\).
For the [C2771 Gram calculation](../../claims/Yin_C_A2771_v1.md#the-gram-equation), put \(q=|\lambda|\) and take the two inverse letters as \(\alpha,\beta\).
The two products with the adjoint yield \(C=q^2\), and equal support traces give injectivity of \(A^*\), hence positivity of the identity coefficient by testing on vectors supported at the identity.
In [C1327 (4)–(5)](../../claims/Yin_C_A1327_v1.md#two-products-with-given-marginal-laws) the scalar loss is \(\log q\) and both marginal singular laws are those of \(P^{1/2}\).
Using the cutoff \(t/2\) there and multiplying the normalized trace by \(k\) gives \(\liminf t p(t)\ge k\log q>0\), since the closed upper endpoint only enlarges the mass.
This contradiction excludes the stated identities while leaving integrability undecided.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2941 v1 statement](../../claims/Yin_C_A2941_v1.md#statement) | All quantifiers of (1), the two classes, disjoint sequences, intersections, tail and Gram conclusions. |
| [Finding](#finding) | [C2941 v1 argument](../../claims/Yin_C_A2941_v1.md#argument) | Whole argument including the fixed-length dichotomy, BQ16 applicability, actual group differences and all downstream deductions. |

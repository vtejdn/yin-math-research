---
author: Yin
---

# Independent review of the uniform logarithmic tail for finitely occupied sites

## Finding

At 2027-01-01T23:53 UTC an isolated agent for Yin independently checked the full statement and argument of C2985 v1, including the two criteria for (1), the constants in (2)–(3) and the application to rectangular factors.
The reviewer had no part in developing the proof and received the fixed mathematics, the Task contract and the applicable rules without development discussion, assessments or prior review findings.
The proof establishes the claim as stated.
The cited project results were checked for applicability at the interfaces below, including the changes to the proof of C2984.
The new steps use no further external theorem requiring verification.
This finding does not re-audit the entire upstream chain or certify the scope of any literature search.

### Stabilizers and compression

For fixed target \(v\), the coordinate images commute across distinct sources and generate \(B_0\) by surjectivity and finite support.
If an element fixing \(v\) moves \(u\), the image from \(u\) coincides with one of its commuting partners, so it centralizes all the images.
If instead an element fixing \(u\) moves \(v\), lift an arbitrary lamp at \(v\) alone.
At the moved target the contribution from \(u\) is the inverse of the product of the other contributions, hence centralizes the whole image from \(u\).
That contribution is unchanged at \(v\), where all other contributions also centralize the image.
This proves centrality in both cases, so the stated homomorphism condition suffices.
A commuting permutation sends a site to one with the same stabilizer by equivariance in both directions.

Under (1) the occupied stabilizer set can only shrink under each extra automorphism, and applying its inverse gives equality.
Thus both parts of the site splitting are preserved.
The union of the supports of a finite orbit is finite and invariant, and a finite support on finite orbits has only finitely many translates.
This identifies \(K\), and left multiplication removing the \(J\)-component followed by removal of the finite-orbit coordinates gives the unique representative since \(K\) meets the summand on \(\Omega_i\) trivially.

For the action on stabilizers by conjugation, the occupied set satisfies all four conditions of C2983 (7), including inversion in the semidirect product.
Take \(C\) to be the subgroups with finite conjugacy orbit in this set of stabilizers.
Every coefficient in \(\mathcal N(K)\) uses only labels over \(C\).
The term indexed by \(i,j\) has Fourier support in \(K g_i g_j^{-1}K\), also for bounded coefficients by applying the factors to the identity columns and taking closed coordinate subspaces.
Hence the exceptional set \(F\) of C2983 has size at most \(s\).
With \(D=G_*\) and \(H=G_{C\cup F}\) in that claim, its kernel equality and first nonzero cut bound apply with length at most \(36s^4\), including the empty word for \(F=\varnothing\).

Restriction is bimodular over \(\mathcal N(K)\), so only pairs in the same right \(G_*\)-coset survive.
Within each block the common right factor cancels in the Gram product.
Disjoint groups of columns prevent cross terms between blocks, even when equal positions are collected.
The resulting \(m'\le m\) distinct positions have width \(mw\), remain on the original union of sites and have distinct \(K\)-cosets.
Their off-diagonal ratios have infinite orbit because they have nonempty support on infinite-orbit sites.
The retained sites have stabilizers with finite conjugacy orbit.
The diagonal is still \(E_K P\) by nested restriction, so the inverse word average is unchanged.

### Operator coefficients and counting

For a subset of the new ratios, \(W_0\) is the kernel of the permutation action of \(W\) on their finite support union.
It has finitely many conjugates since it is the intersection of the normal \(\Gamma_0\) with finitely many site stabilizers of that kind.
If \(gWg^{-1}\subseteq W\), some positive power of \(g\) normalizes \(W_0\), so the corresponding nested conjugate of \(W\) has the same finite index over \(W_0\) as \(W\).
Equality at that power forces equality at the first step.
This also covers the empty subset and gives the strict chain bound of C2984 by its partition argument.

Projection onto the summand on \(\Omega_i\) together with \(J\) is a homomorphism to the corresponding semidirect product.
Then \(L_H\) is the preimage of its \(H\)-fixed subgroup, contains \(K\) and increases when \(H\) decreases.
Since \(\Gamma_0\) is normal and fixes the coefficients as operators, it also fixes every translate of each coefficient.
Restriction to \(L_H\) therefore keeps exactly the pairs with \(H\)-fixed translated ratio and the result is \(H\)-invariant.
This suffices for the right coset function, and compression of all three forms to the same coset blocks gives C2984 (4) by Cauchy–Schwarz.
At rank zero only the diagonal remains.
On \(Wg_0\) the retained block operators are constant, and a newly joined pair gives \(y\) fixed by \(H\) but moved by \(W\).
Thus \(W\cap\operatorname{Stab}(y)\) strictly decreases \(W\), still contains \(H\) and joins at least two blocks.

For tested trace \(p\ge u>0\), the preceding rank estimate at \(u/2\) retains trace \(p'\ge p/2\) on the spectral cut in the tested corner.
The inverse square root there normalizes the diagonal to trace \(p'\), so cancellation below \(p/4\) forces a correlation of size at least \(p'/(2(m')^2)\).
With divisor \(k\) on the \(mw\) coordinates, the phase alignment and singular cut of C2981 give scalar mass at least \(kp'/(16(m')^4mw)\) at threshold \(1/(4(m')^2)\).
Hence the same count and finite support energy estimate of C2984 apply.
Increasing \(m'\) to \(m\) and the depth to \(m^m-1\) increases or preserves \(h_j,D_j,C_j\) and decreases or preserves \(\kappa_j\) and the singular threshold.
Both decreases can only enlarge the eligible cardinalities for \(N\) on this same list, and \(N\ge1\).

### Tail and loss

With the discrete length and the full support of size \(q\), the tuple multiplicity in C2982 is one and \(|A_h|=q\).
For \(n\ge n_0\), \(n^{-1/2}\le\delta/2\) and \(q^2n^{-1/(2q)}\le s^2n^{-1/(2s)}\le1\).
Taking \(h=\lfloor n^{1/(8s)}\rfloor\) bounds the base in C2982 (5) by \(16\delta^{-2}s^2 n^{-1/(4s)}\le1/2\) and gives \(h\ge n^{1/(8s)}/2\).
An eligible \(n\ge n_0\) for \(N(\kappa_*p)\) therefore satisfies
\[
n^{1/(8s)}\le (2/\log 2)\big(\log(1/p)+\log(1/\kappa_*)\big).
\]
The stated \(M\) covers smaller sizes and the default value one, including an empty ratio list.
The finite projection estimate precludes a kernel for \(Y\), hence for \(P\).
For positive cut trace \(p\) of \(P\), the cut of \(Y\) has trace at least \(p\), so its projection estimate bounds \(2^{-l'}t-2d\) using \(N(\kappa_*p)\).
This yields \(t\le C(1+\log(1/p))^L\), also when \(D_*=0\).
Integrating the inverted bound with \(t=Cv^L\) gives \(eCL!\) for the normalized loss.

For C2980 v2 (7), the inverse words can average the finite tuple orbit uniformly and include the identity.
The invariant positive normalizing operator is injective by compression of \(X\).
The bounds by its square give contractive factors by the [dense range argument](../../claims/Yin_C_A2977_v1.md#factoring-out-an-invariant-form), valid for bounded coefficients, with the [inverse alphabet](../../claims/Yin_C_A2979_v1.md#common-smallness-for-the-finite-list).
Uniqueness preserves the tuple symmetry and cancellation gives the average with \(\beta=1/(m|I|)\).
The normalized Gram now has the proved tail, so its injectivity precedes the comparison of the polar factors.
Their initial projections are unchanged, so the new product of polar factors is the old product multiplied on the left and right by possibly different unitaries, preserving \(\eta\).
The finite cutoff estimate [C1327 (3)](../../claims/Yin_C_A1327_v1.md#two-products-with-given-marginal-laws) used in C2980 v2 (7a) permits the three square contractions with the normalized trace.
Thus \(0\le d-\eta\le\liminf t\,p_P(t)=0\).
Common initial projections make the product unitary, and square coisometries have full initial trace, giving the stated exclusions.
This conclusion addresses a restricted Gram identity and the normalized spectral estimate leaves the general individual and complexity bounds of A0006 v2 undecided.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2985 v1 statement](../../claims/Yin_C_A2985_v1.md#statement) | All action and coefficient hypotheses, uniform bounds, constants and exact identity conclusions. |
| [Finding](#finding) | [C2985 v1 argument](../../claims/Yin_C_A2985_v1.md#argument) | Whole proof, including both centrality cases, displacement, operator coefficients, counting, tails and polar loss. |
| [Finding](#finding) | [C2980 v2 presentation](../../claims/Yin_C_A2980_v2.md#two-tests-on-the-ratios) | Gram conventions, distinct right cosets, ratios and traces. |
| [Finding](#finding) | [C2980 v2 spectral hypotheses](../../claims/Yin_C_A2980_v2.md#the-spectral-estimate) | Contraction and (3)–(4) only. |
| [Finding](#finding) | [C2980 v2 identity](../../claims/Yin_C_A2980_v2.md#an-exact-identity-and-the-widths-of-its-factors) | Injectivity, widths, normalized loss and (7)–(7a). |
| [Finding](#finding) | [C2980 v2 argument](../../claims/Yin_C_A2980_v2.md#argument) | Restriction, initial and energy bounds, normalization and polar comparison. |
| [Finding](#finding) | [C2981 v2 normalization](../../claims/Yin_C_A2981_v2.md#normalizing-the-retained-sum-on-a-large-projection) | Corner trace, phase alignment and singular mass for the orbit count. |
| [Finding](#finding) | [C2982 v1 moment bound](../../claims/Yin_C_A2982_v1.md#counting-a-high-moment) | Finite support specialization of the selection and directed forest estimate. |
| [Finding](#finding) | [C2983 v1 cuts](../../claims/Yin_C_A2983_v1.md#two-cuts-and-the-kernel) | Common kernel, quadratic inequality and forward cut comparison. |
| [Finding](#finding) | [C2983 v1 displacement](../../claims/Yin_C_A2983_v1.md#how-to-choose-the-word) | Condition (7) and the infinite-orbit length bound. |
| [Finding](#finding) | [C2984 v1 statement](../../claims/Yin_C_A2984_v1.md#statement) | Subgroup test and recursive projection estimate (2). |
| [Finding](#finding) | [C2984 v1 argument](../../claims/Yin_C_A2984_v1.md#argument) | Strict chain, coset induction and constants with the changed restriction subgroups. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Comparison of scope and trace conventions only. |

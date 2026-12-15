---
author: Yin
---

# Independent review of paired site restoration with unrestricted complex directions

## Finding

At 2026-12-15T15:12 UTC a separate Codex reviewer for Yin checked the [15:09 candidate](../../claims/Yin_C_F0407_v1.md#decision-pairs-candidate) from the stated hypotheses through the parity argument.
The reviewer had no role in developing the proof and formed the findings from the claim, its mathematical inputs and the applicable Task scope without prior review verdicts, development dialogue or defenses.
The final text inspected includes the clarification in the probability argument that thinning is restricted to jointly good old sites, as in the cited one-site construction.

**Mathematical conclusion.**
The proof establishes (1) for every fixed \(r\ge\max(1,k-1)\) and \(b>0\), the stated least singular value bounds for \(k=0\) and for even \(k\) with \(r\ge3k\), and the necessary condition (3) at \(k=1\).
The joint spread and singular gap of the deterministic old system are assumptions here.
The result leaves open whether one small singular value persists for odd \(k\) and does not settle [the triangular array question](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg).

### Probability and choice of probes

Bounded second moments of the fresh row and column norms suffice for the high probability elimination event.
The discarded block has no singular value on the exponential scale in question.
For \(t=k-1\), the subspace obtained by deleting a column intersects the span of two bottom right singular vectors nontrivially, and deleting a row only decreases the image norm.
For \(t=k\) the whole reduced matrix is tested.
The bounded dimension and subexponential norm then give the claimed determinant bound.

For a jointly good position the retained second moment of \(\Delta\) is \((2+o(1))/n\) uniformly.
The lower cutoff loses at most \(n^{-2}\), and the upper tail requires at least one copy above \(\eta_n\), so independence and (4) of the one-site hypotheses bound that loss by \(o(1/n)\).
This validates thinning there, even for a law on a single real line in \(\mathbb C\).
All positions, including excluded ones, retain independent fair signs conditional on the pairs and thinning.
Only the homogeneous degree \(h=4rq\) can contribute to \(h\) distinct signs.
After removing the common factor \(\prod_{\ell=1}^h(|\Delta_\ell|/2)\), the terms containing \(S\) cost at most \(e^{-a_0 n+o(n)}\), negligible against \(e^{-c_0 n}\).
Terms involving \(D\) lose degree.

If (5) failed, the expected number of successful lists would be \(\gtrsim(np_n)^h\) along a further subsequence.
Pairs sharing \(l\ge1\) old sites number at most \(O(n^{2h-l})\) and require at least \(2h-l\) accepted positions.
Disjoint lists are independent, so the relative variance is \(O((np_n)^{-1})\).
With \(O(np_n)\) accepted positions each successful list rules out at most \(O((np_n)^{h-1})\) others in a greedy matching.
One real projection therefore has diverging matching rank after division by \(2^{-h-1}n^{-h}e^{-c_0 n}/\sqrt2\).
The projected test diameter divided by this scale tends to zero, contradicting a positive lower bound on the disk probability by the conditional sign theorem.

### Simultaneous tests and polarization

For each separate observation, joint spread at empty forcing and the two coefficient inequalities give successive distances bounded below by a constant times \(e^{-an}\).
The dimension is fixed, so a sufficiently small \(a\) gives each requested inverse bound, with only a constant probability cost for colors.
For the ordered products, disjoint color blocks ensure \(C_0^*C_0\succeq cI\) even after the separate adjustments forcing \(W^*C_0=0\).
The admissible exceptional fraction for the forcing set can be chosen after obtaining this positive proportion of lists.
Since \(MGC_0=C_0\), the polar frame of \(GC_0\) has residual supported there and the inverse Gram square root costs \(e^{o(n)}\).
Row basis selection on that frame thus gives the full product basis uniformly over qualifying first lists.

Negating (3) gives a fixed site with positive limsup probabilities at arbitrarily small tolerances by finiteness, hence at every positive tolerance by monotonicity.
For each finite stage the independent tests therefore have a positive joint lower bound on arbitrarily large sizes.
Collisions and the finitely many violations of (5) cost \(o(1)\) at that stage.
The diagonal choice gives subexponential entries for each fixed witness and inverse.
After diagonal extraction the logarithmic rates \(\rho\) add under products and satisfy \(\rho(u+v)\le\max(\rho(u),\rho(v))\).
The negative rates thus give a proper prime ideal, preserving inverse identities and killing every selected distinct-label coefficient.

Repeated observation bases survive every finite deletion.
For any nonzero functional on the first return block, the tests at length \(l\) give \(l\) independent scalar evaluations for every \(l\).
Vanishing on a product of two finite-codimension subspaces would bound the rank by the sum of their codimensions.
The reverse test gives the other projection in the same way.
Only the late arguments need the simultaneous minimizing subspace restrictions.
Making their observations zero, avoiding earlier labels and killing both orders of earlier returns incur only further finite codimension.
Every surviving determinant term must spend the \(2t\) early arguments on observations, leaving exactly one quadratic slot per late pair.
Substitution from the last pair backwards is valid because each slot depends linearly on the joint return and each substituted value is independent of earlier choices.
The two orders occupy distinct blocks, giving the stated factor \((2t)!(m-t)!\) in characteristic zero.

### Rank and parity

Both projections are onto, so the product of the two determinant polynomials is nonzero and the simultaneously invertible choices span the return space.
The Schur complement gives (9), including the empty minor contradiction when \(t=0\).
For fixed nonzero \(y\), every nonzero annihilator \(x\) forces the kernels of \(P_a^{\mathsf T}x\) and \(Q_a y\) on the observation space to coincide by inclusion and surjectivity.
Two independent annihilators would give different kernels by free choice of \(P_a\).
This gives the span bound \(k-1\) and, at \(k=1\), the dimension \(q\) contradicting the extra test.
A vector outside the current range obtained from a kernel vector gives a nonzero linear coefficient in a minor one size larger, so \(k-1\) pairs suffice for the rank bound.

Under failure of full rank, each unused pair maps the right null vector into a set spanning the whole range at rank \(k-1\).
The next \(k-1\) choices make the derivatives of the normalized rational null vector independent modulo its initial line.
For each remaining pair the determinant coefficient identity extends over the rational function field by clearing denominators.
The last equation of (11), tested on every matrix unit and the identity, forces both factors to vary by the same scalar.
Reading individual coordinates through the free \(P_a\) projection gives the constant map \(F\) on \(y(s)\).
The value and first derivatives then give the asserted identities on the whole space, and surjectivity onto \(Q_a\) forces \(F\) invertible.
For two pairs the proportionality factor is a rational root of a fixed characteristic polynomial and hence constant, so the same spanning argument gives a common right factor up to scalar.
Equation (11) gives \(U_{ab}^{-1}C_a=-J^{\mathsf T}\) with \(J=U_{ba}^{-1}C_b\).
Thus \(k/2\) of the at least \(r-2(k-1)\) unused pairs realize an invertible alternating matrix times \(F\) for even \(k\).

**Source scope.**
The cited [Meka, Nguyen and Vu theorem](../literature/MNV16/Yin_U001.md#matching-rank) matches the real multilinear polynomial, degree, coefficient threshold, independent signs and interval used above.
The review accepts the recorded 2016 journal statement on PDF p. 3 and does not re-audit its proof.
No unresolved source identification or applicability issue was found in the selected argument.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0407_v1.md#statement) | All hypotheses, fixed parameters, singular value conclusions and common tolerance for every new site in (3). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0407_v1.md#experiment) | Entire proof through parity, including minor transfer, top degree, jointly good positions, signs, counting and projection. |
| [Finding](#finding) | [Witnesses](../../claims/Yin_C_F0407_v1.md#witnesses) | Both observation bases and the ordered product tests of every fixed length. |
| [Finding](#finding) | [Field](../../claims/Yin_C_F0407_v1.md#field) | Subsequence quantifiers, simultaneous selection, prime ideal and the two stable spans. |
| [Finding](#finding) | [Polarization](../../claims/Yin_C_F0407_v1.md#polarization) | Disjoint supports, finite constraints, reverse substitutions and determinant multiplicity. |
| [Finding](#finding) | [Rank](../../claims/Yin_C_F0407_v1.md#rank) | Invertible block choices, Schur complement, graph relation, rank increase and boundary cases. |
| [Finding](#finding) | [Parity](../../claims/Yin_C_F0407_v1.md#parity) | Rational null vectors, proportionality, common factor and the even-dimensional sum. |
| [Finding](#finding) | [Old system](../../claims/Yin_C_F0405_v1.md#statement) | Gap, joint spread, coefficient inequalities, independence and cutoff without the pseudovariance hypothesis. |
| [Finding](#finding) | [Sign construction](../../claims/Yin_C_F0405_v1.md#signs) | Weighted directions, thinning and matching on distinct positions without the covariance estimate. |
| [Finding](#finding) | [Basis selection](../../claims/Yin_C_F0405_v1.md#linear) | Successive distances, inverse bounds, disjointness and order of exceptional fractions. |
| [Finding](#finding) | [Old reduction](../../claims/Yin_C_F0405_v1.md#reduction) | Singular bases, complementary inverse and norm control for a fixed number of new sites. |
| [Finding](#finding) | [Matching rank](../literature/MNV16/Yin_U001.md#matching-rank) | Meka, Nguyen and Vu, Theorem 1.6, journal PDF p. 3, applied at fixed degree \(4rq\) after real projection and rescaling. |

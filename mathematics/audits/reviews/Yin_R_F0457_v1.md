---
author: Yin
---

# Independent review of simultaneous row and column tests at half the determinant exponent

## Finding

At 2026-12-15T21:31 UTC an isolated Codex reviewer for Yin checked the full statement and proof of [F0453 v1](../../claims/Yin_C_F0453_v1.md#statement) in the working revision dated 2026-12-15T21:29.
The reviewer had no role in developing the proof and formed the finding from the candidate, its necessary inputs, the Task scope and applicable rules without prior review conclusions, development discussion or author defenses.

**Mathematical conclusion.**
Both bounds in (3) follow with the same exceptional set of at most twelve axes per ordered pair.
Only its first member needs to be usable.
The partition works for the whole finite family at each size, with uniform errors along any allowed sequence, including subsequences with \(t/n\to\infty\).
This is a deterministic implication under (1) and the stated structural hypotheses.
The review does not address how to realize those hypotheses probabilistically or infer convergence in Axis A.

### Holomorphic estimates and products

Nonvanishing of \(d\) at \(z_0\) ensures that the inverse exists over the meromorphic field and is regular at \(z_0\) since \(dH=J\).
The central adjugate identities hold even for \(s=0\) by polynomial continuation in \(A\).
Taking a single corner and its differences thus bounds every coefficient of \(df,dg\) in norm without bounds on \(b,c\).
The remaining contractions use the vector and operator norms directly, so even an arbitrary common matrix size introduces no dimension factor.

For a numerator with \(M=\sup_D|P|\ge e^{-C(t+n)}\), a drop to \(M e^{-cn}\) on a fixed positive area fraction would give a transfer error \(O(1+(t+n)/\log n)=o(n)\), a contradiction for fixed \(c>0\).
In the cited transfer proof rescaling removes the radius, the Taylor tail on the unit disk is bounded by \(e^B\) at the indicated degree, and each linear factor contributes bounded mean log deficit by local integrability of the logarithm and comparison at infinity.
These estimates hold for the present fixed \(\gamma>0\).
Taking a union over only a bounded number of exceptional sets gives simultaneous lower estimates, including for denominators by the bounds at \(z_0\).
Choosing a violating sequence would give the same contradiction regardless of the family sizes.

Cross multiplication therefore compares two numerator suprema up to \(e^{o(n)}\) whenever one is above a fixed finite exponential floor.
In (4) a violation forces both factors above such a floor by the upper growth bound, so their product can be tested at a common point.
For two forms the ordered cross products sum to a mixed coefficient, and multiplying them gives the product of the two diagonal coefficients.
If the largest product coefficient has modulus \(K\), each root satisfies \(|r|^2\le K|r|+K^2\).
Thus maximizing coefficients from different forms can be used together, including when \(K=0\).

### Corners and matching

Mixed differences control every off-diagonal entry on the positive axes up to a fixed factor.
Five diagonal entries exceeding the claimed scale by a fixed positive exponential factor would do so simultaneously after clearing denominators.
At that point the largest coordinate of a nonzero null vector would contradict strict diagonal dominance, whereas the cleared minor vanishes identically.
The single differences then recover the \(x_0x_r\) coefficients on the retained axes, and the base corner gives the \(x_0^2\) coefficient.

Deleting \(i\) from \(Y\) and from \(M\) gives respectively the common \(dD_i\) and the common \(d(sD_i+f_i g_i)\) after multiplication by \(B\).
Consequently the error in comparing \(df_i g_i\) with its primed counterpart retains the factor \(d_*\) from \(D_i=(dD_i)/d\).
The floor in \(d_*\) keeps \(\log\epsilon=O(t+n)\), and \(h\le(t-an)/2\) gives \(\epsilon\preceq e^{-(t+an)/2}\).
Both normalized scalar prefactors and their inverses are bounded in the quotient convention by (1).
After four deletions the product and sum errors thus bound
\[
 (P'-P)(P'-Q)=P'(P'+Q'-P-Q)-(P'Q'-PQ)
\]
at scale \(\epsilon\).
The form estimate matches one factor to precision \(\sqrt\epsilon\), and the sum matches the other.
The smaller error choice preserves this precision in fixed common representations.
Comparing through the reference costs at most eight axes since \(d_*\) is common.
Dense evaluations suffice for all suprema of holomorphic numerators, even if the original meromorphic data require omitting isolated poles from the dense set.
Finite ordering with fixed ties gives the asserted Borel choice.

### Recovering both tests

For \(U=[e_i,v]\) and \(V\) with rows \(u,e_i^{\mathsf T}\), the matrix \(I+VHU\) has rows \((A_1,uHv)\) and \((D_i,B_1)\) and determinant \(\Delta=d'/d\).
Multiplying out \(H-HU(I+VHU)^{-1}VH\) gives the inverse of \(Y'\).
Its two response identities and the correction \((g_i,q)(I+VHU)^{-1}(p,f_i)^{\mathsf T}\) to \(s\) give all signs in (6).
Both \(\Delta\) and its inverse satisfy the required bounds.

When \(d_*\ge e^{-2\delta n}\), the floor is inactive since \(t\ge an\) and \(\delta<a/10\).
Setting \(f_i\) and \(g_i\) to zero separately and applying (5) costs \(\sqrt\epsilon\) before division by \(D_i\).
Division therefore costs a net factor \(1/\sqrt{d_*}\le e^{\delta n}\) relative to \(e^{-t/2}\).

Otherwise the first usability test fails eventually.
The last line of (6) has corner bound \(\preceq e^{-t}\) and factors through \(g_i,f_i,p,q\), so four additional deletions suffice before either substitution.
Setting \(f_i=0\) leaves \(\Delta g'_i p\), and setting \(g_i=0\) leaves \(\Delta f'_i q\), each on its respective hyperplane.
One separating index survives the twelve deletions.
At \(z_0\) the upper bounds on \(f_i^0,g_i^0\) give separation of \(P,Q\) by at least \(e^{-t/2+\delta n-o(n)}\).
All normalization denominators have lower bounds at \(z_0\), so (5) costs only \(e^{-t/2-\delta n+o(n)}\) there.
The primed factors after substitution retain the separation by (1), and product division gives both remaining bounds \(\preceq e^{-t/2-\delta n}\).
Multiplication by \(d^2 f_i^0,d^2 g_i^0\) respectively restores exactly the two holomorphic expressions in (3).
If fewer than thirteen axes exist the second usability alternative is impossible, and empty retained sets impose no tests.

**Source scope.**
The cited local transfer proof, corner differences and block identities suffice at the scopes below.
The latter identities are algebraic over the meromorphic field and require none of the older analytic estimates.
No unresolved substantive external input or attribution was identified in this argument.
The Task link supplies context only, and this finding does not assess Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0453_v1.md#statement) | All hypotheses, uniformity, ordered pairs, common exceptions and Borel partition in (1)–(3). |
| [Finding](#finding) | [Products](../../claims/Yin_C_F0453_v1.md#proof) | Adjugate bounds, simultaneous attainment, quotient and product estimates, rank and corner recovery. |
| [Finding](#finding) | [Matching](../../claims/Yin_C_F0453_v1.md#classes) | Shared cofactor, error scales, normalization, reference orientations and eight deletions. |
| [Finding](#finding) | [Extraction](../../claims/Yin_C_F0453_v1.md#row) | Rank-two identities, both alternatives and substitutions, final exponents and twelve deletions. |
| [Finding](#finding) | [Central families](../../claims/Yin_C_F0437_v1.md#statement) | Common blocks, finite ordered family, support of changes and cube coordinates. |
| [Finding](#finding) | [Axis A](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Scalar-polynomial objective as context only. |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_F0449_v1.md#transfer) | Proof of (3) for a fixed positive area fraction and its error for the present disk ratio. |
| [Finding](#finding) | [Corners](../../claims/Yin_C_F0437_v1.md#corners) | Mixed and single differences only. |
| [Finding](#finding) | [Cofactor](../../claims/Yin_C_F0437_v1.md#classes) | Deletion identity (5) with a common meromorphic multiplier. |
| [Finding](#finding) | [Change of inverse](../../claims/Yin_C_F0437_v1.md#row) | Determinant ratio, inverse update and all identities in (7). |

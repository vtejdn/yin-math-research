---
author: Yin
---

# Independent review of the two projected Schur measurements

## Finding

At 2026-12-15T21:13 UTC an isolated Codex reviewer outside proof development checked the full statement and argument of [Yin C F0448 v1](../../claims/Yin_C_F0448_v1.md#statement) as submitted at 2026-12-15T21:11 UTC.
The reviewer first used the candidate, the applicable rules and the Axis A question, without earlier review conclusions, development dialogue or author defenses.
The reviewer compared the cited proposal with the construction after forming the mathematical findings.

**Conclusion.** The deterministic estimates (1) and (4) hold with the stated quantifiers.
For fixed blocks, \(V,W,h\), the same \(F\) works for every choice of pointwise errors and witnesses.
The area estimate controls deviations from a single constant that may depend on these fixed data.
The proof gives no bound on that constant and makes no assertion that the approximation tests hold in the random model.

### Inverse and comparison

Block elimination gives invertibility of \(S\) off the two finite spectra, also for the empty eliminated block with \(K=0\).
The identity \(G^*G=I+KK^*\) gives \(G^*R=R^*G=I\), and the singular values of \(RK\) are \(\sigma/\sqrt{1+\sigma^2}\) for singular values \(\sigma\) of \(K\).
Thus \(\|A\|\le 1+n^b\) uniformly in the eliminated data.
Let \(M\) retain the \(j-1\) largest singular terms of \(S^{-1}\).
The rank at most \(j-1\) approximation \(M[I,P]\) to \(S^{-1}[I,P]-[0,I]\) has error at most \((1+n^b)/s_j(S)+1\), even after restriction to \(\mathcal G\).
The positive part of the logarithm of the \(j\)-th largest singular value of \(A^{-1}\) is therefore at most \(\ell_j+\log(2+n^b)\).

The two diagonal maps of the triangular splitting are bijective, and \(J\subset\mathcal H\) gives \(\beta\le\log^+\|T^{-1}\|\).
The selected inverse images from \(AV\) are orthogonal in \(V\) and have volume \(\exp(\sum_{i=1}^h\alpha_i)\).
When \(\beta>0\), the appended image has distance at least \(\|T^{-1}\|\) from their span by projection to \(V^\perp\).
The input list is orthonormal and has length at most \(h+1\le N\), so the product of that many largest singular values bounds the volume.
Taking positive logarithms accommodates the empty list and proves the upper estimate.
Finite rank tests and choice of independent columns on their measurable strata justify measurability including \(J=0\).

### Pointwise lower bound

Projection of the space in (3) for \(\epsilon<1/2\) gives a \(j\)-space in \(V\) on which \(Z\) has norm at most \(2(1+\|A\|)\epsilon\).
Indeed the projected inputs retain at least half their norm and \(\|R\|\le1\).
The same calculation applies to \(y\) with \(\epsilon=e^{-t/2+u}\) since \(e^{-t}\le\epsilon\).
Larger errors cost at most \(\log 2\) beyond the error terms in the respective lower bounds on the \(\alpha_j\).

For \(t>2u\), applying the inverse of \(Z^*|_{AV}\) to \(\pi_V S^*w\) costs at most \(e^{\alpha_1}\).
Also \(G\) preserves norms on \(W^\perp\) because \(\operatorname{ran}K\subset W\).
Hence \(v=(1-\Pi)G\pi_Ww\) differs from \(Gw\) by at most \(2e^{-l}\) with \(l=\min(t-\alpha_1,t/2-u)\).
For \(l>\log4\) this forces \(J\ne0\) and \(\|A^*v\|/\|v\|\le 2(1+2\|A\|)e^{-l}\).
For smaller \(l\) nonnegativity suffices.
Thus \(\alpha_1+\beta\ge\min(t,\alpha_1+t/2-u)-C_b\log n\ge t-2u-C_b'\log n\).
The case \(t\le2u\) is automatic, and summing the remaining individual bounds gives (4) also for \(h=1\).

### Degree and area bounds

In (5) each minor has a bordered numerator of order \(s+l\) and denominator \(\det D_0\) even for \(l=0\).
The triangular product system adds auxiliary sizes and uses only bounded-degree blocks.
The inverse system is nonsingular by elimination, and for \(U_0=I\) elimination of \(y\) leaves \(D_0+R_0L\) of order \(s\).
This applies to \(I+KK^*\) because \(K\) has zero polynomial part in the displayed representation.
Consequently inverting \(I+KK^*\) costs only \(O(k)\) in auxiliary size.
Only the \(r\)-column Gram inverse adds order \(r\) in forming \(\Pi\).
Adjoints preserve degrees in the two real variables.
Generic independent columns of \(\Phi_0\) stay independent outside a polynomial null set, and injectivity on \(\mathcal G\) preserves their rank under \(A^*\).

For (6), the scalar polynomial selected by a norming functional is nonzero at the maximizing point.
After fixing its first coordinate there, the resulting polynomial in the second variable has only finitely many zeros.
The two interval estimates therefore apply successively to the nonnegative logarithmic deficit, ignoring null slices.
The one-factor estimate is uniform since the integral of \(\log^-|x-c|\) on any interval is at most \(2\) for real \(c\), and for \(|\lambda|\ge2\) one has \(|x-\lambda|\ge(1+|\lambda|)/3\) on the rescaled interval.
Restriction to the disk costs only the area ratio, independently of the coefficient sizes and the target dimension.

Dividing the exterior norms by the top exterior norm gives the reciprocals of the products of the \(j\) smallest singular values of \(Z\).
The log of the maximum is exactly \(\sum_{i=1}^h\log^+(1/s_i(Z))\), also when \(h=r\) and the list includes the degree-zero exterior power.
The common denominator cancels before applying (6).
For \(p>0\), the inverse squared minimum on \(J\) is the maximum of \(x^*E_2x/(x^*D_2x)\).
The trace of \(D_2^{-1/2}E_2D_2^{-1/2}\) is between this maximum and \(p\) times it.
The determinant pencil has a common denominator independent of \(t\), so its linear and constant numerator coefficients yield the trace quotient with degrees \(O(k+r+p)\).
Applying (6) to their maximum norm and to the constant coefficient costs \(O_D(1+k+r+d)\).
The additional \(\tfrac12\log p\) fits in \(h\log n\), and \(p=0\) contributes zero almost everywhere.
Adding the centers gives (1).

**Sources and scope.** The proposal supplies the construction to test and Axis A supplies the application question.
Neither supplies a theorem needed by this proof.
The argument establishes its degree and logarithmic estimates locally using elementary finite-dimensional linear algebra, polynomial factorization and integration.
I found no unresolved substantive source input or attribution issue.
This review covers no Task completion or probabilistic application.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0448_v1.md#statement) | Fixed data, common function, arbitrary pointwise errors, estimates (1) through (4) and unrestricted center. |
| [Finding](#finding) | [Inverse](../../claims/Yin_C_F0448_v1.md#proof) | Bounded graph representation, measurability, triangular inverse and volume upper bound. |
| [Finding](#finding) | [Lower bound](../../claims/Yin_C_F0448_v1.md#half) | Projection of right spaces and recovery of the leading loss using the projected left vector. |
| [Finding](#finding) | [Degrees](../../claims/Yin_C_F0448_v1.md#degrees) | Auxiliary systems, common minor denominators, projection and generic rank. |
| [Finding](#finding) | [Area](../../claims/Yin_C_F0448_v1.md#volume) | Polynomial deficit, exterior norms, Gram quotient, trace and combined area estimate. |
| [Finding](#finding) | [Proposal](../../ledger/Yin_L_F0080_v9.md#two) | Origin and intended role of the two measurements only. |
| [Finding](#finding) | [Axis A](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Scope of the intended application only. |

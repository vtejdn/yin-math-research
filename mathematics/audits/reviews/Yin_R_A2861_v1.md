---
author: Yin
---

# Information from preceding carries in C2872 v1

## Finding

At 2027-01-01T04:38 UTC an isolated agent for Yin independently checked the full statement and argument of [C2872 v1](../../claims/Yin_C_A2872_v1.md#statement).
The reviewer had no part in proof development and received the fixed mathematics, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the specified inputs below without prior findings on this proof or development discussion.
The argument establishes the stated inequalities and the two class-wide reductions on the supplied mathematical inputs.
One attribution remains to be verified separately.

### Finite observations

Every nontrivial character on a finite output set pulls back to a character with a nonzero integer frequency on at least one input by row independence.
A single uniform summand kills that frequency, even after conditioning on the independent translation.
The first \(j\) digits therefore have product uniform law.
For a centered uniform \(U\), splitting \(q(U+1/2)\) into integer and fractional parts gives independent digits and remainders with centering correction \((q-1)/2\) per summand.
This proves (2), and uniform fibers on the finite residue image give independence from the whole noise under surjectivity.
Finite observations require only finitely many site identifications and rational polytope volumes, with null boundaries and rational order weights.
The floor identity for \(C\) works at negative values and gives at most \(6m(L+1)+1\) possible carries.

The residue at the root is independent of \(R_P\), and \(W_P\) encodes exactly \((C_P,R_P)\).
The chain rule gives (7) and the three monotonicities in \(F\).
Without noise, division by two followed by flooring recovers each coarser observation and likewise each residue.
The finer past thus contains the coarser past and the extra root digit costs at most \(\log 2\).
This yields both monotonicities in \(j\).

### Analytic estimates

The unscaled three-uniform density contributes at most \(4+2/3\) to Fisher information, so doubling gives at most \(7/6\).
The weight \(\tau\) has variance \(12(1/80-1/144)=1/15\).
In the integration by parts at a distinct index the derivative of the standardized sum contributes \(1/\sqrt l\).
Of the cross terms only reversals lack a lone centered factor, and these vanish by the odd score and even weight.
The squared coefficient times the \(l(l-1)\) diagonal contributions is at most \(7/(90(l-1))\), also for \(m=1\).
The score of \(S\) is integrable since its density has integrable derivative.
Testing against smooth compactly supported functions thus identifies the conditional expectation before invoking its square integrability.

For (8), the tail estimate kills both boundary terms since \(T^2\) times the corresponding Gaussian tail tends to zero.
The pushforward gives \(\int T^2p=1\), justifying the Cauchy–Schwarz bound on \(\int |Tp'|\).
Jensen applied to \(T'\) gives the claimed logarithmic constant.
On almost every conditional line the positive set is an interval and the normalization is constant along the line.
Averaging the line Fisher information over the orthogonal projection gives \(\mathcal I(S)\) by independence and centering of the component scores.
Joint and projected entropies are finite by compactness and bounded densities.
This gives (9) independently of the dimension.

The orthogonal complement determines the past, leaving scale \(\sigma D\) on the line for the root.
The unit-bin entropy bound gives (10).
For (11), fixing any single input summand leaves another with nonzero integer frequency in each affected row.
Hence every rounding error is uncorrelated with all linear inputs, while distinct errors are independent by the character test.
The added uniform and rounding contribute \((2+\sum b_y^2)/12\) to the prediction variance.
In the noisy case this is at most \(D^2/6\), giving a relative increment of at most \(1/(3m)\).
Without noise it is fixed for a fixed past and the linear variance grows as \(q^2\).

### Distances and transfer

The priority order is right invariant in law.
In [C1414 v1 (1)](../../claims/Yin_C_A1414_v1.md#distances) the injective stack rescales to a contraction, with the same additive log correction per column on each side as in [C2858 v1 (5)](../../claims/Yin_C_A2858_v1.md#conditional-entropies-and-linear-prediction).
Real distances agree with complex distances and the two square Gram laws agree for the summed trace.
At fixed \(q\) the distance \(D/q\) decreases to the closed-past distance with lower bound \(1/q\), proving (4) via (7), (10) and (11).
The kernel contributes exactly \(-\nu\log q\) to \(J_{q^{-2}}\).
The remaining integral decreases to \(\mathcal P(B)\) by a constant upper bound, and its integrand divided by \(\log q\) is uniformly bounded and tends to zero.
The carry alphabet bound controls \(U\), proving both parts of (5).
For (6) take the precision supremum first at each fixed \(F\), where only finitely many pasts occur.
The adjoint is injective by equality of the kernel traces, and monotone convergence of shifted negative log distances permits infinite loss.

At \(m=1\) the cost of dropping the carry entropy and constant is bounded solely in \(n,L\).
[C2865 v1](../../claims/Yin_C_A2865_v1.md#statement) supplies finite integral right inverses and hence both row independence and simultaneous surjectivity.
Its lift of \(X^*X\) has logarithm \(2\mathcal P(X)+E\) with effectively bounded correction.
For injective \(X\) the lift is injective, so an information bound gives the determinant bound on that lift needed for [C2870 v2 (6)–(7)](../../claims/Yin_C_A2870_v2.md#transfer-to-the-torsion-free-questions).
The passage to arbitrary inputs uses the implication over the entire torsion-free class and allows changed groups and complexity.
Restriction to the support subgroup preserves the trace law.
These checks use the cited project conclusions as given and do not review their proofs or settle either lower-bound question.

### Source scope

[BCG14, published edition, pp. 2–4](../../literature/pdf/BCG14--published.pdf#page=2) supports the cited background on Fisher information, the relative entropy comparison (1.1) and the asymptotic expansions in Theorem 1.1.
The variables \(Z_i\) formed from triples of uniforms have all moments and finite Fisher information.
The finite constant above comes from the local calculation.
For variance \(v\), (1.1) gives a penalty \((v\mathcal I-1)/2\) from Gaussian entropy, whereas (8) uses \(\log(v\mathcal I)/2\).
The inspected pages do not state this sharper entropy-power inequality in (8).
Its proof here is sufficient, but a precise source for the known inequality remains to be checked for attribution.
The review did not inspect the original proofs in BCG14.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2872_v1.md#statement) | Both observation models, (1)–(6), monotonicity and the torsion-free reductions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2872_v1.md#argument) | Entire local proof including (7)–(11), constants, limits and applicability of the specified inputs, with the attribution limit above. |

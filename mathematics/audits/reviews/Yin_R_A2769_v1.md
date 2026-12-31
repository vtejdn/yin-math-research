---
author: Yin
---

# Independent review of the two short product tests for binary addresses

## Finding

At 2026-12-31T17:49 UTC an isolated agent for Yin reviewed the entire Statement and Argument of [C2783 v1](../../claims/Yin_C_A2783_v1.md#statement).
The agent took no part in developing the proof and received the fixed mathematics and the specified construction and contract passages without prior findings or development discussions.
Both bounds in (2), their integral consequence and the application to the repeated inputs of C1108 follow under the stated tests.

The identity coefficient on the diagonal of each of \(S_i^*S_i\) and \(S_iS_i^*\) gives a sum of squares equal to one, forcing a single signed group element per column and row for an integral unitary.
The permutation part of every commutator dies on taking the \(k!\)-th power.
The row phases can survive this power, whereas the commuting ideal phases cancel before taking powers.
On each nonzero address the two possible ideal values are \(p_a\) and \(U_a\), since reversing the letters inverts their commutator and taking a nonzero power preserves Haar law.
For the sufficient condition on individual moves, \(V_i^*Q\) has both support projections equal to \(Q\) when \(Q\) reduces \(V_i\).
Thus \(-S_i^*(S_i-V_i)V_i^*Q\) has the forward error norm, and telescoping costs at most \(4k!m\) such errors.
Only this sufficient condition uses reduction by \(Q\).

Distinct group labels give a quotient of infinite order, so every nonzero power of the phased quotient has trace zero.
The normalized arc mass is \(2\arcsin(s/2)/\pi\le s\).
For a preceding product \(T\) and a low singular projection \(F\) of the next factor, the complement of \(\ker(FT)\) has trace at most the trace of \(F\) by polar decomposition.
Intersecting these kernels costs at most the sum of those traces, and the product of \(l\) factors sends each nonzero vector in the intersection to a vector of norm greater than \(s^l\) times the input norm.
This proves the product estimate even for noncommuting factors.
In (3) the upper spectral projection inside \(E\) is bounded by \(v^{-2}X^*X\) because \(E\) reduces \(X\).
Compression by \(Q\) and traciality suffice throughout.

For list II the ideal cubic vanishes address by address and its eight terms are positive words of length three.
For list I noncommuting labels give distinct labels in the two orders.
For commuting entries \(u,v\) the alternating test factors as \((u-I)(v-I)(u^{-1}-v^{-1})\), giving the stated sign and three differences up to a unitary factor.
The two chosen nonidentity labels differ from each other as well as from the identity.
The ideal alternating test vanishes when either value is the unit or both are equal.
All its terms use at most two letters including adjoints.
For both lists the normalized trace cost summed over rows is at most \(3s+64k s^{-6}e^{-2t}\), giving (4) at \(s=e^{-2t/7}\).

For list I the scalar and possible extra group label in each surviving row account for at most \(2k\) coordinates.
Restricting to the rows of the maximal minor is injective on the column span, and replacing one basis column gives a determinant ratio of modulus at most one.
The relation therefore costs at most \(2(1+p)\|E_*Q\|_2+(1+p)e^{-t}\) on the ideal side since \((I-q)Q=0\).
This also covers the empty basis.
At most one bit lies at distance strictly below \(1/2\) from a prescribed sum, with equality at the boundary assigned to the estimate using \(\sum_iY_i^*Y_i\).
Thus the exceptional prefixes number at most \(2^{p+1}\) including the choice of the first bit.
The other addresses cost at most \(s+C r k^3 s^{-2}e^{-2t/7}\) by compression and the Haar arc bound.
The stated \(r\) is \(O(k+t)\), and \(s=e^{-2t/21}\) balances the two errors while \(2^{1-t}\) is absorbed by the same bound.

For list II a surviving partition refining a nonconstant bit partition must equal it.
Outside the at most \(2(k+1)\) exceptional prefixes each surviving row therefore admits a pair with equal labels and different bits.
Its phase ratio kills that row in the ordered product independently of the other factors.
For \(m'\) surviving rows with \(1\le m'\le k\), the expansion uses \(2^{m'}\) positive words of length \(m'\).
At a spectral value \(z\) of \(U_a\) on a covered address, the modulus of each ideal factor is either \(|z-\lambda_h|\) or \(|z-\overline{\lambda_h}|\) according to the order of the bits.
The union of arcs therefore costs at most \(ks\) and the product on the complement has modulus greater than \(s^k\).
The same ratios serve every address covered by a given choice of pairs.
Summing the compressed projections over at most \(r^{2k}\) choices remains an upper bound even with overlap.
If no row survives, (4) applies to \(Q\) itself.
Balancing \(s\) with \(s^{-2k}e^{-2t/7}\) and using \(r\le 1+t\) gives the claimed rate and polynomial factor.
Both prefix counts use only the upper bound \(2^{-r}\) on trace per prefix, including \(r=d\).
Monotonicity of the suprema gives measurability and the decaying errors are integrable for fixed \(k\), uniformly in \(d\).

The [binary instructions of C491](../../claims/Yin_C_A0491_v1.md#a-sequence-of-instructions) use the same two free letters.
In the lamp construction preceding [C2619 (4)](../../claims/Yin_C_A2619_v1.md#the-ordered-product-and-its-actual-positive-trace), they fix the original lamps and the independent fair comparisons give equal address weights.
Every nonzero commutator power has nonidentity acting component, so multiplying it by an address projection supported on the lamps gives trace zero.
This checks the ideal law for the individual readings before the other instructions.

Write \(k_X\) for the input width, distinct from the fixed test size \(k\).
For [C1114 (2)](../../claims/Yin_C_A1114_v1.md#effective-small-spaces) with the [repetitions of C1108](../../claims/Yin_C_A1108_v1.md#cost-logarithmic-integral-and-consequences), the [padding of C491](../../claims/Yin_C_A0491_v1.md#statement) gives \(D\ge 2k_X+3s_X\ge k_X\ge JT n_0\ge n_0\).
The [parameters of C1108](../../claims/Yin_C_A1108_v1.md#parameters-and-the-split-weights) give \(n_0/P\ge32R^2s^{21}\to\infty\).
This lower bound uses the concrete repeated inputs and does not extend by the search size inequalities alone to arbitrary alternative witnesses.
Restoring the summed trace multiplies the estimates by \(k\), so for fixed \(k\) the depth product tends to zero and the integrated bound stays finite as claimed.

The construction checks concern only these input interfaces.
I found no missing substantive external theorem in the local estimates.
The review gives no inference from a final residual to (1) and no determination of the determinant bounds in the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2783_v1.md#statement) | All hypotheses, both test lists, sufficient condition on moves, trace bounds and dependence on parameters. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2783_v1.md#argument) | Entire proof including the spectral estimates, row relations and partitions, arbitrary selected projection, and application to the specified repeated inputs. |

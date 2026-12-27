---
author: Yin
---

# Intersections of conjugates and the integral matrix on a pair

## Finding

On 2026-12-27T11:52 UTC I independently checked the entire statement and argument of [C2076 v1](../../claims/Yin_C_A2076_v1.md#decision-initial) for Yin.
I worked in an isolated agent context with no part in the development of the proof.
I formed my findings from the fixed mathematics, the relevant Task contract and the cited inputs before checking the selected decisions and review coverage of the dependencies.
I received no proposer discussion or earlier verdict on this claim.

**The argument proves (1)–(4) for each fixed depth and separately for each chain.**
The starting projection is the same in both applications.
The conclusion places the divergent integral matrix on the specified pairwise intersection.
It leaves open the existence of an infinite string and makes no assertion of divergence on the intersection of the entire family.

### Concentration and changes of subgroup

Write \(H_j\) for the chosen chain.
In either case \(H_j\) lies in the support group of \(T_j\), and \(H_{j+1}\) lies in the kernel of its sign character.
For the least subgroups the upper comparison \(E_{H_j}P_j\le c_jP_j\) only needs a finite constant at each fixed \(j\).
In the coset decomposition of \(A_j^*A_j\) the identity coset gives the term \((I-X_j)^*(I-X_j)\), and there are at most \(1+K\) terms.
These observations give both comparisons used in (5).
Since \(C_j=(I+T_j)A_j\) is positive and dominates \(aP_{j+1}\), we have
\[
 a\|A_{j+1}p\|^2\le\|pC_jp\|\le L\|A_jp\|.
\]
Starting at \(e^{-t}\) gives (5) with the stated exponent.
The corresponding \(L^2\) norms acquire a factor \(\sqrt\delta\) from the right support \(p\).

By the spectral estimate for \(|A_0|\), \(\delta\asymp 1/t\), so \(\delta>0\) for every \(t>0\) by monotonicity.
The sum of the squared Hilbert–Schmidt norms of the Fourier coefficients in (1) is \(\mathrm t(p^*p)=\delta\).
Put \(s=t/2^m\) and \(H=H_m\).
The lower comparison for \(E_HP_m\) bounds \(\mathrm t(r)\) by the mass of \(|A_m|\) through \(\sqrt{1+K}\,e^{-s/2}\), hence by \(O_m(\delta)\).
The upper comparison gives
\[
 \|(I-r)p\|_2^2\le e^s c_m\delta\|A_mp\|^2=O_m(\delta e^{-s}).
\]
These estimates prove (6) without requiring \(r\) to commute with \(p\).

For (7), along the indicated sequence \(u=E_V(xp)\) satisfies
\(\mathrm t(u^*xp)=\|u\|_2^2\ge c\delta\).
Replacing \(xp\) by \(r'xp=xrp\) costs \(o(\delta)\) in this pairing since \(\|u\|_2\le\sqrt\delta\).
Thus \(\|r'u\|_2^2\ge c^2\delta/4\).
The compression inequality \(uu^*\le E_V(xpx^{-1})\) follows by inserting the projection onto the subgroup between \(xp\) and its adjoint.
For \(W=V\cap xHx^{-1}\), the equality \(E_Vr'=E_Wr'\) therefore gives
\[
 \|r'u\|_2^2
 \le \mathrm t\big(r'E_W(xpx^{-1})\big)
 \le \sqrt{\mathrm t(r)}\,\|E_{H\cap x^{-1}Vx}p\|_2 .
\]
This gives a positive lower bound for the new mass on the same sequence.
The choice \(V=G,\ x=1\) starts the iteration.

### Indices and representatives

For \(\mu_t(V)\ge c\), (5) gives \(\|E_V(X_jp)\|_2\ge\sqrt{c\delta}/2\) eventually at each fixed \(j\).
The coefficient norm sum is at most \(K/q<L\), which yields (8) for one of finitely many labels.
For the eventual index statement take a diagonal subsequence for all candidate cosets before choosing the labels.
The maximum at each level commutes with this limit because that level is finite.
Any finite collection of distinct selected left cosets has total limiting mass at most one, so there are at most \(4L^2/c\) distinct cosets.
Beyond the last occurrences of those appearing finitely often, each \(x_j^{-1}V\) equals some \(x_l^{-1}V\) with \(l>j\).
Then \(x_jx_l^{-1}\in V\cap H_j\) has sign \(-1\) since \(x_l\in H_{j+1}\).
This proves the second assertion of (2) and excludes finite \(V\).

Each update \(V\mapsto H\cap x^{-1}Vx\) appends \(x\) on the right of every old representative and inserts the identity.
In the recursive index list a contiguous block either contains the new unique minimum or lies inside one of the two previous copies.
Thus after cancellation of a common suffix, the quotient of two representatives in the appropriate order has exactly one odd factor for the character at the minimum index of the intervening block.
All other factors lie in the next subgroup, which also contains \(H\).
This separates all \(2^m\) right cosets, including for \(m=1\).
Every label lies in \(H_0\).
The first pair acquires a common right multiplier and remains in the family.

### Choosing the pair and compressing

The comparison \(aP_m\le C\le dP_m\) gives (9) by positivity of expectation and the two bounds for \(E_HP_m\).
In particular \(\mathrm t(Zp)\le d c_m\delta\|A_mp\|^2\).
For \(u=E_Hp\) the pairing with \(X_{m-1}p\) differs from \(\mathrm t(u^2)\) by \(o(\delta)\).
The double cosets meeting the restricted support retain all their terms of \(T\) since \(H\le H_{m-1}\).
There are finitely many, so a fixed part \(T_D\) has pairing of modulus at least \(c'\delta\) along a subsequence.
Cauchy–Schwarz against \(p\) gives the lower bound on \(\|T_D^*u\|_2\).
Inserting \(E_H\) on \(T_Dp\) in the same pairing gives a fixed label \(x\) with positive mass on \(x^{-1}H\) after another extraction.
This is an admissible first step of index \(m-1\), so (7) and the eventual index argument apply to \(J_1\) itself.

The terms \(Z^{1/2}T_D^*u\) are orthogonal for distinct \(D\) because their Fourier supports lie in disjoint inverse double cosets.
The upper comparison for \(Z\), commutation of \(T^*\) with \(C=C^*\), and boundedness of \(T^*\) bound the squared norm of the full sum by a constant times \(\mathrm t(Cu^2)\).
This is \(\mathrm t(Zu^2)\le\mathrm t(Zu)=\mathrm t(Zp)\) since \(0\le u\le I\).
This proves (10).

Equality of \(h_i x^{-1}H\) and \(h_s x^{-1}H\) is equivalent to \(h_i^{-1}h_s\in J_1\).
Consequently the map from the direct sum of the subgroup spaces to the disjoint sets \(h_i J_1\) by left translation is isometric.
Its compression of \(Z\) is exactly \(W\) in (11), with strictly positive quadratic form on every nonzero vector by (9) and injectivity of \(P_m\).
Each of its \(l^2\) blocks after scaling has integral coefficients of total absolute sum at most \(kq^2+K^2\), since translation preserves this sum and restriction can only decrease it.
With \(l\le K\) this gives both size and coefficient bounds.

The squared \(L^2\) norm of the column \(b_t\) equals \(\|T_D^*u\|_2^2\) by the disjoint left cosets.
Its operator norm is uniformly bounded in \(t\) by the fixed column of the \(a_i\).
In the quadratic form, the exterior factors are over \(H\), so the middle block can be replaced inside the trace by
\[
 E_H(xh_i^{-1}Zh_sx^{-1})=x E_{J_1}(h_i^{-1}Zh_s)x^{-1}.
\]
This verifies the conjugation direction and the trace identity with \(\widetilde W\).
The complement of \(e_t\) costs at most \(e^s O_m(\delta e^{-2s})=o(\delta)\) in squared norm.
Hence \(\mathrm t(e_t)\ge\|e_t b_t\|_2^2/\|b_t\|^2\gtrsim_m \delta\) on the selected sequence.
Conjugation preserves the trace law, as does subgroup inclusion by right cosets.
At \(v=s-2\log q\) the spectral threshold for \(B=q^2W\) is exactly \(q^2 e^{-s}\), and \(v/t\to2^{-m}\).
The resulting positive limsup rules out integrability of the decreasing tail by integrating over \([v/2,v]\).
Injectivity removes any kernel contribution and boundedness controls the positive logarithm.
This proves (4) with the summed trace.

### Inputs and scope

The bindings of [R2041](Yin_R_A2041_v1.md#finding) and [R2042](Yin_R_A2042_v1.md#finding) cover the singular estimates, injectivity, and the two subgroup restrictions used here.
I checked the corresponding arguments and their use at fixed levels.
For the sofic consequence I checked the [direct integral determinant argument](../../claims/Yin_C_A0451_v1.md#sofic-groups-and-arbitrary-conjugacy-classes) covered by [R393](Yin_R_A0393_v1.md#determinants-and-center).
On the finitely generated support subgroup, the integral permutation models have a positive integer product of nonzero Gram eigenvalues.
Weak convergence on a common bounded interval and upper semicontinuity of the lower truncation with value zero at zero give nonnegative omitted-zero logarithm after removing the truncation.
This contradicts (4) if \(J_1\) is sofic.
I found no missing source input in the argument.
C1333 supplies a comparison for choosing a double coset, with all compression identities proved here directly.
This review covers the conditional claim and its interfaces, without a new audit of the earlier results in full or a completion review of A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Initial decision](../../claims/Yin_C_A2076_v1.md#decision-initial) | Fixed proposal of 27 December 2026 and its declared inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2076_v1.md#statement) | All quantifiers and conclusions (1)–(4) for each of the two chains, including the translated pair. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2076_v1.md#argument) | Whole proof, including (5)–(11), the subsequences, sign tests, compression, size bounds and logarithmic divergence. |
| [Finding](#finding) | [C2074](../../claims/Yin_C_A2074_v1.md#decision-reviewed-repeated-gram) | Infinite string hypotheses, injectivity and the two-sided small singular mass estimates with summed trace. |
| [Finding](#finding) | [C2075](../../claims/Yin_C_A2075_v1.md#decision-reviewed-subgroup-descent) | Both chains, signs, coset splitting, lower and fixed-level upper comparisons, and injectivity. |
| [Finding](#finding) | [C451](../../claims/Yin_C_A0451_v1.md#decision-reviewed-determinants-and-center) | Integral determinant bound on a sofic group applied to the matrix over the pairwise intersection. |
| [Finding](#finding) | [C1333](../../claims/Yin_C_A1333_v1.md#selecting-parts-of-either-factor) | Comparison for the use of double cosets only. |
| [Finding](#finding) | [R2041](Yin_R_A2041_v1.md#finding) | Independent coverage of the infinite string estimates and injectivity. |
| [Finding](#finding) | [R2042](Yin_R_A2042_v1.md#finding) | Independent coverage of the two restrictions and descent. |
| [Finding](#finding) | [R393](Yin_R_A0393_v1.md#determinants-and-center) | Independent coverage of the sofic determinant argument, including trace convention. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Conventions, torsion-free scope and distinction between a conditional obstruction and completion. |

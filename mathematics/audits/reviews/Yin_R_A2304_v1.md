---
author: Yin
---

# Independent review of the signed products and singular measures in C2336

## Finding

At 2026-12-29T13:32 UTC I checked the whole statement and argument of [C2336 v1 as proposed](../../claims/Yin_C_A2336_v1.md#decision-initial) for Yin.
I worked in a separate agent context and took no part in developing the proof.
I received the fixed proposal and checked the relevant contracts and mathematical inputs without consulting any development discussion, author defense or prior review record.

**Mathematical verdict.** The proof establishes (1)–(6) with the stated hypotheses and converses.
In particular the existence of the auxiliary elements is conditional on failure of [A0002](../../tasks/Yin_T_A0002_v2.md#contract).
The argument supplies no witness to that failure or to logarithmic divergence in the torsion-free case of [A0006](../../tasks/Yin_T_A0006_v2.md#contract).

### Products and ranks

The supports of a counterexample to A0002 generate a finitely generated torsion-free amenable subgroup.
The signed pair from [C96, part 1](../../claims/Yin_C_A0096_v1.md#an-integral-annihilator-on-a-direct-power) lies on a finite direct power of that subgroup.
Reversing the first factor gives \(a^\vee b=0\), and replacing \(a,b\) by \(ax,by\) multiplies the zero product by \(x^{-1}\) and \(y\) on the outside.
Normalization at the identity therefore preserves annihilation.
The range of \(b\) is orthogonal to that of \(a\), so both ranks are positive and strictly less than one.

The restricted bases are directed unions of finite products, and projection to the acting group sends any torsion element to the identity.
This verifies amenability and torsion-freeness through both wreath products and the later permutation action.
Transitivity provides finite generating sets from the acting group and one site.
The trace on each finite product of sites is the product trace, even in the larger group, by the identity coefficient.
Thus \(r(u)=r(a)^q\) and \(r(v)=r(b)^{q+|D|}\) in the construction of (1), and taking left multiples cannot increase these ranks.
This works also for a singleton, when \(D\) is empty.

For \(d\in D\), the site \(d^{-1}\) occurs since \(D\) is symmetric.
Conjugation places its \(b\) against \(a^\vee\) and kills the corresponding term of the convolution.
The projection to \(H\) separates different labels and the two supports at a common label intersect only at that label, with both coefficients one.
This proves the pointwise formula and injectivity over every indicated ring.
For \(f\) identically one, \(F(f)^\vee=F(f)^*\), so the coefficients of the zero convolution are precisely the pairings with right translates, up to the inner product convention.
The two specified vectors on distinct labels give nonzero factors in the converse.

### Periods, size and matrix entries

The condition \(s^m t^lN=t^lN\) is exactly \(Q^l\mid m\).
This uses left cosets without requiring \(N\) to be normal, and height separates the levels.
For \(0<|m|<n\), write \(m=Q^{l-1}k\) with \(Q\nmid k\).
Then \(l\le\lceil\log_Q n\rceil\) and precisely the position \(j\equiv-k\pmod Q\) among \(1,\ldots,Q-1\) moves to \(o_l\).
This holds for either sign of \(m\) and composite \(Q\).
For \(Q=2\) it gives \(u^\vee s^m v=0\), hence the orthogonality of \(h=uv=vu\) since \(u^*=u^\vee\).
Disjoint sites preserve the signs and multiply the coefficient norms.
Fixed factors raised to \(\lceil\log_Q n\rceil\) give polynomial bounds.

In (5) the middle factor is \(u^\vee s^{j'-j}v\), and only \(j'=j\) survives.
The \(B\)-coefficients stay in their matrix product order.
The tags and the projection to \(P\) distinguish the input entries, and the two tags distinguish the output entries.
The coefficient one at the identity of each auxiliary factor permits recovery even after reduction modulo an integer.
The disjoint copies give the claimed integral norm factors and preserve signed entries in each encoding.
Already a row and a column supported on different inner positions give the zero product for the converse with \(B\) trivial.

The orthogonal ranges have total trace \(n\rho\le1\).
The trace estimate in (3) and Cauchy–Schwarz give \(1\le\rho|\operatorname{supp}h|\) after division by \(\|h\|_2^2>0\).
For (4), the tuple in [C1402 (2)](../../claims/Yin_C_A1402_v1.md#the-amenable-question) has sum \(1-1/(2Q)\), so a single fixed pair of positive integral squares is available for all \(n\).
At the colliding site \(a^*b=ab=0\).
The rank per level is at least \(1/(2eQ)\ge Q^{-1-\epsilon}\), using \((Q-1)\log(1+1/(Q-1))\le1\).
Since \(d\le 1+\log_Q n\), the rank is at least \(Q^{-1-\epsilon}n^{-1-\epsilon}\).
Both choices of \(h\) give nonzero factors \(h^*,sh\) with zero product for \(n=2\).

### Singular measures and sources

The range projections of \(s^iv_0\) are the projections onto the closures of the ranges of \(s^ih\).
Consequently \(W^*W=I_n\otimes p\), and \(A\otimes |h|^2\) lies in this corner on both sides.
Rectangular trace cyclicity preserves the summed matrix trace under the corner isomorphism.
The complementary projection contributes only at zero.
Product spectral calculus on the independent factors therefore gives mass \(r(A)\rho\) on the positive half-line and integrates \(\log x+\log y\) there with the two unnormalized measures in (6).

The [finite restriction argument in C2197](../../claims/Yin_C_A2197_v1.md#fixed-coefficients-and-finite-logarithms) applies to the integral \(h\) on the countable amenable group \(L\) regardless of \(B\).
Its truncation has value zero at zero and is upper semicontinuous there, giving the required lower bound in the weak limit.
The operator norm bound gives \(\mathcal P(h)\le\rho\log\|h\|_1\).
Thus the second logarithmic term is finite, with factor two from squaring \(|h|\), and \(\rho>0\) preserves a value of \(-\infty\) for the first term.
Zero input gives zero mass and zero integral.
The stated negativity test follows directly, and submultiplicativity of the coefficient norm gives the bound on the integral encoding.

**Source scope.** The cited passages supply the required inputs at the stated hypotheses.
[C2245 v2](../../claims/Yin_C_A2245_v2.md#finite-supports-in-a-group) concerns a prescribed projection on the original group and serves only as a comparison.
I found no missing substantive source in these uses.
I checked the interfaces of the accepted Claims without re-auditing their full dependency chains, external proofs or either Task for completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2336_v1.md#statement) | All quantifiers, coefficient rings, rank and size bounds, converses and singular measures in (1)–(6). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2336_v1.md#argument) | Whole proof, including both choices of the auxiliary group, collision calculations, coefficient recovery and trace normalization. |
| [Finding](#finding) | [C96](../../claims/Yin_C_A0096_v1.md#decision-alternating-coefficients) | Part 1 for signed factors on a finite direct power. |
| [Finding](#finding) | [C1402](../../claims/Yin_C_A1402_v1.md#decision-reviewed-scalar-windows) | Simultaneous ranks and orthogonality for a tuple of two integral squares. |
| [Finding](#finding) | [C2197](../../claims/Yin_C_A2197_v1.md#decision-reviewed-common-kernel-determinants) | Nonnegative omitted-zero logarithm by finite restrictions on the amenable factor. |
| [Finding](#finding) | [C2245 v2](../../claims/Yin_C_A2245_v2.md#decision-reviewed-prescribed-support) | Comparison with prescribed products for a fixed projection. |

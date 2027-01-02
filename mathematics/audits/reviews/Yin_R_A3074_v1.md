---
author: Yin
---

# Independent review of the error criterion for the omitted logarithm

## Finding

On 2027-01-02T11:25 UTC an isolated Codex reviewer for Yin checked the complete [statement](../../claims/Yin_C_A3079_v1.md#statement) and [argument](../../claims/Yin_C_A3079_v1.md#argument) of C3079 v1.
The reviewer had no role in the development and received the fixed mathematics, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), scoped mathematical inputs and applicable rules without prior review conclusions or development discussion.
For positive integer indices \(N\), the proof establishes the equivalence of (1) and the approximation property in (2), including necessity along unbounded subsequences.
It also proves (3) and (4) with one sequence for all power exponents at fixed \(M\).
I found no mathematical gap or unresolved citation needed for these conclusions.

### Construction and effectivity

The integral over \([2^{j+1},2^{j+2}]\) dominates \(2^{-j-2}\Omega(2^{j+1})\), so the ceilings cost at most two more in \(S\).
The exponent-one sine square in [C1755](../../claims/Yin_C_A1755_v1.md#integrating-a-polynomial) gives \(D_m\) after halving the angle.
At each doubling every old factor decreases weakly by the cosine square identity and the new factor is at most one.
The sum of the kernel sizes with multiplicities is at most \(n(1+S)\).
For \(2\le y\le n\) the selected size gives \(2^{h-j}\sqrt t=y/2^j\ge2\), including \(j=h-1\) at \(y=n\).
Thus (5) holds even for discontinuous profiles.

The [C466 series and tail](../../claims/Yin_C_A0466_v1.md#a-rational-logarithm-approximation) work for every integer \(M\ge1\), including \(M=1\).
The proposed rounding and addition put \(u_N-\log M\) in \(2^{-N}[3/8,5/8]\), with the next interval strictly below it.
At shift zero and scale one the [C2240 upper polynomial](../../claims/Yin_C_A2240_v1.md#an-upper-polynomial-with-controlled-excess) is \(-\int_t^1(1-D_n(v))\,dv/v\).
Negation and \(K_N\le D_n\) give the claimed lower bound on \(Q_N\), including zero by continuity.
Since \(n>4\sqrt M\) at and after the switch, the second factor in (6) is bounded below by \(1-e/16-2^{-N}>0\).
Both factors are nondecreasing, so the switch preserves the initial lower bound and all subsequent inequalities.
The product has degree at most twice the kernel degree and vanishes at zero.

For \(y\ge2\) the integral part of the gap costs at most \(e^{-\Omega(y/2)}(1/t-1)/n^2\).
The remaining kernel term uses \(Mt/y^2=M/n^2\), and \(\Omega(cN\sqrt t)\le ScN\le N/16\) absorbs the rounding error.
At fixed \(t>0\) the parenthesis in (6) stays bounded, so the factor \(y^{-2}\) still gives convergence for bounded profiles.
For \(y<2\), \(cN\sqrt t<1\) and \(Mt-\log(Mt)\le4+\log^+(1/(Mt))\).

The dyadic norm recursion gives \(\log b_m/m\le\sum_{j\ge0}(1+2j)2^{-j-1}\log2=3\log2\).
The least common multiple through \(N\) is at most \(16^N\) by the binomial divisibility argument, since each prime has at most one power in each doubling interval.
Thus \(2^{N+4}\operatorname{lcm}(1,\ldots,N)\) clears the denominators and the coefficient norm before clearing is bounded by \(M+(1+8^N)(2(1+8^N)+2M+1)\).
These bounds give effective constants once the supplied upper bound on \(S\) fixes \(B_0\), without computing the sum exactly.

### Necessity and source use

The Laurent substitution leaves degrees between zero and \(2N\) after multiplication by \(z^N\), and the omitted value gives \(B_N(1)=1\).
The reversed polynomial bounds the modulus by \(eH_N\) on the circles of radius \(1/(2N)\) used for differentiation.
The arc estimate therefore loses at most \(H_N/4\) relative to a uniformly bounded endpoint value, and moving from \(1\) to \(r_N\) costs less than \(1/2\).
These estimates use absolute values throughout and allow complex coefficients.

I checked the polynomial mean formula in [C1793](../../claims/Yin_C_A1793_v1.md#controlling-the-logarithmic-derivative) against [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure), arXiv:0905.0604v1, Section 1, pp. 1–2.
The local factorization proof handles unit-circle roots by square summability of the radial series coefficients.
I used the recorded source inspection and did not re-audit the original paper.
The transformed polynomial has nonzero constant term \(B_N(r_N)\), so its logarithmic mean dominates \(\log|B_N(r_N)|\), while \(1+r_Nz\) contributes zero.
The inverse angular derivative in [C3076 (4)](../../claims/Yin_C_A3076_v1.md#conditional-laws) applies with \(r=r_N\in(0,1)\) and gives the stated density with the minus sign in the denominator.

After rescaling, the positive half of the measure dominates \(\eta\,dy/(2\pi(1+y^2))\) through \(\pi N\).
At each fixed \(y>0\), the logarithmic main term divided by \(2\log N\) tends to one and \(N\sin(y/(2N))\ge y/\pi\) eventually.
Monotonicity of the profile suffices at jumps.
Fatou's inequality applied to the nonnegative logarithmic deficits, extended by zero, gives the integrability of \((\Omega(cy/\pi)-C')_+/(1+y^2)\).
Adding a constant and changing scale recovers (1) along any selected degrees tending to infinity.
The substitution \(u=\log\log y\) gives the threshold \(\beta>1\) for the example.

### Matrix consequences and limits

For the explicit profile the last half of the indices has comparable denominators and the first half contributes at most \(1+2^{\lfloor\log_2 y\rfloor/2}\) to the maximum.
Summing the dyadic weights after replacing maxima by sums gives \(S\le4(2+1+\sum_{l\ge1}l^{-2})\le20\).
The same effective profile therefore dominates every multiple of \(\log y\) eventually.

With summed trace the law of \(v=|A|/\sqrt M\) has mass \(k\).
Adding \(Mv^2\) permits monotone convergence even at infinite loss, and \(F_M(v^2)/2\) equals the negative logarithm of the positive singular value and vanishes on the kernel.
Before rescaling, each Gram moment of positive order is the sum of the integer coefficients of the group identity on the diagonal of the corresponding Gram power.
The annuli below \(1/N\) give a convergent sum with weights \((1+j)2^{-j\alpha}\).
Above that cutoff the weights \(2^{(j+1)\alpha}e^{-\Omega(c2^j)}\) are summable for every fixed \(\alpha>0\), with the last interval clipped at one using \(b_A(\sqrt M)\le B\).
This proves (4) without using nullity.
The order comparison with [C1755](../../claims/Yin_C_A1755_v1.md#statement) concerns the unknown-kernel measure problem.
Neither group-ring sharpness nor a resolution of the individual or uniform lower bounds in the contract follows.
The [smooth function bounds in C3064](../../claims/Yin_C_A3064_v1.md#distances) and the [sparse observations in C3078](../../claims/Yin_C_A3078_v1.md#finite-observations) supply no required premise.
This review covers the upstream interfaces used here and makes no independent finding on the full upstream arguments.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C3079 v1 statement](../../claims/Yin_C_A3079_v1.md#statement) | All profile, degree, height, effectivity, subsequence and matrix assertions, including the example. |
| [Finding](#finding) | [C3079 v1 argument](../../claims/Yin_C_A3079_v1.md#argument) | Complete construction, interval necessity, power-law integration and applicability of the cited inputs. |

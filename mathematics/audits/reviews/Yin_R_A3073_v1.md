---
author: Yin
---

# Independent review of logarithm recovery and the two entropy estimates

## Finding

At 2027-01-02T11:15 UTC an isolated agent for Yin who did not develop the proof reviewed the entire statement and argument of C3078 v1.
The initial inputs were the fixed mathematics listed below and the applicable rules.
The reviewer saw no prior verdict, assessment or development discussion of C3078.
The new proof, including both directions of the tests, is valid with the specified upstream results as inputs.
One descriptive fact about the example has a separate source limitation below.

### The law and the logarithm

The four phases in C2207 give \(128k\) coordinates and denominator dividing \(4096\).
In C3077 the \(2\mu_{|A/4|}+6k\delta_1\) law has divisor \(8k\), so the zero mass is \(\alpha\), and the scale correction in \(D\) counts only rank \(k-\nu(A)\).
The strictly decreasing kernels at positive \(s\) give conditional tail probabilities with limit zero.
The kernel at zero is constant, and the mass at one guarantees \(p_n>0\) for every \(n\ge1\) even for \(A=0\).
Rationality follows by taking the identity coefficients after each power.

For \(s>0\), the identity \(|1-ae^{i\phi}|^2=(1-a)^2+4as^2b^2\) gives the asserted domination for \(a\ge1/2\).
Each factor contributes \(\log 2\) to the mean negative logarithm, so subtracting \(\log(2s)\) gives (4).
Only the averaged series needs monotone convergence.
The coefficient of \(1/j\) in \(C_m\) is the probability of \(j<N\le m\).
Taking the increasing integral over finite \(N\) excludes the mass at infinity even when \(D\) diverges.
Thus \(B_m\) tends to \(D+(2\alpha-1/2)\log 2\), as required.
The stated increment is positive from \(m=18\), and the rational tail error for each subsequent stage is smaller than half its increment.
This construction requires the supplied traces and no decision procedure for the group.

### Entropies

On the positive part the difference of cosines is bounded in absolute value by \(2sb\).
Integration of \(\min(1,2e^{-u})\) gives \(1+\log 2\) for the lower logarithmic deviation.
The conditional mean upper bound from (4) adds at most \(3\log 2\) for the opposite deviation.
Rounding costs at most one more, so \(H_+(J\mid N)\le7+\log 3\).
The comparison weights for \(N\) sum to at most \(e^j\) by integrating from zero, and their logarithmic cost beyond \(j\) is at most \(4+10\log 2<12\).
The point probability bound yields the lower estimate \(j-\log 2\).
Concavity gives the unconditional lower estimate on this part even at infinite mean.
For finite mean the joint entropy is finite before the subtraction in (5), whose lower error is at most \(1+\log 2+7+\log 3<12\).

Symmetry of the unitary law permits an independent fair sign in the angle representation.
The density change includes the sign probability \(1/2\) and Haar normalization \(2\pi\), giving precisely \(g_t\).
The endpoints have zero conditional probability.
The mass at \(s=1\) supplies positive density almost everywhere by taking the first three factors close to one.
The sampled logarithm has mean at most \(\ell+4\log 2\) after averaging the phases, since \(\sqrt{1-b_4^2}\) has the law of \(b_4\).
Convexity and the bound \(1/e\) on the negative part of \(x\log x\) justify the density mixture even with unbounded conditional densities.

The angle inequalities yield \(Z\ge J\) and mean excess below five.
The resulting conditional entropy costs at most \(5+\log 3\).
At finite mean, the averaged density entropy and \(H_+(J)\) are finite, so the mixture identity gives upper error at most \(1+4\log 2+5+\log 3<11\).
The Haar bin masses \((1-e^{-1})e^{-j}\) and \(\mathbb E_+Z\ge D_+-1\) give lower error less than eight.
The exponential comparison with truncated \(Z/2\) has normalizer below two uniformly, proving the divergent case without subtracting infinite entropies.

Restoring the atom gives \(H(N)-D-H(J)=\beta(H_+(N)-D_+-H_+(J))\) and \(K-D+H(J)=\log 2+\beta(K_+-D_++H_+(J))\).
The formulas also hold at \(\alpha=0\) and \(\alpha=1/4\).
Concavity of the logarithm with weights \(\beta,\alpha\) and arguments \(2+D/\beta,2\) gives the scale bound.
Splitting finite points from the tail increases entropy, and continuity at the limiting tail mass proves the supremum in (3).

### Scope and source checks

C2206 uses the original group and computably bounded sizes and invertible operations, preserving divergence with arbitrary kernel.
In reverse, sparse inputs have coefficient sum at most \(3k\).
Together with \(0\le D+\mathcal P(A)/(4k)\le(\log 4)/4\) for finite values and simultaneous divergence otherwise, these facts verify the individual and uniform quantifiers and effective transfers.
No closure of the tested class under products is needed.
This gives equivalent tests and leaves the torsion-free questions undecided.

C2209 uses the same four phases on a divergent injective input.
The congruences remain those for matrices over its specified ring with summed trace and imply no congruence claim here for normalized \(t_n\).
The example's group is identified in [the input construction](../../claims/Yin_C_A2209_v1.md#choice-of-the-input-and-spectral-variables) by the first marking of C2179 at two.
The assertion that all nonidentity torsion elements have order two alone does not establish their existence.
Confirmation of actual torsion in that marking requires checking C2179, outside the assigned inputs.
This limit affects only the description of the group.
The new deductions use elementary calculations and the cited internal results.
This review checks their applicability and does not re-audit the upstream proofs or certify Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C3078 statement](../../claims/Yin_C_A3078_v1.md#statement) | All assertions, including the stated limit on the example's torsion attribution. |
| [Finding](#finding) | [C3078 argument](../../claims/Yin_C_A3078_v1.md#argument) | Whole proof, constants, limit operations, conditional laws, atom and equivalences. |
| [Finding](#finding) | [A0006 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Original trace, omitted zero and lower-bound quantifiers. |
| [Finding](#finding) | [C3077 statement](../../claims/Yin_C_A3077_v1.md#statement) | Strict decrease, limit and normalized integral representation. |
| [Finding](#finding) | [C3077 angle law](../../claims/Yin_C_A3077_v1.md#the-unitary-and-the-smaller-phase-counts) | Four-phase absolute angle and symmetry. |
| [Finding](#finding) | [C2207 construction](../../claims/Yin_C_A2207_v1.md#four-conjugations) | Unitary, denominator, normalization and phase logarithms. |
| [Finding](#finding) | [C2207 series](../../claims/Yin_C_A2207_v1.md#recovery-of-the-limit-and-the-logarithms) | Circle series and domination applied at fixed positive scale. |
| [Finding](#finding) | [C3076 discrete estimates](../../claims/Yin_C_A3076_v1.md#discrete-estimates) | Integer comparisons and entropy factorization. |
| [Finding](#finding) | [C3076 circle estimates](../../claims/Yin_C_A3076_v1.md#relative-entropy-on-the-circle) | Bins, truncation and integrability of the mixture identity. |
| [Finding](#finding) | [C2206 reduction](../../claims/Yin_C_A2206_v1.md#reduction-and-the-restriction-to-injective-inputs) | Sparse reduction for arbitrary matrices including singular inputs. |
| [Finding](#finding) | [C2209 example](../../claims/Yin_C_A2209_v1.md#four-phases-and-the-usual-sum-trace) | Four-phase specialization and actual ring and trace in (3). |
| [Finding](#finding) | [C2209 input](../../claims/Yin_C_A2209_v1.md#choice-of-the-input-and-spectral-variables) | Divergence and example identification up to the cited marking. |

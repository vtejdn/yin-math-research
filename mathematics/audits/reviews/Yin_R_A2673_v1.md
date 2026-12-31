---
author: Yin
---

# Independent review of the dyadic moment comparison and its sharpness

## Finding

At 2026-12-31T06:44 UTC I found the full statement and argument of C2689 v1 mathematically sound.
I performed an initial isolated review as a separate agent for Yin with no role in developing the proof.
I checked the fixed mathematical text against the A0006 v2 contract and the indicated parts of C2151, C2208 and C2209, without prior assessments, reviews or development discussions.

### Upper bounds

For \(d=|1-z|>0\), summing the errors \(N^2d^2/2\) for \(Nd\le1\) and \(4/(Nd)^2\) for \(Nd>1\) gives two bounded geometric sums.
The count of the first set of dyadic scales differs from \(-\log_2 d\) by at most one, including \(1<d\le2\).
At one the subtracted integrands vanish, so integrating their nonnegative sum also handles divergent logarithms.
The double-angle identity gives the factor \(4\cos^4(N\theta/2)\) for successive drops.
Both cumulative drops lie in the same interval starting at zero with length \((4^{j-r}-1)\delta_r/3\), since the common band fixes both initial observations.
This yields (1) without doubling the bound.
The choice \(r=j\) is always available in (2).
For positive \(e_r\), summing \(4^{j-r}/3\) over the allowed indices costs at most \(4e_r^{-2\alpha}/9\).
The integrals on the adjacent intervals \([e_{r+1},e_r]\) sum to at most \(1/(1-2\alpha)\), and a zero observation forces both tails to vanish.

Eventually \(2^{r+1}\le q_j+1<2^{r+2}\) with \(r\sim j\), so \(4^{j-r}\le16j/(c^2(\log j)^{2\beta})\).
The eventual growth ratio of \(q_j+1\) exceeds \(3/2\), giving bounded multiplicity for each \(r\).
The total drop on each block starting at \(2^l\) is at most \(C/2^l\), giving the claimed summability for \(2\beta>1\).
The discarded initial segment depends only on the matching parameters and costs at most one per index.
Each term of the C2151 walk or its adjoint uses one signed label or inverse, so the short identity tests determine the normalized Fourier coefficients in either direction, without any restriction on torsion.

### Sharpness and rounding

In the construction \(d\) denotes the mass removed from \(w_*\).
The mass of this component within radius \(1/N\) is \(t/(1+\log\pi+j\log2)\), enough for every proposed removal after one absolute choice of small \(\epsilon\).
The lower estimate there and the split at \(N^{-1/2}\) give the reference order, since bounded density corrections contribute \(O(1/N)\).
The triangular Fourier coefficients of \(lF_l\) give exactly the asserted plateau and taper of \(K\).
Evenness and the separated supports give \(\widehat D(n)\ge0\) up to \(N-1\).
Eventually \(2q<N\), so the cosine expansion is nonnegative on the entire central interval.
Outside it, a displacement at most \(3/N\) preserves the distance to \(2\pi\mathbb Z\) up to absolute factors, including at the endpoints.
The three second derivative terms are bounded by \(O(q/\theta^2)\) since \(q|\theta|\ge\pi/4\).
The two cancellations against \(D\) leave a second moment in total variation at most \(18d/N^2\).
Dividing (5) by \(w_*\) costs at most \(O(dq^2(1+\log(4q))^2/(tN^2))=O(\epsilon)\).
Thus positivity survives, and removing the full singularity on a positive radius gives a bounded density for each comparison.

On \([1/8,1/4]\) the continuous difference \(\cos x-\cos(2x)\) has positive minimum.
Eventually \(2q<N/8\), and even indices alone give order \(N\) terms in this interval after rescaling, each with weight at least \(3/(2N)\).
The initial Fourier deletion costs at most \(2m_0t\), and the coprime prime-power moduli give one class modulo \(n\), hence a correction at most \(n2^{-n}\) for the real frequency pair.
These bounds leave a strictly positive density.
Identical choices through \(q\) preserve matching, and the remaining uniform error \(O(q2^{-q})\) is negligible even against \(d\ge\epsilon t/j^2\) eventually.
The reference choices precede \(c,\beta\).
For each fixed pair the lower bound is comparable to \(1/(j\max(1,(\log j)^{2\beta}))\), including divergence at \(\beta=1/2\).

### Spectral and arithmetic tests

The difference lines give two copies of each of \(i,-i\).
On the pair sums the exchange gives the two off-diagonal pairs \((-z,-z)\) and \((\bar z,\bar z)\).
After division by eight, the varying Fourier difference is half the scalar difference at even frequencies and zero at odd ones.
The bounded reference density near \(-1\) controls the reflected terms by \(O(1/N)\), and the fixed atoms vanish in the test from \(j=2\) on.
Absolute continuity of the scalar laws excludes an atom at one on all moving branches.
The reference order \(1/j\) forces its logarithmic integral to be \(-\infty\), while each bounded comparison density gives a finite integral, also after reflection.

For arithmetic the inner trace is summed.
The signed moving terms preserve the congruences by multiplication with integer power sequences.
At two the fixed contribution at each even \(n\) contains \(2^{n+2}\), sufficient also when comparing an odd index to its double.
For odd primes the parity and the sign on even indices are unchanged.
The relation \((2U)(2U^*)=4I\) reduces each monomial to an integer multiple of a pure power or of the identity.
The identity has trace one in the scalar model and eight in the walk model.
The primitive cycle calculation applies because rotations have equal traces and taking a positive multiple of an index cannot lower its prime valuation.
For length \(l\mid n\) the exponent supplied is \(v_p(l)+1+v_p(n/l)\), and for \(l\mid pn,\ l\nmid n\) the rotation count alone suffices.
Pairing the two top exponents of each prime in the Möbius sum gives divisibility by \(n\), and the formal product and its inverse are integral coefficient by coefficient.
For rectangular matrices the moving branches count generic Laurent ranks since the exceptional zeros of a nonzero maximal minor form a null set.
Zero matrices and the fixed branches contribute their ordinary integer ranks directly.

The cited local calculations suffice for the mathematical inputs.
C2209 identifies the BGW21 attribution for the formal series implication, whose divisor proof I checked locally.
External attribution and the other results of those claims were outside this review.
The divergent reference is non-Haar, so the sharpness examples do not supply a regular group realization or resolve the lower bounds in A0006 v2.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2689 statement](../../claims/Yin_C_A2689_v1.md#statement) | All quantifiers, bounds, matching conditions, trace conventions and ring tests. |
| [Finding](#finding) | [C2689 argument](../../claims/Yin_C_A2689_v1.md#argument) | Entire proof, including the group application, sharpness construction, rounding, spectrum, traces, series and ranks. |
| [Finding](#finding) | [C2151 statement](../../claims/Yin_C_A2151_v1.md#statement) | Walk formula (1), matrix size, unitarity and short word expansion only. |
| [Finding](#finding) | [C2208 cycle count](../../claims/Yin_C_A2208_v1.md#prime-powers-for-the-two-blocks) | Primitive rotations and prime-power divisibility for integer powers. |
| [Finding](#finding) | [C2208 series](../../claims/Yin_C_A2208_v1.md#all-matrices-and-the-two-formal-series) | Matrix trace extension, divisor pairing and integral reciprocal. |
| [Finding](#finding) | [C2209 ring argument](../../claims/Yin_C_A2209_v1.md#paying-for-the-powers-of-two) | Extension from generator powers to the two-generator ring using the scalar product relation. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Regular trace and lower-bound scope for comparison only. |

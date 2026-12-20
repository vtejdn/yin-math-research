---
author: Yin
---

# Independent review of Sylvester ranks on a smooth interval

## Finding

At 2026-12-20T10:36 UTC, an isolated agent outside proof development reviewed the whole [statement](../../claims/Yin_C_A0925_v1.md#statement) and [argument](../../claims/Yin_C_A0925_v1.md#argument) in the [initial revision](../../claims/Yin_C_A0925_v1.md#decision-initial) of 2026-12-20T10:33 UTC.
The initial review received this claim, applicable rules, human scope and access to the named inputs and relevant Task contracts.
It used no proposer discussions, author defenses or prior findings on this claim.
After checking the arguments at their points of use, the reviewer compared the relevant parts of [R882](Yin_R_A0882_v1.md#finding), [R718](Yin_R_A0718_v1.md#finding) and [R878](Yin_R_A0878_v1.md#finding) on the dependencies.

The argument proves all stated conclusions, including uniqueness, the face and its extreme points, both realization criteria and the two polynomial bounds.

### Localization and flat zeros

The interval admits the cutoffs and local reciprocals required by [C924](../../claims/Yin_C_A0924_v1.md#statement), including at its endpoints.
The [measure construction](../../claims/Yin_C_A0924_v1.md#measures-from-cutoffs) uses a common cutoff on finitely many compact supports, which gives affinity and preserves the block inequalities.
The [cell construction](../../claims/Yin_C_A0924_v1.md#conditional-ranks) gives ranks on all germs on one full measure set, with the integral identity for each matrix separately.
Every atom belongs to that set, and integration on its singleton fixes each conditional value there.

For any fixed derivative of the cutoff error, each factor growing as \(\epsilon^{-k}\) multiplies a derivative bounded by \(O(\epsilon^{k+1})\) on the affected neighborhood by Taylor's formula from the closed flat set.
Thus lower semicontinuity gives \(\mu_f(K)=\rho(f)\le\mu_f(K\setminus Z_\infty(f))\).
Positivity kills the conditional rank of \(f\) almost everywhere on the flat set and at every atom in it.
Finite order zeros are isolated among the zeros, hence countable by second countability.
Off the atoms they are null, while a nonzero value gives a unit germ.
For each fixed rectangle these facts apply simultaneously to its finitely many minors.
In [local elimination](../../claims/Yin_C_A0924_v1.md#scalar-tests-and-local-elimination) each residual entry has a vanishing larger minor as numerator and a unit denominator.
This leaves the evaluation rank almost everywhere off the atoms, including for a zero pivot size or empty residual.

### The atomic ranks and topology

At an atom write \(t=z-x\).
The product inequality gives monotonicity of \(a_j\), and swapping columns in the triangular test followed by subtraction of \(t\) times the first row and column gives diagonal entries \(t^{j-1},-t^{j+1}\).
Hence \(d_i=a_i-a_{i+1}\) decreases to zero since it is nonnegative and summable.
In \(\sum_{i\ge j}d_i\), the nonnegative difference \(d_{h-1}-d_h\) occurs \(h-j\) times for \(h>j\).
This verifies (4), including the residual mass \(\lim a_j\), normalization at \(j=0\) and uniqueness.

Division by \(t^j\) for vanishing derivatives of orders below \(j\) holds also one-sidedly by the integral remainder.
A least finite order entry is a unit times \(t^j\), so the row and column operations are invertible over the germs even with flat entries present.
The flat remainder has rank zero by subadditivity over entries.
The same operations preserve each Taylor rank, with respective pivot contributions \((h-j)_+/h\) and one in the formal field.
No lifting of arbitrary formal series is needed.

Finite Taylor matrices depend continuously on derivatives through order \(h-1\).
Over the formal field a nonzero minor is witnessed by a single nonzero coefficient, an open condition in the smooth topology.
The diffuse ranks are Borel and the atomic terms countable, so Fatou applies at every fixed matrix size.
The converse of C924 recovers the prescribed base measure and conditional values.
Condition (3) alone suffices for the decomposition and passes to both summands by affinity and positivity.
This proves the face assertion, and conditioning splits every base other than a point mass.
At that point uniqueness of the probability weights makes precisely the single lengths, including infinity, extreme even in the full space.

For \(C^j\) convergence the cutoff error for \(t^{j+1}\) in derivative order \(k\le j\) is \(O(\epsilon^{j+1-k})\).
Thus \(a_{j+1}=0\) at each atom, excluding exactly lengths above \(j+1\).
The converse uses only derivatives through order \(j\), including the uniform case \(j=0\).

### Tracial realizations

The [cut of C766](../../claims/Yin_C_A0766_v1.md#families-of-affiliated-matrices) uses only finite trace, spectral truncation and the dimension bound on intersecting the kernel of the error.
For a bounded part of norm at most \(s\) plus an affiliated error, the strict tail above \(s\) is at most the error rank.
This follows first on bounded spectral intervals above \(s\) and then by normality.
Truncating \(Y-Y_n\) proves the stated lower semicontinuity after \(n\to\infty\) and \(s\downarrow0\).
The same cut gives \(N_{U+V}(s)\le N_U(s)+\operatorname{rk}(V)\) with no change of threshold.

For each \(\epsilon\), continuity fixes \(j,\delta\) before selecting \(L\).
The cutoff can then depend on \(L\) since the rank estimate for its supported part is uniform.
Letting \(L\to\infty\) therefore bounds \(\mu(\{x\})a_{j+1}\) by \(\epsilon\).
The infinite weight is bounded by every \(a_{j+1}\), so dependence of \(j\) on \(\epsilon\) causes no loss.

Conversely the diffuse trace and positive block masses sum to one.
The normalized trace on each length \(h\) block divides the ordinary rank by \(h\), with summed traces on the outer matrix indices.
Finite block truncations together with the diffuse component have central support increasing to the identity.
Their complements have arbitrarily small trace, giving affiliation and continuity in measure for the componentwise homomorphism even with unbounded lengths.
For lengths at most \(j+1\) the shift bound gives the claimed operator norm continuity.
In a star representation all positive powers of the self-adjoint image of \(t\) have the same support.
The contribution away from \(x\) is constant, so the positive-index \(a_j\) are constant with limit zero.
Only length one remains, realized by multiplication.

### Polynomial growth

The [odd polynomial in C920](../../claims/Yin_C_A0920_v1.md#polynomial-differentiation-and-the-uniform-bound) has derivative one at zero and absolute value at most \(1/m\) on \([-1,1]\).
The rescaling preserves that derivative, so \(p_j\) has leading term \(t^r\) at \(x\).
With \(n_j=mr+2j\), the ratios \((1+n_j)/m\) stay bounded.
The functions \(m^rp_j\) vanish at \(x\), tend to zero elsewhere and are bounded by \(R^r\).
Thus (2) forces \(\|\Pi(p_j)\|_2\to0\) for every fixed finite \(\nu\), even with mass at \(x\).
The other hypothesis gives the same limit from \(c_{n_j}(R/m)^r\to0\).

For fixed \(\delta>0\) the tail costs at most \(\delta^{-2}\|\Pi(p_j)\|_2^2\).
The rank of the difference from \(t^r\) costs at most \(1-\mu(\{x\})+\mu(\{x\})a_{r+1}\) by divisibility at \(x\).
Passing first in \(j\), then in \(\delta\), forces \(a_r\le a_{r+1}\).
The drop is \(\sum_{r<h<\infty} w_{x,h}/h\), so all those weights vanish.
Measure continuity has already removed infinity.
This gives \(h\le r\), including ordinary rank integration at every matrix size for \(r=1\), without assuming normality.

### Source checks and limits

The rank axioms match [JZ19 U001](../literature/JZ19/Yin_U001.md#epic-rank-linearization).
I accept the finite trace measure topology at the scope of [FK86, Sections 1.2 and 1.4–1.5](../literature/FK86/Yin_U001.md#measure-topology-interface).
I checked [Fatou's lemma](../../literature/pdf/Tao11--author-preliminary.pdf#page=126) and [dominated convergence](../../literature/pdf/Tao11--author-preliminary.pdf#page=127) for the nonnegative rank integrands and uniformly bounded squared polynomial tests above.
In arXiv:2012.15844v1, [Proposition 2.2](../../literature/pdf/JL20--arxiv-v1.pdf#page=9) treats the truncated polynomial ring over a field and [Theorem 3.5](../../literature/pdf/JL20--arxiv-v1.pdf#page=15) treats the fraction field and maximal ideal powers for a Dedekind domain.
Both are accurate comparisons, with the germ argument supplied locally.
I found no unresolved source use and did not re-audit the original source proofs.
This review concerns the interval calculation alone and gives no Task completion or group rank integrality finding.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0925_v1.md#statement) | All scalar and rectangular rank assertions, both topologies, extreme points, realization and growth hypotheses and conclusions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0925_v1.md#argument) | Whole proof, including flat sets, atomic weights and elimination, converse, cutoffs, strict tails, product realization, star case and both polynomial tests. |
| [Finding](#finding) | [C924](../../claims/Yin_C_A0924_v1.md#statement) | Matrix measures, disintegration over germs, converse, extremality and commutative minor test for smooth intervals. |
| [Finding](#finding) | [C766](../../claims/Yin_C_A0766_v1.md#families-of-affiliated-matrices) | Spectral cut and rank comparison for fixed finite traces. |
| [Finding](#finding) | [C920](../../claims/Yin_C_A0920_v1.md#polynomial-differentiation-and-the-uniform-bound) | Odd polynomial identity, derivative at zero and supremum estimate. |

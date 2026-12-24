---
author: Yin
---

# Independent review of sharp rank guarantees under free substitution

## Finding

On 2026-12-24T19:49 UTC I independently checked the full [initial proposal](../../claims/Yin_C_A1758_v1.md#decision-initial) for Yin.
I had no role in developing the proof.
I read the fixed statement and argument and then their mathematical inputs in an isolated context, without proposer discussions, defenses or earlier findings on this submission.
I find the two minimum rank assertions, (1)–(4) and the limitations proved under the stated effective input hypothesis.

### Effective data and compact minima

I read “effective” in the [sense of C1751](../../claims/Yin_C_A1751_v1.md#transfer), with real algebraic descriptions and norm bounds.
This qualification matters throughout the preliminary observation on \(R\).
For example, \(R(v,t)=\mathbf1_{\{|v-c|>t\}}\) with transcendental \(c\) is lower semicontinuous and semialgebraic over the reals, but no finite integral sign list detects the exceptional rank at \(c\).
With the specified data, isolating the algebraic coefficients and eliminating the auxiliary variables gives integral tests after clearing denominators.
The same elimination describes the rank images, minima and bounded suprema.
The additional coordinates for \(b\) and \(Q\) enter polynomially in finitely many word slots, so a finite common refinement suffices.

The summed input mass is \(n\), so complementing C1615 (3) gives a minimum of strict upper counts minus the error.
One can increase the threshold in those counts before inserting \(S\), without assuming monotonicity of \(S\).
The fixed compact ball maps onto every ball by \(b_0\mapsto M b_0\), including at \(M=0\).
Convergent subsequences of minimizers give lower semicontinuity, and the zero cutoff at \(q=1/4\) preserves it by nonnegativity.
At zero C1615 gives the exact free minimum \(\rho_M\).
The unrestricted base minimum is attained since the nonempty set of possible ranks is finite.

On \(h\ge a>0\) each fixed rank piece is a finite union of closed bounded sign pieces, since nonzero test values have modulus at least \(a\).
For (2) use this in the enlarged parameter space.
For (1) use sign tests deciding the unrestricted rank and impose \(1\le M\le a^{-1}\).
At a limiting point the inequality \(R(u,M,0)\ge\rho(u)\) excludes any persistent positive deficit there.
The discarded weighted deficit is at most \(na\), since \(1/(1+M^2)\le a^2\) beyond that cutoff.
The resulting envelopes admit the one-variable estimate used by C1750, and elimination can test successive integer constants and rational powers.
Taking unions of sign lists only decreases the weights.

### Affiliated matrices and logarithmic layers

The range of \(\mathbf1_{[0,M]}(|Y|)\) lies in the domain of \(Y\), and the closed affiliated expression agrees with \(T(Y_M)\) there.
Intersecting the strict upper space of \(T(Y_M)\) with this range costs at most \(r_M(Y)\) in summed dimension.
The intersection meets the low spectral space of \(T(Y)\) trivially, giving (1) with coefficient one on the tail.
Normality gives the claimed minimum by taking the threshold to zero first and then letting \(M\) increase.

For the top \(\rho\) units of mass, all mass strictly above \(t\) is used up to that quota, including when a boundary atom must be split.
The substitution \(M=e^{\alpha v/4}\) scales the tail integral by \((4/\alpha)^p\).
The other integral is bounded by \(n v_0^p+(4/\alpha)^p\Gamma(p+1)\) with the stated \(v_0\), giving (3) for every \(p>0\) even as an extended inequality.
A tail \(O(M^{-b})\) for \(b>0\) gives exponent \(\min(\alpha b/4,\alpha/2)\).
The scalar example retains unit positive mass at arbitrarily small scales.
In the circle example the scalar family has exact finite matrix estimates and C1752 applies to the generator of \(\mathbb Z\).
The base determinant vanishes at most at one phase, a set of Haar measure zero.
The shear has determinant one and second column norm \(\sqrt{1+M^2}\), forcing one singular value below \(1/M\).

### Projection dimensions and sources

The input corner has mass \(s\), so C1615 (1) bounds \(s-r_t(AP)\).
Compact minimization works for every ordinary projection rank, including zero and \(N\).
The common error in the finitely many \(S_j\) bounds the error of their maximum for every \(s\).
The remaining error can be capped at \(N\) and interpolated as stated since \(h^{-1}\ge1+\|u\|^2\), giving the power in (4) after \(t=q^{2N+2}\).
Total mass handles \(t=1\).
At zero, extending below \(\lfloor s\rfloor\) costs at most the added dimension and restricting above \(\lceil s\rceil\) cannot increase rank.
Thus C1615 (2) gives attainment under exactly the projection availability used in the claim, including integral endpoints.

I found no missing source input at this scope.
I checked the cited interfaces and used the recorded real elimination result without re-auditing its underlying root counting algorithm.
This review covers the claim and its applications of the prerequisites, without certifying a larger Task or independently re-proving the prerequisite theorems.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1758_v1.md#statement) | Effective inputs, exact ranks, bounds (1)–(4), sharpness and both limitations. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1758_v1.md#argument) | Full proof including cutoff, moment integration, examples and all projection dimensions. |
| [Finding](#finding) | [C1615](../../claims/Yin_C_A1615_v1.md#decision-reviewed-free-subspaces) | Summed trace, graph and corner comparisons (1)–(3), thresholds and attainment. |
| [Finding](#finding) | [C1750](../../claims/Yin_C_A1750_v1.md#decision-reviewed-lower-counts) | Compact sign sets, weighted decay and effective choice of constants. |
| [Finding](#finding) | [C1752](../../claims/Yin_C_A1752_v1.md#decision-reviewed-central-transfer) | Effective scalar family extended by one circle unitary. |
| [Finding](#finding) | [Cos00](../literature/Cos00/readme.md#elimination-with-rational-coefficients) | First-order elimination after isolating algebraic parameters. |
| [Finding](#finding) | [C1751](../../claims/Yin_C_A1751_v1.md#input-estimates) | Word slots, partitions, finite rank and lower estimates exact at zero. |

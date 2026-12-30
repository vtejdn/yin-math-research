---
author: Yin
---
# Independent review of simultaneous dyadic Fourier coefficients for a function and its reciprocal

## Finding

At 2026-12-30T22:21 UTC I completed an initial independent review of the entire [statement](../../claims/Yin_C_A2621_v1.md#statement) and [argument](../../claims/Yin_C_A2621_v1.md#argument) of C2621 v1.
I worked as a separate review agent for Yin, outside proof development, with the fixed mathematical text and the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) for scope.
I received no earlier findings, proof discussions or author defenses.
The argument establishes all three properties for one function and proves the stated impossibility at the faster rate.

### The comparison and both decay estimates

For fixed \(W\) the odd part of \(H\) in the first angle is odd in the second as well.
The positive sheet has a uniform complex neighborhood of the real torus, so the mixed derivative is \(O(\epsilon_0)\) there on a smaller neighborhood.
Integrating from the two nearest multiples of \(\pi\) gives the claimed product of absolute sines since each distance is at most \(\pi/2\) times the corresponding absolute sine.
Reflection preserves \(w\), and the real exponential has uniformly positive derivative on the range in use.
Thus on \(x>y\) only \(\delta(\theta,\phi)\) contributes to \(a\), with absolute value comparable to \(w|\sin\theta\sin\phi|\).
The swapped term gives the same estimate with swapped inputs on \(x<y\).
The exceptional lines have zero Haar measure.
Each sine magnitude \(s_\pm\) has bounded density near zero, where integrating \(b\) amounts to integrating \(du/(u(\log u)^2)\) at infinity.
The ordinary sine logarithms are integrable too, proving both assertions in (2).

On polydisks of radius \(c_0s\) both signed sines have relative variation \(O(c_0)\), so the lower bound for the real parts of the continued \(b\)'s is uniform even where the two zero sets meet.
Both exponential differences from the corresponding background contain the factor \(w\) times a bounded holomorphic function locally.
The Cauchy bounds therefore give zero boundary jets.
For \(v=1/s\le n^2\), maximizing with \(h(v)\le C h(n)\) costs at most \((C n h(n))^n\).
Above \(n^2\), \(\sqrt v/(h(v)\log v)\to\infty\) absorbs \(v^n\) for large \(n\).
Including the factorial gives (4), and the selected integration order makes \(C n^2h(n)/\|m\|_\infty\) uniformly less than one for large frequencies.

Conversely, at the faster rate half the exponential is summable over the two-dimensional frequency lattice.
The remaining factor absorbs \(N^n\) above \(n^4\) for large \(n\) since \(N^{1/4}/(\sqrt{\ell(N)}\log N)\to\infty\).
Below \(n^4\) maximization gives the stated derivative bound.
Continuity upgrades the almost everywhere vanishing of \(\delta\) on \(x<y\) to pointwise vanishing there.
All first-variable derivatives vanish at the adjacent diagonal.
For \(\phi\) near \(\pi/2\) and \(\theta=\phi-s\) the swapped term vanishes, and Taylor's bound with \(n=\lfloor c_3/(s\log(1/s))\rfloor\) has base bounded strictly below one.
The resulting lower bound for \(-\log|a|\) has divergent integral in \(s\) on a strip of positive \(\phi\)-width, independently of any arithmetic hypothesis.

### Polynomial tests

Separating the second Laurent variable would give a nontrivial relation over \(\mathbb C(u)\) for the background.
Since \(u^2-2(2-z^2)u+1=0\), transitivity of algebraicity would then give a polynomial relation in \(z,e^z\).
After continuation the largest exponential defeats all lower ones along the positive real axis.
This rules out a zero jet at the boundary, and analytic continuation on each open component rules out an interior zero jet by passage to its nonempty boundary.
For each normalized coefficient vector and point, a nonzero homogeneous Taylor term of one real component supplies a direction and order with a local lower bound.
Deleting intervals of radius \(m_0/(4j)\) at most \(j\) times removes at most half the sublevel length.
The divided difference estimate therefore applies on each segment for \(j>0\), while order zero excludes small values locally.
A finite cover gives a common positive exponent and constant at each fixed support.
This uniformity uses compactness of the coefficient sphere and continuity of the jets in the coefficients.

### Uniform invertibility and simultaneous rounding

The interpolation denominators give a total amplification at most \((3l)^l/l!\), and the contour ratio is at most \((3/2)/(7/2)=3/7\).
This yields the positive propagation exponent, including iteration since each new central interval lies in the preceding disk.
On the starting rectangle a value of size \(a_0\) persists on area at least \(c a_0^2 e^{-2C n}\), giving the stated square-root dependence on the weighted norm \(\epsilon\).
Along the imaginary segment the real parts of the two sines equal \(\sin(\phi/2)\cosh(\operatorname{Im}\zeta/2)\).
The real segment also has a uniform positive lower bound near the chosen \(\phi\).
The relaxed bounds survive a small fixed detour and uniform disks, giving \(|b|<1/10\) and \(|w|<3\).
Only the square root changes sheet around the simple zero.
The two rows have determinant \(-2\sinh(\Psi_+-\Psi_-)\), uniformly separated from zero since \(\Psi_+-\Psi_-=2\sqrt{2-x}+O(\epsilon_0)\).
Propagation for \(P,Q\) alone then gives \(1/\sqrt 2\le C e^{C n}\epsilon^\gamma\) by cosine orthogonality, with \(\gamma>0\) independent of the degree and all earlier changes.
This proves (5).

Differentiation in (6) gives the weighted Gram matrix of \(e^\psi e_m,-e^{-\psi}e_m\), with a single weight \(w\).
The inverse bound and the second derivative estimate make the correction map a contraction of the closed ball of radius \(r_n\) into itself for the stated target distance.
The total rounding error is at most \(C(1+n)2^{-C_{18}n}\), which fits that distance for one integer \(C_{18}\) at every step.
Earlier entries are fixed exactly, and the changes of \(H\) sum in supremum norm to at most \(\epsilon_0\).
The limit preserves reality, symmetry, positivity of the real exponential and all assigned integrals for both signs.
Opposite frequencies agree by symmetry, and the zero mode is included at step one, so one enlarged integer \(C\) works in both parts of (1).

### Sources and scope

The substantive estimates are derived locally using elementary analysis and algebra.
I found no missing substantive source input or attribution.
The comparisons in the final paragraph supply no proof premise, and I did not verify search history or priority.
The reflected function lies outside the single-function polynomial tests.
The construction gives no integral group-ring realization and settles neither lower-bound question of A0006 v2.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2621_v1.md#statement) | All three simultaneous properties, their quantifiers and the impossibility with the faster decay rate. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2621_v1.md#argument) | Whole proof including the boundary estimates, uniform polynomial tests, continuation on two sheets, simultaneous rounding, limit and converse. |

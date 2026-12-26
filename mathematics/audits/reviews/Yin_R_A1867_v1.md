---
author: Yin
---

# Inverse moments and the logarithmic loss for restricted radial operators

## Finding

At 2026-12-26T04:06 UTC I independently reviewed the full statement and argument selected in [C1903 v2](../../claims/Yin_C_A1903_v2.md#decision-initial) for Yin.
I was a separate agent with no part in developing the proof.
I formed my findings from the fixed mathematics, the relevant [A0006 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the proofs of the inputs used, without development dialogue, drafts, earlier versions or prior verdicts on C1903.
I then checked the selected dependency decisions and the scope of their review bindings.
I find all three assertions proved, including the passage to a measurable multiplier in (11).

### The angular subspace and interpolation

The columns of \(U\) have disjoint supports and norm one.
The projection \(U^jU^{*j}\) onto constants on each descendant block has diagonal \(d^{-j}\), so it tends strongly to zero on the coordinate vectors and hence everywhere.
Successive projection differences give (5), and the sine recurrence starts with \(s_{-1}=0\).
For a site \(v\), \(U^{*j}\delta_v\) is \(d^{-j/2}\) times the basis vector of its ancestor.
Removing the average over the siblings leaves squared norm \((1-d^{-1})d^{-j}\) at that ancestor's level.
The levels are distinct, which removes the cross terms in the angular density.
Its first term is positive in the interior, and the sum is bounded by two with respect to \(d\theta/\pi\).
The unitary model thus gives the asserted injectivity criterion, including null sets.

In (7) reflection preserves the normalized measures and the shift by \(z^{j+1}\) gives degree at most \(N=2j+2\).
The reciprocal polynomial bound gives the derivative estimate \(eNM\), hence the lower bound \(3M/4\) at \(r\zeta\).
The exceptional measure is at most \(a=\eta+1/(8N)\), and \(2a<1\).
On the centered arc of measure \(2a\) the Poisson denominator is \(O(a^2)\) since \(1-r\le a\), and the numerator is at least \(1/(4eN)\).
The good part of this arc has measure at least \(a\), so the subharmonic mean inequality gives \(\log(M/m)\le CNa\) when \(m<M\).
Squaring yields (7), with the factor \(N\) from \(m^2\).
The initial coefficients of \(b_j\) are \(B_jB_j^{-1}e_j=e_j\).
Consequently \(\|b_j-s_j\|^2=\langle(B_j^{-1}-I)e_j,e_j\rangle\), bounded by \(2\eta\|B_j^{-1}\|\) by scalar comparison on the spectrum of \(B_j\).
This gives (6) also at \(\eta=0\).

Orthogonality of the different \(w_j\) in the angular fibers makes (8) a sum of squared norms, uniformly \(O_d(\eta)\) once \(e^{C\eta}<\sqrt d\).
Every correction \(U^k w_j\) has level increased by \(k-j>0\), so the error vanishes on all earlier sites and ties.
Division on \(J\) uses \(\overline f\) for the adjoint, giving \(M^2=(1+C_d\eta)/s^2\) as a common upper bound for the squared column norms.
Compression to any finite set ordered by increasing level therefore meets C1902 (1).

I checked C1902's interpolation and moment argument at \(p=(1+x)/2\) and \(r'=\max(2,r)\).
The error \(z_j\) is known before the bit at \(j\) is read, so multiplication by the centered random factor \(\eta_j\) gives a martingale difference.
The strict order leaves these pre-correction errors as separate coordinates of the final error martingale.
Its maximal estimate absorbs the term with factor \(32\sqrt{2r'}\,\epsilon/(1-p)\le\sqrt2/4\), so the conditional \(r'\)-moment of the inverse diagonal is bounded by \((4M^2)^{r'}\).
The finite quadratic suprema increase to the full inverse form.
For the translation invariant Gram operator the diagonal moment at \(p\) thus costs at most \(p(4M^2)^{r'}\) in the expected root trace.
The [transfer in C1663](../../claims/Yin_C_A1663_v1.md#decision-reviewed-inverse-transfer) multiplies this by \((x/p)(1-(x/p)^{1/(r'-1)})^{1-r'}\) at the strictly smaller retention \(x\).
This gives the trace moment, uniformly for a common admissible \(s\), and \(u^{-r}\le 1+u^{-r'}\) gives the remaining orders.
For a larger positive operator the projection onto the lower spectral space of \(K_x\) is injective on the corresponding lower space of the larger compression by the strict inequality on the complementary space.
Polar decomposition and integration of the resulting counts give the extension in (1).

### Counts and the two scales

If the transform of \(\xi\) is supported on a set of angular measure \(\eta\), each sine coefficient has norm at most \(\sqrt{2\eta}\|\xi\|\).
This proves (9), and on at most \(m\) coordinates the sum from \(j=k\) onward costs at most \(\sqrt{2m\eta}\,d^{-k/2}\|\xi\|/(1-d^{-1/2})\).
With \(k=\lceil\log_d(2m)\rceil\) this gives the stated bound for C1901's squared concentration.
On a fixed compact interior interval the first density term also bounds angular measure by a constant times full spectral mass.

In (10) the two errors are at most \(\sqrt q/4\) each.
A retained unit vector vanishing on the exceptional blocks would have squared error at least \(q/2\) from block averaging, contradicting (10).
For a given site there are \((d+1)d^{k-1}\) possible centers and at most \(d+1\) parent choices per center.
The union over ends is therefore measurable and stationary even though a single choice of end need not be.
For each block the exponential estimate uses \(1-e^{-1}-1/2>1/8\).
The stationary projection onto the union is injective on the low spectral space, so its trace gives (2) without assuming independence between blocks.

For \(A-\lambda\) the angular window is \(O_\lambda(s^\alpha)\) by linear or quadratic variation of cosine.
With small fixed \(c'>0\), \(k=\lfloor c't^{-\alpha}\rfloor\) is admissible eventually and \(q d^k/8\) dominates the logarithm of the prefactor.
For the reverse bound the two first differences of \(b\) have opposite linear terms with phase factors \(e^{\pm\mathrm i\theta_0}\).
They cancel at both endpoints, giving \(O(N^{-2})\) there and \(O(N^{-1})\) in the interior after normalization, since the packet norm is comparable with \(\sqrt N\).
The support stays away from the boundary indices.
For residual at most \(t/2\) and support size \(m\le 2\sum_{j=0}^N d^j\), C1901 (2) gives \(a_x(t)\ge 3x^m/(4m)\).
Indeed retention of this support gives projected squared norm at least \(3/4\), bounded by the diagonal sum on the support.
Rescaling the operator and threshold together preserves the projection.
Taking \(N=\lceil C't^{-\alpha}\rceil\) proves the lower scale in (3), also allowing the stated adjacency normalization.

### Full retention and the random order

The continuous spectral distribution makes \(u\) uniform for the group trace.
The multiplier is positive almost everywhere, and \(\ell(u)\ge 1/u\) gives infinite full loss.
For \(0<q\le1/4\) the interval \(u\le2q\) supplies dimension \(2q\) at or below the stated singular threshold.
Intersecting with the mask leaves at least \(q\), measured in the original trace.
The Gram logarithm doubles the loss there, giving \(2q\ell(2q)=1+h(1/q)\) without a continuity assumption on \(h\).

C1414 (4) applies at a fixed shift \(a>0\) to \(P_j(A)^2+aI\) on the initial segment of the uniform order.
The shifted matrices have finite propagation and bounds \(a,1+a\), regardless of zeros of the polynomials.
In the closed walk proof the largest site is unique even for repeated visits, and the rank-two bound after adjoining a site gives a summable majorant after division by the walk length.
Thus this use requires no approximation of an unshifted determinant.
The bounded polynomial approximation in the root \(L^2\) norm gives convergence on every translated basis vector and hence strong convergence, also for the squares.
For each realization the mask compression inherits the same spectral bounds, as does the compression to the root and its predecessors whenever the root is retained.
Continuous functional calculus therefore gives strong convergence for the logarithm on the first and for the inverse on the second.
For the latter compression \(B\), the constrained minimum is \(1/\langle B^{-1}\delta_e,\delta_e\rangle\) by normalizing \(B^{-1}\delta_e\) at the root and approximating in the constraint by finite vectors.
The logarithms are uniformly bounded at fixed \(a\), permitting expectation first.
All predecessors of a retained root are present, so the limiting minima decrease to \(d_e^2\) as \(a\downarrow0\) by testing each finite vector.
Subtracting logarithms from \(\log 2\) for \(a\le1\) permits monotone convergence on both sides, including full retention.
This proves (11).
Integrating the root indicator in \(q\) gives \((1-U_e)^\beta\) by Tonelli, and \(h(t)+e^t\) forces divergence for every \(\beta>0\) in a single example.

The selected decisions for C1902, C1901 and C1414 have independent bindings in [R1866](Yin_R_A1866_v1.md#review-bindings), [R1865](Yin_R_A1865_v1.md#review-bindings) and [R1372](Yin_R_A1372_v1.md#review-bindings) covering the uses above.
The [Bethe lattice reference](../literature/BS11/readme.md#unaudited-discovery-overview) supplies a comparison only.
I found no missing proof input and made no assessment of priority or of the proof in that article.
The measurable example gives no integral group-ring counterexample and this review does not certify completion of A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1903_v2.md#statement) | All three assertions, angular and stationary measures, uniformity, domination, both linear scales and the endpoint example. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1903_v2.md#argument) | Whole proof of (1)–(11), including the exact ordered interpolation, invariant block comparison, finite packets and both limits for the random order. |
| [Finding](#finding) | [C1902](../../claims/Yin_C_A1902_v1.md#decision-reviewed-ordered-interpolation) | Finite order condition (1), the higher moment estimate and the trace bound (4) at smaller retention. |
| [Finding](#finding) | [C1901](../../claims/Yin_C_A1901_v1.md#decision-reviewed-sparse-concentration) | Squared coordinate concentration and finite support lower bound (2) with common rescaling. |
| [Finding](#finding) | [C1414](../../claims/Yin_C_A1414_v1.md#decision-reviewed-random-past) | Stationary dimensions, finite propagation formula (4) at positive shift and the weight and deletion convention in (3). |

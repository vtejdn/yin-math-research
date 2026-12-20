---
author: Yin
---

# Independent review of harmonic energy recovery at one aspect ratio

## Finding

At 2026-12-20T09:45 UTC I found the full [statement](../../claims/Yin_C_A0918_v1.md#statement) of C918 v1 supported by its [argument](../../claims/Yin_C_A0918_v1.md#argument) as registered at 2026-12-20T09:41 UTC.
I was the isolated reviewing agent for Yin and took no part in developing the argument.
For this initial review I received the fixed claim, its named inputs and their necessary dependencies, the applicable rules and the authorized Task scope.
I checked the proof directly without proposer dialogue, author defenses or prior findings on this claim.

### Harmonic coordinates and the bounded case

In [C916 v2](../../claims/Yin_C_A0916_v2.md#harmonic-coordinates), the [word rule](../../claims/Yin_C_A0841_v1.md#why-the-regular-trace-transfers-the-whole-fox-matrix) and [inverse on the supports](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) apply to the weighted generator columns.
The inner projection \(J\) gives \(JB=LT\) for the weighted inner column \(L\), and \((PB)^*PB=B^*PB\).
The polar factor of \(PB\) gives the row \(a\) with zero step mean by symmetry and second moment \(q\).
For a bounded positive multiplier with \(qH=H\), even with smaller support, the two covariance limits reduce by cyclicity and \(HqH=H^2\) to \(\mathcal Z_d(H^2Y)\) and \(E_Z(X)H^2\).
The vanishing of cross terms uses conditioning before the later step, and generation by \(u(G)\) identifies the Cesàro limit on bounded inputs with \(E_Z\).

The [first-pair expansion](../../claims/Yin_C_A0874_v2.md#the-two-resolvents) keeps both copies of \(H\) next to the enclosed input or outside the enclosed output, respectively.
The full input identity at order zero includes the kernel.
Summing the diagonal blocks with prefactor \(1/l\) yields \(k/l\) on the output and \(1\) on the input.
The maps are uniformly bounded in both norms at fixed \(H\), so the recursion passes to \(L^2\) limits by splitting differences of products.
The Catalan bound and faithful probability trace give a common compact spectral interval for the circular products.
The limits on continuous functions are norm contractions since each uniform operator bound survives \(L^2\) convergence.
Thus the resolvent limits are norm real analytic on the positive ray.
Near zero the second series gives \(R=(I_d+tLW)^{-1}\), and the first gives (1).
The lower bound \((1+tK)^{-1}I\) on \(L\) ensures that the substituted equation continues along the ray.

### Finite matrices and arbitrary affiliated columns

Scalar moment convergence by itself would leave the conditional conclusion unchecked.
The [specific choice in C917](../../claims/Yin_C_A0917_v1.md#word-sums-at-increasing-sizes) bounds the sum of absolute product estimates using the error \(16^r/m_n\) per word from the finite permutation model.
The normalized trace on the finite coefficient matrices leaves the ordered coefficients in \(M\), and the remaining normalized block average is norm contractive.
Each of the \(2r\) letters costs at most one extra factor \(\|H\|\), giving error at most \(\|H\|^{2r}/n\) for \(r\le n\).
Each circular pair contributes the path probability, which sums to the endpoint probability even with these multipliers.
For every fixed nonnegative integer \(h\), the bound \(K^{h+j}/(K+1)^j\) on the limit superior of the \(h\)-th tail moment above \(K+1\) tends to zero as \(j\) increases.
This controls the square of any fixed polynomial on the discarded region and the bounded resolvent there.
The normalized diagonal average contracts probability \(L^2\), giving the asserted conditional limit.

Zero augmentation removes the derivative of the left cutoff in [C917 (7)](../../claims/Yin_C_A0917_v1.md#enforcing-the-full-norm-bound).
Below the cutoff the multiplier error tends to zero in norm and the normalized derivative is bounded in measure by its second moment.
Above the cutoff the error has vanishing normalized rank.
For the doubled square sequence the reversed inverse paths preserve weights, adjointing all coefficient matrices preserves the pairing count, and the two diagonal products receive equal weight with \(k\) unchanged.

In the resolvent difference identity, the two terms cost at most \(\sqrt t\,\delta/2\) each for a norm error \(\delta\).
A rank error \(e\) gives rank at most \(2e\) and norm at most one since both resolvents are positive contractions.
Thus the two successive cuts cost at most \(\sqrt t\,\delta+\sqrt{2e}\) in probability \(L^2\).
The [rank cuts](../../claims/Yin_C_A0766_v1.md#families-of-affiliated-matrices) apply size by size because the [support comparison](../../claims/Yin_C_A0698_v1.md#cost-of-a-single-approximation-in-rank) is homogeneous in a common trace divisor \(lN_n\).
In [C917 (4)](../../claims/Yin_C_A0917_v1.md#an-upper-bound-for-all-inputs) the surviving inner term has a fixed row \(T\) repeated \(kN_n\) times, multiplied by a contraction and scaled by \((8k+1)/\sqrt n\).
Its tails vanish with factor \(c\), and clipping \(H\) costs at most \(c\) times the summed spectral tail, uniformly in \(n\).

Local strict order comparison gives uniqueness and decreasing \(x_{t,j}\).
The transform error from clipping is bounded in \(L^1\) by the same summed tail before multiplication by \(c\).
Bounded convergence in the commuting calculus passes (1) to the limit.
A central kernel would annihilate both terms, proving full support.
For \(W=0\) this gives \(x_t=I\) and zero relative logarithms.

### Inversion and the two scales

Comparing the equations in \(x_t\) and in \(t x_t\) gives both inequalities (8).
On a compact positive parameter interval these give uniform norm continuity, so agreement of the central solutions at scalar parameters gives agreement for step parameters on central cuts and then for their norm limits.
The bounded fractions converge in the joint calculus with each \(W\) separately.
On \(e_r\), the parameter \(v(I-cF_1(v))^{-1}\) lies in \([v,2v]\) for \(0<v\le r\), giving equality of the two cut transforms there.
The geometric expansion at any \(v_0>0\) has radius at least \(v_0\) even for unbounded \(W\).
Continuation followed by \(e_r\uparrow I\) proves equality everywhere, with no uniform smallness assumption at zero.
After \(w=(1+y)^{-1}\), the derivatives at one give \(w(1-w)^j\) up to nonzero scalar factors.
Together with the known mass \(dI\) these test all polynomials and determine the measure after pairing with normal positive functionals.
Central step approximation also verifies the converse.
In a factor scalar traces suffice at fixed ratio.
For general centers (2) uses \(\mathcal Z_d((I-x_t)I_d)=d(I-x_t)\le cd^2I\), allowing scalar recovery after taking the limit in \(n\) at each ratio and then sending \(c\) to zero.

For (3) the finite output logarithm is the integral of a bounded resolvent difference with respect to \(dr/r\) on \([s,t]\).
For bounded \(H\) the logarithmic derivative of \(x_t\) has coefficient \(x_t-I+cF(tx_t)=0\), leaving \(I-x_t\).
For each truncation the central quotient lies in \([s/t,1]\) and the quotient containing \(W_j\) in \([1,t/s]\).
Full support and bounded convergence in the joint calculus therefore pass both logarithms to the limit in \(L^2\).
The summed diagonal map is bounded there at fixed \(d\).
No individual unbounded logarithm has to be integrated.

### Source checks and scope

I found the invoked source interfaces sufficient.
I checked [AP18, §9.1](../../literature/pdf/AP18.pdf#page=146), Theorem 9.1.2, Remark 9.1.3, Lemma 9.1.4 and Proposition 9.1.6 in the local draft, printed pp. 140–142.
They apply to the given tracial algebra and justify the normal bimodular expectation, its \(L^2\) projection and central cyclicity.
I accepted the inspected [NS06 circular cumulants](../literature/NS06/Yin_U003.md#inspected-passages) with tracial state normalization and [FK86, §§1.2, 1.4–1.5](../literature/FK86/Yin_U001.md#measure-topology-interface) for finite-tracial affiliated operations.
The commuting bounded convergence argument suffices for the variable parameter without any separate theorem on continuity of inversion.
I did not re-audit the original source proofs.
[C832](../../claims/Yin_C_A0832_v1.md#relative-logarithms) provides a comparison only.
This finding concerns the prescribed sequences and the full family of positive resolvent parameters.
It gives no Task completion assessment for [A0009](../../tasks/Yin_T_A0009_v1.md#contract) or rank quantization conclusion for [A0004](../../tasks/Yin_T_A0004_v2.md#contract) or [A0005](../../tasks/Yin_T_A0005_v1.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0918_v1.md#statement) | All specified affiliated families, rectangular and doubled square tests, conditional limit and support, both inversion regimes and relative logarithms. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0918_v1.md#argument) | Whole argument from the bounded pairing recursion through finite conditional averages, measure estimates, central substitution, inversion and integration at positive scales. |
| [Finding](#finding) | [C916 v2](../../claims/Yin_C_A0916_v2.md#argument) | Weighted harmonic projection and polar decomposition, covariance convergence, rectangular pairings and compact bounds. |
| [Finding](#finding) | [C917 v1](../../claims/Yin_C_A0917_v1.md#argument) | Derivative decomposition, finite model and absolute error estimates, polynomial correction and square construction. |
| [Finding](#finding) | [C766 v1](../../claims/Yin_C_A0766_v1.md#families-of-affiliated-matrices) | Norm and rank cuts under common trace scaling. |
| [Finding](#finding) | [FK86](../literature/FK86/Yin_U001.md#measure-topology-interface) | Finite-tracial affiliated products, adjoints and measure topology. |
| [Finding](#finding) | [AP18](../../literature/pdf/AP18.pdf#page=146) | Section 9.1 on conditional expectation and the center-valued trace. |
| [Finding](#finding) | [C832 v1](../../claims/Yin_C_A0832_v1.md#relative-logarithms) | Scope of the comparison with regularized logarithms. |

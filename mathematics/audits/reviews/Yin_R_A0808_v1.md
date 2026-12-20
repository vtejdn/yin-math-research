---
author: Yin
---

# Independent review of the projective zero count for tracial matrix polynomials

## Finding

At 2026-12-20T03:34 UTC I found the full [statement](../../claims/Yin_C_A0853_v1.md#statement) supported by the [argument](../../claims/Yin_C_A0853_v1.md#argument) in the revision [registered at 2026-12-20T03:31 UTC](../../claims/Yin_C_A0853_v1.md#decision-initial).
I was the separate reviewing agent for Yin and took no part in developing the proof.
For this initial review I received the fixed claim, its mathematical inputs, the applicable rules and the scope of the [multiplicity test in A0009](../../tasks/Yin_T_A0009_v1.md#flexible-milestones).
I saw no proposer discussion, defense or earlier review of this claim.
I checked the argument and the relevant dependency proofs before consulting [R807](Yin_R_A0807_v1.md#finding) for C852 and the [pencil comparison in R430](Yin_R_A0430_v1.md#transcendental-rank-finding) for C488.
This finding covers C853 alone and makes no Task completion assessment.

### Jet dimensions

A scalar unit and a centered local coordinate change act on truncated series by invertible triangular maps, with diagonal given respectively by the unit's constant term and powers of the nonzero first derivative.
A projective linear change therefore allows any prescribed finite list to lie in an affine chart.
The two representatives off the poles differ by an invertible scalar, and C852 gives the same generic rank on the overlap by full area there.
In particular arbitrarily many distinct maximal-rank evaluations are available after the change.

All ranks here use closed images.
For a bounded evaluation map, its image of the dense polynomial range is dense in its image of the range closure.
Polar decomposition gives the dimension of the closed image of a restriction as the dimension of its domain minus that of its kernel.
Evaluation on \(k\) maximal-rank points thus bounds \(\dim V\) below by \(kr\).
On the input side the jet map has trivial scalar kernel by divisibility by the monic product \(P\) of degree \(k\), and equal scalar dimensions make it invertible also after tensoring.
On the output side an element of the kernel in \(V\) has quotient by \(P\) of degree less than \(D\).
For \(D>0\) the \(D\) additional evaluations of this quotient are injective together, with values in closed ranges of total dimension \(Dr\).
For \(D=0\) the kernel is zero.
This gives \(\sum_i(b_{k_i}(a_i)-k_i\beta)\le Dr\) without any assumption of closed operator range.
For a fixed finite set each order can approach its own supremum independently.
The first order detects every rank loss, and for each positive threshold the number of masses exceeding it is bounded by the total bound divided by that threshold.
This proves the countability and the measure bound in (1).

### Curvature and normalization

At fixed positive scale the local Gram matrices are uniformly positive on compact sets.
In \(H_{\bar z}H^{-1}H_z\) the mixed terms are \(l_z C^*A\) and \(l_{\bar z}A^*C\), and the quadratic scalar term is \(|l_z|^2H\).
Subtracting from \(H_{z\bar z}\) leaves \(u C^*K^{-1}C+u l_{z\bar z}I\).
The trace derivative and subtraction of the scalar residue give (3), with first term \(u\|K^{-1/2}CH^{-1/2}\|_2^2/2\).
The second term is nonnegative because \(uH^{-1}\) equals the identity on the kernel and \(D\ge0\).
The argument applies also after the successive divisions since nullity is upper semicontinuous by spectral truncation at a positive threshold.

The factors \(z^D\) on the matrix and \(|z|^{2D}\) on the scale produce \(D(n-\beta)\log|z|\) in the adjusted potential.
The change of area cancels the conformal factor of the Laplacian.
The derivative in \(\log R\) of the second chart's smooth mean at \(1/R\) is \(O(1/R)\).
With the factor \(1/(2\pi)\), the divergence theorem therefore gives total mass \(Dr\), including the cases \(r=0\) and \(D=0\).
The derivative in \(\log u\) is \((\mathrm t(uH^{-1})-\beta)/2\), bounded by \(n/2\) and tending to zero at maximal rank.
Integration over the scale interval of length \(\log h\) gives local \(L^1\) convergence of the difference from constant scale even when both potentials diverge.
This suffices for the distributional comparison on each chart.

### Every weak limit

Fix any one weakly convergent subsequence before choosing the center or the order.
In each division the removed projection has trace equal to the corresponding jet increment by C852.
For \(w\ne0\) the radial factors are invertible, and the phase is unitary.
Differentiation along \(B(t)\) gives the displayed integrand since the two trace contributions from the Gram derivative agree and cancel the factor \(1/2\).
Its limit at maximal rank lies between \(\mathrm t(p_j)-\beta\) and \(\mathrm t(p_j)\), since the trace of the compression of the kernel projection to \(p_j\) is at most \(\beta\).
The negative orientation makes the larger endpoint give the lower bound.
The uniform bound \(b_k(a)|\log|w||\) at each fixed radius permits passage to the mean, and the exceptional angles may depend on the circle.

The mean of the last adjusted divided potential is increasing by (3).
Using the lower bound at \(R_0\) and the upper bound at \(r_0\) for the limiting difference gives exactly the asserted right side of the radial inequality.
The test function is continuous even at the center and at the outer circle, and extends by zero across the rest of the sphere.
After division by \(-\log r_0\) it lies in \([0,1]\) since \(R_0<1\), and it tends to the indicator of the center.
Thus the same limit measure dominates \(b_k(a)-k\beta\) at every \(a\) and every \(k\), with no further subsequence and no difference of infinite limiting logarithms.
Taking the separate suprema and summing over the countable positive atoms proves (2).
If their sum is \(Dr\), the nonnegative remainder has zero mass and compactness forces convergence of the full family.

### Inputs, finite logarithms and examples

For C852 the auxiliary column preserves the first \(k\) Taylor blocks, and its positive-scale comparison gives the lower nullity bound after division by a negative logarithm.
In the reverse comparison the identity action in C836 realizes Haar circle integration, reversal of both block orders gives the required Taylor matrix, and the width correction on both sides is \(n\log\epsilon\).
The increment bound gives the mean nullity upper bound on each circle.
In the plateau test the residue difference at \(p+1\) is precisely \(\beta\), so a finite first adjusted term and the uniform upper bound force finiteness of the second.
The rescaled truncation weights give \(h_{p+1}-h_p=p(n-\beta)-R_p=b_p-p\beta\), including \(p=0\).
Consequently one passing test yields a finite potential somewhere, and equality of the atom with \(J\) holds at each passing center.
A finite value in either chart gives local integrability there, hence a finite value on the overlap and local integrability in the other chart.
The resulting local Riesz limits determine the global weak limit.

For each nonzero diagonal copy \(t^D\) with \(D>0\) the jet nullity at \([1:0]\) is \(\min(k,D)\) and vanishes elsewhere.
Zero columns contribute exactly \(k\beta\) in the padded example, and zero rows change no kernel.
The constant case \(D=0\) has no zeros and both totals vanish.
For the column \((s,t)^{\mathsf T}\), injectivity of each constant coefficient forces all jet kernels to vanish by recursion.
The Laplacian of \(\tfrac12\log(1+|z|^2)\) is \(2/(1+|z|^2)^2\), yielding the stated diffuse probability.

I found no unresolved source use.
C488 supplies the earlier interpolation comparison only.
The trace and circle formulas used here are derived in the linked project arguments.
I relied on R807 for the scope of its HS07 comparisons and did not re-audit the external proofs.
The argument leaves uniqueness open when neither convergence criterion applies.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0853_v1.md#statement) | All grades and rectangular sizes, both charts, every weak limit, the convergence and equality criteria and both examples. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0853_v1.md#argument) | Whole argument for (1)–(3), including image closures, the order of the limits and the simultaneous quantifiers. |
| [Finding](#finding) | [C852](../../claims/Yin_C_A0852_v1.md#decision-reviewed-analytic-count) | Generic rank on each circle, kernel division, trace and mean formulas, local convergence and the finite test (4)–(5). |
| [Finding](#finding) | [C488](../../claims/Yin_C_A0488_v1.md#pencils-and-the-total-size-of-their-rank-drops) | Distinct-point interpolation in (2) as a comparison. |
| [Finding](#finding) | [C832](../../claims/Yin_C_A0832_v1.md#relative-logarithms) | Cyclic differentiation of trace logarithms on positive invertible paths. |
| [Finding](#finding) | [C836](../../claims/Yin_C_A0836_v1.md#opposite-bounds-from-the-two-windows) | Positive-scale triangular increment in (2) for the identity action. |
| [Finding](#finding) | [C844](../../claims/Yin_C_A0844_v1.md#residues-and-normal-variations) | Residue and omitted logarithm on the input singular law. |

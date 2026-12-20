---
author: Yin
---

# Independent review of the projective product formula with one finite logarithm

## Finding

At 2026-12-20T23:10 UTC I found the full [statement](../../claims/Yin_C_A1058_v1.md#statement) supported by the [argument](../../claims/Yin_C_A1058_v1.md#argument) in C1058 v1 [registered at 2026-12-20T23:07 UTC](../../claims/Yin_C_A1058_v1.md#decision-initial).
I was the separate reviewing agent for Yin and took no part in proof development.
For this initial review I received the fixed claim, its mathematical inputs, the applicable rules and the human scope of the [A0009 multiplicity test](../../tasks/Yin_T_A0009_v1.md#flexible-milestones).
I saw no development dialogue, author defense or earlier review of this claim.
I checked the argument and its dependencies at their uses before comparing the independent findings for [C852](Yin_R_A0807_v1.md#finding), [C853](Yin_R_A0808_v1.md#finding), [C1046](Yin_R_A1005_v1.md#finding) and [C1052](Yin_R_A1011_v1.md#finding).
This review covers C1058 alone and makes no Task completion assessment.

### Orders at all points

Each chart representative is norm holomorphic.
A full value for each factor separately gives nullity zero almost everywhere in its chart by C852, even when every logarithm diverges.
In that argument the [positive-scale increment](../../claims/Yin_C_A0836_v1.md#opposite-bounds-from-the-two-windows) uses the identity action on the circle, and the width corrections cancel before division by the negative logarithm of the scale.
The [nullity limit](../../claims/Yin_C_A0844_v1.md#residues-and-normal-variations) requires no finite logarithm.
On the overlap the frame factors are nonzero scalars, so both factors are full almost everywhere in both charts.
The intersection has full area and the Sylvester product inequality gives the same conclusion for each product.

The [tracial rank](../../claims/Yin_C_A0844_v1.md#ranks-and-rational-charts) uses the projection onto the closure of the range and the summed trace on matrices.
For a chart polynomial \(X\) and a full value at \(\lambda\), C1046 gives \(v(X(\lambda+t))\ge r(X(\lambda))=m\).
The finite coefficient span places this matrix in the scalar tensor subring.
Composition through \(\mathbb C(t)\subset\mathbb C((t))\) identifies the restriction with the natural rational rank.
It is [greatest](../../claims/Yin_C_A1028_v1.md#maximal-extensions) since the ground field is algebraically closed, so translation, which permutes the competing ranks, preserves it.

At \(p=t-\lambda\) the change to powers of \(p\) identifies multiplication modulo \(p^n\) with the Taylor matrix by scalar basis changes.
Thus \(\ell_{p,n}=b_n\), and the increasing limit is \(J(\lambda)\) because \(\beta=0\) and \(\deg p=1\).
In [C1052, (4)](../../claims/Yin_C_A1052_v1.md#additivity-at-finite-places) the last block of length \(j\) loses at most \(\ell_{p,i+j}(Y)-\ell_{p,i}(Y)\) upon intersection with the image of \(Y\), by [projection additivity](../../claims/Yin_C_A0982_v1.md#dimension-calculus-on-all-modules).
Taking \(i=j\to\infty\) squeezes the product nullity limit to the sum in either order.
C853 bounds the resulting atomic masses.
At infinity the projective atom uses the order at zero of the reversal with the assigned grade, before the rational divisor correction.
The products of the reversed factors are the reversals at grade \(a+b\), even for a missing leading coefficient or a factor of grade zero.

### Relative trace logarithm

For a contraction \(A\), put \(K=D^{1/2}Q\) as in (3).
Then \(\|K\|^2\le\|B\|^2/(\|B\|^2+\epsilon^2)<1\).
Congruence by \(H^{1/2}\) takes \(I-tK^*K\) to \(H-tB^*DB\), whose endpoint is \((AB)^*AB+\epsilon^2 I\).
The [cyclic trace derivative](../../claims/Yin_C_A0832_v1.md#relative-logarithms) cancels the congruence factors for each fixed positive scale.
The value at zero supplies exactly the subtraction of \(2f_\epsilon(B)\).
The norm bound permits termwise traces of the logarithm series for both \(K^*K\) and \(KK^*\), with equal traces of every positive power.

Full rank of the square \(B\) gives both support projections equal to \(I\) by polar decomposition and faithfulness.
Consequently \(A^*A\le I-KK^*\le I\), with strong decrease to the lower endpoint almost everywhere.
For fixed \(\eta>0\) the logarithm after adding \(\eta I\) is uniformly approximable by polynomials on \([\eta,1+\eta]\), so the traces converge in the trace representation.
This bounds the upper limit of the original traces by \({\rm t}\log(A^*A+\eta I)\).
Trace monotonicity and spectral integration as \(\eta\downarrow0\) give the matching lower endpoint, including a possible value of \(-\infty\).
A finite value for \(A\) gives local integrability in both charts by C852 and the overlap.
Hence \(-{\rm t}\log|A|\) dominates the absolute difference in (2) almost everywhere in the contraction case.

For general \(A\), the integrand in the scale correction for \(B\) is
\(\tfrac12\log((s^2+\epsilon^2/c^2)/(s^2+\epsilon^2))\).
It lies in \([-\log c,0]\) and tends to zero for \(s>0\).
The zero mass at \(s=0\) almost everywhere and total singular mass \(m\) justify dominated convergence first in the singular law and then over the disk.
The term \(m\log c\) cancels the shift in \({\rm t}\log|A/c|\).
No difference of divergent unregularized logarithms occurs.
Taking the adjoints in the order \(A^*B^*=(BA)^*\) preserves the required singular laws, fullness almost everywhere and integrable bound.

### Measures and sequences

For each grade \(D\) the change to the projective scale costs at most \(m\log((1+|z|^2)^D)/2\) in the potential and tends to zero almost everywhere by the full rank just verified.
This gives a vanishing distributional error on each compact chart test, independently for \(B\) and the two products.
The normalized Laplacian of the limit in (2) is \(\rho_A\) by C853.
The two chart potentials for \(A\) differ by a harmonic frame term on the overlap.
A smooth partition of unity therefore gives the asserted convergence on smooth sphere tests, and the total variation bound \((a+2b)m\) for either difference gives weak convergence on continuous tests.

For any sequence \(\epsilon_j\downarrow0\), if \(\rho_{B,\epsilon_j}\) converges to \(\mu\), both product measures converge to \(\mu+\rho_A\).
Conversely convergence of either product to \(\nu\) forces convergence of the \(B\) measures to \(\nu-\rho_A\) on that very sequence by (1).
Every such limit dominates its algebraic measure by C853, so subtraction gives precisely the translation by \(\rho_A-\alpha_A\) for positive residual limits.
This requires no uniqueness of the limit for \(B\).

### Source coverage

I found no unresolved source use.
I accept the [Jiang–Li field extension and tower law](../literature/JL21/Yin_U002.md#jl21-u002) from arXiv v2, Theorem 6.7 and Proposition 9.1, at the recorded scope.
The normalized rank guarantees invariant basis number and the tower law allows both infinite field extensions here.
I used the existing source inspections for that law, [finite residue extensions](../literature/The26b/Yin_U002.md#residue-fields-of-finite-type-algebras) in the scalar comparison and the HS07 comparisons in R807.
The local trace estimates and the holomorphic curve arguments are supplied by the project proofs.
I did not re-audit the original external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1058_v1.md#statement) | Both products, additive atomic measures, weak differences and positive residual limits on the same sequences under the two stated levels of hypotheses. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1058_v1.md#argument) | Whole argument including the two charts, generic rank, local orders, (2) and (3), rescaling, adjoints, global weak convergence and its converse along each sequence. |
| [Finding](#finding) | [C852](../../claims/Yin_C_A0852_v1.md#statement) | Generic full rank independently of logarithms and local integrability from a finite value. |
| [Finding](#finding) | [C853](../../claims/Yin_C_A0853_v1.md#statement) | Jet masses, projective scales, trace differentiation, total masses, convergence for A and positivity of all residual limits. |
| [Finding](#finding) | [C1046](../../claims/Yin_C_A1046_v1.md#statement) | Constant coefficient bound for the translated polynomial and natural rank on the Laurent tensor subring. |
| [Finding](#finding) | [C1052](../../claims/Yin_C_A1052_v1.md#statement) | Fullness over the rational field, linear places, finite local additivity and reversal at the assigned grade. |
| [Finding](#finding) | [JL21](../literature/JL21/Yin_U002.md#jl21-u002) | Natural extension and restriction through the rational field in the Laurent field tower. |

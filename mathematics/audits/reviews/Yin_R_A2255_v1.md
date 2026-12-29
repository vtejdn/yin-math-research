---
author: Yin
---

# Integer scales and moving spectral cuts for one real parameter per sign

## Finding

At 2026-12-29T07:49 UTC I independently reviewed the whole [C2287 v2 proposal](../../claims/Yin_C_A2287_v2.md#decision-initial) for Yin.
I worked in a separate agent context and took part in neither development nor revision.
I read the fixed statement and proof, including their note on the output index, then the relevant parts of the six declared dependencies.
I consulted no earlier version, review, development discussion or author defense.
The earlier proposal supplies provenance only.

**The proof establishes the full statement.**
The graph equations and selector rank differences in C837 use supports and relative inverses on affiliated columns, so no norm bound on the letters enters here.
C1022 applies over the real field to the trace rank on the affiliated algebra.
Each proper one-variable sublevel is finite, giving common generic sites for the system and its augmentation.
In the calculation from C2282 the two evaluations serve different purposes.
Evaluation at \(m+l\) sites is injective on the output lists, whereas interpolation at \(m\) sites allows arbitrary input values there.
The rank difference is therefore at least \(m(p+c)-(m+l)p\), including for selectors whose image has dimension below its width.

For fixed \(k\), clearing powers and filtering pairs gives the lower bound \(\mathrm tP_k\ge b\) because division may introduce poles only in the witnesses.
Increasing the finite systems preserves the dimensions needed for coordinate kernels by taking image supports and subtracting from the total dimension.
For each lifted finite projection \(Q\), a common right cutoff \(E\) gives norm convergence of the lifted pairs on \(E\).
On the omitted part, contractivity gives \(\|(I-P(u))Q(I-E)\|_2^2\le\mathrm t(I-E)\).
Passing to \(P_k\) gives
\[
 \|P(u)-P_k\|_2^2=b-\mathrm tP_k+2\|(I-P(u))P_k\|_2^2
 \longrightarrow b-\mathrm tP_k .
\]
Nonnegativity forces equality of the traces and proves (6).

The limiting compression has mass \(b-i_k\) at zero by orthogonality to the input image.
Its mass at one is \(i_{k+1}\), since division of the vanishing output by \(u\) identifies the horizontal part with \(I_{k+1}\).
The compact change of variable reverses the endpoints, giving (7).
The weak limit retains at least the limiting kernel mass, so \(i_{k+1}\ge b-r\).
For the input filtration, multiplying (1) by \(u^{-j}\) puts the leading input in \(I_{-j}\) with Laurent witness \(u^{-j}W_0\).
For the output filtration, \(u^{j+1}(u^{-j}Y_0)=uY_0\) and \(uX_0\) has zero constant term.
Thus the bound for degree \(j\) is \(b-i_{j+1}\), including \(j=0\).
The two nonnegative sums in (8) force the endpoint limits \(b,b-r\), hence total weight \(r\).
Their infinite sums count each \(w_k\) respectively \(\max(-k,0)\) and \(\max(k,0)\) times, proving (2) even for \(r=0\) or \(l=0\).

With the common limiting tuple and adjoint letters, C972 and C958 cover ranks and graph entry products uniformly under every shared positive dilation.
For uniformly bounded tuples, polynomial approximation on a fixed spectral interval gives the slope test for each fixed pencil from moments.
At a constant site rank convergence controls the mass at zero.
On a punctured subsequence translation or reversal preserves the degree bound, and the omitted exponents carry mass at most \(2lp/m\le 2lD/m<\epsilon\).
The finitely many scaled open intervals become disjoint, so weak lower bounds and convergence of both ranks give the required common cover.
This excludes a sequence of sites requiring unbounded lengths.

The scalar integral in C2148 has absolute density \(1/(\pi\cosh(s+\log|\lambda|))\) for \(\lambda\ne0\).
The two tails cost at most \(4e^{-T}/\pi\) per covered spectral value and the integrand vanishes at zero.
Contractivity permits telescoping in trace norm, and bounded lengths permit integration of the uniform joint comparison in C958 with separate parameters for each sign.
Kernel projections supply endpoint atoms, including for squared singular value thresholds.
This use of C2148 requires no discrete rank assumption.

I found no missing substantive citation in the argument at these interfaces.
I did not re-audit the dependencies in full, check external originals or assess Task completion.
The conclusion gives no bound on the logarithmic integral of the omitted mass.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2287_v2.md#statement) | All graph and singular law limits, moment bounds, simultaneous covers and uniform joint comparisons. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2287_v2.md#argument) | Whole proof including both filtrations in (8), moving sites and sign truncation. |
| [Finding](#finding) | [C837](../../claims/Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Affiliated graph equations, selector dimensions and graph compression. |
| [Finding](#finding) | [C1022](../../claims/Yin_C_A1022_v1.md#decision-reviewed-generic-center) | Rank sublevels on the real line. |
| [Finding](#finding) | [C2282](../../claims/Yin_C_A2282_v1.md#decision-reviewed-projected-multipliers) | Evaluation and interpolation for the section estimate. |
| [Finding](#finding) | [C972](../../claims/Yin_C_A0972_v1.md#decision-reviewed-pointwise-uniformity) | Fixed tests with a common limiting tuple imply uniform affine comparison. |
| [Finding](#finding) | [C958](../../claims/Yin_C_A0958_v1.md#decision-reviewed-uniform-slopes) | Uniform rank comparison and joint words in projected solution entries. |
| [Finding](#finding) | [C2148](../../claims/Yin_C_A2148_v1.md#decision-reviewed-moving-cuts) | Sign integral, graph blocks and integration of products. |

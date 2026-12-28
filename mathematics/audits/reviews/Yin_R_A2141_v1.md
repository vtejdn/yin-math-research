---
author: Yin
---

# Independent review of weighted separation and cyclic products for the full point set

## Finding

At 2026-12-28T09:09 UTC I found the full statement and argument of [C2176 v1, initial decision](../../claims/Yin_C_A2176_v1.md#decision-initial) valid at the declared interfaces.
I performed the initial review for Yin as an isolated agent with no role in developing the proof.
I received the fixed proposal and its scope, inspected the required portions of the cited Claims and checked their selected versions.
I used no development discussion, author defense or prior review finding.

### Integral lifts and the gap

The full grid permits the identity basis change in C1358.
Its marked product gives the sign \(1-\zeta\) after the final signed permutation, including after reduction at \(p=2\).
Each target real entry can be approximated independently by an integer in the prescribed residue class of the transposed block divided by the common scale.
For the Gaussian construction, the logarithm of the number of net tests is at most \(32M(\log(eq/32)+a\log 33)=o(ar)\).
The two squared norm thresholds straddle one strictly, so the two exponential moment bounds dominate this count.
The net errors give singular bounds \(4/5\) and \(6/5\), also for smaller sets by zero extension.
The partition estimate \((6/5)^2\lceil q/32\rceil<q/8\) leaves a strict margin, as does \(4/5>1/\sqrt 2\).
This justifies taking the scale large after fixing the finite matrix.

The based word for a right leg has label \(P_{O_z}R_{z,v}P_{W_v}^{-1}\).
Right translation and its inverse therefore identify the two full coefficient fibers, even if \(\beta(H)\) is a proper subgroup of \(B\).
At a given tip and label there is exactly one possible predecessor label per point.
In the full grid \(xw=y^2\) has \((q-1)q+q=q^2\) triples, giving \(M\) singular points.
For a nonsingular point the images of the two matrices \(C_{z,v}\) for distinct \(v\) span the four-dimensional space, so the leading coefficient cannot annihilate both.
Conversely a retained nonsingular predecessor at degree \(n>0\) requires \(h_{n-1} C_{z,v}=h_n\ne0\).
Any nonzero entry on the right imposes a nontrivial scalar affine constraint or has no solutions, giving at most \(M\) points.
At degree zero there are no such predecessors.
Thus \(L=3M\) suffices and each input loses at most one leg.
Summing (6) on retained blocks and the whole norm bound on discarded blocks gives the stated positive difference.
Taking adjoints of rows identifies this lower bound, after undoing the scale, with a lower bound for \(V^*\).
In particular \(P=I-V^*(VV^*)^{-1}V\) acts on rows by orthogonal projection off the closed row image.

### Weighted confinement and recovery

Right translation by \(b_0\in B\) increases a weight by at most \(2^{\deg b_0^{-1}}\), uniformly in the center.
This proves (7) by summing over coordinates even when distinct group elements have identical images.
Each retained or discarded incidence changes weights by at most a factor of two.
The two transfers in the exceptional-tip count leave the positive coefficient \(q/3-4L/(L+1)\) on the input side.
The same estimate with unit weights forces termination.
At nonexceptional tips all retained terms together with discarded terms from \(A\) use at most \(2L=6M\) distinct point blocks.
The outside inputs have at least \(q/2\) retained legs there, so the lower bound \(\sqrt{q/4}\) dominates the remaining discarded norm \(\sqrt{q/8}\) on these inputs.
For a single coordinate the lone output site cannot meet the threshold for any addition, forcing any preimage to vanish.

In recovery the two transfers give the factor \(4L/((q-1)(L+1))<1\) for every center simultaneously.
The supremum is at least one on nonempty sets, which bounds the number of steps by \(O(1+\log(1+W(f)))\).
Usable tips admit rational left inverses on all their remaining columns by (6).
Applying them on disjoint output blocks and selecting distinct components before undoing the translations bounds each step independently of the size of the fibers.
The unscaled forward map is integral, so a common local denominator to the power of the step count clears the entire recovery.
For the minimizing input \(x\), confinement bounds \(\|f-x_A V\|_2\) by a constant times \(\|fP\|_2\).
The recovery residual annihilates \(x_A V\) and can vanish on \(f\) only if \(fP=0\).
Otherwise a nonzero coefficient has modulus at least the reciprocal of the denominator bound, giving (2) with the recovery norm estimate.

### Rows, powers and circuit size

Right multiplication by either \(V\) or \(P\) preserves each left coset summand, so restriction to \(H\) works even without centrality of \(\zeta\) in the overgroup.
On the infinite cyclic fibers a nonzero \(Y_h\) acts injectively by Fourier transformation.
Thus every projected target row is nonzero and has norm at most \(p^{-h}\|Y_h\|_1\) after scaling.
Taking logarithms in (2) yields exponential growth for each row.
The residue lift adds at most one image for the central term and a fixed number of right translates for the product with \(V\).
The equal-moment construction in C2175 gives a nonzero polynomial of subexponential coefficient norm divisible by \((1-\zeta)^h\).
Its telescoping identity uses only centrality in \(H\) and \(UV=(1-\zeta)I_t-pD\), so it applies to the new lifts.
Multiplication by the quotient polynomial adds no new images under \(\beta\) to a row of \(D^h\).

Under the extension hypothesis, truncation at \(T^{n+1}\) separates every translated degree ball by cancellation of its center.
The order bound holds with \(C_1=p|\mathrm{GL}_4(k)|\), including \(n=0\).
The HNN relation is respected since both identified elements map to the identity.
Each cyclic factor contributes at most \(C_1(n+1)\) choices even with arbitrary intervening translations.
Summing the degree shells costs at most \(l C_1^d d!\,2^{d+1}\) for integer \(d\ge0\), including singletons.
This gives (5) for sufficiently large \(h\) as in (4).
Expanding a circuit of \(j\) gates gives at most \(2^j\) paths of length at most \(j\), also with reuse and residue coefficients.
For \(j\le h\) the resulting bound is \(h\le C(1+j\log(2+h))\), and \(j>h\) already suffices.

I verified the cited internal inputs at the uses below, including the comparison to C1297.
I found no missing substantive input in the deduction.
The review does not re-audit the underlying Claims or external sources, establish a result for arbitrary lifts or certify Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2176 initial](../../claims/Yin_C_A2176_v1.md#decision-initial) | Fixed proposal dated 2026-12-28T09:07 UTC and its declared input selection. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2176_v1.md#statement) | Full-grid lifts, weighted bound, every coordinate and every row, both equations, powers, covers and circuits with their respective overgroup hypotheses. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2176_v1.md#argument) | Whole proof from the Gaussian construction through the cyclic product and circuit estimates. |
| [Finding](#finding) | [C753](../../claims/Yin_C_A0753_v1.md#decision-reviewed-stable-counterexample) | Polynomial leg matrices, their images and inverses in all characteristics. |
| [Finding](#finding) | [C754](../../claims/Yin_C_A0754_v1.md#decision-reviewed-free-kernel) | Based paths, label order and compatibility with all faces. |
| [Finding](#finding) | [C755](../../claims/Yin_C_A0755_v1.md#decision-reviewed-hyperbolic-examples) | Full point set, affine coordinates, marks and large-field parameters. |
| [Finding](#finding) | [C756](../../claims/Yin_C_A0756_v1.md#decision-reviewed-cyclic-separation) | Finitely presented torsion-free central extension, infinite cyclic kernel, full quotient and modular product. |
| [Finding](#finding) | [C1358](../../claims/Yin_C_A1358_v1.md#decision-reviewed-central-lifts) | Full-grid interpolation, block dimensions, scalar restriction and signed permutation. |
| [Finding](#finding) | [C2175](../../claims/Yin_C_A2175_v1.md#decision-reviewed-polynomial-separation) | Adapted row estimates, confinement, rational recovery, short central targets and telescoping identity. |
| [Finding](#finding) | [C1297](../../claims/Yin_C_A1297_v1.md#decision-reviewed-prefix-count) | Comparison only with the earlier gate operations and inserted scalar factor. |

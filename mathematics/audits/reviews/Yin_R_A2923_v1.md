---
author: Yin
---

# Relative volumes tested on output columns

## Finding

At 2027-01-01T16:51 UTC I independently reviewed the full [statement](../../claims/Yin_C_A2933_v1.md#statement) and [argument](../../claims/Yin_C_A2933_v1.md#argument) of C2933 v1 for Yin.
I had no part in developing the proof.
I received the fixed mathematics, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the specified mathematical inputs in isolation, without prior findings on this proof or development discussions.
I find the assertions valid, including the restricted infimum and the limit with prescribed selection sizes.
The equivalences transfer bounds in both directions and supply no bound for all inputs on their own.

### The two estimates

The positive laws of \(|T|\) and \(|T^*|\) coincide by the polar isometry.
Their masses at zero also agree since both total masses are \(k\).
Thus the upper \(r\) units of the decreasing rearrangement omit precisely the kernel, and monotone convergence gives \(L_h(r)\uparrow L\), allowing infinite loss.
In (7), the selected input sites are orthonormal before application of the coisometry, so \(Z\) is contractive even for rectangular \(Q\).
The diagonal readings of \(Q^*D^{\oplus d}Q\) are independent of the right translate within each type.
Summing them gives \(m\,\mathrm t(Q^*D^{\oplus d}Q)=md\,\mathrm t(D)\) by rectangular cyclicity, the full convolution identity \(QQ^*=I\) and right coset decomposition.
In particular \(P\le\pi\) gives \(\alpha\le r\), and \(0\le R^2\le R\) gives \(0\le\beta\le\alpha\).

Orthonormalizing \(U\) gives image singular values \(s_j\in(0,B]\) with product \(v(Y)/v(U)\).
For a corresponding unit left singular vector \(y=Tz\) with \(\|z\|=1/s_j\), the inverse of \(|T^*|\) on its support takes \(y\) to \(Wz\), since \(Wz\) lies in that support.
The vector spectral law has no mass at zero and its inverse second moment is at most \(s_j^{-2}\).
Scalar Jensen gives \(\mathbb E f_h(x)\le\tfrac12\mathbb E\log(B^2/x^2)\le\tfrac12\log(B^2\mathbb E x^{-2})\le\log(B/s_j)\).
Summation gives \(\operatorname{Tr}(PDP)\le H_Y\) for \(D=f_h(|T^*|)\).
For coordinate inputs \(v(U)=1\) and the positive integer Gram determinant of \(Y\) gives the claimed upper bound on \(H_Y\).
In (1) the two contributions come from \(PZ\) and \((\pi-P)Z\).
Contractivity bounds the first after applying \(D^{1/2}\), and the second has squared norm \(M(r-\alpha)\) before applying it.

For (2), \(RPR\le R^2\le R\) and (7) dominate the proposed measure by the entire singular law, with mass \(\operatorname{Tr}(PR^2)/M=\beta\).
Taking the largest singular values first minimizes its cost since \(f_h\) decreases, including partial atoms.
Splitting \(RP=P-(I-R)P\) gives the squared error norm \(M\gamma\) before weighting.
The extra cost to reach \(\theta\) is at most \(h(\theta-\beta)_+\), also when \(\theta>r\).

### Attainment in the limit

The [real comparison and spectral splitting in C2870 v2](../../claims/Yin_C_A2870_v2.md#spectral-intervals-of-trace-one) apply to \(G*\mathbb F_2\) for arbitrary \(G\).
The two free generators give infinite conjugacy classes off the identity and an infinite cyclic subgroup supplying symmetric arcs of any trace in \([0,1]\).
The corner between two nonzero projections in this factor is nonzero.
For real projections, one of the real or imaginary parts of a nonzero corner element yields a nonzero real polar isometry.
Maximal orthogonal families of these isometries give comparison within the real form.
This allows nested cuts in atoms and extension of \(W\) across the two complementary projections of equal trace.
For \(P_i=VE_{ii}V^*\), the \(i\)-th diagonal expectation of \(V^*|T|^jV\) equals \(\mathrm t(P_i|T|^j)\) for \(j=1,2\).
These are interval means in the original trace because the repeated trace scales by \(d\).
The extension agrees with \(W\) on the selected ranges, giving the first moment for the paired inner product and the second for the squared norm.
Jensen bounds the cost, and the ordered endpoint ratios telescope to at most \(B/\lambda\) in product.

The [full approximation in C2919 v1](../../claims/Yin_C_A2919_v1.md#removing-a-diagonal-ambiguity-in-the-orthogonal-approximation) applies in size \(kd\ge5\).
In particular its bracket averages keep one diagonal entry and send the other to zero in trace square norm by averaging distinct conjugates.
This removes the diagonal freedom that could change the paired readings.
Both orthogonals can therefore be approximated at fixed \(d\), where all selected limiting image norms are at least \(\lambda\).
Common right shifts within each pair preserve those readings and avoid finitely many forbidden labels at each step.
Disjointness makes the image Gram matrix diagonal and eliminates every off-index inner product with \(Z\).
Since \(R\) is now a projection, \(d\gamma=\sigma-\operatorname{Tr}(PR)=\sigma-\sum_{i\le\sigma}|\langle v_i,z_i\rangle|^2/\|v_i\|_2^2\).
Clearing the input denominator preserves both this identity and the exact cost.
For the strict cutoff \(Be^{-h}\), the omitted plateau including equality costs exactly \(h\) per unit.
The floor loses less than \(1/d\) in trace and (8) gives \(\gamma\to0\), proving the reverse bound in (2), with the empty selection sufficient at \(t_0=0\).

### Prescribed sizes and scope

At \(x<B/\sqrt{2kd^2}\), the integrand in (3) is at most \(dx^2/B^2\le1/(2kd)\), so the total excess over the upper spectral mass is at most \(1/(2d)\).
Subtracting one after flooring suffices, including when the selection is empty.
The angle budget strictly exceeds \(\log(2kd^2)\), allowing arbitrarily accurate feasible approximations and giving \(C_d\le L\).
For every feasible choice, \(0\le r-\alpha\le r-r_d+2/d+(2+\lceil\log_2(2kd^2)\rceil)/d\).
This tends to zero for each input, so (1) at fixed \(h\) gives \(L_h(r)\le\liminf C_d\) before removing the cutoff.
This proves (6) even for \(L=\infty\).
The extra unit in the forward bound allows nonattained infima, while \(r\log(2b)\ge0\) gives the converse with the same cost bound.
The rational product test uses exponent \(2dn\) for a cost bound \(n\log 2\).
Free product reduction preserves word testing and torsion-freeness in the stated class.
For \(1-g\), the subgroup translates have disjoint supports but the full correlation at \(g\) is nonzero.
The squared singular law has mean two and variance two, so strict Jensen indeed contradicts the weakened (1) for large \(h\).

### Sources

I found no missing substantive source for these deductions.
I checked [Ope26k, §B1, pp. 27–28](../../literature/pdf/Ope26k.pdf#page=27) in the copy identified in [C2919 v1](../../claims/Yin_C_A2919_v1.md) as the 9 December 2026 edition.
The one-point calculation includes the scale factor and division by the row count.
This motivates the ordinary volumes only.
[C1203 (1)](../../claims/Yin_C_A1203_v1.md#two-finite-lists-of-columns) and [C2874 (2)](../../claims/Yin_C_A2874_v1.md#finite-selections) supply comparisons for frames and balanced labels.
The proof of (7) needs neither integrality of the frame nor the injectivity assumed in C2874.
I checked the cited upstream arguments at the interfaces used here, without reauditing the entire upstream chain or the tensor paper.
This finding covers C2933 v1 only and does not establish completion of A0006 v2.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2933 v1 statement](../../claims/Yin_C_A2933_v1.md#statement) | All hypotheses and conclusions, including singular inputs, both infima, the prescribed sizes and quantitative transfers. |
| [Finding](#finding) | [C2933 v1 argument](../../claims/Yin_C_A2933_v1.md#argument) | Entire proof through the failed subgroup test, including the cited comparison, approximation and source interfaces. |

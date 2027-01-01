---
author: Yin
---

# Uniform loss smaller than every prescribed multiple of the logarithmic range

For A0006 v2 on S49, C2844 suggests the following property.
For every finite list of group labels, every \(\eta>0\), every coefficient tuple in any finite tracial algebra of state one with sum of norms at most one, and \(0<s\le1\), ask for
\[
  J_s\left(\sum T_b\otimes\lambda(g_b)\right)
       \ge J_s\left(\sum T_b\right)-K(\eta)-\eta\log(1/s).
\]
Here \(K\) depends on the labels and accuracy but not the algebra, coefficients or \(s\).
One can use matrices as coefficients in a normalized matrix algebra.
This condition implies C2840 (1) by dividing by the negative half logarithm and then using affiliated truncations.

For locally indicable amenable groups first choose a finite set with small relative boundary under all pair differences of the shifts.
The Gram operator plus \(sI\) compressed to the set gives the finite expansion.
The gap of its trace logarithm above the compressed infinite logarithm is bounded by the trace log ratio with the inverse compression, by applying the compression inequality to the inverse.
The excess product has rank at most the boundary count and the norm ratio is at most \((1+s)/s\).
Use C2844 on the full finite matrix.
For a group with amenable quotient and a kernel satisfying the property, compress on the quotient and compare finite matrices over the kernel with their augmentation using the property there.
Jensen on the quotient gives a comparison with the full quotient.
This does not require the extension to split.

Pass to graph products with arbitrary permutation actions using C1905.
Apply the upper half-plane interpolation and resampling to the same enlarged matrix at parameter \(s\), taking the regulator in its selfadjoint form to be \(s\) as well.
The norm of the inverse at the endpoints is \(O(1/s)\) by explicit elimination, so this only costs a bounded quantity.
The arguments at the changed corner still have imaginary part at least \(s\).
Their variable part has bounded norm and the constant part can be factored on the left, leaving a matrix with norm and inverse norm \(O(1/s)\).
The augmentation has the same bounds.
Thus the local difference of full logarithms costs at most a constant and an arbitrarily small multiple of \(\log(1/s)\) per occurrence.
Track each orbit separately.
This should prove the stated condition on all iterates of graph products with permutation actions from locally indicable amenable groups.
It is also natural to test the converse or a necessary obstruction using the fixed-size divergent input in A0006.

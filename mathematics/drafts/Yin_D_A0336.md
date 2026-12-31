---
author: Yin
---

# A single difference and the number of heights

For A0006 v2 on S49 and S110, the extra row in D335 suggests an even smaller system for the norm test.
Use just \(X(1-u)\) with \(u\) a single free letter and \(X\) a contraction over the original group \(H\).
Keep the input on \(m-1\) successive heights of \(H*\langle u\rangle\), measuring the least norm quotient.
The difference creates \(m\) outputs.
After identifying the layers these are \(m\) independently conjugated copies of \(X\) applied to a list \((v_i)\) of sum zero, with the original input given by partial sums.
If the summed trace \(p(t)\) below \(e^{-t}\) for \(|X|\) satisfies \(mp(t)>k\), where \(k\) is the number of columns, some nonzero list exists with each \(v_i\) in the small subspace by dimension.
This gives a norm ratio at most \(2 e^{-t}\).

If instead \(mp(t)\le1/16\), vectors in the small subspaces have their sum bounded below uniformly.
On free product words not starting with factor \(i\), the compression of the corresponding projection is the identity coefficient of that projection and has norm at most \(p(t)\).
The parts on words starting with the designated factor have orthogonal ranges as the factor varies.
Consequently any list with sum zero must have a fixed fraction outside the small spaces, up to loss \(1/\sqrt m\) in the norm from the sum of errors.
This makes the least ratio at least \(c m^{-3/2} e^{-t}\).
The two mass thresholds bracket the logarithmic gains by quantiles, with just an additive cost \(O(\log m)\).
Summing gains at \(m=2^j\) with weights \(1/m\) therefore gives the original logarithm.
Use the finite auxiliary column of C2762 for singular inputs.

Separated intervals have disjoint output layers so a total height cardinality bound gives the same answer.
Each layer can also be restricted to the indicated free product of the \(m\) conjugates of \(H\), by decomposition on right cosets.
Thus both the number of group labels added and the word template for the comparison are fixed as the heights increase.
A gain at least \(cm\) at arbitrarily large heights already gives individual divergence, and a single arbitrarily large multiple in a fixed complexity family refutes uniformity.

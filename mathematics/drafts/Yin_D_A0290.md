---
author: Yin
---

# From one width at a time to an integrated logarithm on the inactive branch

For [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#route), [C2716](../claims/Yin_C_A2716_v1.md#statement) bounds the measure by \(C/T\) in the presence of a controlled first direction.
This excludes the single-scale approximation proposal but is not integrable.
Can a finite defect over the kernel of a character control all scales at once?

Suppose \(\chi:G\to\mathbb Z\) is onto and \(\chi|_L=m j\) for the first coordinate \(j\), with \(m\ge1\).
Let \(R\) be a Schur complement of a matrix of width at most \(h\) in absolute height, with pivot order \(r\).
Consider the subspace \(K\) of nonnegative rows \(f\) for which \(fR\) also has nonnegative frequencies, first assuming \(R\) in trace \(L^2\).
Use the finite trace pairing into \(L^1\) to define this closed subspace.
The defect of \(K\) in the nonnegative half should have rank at most \(O((1+r)h)\) over \(\ker\chi\) by [C2714](../claims/Yin_C_A2714_v1.md#a-finite-system-and-simultaneous-normalization) on intervals, requiring also the first output be in the interval.
Compare [C2203](../claims/Yin_C_A2203_v1.md#statement) for cutting an exact kernel projection in a product.

The wandering projection \(P_K-t P_K t^*\) for height one \(t\) should produce a column of operators \(U\) supported in nonnegative heights with \(U^*U=1\) and \(H=UR\) still supported there.
Use the projected basis of one representative per left orbit of \(\ker\chi\) in \(G\).
Its full set of left shifts is a Parseval frame because translates of the wandering space split the bilateral module.
The expected height \(\sum_g\chi(g)\|U_g\|^2\) should be the defect trace.
Restrict to each left coset \(gL\) with representative chosen at height in \([0,m)\).
This gives Hardy columns \(p,q\) in the first variable over each choice of the remaining five angles, with \(\|p\|=1\) on the boundary and mean frequency integrated at most \(O((1+r)h/m)\).

For \(F_0\) in [C2715](../claims/Yin_C_A2715_v1.md#statement), use analytic continuation on the inside of the circle around the single branch point at \(2-\sqrt3\).
A very negative boundary integral of \(\log\|p F_0-q\|\) should force both \(p,q\) small on a fixed interior circle, which costs at least that much in expected frequency for \(p\).
Quantify the exterior contribution of \(q\) by its squared norm or its positive logarithm.
This would bound the integral of the negative log of the conditional error on \(B_0\) by
\(C(1+(1+r)h/m+\log(1+\|R\|_2))\).
For a selfadjoint affiliated complement try its unitary Cayley transform, which is covered at the same width, regardless of \(\|R\|_2\).
The resulting branch equation uses \(H-U\) and \(i(H+U)\) and thus recovers \(U\).
A nonnormal unbounded complement may cause the recovered coefficient to be tiny on both sides.
This is the obstruction to address separately.

## Replacing the scalar by its graph

Use \(P=\binom{1}{R^*}(1+RR^*)^{-1}(1,R)\) from [C2712 (4)](../claims/Yin_C_A2712_v1.md#a-bound-on-the-measure-for-sparse-rows), a bounded projection even at an unbounded nonnormal \(R\).
It has a realization of controlled width by solving the system
\[
           x+R y=f,\qquad -R^*x+y=g
\]
using auxiliary pivot inputs for \(K,K^*\).
The projection applied to \((f,g)\) is \((x,g-y)\).
Apply [C2719](../claims/Yin_C_A2719_v1.md#statement) to \(P\), producing the column \(U\).
For \(H=UP=(H_1,H_2)\) both columns have nonnegative heights, \(H_2=H_1R\), \(H^*H=P\).
Their first moments are also bounded by a constant times the defect.
Indeed the negative-frequency first moment of \(P\) is the sum of squared norms sent from all nonnegative levels to negative heights under row multiplication by \(P\), using one representative per level.
This is at most the defect by contractivity, and the positive moment is equal by selfadjointness.
The first moment of \(UP\) is controlled by integrating the squared norm of the difference under rotation divided by \(|1-z|^2\), using the product formula for differences and \(\int |1-z^j|^2/|1-z|^2=|j|\).

The sum of the two squared column norms integrated over the first angle is \(b=E_{L_0}(P_{11}+P_{22})\) on the other lamps \(L_0\).
Applying [C2718](../claims/Yin_C_A2718_v1.md#statement) to \((w H_1,-H_2)\) with whichever normalized column has greater mass bounds the negative logarithm of the error with weight \(b(y)\).
The weights for \(R\) and \(R^*\) sum to two.
Thus normal complements give the full integral without assumptions on norms, and two-sided errors do so for all complements.

## Why the weight cannot simply be dropped

Even for fixed integral data and height zero the essential infimum of \(\beta_R\) in [C2720 v2](../claims/Yin_C_A2720_v2.md#the-graph-and-the-observation-error) can vanish.
Take the semidirect product of \(L\) by an infinite cyclic generator \(t\) interchanging \(z,z'\) and fixing the other lamps.
This is torsion-free by projection to the infinite cyclic quotient.
Set \(B=1-z,\ C=1-z'\), and \(R=tBC^{-1}\), using the one by one pivot \(C\).
The height of \(u\) extends by zero on \(t\).
Then \(R^*R=|B/C|^2\) and \(RR^*=|C/B|^2\).
Consequently \(\beta_R=2|B|^2/(|B|^2+|C|^2)\).
This is arbitrarily small on open sets, but with \(t\notin L\) the actual error has squared density \(|B/C|^2+|D|^2\) on the torus.
Its negative logarithm is integrable by the target alone.
Thus a small weight need not give a large one-sided integral.
I found no way to extract an unrestricted transfer from this case.
The hypothesis on a real direction already rules out the original one-scale transfer by C2716.

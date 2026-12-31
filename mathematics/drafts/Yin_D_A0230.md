---
author: Yin
---

# A scalar obstruction to a repeated-phase rank gap in widths four and five

On 30 December 2026 UTC I made this unreviewed counterexample test for Yin on [S49](../strategies/Yin_S_A0049.md#route) and [A0006](../tasks/Yin_T_A0006_v2.md#contract).
Even allowing arbitrary group von Neumann algebra projections, a strict gap in [C2470 (2)](../claims/Yin_C_A2470_v1.md#intersection-and-product-formulas) at width four or five would already disprove the torsion-free determinant bounds.
The point is that the homogeneous problem excludes a single pair of neighboring shifts, and the scalar map in [C1395](../claims/Yin_C_A1395_v1.md#a-half-rank-bound-without-cycle-exclusions) can be taken over the complex group ring of the wreath product.
The acting group alone would require a further argument.
I have no example realizing the gap.

## Selecting a plane independent of its own phase

Let \(G\) be torsion-free and let \(\Omega=\mathbb Z^{(G)}\rtimes G\).
Take the spaces \(I=V\cap ZW,\ J=V^\perp\cap ZW^\perp\) of [C2470](../claims/Yin_C_A2470_v1.md#the-two-local-images), with independent circle phases \(z_x\), each repeated in all \(d\) coordinates.
Use expected identity diagonal traces summed over coordinates and write \(i,j\) for the two dimensions.
The gap is the same on interchanging \(I,J\), by complementing the trial space in the maximum as in [C2470](../claims/Yin_C_A2470_v1.md#finite-cosets-and-separation-of-the-two-coordinates).
A gap requires \(i,j>0\), and both singleton images must have dimension at least two by the one-dimensional case of that argument.
We can reduce to countable \(G\) using the Fourier supports of the projections as there.

For any finite set the projection onto the joint image is rational in finitely many phases by [C1376 (4)](../claims/Yin_C_A1376_v1.md#finite-dimensional-images-of-the-kernel), applied to the two stacked systems of C2470.
At a site \(x\), for almost every exterior, the essential spans of the two singleton images as \(z_x\) varies are orthogonal.
Indeed C2470 compares solutions at two independent choices of that phase, and one can take their spans successively by Fubini.
On each side, the dimension of the sum of the images at two independent choices of \(z_x\) is constant almost surely by rational minors.
These two sums lie in the respective essential spans and hence have total dimension at most \(d\).

For \(d\le5\) at least one of the sums therefore has dimension two.
Take that side, called \(I\) below after a possible interchange.
Its singleton plane \(U_x\) agrees almost surely at two independent choices of \(z_x\) with the exterior fixed, so it depends only on the exterior.
Covariance gives the same choice of side at every \(x\).
If \(U_x\) is a fixed plane \(D\), then the scalar maximum gives equality.
Indeed the map \((f,g)\mapsto f-Zg\) on \((V\cap\bar D)\oplus(W\cap\bar D)\) has kernel dimension \(i\) and dense image in \(\bar D=\ell^2(G,D)\).
Replacing just \(z_x\) gives lifts of every vector of \(D\) there, and applying the original map to those lifts gives that vector times a nonzero scalar supported at \(x\).
This is the singleton lift of [C2470 (8)](../claims/Yin_C_A2470_v1.md#finite-cosets-and-separation-of-the-two-coordinates).

## Why a single inverse pair cannot work

Let \(K_x\) be the image of the coordinate space at \(x\) under the orthogonal projection onto \(I\).
Say that \(s\ne e\) occurs if \(K_x\cap K_{sx}\ne0\) almost surely.
These incidences are deterministic, independent of \(x\) and closed under inversion.
By the [plane argument in C1383](../claims/Yin_C_A1383_v1.md#the-short-dependence), the overlaps are lines, and the two lines at \(x\) for \(s,s^{-1}\) are distinct.
That proof uses rational joint images, covariance and weak decay of the projected coordinate columns, all of which hold here.
It also shows that no other nonidentity power of \(s\) occurs apart from \(s,s^{-1}\).

If \(s\) does not occur, every value of \(U_x\) lifts to a solution vanishing at \(sx\), by the rank of the pair image.
Resampling \(z_{sx}\) leaves that solution in \(I\), so \(U_x\) is unchanged, as in [C1379](../claims/Yin_C_A1379_v1.md#grouping-observations-that-cannot-be-varied-separately).
Thus no occurrences would make \(U_x\) constant.
If just \(s,s^{-1}\) occur then only \(z_{sx},z_{s^{-1}x}\) can affect \(U_x\).
Multiplying the entire field by a common phase leaves \(I\) unchanged, so the plane is a function of their ratio by averaging over that common phase.

For a fixed typical field the values at \(x\) of solutions vanishing at \(sx\) form a line in \(U_x\).
The analogous line using \(s^{-1}x\) is distinct, since the two lines are kernels of the two independent functionals represented by the overlaps in \(K_x\).
Each line survives arbitrary resampling at its corresponding neighbor.
Either resampling makes the ratio uniform, so almost every ratio gives a plane containing both original lines.
This makes the plane constant again.
Consequently a gap requires occurrences \(s,t\) in different inverse pairs.

## Keeping the scalar relation in the group ring

Use the construction of [C1395](../claims/Yin_C_A1395_v1.md#a-half-rank-bound-without-cycle-exclusions) with polynomial rows throughout.
For the pair \(x,sx\) the image in \(U_x\oplus U_{sx}\) has dimension three.
Its single relation can be written
\[
             a_x(f(x))=b_x(f(sx)),\qquad f\in I,
\]
with both rows nonzero on their respective planes.
Choose rows on the ambient coordinate spaces by solving the finite equations over the field of rational functions in the phases.
For example take a nonzero row of the difference of the projections onto the direct sum and the pair image, with the sign reversed in the second block.
Use the same rule by translation and multiply the two rows by a common nonzero Laurent denominator.
All rows now have uniformly bounded norm and arise from the complex group ring of the lamp subgroup, since multiplication by \(z_{rx}\) is \(\lambda_{r^{-1}}u\lambda_r\) for the origin lamp \(u\).

The map \(f\mapsto m\) given by \(m(x)=a_x(f(x))\) is injective on \(I\).
Indeed \(m(x),m(s^{-1}x)\) recover \(f(x)\) using the independent rows \(a_x,b_{s^{-1}x}\) on \(U_x\).
The closure of the image therefore has trace dimension \(i\) by polar decomposition.
Recovery here is pointwise and does not require bounded inverse coefficients.

Express the relation for \(x,tx\) in these same two coordinates at each end.
Solving two finite systems and clearing the resulting Laurent denominators at each output gives
\[
        (Qm)(x)=q_1(x)m(x)+q_2(x)m(s^{-1}x)
                     +q_3(x)m(tx)+q_4(x)m(s^{-1}tx)=0 .
\]
Each \(q_k(x)\) is a fixed Laurent polynomial in finitely many \(z_{rx}\) with the same rule at every \(x\).
At least one polynomial in each pair is nonzero.
The shifts \(e,s,t^{-1},t^{-1}s\) are distinct, so \(Q\ne0\) in \(\mathbb C\Omega\).
In particular
\[
                      0<i\le\dim_\Omega\ker Q<1.
\]
The [two-coset argument of C1395](../claims/Yin_C_A1395_v1.md#a-half-rank-bound-without-cycle-exclusions) even gives \(\dim_\Omega\ker Q<1/2\), since \(t\notin\langle s\rangle\) and each nonzero coefficient is nonvanishing almost surely.
This last sharpening is unnecessary for the implication.

The wreath product is torsion-free by projection to \(G\) and torsion-freeness of the lamp subgroup.
Hence \(Q\) would violate [complex strong Atiyah](../tasks/Yin_T_A0001_v1.md#contract).
By the conditional torsion-free assertion of [C1114](../claims/Yin_C_A1114_v1.md#decision-reviewed-scalar-tail), this would yield a positive injective integral matrix on a finitely generated torsion-free group with divergent negative logarithmic integral in the summed trace.
This implication needs no integrality of either original projection.
It gives no converse, no specific divergent matrix without a gap, and no comparison of the positive singular values in the equality case.

---
author: Yin
---

# Bounded propagation of a self-similar inverse in a cyclic direction

For A0006 v2 on S49, D318 proposes a restriction identity for one index two copy.
D323 excludes a class of noncentral shifts by transferring compressions between levels.
Here is a different obstruction requiring only a height multiplying by the index.
It should force a finite matrix over the height kernel to have divergent logarithm.
In particular no global rank assumption, centrality or pre-existing finite determinant on any subgroup should be needed.

Take \(G=K\rtimes\langle t\rangle\) with height onto \(\mathbb Z\), \(\alpha\) sending \(K\) onto \(K\) and multiplying height by \(d\ge2\).
Use the restriction of D318 of index \(d\) with representatives of heights \(0,\ldots,d-1\).
Let \(A\) be injective and use a word \(Q(A)\) of length \(q\ge2\) in \(A,A^*\), alternating and ending on the right in \(A\).
Suppose the restriction of \(A\) is equivalent by invertible Laurent matrices to \(D\oplus Q(A)\), allowing identity summands as in D318.
Set \(S=U_K[t^{\pm1}]\) with its actual skew multiplication.

## Two obstructions to a Laurent inverse

The cokernel of an injective \(X\) on columns over \(S\) has finite right \(U_K\)-dimension.
Compute this as the supremum of the dimensions of images of finite coordinate intervals modulo all finite images of \(X\).
The width of \(X\) bounds this dimension times a size factor by injection on a shortened interval.
The dimension is superadditive on injective products by passing through the intermediate image.
Restriction leaves it unchanged.
Thus applying the identity and its adjoint shows that \(A,A^*\) have zero cokernel dimension.
The finite interval images can still increase toward full dimension without attaining it.

For the other obstruction use, for each \(r\ge0\), the dimension of all tails beyond height \(r\) of finite columns \(u\) with \(Au\) supported in heights at most zero.
It is finite since the tail after zero has image under \(A\) supported in a fixed strip about zero.
It decreases to zero because this tail space itself is exhausted by the finite intervals.
A column in this test has \(Q(A)u\) supported below a fixed height.
Use the right inverse change of coordinates on \((0,u)\), obtaining a column for the restricted \(A\) with output below a fixed height.
The identity summands also have input below that height.
Because the original column is recovered by the finite right change, its tail beyond \(r+c\) is determined by the new tail beyond \(r\).
Undoing restriction multiplies the cut by \(d\) and costs only another fixed additive shift.
Consequently the tail dimension at \(r+c\) is bounded by the same dimension at \(dr-c'\), with no factor of \(d\).
Iteration kills the tails beyond a fixed radius.
Use the reversed height as well.
Hence all finite solutions of \(Au\) supported at zero use a fixed interval.
Their outputs form the image of a finite matrix on the kernel of another such matrix, so zero cokernel dimension now yields all right sides at height zero.
Thus \(A^{-1}\in M_k(S)\).

Compress \(A^*A\) to this interval.
It is positive injective and integral over \(K\).
Its inverse recovers the finite Laurent entries of \(A^{-1}\) via the normal equations.
If this one compression has finite logarithm, the logarithmic ring of C513 gives the same for \(A\).
This also avoids any scalar specialization.

## Varying the direction and counting each factor

Use rational-valued nonzero homomorphisms \(\chi_j\) with discrete image, \(\chi_{j+1}\alpha=\chi_j\).
Weight dimensions by the positive generator of \(\chi_j(G)\), and let widths be the actual heights.
For \(\chi=\eta\alpha\), restriction of the cokernel multiplies the weighted dimension for \(\eta\) by \(d\).
Indeed the ratio of the two generators times the index of the restricted kernel subgroup is the full index.
For \(q\ge d\), if the widths of the input along the sequence tend to zero, adding the two inequalities for \(A,A^*\) gives zero cokernel dimension at every stage.

Now the right tail dimension for a product \(YX\) at cut \(r\) is at least that of \(X\) at the same cut plus that of \(Y\) at \(r+w(X)\).
Map the tails of solutions \(u\) to tails of \(Xu\).
The kernel includes the tails for \(X\), and every finite-dimensional test on the target can be approached by finite preimages since the cokernel dimension vanishes.
Apply to all \(q\) factors and both adjoints.
This gains the factor \(q\) against the full index in the comparison.
With \(q\ge d\) and summable backwards widths on the matrix labels and the coset representatives, a fixed large cut absorbs all the shifts and the remaining tail is bounded by the vanishing width.
Use reversed heights too.

For several initial characters take the common intersection of all the resulting finite lists by C1931.
This gives a finite inverse over the common kernel with a finite compression there, even when the action on the height quotient is not diagonalizable over the rationals.
In particular a free abelian quotient with every eigenvalue expanding meets the summability test.
The width calculation uses no finite rank assumption on the group matrices.

---
author: Yin
---

# Finite integral minors on the left coset space for the common difference

In A0006 v2 on S49, the matrix in C2804 (3) has a stronger restriction than the determinant estimate (7).
Use the action on the discrete set \(G/H\), without passing to a quotient group and without comparing its spectrum to the regular spectrum.
Restrict the action of the integral \(V\) to the \(M\) occupied input positions.
It is injective there because its inverse \(A\) is a finite rational matrix.
The product of its \(M\) singular values is at least one by a nonzero integral minor, even though its rows need not belong to the same set of positions.
The private positions of the \(W_j\) give \(|J|\) singular values of order at most \(|a|\sqrt{|J|}\) if \(Z\) is normal in \(C\).
The remaining ones are at most \(\|V\|_{\ell^1}\).
Use C2805 and the count in D378 to bound the latter by a polynomial in the maximum word length \(L\) of each internal label and the number of positions \(M\), with degree bounded in terms of the coefficient bound \(B\) for \(Y\).
Hence \(P|J|/M\le C_B\log(2+M+L)\) for the application in C2801.

Even without the normality condition, in the factor case the finite polynomial \(VW_j/a\) must solve
\[
             (1-z)VW_j/a=e_{r_j} c_j(1-z).
\]
Its support has to be a single consecutive interval of length \(|t_j|\), since \(c_j z c_j^{-1}=z^{t_j}\) follows by summing on right \(Z\)-cosets.
The number of possible output labels in that interval from one monomial of \(V\) and one pair of \(W_j\) is bounded by the count in D378.
Thus \(|t_j|\le C\|V\|_{\ell^1}M(1+L)^2\) as well.
None of these bounds uses a height bound on the auxiliary input coefficients.
The argument applies also to other finite columns with the same private positions and small two-term output, including rows which overlap elsewhere.

## Using one derivative on each output orbit

There is a stronger estimate in the factor case, independent even of the logarithm of \(M\).
It works whenever \(V\) acts injectively on the \(M\) sites in the permutation representation.
Allow any residuals \(YW_j\) of small total coefficient norm.
Alongside all rows of \(Y\) on the sites take one row per output coordinate and orbit of \(Z\) on \(G/H\), summing the entries of \(V\) on that orbit.
These rows have full column rank.
Indeed \(Yx=0\) makes \(Vx\) constant on each orbit, and its orbit sums kill the finite orbits while finite support kills the others.
In the notation of C2805 the orbit row is the sum over incidents \((i,d)\) of the row selecting input site \(d\) times \(-\sum_j p_{ij}m_{ij}\).

Replace the exponents separately for each orbit by small integer exponents preserving the original collisions among all products contributing there.
Include a separate offset variable for every occupied exponent of every cyclic section of an input column in one instance.
Impose homogeneous equality of the total new exponents among terms colliding at each original output element.
In an instance there are at most \(N_O T\) offsets if the orbit has \(N_O\) incidences and each incident site has at most \(T\) terms per section.
Eliminate these offsets by spanning trees as in C2805.
There are boundedly many shared \(m\)-variables, so the possible orbit rows are spanned by integer rows with absolute values and all adjusted product exponents bounded by \((2+N_O T)^{C_B}\).
No denominator of the \(W_j\) is used.
The original orbit row belongs to this span.
Its replacements applied to the projected columns equal the sums of their residual coefficients weighted by the new product exponents up to sign, since all the local offsets cancel by \(\sum_j p_{ij}=0\).
Thus the replacement rows still see small residuals.

Select one nonzero minor of order \(M\), keeping at most one replacement row per orbit by multilinearity.
Scale each such row down by its bound.
The total logarithmic cost is \(O_B(M\log(2+T))\) since the sum of incidence counts is at most \(BM\).
The scaled matrix has bounded column norms and sends the projected \(W_j\) to columns bounded by twice their residual norms.
Complete their private positions by the remaining standard vectors to a matrix with determinant of absolute value one.
Hadamard now bounds the sum of the negative logarithms of the residual norms by \(O_B(M\log(2+T))\), restricting to the small residuals as needed.
This covers even overlapping sites outside the protected ones.

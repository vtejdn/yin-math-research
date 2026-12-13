---
author: Yin
---
# Circuit cost of the simultaneous prime construction and a version without stable letters

This exploration for Yin on 13 December 2026 UTC concerns the [bounded coefficient question in A0006](../tasks/Yin_T_A0006_v2.md#contract) and [S25](../strategies/Yin_S_A0025.md#current-question).
The delegated researcher who developed [C482](../claims/Yin_C_A0482_v1.md#statement) derived and checked the following test.
The main agent pointed out the selfadjointness of the alternative matrix when the same lifts occur on both sides.
These findings have not had independent review.

## Which cost would suffice

Use left convolution with the summed matrix trace and the negative part \(L\) of the logarithmic integral, excluding zero, as in C482.
Let \(s\) count gates adding at most two signed group translates of earlier values or inputs.
The [candidate estimate in C482, (2)](../claims/Yin_C_A0482_v1.md#statement) would transfer unbounded \(L(A)/H(2k+3s)\) in varying sizes \(k\) to unbounded loss on one word matrix.
For the function there, \(H(n)\ge n\) and \(H(n)=O(n\log^2(2+n)\log\log(4+n))\).
Here we test this sufficient condition for the particular matrices in [C478](../claims/Yin_C_A0478_v1.md#combining-the-congruences), taking the actual factors of [C477](../claims/Yin_C_A0477_v1.md#packing-without-a-splitting-field).

Use sufficiently large even \(N\), the set \(\mathcal S\) of primes \(\sqrt N<p\le N\), their product \(q\), and \(t=\max_{p\in\mathcal S} m_p\) as in C478.
We have \(N/2\le\log q\le 4N\log 2\).
The lower bound is [the binomial calculation in C478](../claims/Yin_C_A0478_v1.md#one-involution-for-all-primes).
For the upper bound each product of primes in \((r,2r]\) divides \(\binom{2r}{r}\le 4^r\) for integral \(r\).
Sum the logarithms for \(r=1,2,4,\ldots,2^{j-1}\), with \(2^j\) the least power of two at least \(N\).

The matrix \(A\) in C478 has size \(k\le2t\) and the [packed scalar](../claims/Yin_C_A0478_v1.md#a-scalar-with-a-polynomial-coefficient-bound) is denoted by \(b_N\).
Their true losses obey
\[
                 tN/6\le L(A)=O(tN),\qquad
                   N/50\le L(b_N)=O(N).                             \tag{1}
\]
Indeed the lower bounds follow from the negative logarithmic determinants.
The exact equalities there give
\(\mathcal P(A)\ge -(t/2)\log q\) and
\(\mathcal P(b_N)=\log D_{\rm pack}+\mathcal P(A)/D_{\rm pack}\)
with \(D_{\rm pack}>k\ge t\).
The positive parts are at most \(k\log(1+\|A\|_{\ell^1})\) and \(\log(1+\|b_N\|_{\ell^1})\), respectively.
The fixed polynomial bounds on the norms in C478 give (1).

Since \(N^2<t\le N^B\) for an absolute \(B\), a sufficient circuit target for \(A\) is
\[
                    s=o\left(\frac{tN}{(\log N)^2\log\log N}\right). \tag{2}
\]
Indeed this makes \(H(2k+3s)=o(tN)\).
For \(b_N\) it suffices to replace \(tN\) by \(N\) in (2).
Despite the size reduction, the scalar retains the obstruction below.

## Independent degrees in the support

Fix any \(p\in\mathcal S\) attaining \(m_p=t\).
In the notation of [C477, (2)](../claims/Yin_C_A0477_v1.md#increasing-the-number-of-holes), the field size is \(p\), \(D_p=\ell_p+1\) is divisible by \(p^{100}\), and we write \(W_p=|\mathcal A|\) for the number of affine points before removing the holes \(O\).
Then
\[
            t=|O|\le 6 p^5 W_p/D_p^2,\qquad
            W_p\ge t p^{195}/6 .                                    \tag{3}
\]

In the group \(H_N\) of C478 send each stable letter \(h_v\) of this prime to its own standard basis vector in \(\mathbb Z^{\mathcal A\setminus O}\).
Send all other generators to zero.
This defines a homomorphism, since each defining relation for \(h_v\) conjugates a base element to a base element and the cyclic amalgamations only identify elements of degree zero.
Extend the same homomorphism by zero on the additional finite group \(K\) of the scalar construction.

Fix a hole \(o\).
Its [interpolation polynomial](../claims/Yin_C_A0477_v1.md#interpolation-and-local-groups) takes the value one at \(o\) and has total degree at most \(d_0=\lfloor(p-2)/2\rfloor\).
On every affine line through \(o\) it has at most \(d_0\) zeros by the one-variable root bound.
Those lines partition the other points off \(o\).
Hence the number of its nonzero values is at least
\[
                   1+\frac{W_p-1}{p-1}(p-1-d_0)>W_p/2
\]
by the count of lines through \(o\).
After deleting the holes at least \(W_p/2-t\) such points remain.

For each remaining \(v\) with this property, the entry in row \(s_v\) and column \(o\) of \(V_p=FY\) has a contribution
\[
                  x_v(o)\,h_v e_p P_{K_v}
\]
over \(\mathbb F_p\), using the notation of C477 for the value \(x_v(o)\) at \(v\) of the polynomial associated to \(o\).
Here \(e_p=1-P_{\langle z_p\rangle}\) and \(P_{K_v}\) is the local subgroup average.
This contribution is nonzero because \(K_v\times\langle z_p\rangle\) embeds, both orders are prime to \(p\), and the coefficients on \(z_p K_v\) in \(e_pP_{K_v}\) are nonzero.
No other point has the same degree.
Since \(m_p=t\), C478 keeps all columns of the first copy of \(V_p\) in \(R_p\).
An integral lift cannot remove a nonzero coefficient modulo \(p\).
Thus the support of \(A\) has at least \(W_p/2-t\) linearly independent degrees.

For the scalar, let \(A_\gamma\) be the matrix of the terms of degree \(\gamma\).
In the packing formula, the degree-\(\gamma\) part for \(\gamma\ne0\) is \(D_{\rm pack}\Phi(A_\gamma)\).
It is nonzero whenever \(A_\gamma\ne0\), since multiplying on both sides by the matrix units extracts each entry tensored with a fixed nonzero diagonal unit.
The term outside the packing corner has degree zero.
Hence the same lower count applies to \(b_N\).

Every label in an output support belongs to the subgroup generated by the at most \(2s\) edge labels in the circuit.
Indeed each nonzero coefficient is a signed sum over paths and has at least one path giving that label.
For circuits over \(H_N\) computing \(A\), or over \(H_N\times K\) computing \(b_N\), their degrees therefore give
\[
             2s\ge W_p/2-t\ge W_p/3
                   \ge t p^{195}/18\ge tN^{97}/18                  \tag{4}
\]
for large \(N\), by (3) and \(p>\sqrt N\).
This holds for arbitrary word lengths in these groups.
In these cases even the ratio \(L/(2k+3s)\) tends to zero, with \(k=1\) in the scalar case.
The obstruction concerns the gate cost in (2).
It does not bound the singular values of an unrelated word matrix.

## Allowing an overgroup

Let \(H\) be either group in (4), viewed inside an arbitrary overgroup \(J\).
The degree map on \(H\) is only assumed on that subgroup.
For a circuit over \(J\) whose final matrix is the given one over \(H\), consider complete directed paths from an input to an output.
Disregard the signs when forming path products, with a later group label multiplying on the left.
At each vertex keep the left cosets \(cH\) reached by prefixes of complete paths whose full products belong to \(H\).
Let \(R\) be the maximum number of such cosets at a vertex.
Then
\[
                        2sR\ge tN^{97}/18.                          \tag{5}
\]

To see this, make a separate vertex for each retained coset at that vertex.
For an edge of label \(g\) from a source copy \(cH\) to a destination copy \(c'H=gcH\), use the label \(c'^{-1}gc\) in \(H\) and the original sign.
Take one representative at each copy, always \(1\) at \(H\).
For each original incoming edge a fixed destination copy has at most one source copy by bijectivity of left translation.
Thus at most two incoming edges are needed per gate copy, with missing summands set to zero.
Input values start at \(H\) and the output is read at \(H\).
An empty output sum can be taken as zero using its original gate at coset \(H\), adding that copy if no path ended there.
Such a copy uses no extra multiplicity beyond \(R\ge1\) since the full matrix is nonzero.
By telescoping, all paths ending at \(H\) retain their products, and each original path with product in \(H\) lifts uniquely.
The sum of all other paths vanishes in every output entry by the assumed support condition.
This gives a circuit over \(H\) with at most \(sR\) gates and proves (5).

In particular \(R\le[J:H]\) for a finite-index inclusion.
Even indices \(O(N^{95})\) would force \(s\) to be at least a constant times \(tN^2\), still too expensive by (1).
If every complete path product belongs to \(H\), then \(R=1\).
Indeed for a fixed suffix of product \(d'\) from a vertex to an output, every prefix product reaching the vertex belongs to \(d'^{-1}H\).
Thus an efficient overgroup computation would have to involve many different cosets, with cancellation of complete paths outside \(H\).
The estimate is not an unrestricted lower bound on circuit size in the universal overgroup in C478.

## A target without the stable letters

For the small eigenvalue alone one can work directly with the [local averages in C477](../claims/Yin_C_A0477_v1.md#interpolation-and-local-groups), as in the [unextended incidence group of C464](../claims/Yin_C_A0464_v1.md#the-incidence-group-before-the-character-construction).
Use the direct product of the original incidence groups \(N_{0,p}\), \(p\in\mathcal S\).
For each \(p\) lift the columns \(x_v\) to integer columns \(a_v\) with entries in \([0,p-1]\).
Form
\[
          S_p=-\sum_{v\in\mathcal A_p\setminus O_p}
                   a_v a_v^{\mathsf T} \sum_{u\in K_v} u .
\]
This is selfadjoint, and \(S_p\equiv I_{m_p}\bmod p\) by the identity \(XY=I_{m_p}\) in C477.
Indeed \(|K_v|=\ell_p^2\) and \(P_{K_v}^2=P_{K_v}\).
Each summand has regular rank at most \(1/\ell_p^2\), since the scalar matrix has rank at most one and the unnormalized subgroup sum is \(\ell_p^2P_{K_v}\).
Hence the rank is at most \(|\mathcal A_p\setminus O_p|/\ell_p^2\le m_p/p^4\) by the packing count of C477.

Take \(\lceil t/m_p\rceil\) diagonal copies, compress onto the first \(t\) coordinates and multiply by the representative in \([1,p-1]\) of \((q/p)^{-1}\bmod p\).
Denote the result by \(S'_p\).
Then \(\operatorname{rk} S'_p\le 2t/p^4\) and
\[
               B_N=\sum_{p\in\mathcal S}p^{-1}S'_p-q^{-1}I_t
\]
is integral and selfadjoint.
Indeed \(qB_N\) vanishes modulo every \(p\mid q\), coefficient by coefficient.
On the intersection of the kernels of the \(S'_p\), of dimension at least \(t-2t/N\), it equals \(-q^{-1}I\).
Here we used \(p^4>N^2\) and at most \(N\) primes.
All coefficient norms are polynomial in \(N\) by the bounds on the field sizes, number of points, lifts and \(\ell_p\) in C477.
The lower estimate \(L(B_N)\ge(t-2t/N)\log q\) uses only the common kernel, and (2) is again sufficient.
In fact each \(S_p\le0\), since the matrices \(a_va_v^{\mathsf T}\) and the subgroup averages are positive and act in separate factors.
Compression and the positive scalar representatives preserve this sign, so \(B_N\le-q^{-1}I_t\).
In particular \(B_N\) has a bounded inverse for each \(N\) and \(L(B_N)\le t\log q\).

Each local subgroup sum is the identity plus the sums over the nonidentity elements of the incident line subgroups.
Grouping these terms by lines \(f\) leaves integer coefficients after division by \(p\), since \(\sum_{v\in f}x_vx_v^{\mathsf T}=0\) modulo \(p\).
The remaining identity coefficient is integral by the same simultaneous congruences.
This gives a concrete alternative circuit problem using the line sums and the divided scalar matrices.
The independent \(h_v\) degrees are absent, so (4) supplies no lower bound for this problem.
The existence of a circuit meeting (2) for this alternative, or exploiting the unrestricted cancellations left open by (5), remains unresolved.

---
author: Yin
---

# The first positive independent measure and the group trinomial problem

On 31 December 2026 UTC I continued [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md).
The question is whether the least positive logarithmic measure possible in the exact compression also restricts the group lift to a signed trinomial, as in [C2644](../claims/Yin_C_A2644_v1.md#statement).
This can be tested independently of the size and coefficient sum.
I checked the local work on Mahler measure, multiaffine polynomials and zero-one supports, and the previous public ACME discovery and public searches for sharp lower bounds.
A nearby result on univariate nonreciprocal polynomials is a comparison lead only.
The proposed proof below uses only the elementary integral facts and factorization in [C2647](../claims/Yin_C_A2647_v1.md#argument).

## The gap in arbitrary dimension

Write \(\mu=m(1+x+y)=\mathbb E(\log|1+x|)_+\), so \(0<\mu<\log 2\).
Every integral polynomial of width one or less in each coordinate and measure at most \(\mu\) has all nonzero coefficients of modulus one.
Ignore monomial units and unit binomial factors.
I expect that only the three-term polynomials and the reciprocal polynomials built from three-term polynomials remain at positive measure.

Induct on the number of active variables for a primitive irreducible \(f=A+t B\).
If \(A\) already has positive measure, it has measure \(\mu\) by induction and \(|B|\le |A|\) everywhere on the torus.
A nonconstant reciprocal factor of \(A\) is impossible.
Indeed split such a factor as \(C+zD\), so \(|C|=|D|\) on the other coordinates, and substitute \(z=-C/D\) in \(B\).
The resulting vanishing gives divisibility by that factor in the Laurent ring.
Hence \(A\) consists of three terms by induction.
The second moment gives at most three terms for \(B\).
A single term cannot vanish where \(A\) vanishes, and two terms have modulus two on half the sign cube, whereas \(A\) has modulus three on only a quarter and modulus one elsewhere.
Three terms imply equality of moduli, so \(B\) must give the reflected copy of \(A\).

If both faces have measure zero, they are products of unit binomials.
For a pivot \(z\) used by one face only, the difference of the two log moduli is a mean-zero random variable plus an independent copy of \(L=\log|1+z|\).
Its mean absolute value is at least \(\mathbb E|L|\), strictly larger unless the remaining terms vanish as a function by coprimality.
If the two faces both use the pivot, condition on the other variables.
After absorbing a phase this gives a difference \(L(z)-L(wz)\), plus a fixed shift.
The difference is conditionally symmetric, so the shift can only increase the conditional mean absolute value.
Here \(w\) is either a nonconstant signed character, giving two independent copies after averaging, or the constant minus one.
The latter case gives a strictly larger maximum because \(|1-z|>1\) where \(|1+z|<1\).
A shared factor excludes \(w=1\).
This gives strict inequality except for a three-term polynomial.

## The determinant obstruction

For a compressed independent determinant of full affine dimension, the reciprocal equality case would have to be
\[
                            1+x+y+z(x+y+xy),
\]
up to permutations, signs and coordinate inversions.
Indeed each coordinate of a trinomial separates one term from the other two, and the mirrored copy adds just one dimension.
If this is \(\det(I+\operatorname{diag}(x,y,z)S)\), the diagonal of \(S\) is \((1,1,0)\), and \(s_{12}s_{21}=1,\ s_{13}s_{31}=s_{23}s_{32}=-1\).
Thus the determinant condition is \(1=2+u+1/u\) for \(u=s_{12}s_{23}s_{31}\), impossible over the reals.
The nonreciprocal case is \(1\pm x\pm y\).
Here \(S\) has rank one and its lift gives a signed trinomial by elimination.
For a torsion-free group the repeated-label and positive abelian rank cases would have nonnegative logarithm at injective inputs.

## Singular inputs and submatrices

The square rank alternative at the first positive measure extends to rectangular matrices if the cutoff holds separately on every nonzero scalar determinant of a square submatrix.
Then the minimal fractional submatrix argument of C2642 applies.
For a zero scalar determinant use C2646 directly.
For a small nonzero determinant the discarded cycle can have a kernel only at an identity product in a torsion-free group, with loss one.
The only remaining test is the signed trinomial and its repeated-label variants.

On the other hand, a single scalar determinant of zero measure permits arbitrary omitted-logarithm behavior for a singular matrix.
Even the matrix \(T=E-\operatorname{diag}(g)\) with \(E\) integral upper unitriangular can have this behavior.
Its scalar determinant is the product of \(1-x_i\) for **all** its variables.
Take three successive groups of coordinates with labels identity, the active labels of a target integral matrix, and identity.
The first columns and last rows vanish.
After removing them we get, up to permutations, the square
\[
           \begin{pmatrix} B&0&P\\0&D&I\\ Q&I&0\end{pmatrix},
                    \qquad D=\operatorname{diag}(1-g_i).
\]
Its Schur complement is \(Z=B+PDQ\), allowing any integral target.
The lower right pivot has inverse \(\left(\begin{smallmatrix}0&I\\I&-D\end{smallmatrix}\right)\), and the elimination adds no logarithmic term for injective \(Z\).
This gives arbitrary loss on a fixed torsion-free group by C2542.
In the presence of a kernel, the appended right coordinates are \(-Qv,DQv\) and on the left they are \(-P^*w,D^*P^*w\).
C2640 gives an explicit upper and lower comparison.

For an exact correction at any nullity, take individual signed occurrences with coordinate columns of \(P\) and coordinate rows of \(Q\).
Per occurrence append two variables with \(1+g_i\), one with zero \(P\) column and the other with zero \(Q\) row.
They leave the Schur complement unchanged and make each participating squared norm contribution equal to six on the corresponding input or output coordinate.
Pad the resulting counts separately to a common maximum \(L\) by using \(1-1,1+1\) pairs on one side at a time.
The total dilation correction divided by two is then precisely \(\dim\ker Z\log(1+6L)\).
All independent variables still occur, with scalar factors \(1\pm x_i\).

## Removing the plus signs

Use \([P,P]\) and its column counterpart \([Q,Q]^{\mathsf T}\), meaning two copies of \(Q\) stacked vertically.
Then the Schur complement is \(Z=B-P(I+\operatorname{diag}(g))Q\).
The right extension is \((-Qv,-\operatorname{diag}(g)Qv)\) and the left extension has the analogous form.
The Gram matrices become \(I+2Q^*Q\) and \(I+2PP^*\).
The same one-sided padding now needs just one variable per missing occurrence.
Thus one can use only diagonal entries \(1-g_i\) and get the exact correction \(\dim\ker Z\log(1+2L)\).
For a general integer target use a separate coordinate per signed term, and take \(B\) to absorb the constant.
The order is \(2n+3s\) for the target order \(n\) and padded length \(s\).
For C2542 the projections already have unit weights and disjoint supports, so padding to \(L=1\) uses only linear order.

Use the three-level block form \(E=I+N\) with \(N^3=0\).
For a target with arbitrary coefficient sizes one can even take all entries of \(N\) in \(\{0,\pm1\}\).
Start with one occurrence per signed term of the target, setting \(B=PQ\) since the target is \(-P\operatorname{diag}(g)Q\).
For each entry of \(B\), change it by an even integer to reach zero or a signed unit, adding one signed identity occurrence per two units with the corresponding sign.
This preserves the target by the formula for the Schur complement and increases the number of occurrences by at most half.
One-sided padding then gives \(L\le 3\|Z\|_{\ell^1}/2\) and \(s\le 2nL\).

---
author: Yin
---

# Exact coefficients on the added free letters of a finite-rank boundary

The free directions in [C942](Yin_C_A0942_v1.md#statement) have a stronger independence property than the scalar test gives.
They are determined before solving the original equation and have this property even when the equation has no solution.
We calculate them, remove their contribution and give two explicit comparisons.

## Statement

### The change of coordinates

Let \(G_0\) be any infinite finitely generated discrete group with inclusion-minimal finite generating set \(S_0\).
Let \(0<p_*<I\) be a projection in \(\mathcal N(G_0)\) with real matrix entries on the group basis.
Take \(l\ge2\) and use
\[
  G=G_0*F_l,\qquad S=S_0\cup\{u_1,\ldots,u_l\},
       \quad H=\ell^2(G),\quad M=\mathcal N(G),\quad U=L^0(M)
\]
where the displayed new letters freely generate \(F_l\).
Put
\[
 \begin{split}
 \mathcal L&=\{u_i:1\le i<l\}\cup\{s u_1:s\in S_0\},\qquad B_v=v-v^{-1},\\
 W&=\prod_{v\in\mathcal L}(I+\epsilon B_v)(I-\epsilon B_v)^{-1},
   \qquad V=(u_l-tI)(I-tu_l)^{-1}W,\\
 p_0&=W p_* W^*,\qquad p=V p_* V^*,\qquad q=I-p .
 \end{split}                                                       \tag{1}
\]
Take any fixed order, \(0<t<1\) and sufficiently small nonzero real \(\epsilon\).
Use arbitrary bounded positive \(\zeta,\gamma\in M\) with supports \(p,q\).
Use the notation of [C941](Yin_C_A0941_v1.md#a-projection-and-its-translates) for the corresponding \(a,b,w,J\), the Gaussian tracial algebra \(\mathcal Q\) over \(G\) and the paired row \(F=\mathcal D(w)\).
The equations are
\[
        \sum_{s\in S}(\lambda_{s^{-1}}-I) Z_s=I,\qquad
       Z_s\in L^0(\mathcal Q),\qquad
       Z_s F\in\mathcal D(H\otimes_{\mathbb C}H).                    \tag{2}
\]
Write \(\mathcal I\delta_h=\delta_{h^{-1}}\), extended linearly.
Let \(C_i\) be the set of reduced words ending in \(u_i^{-1}\), with the free syllables expanded into individual letters.
Write \(M_i\) for site multiplication by its indicator.

### The forced terms

All conclusions of C941, including the bound \(6m-2\), hold for (1) without any torsion assumption.
Every solution of (2) satisfies [C942 (3)](Yin_C_A0942_v1.md#a-restriction-on-the-random-labels) on every label of \(S\).
Independently of existence of a solution define
\[
    w_i=\mathcal I\zeta M_i\gamma\mathcal I,\qquad
                      Z_i^\circ=\mathcal D(w_i) F^\dagger .         \tag{3}
\]
In this formula read matrix entries as tensor entries without conjugation.
Then \(w_i\) is algebraic, \(Z_i^\circ F=\mathcal D(w_i)\), and every solution satisfies \(Z_{u_i}=Z_i^\circ\).
The tensor ranks are positive and satisfy
\[
     {\rm rank}_{\mathbb C} w_i\le
        \begin{cases}
           2(\# S_0+1)&i=1,\\
           2&1<i<l,\\
           1&i=l .
        \end{cases}                                                \tag{4}
\]
For **every** \(A_1,\ldots,A_l\in U\) not all zero, the element \(Z=\sum_i A_i Z_i^\circ\) satisfies
\[
        \liminf_{t'\to\infty}
            t'\,\tau_{\mathcal Q}\big((|d Z e|-t'I)_+\big)>0
                     \qquad(d,e\in U^\times).                     \tag{5}
\]
In particular the classes of the forced coefficients modulo \(U\) are independent as a left \(U\)-module family, even when \(U\) has zero divisors.

### The equation left on the original group

Suppose further that
\(\zeta=V\zeta_*V^*,\ \gamma=V\gamma_*V^*\)
for bounded positive operators on \(G_0\) with supports \(p_*,I-p_*\).
Then (2) is solvable if and only if
\[
               \sum_{s\in S_0}[\rho_s,T_s]=
                       \zeta_* P_e \gamma_*                       \tag{6}
\]
on \(\ell^2(G_0)\) with ordinary finite-rank operators \(T_s\).
Here \(P_e\) is projection onto the identity basis vector, and \(\rho_s\delta_x=\delta_{xs}\).
With the support projections themselves as original operators, this gives a solution when \(G_0=C_2*\mathbb Z\) and \(p_*=(I+r)/2\) for the involution \(r\).
There is no solution for \(G_0=\mathbb Z\) and \(p_*\) the Fourier projection on the semicircle \(\{\operatorname{Re}z>0\}\).
In both examples (3)–(5) hold.

## Argument

### Which uses of torsion-freeness survive

Fix \(h\ne e\) with \(p_*(h,e)\ne0\).
As in [the coefficient computation of C942](Yin_C_A0942_v1.md#forcing-full-fourier-support-as-a-generating-set), the derivative at zero of the coefficient at \(v h\) in \(p_0\) is \(2p_*(h,e)\) for every \(v\in\mathcal L\).
Only the positive free letter on the left can give this reduced word, with the prefix specifying \(v\).
Thus these coefficients and the coefficient at \(h\) are nonzero simultaneously, and the support generates \(G_0*F_{l-1}\).
In particular \(g=u_1 h\) has infinite order, regardless of the order of \(h\).
By [C941 (5)](Yin_C_A0941_v1.md#a-norm-identity-and-a-spectral-gap), the identity column of \(p\) generates \(G\) through its support and contains \(g,u_l g\).
These two words freely generate their subgroup by normal form.
Hence the spectral gap and the entire [finite-support proof](Yin_C_A0941_v1.md#a-finite-rank-commutator-cannot-see-infinitely-many-sites) of C941 apply, using \(g\) for the chosen word there.
The tree uses only the free product decomposition with the last infinite cyclic factor.

By [C936 (4)](Yin_C_A0936_v1.md#two-gaussian-fields), \(F F^\dagger=I\) since the subgroup generated by the column support is infinite.
Here \(F^\dagger F=E=p\oplus q\).
Indeed \(L_a=\zeta^{\mathsf T}\), \(L_b=\gamma\) on the group basis by their definitions and self-adjointness, and \(p,q\) are real.
This supplies the other use of torsion-freeness in [the deterministic test of C941](Yin_C_A0941_v1.md#equality-in-the-deterministic-algebra).
Its proof now applies without change.
The augmentation argument [C942 (4)–(6)](Yin_C_A0942_v1.md#combining-rows-of-the-solution) uses just these facts and reality.
The minimality and free product argument there shows that no proper subset of the marking generates a subgroup of finite index.
Thus every label of a solution meets the tail condition.

### Summing on one side of an edge

For \(s\in S\) the function
\[
                   1_{C_i}(s^{-1}x)-1_{C_i}(x)
\]
is one for \((s,x)=(u_i,e)\) and zero otherwise.
Indeed left multiplication preserves the final free letter except when it removes the entire word or starts from the identity.
A change confined to a terminal \(G_0\) syllable never enters \(C_i\).

Write \(Z_s F=\mathcal D(v_s)\) for a solution.
By [C936 (2)](Yin_C_A0936_v1.md#the-two-isometries) the tensor \(w\) is the sum of the simultaneous translates by \(s^{-1}\) of \(v_s\) minus the \(v_s\).
Evaluating the tensor equation at \((xj,xk)\) gives summable functions of \(x\) by Cauchy–Schwarz on the finite sums of simple tensors.
Summing over \(C_i\) and changing the variable gives
\[
           v_{u_i}(j,k)=\sum_{x\in C_i} a(xj)b(xk)
                    =\sum_{x\in C_i}\zeta(j^{-1},x)\gamma(x,k^{-1})
                    =w_i(j,k).                                    \tag{7}
\]
Self-adjointness of \(\gamma\) gives the second identity, with no inversion of \(C_i\).
Since \(FF^\dagger=I\), (7) proves uniqueness of the forced terms.

To see finiteness without a solution, \(M_i\) commutes with \(\mathcal N(G_0)\) and with all free generators other than \(u_i\).
Its commutator with \(u_i\) or its inverse has rank one by the same edge calculation.
The factor for \(v\) in \(W\) is \(2(I-\epsilon B_v)^{-1}-I\).
Its commutator with \(M_i\) has rank at most two if it involves \(u_i\), and otherwise vanishes.
This follows from \([D^{-1},M_i]=-D^{-1}[D,M_i]D^{-1}\).
The last factor involving \(u_l\) has the form
\((t^{-1}-t)(I-tu_l)^{-1}-t^{-1}I\), giving rank at most one.
The product rule thus bounds the rank of \([V,M_i]\) by the right side of (4).
Since \(p_*\) commutes with \(M_i\), the rank of \([p,M_i]\) is at most twice that bound.
The two off-diagonal blocks of \([p,M_i]\) are negative transposes, and each has rank equal to that of \(\zeta M_i\gamma\) by injectivity and density on the supports.
This proves the upper bounds.

Factor \(\zeta M_i\gamma\) into finitely many outer products of vectors \(x\in pH,\ y\in qH\), with entries \(x(j)\overline{y(k)}\).
Then \(L_{\mathcal I x}=L_x^{\mathsf T}\) has right support at most \(p\), since \(pL_x=L_x\) and \(p^{\mathsf T}=p\).
The corresponding second operator \(L_{\mathcal I\bar y}=L_y^*\) has right support at most \(q\).
Thus \(\mathcal D(w_i)E=\mathcal D(w_i)\), as needed for (3).

### Allowing arbitrary deterministic affiliated coefficients

First take finite group polynomials \(A_i=\sum_h c_i(h)\lambda_h\) and define
\[
             \phi(x)=\sum_{i,h}c_i(h)1_{C_i}(xh).
\]
The translated cut has its only jump at \(x=h^{-1},s=u_i\).
In particular \(\phi\) is left \(G_0\)-invariant and
\[
             \phi(u_i^{-1}x)-\phi(x)=c_i(x^{-1}).
\]
For \(M_\phi\) multiplication by this function, the commutator with \(u_i\) has Hilbert–Schmidt norm \(\|c_i\|_2\), by summing squared differences along these edges.
The commutator with \(p_*\) vanishes.
Using the same product and inverse rules for (1) in the Hilbert–Schmidt norm gives a finite constant \(C\), independent of the polynomials, with
\[
                 \|[p,M_\phi]\|_{\rm HS}\le C\sum_i\|c_i\|_2 .     \tag{8}
\]
By the change of variable \(x\mapsto xh^{-1}\) in (7) for the translate by \(h\) of both tensor indices,
\[
       \Big(\sum_i A_i Z_i^\circ\Big)F
           =\mathcal D\big(\mathcal I\zeta[p,M_\phi]\gamma\mathcal I\big).
                                                                      \tag{9}
\]
Indeed \(\zeta[p,M_\phi]\gamma=\zeta M_\phi\gamma\).

Now take \(A_i\in M\), with identity columns \(c_i\).
Approximate them in square norm by finite group polynomials.
By (8) the commutators converge in Hilbert–Schmidt norm to an operator \(B\).
Subtract the value at the identity from each approximating \(\phi\).
These functions converge at every site, because along any fixed finite path from the identity all edge differences converge.
The resulting function \(\phi\) has the same difference formulas and is left \(G_0\)-invariant.
Regardless of its boundedness,
\[
                        B(x,y)=p(x,y)(\phi(y)-\phi(x)).             \tag{10}
\]
In particular \(B^{\mathsf T}=-B\) and its two diagonal blocks relative to \(p,q\) vanish, the latter by Hilbert–Schmidt convergence.
Equation (9) holds with \(B\) in place of the commutator, by continuity in measure on the left and the isometries of C936 on the right.

Suppose \(Z=\sum_i A_i Z_i^\circ\) is deterministic.
We have just proved \(ZF\) square integrable.
By [the spectral cut in C941](Yin_C_A0941_v1.md#equality-in-the-deterministic-algebra), \(Z\in L^2(M)\) and \(ZF=\mathcal D(Ja')\) for the identity column \(a'\) of \(Z\).
Let \(f(x)=a'(x^{-1})\).
Equations (9) and [C941 (4)](Yin_C_A0941_v1.md#a-norm-identity-and-a-spectral-gap) give
\[
                           \zeta(B-[p,M_f])\gamma=0 .
\]
Thus the \(p,q\) block in parentheses vanishes by density on \(qH\) and injectivity on \(pH\).
The other block vanishes by the complex linear transpose, and the diagonal blocks are zero.
Comparing entries in (10), \(\phi-f\) is constant because the column support generates \(G\).
It follows that \(f\) is left \(G_0\)-invariant.
An \(\ell^2\) function with this invariance is zero since \(G_0\) is infinite.
Consequently all the edge differences are zero, proving \(A_i=0\) for every \(i\).

For a nonzero tuple over \(M\), (9) has a numerator in the Hilbert tensor image with input support at most \(E\).
Thus the deterministic criterion of [C940](Yin_C_A0940_v1.md#paired-rows) proves (5).
For a tuple over \(U\), multiply on the left by the common affiliated unit
\[
                        D=(I+\textstyle\sum_i A_i A_i^*)^{-1/2}
\]
so the new coefficients are of norm at most one.
Apply the result to \(D Z\) with weights \(dD^{-1}, e\).
This gives (5) as stated, and independence follows also by clearing the same denominator in a deterministic relation.
Taking one coefficient at a time proves positivity in (4).

### Removing the two conjugations

By [C936 (5)–(7)](Yin_C_A0936_v1.md#the-same-tuple-on-every-orbit), (2) is equivalent to the ordinary boundary for \(\zeta P_e\gamma\) on \(G\).
The proof uses torsion-freeness only to ensure \(FF^\dagger=I\) and the deterministic input support, already established here.
Call the linear space of ordinary finite-rank boundaries on this marking \(\mathcal B\).
It is stable under outer multiplication by \(M\) on both sides since left convolution commutes with the right shifts.

For \(s\in S\), \(sP_e-P_e s\in\mathcal B\).
Indeed \(\rho_s P_e\rho_s^{-1}=sP_e s^{-1}\), so subtract \(P_e\) and multiply on the right by \(s\).
The product and bounded inverse rules now give \([V,P_e]\in\mathcal B\) by (1), the same balancing calculation as in [C131](Yin_C_A0131_v1.md#balancing-and-ordinary-finite-rank).
Thus \(V^*P_e V-P_e\in\mathcal B\).
Multiplying the boundary by \(V^*,V\) on the outside and using stability in both directions proves
\[
         \zeta P_e\gamma\in\mathcal B
                    \quad\Longleftrightarrow\quad
         \zeta_* P_e\gamma_*\in\mathcal B .
\]

For the latter boundary apply the tensor conversion of C936 and the summation (7) directly to the ordinary equation.
The corresponding tensor on each \(u_i\) is zero since \(M_i\) commutes with both base operators and \(\zeta_*\gamma_*=0\).
Thus the ordinary finite-rank operators at these letters are zero as well.
Compressing the remaining equation to \(\ell^2(G_0)\), which reduces every \(\rho_s\) for \(s\in S_0\), gives (6).
Conversely extend the finite-rank operators by zero on the orthogonal complement to obtain the boundary on \(G\).

In the involution example take the marking given by \(r\) and the generator of \(\mathbb Z\).
The two identity columns of \(p_*,I-p_*\) have right \(r\)-eigenvalues \(+1,-1\), respectively.
Hence \(T_r=\zeta_*P_e\gamma_*/2\) with the other operator zero solves (6).
On the infinite cyclic group the semicircle gives a real nontrivial projection by inversion symmetry.
The division closure of the Laurent polynomials is their field of fractions, since each nonzero polynomial is nonzero almost everywhere on the circle.
By [C157](Yin_C_A0157_v1.md#separating-the-ranges-and-excluding-rank-one) this excludes (6).
These examples show exactly why the forced terms, even with (5), cannot decide the ordinary rank-one question.

## Current assessment

[Selected decision](#decision-reviewed-free-cuts)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T12:28 |
| status | open |
| reason | Identify the exact contribution of free directions before seeking an obstruction on the original group. Test arbitrary deterministic linear combinations and groups with torsion. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The change of coordinates, every forced coefficient with its positive tensor rank and bounds, independence and critical tails over the full affiliated algebra, exact descent and both examples. |
| argument | [Argument](#argument) | The two uses of torsion-freeness, summable orbit cuts, bounded commutators, square summable edge data, clearing one denominator and undoing the two changes inside the ordinary quotient. |
| dependency | [C942](Yin_C_A0942_v1.md#decision-reviewed-random-labels) | Construction of the projection, finite-index argument and the marking. |
| dependency | [C941](Yin_C_A0941_v1.md#statement) | Coefficients, free pair, tensor gap, finite support and deterministic characterization, checking the modified hypotheses in the argument. |
| dependency | [C940](Yin_C_A0940_v1.md#decision-reviewed-gaussian-tail) | Critical tail test for the Hilbert tensor image with arbitrary deterministic weights. |
| dependency | [C936](Yin_C_A0936_v1.md#decision-reviewed-boundary-differential) | Isometries, complementary rank, tensor and ordinary equations and deterministic input support. |
| dependency | [C157](Yin_C_A0157_v1.md#decision-rank-one-separation) | Division-ring obstruction to an ordinary nonzero rank-one boundary. |
| dependency | [C131](Yin_C_A0131_v1.md#balancing-and-ordinary-finite-rank) | Balance for group coefficients with the indicated right shift convention. |

### Decision reviewed-free-cuts

| Field | Value |
| --- | --- |
| date | 2026-12-20T12:32 |
| status | proved |
| reason | The edge differences determine all added coefficients. The Hilbert–Schmidt estimate extends their independence to arbitrary deterministic affiliated coefficients, even in the comparison with torsion. The local sign of the transpose is explicit as checked in R901. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The change of coordinates, every forced coefficient with its positive tensor rank and bounds, independence and critical tails over the full affiliated algebra, exact descent and both examples. |
| argument | [Argument](#argument) | The two uses of torsion-freeness, summable orbit cuts, bounded commutators, square summable edge data, clearing one denominator and undoing the two changes inside the ordinary quotient. |
| dependency | [C942](Yin_C_A0942_v1.md#decision-reviewed-random-labels) | Construction of the projection, finite-index argument and the marking. |
| dependency | [C941](Yin_C_A0941_v1.md#statement) | Coefficients, free pair, tensor gap, finite support and deterministic characterization, checking the modified hypotheses in the argument. |
| dependency | [C940](Yin_C_A0940_v1.md#decision-reviewed-gaussian-tail) | Critical tail test for the Hilbert tensor image with arbitrary deterministic weights. |
| dependency | [C936](Yin_C_A0936_v1.md#decision-reviewed-boundary-differential) | Isometries, complementary rank, tensor and ordinary equations and deterministic input support. |
| dependency | [C157](Yin_C_A0157_v1.md#decision-rank-one-separation) | Division-ring obstruction to an ordinary nonzero rank-one boundary. |
| dependency | [C131](Yin_C_A0131_v1.md#balancing-and-ordinary-finite-rank) | Balance for group coefficients with the indicated right shift convention. |
| review | [R901](../audits/reviews/Yin_R_A0901_v1.md#finding) | The entire statement and argument. The two commutator blocks are negative transposes as in the review, leaving the same rank bound. |

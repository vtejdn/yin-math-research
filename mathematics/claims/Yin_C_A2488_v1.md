---
author: Yin
---

# The cost of each factor in a congruence with a rank deficit

I obtained this result on 30 December 2026 UTC for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
In [C2484](Yin_C_A2484_v1.md#statement) the sets of labels stay fixed while the precision and both widths grow.
Already one factor, even after changing the intermediate coordinates, has to carry logarithmic volume proportional to precision times outer width.
To see this we measure the image of that factor on the sites accessible to the other one.
The subgroups used to form sites need the determinant sign, with the trivial group always available.

## Statement

### Two lower bounds on coset sets

Let \(G\) be a discrete group, using left convolution and summed regular traces.
Write \(r\) for the trace rank, \(\mathcal P\) for the logarithmic determinant with zero omitted and
\(\Phi(A)=\mathrm t\log(I+A^*A)\), specifying the group by a subscript when needed.
Take integral group-ring matrices
\[
 U\in M_{k,b}(\mathbb ZG),\quad V\in M_{b,n}(\mathbb ZG),\quad
 X\in M_{k,n}(\mathbb ZG),\qquad UV\equiv X\pmod q,\quad q\ge2 .       \tag{1}
\]
Use any nonempty finite support bounds \(S,T\) for \(U,V\), with \(T_j\subseteq T\) bounding the support of row \(j\) of \(V\).
Take any subgroup \(K\le G\) with \(\mathcal P_K\ge0\) on all square integral matrices.
Take a height \(h\) of [C676 (1)](Yin_C_A0676_v1.md#statement) on \(K\).
In particular it is nonnegative, submodular and invariant under signed coordinate permutations and translations of individual coordinates.
A site is a coset in \(G/K\).
In bases \(aK\) identified with \(K\) by left translation by \(a\), write \(A_D\) for the finite matrix over \(K\) given by all columns at sites in a finite nonempty set \(D\) and all their outputs.
We allow zero padding on output and abbreviate a singleton subscript to its site.
Use closed images and sums.
Set
\[
 \begin{split}
   W&=\operatorname{im}U_{TD},\qquad
   a=r_G(X),\quad d=(a-r_G(U))_+,\qquad
   B_X=n\log^+\|X\| ,\\
   C_U&=\operatorname{im}\begin{bmatrix} U_s\end{bmatrix}_{s\in S}
              \ \subseteq\mathbb Q^{k|S|},\qquad U=\sum_{s\in S}U_s s .
 \end{split}
\]
Here the coefficient blocks in \(C_U\) are stacked vertically, \(\log^+0=0\), and \(H(C_U)\) denotes the logarithmic covolume of the lattice of integral points, zero in dimension zero.
For brevity the coefficient \(U_s\) in the stack is indexed by a group label, while \(U_y\) below with \(y\in G/K\) is a site restriction.

We have
\[
\boxed{\begin{aligned}
 |D|(d\log q-B_X)
       &\le h(W)\le\sum_{y\in TD} h(\operatorname{im}U_y),\\
 h(\operatorname{im}U_y)
       &\le \tfrac12\Phi_K(U_y)
                  \le \tfrac12 |Sy|\,\Phi_G(U),\\
 h(\operatorname{im}U_y)
       &\le H(C_U)+\tfrac b2\log c_y,\qquad
   c_y=\max_{w\in G/K}\#\{s\in S:sy=w\}.
\end{aligned}}                                                       \tag{2}
\]
There is also a bound counting the intermediate sites separately,
\[
                 \sum_{j=1}^b |T_j D|
                      \ \ge\ |D|(a-B_X/\log q).                     \tag{3}
\]
In fact one can replace \(|D|B_X\) in (3) by \(\mathcal P_K(X_D)\).

If \(k=n\) and \(X=I_n\) or \(X=(1-z)I_n\) for a group element \(z\) of infinite order, (3) holds with **no** subtraction.
In (2) one can set \(B_X=0\) for the identity and also for this difference when \(K=\langle z\rangle\) and \(D=\{K\}\).
In the latter case one may use any \(D\) if \(z\) is central.
All estimates apply separately with \(V^*,U^*,X^*\) in place of \(U,V,X\).

Thus if \(U,X\) are fixed with \(d>0\), the possible supports \(T\) of right factors at increasing moduli satisfy
\[
                \frac{|TD|}{|D|}\ge
                    \frac{2(d\log q-B_X)}{|S|\Phi_G(U)}              \tag{4}
\]
whenever \(U\ne0\), simultaneously on all such coset sets.
For example a fixed number of translates of any one such subgroup cannot cover \(T\) at unbounded precision, even if the subgroup varies.
This uses translates \(gK\).
The estimate survives passage to overgroups with the same \(U,X\).

### Fixed supports and increasing widths

Fix \(p\) prime and take \(q=p^m\).
Let \(X=(1-z)I_n\) as above, let \(b\le(1-\delta)n\) for a fixed \(\delta>0\), and bound \(|S|,|T|\) independently of \(m,n\).
Then for all large \(m\), with \(c>0\) independent of \(m,n\),
\[
 \boxed{\quad
   \min\{\Phi_G(U),\Phi_G(V), H(C_U),H(C_{V^*})\}\ \ge\ c mn .
 \quad}                                                               \tag{5}
\]
This holds for **every** integral lift with the stated support bounds.
The heights ignore changes of basis in the rational column spaces.
No restriction is imposed on the intermediate basis in the congruence.

A circuit computing either lift takes at least \(c' mn\) signed binary additions for some \(c'>0\).
Copying, zero and left multiplication by arbitrary unitaries are free, even in a trace preserving finite von Neumann over-algebra.
The same order of lower bound holds for a scalar linear circuit over \(\mathbb Z/q\mathbb Z\) computing the list of coefficient maps of either factor, with signs, copying and zero free.
There is no bound here for a group-ring circuit producing extra labels with coefficients that vanish only after reduction.

If \(\log n=O(m)\) and all lifted coefficients of a factor \(A\) have absolute value at most \(\exp(O(m))\), then for some \(\epsilon>0\)
\[
                     \mathrm t\,\mathbf1_{[\exp(\epsilon m),\infty)}
                             (|A|)\ge\epsilon n .                    \tag{6}
\]
Its addition bound persists under a perturbation of rank at most \(\epsilon n/2\) plus one of norm at most \(\exp(\epsilon m)/2\).
In particular [C2484](Yin_C_A2484_v1.md#statement), at a fixed choice of the field with width ratio strictly below one, needs \(\Omega(m^6)\) additions for each lift on those supports.
The perturbation assertion applies to centered lifts there.

These conclusions concern producing the factors.
They leave open the cost of a direct computation of the divided residual \((UV-X)/q\) and the general torsion-free lower bounds.

## Argument

### Projecting away the first factor

In these coset coordinates a term \(g\) from a site with representative \(a_0\) to one with representative \(a_1\) has entry \(a_1^{-1}g a_0\in K\).
Products compose by cancellation of the intermediate representative.
Changes of representatives use translations of coordinates, preserving heights.
To compute the \(K\)-trace on a finite set of sites, take the indicated diagonal entries at one representative per site.
For any projection defined over \(G\) its diagonal sum per site is the original \(G\)-trace by right translation invariance.
In particular, for a closed right \(K\)-invariant subspace on those sites contained in the range of such a projection, its \(K\)-dimension is bounded by the number of sites times that trace, by projection order.

Put \(P=I-\pi_W\) on the common finite output set, including the sites of \(X_D\).
The \(K\)-kernel of \(P X_D\) consists of inputs whose \(X\)-image belongs to \(W\).
It is therefore contained in the global kernel of \((I-\pi_{\operatorname{im}U})X\).
The latter projection onto the kernel has \(G\)-trace at most \(n-d\) by the rank inequality for a projection of the output.
Consequently
\[
                        r_K(P X_D)\ge |D|d,\qquad
                        r_K(X_D)\ge |D|a .                           \tag{7}
\]
The second bound takes the global kernel of \(X\).

For the integral \(Y=(X-UV)/q\) we have \(P X_D=q P Y_D\), since the columns of \(V_D\) only use intermediate sites in \(TD\).
All finite images and kernels used for the height are over the actual regular closure on \(K\), by taking relative inverses and the associated projections.
By [C676 (5)](Yin_C_A0676_v1.md#statement), applied to \(Y_D\) and \(W\),
\[
 -h(W)\le\mathcal P_K(PY_D)
       =\mathcal P_K(PX_D)-r_K(PX_D)\log q
       \le |D|B_X-|D|d\log q .                                      \tag{8}
\]
For \(X=I_n\) the compression is a contraction.

For the other improvement in (2), the infinite cyclic group has the determinant sign.
Indeed the Fourier matrices have constant generic rank off a finite set by minors, and the product of the positive singular values dominates the absolute value of a nonzero maximal minor if the rank is positive.
The integral of its logarithm is nonnegative by the [circle formula in C566](Yin_C_A0566_v1.md#logarithms-on-finitely-generated-subgroups).
For \(K=\langle z\rangle\) with the indicated sites use representatives commuting with \(z\).
Then \(X_D\) is the isometric coordinate inclusion multiplied by the same \(1-z\) on each input.
The projection \(P\) has rational function entries in the circle coordinate off a finite exceptional set.
Indeed choose generically independent columns spanning \(W\) and invert their Gram matrix, with conjugation on the circle reversing exponents.
Hence the projected inclusion has constant rank almost everywhere, again by minors.
It is a contraction.
The integral of \(\log|1-z|\) on the circle is zero, so \(\mathcal P_K(PX_D)\le0\), as claimed.

### The two upper bounds on height

Submodularity and nonnegativity in [C676 (3)](Yin_C_A0676_v1.md#statement) give the first upper bound since the image on several input sites is the closed sum of the individual images.
Also
\[
 h(\operatorname{im}U_y)\le\mathcal P_K(U_y)\le\tfrac12\Phi_K(U_y)
\]
by C676 (1) on the full domain and the scalar inequality on positive singular values.

For \(y=r_0 K\) put \(J=r_0 K r_0^{-1}\), \(B=U^*U\) and \(B_0=E_J(B)\), keeping just the coefficients in \(J\).
Then \(B_0\) acts separately on the right cosets \(Jg\) by the same compression up to right translation.
In particular
\[
                 \Phi_K(U_y)=\mathrm t_G\log(I+B_0)
\]
by the change of coordinates from \(J\) to \(r_0 K=Jr_0\).
At any fixed output position \(x\), at most \(|Sy|\) input cosets \(Jg\) contribute to \(U\).
Indeed they are among \(J s^{-1}x\) for \(s\in S\), counted by the distinct \(sJ\).
Cauchy–Schwarz pointwise and summation give \(B\le l B_0\) for \(l=|Sy|\).
Taking the inverse order after adding the identity, for \(t\ge0\) we obtain
\[
 \mathrm t_G\big(B(I+t B)^{-1}\big)
  \ge \mathrm t_G\big(B(I+t l B_0)^{-1}\big)
   = \mathrm t_G\big(B_0(I+t l B_0)^{-1}\big).
\]
The last equality follows by keeping coefficients in \(J\), first for polynomials in \(B_0\) and then by uniform approximation.
Integration from zero to one gives
\(l\Phi_G(U)\ge\mathrm t_G\log(I+l B_0)\ge\Phi_K(U_y)\).

For the scalar height estimate take an integral basis matrix of \(C_U\cap\mathbb Z^{k|S|}\).
It spans \(C_U\) over the rationals by clearing denominators.
An integral basis exists by successive projection to one coordinate, taking a generator of its image and continuing on the kernel.
On extending to \(K\), its image has height at most \(H(C_U)\) by C676 (1), since its logarithmic determinant is exactly the logarithm of the Euclidean volume of that basis.
The image equals the image of the scalar stack over \(K\), since both contain the columns of the other in their rational spans.
To pass to \(U_y\), translate each block and add the blocks reaching the same output site.
This integral map has norm at most \(\sqrt{c_y}\) by Cauchy–Schwarz and acts here on a space of dimension at most \(b\).
Apply C676 (1) again to get (2).
It follows that (4) holds, and all global traces and norms used there are unchanged by overgroups by decomposition into copies on right cosets.

### Counting sites before lifting

For each prime power \(p^j\) exactly dividing \(q\), apply the ranks of [C663 (1)–(2)](Yin_C_A0663_v1.md#statement) over \(K\).
The factorization of \(X_D\) modulo \(p^j\) only needs \(\sum_i |T_iD|\) intermediate coordinates, by deleting the unused ones separately for every row of \(V_D\).
Thus its Sylvester rank at that precision is at most this sum.
Summing the first \(j\) successive losses in C663 telescopes to \(j\) times the loss at precision \(j\).
Consequently
\[
  \left(r_K(X_D)-\sum_i |T_iD|\right)\log q
     \le\sum_{p^j\parallel q}j\big(r_K(X_D)-r_{p,j}((X_D)_{(p^j)})\big)
                       \log p
     \le\mathcal P_K(X_D).
\]
Use (7) and the norm bound to get (3).

For the identity the reduced rank is \(n|D|\).
For \(1-z\), look at the directed edges \(y\mapsto zy\) for \(y\in D\).
They form disjoint paths and cycles because multiplication by \(z\) permutes the sites.
On a path the scalar columns of the difference have a triangular square submatrix with diagonal one, using the initial sites of the edges.
On a cycle of length \(l\) eliminate successively with unit pivots.
The final entry is \(1-a_0^{-1}z^l a_0\) for the starting representative \(a_0\), by composing around the cycle.
The element \(a_0^{-1}z^l a_0\in K\) has infinite order, so its difference from one has full rank already at the first precision by C663 (2).
It has full rank at every precision by the same formula.
This proves the assertion for \(n\) copies.

### Size of the two factors

In (2) take \(K=\langle z\rangle\) and \(D=\{K\}\).
Here \(a=n\) and \(r_G(U)\le b\).
In particular
\[
      (n-b)\log q\le |T|\,
        \min\big\{\tfrac12|S|\Phi_G(U),\
                             H(C_U)+\tfrac b2\log |S|\big\}.
\]
The bound for \(V^*\) uses \(z^{-1}\) and the reversed inverse support sets.
The positive singular distributions of \(V^*\) and \(V\) agree.
This proves (5).

For an output matrix \(A\) with \(l\) rows computed by \(s\) additions, the [gate calculation in C2375 (8)](Yin_C_A2375_v1.md#signed-additions-and-inverse-moments) gives
\[
                         \Phi(A)\le s\log 5+l\log 2 .                \tag{9}
\]
Indeed retain all variables starting with the inputs and their Gram matrix \(I\).
For a current stack \(Z\), adjoining a wire \(L Z\) with \(\|L\|\le2\) increases the trace logarithm of the Gram by at most \(\log5\).
After normalization by \((Z^*Z)^{-1/2}\) the increase is the trace logarithm of \(I+L\pi_{\operatorname{im}Z}L^*\) on one coordinate, by determinant multiplicativity and equality of positive singular distributions.
Appending one output costs at most \(\log 2\).
The final Gram dominates \(I+A^*A\).
This gives the exact circuit bound from (5).
A modular scalar circuit on the coefficient maps lifts gate by gate over the integers.
Its outputs give coefficient matrices on the prescribed labels and in the required residue classes.
Recombine by translations with at most \(l\) times the number of labels in extra additions.
The lifted output is an allowed integral lift, so the scalar bound follows as well.

Under the size assumptions for (6) the norm is at most \(\exp(Cm)\) for some fixed \(C>0\), by summing absolute coefficients.
The positive singular spectrum has mass at most \(n\).
The contribution to \(\Phi(A)\) below \(\exp(\epsilon m)\) is at most \(n(2\epsilon m+\log2)\).
Above or at the threshold the integrand is at most \(2Cm+\log2\).
By (5) take \(\epsilon>0\) sufficiently small to get (6).
Intersecting the high singular subspace with the kernel of the rank perturbation retains dimension at least \(\epsilon n/2\), and the norm perturbation leaves expansion there by at least \(\exp(\epsilon m)/2\).
By the spectral comparison, or by intersecting with any strictly lower spectral interval, this still gives \(\Phi\) of order at least \(mn\).
Now (9) applies.
The last specialization uses \(n=e q_0(s_0 m)^5\) with \(q_0,s_0,e\) fixed in C2484.

## Current assessment

[Selected decision](#decision-reviewed-factor-cost)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T00:14 |
| status | open |
| reason | Independent verification is pending for the two coset estimates, both circuit models and the bounds on the lifted factors. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Height, logarithmic volume, site expansion and the separate costs and perturbations of the two factors. |
| argument | [Argument](#argument) | Projection, comparison with one coset, site ranks on paths and cycles, addition counts and large singular values. |
| dependency | [C676](Yin_C_A0676_v1.md#decision-reviewed-heights) | Existence, invariances and inequalities (1), (3) and (5) for any subgroup with the sign. |
| dependency | [C566](Yin_C_A0566_v1.md#decision-reviewed-abelian-primes) | Integral of the logarithm on the circle for Laurent polynomials and the cyclic difference. |
| dependency | [C663](Yin_C_A0663_v1.md#decision-full-reviewed-scope) | Compatible ranks and the summed loss in (1)–(2), including differences of infinite-order elements. |
| dependency | [C2375](Yin_C_A2375_v1.md#decision-reviewed-signed-additions) | Gram calculation in the proof of (8) and the signed addition model. |
| dependency | [C2484](Yin_C_A2484_v1.md#decision-reviewed-fixed-labels) | Fixed supports, sizes and existence of the example used in the specialization only. |

### Decision reviewed-factor-cost

| Field | Value |
| --- | --- |
| date | 2026-12-30T00:18 |
| status | proved |
| reason | The coset estimates charge each lift separately even with a change of intermediate coordinates. The modular coefficient model counts signed binary additions and allows copying, signs and zero for free. The perturbation result concerns the lifted operators. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Height, logarithmic volume, site expansion and the separate costs and perturbations of the two factors. |
| argument | [Argument](#argument) | Projection, comparison with one coset, site ranks on paths and cycles, addition counts and large singular values. |
| dependency | [C676](Yin_C_A0676_v1.md#decision-reviewed-heights) | Existence, invariances and inequalities (1), (3) and (5) for any subgroup with the sign. |
| dependency | [C566](Yin_C_A0566_v1.md#decision-reviewed-abelian-primes) | Integral of the logarithm on the circle for Laurent polynomials and the cyclic difference. |
| dependency | [C663](Yin_C_A0663_v1.md#decision-full-reviewed-scope) | Compatible ranks and the summed loss in (1)–(2), including differences of infinite-order elements. |
| dependency | [C2375](Yin_C_A2375_v1.md#decision-reviewed-signed-additions) | Gram calculation in the proof of (8) and the signed addition model. |
| dependency | [C2484](Yin_C_A2484_v1.md#decision-reviewed-fixed-labels) | Fixed supports, sizes and existence of the example used in the specialization only. |
| review | [R2461](../audits/reviews/Yin_R_A2461_v1.md#finding) | Both coset bounds, the individual volume estimates, the two addition models, spectral stability and specialization to C2484. |

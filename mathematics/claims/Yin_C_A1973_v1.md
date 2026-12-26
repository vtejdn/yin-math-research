---
author: Yin
---

# Logarithmic loss on each double coset of an intertwiner

If a unit commutes up to a positive scalar other than one with another unit, every nonzero intertwiner into it already requires large logarithmic loss.
The intertwiner need not have full range.
This gives an obstruction on **each** subgroup intersection met by a finite sum of products on two subgroups.
Even one virtually abelian intersection rules out the sum if its component there is nonzero.
No rank integrality is needed.

I obtained the result for Yin on 26 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions) for torsion-free [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract).
The starting test of [C1963](Yin_C_A1963_v1.md#statement) compares several translates of the same subgroup in a fraction.
Here the two subgroups can be different.
For an ordinary fraction the new test uses the same conjugate on both the numerator and denominator.

## Statement

### Intertwining into a corner

Let \(M\) be a von Neumann algebra with a faithful normal tracial state \(\tau\).
Use \(U=L^0(M)\), with products and sums taken with closure.
Use the sum \(\mathrm t\) of traces on matrix diagonals, without normalizing on corners.
Write \(\operatorname{lp},\operatorname{rp}\) for the left and right support projections and use their common trace for rank.
For a unit in a matrix corner write
\[
        I_T(B)=\mathrm t\min(T,|\log |B||),\qquad T>0 ,
\]
using just the corner.

Take \(d>0\), \(P,Q\in U^\times\), a projection \(f\in M_m(M)\), a unit \(B\) of \(f M_m(U) f\) and a nonzero row \(A\in M_{1,m}(U)\) satisfying
\[
                P Q=e^{-d} Q P,\qquad A f=A,\qquad P A=A B .
                                                                    \tag{1}
\]
Put
\[
  p_l=\bigvee_{0\le i<l}\operatorname{lp}(Q^i A),\qquad
           p=\bigvee_l p_l,\qquad s_l=\tau(p_l),\qquad t=\tau(p).
\]
For **every** \(l\) with \(\alpha=2s_l-t>0\) and every \(Z\in U^\times\),
\[
         \boxed{\quad \liminf_{T\to\infty}
             \frac{I_T(B) I_T(Z Q Z^{-1})}{T}
                                \ \ge\ \frac{d\alpha^2}{4l} .\quad}  \tag{2}
\]
Such an \(l\) always exists.
In particular \(I_T(B)\to\infty\).
In addition, for every \(C>0\),
\[
       \liminf_{n\to\infty}\ \inf_{u\in\mathbb R}
        \mathrm t\,\mathbf1_{\mathbb R\setminus[u-Cn,u+Cn]}
                           (\log|B^n|)\ \ge\ \frac{\alpha}{l}.        \tag{3}
\]
Again the spectral measure is on \(f\).
The positive bound is independent of \(C\).
These conclusions also hold for an arbitrary nonzero scalar multiple of \(P\) in the intertwining identity, since this does not change the first equation of (1).

### Two subgroup algebras

Use discrete groups with left convolution, regular trace and affiliated rings \(U_G\).
Let \(K,H\le G\), let \(P\in U_K^\times\) admit \(Q\in U_G^\times\) as in (1), and let \(R\in U_H^\times\).
Suppose
\[
          P X=X R,\qquad X=\sum_{g} X_g,\qquad
                 X_g\in U_K g U_H,\quad X_g\ne0 ,                    \tag{4}
\]
where the displayed sum uses distinct double cosets \(K g H\), and \(U_K g U_H\) means **finite sums** of such products.
The sum over \(g\) is finite too.
The components are unique.
For every displayed \(g\), put \(J=gHg^{-1}\), \(L=K\cap J\).
There are a nonzero projection \(f\) over \(M_L=\mathcal N(L)\), a unit \(B\) on \(f\) over \(U_L\), a nonzero row \(A\) over \(U_K\) and column \(D\) over \(U_J\) with
\[
        X_g=A D g,\qquad A f=A,\qquad f D=D,\qquad
          P A=A B,\qquad B D=D (g R g^{-1}).                        \tag{5}
\]
The size of \(f\) need be no larger than the number of products for this component.
Thus (2) and (3) apply over \(L\) with the actual group trace.
In particular **no such \(L\) is virtually abelian**.

For group-ring \(X\) there is a specific choice.
Write the component
\[
                 X_g=x F y g,\qquad
        x=(x_1,\ldots,x_m),\qquad y=(y_1,\ldots,y_n)^{\mathrm t},     \tag{6}
\]
where the \(x_i L\) in \(K\) and the \(L y_j\) in \(J\) are distinct within each list, and \(F\) is over the group ring of \(L\).
Use \(f=\operatorname{lp} F,\ A=x f,\ D=F y\).

Let \(k\subseteq\mathbb C\) be a conjugation-stable subfield and write \(\mathcal R_k(V)\) for the star-regular closure of \(kV\) in \(U_V\).
If \(X\in kG\), take \(F\) over \(kL\).

* If \(P\) is a left fraction of elements of \(kK\) with injective denominator, or \(R\) a right fraction over \(kH\) with injective denominator, then \(B\) has entries in \(\mathcal R_k(L)\).
* If \(P\) belongs to \(\mathcal R_k(K')\) in some overgroup \(K'\) of \(K\), then \(B\) belongs entrywise to the same kind of closure on the amalgam of \(m\) copies of \(K'\) over \(L\).
  The corresponding assertion for \(R\) uses \(n\) copies of its overgroup over \(g^{-1} L g\), identifying this last subgroup with \(L\).

In each case with \(k=\mathbb Q\) there is a fixed integral square matrix on the indicated group with divergent negative logarithmic integral, zero omitted.
In (2) one can replace \(I_T(B)\) by its truncated negative logarithmic integral.
The groups of copies are torsion-free when the respective overgroups are.

### A single left fraction

In particular let \(U_0\in U_H^\times\), \(V=a^{-1}b\) for injective \(a,b\in\mathbb C G\), and
\[
                  U_0 V=e^{-d} V U_0 .
\]
For **any** subgroup \(K\) carrying \(P=a U_0 a^{-1}\), every
\[
           K\cap g H g^{-1},\qquad
               g\in\operatorname{supp}a\ \cup\ \operatorname{supp}b   \tag{7}
\]
satisfies the obstruction above.
One may take \(K\) generated by \(H\) and the labels of \(a\), or by \(H\) and those of \(b\), since \(b U_0 b^{-1}=e^d P\).
One may first translate both entries on the left by the same label.
This test also works for the [three fractions of C1960](Yin_C_A1960_v1.md#statement) using only two at a time.
It leaves open the case of both supporting subgroups equal to the full group.

## Argument

### Passing to the span of the translates

We use affiliated column modules as in [C398](Yin_C_A0398_v1.md#factoring-a-matrix-across-a-cut).
The image of a matrix \(Y\) is the entire module on \(\operatorname{lp}Y\) by the relative inverse \(Y^\dagger\).
Multiplication by a unit induces an order isomorphism of submodules on projections, preserving dimension by polar decomposition and hence carrying joins to joins.

On the module \(p U\) both \(P,Q\) act as units.
For \(P\) this follows from
\[
             P Q^i A=e^{-di} Q^i A B
\]
and invertibility on \(f\).
For \(Q\), multiplication sends the join into itself and preserves trace, hence sends it onto itself by faithfulness.
The restrictions \(P_p,Q_p\) thus satisfy the same relation, with powers and inverse powers obtained by compression.

For a rectangular affiliated \(Y\) let
\[
                   L_T(Y)=\mathrm t\min(T,\log^+|Y|)
\]
with value zero at a kernel.
It is subadditive under multiplication.
Indeed write a product \(Y W\) as
\[
       D_1 (|Y|\vee 1)(|W^*|\vee 1)D_2
\]
with contractions at both ends by polar decomposition.
Such contractions cannot increase upper tails, by truncating the central operator at the threshold and keeping the rank of the discarded part as an upper bound.
Apply [C1962 (7)](Yin_C_A1962_v1.md#oriented-products) to the inverses of the two square units in reverse order, using reflection of log singular laws under inversion and multiplying the normalized bound by the middle size.
The two costs are \(L_T(Y),L_T(W)\).
Changing a matrix by rank at most \(h\) increases \(L_T\) by at most \(hT\), by the same upper-tail comparison, now adding the perturbation to the discarded part.
Each fixed affiliated matrix has \(L_T=o(T)\) by bounded convergence after division by \(T\).

Put \(A_l=[A,Q A,\ldots,Q^{l-1} A]\).
For either sign and every positive integer \(n\),
\[
 P_p^{\pm n}p_l
        =A_l\operatorname{diag}_{0\le i<l}
                    (e^{\mp din} B^{\pm n})A_l^\dagger .
\]
In computing the upper costs of both powers the total price of replacing \(p\) by \(p_l\) is at most \(2(t-s_l)T\).
The terms with the two signs give
\[
     I_T(P_p^n)\le 2(t-s_l)T
                +n(l I_T(B)+c)+o(T),\qquad
                   c=d\,\mathrm t(f) l(l-1)/2.                     \tag{8}
\]
Indeed inversion reflects the logarithms in a corner, the function \(\min(T,|x|)\) is one-Lipschitz and \(I_T(B^n)\le n I_T(B)\) by the two upper costs.
Only the fixed outside matrices enter the error.
Similarly for \(j\ge1\),
\[
       I_T(Q_p^j)\le I_T(Q^j)\le j I_T(Z Q Z^{-1})+2 I_T(Z).
\]

The product \(Q_p^j P_p^n Q_p^{-j} P_p^{-n}\) equals \(e^{dnj}p\).
Applying \(L_T\) yields
\[
        t\min(T,dnj)\le I_T(P_p^n)+I_T(Q_p^j).
\]
Write \(u_T=l I_T(B)+c+1,\ v_T= I_T(Z Q Z^{-1})+1\).
Choose \(n,j\) by rounding up
\(\sqrt{T v_T/(d u_T)},\sqrt{T u_T/(d v_T)}\), respectively.
Both coefficients are \(o(T)\), so (8) gives
\[
                   \alpha T\le 2\sqrt{T u_T v_T/d}+o(T).
\]
Each coefficient must tend to infinity since the other is \(o(T)\).
Dropping the fixed terms proves (2).

To prove (3) fix real \(u\) and use the same factorization with \(e^{-u}P_p^n\) and its inverse.
Write \(h\) for the trace on \(f\) outside the interval \([u-Cn,u+Cn]\) in the log singular law of \(B^n\).
For \(B^n\) discard only above \(e^{u+Cn}\), and for \(B^{-n}\) only above \(e^{-u+Cn}\).
The two discarded ranks add to \(h\), by inversion.
After scaling and the diagonal shifts the retained norms are at most \(e^{(C+dl)n}\).
Truncate each fixed outside factor \(A_l,A_l^\dagger\) at \(e^{n/2}\).
By telescoping the differences, the two strict upper tails beyond \(e^{(C+dl+1)n}\) on \(p\) sum to at most
\[
                           2(t-s_l)+lh+o(1)
\]
uniformly in \(u\).
By [C1961 (2)](Yin_C_A1961_v1.md#statement) for \(P_p,Q_p\) with the trace on \(p\) divided by \(t\), the sum of the two upper tails on \(p\) tends uniformly to \(t\).
Indeed the missing mass is exactly that of the moving closed interval for \(\log|P_p^n|\).
Thus \(t\le 2(t-s_l)+lh+o(1)\), as needed.

### Relations on one double coset

Use the [actual subgroup inclusions of C373 v3](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients).
First, finite sums on different double cosets separate.
Multiply a zero sum on the left by a common bounded unit of \(U_K\) clearing the left coefficients to bounded elements, and likewise on the right over \(H\).
For a row \(a\) collecting scalar left entries one can take \((1+a a^*)^{-1/2}\), and use the adjoint construction for the right entries.
Each product now has Fourier support in its double coset by approximation in trace square norm, first in one bounded factor with the other fixed, then in the other with a fixed finite sum.
Orthogonality separates the relation and we cancel the clearing units.
Both sides of (4) preserve the respective double cosets.

We give a useful test within one coset.
Let \(a\) be a row over \(U_K\), \(b\) a column over \(U_J\), with \(L=K\cap J\).
Let \(e(a)\) be the smallest projection over \(M_L\) with \(a=a e(a)\).
It is the support of \(\mathbb E_L(a_0^* a_0)\), for a bounded row \(a_0\) obtained by left clearing as above.
This follows by faithfulness of the trace on compressing by the complement of any proposed projection.
Write \(e'(b)=e(b^*)\) with \(J\) in place of \(K\).
Then
\[
             a b=0\quad\Longleftrightarrow\quad e(a)b=0
                       \quad\Longleftrightarrow\quad e(a)e'(b)=0.      \tag{9}
\]
Indeed for bounded cleared entries, applying \(\mathbb E_J\) to \(b_0^* a_0^* a_0 b_0=0\) gives \(b_0^*\mathbb E_L(a_0^* a_0)b_0=0\) by Fourier restriction.
This implies the middle equality after cancelling the right multiplier.
The converse and the last equivalence follow from the support properties.
In particular multiplication is injective on the algebraic tensor product \(U_K\otimes_{U_L} U_J\).
For a relation given by a row and a column insert \(e(a)\) on the row, then move it to the column by balancing.

Initially write \(X_g=a b g\).
Replace \(b\) by \(D=e(a)b\), put \(f=e'(D)\le e(a)\) and take \(A=a f\).
Then \(e(A)=f\), since for any subprojection of \(f\) killed by \(a\) minimality of \(e(a)\) forces that subprojection to vanish.
We have \(A D g=X_g\), so \(f\ne0\).
For (6) use \(a=x,\ b=F y\).
Independence of the distinct cosets gives \(e(x)=I_m,\ e'(y)=I_n\), directly by expectation.
For a projection \(w\) over \(M_L\), \(w F y=F y\) is equivalent to \(w F=F\) by the same independence, so \(f=\operatorname{lp} F\).
To get (6), decompose each occupied label in the double coset as \(x_i h y_j g\), \(h\in L\), by choosing representatives on the two sides.
There is no overlap since equality of two such products forces the two left representatives into the same \(x_i L\) and the two right representatives into the same \(L y_j\).

Put \(R'=g R g^{-1}\).
We have \(P A D=A D R'\).
Over \(U_L\) consider the submodule on \(f\oplus f\) defined by
\[
                               A z=P A w .
\]
Its projection is \(f\oplus f-e([A,-P A])\), by (9) applied to columns over \(U_L\).
The column \((D R',D)^{\mathrm t}\), written in two blocks, belongs to its extension to \(U_J\) by (9).
Projection to the bottom coordinate is injective since \(e(A)=f\), and its image is the full module on \(f\).
Indeed the range projection over \(L\) must fix \(D\) and \(e'(D)=f\).
Projection to the top is likewise injective by cancellation of \(P\), hence onto by equality of the two dimensions.
The module is the graph \(z=B w\) of a unit on \(f\), by taking the relative inverse of the bottom projection restricted to it.
Thus \(A B=P A\) and \(B D=D R'\) as claimed.

If \(L\) is virtually abelian, coset coordinates for left convolution on \(L\) over a finite-index abelian subgroup represent \(U_L\) in a finite matrix algebra over a commutative affiliated algebra.
Explicitly decompose the group basis into left cosets of the subgroup, with the representative on the left, so the matrix entries of translations are subgroup translations or zero.
Averaging the traces in the diagonal blocks gives the group trace, first on the group algebra and then by normality, and the inclusion extends by spectral truncation.
Extend \(B\) by the identity off \(f\).
The logarithms of singular values of its pointwise \(n\)-th powers lie between \(-n\log^+\|B_{\rm ext}^{-1}\|\) and \(n\log^+\|B_{\rm ext}\|\) at almost every point, using the pointwise norms of the extended matrix.
These two controlling functions divided by \(n\) in absolute value are finite almost everywhere and independent of \(n\).
The trace outside \([-Cn,Cn]\) can therefore be made uniformly arbitrarily small by increasing \(C\).
This contradicts (3).

### Where the coefficients can be recovered

In (6) suppose first that \(P=c^{-1}h\) with \(c,h\in kK\).
Then \(h x f=c x B\).
Expand the two rows \(h x,c x\) over the same list of left cosets of \(L\) in \(K\), giving matrices \(H_1,C_1\) over \(kL\) with \(H_1 f=C_1 B\).
Distinct cosets separate even with affiliated entries by right clearing.
The matrix \(C_1\) has zero kernel over \(U_L\), since \(c x z=0\) implies \(x z=0\) by cancellation, then \(z=0\) for columns over \(U_L\).
Thus \(B=C_1^\dagger H_1 f\).
Similarly if \(R'=h c^{-1}\) over \(kJ\), then \(B F y c=F y h\).
Expanding \(y c,y h\) on right cosets with representatives on the right gives \(B F C_2=F H_2\), and \(C_2\) has full row rank by cancellation on the right.
Thus \(B=F H_2 C_2^\dagger F^\dagger\).
All these expressions use entries in \(\mathcal R_k(L)\) since \(f=F F^\dagger\).

For the overgroup assertion stack \(m\) copies of the row \(x\) in the amalgam, one per copy of \(K'\).
The resulting square matrix \(W\) is invertible in the affiliated algebra.
Indeed \(x^*x/m\) is a projection with expectation \(I_m/m\) over \(L\), so the join of its \(m\) copies is \(I_m\) by [C150](Yin_C_A0150_v1.md#statement).
This gives zero kernel, hence a unit by finiteness.
The free product calculation also applies without countability.
The matrix algebras of the copies are free over the matrices on the common subgroup by reduced words and entrywise expectation, or one may restrict the row calculation to the countable subgroup generated by its entries and its intersection with \(L\), using normal forms.
Writing \(P_i\) for the corresponding copies gives
\[
                        B=W^{-1}\operatorname{diag}(P_i)W f.
\]
For \(R'\) put \(n\) copies of the column \(y\) side by side to form \(V\).
The calculation for \(y^*\) gives invertibility, and
\[
                    B=F V\operatorname{diag}(R'_i)V^{-1} F^\dagger .
\]
These identities hold by copying (5) with \(B,f,F\) shared on the intersection.
In particular \(B\) lies in the claimed regular closures after inclusion.
Torsion-freeness follows from the [tree argument of C1939](Yin_C_A1939_v1.md#necessity-of-a-representative-and-of-shared-coefficients).
For \(k=\mathbb Q\) take the direct sum of the two integral tests of [C516 (1)](Yin_C_A0516_v1.md#regular-closure-and-scalar-extension), padding with zeros to a square.
At depth \(s>0\) each positive tail of the two signs of the logarithm is bounded by the mass of its test on \((0,e^{-s}]\).
Integrate from zero to \(T\) to dominate \(I_T(B)\) by the indicated truncated loss, ignoring the kernel throughout.

Finally in (7) conjugate both \(U_0,V\) by \(a\).
This gives (1) for the resulting \(P,Q\), and
\[
                       P a=a U_0,\qquad P b=b(e^{-d}U_0).
\]
Apply (4) separately to each row of this display.
All occupied double cosets have nonzero component by independence of the group basis.
This proves (7).

## Current assessment

[Selected decision](#decision-reviewed-each-double-coset)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-26T16:04 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two lower bounds for every nonzero intertwiner, transfer to each double coset, exclusion of virtually abelian intersections, rationality tests and the application to a fraction. |
| argument | [Argument](#argument) | The invariant span, compressed power and rectangle estimates, separation and the graph on an intersection, finite coefficient recovery and free copies. |
| dependency | [C398](Yin_C_A0398_v1.md#decision-reviewed-graph-localization) | Affiliated images, projections, relative inverses and the trace dimensions of matrix modules. |
| dependency | [C1962](Yin_C_A1962_v1.md#decision-reviewed-log-area) | Oriented truncated logarithm inequality (7) for units. |
| dependency | [C1961](Yin_C_A1961_v1.md#decision-reviewed-log-intervals) | Uniform dispersion for moving intervals in the invariant corner. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#decision-reviewed-subgroup-division-criterion) | Actual trace-preserving subgroup inclusions with their affiliated operations. |
| dependency | [C150](Yin_C_A0150_v1.md#decision-free-copies) | Full join for the free copies of a row support with scalar expectation. |
| dependency | [C1939](Yin_C_A1939_v1.md#decision-reviewed-amalgam-tests) | Torsion-freeness of amalgams of the copies. |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Two fixed integral matrices testing the logarithmic tails of a rational regular expression. |
| support | [C1963](Yin_C_A1963_v1.md#statement) | Earlier coset test for one ordinary fraction. |
| support | [C1960](Yin_C_A1960_v1.md#statement) | Source of pairs with the required scalar relation. |

### Decision reviewed-each-double-coset

| Field | Value |
| --- | --- |
| date | 2026-12-26T16:09 |
| status | proved |
| reason | I accept both estimates and their transfer after R1940. The orbit span is needed even for a nonzero invariant image. The integer matrices are obtained on the stated groups only under the respective rationality hypotheses. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two lower bounds for every nonzero intertwiner, transfer to each double coset, exclusion of virtually abelian intersections, rationality tests and the application to a fraction. |
| argument | [Argument](#argument) | The invariant span, compressed power and rectangle estimates, separation and the graph on an intersection, finite coefficient recovery and free copies. |
| dependency | [C398](Yin_C_A0398_v1.md#decision-reviewed-graph-localization) | Affiliated images, projections, relative inverses and the trace dimensions of matrix modules. |
| dependency | [C1962](Yin_C_A1962_v1.md#decision-reviewed-log-area) | Oriented truncated logarithm inequality (7) for units. |
| dependency | [C1961](Yin_C_A1961_v1.md#decision-reviewed-log-intervals) | Uniform dispersion for moving intervals in the invariant corner. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#decision-reviewed-subgroup-division-criterion) | Actual trace-preserving subgroup inclusions with their affiliated operations. |
| dependency | [C150](Yin_C_A0150_v1.md#decision-free-copies) | Full join for the free copies of a row support with scalar expectation. |
| dependency | [C1939](Yin_C_A1939_v1.md#decision-reviewed-amalgam-tests) | Torsion-freeness of amalgams of the copies. |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Two fixed integral matrices testing the logarithmic tails of a rational regular expression. |
| support | [C1963](Yin_C_A1963_v1.md#statement) | Earlier coset test for one ordinary fraction. |
| support | [C1960](Yin_C_A1960_v1.md#statement) | Source of pairs with the required scalar relation. |
| review | [R1940](../audits/reviews/Yin_R_A1940_v1.md#finding) | Independent verification of the full statement, both quantitative estimates including constants, double cosets, coefficient recovery and direct dependencies. |

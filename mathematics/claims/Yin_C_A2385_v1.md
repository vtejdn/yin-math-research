---
author: Yin
---

# Exactly two four-element quotients obstruct lifting on visible pairs

For [A0009 v6](../tasks/Yin_T_A0009_v6.md#contract) on [S116](../strategies/Yin_S_A0116.md#route), I asked on 29 December 2026 UTC what happens if one keeps the simple inclusion test for ring maps but omits all invisible inputs and outputs.
The obstruction is local to the field with two elements in a precise sense.
It is enough to check the preferred point rule at a small class of points, and the maps it excludes have an explicit classification.

## Statement

### Visible lifting

Use the visible spectra of [C2383](Yin_C_A2383_v1.md#statement) for unital associative rings \(A,B\), with the zero ring allowed.
For each ring let \(U\) denote the points \(x\) of its compact additive dual for which \(x(1)\ne0\) in \(\mathbb T=\mathbb R/\mathbb Z\).
Use \(e(x)=x(1)\), \(T_c x(t)=x(tc)\) and \(L_c x(t)=x(ct)\).
Write
\[
      P_A^\bullet(x,y)=
      \overline{\{(T_c x,T_c y):c\in A\}}\ \cap\ U_A^2
                         \qquad (x,y\in U_A).
\]
Call a point \(z\in U_A\) a point over \(\mathbb F_2\) if its additive order is two and \(P_A^\bullet(z,z)=\{(z,z)\}\).
Equivalently it is a unital ring map to \(\mathbb F_2\) followed by the additive identification of \(\mathbb F_2\) with \(\{0,1/2\}\).

Let \(h:A\to B\) be additive and unital, and let \(f(x)=x h\) on the duals.
This is exactly the class of maps on points preserving continuity, the unit test and the partial sums.
Consider the visible lifting condition
\[
          P_A^\bullet(fx,fy)\ \subseteq\
                    (f\times f)P_B^\bullet(x,y)
                \qquad(x,y\in U_B).
 \tag{1}
\]
Every ring homomorphism in this class satisfies (1).
Assuming (1), to obtain the exact homomorphism test one need only require (7) of C2383 at those \(x\in U_B\) for which \(fx\) is a point over \(\mathbb F_2\).
In particular no extra test is needed if \(A\) has no quotient \(\mathbb F_2\).

### Classification of all failures

The nonmultiplicative maps \(h\) satisfying (1) are exactly the following.
In both cases \(B\) has characteristic two and \(h\) is the composite of a surjective unital ring map onto \(Q\) and a unital additive injection \(\theta:Q\to B\).

* \(Q=\mathbb F_2\times\mathbb F_2\), with one of its primitive idempotents sent to **any** \(t\in B\) with \(t^2\ne t\).
* \(Q=\mathbb F_2[u]/(u^2)\), with \(u\) sent to **any** \(t\in B\) with \(t^2=1+t\).

In the second case the image is a copy of the four-element field.
There is no requirement that the image in the first case be a subring.
Both failures already occur between four-element rings.
Thus (1) suffices as soon as the additive image has more than four elements or \(B\) does not have characteristic two.
It also suffices in both directions for isomorphisms, without additional restrictions.

## Argument

### Where a product defect can be seen

For an order-two point \(z\), identify its values with \(\mathbb F_2\).
A singleton visible diagonal means \(T_c z=z\) whenever \(z(c)=1\).
When \(z(c)=0\), use \(c+1\) and subtract \(z\) to obtain \(T_c z=0\).
These are precisely the multiplication rules of a ring character and they imply the singleton condition even after taking the closure.
True ring maps satisfy (1) by [C2346](Yin_C_A2346_v1.md#why-arrows-use-an-inclusion), since the unit tests agree and hence lifts of visible outputs are visible.

Assume (1) and fix \(x\in U_B\), \(z=fx\).
For \(a\in A\) compare the two additive functions of \(a\) with values in the compact dual of \(A\),
\[
             P(a)=L_a z,\qquad W(a)=f L_{h(a)}x .
\]
When \(z(a)\ne0\), take \(y=L_{h(a)}x\).
On \(P_B^\bullet(x,y)\) every pair \((v,w)\) satisfies \(v(h(a))=w(1)\), by the graph of left translation.
Thus \(fy\) passes the test (2) of C2383 at \(z,a\), by (1).
By the proof of (8) there, either \(P(a)=W(a)\), or \(z\) has order two and \(P(a)=z\).
When \(z(a)=0\) apply this to \(a+1\) and subtract \(z\), leaving only \(P(a)=0\) as the exceptional case.

If the two functions differ, \(z\) has order two.
They agree outside \(P^{-1}(\{0,z\})\).
If this subgroup is proper, its complement generates the group additively by taking differences, forcing agreement everywhere.
Otherwise \(L_a z\in\{0,z\}\) for all \(a\), which by testing on \(1\) makes \(z\) a ring character to \(\mathbb F_2\).
This proves the assertion about the preferred point rule, by the equivalence in C2383.
In particular, at every visible \(x\) we have the following alternative.
Either \(fx\) is a ring character to \(\mathbb F_2\) in the indicated identification, or
\[
                  x(h(ab))=x(h(a)h(b))
                       \qquad(a,b\in A).
 \tag{2}
\]

### A bound on the image

Suppose \(h\) is not multiplicative.
Then \(B\ne0\).
If \(1_B\) has additive order different from two, there is a character \(w\) with \(w(1)\notin\{0,1/2\}\) by extending from the cyclic subgroup, as in C2346.
For \(x(1)=1/2\), both \(w\) and \(x+w\) satisfy (2).
Subtracting gives (2) also for \(x\).
All visible points would then annihilate every product defect, which forces the defect to vanish by separation and generation in C2346.
Thus \(B\) has characteristic two.
We use \(\mathbb F_2\) values for characters of \(B\) from now on.

The kernel of \(h\) is a two-sided ideal.
Indeed, for \(a\in\ker h\), every visible \(x\) annihilates both \(h(ab)\) and \(h(ba)\) by either alternative, so both products land in the kernel.
Write \(Q=A/\ker h\) and identify its vector space with \(V=h(A)\) via the induced injection \(\theta\).
Then \(Q\) is an algebra over \(\mathbb F_2\).
Every visible point of \(B\) restricts to a linear functional on \(Q\) with value one at the unit.
Every such functional occurs by linear extension.
Put
\[
           D_0=\operatorname{span}_{\mathbb F_2}
                \{h(ab)-h(a)h(b):a,b\in A\}\subseteq B .
\]

Take \(0\ne d\in D_0\).
For \(x\) with \(x(1)=x(d)=1\) the restriction to \(Q\) is multiplicative by (2) and the alternative.
These restrictions form an affine subspace since both constraints are linear with specified values and are consistent even if \(d=1\).
Distinct ring maps \(Q\to\mathbb F_2\) are linearly independent.
Indeed in a finite list one can isolate a selected map by multiplying elements which evaluate to one there and to zero at a designated other map, one factor for each other map.
Such factors exist by adding \(1\) if needed.
Thus the affine subspace has dimension at most one, since a plane over \(\mathbb F_2\) has four distinct points summing to zero.
It follows that \(\dim V\le3\).
Indeed if \(d=1\) or \(d\notin V\), the restrictions fill all functionals taking value one at \(1\).
Otherwise they impose the two independent conditions on \(1,d\).
These bounds hold without a finiteness assumption by extending functionals on finite-dimensional subspaces.

In dimension three this shows \(D_0\subseteq V\) and \(1\notin D_0\).
In particular \(V\) is a subalgebra of \(B\).
There are at least two distinct ring maps \(Q\to\mathbb F_2\), namely the two restrictions taking value one at \(1,d\).

### Why dimension three would force three scalar factors

Continue in dimension three.
Write \(ab\) for the product of \(Q\) and \(a\circ b\) for the product transported from the subalgebra \(V\).
If \(D_0\) has dimension two, three of the four functionals taking value one at \(1\) are nonzero on \(D_0\).
These three are ring maps by the preceding argument.
Their independence gives a ring isomorphism \(Q\cong\mathbb F_2^3\).

Suppose now \(D_0=\mathbb F_2d\).
Write
\[
                a\circ b=ab+\beta(a,b)d
\]
with a nonzero bilinear form \(\beta\).
Choose distinct ring maps \(\chi,\chi'\) to \(\mathbb F_2\) with both values one at \(d\), and set \(m=\chi+\chi'\).
Subtract the two associativities and work modulo \(\mathbb F_2 d\) as a vector subspace.
Then
\[
        \beta(a,b)dc\equiv\beta(b,c)ad\pmod{\mathbb F_2d}.
 \tag{3}
\]
Applying \(m\), which kills \(d\), gives \(\beta(a,b)m(c)=\beta(b,c)m(a)\).
Choosing \(p\) with \(m(p)=1\) gives \(\beta(a,b)=m(a)\beta(b,p)=m(a)m(b)\beta(p,p)\).
The last coefficient is one by nonvanishing.

Let \(r\ne0\) generate the common kernel of \(\chi,\chi'\), of dimension one.
In (3) take \(a=b=p,c=r\), and then \(a=r,b=c=p\).
We obtain \(dr,rd\in\mathbb F_2d\), so both are zero by applying \(\chi\).
Since \(d\ne1\) and \(d+1\) is in the common kernel, we have \(d=1+r\), whence \(r^2=r\).
The one-dimensional ideal generated as a vector space by \(r\) is therefore a unital factor.
Indeed \(ar,ra\) are scalar multiples of \(r\) and both equal \(rar\), so \(r\) is central.
The complementary factor is the quotient by this ideal, isomorphic to \(\mathbb F_2^2\) by \(\chi,\chi'\).
Thus again \(Q\cong\mathbb F_2^3\).

### A pair lift excludes the three-factor case

Continue to identify \(V\) with \(Q=\mathbb F_2^3\) as vector spaces.
Write \(e_i\) for the three coordinate idempotents of \(Q\), \(\chi_i\) for the coordinate maps and \(\psi=\sum_i\chi_i\).
This last visible functional is not a ring map, since \(\psi(e_i e_j)=0\) for \(i\ne j\).
Extending it to a visible \(x\) on \(B\) and applying (2) gives
\[
           \psi(a\circ b)=\psi(ab)=\sum_i a_i b_i
                           \qquad(a,b\in V).
 \tag{4}
\]
In particular \(\psi\) is tracial for \(\circ\).

Take \(y=L_{\theta(e_i)}x\).
By (4) it restricts to \(\chi_i\) and is visible.
The pair \((fx,fy)\) on \(A\) is the pullback of \((\psi,\chi_i)\) by the quotient map.
Applying the simultaneous right translation by any lift of \(e_i\) gives the visible pair pulled back from \((\chi_i,\chi_i)\).
By (1) this pair lifts to an element of \(P_B^\bullet(x,y)\).
Every such element is \((w,L_{\theta(e_i)}w)\) by closedness of the graph.
Thus \(w\) restricts to \(\chi_i\), and so does \(L_{\theta(e_i)}w\).
Since \(V\) is a subalgebra this says
\[
                       (e_i\circ b)_i=b_i\qquad (b\in V).
 \tag{5}
\]
The usual dot product of \(e_i\circ e_i\) with \(b\) now equals
\[
      \psi((e_i\circ e_i)\circ b)=\psi(e_i\circ(e_i\circ b))
                =(e_i\circ b)_i=b_i .
\]
Hence \(e_i\circ e_i=e_i\).
For \(i\ne j\), the \(i\)-coordinate of \(e_i\circ e_j\) vanishes by (5).
Its \(j\)-coordinate is \(\psi(e_j\circ e_i\circ e_j)=\psi(e_j\circ e_j\circ e_i)=0\), by the trace identity and (4).
The remaining coordinate also vanishes by (4).
Thus the two products agree on a basis and \(\theta\) is multiplicative.
This rules out dimension three.

### The two possibilities and their sufficiency

A one-dimensional image forces multiplicativity since \(\theta\) preserves the unit.
In dimension two, any nonscalar \(u\) generates \(Q\) with \(u^2=\alpha+\beta u\), \(\alpha,\beta\in\mathbb F_2\).
A ring map \(Q\to\mathbb F_2\) exists by taking \(x(1)=x(d)=1\) for any nonzero defect as above.
The monic quadratic relation therefore splits.
Two distinct roots give \(Q=\mathbb F_2^2\) by evaluation at the roots.
A repeated root gives the dual numbers by translating \(u\) to have square zero.

In the split case the only way the unit-preserving linear injection can fail to be multiplicative is to send a primitive idempotent to a nonidempotent.
In the dual number case put \(t=\theta(u)\) for the nonzero nilpotent \(u\).
Every \(x\) on \(B\) with \(x(1)=x(t)=1\) restricts to a nonmultiplicative point of \(Q\).
Thus \(x(t^2)=0\) by (2).
It follows by linear extension that \(t^2\in\{0,1+t\}\), since \(1,t\) are independent and the common kernel of those functionals is \(\mathbb F_2(1+t)\).
Nonmultiplicativity excludes zero.
The other relation generates \(\mathbb F_4\), since \(X^2+X+1\) has no root in \(\mathbb F_2\).

Conversely both cases satisfy (1).
The condition composes by inclusion, so we may first check the injection out of \(Q\).
For a two-dimensional algebra over \(\mathbb F_2\) the visible space has two points.
For distinct visible \(z,z'\) the simultaneous visible orbit is a singleton, since the independent conditions \(z(c)=z'(c)=1\) force \(c=1\).
In the split case both points are ring characters, so both visible diagonal orbits are singletons as well.
Hence every visible pair to be lifted is its own lift image, using the original input pair in \(B\).

For the dual numbers it suffices to check the unital linear bijection to the generated four-element field, then compose with the true inclusion.
On that field each diagonal orbit contains both visible diagonal pairs by invertibility of every nonzero multiplier and separation of the two characters.
More explicitly, distinct multipliers give distinct translates of a nonzero character, since their difference, if nonzero, is invertible.
Thus both possible diagonal outputs lift, and distinct pairs have only the original output on the dual numbers.
This proves (1).

The split map can already be realized by sending a primitive idempotent to the nilpotent of the dual numbers, and the second map by the injection into \(\mathbb F_4\).
If a bijection and its inverse satisfy (1) but one fails multiplicativity, then both fail and the rings have four elements.
Neither a map from the dual numbers to the field nor one out of the split ring can have an exceptional inverse.
Indeed the field has no exceptional map out, the second type must land in the field in this size, and every element of the split ring is idempotent.
This proves the isomorphism assertion.

## Current assessment

[Selected decision](#decision-reviewed-visible-lifting)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T16:34 |
| status | open |
| reason | The exceptional quotients, the upper bound on the image and both directions of the lifting test await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Visible lifting, the correction at points over the two-element field and all exceptional maps. |
| argument | [Argument](#argument) | Reduction to ring characters, dimension bound, exclusion of three factors, classification and sharp examples. |
| dependency | [C2346](Yin_C_A2346_v1.md#decision-reviewed-pair-reconstruction) | Character extension and separation, graphs of translations, the full inclusion criterion for homomorphisms. |
| dependency | [C2383](Yin_C_A2383_v1.md#decision-reviewed-visible-reconstruction) | Visible data, equation (8) and the ambiguity in the choice of a point, exact arrow criterion (7). |
| support | [The26b](../audits/literature/The26b/readme.md#linear-independence-of-characters) | Related independence lemma for nonzero multiplicative characters of groups. Ring maps here may vanish on elements and the proof uses direct separation by products. |

### Decision reviewed-visible-lifting

| Field | Value |
| --- | --- |
| date | 2026-12-29T16:42 |
| status | proved |
| reason | I accept the proof of the complete exception list for the visible inclusion and of the reduced check for homomorphisms. The monoid statement of Tag 0CKL includes zero, as recorded below. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Visible lifting, the correction at points over the two-element field and all exceptional maps. |
| argument | [Argument](#argument) | Reduction to ring characters, dimension bound, exclusion of three factors, classification and sharp examples. |
| dependency | [C2346](Yin_C_A2346_v1.md#decision-reviewed-pair-reconstruction) | Character extension and separation, graphs of translations, the full inclusion criterion for homomorphisms. |
| dependency | [C2383](Yin_C_A2383_v1.md#decision-reviewed-visible-reconstruction) | Visible data, equation (8) and the ambiguity in the choice of a point, exact arrow criterion (7). |
| support | [The26b](../audits/literature/The26b/readme.md#linear-independence-of-characters) | Tag 0CKL applies to monoids, including zero in the field. This covers the ring maps used here and the proof gives direct separation by products. |
| review | [R2354](../audits/reviews/Yin_R_A2354_v1.md#finding) | Both directions, reduction at the points over the two-element field, dimension bound, exclusion of dimension three, examples and isomorphisms. |

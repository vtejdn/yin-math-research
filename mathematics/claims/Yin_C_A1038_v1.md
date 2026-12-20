---
author: Yin
---

# When the generic point gives the greatest rank

A field-valued point of an integral variety has no larger matrix ranks than the generic point.
This follows from [specialization](Yin_C_A1035_v1.md#statement) even with noncommutative coefficients.
An arbitrary Sylvester rank can see thickened points.
To compare at such a point we translate the local parameters by new indeterminates, keeping the original matrix on every diagonal block.

## Statement

Let \(E\) be a simple unital von Neumann regular ring complete for a faithful normalized Sylvester rank and let \(K=Z(E)\).
Let \(A\) be a commutative \(K\)-algebra which is an integral domain and put \(S=E\otimes_K A\).
Write \(r_0\) for the normalized rank obtained in \(E\otimes_K\operatorname{Frac}(A)\) by [C1023](Yin_C_A1023_v1.md#statement).
It is maximal among normalized Sylvester ranks on \(S\).
If there is a greatest rank in pointwise order it must be \(r_0\).

1. If \(A\) is a localization of a polynomial ring over \(K\), in any number of variables, \(r_0\) is greatest.
   The same holds for any directed union of such subalgebras.
2. Suppose \(A\) is Noetherian and \(\rho\) is a normalized rank on \(S\).
   Suppose that at every \(\mathfrak p\) of positive mass for [the measure of \(\rho\)](Yin_C_A1034_v1.md#a-spectral-measure) the local ring \(A_{\mathfrak p}\) is regular and its residue field is separable over \(K\).
   Here separability is in the sense of [Proposition 158.9](../audits/literature/The26b/readme.md#yin-on-regular-parameters), allowing transcendental extensions.
   Then \(\rho\le r_0\).
   In particular the greatest rank exists for a regular Noetherian domain over a perfect \(K\).
3. For an ordinary commutative regular Noetherian domain containing a field, ordinary fraction field rank is greatest among all normalized Sylvester ranks, with no hypothesis on the chosen ground field.

## Argument

Any rank dominating \(r_0\) has value one on every nonzero \(a\in A\).
This forces it to equal \(r_0\) by [C1034](Yin_C_A1034_v1.md#description-of-the-closed-face), proving maximality and the necessity assertion.

### Translating into a truncated polynomial ring

Let \(B\) be a commutative local \(K\)-algebra with residue field \(L\).
Suppose given a \(K\)-algebra map
\[
                        \phi:A\longrightarrow B[[z_1,\ldots,z_d]]
\]
with \(d<\infty\), whose reduction to \(L[[z_1,\ldots,z_d]]\) is injective.
Write \(\phi_0\) for evaluation at \(z=0\) after \(\phi\).
For **any** normalized rank \(u\) on \(E\otimes_K B\), its pullback by \(\phi_0\) is at most \(r_0\).
In tensor maps the action on \(E\) is always the identity.

Indeed, use the action by multiplication on the polynomials of total degree below \(n\), truncated modulo \((z)^n\).
This is a free \(B\)-module of rank \(h(n)=\binom{n+d-1}{d}\).
Expand matrices using this action and take \(u\) divided by \(h(n)\).
This is a normalized rank \(\tau_n\) on \(S\).
Order the monomials by total degree, reversing the order if necessary.
With rows and columns permuted to put monomials first, the expansion of a matrix \(T\) is block triangular with all \(h(n)\) diagonal blocks equal to \(\phi_0(T)\).
Consequently
\[
                         \tau_n(T)\ge u(\phi_0(T)).
\]

For \(a\ne0\) in \(A\) the reduced power series has some finite initial degree \(l\).
Modulo the maximal ideal of \(B\), multiplication is injective on the polynomials of degree below \(n-l\) for \(n>l\).
The lowest homogeneous parts multiply to a nonzero polynomial of degree below \(n\) for every nonzero input there.
Thus a minor of size \(h(n-l)\) in the expanded scalar matrix is invertible over \(B\) by its determinant.
Extracting this submatrix shows
\[
                      \tau_n(a)\ge h(n-l)/h(n)\longrightarrow 1 .
\]
This covers \(d=0\) as well, when \(l=0\).
Every cluster point is \(r_0\) by the same uniqueness at scalar values as above.
The compact rank space therefore gives the claimed inequality.

### Polynomial coordinates

For finitely many variables take any normalized rank \(\rho\) on \(S\).
One can work even with \(B=A\) and \(u=\rho\) in the translation argument by using a particular unit minor.
Send each variable \(x_i\) to \(x_i+z_i\).
Every inverted polynomial has invertible constant term in \(A\), so the map is defined on the localization.
For a nonzero polynomial \(a\) of degree \(l\), choose the largest monomial \(x^\alpha\) of total degree \(l\) with nonzero coefficient in a graded lexicographic order.
Its coefficient as \(z^\alpha\) in \(a(x+z)\) is a unit of \(K\), and no higher monomial occurs.
Restrict input monomials to \(z^\beta\) with \(|\beta|<n-l\) and output monomials to \(z^{\alpha+\beta}\) for the same index set.
In the indicated order the submatrix is triangular with this unit on each diagonal entry.
Indeed the leading monomial for that input is \(z^{\alpha+\beta}\), and its degree is below \(n\).
This proves the same rank limit for each nonzero polynomial, hence also for every nonzero fraction because the denominators are units.
The constant term map is the identity.
This proves part 1 in finitely many variables.

In the general polynomial localization take finite subsets of the variables with all the prescribed denominators involving only those variables.
Their localizations form a directed union equal to \(A\).
For any directed union as in part 1 every matrix already belongs to one of the subalgebras after tensoring with \(E\).
The generic rank restricts to its generic rank by C1023 and the inclusion of fraction fields.
This proves the entire first assertion.

### Regular parameters

By [C1036](Yin_C_A1036_v1.md#statement), it suffices to treat a primary rank at a prime \(\mathfrak p\) as in part 2.
Write \(T=A_{\mathfrak p}\), with maximal ideal \(\mathfrak m\) and residue field \(L\).
For \(j\ge1\) set \(B=T/\mathfrak m^j\).
It suffices to bound the pullback of **every** normalized rank on \(E\otimes_K B\) by \(r_0\).
Indeed the unnormalized ranks of C1036 have masses tending to one and their pullbacks converge to the primary rank.
Normalize each nonzero term before using the bound.

Use [the regular local and field results of The26b](../audits/literature/The26b/readme.md#yin-on-regular-parameters).
By formal smoothness, the identity on \(L\) lifts successively to compatible \(K\)-algebra maps \(L\to T/\mathfrak m^s\), starting with \(s=1\).
Each successive kernel has square zero.
These maps give a coefficient field containing \(K\) in the completion.
Choose minimal generators \(y_1,\ldots,y_d\) of \(\mathfrak m\).
At each degree their monomials give a basis of the corresponding graded piece over \(L\).
Thus the maps \(L[Y]/(Y)^s\to T/\mathfrak m^s\) taking \(Y_i\) to \(y_i\) are isomorphisms, by the finite filtrations.
Taking inverse limits identifies the completion with \(L[[Y]]\) as a \(K\)-algebra.
The map \(A\to T\) is injective since \(A\) is a domain and the completion map is injective by Krull intersection.

Let \(\bar y_i\in B\) be the images of the generators.
Substitute
\[
                           Y_i\longmapsto \bar y_i+z_i
\]
in the series for \(A\) using the lifted map \(L\to B\).
This gives a well-defined map into \(B[[z]]\) since the ideal generated by the \(\bar y_i\) has \(j\)-th power zero, so only finitely many terms contribute to each coefficient.
Its reduction modulo the maximal ideal of \(B\) is the original injection into \(L[[Y]]\) with variables renamed.
The constant term is the given map to \(B\).
Translation therefore proves part 2, using that over a perfect field all extensions satisfy the stated condition.

Finally for the ordinary commutative assertion choose \(K\) to be the prime field and \(E=K\).
This does not change the ring under test, any of its ranks or the generic matrix rank.
The prime field is perfect, proving part 3.

## Current assessment

[Selected decision](#decision-reviewed-generic-bound)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T21:39 |
| status | open |
| reason | Check the comparison on arbitrary abstract ranks, the formal translation over the prescribed field and the distinction between local rank hypotheses and global regularity. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Generic maximality, greatestness for polynomial localizations and directed unions, the condition on positive atoms and the ordinary commutative case. |
| argument | [Argument](#argument) | Unit minors after triangular expansion, primary truncations and formal translation in the regular parameters. |
| dependency | [C1023](Yin_C_A1023_v1.md#statement) | Generic rank on each fraction field. |
| dependency | [C1034](Yin_C_A1034_v1.md#description-of-the-closed-face) | Uniqueness from full values at nonzero functions. |
| dependency | [C1036](Yin_C_A1036_v1.md#statement) | Primary decomposition and approximation at finite levels. |
| dependency | [The26b](../audits/literature/The26b/readme.md#yin-on-regular-parameters) | Formal smoothness of residue fields, graded pieces, Krull intersection. |
| support | [C1035](Yin_C_A1035_v1.md#statement) | Initial comparison at field-valued points. |

### Decision reviewed-generic-bound

| Field | Value |
| --- | --- |
| date | 2026-12-20T21:44 |
| status | proved |
| reason | Both translation arguments preserve the original matrix on the diagonal and force full scalar ranks in the limit. The regular local version uses a coefficient field over the prescribed ground field through separability. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Generic maximality, greatestness for polynomial localizations and directed unions, the condition on positive atoms and the ordinary commutative case. |
| argument | [Argument](#argument) | Unit minors after triangular expansion, primary truncations and formal translation in the regular parameters. |
| dependency | [C1023](Yin_C_A1023_v1.md#statement) | Generic rank on each fraction field. |
| dependency | [C1034](Yin_C_A1034_v1.md#description-of-the-closed-face) | Uniqueness from full values at nonzero functions. |
| dependency | [C1036](Yin_C_A1036_v1.md#statement) | Primary decomposition and approximation at finite levels. |
| dependency | [The26b](../audits/literature/The26b/readme.md#yin-on-regular-parameters) | Formal smoothness of residue fields, graded pieces, Krull intersection. |
| support | [C1035](Yin_C_A1035_v1.md#statement) | Initial comparison at field-valued points. |
| review | [R997](../audits/reviews/Yin_R_A0997_v1.md#finding) | All generic comparisons, ordered monomials, successive lifts and applications to arbitrary Sylvester ranks. |

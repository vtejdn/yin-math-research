---
author: Yin
---

# Central covers for all abelian kernels above an ordered quotient

The main researcher for Yin developed this argument on 14 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [S31](../strategies/Yin_S_A0031.md#finite-matrices-over-the-right-group).
The [finite table construction in C630](Yin_C_A0630_v1.md#finite-tables-without-homomorphisms-on-the-base) approximates a particular action on a permutation module.
To treat every action and every twisting over that same ordered group we change the central subgroup instead.
The new ordered groups map onto the original one.
This allows us to pull back the full extension, keeping its kernel intact.

## Statement

Let \(Z\) be a central convex subgroup of a bi-ordered group \(B\).
Use additive notation on \(Z\).
Suppose each convex jump quotient of \(Q=B/Z\) has its points separated by homomorphisms to \(\mathbb Z\).
Choose a section of \(B\to Q\) taking identity to identity, with central cocycle \(c:Q\times Q\to Z\), so that the product is
\[
                        (z,x)(w,y)=(z+w+c(x,y),xy).
\]
Assume that for some abelian group \(A\) whose points are separated by integer characters, a homomorphism \(\theta:A\to Z\) and a normalized cocycle \(a:Q\times Q\to A\) for the trivial action we have
\[
                                 c=\theta a .                       \tag{1}
\]
Here normalized means zero when either argument is the identity.
No splitting of \(B\to Q\) is required.
There is no restriction on the order or the divisibility of \(Z\).

Then for **every** torsion-free abelian \(K\) and every extension
\[
                   1\to K\to G\xrightarrow{\pi} B\to1
\]
one has
\[
   \ell_G(D)\ge\ell_K(c(D)),\qquad
   \mathcal P_G(X)\ge\ell_K(c(D))
                \ge\sum_{p\ \mathrm{prime}}(r-r_p(X))\log p\ge0.       \tag{2}
\]
Use the conventions of [C568](Yin_C_A0568_v1.md#statement), including left convolution and the regular trace summed on matrix diagonals.
Here \(c(D)\) denotes the first determinant coefficient in the given order, distinct from the cocycle \(c(x,y)\).
The ordinary logarithm bound holds for every full square \(D\) over the finite crossed sums \(\mathbb C(K)*B\).
The omitted-zero logarithm bound holds for any integral rectangular group-ring matrix \(X\) of positive rank \(r\) and every full submatrix \(D\) of size \(r\), with the [residue ranks of C567](Yin_C_A0567_v1.md#statement).
Nonnegativity includes rank zero and holds on every finite extension of \(G\).

We give a presentation criterion for (1) and verify (2) for every such extension over the group \(B\) of [C630 (3)](Yin_C_A0630_v1.md#statement).
This includes the action obstructing the finite signs criterion there.
The general lower-bound questions of A0006 remain open.

## Argument

### Imposing finitely many central relations

In (1) we may assume \(\theta\) is surjective by adjoining to \(A\) the free abelian group on the elements of \(Z\) and mapping each new basis element to its label.
This preserves separation by integer characters.
Form the central extension \(A\times Q\) with product using \(a\).
It maps onto \(B\) by \((u,x)\mapsto(\theta(u),x)\).
Associativity follows from the cocycle identity \(a(x,y)+a(xy,z)=a(y,z)+a(x,yz)\).
The identity is \((0,1)\) and the inverse of \((u,x)\) is \((-u-a(x,x^{-1}),x^{-1})\), since \(a(x,x^{-1})=a(x^{-1},x)\).

Given any finite tuple in \(B\), lift it to this group.
For a finite word list take the central values in \(A\) of all words on the lifts that map to the identity of \(B\).
These words have trivial image in \(Q\).
Let \(R\) be the rational span of those finitely many central values in \(\mathbb Q\otimes A\), and put \(A'=A/(A\cap R)\).
Here \(A\) is torsion-free by separation, and \(\theta\) kills \(A\cap R\) since \(Z\) is torsion-free.
Thus the quotient central extension \(B'\) with kernel \(A'\) still maps onto \(B\) by a map \(\eta\), and all the listed words trivial in \(B\) are now trivial in \(B'\).

Integer characters separate \(A'\).
Indeed for \(u\in A\setminus R\), restrict all rational extensions of integer characters of \(A\) to \(R+\mathbb Q u\).
They span its dual because a nonzero common annihilator would have a nonzero multiple in \(A\).
A functional zero on \(R\) and nonzero on \(u\) is therefore a finite rational combination of these restrictions.
Clear the denominators to get an integer character annihilating \(A\cap R\) but not \(u\).

### Keeping the prescribed signs

Among the listed words with trivial image in \(Q\) retain those nontrivial in \(B\), replacing each negative one by its inverse for the following sign test.
Their lifts in \(A'\) are elements \(u_1,\ldots,u_h\) with positive images in the given order on \(Z\).
There is an integer character on \(A'\) positive on every one of them.

For \(h>0\), work in rational coordinates on their finite dimensional rational span.
The real convex hull of these coordinate vectors does not contain zero.
Otherwise a relation \(\sum_i t_i u_i=0,\ \sum_i t_i=1,\ t_i\ge0\) holds also with rational coefficients.
Indeed keep just the strictly positive variables of a real solution.
The rational affine equations on them have a rational point and rational direction basis by elimination, and rational approximation of the parameters preserves strict positivity.
Clearing denominators and applying the map to \(Z\) would give a sum of positive elements equal to zero.
Now the point \(w\) in the compact convex hull closest to zero has
\(\langle w,u_i\rangle\ge\|w\|^2>0\), by examining the segment from \(w\) to \(u_i\).
Approximate this functional by a rational one with the same strict signs.
Integer characters of \(A'\) span the rational dual on this subspace as above.
Clearing denominators proves the assertion.
For an empty list omit this first character.

Follow the chosen character by a well-ordered separating list of integer characters of \(A'\) and compare at the first nonzero coordinate.
This defines an invariant order in which every jump quotient is cyclic.
Indeed positive elements with the same first coordinate position bound one another by integer multiples and every element starting later is infinitesimal relative to them.
The first coordinate at that position gives the jump map into \(\mathbb Z\).
Order \(B'\) first by \(Q\), then by this order on its central kernel.
This is a bi-order and \(A'\) is convex.
Every jump below or up to \(A'\) has cyclic quotient, and every higher jump comes from \(Q\) by the correspondence between convex subgroups containing \(A'\) and convex subgroups of \(Q\).
The chosen lifts preserve all prescribed signs, since the nonidentity images in \(Q\) already determine their signs.

### Pullback

Given a tuple \((g_i)\) and a finite word list in \(G\), use the preceding construction on their images in \(B\), obtaining lifts \(b_i'\in B'\).
Use the group
\[
              G'=\{(g,b')\in G\times B':\pi(g)=\eta(b')\}
\]
with projection onto \(B'\), whose kernel is \(K\times\{1\}\).
Lift the tuple by \(g_i\mapsto(g_i,b_i')\).
The quotient signs agree on the list.
For each listed word that is trivial in \(G\), its quotient word was made trivial in \(B'\), so the word is trivial on the lifted tuple.
Conversely projection to \(G\) preserves the tuple.
Thus both tests of [C630](Yin_C_A0630_v1.md#passage-through-finite-tables) agree.

The extension over \(B'\) satisfies the first inequality of (2) by the [integer character alternative of C568](Yin_C_A0568_v1.md#statement) at every jump.
C630 now gives (2) and the finite extension conclusion in the original order.
The maps \(\eta\) need only preserve the listed signs on the chosen lifts, and the construction of the lifts only imposes the listed equalities.

### A presentation criterion

Write \(Q=F/R\) for any presentation with \(F\) free.
A sufficient condition for (1) for every central extension by a torsion-free \(Z\) is that
\[
                        (R/[F,R])/\operatorname{torsion}             \tag{3}
\]
have its points separated by integer characters.
Indeed choose arbitrary lifts of the free generators in \(B\), giving a homomorphism \(h:F\to B\).
Then \(h(R)\le Z\), so \(h([F,R])=1\) and its restriction to \(R\) factors through (3) by torsion-freeness.
The kernel \(R/[F,R]\) of \(F/[F,R]\to Q\) is central.
For a section \(s:Q\to F\) with \(s(1)=1\) project \(s(x)s(y)s(xy)^{-1}\) into (3).
This is a normalized cocycle by associativity modulo \([F,R]\), and the induced map to \(Z\) gives the cocycle for the section \(hs\).
Thus (1) holds.

In particular any finite presentation suffices for (3), since modulo \([F,R]\) the finitely many defining relators generate \(R/[F,R]\) as an abelian group.
Its torsion-free quotient has finite rational rank and is finitely generated, so rational linear functionals separate points and can be rescaled to be integer-valued on all generators.
Here the hypothesis on jump quotients of \(Q\) is still needed for the application of (2).

### Lifting the pairing in C630

Use \(B,Z,F,T,M,X,Y,l\) from [C630](Yin_C_A0630_v1.md#an-ordered-abelian-group-on-which-a-fixed-element-disappears).
In particular \(F\) here denotes the free group of rank two in that construction.
The ordered quotient by \(Z\) is
\[
                 Q=(X\oplus Y)\rtimes\big(M\rtimes(F\times T)\big).
\]
Its jumps have cyclic quotients.
For clarity, the inherited comparisons in order of priority are the Magnus order on \(F\), the exponent and then base coordinates of \(T\), the first differing integer in the ordered sequence of pairs of series in \(M\), and then the first differing coordinates of \(X\) and \(Y\) successively.
The sequence position, component and series degree specify the position of that integer in \(M\).
The supports have a first position whenever the element is nonzero and the coefficients are integers by the geometric series of C630.
Within each abelian layer the coefficient at the first nonzero position adds on the subgroup vanishing at all earlier positions.
Two positive elements starting at that position bound one another by integer multiples while elements starting later are infinitesimal relative to them.
The [Magnus comparison in C624](Yin_C_A0624_v1.md#a-free-group-in-the-normalizer) gives the same conclusion for \(F\).
The successive kernels are convex, so these exhaust the jumps.

Take \(A\) free abelian on \(p_n\), \(n\in\mathbb Z\), with \(\theta(p_n)=2^n\in Z\).
Replace the pairing of [C630 (5)](Yin_C_A0630_v1.md#the-central-extension-and-the-failed-test) by the bilinear pairing prescribed on the bases by
\[
                            \omega_A(x_a,y_b)=p_{l(a-b)} .
\]
It is invariant under the simultaneous translations by \(M\) and the simultaneous action of \(F\times T\), since the index \(l(a-b)\) is unchanged.
The product in C630 (5) with this pairing is therefore associative and carries the same semidirect action, fixing \(A\).
Its quotient by \(A\) is \(Q\).
Sending its central coordinates by \(\theta\) and keeping all others unchanged gives a homomorphism onto \(B\).
Taking the sections with central coordinates zero gives (1) for the corresponding cocycles.
The coordinate maps separate points of \(A\), so (2) follows for all the claimed extensions over this \(B\).
Unlike the particular finite tables of C630, the pullbacks do not require an approximation of the action of \(B\) on \(K\).

## Current assessment

[Selected decision](#decision-reviewed-central-covers)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-14T17:10 |
| status | open |
| reason | A lift of the central cocycle allows one to impose only the finite central relations in a test. Integer characters still separate points after saturating those relations, and pullback keeps the original abelian kernel. The proof awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Lifted central cocycle criterion, estimates (2) for arbitrary extensions over the base, finite extensions, presentation criterion and the base of C630. |
| argument | [Argument](#argument) | Whole proof including saturation, simultaneous strict signs, pullback, presentation (3), the jump calculation and the lift of the pairing. |
| dependency | [C630](Yin_C_A0630_v1.md#passage-through-finite-tables) | Finite table transfer, the ordered module, the pairing, its invariance and the specific group in (3) there. |
| dependency | [C568](Yin_C_A0568_v1.md#statement) | First coefficient bound at integer-separated jumps, with arbitrary action and twisting. |
| dependency | [C567](Yin_C_A0567_v1.md#statement) | Series conventions and residue ranks. |
| dependency | [C624](Yin_C_A0624_v1.md#a-free-group-in-the-normalizer) | The jumps of the Magnus order in the application. |

### Decision reviewed-central-covers

| Field | Value |
| --- | --- |
| date | 2026-12-14T17:18 |
| status | proved |
| reason | After imposing the finitely many central relations the quotient still admits separating integer characters. The lifted words preserve the required signs and the pullback preserves the kernel. The pairing of C630 lifts by keeping a distinct basis vector for each integer index. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Lifted central cocycle criterion, estimates (2) for arbitrary extensions over the base, finite extensions, presentation criterion and the base of C630. |
| argument | [Argument](#argument) | Whole proof including saturation, simultaneous strict signs, pullback, presentation (3), the jump calculation and the lift of the pairing. |
| dependency | [C630](Yin_C_A0630_v1.md#passage-through-finite-tables) | Finite table transfer, the ordered module, the pairing, its invariance and the specific group in (3) there. |
| dependency | [C568](Yin_C_A0568_v1.md#statement) | First coefficient bound at integer-separated jumps, with arbitrary action and twisting. |
| dependency | [C567](Yin_C_A0567_v1.md#statement) | Series conventions and residue ranks. |
| dependency | [C624](Yin_C_A0624_v1.md#a-free-group-in-the-normalizer) | The jumps of the Magnus order in the application. |
| support | [BL00, UCF copy](../audits/literature/BL00/readme.md#yin) | Gordan's theorem, §2.2, Theorem 2.2.1, p. 30, for attribution of real separation proved directly here, as checked in [R582](../audits/reviews/Yin_R_A0582_v1.md#sources-and-limits). |
| review | [Independent finding R582](../audits/reviews/Yin_R_A0582_v1.md#finding) | Whole proof of (1)–(3), including saturation, simultaneous strict signs, the new order, pullback, presentation, extension bounds and pairing of C630. |

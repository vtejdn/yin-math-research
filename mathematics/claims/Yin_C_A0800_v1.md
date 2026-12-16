---
author: Yin
---

# Products of three character projections at the full torsion order

A counterexample to [A0005](../tasks/Yin_T_A0005_v1.md#contract) could consist of a single zero product with two prescribed nonzero subproducts.
The zero product can be tested on finitely many group elements, without estimating the spectrum of an infinite operator.
We exclude this particular mechanism when the middle subgroup has prime order or order four and realizes the full torsion denominator.
The order four argument gives a lower rank bound for the product of two projections without a third factor.

A strategic investigation for Yin on 16 December 2026 UTC proposed this test in the search for a small kernel as in [C779](Yin_C_A0779_v1.md#decision-reviewed-corner-transfer).
It uses one-dimensional characters of ordinary finite subgroups.
The subgroups need not be normal or cyclic.

## Statement

Let \(G\) be a discrete group with finite
\[
            f=\ell(G)=\operatorname{lcm}\{|L|:L\le G,\ |L|<\infty\}.
\]
Use left convolution on \(\ell^2(G)\), with trace \(\tau\) at the identity and rank the trace of the range projection.
For a finite subgroup \(L\) and a homomorphism \(\chi:L\to\mathbb T\), use
\[
                 e_{L,\chi}=\frac{1}{|L|}\sum_{g\in L}\overline{\chi(g)}g.
\]
Take three such projections \(P,Q,R\) for subgroups \(H,F,K\), respectively, with \(|F|=f\).
Write \(\chi_H,\chi_F,\chi_K\) for the three characters.
Assume \(PQ\ne0\) and \(QR\ne0\).
This means exactly that the characters agree on each of the two adjacent intersections.
Write
\[
       h=|H|,\qquad c=|H\cap F|,\qquad
       a=h/c,\quad b=f/c,\quad t=[K:K\cap F].
\]
In the simple bipartite graph with vertices the right cosets \(Hg,Fg\) on the two sides, join two vertices if they meet.
The degrees are \(a,b\), respectively.
The graph for \(K,F\) is defined in the same way.

1. If \(PQR=0\), then
   \[
     0<\operatorname{rk}(QR)
        \le \dim_G\ker(QPQ+1-Q)
        =\frac1f-\operatorname{rk}(PQ)<\frac1f .                    \tag{1}
   \]
   Hence such a triple disproves the conjecture by a scalar positive group-ring element.
   If \(b\ge t\), the graph for \(H,F\) must have a four-cycle.
   One may always arrange \(b\ge t\) by interchanging the outside projections if necessary.
   If all three characters have \(p\)-power order for a common prime \(p\), vanishing requires
   \[
                           [H:H\cap F]>p,\qquad [K:K\cap F]>p.      \tag{2}
   \]
   Thus no such triple vanishes for \(f\) prime.
   For \(f=p^j\), (2) applies to every choice of the characters.

2. If the graph for \(H,F\) has no four-cycle, then
   \[
        \operatorname{rk}(PQ)\ \ge\ \frac{b}{f(a+b-1)}
                                      \ >\ \frac{1}{2f}.            \tag{3}
   \]
   For any \(y=Qy\) supported on \(s\le b\) right cosets of \(F\),
   \[
                         \|Py\|^2\ge\frac{b+1-s}{ab}\|y\|^2.        \tag{4}
   \]
   When \(a\le2\) one has \(\operatorname{rk}(PQ)=1/f\), even with four-cycles.

3. For \(f=4\) one always has
   \[
        \operatorname{rk}(PQ)\ge1/7,\qquad
        \|Py\|^2\ge16^{-4}\|y\|^2
        \quad\text{if }Qy=y\text{ on at most four }F\text{-cosets}. \tag{5}
   \]
   Here the condition on \(y\) means that \(y=Qy\) and its support lies on at most four right cosets.
   In particular \(PQR\ne0\).
   With a four-cycle the rank is exactly \(1/4\).
   If \(h=f=4\), the graph has no four-cycle and \(H\cap gFg^{-1}=1\) for every \(g\in G\), then the bound \(1/7\) improves to \(113/784\).

Neither (3) nor (5) asserts the full predicted rank in the absence of four-cycles.

## Coset equations

On each right coset \(Lg\) the projection \(e_{L,\chi}\) has range spanned by the unit vector
\[
            |L|^{-1/2}\sum_{u\in L}\overline{\chi(u)}\delta_{ug}.
\]
This follows by multiplication in the finite group, and gives trace \(1/|L|\).
On a nonempty intersection of two such cosets choose the same representative for both vectors.
The inner product is zero for incompatible characters by summation over the intersection subgroup.
Otherwise for the pair \(H,F\) it has modulus \(c/\sqrt{hf}=1/\sqrt{ab}\).
Changing representatives multiplies each vector by a character value.
This proves the test for nonzero adjacent products.

Write \(T=QPQ=(PQ)^*PQ\).
The kernel of \(T+1-Q\) is the intersection of the range of \(Q\) with the kernel of \(P\), by the positive block decomposition.
It contains the range of \(QR\) if \(PQR=0\).
The support of \(T\) has trace equal to the rank of \(PQ\) by polar decomposition, proving (1).

The unit vectors on the \(F\)-cosets form the coordinate basis of the range of \(Q\).
For \(y=Qy\) in these coordinates, \(Py=0\) says that at each \(H\)-vertex the sum of neighboring coefficients weighted by the corresponding inner products vanishes.
If \(a=1\), each such equation kills its single input.
If \(a=2\), the two inputs must have equal absolute values.
Each connected component then has infinitely many \(F\)-vertices.
Indeed its union of group elements is a right coset of \(\langle H,F\rangle\), and this subgroup contains \(F\) properly since \(a>1\), and a finite subgroup containing \(F\) cannot be larger than \(f\).
Thus square summability forces every coefficient to vanish.
This proves full rank for \(a\le2\).

For \(y=QR\delta_1\) the nonzero coefficients occur on precisely the \(t\) vertices
\[
                         \mathcal S=\{Fk:k\in K\}.
\]
They are inner products of the \(K\)-coset unit vector at \(K\) with the corresponding \(F\)-coset unit vectors, times \(1/\sqrt{|K|}\).
They have the same nonzero modulus by compatibility.
If the three characters have \(p\)-power order, the terms of each equation are a common positive constant times roots of unity of \(p\)-power order, for all contributing vertices.
The number of terms in a zero sum of such roots is divisible by \(p\), the prime-power case of [Lam and Leung, Main Theorem](../literature/pdf/LL00--arxiv-v1.pdf#page=2).
Indeed the ring generated over the integers by all the roots in a given sum is a nonzero finitely generated torsion-free abelian group additively, since products are in one finite cyclic group.
Its quotient by \(p\) is nonzero.
In a residue field of that quotient all these roots are one, proving the divisibility.
This is the reduction used also in [C592](Yin_C_A0592_v1.md#finite-character-values-and-division).

Consequently if \(a\le p\), each vertex meeting the support must meet it in all \(p=a\) neighbors, or vanishing is impossible there.
In the former case the support propagates to an infinite component as above, a contradiction.
Applying the same argument to \(RQP\) proves (2).

More generally, for \(X\in\mathcal S\) and \(Y\in\mathcal S\setminus\{X\}\), write \(m_Y\) for the number of common \(H\)-neighbors of \(X,Y\).
Each of the \(b\) equations meeting \(X\) needs at least one further input and in the prime-power case at least \(p-1\) others.
Thus
\[
        \sum_{Y\in\mathcal S\setminus\{X\}}m_Y\ge b
           \quad\text{and in the latter case at least }b(p-1).
\]
If \(b\ge t\) some \(m_Y\ge2\).
Choose the side with the smaller intersection with \(F\) as \(H\) to obtain \(b\ge t\), since \(|K|\le f\).
This proves the four-cycle necessity.

## A rank estimate from two moments

Let \(v=\sqrt f Q\delta_1\) be the unit vector on \(F\).
Since \(T=QTQ\),
\[
               f\tau(T)=\langle Tv,v\rangle=1/a,
          \qquad f\tau(T^2)=\|Tv\|^2 .
\]
In the absence of four-cycles, \(Tv\) has, apart from its entry \(1/a\), exactly \(b(a-1)\) entries of modulus \(1/(ab)\).
These are the other endpoints of paths of length two from \(F\), all distinct by hypothesis.
It follows that
\[
            f\tau(T^2)=\frac{a+b-1}{a^2 b}.
\]
Cauchy–Schwarz on the support of \(T\) gives (3) since \(a\le b\).
On the chosen \(s\) columns the Gram matrix of the \(P\)-images has diagonal \(1/a\) and off-diagonal entries of modulus at most \(1/(ab)\).
Bounding each mixed term by the sum of two squares times this last constant gives (4).

## Four-cycles at order four

Suppose \(f=4\).
Since \(h\) divides four, it remains to analyze \(h=4\) and \(H\cap F=1\).
If there is no four-cycle, (3) gives \(1/7\).
Otherwise choose successively the four group elements at the intersections along a four-cycle.
Taking the successive left multipliers around the cycle in product order gives
\[
              a_1 b_1 a_2 b_2=1,
            \qquad a_i\in H\setminus\{1\},\quad b_i\in F\setminus\{1\}.
                                                                    \tag{6}
\]
They are nonidentity since the adjacent intersections are distinct.
Both groups are abelian, either cyclic of order four or Klein four.
No nonidentity element of either can normalize the other.
Otherwise their generated subgroup with the normalized group would be finite of order greater than four.

### A factorization through another group of order four

A pair \(a_1,a_2\) failing to generate \(H\) consists of one repeated involution.
The same holds in \(F\).
If just one pair fails to generate, its involution conjugates the other two elements to one another's inverses by (6), contradicting the normalizer restriction.

If both pairs fail to generate, the two repeated involutions commute by (6).
They generate a Klein four group \(L\), with a character prescribed by the two original character values on them.
Write \(S\) for its character projection.
It is the product of the two projections on the cyclic subgroups of those involutions, in that order, so \(PSQ=PQ\).
Both \(PS\) and \(SQ\) have rank \(1/4\) by the index two case already proved, since \(H\cap L\) and \(L\cap F\) have order two.
Thus \(PS\) is injective on the range of \(S\) and \(SQ\) on the range of \(Q\), by faithfulness of the trace.
It follows that \(PQ\) has rank \(1/4\).

### Pairs generating both subgroups

In each remaining case we derive a contradiction or show that \(J=\langle H,F\rangle\) is virtually abelian.
In the latter event [C456 (3)](Yin_C_A0456_v1.md#ranks-over-an-elementary-amenable-quotient), with trivial kernel, elementary amenable quotient \(J\) and denominator four, gives the required rank \(1/4\).
In fact the finite subgroups have orders dividing four, and their ranks are ordinary regular matrix ranks divided by the subgroup order.
The nonzero operator has rank at most \(1/4\), and inclusion in \(G\) preserves its rank by right cosets.

Write \(a,b,c,d\) temporarily for the four letters in (6), so \(abcd=1\).
We may interchange the two factors by rotating this relation.

* If both are Klein four, \(a=dcb=bcd\) by inversion.
  Thus \(bd\ne1\) commutes with \(c\) and hence also with \(a\), contradicting the normalizer restriction.
* If \(H\) is cyclic and \(F\) is Klein four, \(d=abc\) and \(d^2=1\) give \(b(ca)b=(ca)^{-1}\).
  If just one of \(a,c\) generates \(H\), then \(ca\) generates and \(b\) normalizes \(H\).
  Otherwise both are generators.
  For \(c=a\), the element \(a^2\) commutes with \(b\) and also with \(d=aba\), which is impossible.
  For \(c=a^{-1}\), put \(u_i=a^i b a^{-i}\), with indices modulo four.
  Since \(u_0=b,\ u_1=d\), all consecutive pairs commute.
  The group generated by \(u_0,u_2\) commutes with the one generated by \(u_1,u_3\).
  Each has a cyclic subgroup of index at most two, generated by the product of its two involutions.
  Hence their product is virtually abelian and is normal in \(J\) of index at most four.
* Suppose both are cyclic.
  An inverse pair \(c=a^{-1}\) gives \(aba^{-1}=d^{-1}\), so \(b,d\) have the same order and therefore generate \(F\) individually.
  Again \(a\) normalizes \(F\).
  The other inverse pair is excluded in the same manner.
  Each pair is now a repeated generator or consists of a generator and its square.

  For two repeated generators \((ab)^2=1\).
  Put \(x=ba^{-1}\) and \(x_i=a^i x a^{-i}\), with indices modulo four.
  Then \(1=(ab)^2=x_1x_3\), so \(x_{i+2}=x_i^{-1}\).
  Also \(1=b^4=x_0x_1x_2x_3\), so \(x_0,x_1\) commute.
  The \(x_i\) thus generate an abelian normal subgroup of index at most four.

  With one repeated generator and one mixed pair, rotate to obtain \(aba b^2=1\) with \(a,b\) generators.
  This gives \((ab)^2=b^{-1}\), so \(ab\) commutes with \(b\), again impossible.
  With two mixed pairs one may rotate and if necessary invert to obtain
  \[
                              aba^2b^2=1.
  \]
  Indeed the other order after starting with \(a\) is \(ab^2a^2b=1\), whose inverse rotates to \(a^{-1}b^{-1}a^2b^2=1\).
  Put \(s=ab=b^2a^2\).
  Then \(a^2 s a^2=s^{-1}\).
  Also \(a^{-1}s a^{-1}s=b^2=s a^2\), so \(a^{-1}s a=s a^2s^{-1}a^2=s^2\).
  Conjugating twice gives \(s^4=s^{-1}\).
  Since every finite order divides four this forces \(s=1\), contrary to \(H\cap F=1\).

This proves the rank bound and the four-cycle assertion.

### A bound on finite supports

For \(1\le s\le4\), the compression of \(T\) to any \(s\) coset basis vectors is positive definite.
In the full rank cases this follows by injectivity on the range of \(Q\).
In the remaining case \(a=b=4\) it follows from (4).
Every entry belongs to \((4h)^{-1}\mathbb Z[\mathrm i]\) since the two vectors have coefficients in \(\tfrac12\mathbb Z[\mathrm i]\) and the projection \(P\) has coefficients in \(h^{-1}\mathbb Z[\mathrm i]\).
Its determinant is real and positive, hence at least \((4h)^{-s}\).
The eigenvalues are at most one, so the least eigenvalue is also at least \((4h)^{-s}\ge16^{-4}\).
This proves (5).
It applies to \(QR\delta_1\), which is nonzero and supported on at most four cosets as above.
Alternatively (1) is impossible since \(2/7>1/4\).

### Trivial intersections with all conjugates

For the final estimate let \(h=f=4\) and suppose there are no four-cycles and all conjugate intersections are trivial.
Put
\[
             \kappa=\tau(T^2)/\tau(T)=7/16,\qquad
             A=(PQ)^2-\kappa PQ=PQ(T-\kappa Q).
\]
Expanding the middle two factors of \((PQ)^2\) gives
\[
           A=\frac1{16}\sum_{u\in F\setminus\{1\},\
                              v\in H\setminus\{1\}}
                \overline{\chi_F(u)\chi_H(v)}\,PuvQ.               \tag{7}
\]
Indeed the seven terms with \(u=1\) or \(v=1\) before subtraction give \(7PQ/16\).

Every \(PgQ\) is supported on all sixteen elements of \(HgF\), with coefficients fourth roots of unity divided by sixteen.
This follows from the injective parametrization by \(H\times F\).
On the same double coset these operators are scalar multiples of each other by fourth roots.
There are nine summands in (7), so at least one double coset gets an odd number.
A sum of an odd number of fourth roots cannot vanish, and the modulus of a nonzero Gaussian integer is at least one.
Consequently
\[
                            \|A\|_2^2\ge 16/256^2=4^{-6}.
\]
If \(S\) is the support of \(T\), then
\[
       \|A\|_2^2=\tau(T(T-\kappa S)^2)
               \le\tau((T-\kappa S)^2)
               =\kappa^2\big(\tau(S)-1/7\big)
\]
by the two moments and \(0\le T\le1\).
Thus the lower bound for \(\tau(S)\) is \(1/7+1/784=113/784\).

## Current assessment

[Selected decision](#decision-reviewed-three-projections)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-16T15:43 |
| status | open |
| reason | The coset test, moments, classification of the four-cycle cases and finite bounds await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A scalar obstruction to the rank lattice and restrictions at full torsion order, including prime order and order four. |
| argument | [Cosets](#coset-equations) | Projection supports, propagation for prime-power character orders and necessity of four-cycles. |
| argument | [Moments](#a-rank-estimate-from-two-moments) | Support and finite-column estimates. |
| argument | [Order four](#four-cycles-at-order-four) | Exhaustive alternatives in (6), virtual abelianness, common finite support bound and double coset improvement. |
| dependency | [C456](Yin_C_A0456_v1.md#ranks-over-an-elementary-amenable-quotient) | Formula (3) with trivial kernel, elementary amenable quotient and common denominator four. |
| support | [C592](Yin_C_A0592_v1.md#finite-character-values-and-division) | Reduction of prime-power character values in residue characteristic \(p\), also proved directly here. |
| support | [C779](Yin_C_A0779_v1.md#decision-reviewed-corner-transfer) | The search for a kernel smaller than the first positive lattice value. |

### Decision reviewed-three-projections

| Field | Value |
| --- | --- |
| date | 2026-12-16T15:49 |
| status | proved |
| reason | The coset equations give the necessary number of terms at each vertex. The two moments and the alternatives for order four cover both the case of distinct paths and the case of a four-cycle. I accept the rank bounds and the finite support estimate after independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A scalar obstruction to the rank lattice and restrictions at full torsion order, including prime order and order four. |
| argument | [Cosets](#coset-equations) | Projection supports, propagation for prime-power character orders and necessity of four-cycles. |
| argument | [Moments](#a-rank-estimate-from-two-moments) | Support and finite-column estimates. |
| argument | [Order four](#four-cycles-at-order-four) | Exhaustive alternatives in (6), virtual abelianness, common finite support bound and double coset improvement. |
| dependency | [C456](Yin_C_A0456_v1.md#ranks-over-an-elementary-amenable-quotient) | Formula (3) with trivial kernel, elementary amenable quotient and common denominator four. |
| support | [C592](Yin_C_A0592_v1.md#finite-character-values-and-division) | Reduction of prime-power character values in residue characteristic \(p\), also proved directly here. |
| support | [C779](Yin_C_A0779_v1.md#decision-reviewed-corner-transfer) | The search for a kernel smaller than the first positive lattice value. |
| support | [Lam and Leung](../literature/pdf/LL00--arxiv-v1.pdf#page=2) | Main Theorem on weights of vanishing sums, used for attribution of the prime-power case proved directly, including the parity check for fourth roots. |
| review | [R752](../audits/reviews/Yin_R_A0752_v1.md#finding) | Independent review of the finite character obstruction, all four-cycle cases, the rank constants and the scope of the elementary amenable argument. |

---
author: Yin
---

# Exchanging the two successors of a fixed Gram matrix

For Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S117](../strategies/Yin_S_A0117.md#route), I considered on 2 January 2027 UTC the last action in C3026.
At a fixed height inverse words can give just one image of a central lamp.
The exact Gram equation allows a different comparison.
When the two products have the same middle matrix, the relative change at one end determines that at the other up to two polar factors.
In particular one can compare successive even powers of the element taking the first successor to the second.

## Statement

### A subgroup defined by a relative logarithm

Use the scaled product identity of C2980 v2 (7).
Thus \(\Gamma=\langle a,b\rangle\) acts by automorphisms of a discrete group \(G\), with the induced actions on its regular von Neumann algebra and its affiliated algebra, entrywise on matrices.
Use the summed regular trace \(\mathrm t\) divided by \(k\) as \(\tau\) on \(k\)-square matrices.
Let \(X\) be a bounded positive injective \(k\)-square matrix and
\[
           X=e^d UV^*,\qquad UU^*=aX,\qquad VV^*=bX,\qquad d>0 ,
\]
where \(U,V\) are bounded matrices in the group von Neumann algebra, with \(k\) rows and the same arbitrary finite width.
Put \(A_g=(gX)^{1/2}\), \(g\in\Gamma\), and use the polar decompositions
\[
       U=A_a W_U,\qquad V=A_b W_V,\qquad
       T=W_U W_V^*,\qquad \eta=-\tau\log|T|.
\]
All logarithms of absolute values here count zero.
Write \(\mathscr L^\times\) for the group of affiliated units whose logarithms of absolute values are integrable.
For an affiliated unit \(R\) set
\[
       l(R)=\tau\big|\log |R|\big|,\qquad
       D(g,h)=l(A_g A_h^{-1}),\qquad
       H=\{g:gX=X\},\qquad L=\{g:D(g,e)<\infty\}.
\]
Then \(0\le\eta\le d\), and \(D\) is a left invariant extended pseudometric with
\[
    D(g,h)=0\iff gH=hH,\qquad
    D(g,h)<\infty\iff gL=hL .
\]
In particular \(H\le L\le\Gamma\).
One has
\[
                       aL=bL\quad\Longrightarrow\quad \eta=d.          \tag{1}
\]
This needs no finite logarithm for \(X\).

### The swap on the two orbits

For \(g\in H\) use the ordered pairs \((ga,gb)\) and \((gb,ga)\).
For any two pairs \((i,j),(i',j')\) so obtained,
\[
                 D(j,j')\le D(i,i')+2\eta,\qquad
                 D(i,i')\le D(j,j')+2\eta .                           \tag{2}
\]
There is an \(H\)-equivariant involution on \(HaL/L\cup HbL/L\) sending \(gaL\) to \(gbL\) and conversely.
If \(\eta<d\), it has no fixed point.
For \(\eta=0\) the same holds with \(H\) in place of \(L\) in the coset spaces, preserving the extended distances between all represented points.

In particular put \(c=b a^{-1}\).
If \(cX=X\), then
\[
           D(c^{2n}a,a)\le 2 |n|\eta
                                \qquad(n\in\mathbb Z).               \tag{3}
\]
If also \(c^r(aX)=aX\) for some odd positive integer \(r\), then \(\eta=d\).
For square factors or equal initial projections one has \(\eta=0\).
In those cases \(cX=X\) already forces
\[
                        c^2(aX)=aX,\qquad c(aX)\ne aX .              \tag{4}
\]
Thus no solution with \(\eta=0\) is possible when \(cX=X\) and every finite orbit of \(c\) on \(G\) has odd size.

## Argument

### Relative logarithms

By C2980 v2 (7a), \(\eta\le d\).
The polar factors are coisometries since their final positives are injective.
Consequently \(T\) is a contraction and the estimate means that \(T\in\mathscr L^\times\) with \(l(T)=\eta\).
For square factors the initial projections are also the identity by equality of the traces.
For equal initial projections \(T\) is unitary by multiplication, giving the asserted zero loss in both cases.

For arbitrary affiliated units, \(l\) is invariant under adjoint and inversion by polar decomposition.
Also
\[
                             l(R S)\le l(R)+l(S).
\]
For a finite right side use C1681 with \(X=R,Y=S\) in its notation.
It bounds the trace norm of \(\log|RS|-\log|S|\) by \(l(R)\).
The trace identity there also gives additivity of \(\ell(R)=\tau\log|R|\) on \(\mathscr L^\times\).
Invariance under the action follows by trace preservation.
These properties give the extended pseudometric, the subgroup property and the finite distance criterion.
For the zero criterion, \(l(A_g A_h^{-1})=0\) says this unit is unitary.
Its Gram equation is \(A_h^{-1} A_g^2 A_h^{-1}=I\), equivalent to \(gX=hX\), proving the claim.

We will use
\[
                     \ell(A_g A_h^{-1})=0
                             \qquad\text{if }D(g,h)<\infty .           \tag{5}
\]
In fact C1681 with the right factor \(A_h\) shows that the affiliated difference \(\log A_g-\log A_h\) is integrable with trace exactly this logarithm.
Write \(\theta=g h^{-1}\) acting by trace preserving automorphisms and \(B=\log A_h\).
If \(F=\theta B-B\) is integrable, the averages of its first \(n\) iterates telescope to \((\theta^n B-B)/n\), which tends to zero in measure since both terms have the same fixed law before division.
One may use the sum tail estimate of C1311 to see this.
The averages all have trace \(\tau F\), and their traces tend to zero.
Indeed approximate \(F\) in trace norm within \(\epsilon>0\) by a bounded selfadjoint matrix, using its spectral truncation.
The averaged approximation has the same uniform norm bound and trace norm error at most \(\epsilon\).
On any projection of trace at most \(\delta\), the absolute trace of the original average against the projection is therefore at most \(\epsilon\) plus the uniform bound times \(\delta\).
Apply this on the cut where the absolute average exceeds \(\epsilon\), whose trace tends to zero.
The rest costs at most \(\epsilon\), proving (5).

### The comparison of successors

Suppose \(aL=bL\).
The unit \(A_b A_a^{-1}\) has logarithm zero by (5).
Then
\[
          T A_b A_a^{-1}
             =e^{-d} A_a^{-1} X A_a^{-1}
             =e^{-d}|A_e A_a^{-1}|^2
\]
is in \(\mathscr L^\times\).
Taking the positive square root after scaling shows that \(A_e A_a^{-1}\) is also in this group by polar decomposition.
Now (5) and additivity give \(-\eta=-d\), proving (1).

For each of the ordered pairs in the statement we have
\[
                       e^{-d}X=A_i S_{ij} A_j ,
\]
where \(S_{ij}\) is \(gT\) or its adjoint.
Here the notation selects one representative for each use of the formula.
Comparing two such equalities gives
\[
                   A_j A_{j'}^{-1}
                       = S_{ij}^{-1} A_i^{-1} A_{i'} S_{i'j'} .
\]
The middle two factors together are the adjoint of \(A_{i'} A_i^{-1}\).
Subadditivity proves the first inequality in (2), and reversing both ordered pairs proves the second.
Thus equality of cosets of the first endpoints modulo \(L\) gives equality for the second endpoints, which makes the stated swap well-defined.
It is an involution by the inclusion of both orders, and is equivariant by left multiplication.
A fixed point would give \(aL=bL\), proving the assertion for \(\eta<d\).
At \(\eta=0\) one may instead compare zero distances, giving the claim on cosets modulo \(H\).

If \(c\in H\), compare \((b,a)\) with \((ca,cb)\).
The first endpoints coincide, and \(cb=c^2a\).
This gives (3) at \(n=1\), hence at every integer by left invariance and the triangle inequality.
An odd period \(r\) on \(aX\) gives \(D(b,a)=D(c^{1-r}a,a)<\infty\), proving the next assertion by (1).
At zero loss the distance in (3) vanishes, and \(D(b,a)\) must be infinite since \(d>0\).
This proves (4).
For the last exclusion, a matrix fixed by \(c^2\) has Fourier coefficients constant on its orbits, and these coefficients vanish on infinite orbits by square summability.
On an odd finite cycle, the orbits for \(c\) and \(c^2\) coincide.
On every infinite cycle both orbits for \(c^2\) are infinite.
This proves invariance under \(c\) and contradicts (4).

The local search included the cutoff proof for the polar factors, the relative logarithm with an unbounded right factor, the walk estimates of C2344, related strategies and the literature overviews and contents.
After the daily public ACME directory check I searched for relative determinants of translates, integrable logarithms of multiplicative cocycles and automorphisms of operator geometric means.
I found no direct comparison of these two successor orbits in that search.
The proof uses the existing polar loss bound and the relative trace formula.

## Current assessment

[Selected decision](#decision-reviewed-successor-swap)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-02T07:51 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A subgroup of elements with integrable relative logarithm, the interchange of the two successor orbits under the stabilizer, and the bound for even powers when the inverse images agree. |
| argument | [Argument](#argument) | One-sided trace formula for the relative logarithm, the integrable difference of two translates, cancellation in the two ordered products and the finite-cycle condition. |
| dependency | [C2980 v2](Yin_C_A2980_v2.md#decision-reviewed-coset-count) | Scaled identity with rectangular factors, the polar product and its finite loss bound (7a). |
| dependency | [C1681](Yin_C_A1681_v1.md#decision-reviewed-relative-logarithm) | The trace norm bound for the difference and the integrable relative logarithm identity. |
| dependency | [C1311](Yin_C_A1311_v1.md#decision-reviewed-coset-minimality) | Convergence in measure for the telescoped averages by the sum tail estimate. |
| support | [C2344](Yin_C_A2344_v1.md#decision-reviewed-gram-entropy) | Earlier restrictions on the forward orbit and its entropy. |
| support | [C3026](Yin_C_A3026_v1.md#decision-reviewed-coset-distributions) | The example with a single inverse image at each height. |

### Decision reviewed-successor-swap

| Field | Value |
| --- | --- |
| date | 2027-01-02T07:55 |
| status | proved |
| reason | The relative trace calculation and cancellation of the two successor products give the equivariant exchange and the bound on even powers. The odd-cycle exclusion is explicitly stated for zero polar loss, as checked in R3042. Larger widths can realize full loss. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A subgroup of elements with integrable relative logarithm, the interchange of the two successor orbits under the stabilizer, and the bound for even powers when the inverse images agree. |
| argument | [Argument](#argument) | One-sided trace formula for the relative logarithm, the integrable difference of two translates, cancellation in the two ordered products and the finite-cycle condition. |
| dependency | [C2980 v2](Yin_C_A2980_v2.md#decision-reviewed-coset-count) | Scaled identity with rectangular factors, the polar product and its finite loss bound (7a). |
| dependency | [C1681](Yin_C_A1681_v1.md#decision-reviewed-relative-logarithm) | The trace norm bound for the difference and the integrable relative logarithm identity. |
| dependency | [C1311](Yin_C_A1311_v1.md#decision-reviewed-coset-minimality) | Convergence in measure for the telescoped averages by the sum tail estimate. |
| support | [C2344](Yin_C_A2344_v1.md#decision-reviewed-gram-entropy) | Earlier restrictions on the forward orbit and its entropy. |
| support | [C3026](Yin_C_A3026_v1.md#decision-reviewed-coset-distributions) | The example with a single inverse image at each height. |
| review | [R3042](../audits/reviews/Yin_R_A3042_v1.md#finding) | Independent check of both logarithms, all representative choices, the periodic cases and the scope of the zero-loss exclusion. |

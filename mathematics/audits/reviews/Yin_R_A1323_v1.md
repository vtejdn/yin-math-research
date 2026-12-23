---
author: Yin
---

# Independent review of rotations of cyclic coefficients and the rank denominator

## Finding

At 2026-12-23T06:33 UTC I independently reviewed for Yin the entire statement and argument of [C1367 v1 at its initial decision](../../claims/Yin_C_A1367_v1.md#decision-initial) of 2026-12-23T06:30 UTC.
I worked in a separate agent context outside proof development, with the fixed claim, its mathematical inputs and the review instructions.
I received no proposer discussion, defense or earlier verdict on this claim.
I find the proof valid, including the unchanged sharp denominator at every stage and both assertions about the cyclic field.

### The restriction rank

For \(h\) rows, commutation with \(M_W\) extends to the affiliated entries of \(Y\) and its relative inverse by spectral calculus.
Thus \(Y(qI_k)\) has left support \(T=\operatorname{lp}(Y)(qI_h)\).
With \(H=\operatorname{lp}(X)+T\), the rank in (4) is the limit of the traces of \(I_h-(I_h-H/2)^a\) as positive integers \(a\) tend to infinity.
This follows from \(0\le H\le 2I_h\) and identifies the kernel atom even when the spectrum accumulates at zero.
Every trace in this limit is determined by the mixed moments of bounded entries.
Normal forms give zero subgroup expectation for products of alternating centered group monomials, and separate normality extends this to the two von Neumann algebras.
All conditional moments of \(q\) containing at least one copy of it and otherwise only \(M_W\) coefficients reduce to \(s\) times the ordered coefficient product.
This proves choice independence without any moment assumption on \(X,Y\).

On the auxiliary circle, adjoining the difference of two nested sets adds at most the dimension of \(k\) copies of that difference.
For arbitrary sets the two restricted input modules sum to the module for the union.
After applying \(Y\) and adding the common image of \(X\), their intersection still contains the image for the common part.
The dimension identity therefore gives the stated direction of concavity.
For \(0\le x\le y\le1\) split a set of measure \(y-x\) outside a common part of measure \(x\) into equal halves to obtain the midpoint inequality.
The Lipschitz bound gives continuity and bounds the monotone endpoint slopes in \([0,k]\).

### Both inductions

The cyclic centralizer of a nonidentity ordinary element contains every cyclic subgroup containing that element.
Its generator therefore supplies the maximal edge image, with either sign of the power allowed.
Conjugating back uses only group coefficients.
Adding a cyclic leaf along a new conjugacy class preserves the ordinary incidence condition and leaves \(L\) unchanged.
At \(W\) nonzero powers preserve admissibility, and a height-preserving inclusion carrying \(t\) to \(t\) preserves the abelianization equality.
Each new ordinary copy has only one edge, and repeated images at the other end are permitted.
The presentations give the asserted amalgams even for \(P=W\).
In particular all old allowed elements and all elements allowed in each separate new ordinary vertex remain allowed, so the inclusions carry the entire stage \(j\) into stage \(j\).

In (6) every copy coordinate occurs only in its defining equation and one multiplication.
Consequently the chosen generator and its adjoint occur only in \(Y\), whose entries lie in \(U_W\).
Recursive substitution gives the inverse to projection on the old kernel.
Summed matrix trace gives exactly one extra unit of rank per auxiliary coordinate.
The unrotated case uses one new leaf.
For either rotated restriction, the added entries belong to stage \(j\), so the count of specified generators strictly decreases even though the tree grows.
C399 v4 (8) at the identity applies to the whole generating \(*\)-ring, expressing support traces after regular closure as differences of nullities before closure.

### Finite groups and the two restrictions

The order \(l=m|b|\) is prime to \(p\), so the \(l\) distinct roots of \(z^l-1\) in a splitting field form a cyclic group of order \(l\).
Indeed a finite multiplicative subgroup of exponent \(r\) contains an element of order \(r\) by combining elements of the maximal prime power orders, and \(z^r-1\) bounds the group order by \(r\).
For either sign of \(b\), \(\gamma^b\) has order \(m\).
A character fixed by a smaller positive power would be trivial on the image of the corresponding scalar difference, which is all of \(V\).
For successive character projections \(P_{a+1}=uP_a u^*\), the factor of \(vuv^*\) on \(uP_a\) is \(\omega^{a+1}\overline{\omega^a}=\omega\), also across the end of the orbit.

For the second restriction the disjoint transposition in even order preserves the desired eigenvector on the cycle, including when \(m=2\), and makes \(c\) even.
Thus \(uc\) has the requisite abelianization class.
I checked the normalization directly in the standard representation \(\rho\).
For a unit \(\omega\)-eigenvector \(\xi\), the average of \(\rho(g)\xi\xi^*\rho(g)^*\) over \(D\) is \(I_d/d\) by irreducibility and trace.
It follows by convolution that
\[
 \frac{d}{|D|}\sum_{g\in D}\xi^*\rho(g^{-1})\xi\,g
\]
is a selfadjoint projection with left \(c\)-eigenvalue \(\omega\) and identity coefficient \(d/|D|\).
It also commutes with \(c\).
Both restrictions use common reducing projections, so their identities for measurable functions follow even for unbounded functions.
Only identity coefficients on \(V\times D\) survive the subgroup expectation, giving the increment \(d/(n|D|)\).
The enlarged finite kernels have sizes \(|F|n\) and \(|F|n|D|\), so the respective least common multiples divide \(Ln\) and \(Ln|D|\).

### Endpoint and field

The matrix pair and the original \(P,W\) are fixed before choosing the finite groups.
For each fixed \(D\), the arguments of (5) use distances \(1/n\) and \((1-d/|D|)/n\) from one, so multiplication by \(Ln|D|\) sends both remainders to zero.
The integer differences thus converge to \(Ld\beta\).
Subtracting for consecutive \(d\) yields \(L\beta\in\mathbb Z\).
By (7), \(Q^iLr(1)\) differs from an integer by \(L\beta+o(1)\).
For each admissible prime the same \(Q\) works at every \(i\), so the nearest-integer errors tend to zero and eventually satisfy exact multiplication by \(Q>1\).
They must then vanish, placing \(Lr(1)\) in \(\mathbb Z[1/p]\).
The intersection of these rings for two distinct primes is \(\mathbb Z\).

Every finite matrix occurs at a finite stage.
The gap \(1/L\) gives rank closedness, and the subgroup averages force every common denominator to be divisible by all the kernel orders.
For \(L=1\) both supports of a nonzero scalar are the identity.
On the cyclic vertex the two inclusions between the field and the union of function sets use (1) and the primitive generator itself.
All nonzero powers preserve Haar measure, so the substitutions respect null sets.
The same finite-stage test at a primitive \(a\) and insertion with \(\omega=1\) give both directions of (3).

### Source scope

I found the source identifications adequate for the uses above.
After forming my findings I checked the applicable dependency reviews [R1322](Yin_R_A1322_v1.md#finding), [R341 v4](Yin_R_A0341_v4.md#regular-graph-filtrations), [R340](Yin_R_A0340_v1.md#whole-finding) and [R304 v5](Yin_R_A0304_v5.md#general-prime-finding).
I accept the base denominator of C1366 and the indicated interfaces, using the recorded inspections of JMN08 v3 p. 3 in L99, DW13 v3 pp. 23 and 25 in [C377 v4](../../claims/Yin_C_A0377_v4.md#tail-preservation-of-every-finite-reduced-loop), and [JZ19 §§3–4](../literature/JZ19/Yin_U001.md#regular-closure-definitions).
I did not re-audit the underlying external proofs or the assembly argument behind the base denominator.
This finding concerns C1367 v1 alone.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1367_v1.md#statement) | All specified trees and stages, allowed coefficients, sharp rank denominator, rank closure, division and the cyclic field including (3). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1367_v1.md#argument) | Whole argument from (4) through (8), both inductions, both finite group constructions, endpoint arithmetic and field conclusions. |
| [Finding](#finding) | [C1366](../../claims/Yin_C_A1366_v1.md#decision-reviewed-edge-boundary) | Tree and incidence hypotheses, admissibility and sharp stage-zero rank denominator. |
| [Finding](#finding) | [C399 v4](../../claims/Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) | Affiliated dimensions and (8) for the actual regular closure of a unital star subring. |
| [Finding](#finding) | [C398](../../claims/Yin_C_A0398_v1.md#factoring-a-matrix-across-a-cut) | Subgroup inclusion, matrix supports and amalgamated freeness at one tree cut. |
| [Finding](#finding) | [L99](../../ledger/Yin_L_A0099_v1.md#the-orbits-of-the-two-cyclic-subgroups) | Cyclic centralizers for nonidentity elements in torsion-free hyperbolic groups. |
| [Finding](#finding) | [C377 v5](../../claims/Yin_C_A0377_v5.md#the-algebraic-finite-graph-interfaces-and-their-applicability) | Normal forms and vertex injections for the enlarged groups. |

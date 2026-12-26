---
author: Yin
---

# Moving the smallest supporting subgroup in the periodic product

On 26 December 2026 UTC a delegated researcher for Yin constructed the three-letter extension, computed the intersections and recovered an integral numerator for [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
I checked that calculation and added the least coset and a reduction of the original numerator to one orbit of length at most two.
The calculation is conditional on the existence of an exact solution of the periodic equation.

## Statement

Let \(\Gamma\) be torsion-free with group automorphisms \(\alpha^2=\beta^3=\mathrm{id}\).
Use left convolution, the canonical tracial state and the affiliated algebra \(U_G=L^0(\mathcal N(G))\) for each group \(G\).
Suppose \(0\ne u\in\mathbb Z\Gamma\) acts injectively and satisfies the [periodic product condition of C1922](Yin_C_A1922_v1.md#a-finite-sufficient-condition-over-a-torsion-free-group)
\[
       X=\alpha(u)^{-1}u,\qquad \beta^2(X)\beta(X)X=8 .                 \tag{1}
\]
For an affiliated unit \(Y\), write \(H(Y)\) for the smallest subgroup over which \(Y\) is affiliated.
The assertion that \(H(X)=\beta H(X)\) for every such input over all torsion-free groups is equivalent to nonexistence of any input satisfying (1).
In fact any solution would give another with three pairwise noncommensurate smallest supporting subgroups and trivial triple intersection.
Under [A0001](../tasks/Yin_T_A0001_v1.md#contract) the new solution can also have its integral numerator in its smallest supporting subgroup.

For the original \(X\), let \(S\) be the Fourier support of \(T=X(1+X^*X)^{-1/2}\).
Fix \(s_0\in S\) and put
\[
           A=\langle SS^{-1}\rangle,\qquad B=\langle S^{-1}S\rangle .
\]
Then \(s_0 B=A s_0\) is the smallest coset carrying \(X\).
The action of \(\alpha\) takes this coset to its inverse.
There is a positive affiliated unit \(Q\) with
\[
                  XQX^*=4\beta(Q),\qquad Q\in U_{B\cap\beta^2 A}.     \tag{2}
\]
At least one logarithmic part of \(Q\) has infinite trace.
In particular \(B\cap\beta^2 A\) is infinite.
The three-letter extension preserves any width in the factorization of C1922 (4).
Under A0001 on this class, \(B\) is finitely generated and the original numerator can be restricted to any one occupied orbit of the involution \(gB\mapsto\alpha(g)s_0B\).
The restricted numerator gives the identical \(X\).

## Argument

### The least coset

For any affiliated unit \(X\), the criterion for \(X\in gU_L\) is \(S\subseteq gL\).
In fact the bounded transform commutes with two-sided unitary translations, the subgroup test for the bounded transform is Fourier restriction, and the inverse formula is \(X=T(1-T^*T)^{-1/2}\).
Here \(1-T^*T=(1+X^*X)^{-1}\) has zero kernel.
Thus \(s_0 B=A s_0\) is a carrying coset since \(S\subseteq s_0B\) and \(s_0 B s_0^{-1}=A\), and every carrying coset contains it.
Taking inverses carries the least coset to its inverse, since \(X=g x\) for \(x\in U_L^\times\) gives \(X^{-1}=x^{-1}g^{-1}\) and inversion reverses this implication.
This proves the assertion about \(\alpha\).
In particular \(\alpha(B)=A\) and \(\alpha(s_0)s_0\in B\), so the map on cosets in the statement is well-defined and is an involution.

Under A0001 write \(X=s_0 R\) with \(R\in U_B^\times\) and separate
\[
                            \alpha(u)s_0 R=u
\]
on the distinct left cosets of \(B\).
This is legitimate by [C373 v3](Yin_C_A0373_v3.md#the-noncommutative-cutoff-gives-the-induced-module-embeddings), or by right multiplication by \((1+R^*R)^{-1/2}\) and Fourier orthogonality.
Since \(\alpha(u)s_0\) is obtained from the terms of \(u\) by the displayed permutation of cosets, restricting \(u\) to one occupied orbit preserves the equality.
The restricted numerator is nonzero and acts injectively by scalar integrality and faithfulness, as does its image under \(\alpha\).
This proves the orbit reduction.
On any single occupied coset the coefficient equation is \(d R=f\) with \(d,f\) nonzero in \(\mathbb Z B\).
Here \(d\) is an affiliated unit by the same rank property.
If \(E=\operatorname{supp}d\cup\operatorname{supp}f\), left translating both by the inverse of any one member of \(E\) gives \(R\in U_{\langle E^{-1}E\rangle}\).
Minimality of \(s_0B\) forces \(B=\langle E^{-1}E\rangle\).

### Three new letters

Pass to \(\widetilde\Gamma=\Gamma*F(a,b,c)\), torsion-free since every cyclically reduced word of syllable length at least two has powers of unbounded length and the factors are torsion-free.
Extend \(\alpha\) by exchanging \(a,b\) and fixing \(c\), and extend \(\beta\) by the cycle \(a\mapsto b\mapsto c\mapsto a\).
The orders still divide two and three, respectively.
The [actual subgroup inclusions of C373 v3](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) preserve the inverse in (1).
Thus \(w=ua\) acts injectively and
\[
 \begin{aligned}
 Y&=\alpha(w)^{-1}w=b^{-1}Xa,\\
 \beta^2(Y)\beta(Y)Y
  &=(a^{-1}\beta^2(X)c)(c^{-1}\beta(X)b)(b^{-1}Xa)=8 .
 \end{aligned}
\]
We have \(\alpha(Y)=Y^{-1}\), hence \(\alpha H(Y)=H(Y)\) by inverse closure in the affiliated algebra.
For the three-row matrix in [C1922 (4)](Yin_C_A1922_v1.md#a-finite-sufficient-condition-over-a-torsion-free-group) one has
\[
                  C(w)=C(u)\operatorname{diag}(a,b,c)
\]
because \(\beta^i\alpha(a)=\beta^{i+1}(a)\).
Any factorization of \(C(u)^{\oplus s}\) therefore passes to \(C(w)^{\oplus s}\) at the same width.

### Exact intersections

The bounded transform of \(Y\) is \(b^{-1}Ta\) by unitary conjugation of the modulus.
Consequently
\[
       H=H(Y)=\langle b^{-1}S a\rangle .
\]
The projection killing \(\Gamma\) maps \(H\) onto \(\langle b^{-1}a\rangle\) and its two translates onto \(\langle c^{-1}b\rangle,\langle a^{-1}c\rangle\).
These infinite cyclic groups have pairwise trivial intersection by reduced words.
Hence \(H,\beta H,\beta^2H\) meet pairwise in infinite index on both sides.

Set \(z=b^{-1}s_0a\).
Taking differences with \(z\) on the right or left gives
\[
       H=(b^{-1}A b)*\langle z\rangle
         =(a^{-1}B a)*\langle z\rangle .                              \tag{3}
\]
Indeed replacing \(a\) by \(z\) while fixing \(\Gamma,b,c\) is a free change of generators since \(a=s_0^{-1} b z\).
Likewise replacing \(b\) by \(z\) while fixing \(\Gamma,a,c\) is invertible since \(b=s_0 a z^{-1}\).
In particular \(H\cap(\Gamma*\langle b\rangle)=b^{-1}A b\) and \(H\cap(\Gamma*\langle a\rangle)=a^{-1}B a\).

By the original reduced words the subgroups \(\Gamma*F(a,b)\) and \(\Gamma*F(b,c)\) intersect in \(\Gamma*\langle b\rangle\).
Applying (3) to \(H\) and \(\beta H\), then translating by \(\beta^2\), gives
\[
 \begin{aligned}
    K=H\cap\beta H &= b^{-1}(A\cap\beta B)b,\\
    J=H\cap\beta^2H &= a^{-1}(B\cap\beta^2 A)a .
 \end{aligned}
\]
In particular \(J\cap K=\{e\}\) by reduced words.
Both are infinite by [C1926](Yin_C_A1926_v1.md#the-periodic-equations) applied to \(Y\) and \(H\), since \(K=\beta J\).
Neither is normal in \(H\), since conjugating the respective free factor in (3) by \(z\) gives a subgroup meeting that factor trivially.
The two containing factors are themselves conjugate by \(z\) since \(s_0 B s_0^{-1}=A\).
Thus the trivial triple intersection does not separate arbitrary conjugates of the containing factors.

For the original \(X\) this gives a more precise location for the positive unit in C1926.
Indeed take \(P\in U_J\) positive and invertible with \(YPY^*=4\beta(P)\), and let \(Q=aPa^{-1}\).
Since \(\beta(a)=b\), conjugating this equation by \(b\) gives
\[
                 X Q X^*=4\beta(Q),\qquad Q\in U_{B\cap\beta^2 A}.
\]
Here \(A,B\le H(X)\) are computed before adjoining the three letters.
At least one logarithmic integral of \(Q\) diverges since conjugation preserves the spectral law of \(P\).

### An integral numerator on the smallest subgroup

Assume now A0001 on torsion-free groups, so every nonzero scalar group-ring element acts injectively by integrality and faithfulness of the trace.
Group the finite sums \(\alpha(w),w\) on the same list of distinct left cosets \(gH\).
In \(\alpha(w)Y=w\), each coset separately gives \(dY=f\) for the corresponding coefficients \(d,f\in\mathbb ZH\).
Indeed multiply the equation on the right by \((1+Y^*Y)^{-1/2}\) to obtain bounded terms with orthogonal Fourier supports on distinct cosets, then cancel this affiliated unit.
Choose a coset with \(d\ne0\), so \(f\ne0\).
Applying \(\alpha\) gives \(\alpha(f)Y=\alpha(d)\).
For \(t=e\) or \(t=z\), set
\[
             v_t=t f+\alpha(t)\alpha(d)\in\mathbb ZH .
\]
Then \(\alpha(v_t)Y=v_t\).
If \(v_e=0\), then \(v_z=(z-\alpha(z))f\ne0\) since the two group elements project to distinct inverse words and \(f\) acts injectively.
Choose \(v=v_t\ne0\).
It follows that \(Y=\alpha(v)^{-1}v\), still with the very same \(H\).
In fact \(H\) is generated by \(D^{-1}D\) for \(D=\operatorname{supp}v\cup\operatorname{supp}\alpha(v)\).
For any \(g\in D\), common left multiplication of both finite sums by \(g^{-1}\) leaves the ratio unchanged and puts both supports inside \(D^{-1}D\).
Minimality gives one inclusion and \(D\subset H\) gives the other.

The reverse implication in the asserted equivalence is vacuous.
The construction gives no initial solution of (1).
In particular a proof of universal invariance would have to rule out the periodic product itself, even if one first requires the integral numerator to lie in the smallest subgroup under A0001.

## Current assessment

[Selected decision](#decision-reviewed-support-coset)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-26T10:18 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Least coset, exact intersection formula, positive unit, three-letter extension, width and both integral numerator reductions. |
| argument | [Argument](#argument) | Fourier support of bounded transforms, separation into orbits, the free changes of generators, periodic normalization and construction of an integral numerator. |
| dependency | [C1922](Yin_C_A1922_v1.md#decision-reviewed-orbit-products) | Periodic equations, three-row matrix and rank implication for nonzero scalar numerators. |
| dependency | [C1926](Yin_C_A1926_v1.md#decision-reviewed-conditional-product) | Positive congruence on the adjacent intersection, infinite intersection and divergence of a logarithmic part. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#decision-reviewed-subgroup-division-criterion) | Actual inclusions and separation on subgroup cosets. |

### Decision reviewed-support-coset

| Field | Value |
| --- | --- |
| date | 2026-12-26T10:22 |
| status | proved |
| reason | I accept the least coset, exact intersections and the three-letter construction over all torsion-free groups. The width is preserved for the translated numerator. The reductions of numerators and the finite generation conclusion use the stated rank assumption. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Least coset, exact intersection formula, positive unit, three-letter extension, width and both integral numerator reductions. |
| argument | [Argument](#argument) | Fourier support of bounded transforms, separation into orbits, the free changes of generators, periodic normalization and construction of an integral numerator. |
| dependency | [C1922](Yin_C_A1922_v1.md#decision-reviewed-orbit-products) | Periodic equations, three-row matrix and rank implication for nonzero scalar numerators. |
| dependency | [C1926](Yin_C_A1926_v1.md#decision-reviewed-conditional-product) | Positive congruence on the adjacent intersection, infinite intersection and divergence of a logarithmic part. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#decision-reviewed-subgroup-division-criterion) | Actual inclusions and separation on subgroup cosets. |
| review | [R1904](../audits/reviews/Yin_R_A1904_v1.md#finding) | Independent verification of the full statement, action on cosets, free product, restricted numerator, width and analytic scopes. |

---
author: Yin
---
# Indecomposable modules with a two-dimensional top

Can a logarithmic limit give the rank of an indecomposable module at a character, with two generators for the module but too few dimensions for two full chains?
Only one dimension can be missing.
The second case in the statement describes the invariant form and the commuting nilpotent block that give a scalar arc.

I obtained the result for Yin on 22 December 2026 UTC for the comparison of logarithmic precision and algebraic ranks in [A0008](../tasks/Yin_T_A0008_v2.md#contract).
It complements the [equal layers of C1245](Yin_C_A1245_v1.md#layers-of-dimension-at-most-two).
The key is to compare multiplication by the same small scalar on three quotients of systems of linear equations.

## Statement

Let \(A=\mathbb C F_d\) with free generators \(u_1,\ldots,u_d,\ d\ge1\) finite, \(u_i^*=u_i^{-1}\), augmentation ideal \(J\), and \(h_i=(u_i-u_i^{-1})/(2\mathrm i)\).
Let \(M\) be an indecomposable left module of finite dimension \(N\) with
\[
            \dim M/JM=2,\qquad J^q M=0,\qquad J^{q-1}M\ne0,
                            \qquad q\ge2.
\]
Use the normalized module rank \(r_M\), the logarithmic limits \(\mathcal L\) and their closed convex hull \(\mathcal C\) as in [C1244](Yin_C_A1244_v1.md#statement).
These limits use the observations \((1-L^{-1}\log^-s)_+\) on the singular values of all matrices under varying unitary representations in finite tracial von Neumann algebras as \(L\rightarrow\infty\), with summed trace and value zero at \(s=0\).

Then \(r_M\in\mathcal C\) if and only if \(r_M\in\mathcal L\), and this holds exactly in the following cases.

1. \(N=2q\), and [one of the two models of C1245](Yin_C_A1245_v1.md#layers-of-dimension-at-most-two) holds.
   These are multiplication by Hermitian matrix polynomials of size two modulo \(t^q\), or by real scalar polynomials modulo \(t^{2q}\), for all \(h_i\) in common coordinates and with zero constant terms.
2. \(N=2q-1\), and there is a basis in which all \(h_i\) are real polynomials with zero constant terms in a single nilpotent block of size \(N\).

In the second case the condition is equivalently that \(M\) admits an invariant nonsingular Hermitian form and \(\operatorname{End}_A M\) contains a nilpotent block of size \(N\).
Here invariance means \(G(av,w)=G(v,a^* w)\) for \(a\in A\).
Each positive case is realized by a scalar or two-dimensional analytic arc for all large \(L\).
The second case occurs for every \(q\ge3\) if \(d\ge2\).

## Argument

### When a layer can have dimension one

Assume \(r_M\in\mathcal C\).
By [C1244, (1)](Yin_C_A1244_v1.md#necessary-conditions-on-layers-and-on-their-subspaces) we have \(N\le2q\) and the [adjoint symmetry argument there](Yin_C_A1244_v1.md#the-extremal-dimensions-force-translations) gives an invariant nonsingular Hermitian form \(G\).
C1245 deals with equality, so suppose \(N<2q\).
Write \(E=\operatorname{End}_A M\), \(D\) for the ideal of nonunits and \(W_j=J^j M/J^{j+1}M\).
We have \(E/D=\mathbb C\), and
\[
                         \dim J^{q-1}M=1 .
\]
This follows from (1) there and \(J^{q-1}M\ne0\).
Let
\[
                  U=\{v:J^{q-1}v=0\}=(J^{q-1}M)^\perp .
\]
Thus \(JM\subset U\), and \(M/U,\ U/JM\) are simple \(E\)-modules.

Use the [product ring of C1244](Yin_C_A1244_v1.md#passing-to-an-algebra-with-a-variable-scalar), \(z=e^{-L/q},\ y=z^{1/2}\) and its dimension \(d\) on the variable module \(V\).
In this argument equalities and inclusions on that module and its quotients are in dimension.
In particular \(z^q=0,\ \ker z^a=z^{q-a}V\) and \(d(z^a V)=1-a/q\) for \(0\le a\le q\).
Use \(U_j\) for the image of the word row of length \(j\) in \(g_i=u_i-1\), representing \(J^jM\), and \(P\) for the subgroup representing \(U\).
By [C1245, transfer between subquotients](Yin_C_A1245_v1.md#transferring-a-scalar-between-subquotients), all simple \(E\)-subquotients have the same scalar image dimensions, and \(z\) kills each of them.
In particular
\[
                   zV\subset P,\qquad zP\subset U_1,\qquad
                   U_{j+1}\subset zU_j .                             \tag{1}
\]
If \(D W_j=0\), the last inclusion is an equality by the same transfer.
Then
\[
            \frac{\dim W_j}{N}
                 =d(U_j)-d(zU_j)=d(U_j\cap\ker z)\le1/q .             \tag{2}
\]
Thus every such \(W_j\) is one-dimensional, and the same is true of all later layers by C1245.

Suppose now that some \(W_j\) with \(j\le q-2\) has dimension one.
Then \(D W_j=0\), so (2) also applies at \(j+1\), with the same left side.
Consequently
\[
             U_j\cap\ker z=U_{j+1}\cap\ker z\subset zU_j .
\]
On \(U_j/zU_j\) the image and kernel of \(y\) therefore coincide.
Indeed the inverse image of \(zU_j=y^2U_j\) under \(y\) on \(U_j\) is \(yU_j+(U_j\cap\ker y)=yU_j\).
This formula also follows by projecting the equations \(yu=y^2u'\) with both variables in \(U_j\).
By transfer, image equals kernel for \(y\) on each of
\[
                          H=V/P,\qquad W=P/U_1,                     \tag{3}
\]
since \(y^2\) kills each and \(d(yH)=d(yW)=1/(2N)\).

### Comparing two quotients of the top

We claim that
\[
                             z^{3/2}V\subset U_1 .                    \tag{4}
\]
Write \(B=(g_1\ \cdots\ g_d)\).
Use for \(P\) the kernel of the adjoint of the word row of length \(q-1\).
On \(M\) this gives \(U\) by orthogonality.
Each word in the row factors as a first letter times \(z^{q-2}\) times a coefficient of the product ring by [C1244, (8) and its proof](Yin_C_A1244_v1.md#the-extremal-dimensions-force-translations).
Thus \(\ker(z^{q-2}B^*)\subset P\).

Before the ring quotient put \(\Delta=(BB^*)^{1/2}\), \(K=\min(1,z^2/\Delta)\) by functional calculus, with value one at zero.
We have \(\|z^{q-2}B^*K\|\le z^q\) coordinatewise.
Thus \(KV\subset P\), and (1) gives \(zKV\subset U_1\).
Also \(\Delta V=U_1\) by polar decomposition with bounded partial isometries.
The two commuting positive coefficients \(\Delta,zK\) have pointwise maximum at least \(z^{3/2}\), since \(\Delta\le z^{3/2}\) implies \(K\ge z^{1/2}\).
Splitting at that threshold expresses \(z^{3/2}\) as a sum of the two coefficients times bounded multipliers, proving (4).

Set \(F=V/zV,\ B_0=P/zV,\ C=zV/U_1\).
We have \(U_1\subset zV\) by (1), and (4) gives \(yC=0\).
Both \(F\) and \(F/B_0=H\) have kernel equal to image under \(y\), by the scalar formula and (3).
The same follows for \(B_0\).
Indeed the projection of \(yF\) onto \(yH\) is onto, and \(B_0\cap yF=yB_0\) since any vector projecting into \(\ker y\) on \(H\) differs from an element of \(B_0\) by an element of \(yF\).
Equivalently take inverse images of \(\ker y=yH\) in \(F\) and then apply \(y\).
This gives
\[
                         d(B_0/yB_0)=d(B_0)/2 .
\]
On the other hand \(B_0=W/C\), and \(C\subset\ker y|_W=yW\), again by (3).
Thus \(d(B_0/yB_0)=d(W/yW)=d(W)/2\).
It follows that \(d(C)=0\), whereas
\[
                          d(C)=2/N-1/q>0 .
\]
This contradiction excludes the earlier one-dimensional layer.

### The odd-dimensional chain

Now \(\dim W_i\ge2\) for every \(0\le i<q-1\).
Since \(N<2q\), these dimensions are all two, and \(N=2q-1\).
By (2), \(D W_i\ne0\) for all these indices.
As a nilpotent ideal acting on a two-dimensional space, \(D\) has image a line there, and kills that line.
The adjoint \(\#\) for \(G\) preserves \(D\).
Choose a selfadjoint \(Q\in D\) nonzero on each \(W_i\) for \(i<q-1\).
Indeed the selfadjoint parts span \(D\) over \(\mathbb C\), and finitely many proper real linear subspaces do not exhaust the real space of selfadjoint elements.

Consider the full flag
\[
           F_{2i}=J^iM,\qquad
           F_{2i+1}=J^iU=D J^iM+J^{i+1}M
                              \qquad(0\le i\le q-1).
\]
Here \(U=DM+JM\) because \(M/U\) is simple over \(E\) and \(D W_0\ne0\).
We have \(\dim F_a=N-a\) and \(F_a^\perp=F_{N-a}\).
In fact \(J^iM\) is orthogonal to \(J^{q-i-1}U\) by the definition of \(U\), and their dimensions add to \(N\).
Also \(Q F_a\subset F_{a+1}\) for \(a<N\), using \(D^2 W_i=0\) for odd steps.
The map on consecutive one-dimensional layers is nonzero for every even \(a\le N-2\), by choice of \(Q\).
Its adjoint pairs with the step at \(N-2-a\) by the orthogonality identity.
Since \(N\) is odd this gives all the odd steps too.
Thus \(Q^{N-1}\ne0\) and \(Q\) is a single nilpotent block.
Each \(h_i\) commutes with \(Q\), hence is a polynomial in \(Q\) by evaluation on a cyclic vector.
The coefficients are real by selfadjointness and the constant term vanishes by nilpotence.

More generally, given an invariant nonsingular Hermitian form and any single nilpotent block \(T\in E\) of size \(N\), both \(T\) and \(T^\#\) lie in \(D\).
A generic phase combination \(\zeta T+\bar\zeta T^\#\) is nilpotent with nonzero \((N-1)\)-st power by the leading coefficient of \((xT+T^\#)^{N-1}\).
This gives the same real polynomial model.
Conversely in that model take the coefficient of degree \(N-1\) in \(x^*y\) on \(\mathbb C[t]/t^N\), \(t^*=t\), for the invariant nonsingular form.
Indeed the \(h_i\) generate the truncated group algebra \(A/J^N\) as selfadjoint coordinates by [C1213](Yin_C_A1213_v1.md#a-formal-unitary-identification) and invertibility of sine under formal composition.
The [realization in C1244](Yin_C_A1244_v1.md#realizing-the-positive-form) at order \(N\) gives the scalar arc.

For the example take \(t^2,t^3\) for the first two \(h_i\) and zero for the others on \(\mathbb C[t]/t^{2q-1}\).
Then \(JM=(t^2)\) and the given order is \(q\).
For \(q\ge3\) an endomorphism \(R\) satisfies \(t^2 R(t)=t^3 R(1)\).
Comparison through degree three makes its top action in the basis \(1,t\) triangular with equal diagonal entries.
An idempotent thus acts on the top by zero or the identity.
An idempotent acting there by zero has image in \(JM\) and its powers have image in successive powers of \(J\), hence it vanishes.
Apply this also to the complementary idempotent to conclude indecomposability.
At \(q=2\) the odd case is impossible for an indecomposable module since every \(h_i\) in that model is a multiple of \(t^2\) on a space of dimension three.

## Current assessment

[Selected decision](#decision-reviewed-top-two)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T06:39 |
| status | open |
| reason | The comparison between the scalar images would exclude a loss of two or more dimensions. The argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Classification, equivalence with a commuting block and a form, sizes of the arcs and examples. |
| argument | [Argument](#argument) | Transfer, bounds on the layers, comparison through the half power, selfdual flag and polynomial model. |
| dependency | [C1244](Yin_C_A1244_v1.md#decision-reviewed-positive-layer) | Bounds, invariant form, scalar extension and dimensions, divisibility of the letters and realization of the arcs. |
| dependency | [C1245](Yin_C_A1245_v1.md#decision-reviewed-doubled-order) | Equal layers of size two, nilpotent ideal and transport of scalar image dimensions between simple subquotients. |
| dependency | [C1213](Yin_C_A1213_v1.md#decision-reviewed-free-group-jets) | Free formal coordinates used for the polynomial model and example. |

### Decision reviewed-top-two

| Field | Value |
| --- | --- |
| date | 2026-12-22T06:47 |
| status | proved |
| reason | A one-dimensional layer before the last would force equality of two different dimensions. The resulting odd flag gives a single selfadjoint block. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Classification, equivalence with a commuting block and a form, sizes of the arcs and examples. |
| argument | [Argument](#argument) | Transfer, bounds on the layers, comparison through the half power, selfdual flag and polynomial model. |
| dependency | [C1244](Yin_C_A1244_v1.md#decision-reviewed-positive-layer) | Bounds, invariant form, scalar extension and dimensions, divisibility of the letters and realization of the arcs. |
| dependency | [C1245](Yin_C_A1245_v1.md#decision-reviewed-doubled-order) | Equal layers of size two, nilpotent ideal and transport of scalar image dimensions between simple subquotients. |
| dependency | [C1213](Yin_C_A1213_v1.md#decision-reviewed-free-group-jets) | Free formal coordinates used for the polynomial model and example. |
| review | [R1197](../audits/reviews/Yin_R_A1197_v1.md#finding) | Both possibilities, the two equivalent tests in odd dimension, exclusions, constructions and supporting inputs. The invariant form is required in the commuting block test. |

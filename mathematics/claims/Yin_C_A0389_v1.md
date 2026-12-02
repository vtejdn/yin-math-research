---
author: Yin
---

# A faithful free-unitary model where singular annihilator descent fails

## Statement

Work in the actual finite tracial von Neumann algebra \(M=N(F(a,b))\), with canonical free Haar unitaries \(a,b\), canonical trace \(\tau\), and actual affiliated ring \(U(M)\).
For a discrete group \(J\), write \(D_J=\operatorname{Div}_{U(N(J))}(\mathbb CJ)\) for its canonical group division closure.
Put \(v=b\), \(u=f(a)\), where
\[
 f(e^{i\theta})=
 \begin{cases}
 1,&0\le\theta<\pi,\\
 e^{2i(\theta-\pi)},&\pi\le\theta<2\pi.
 \end{cases}
\]
Let
\[
 N_0=W^*(u),\quad U_0=U(N_0),\quad x=1-u,\quad p=p_{\ker x},
\]
\[
 A=\operatorname{Div}_{U_0}(\mathbb C[u^{\pm1}]),\qquad
 B=\operatorname{Div}_{U(M)}
       \big(\operatorname{alg}(\mathbb C[u^{\pm1}],\mathbb C[v^{\pm1}])\big).
\]
Then the following assertions hold.

1. The law of \(u\) is \((\delta_1+m_{\mathbb T})/2\), and \(p\) has trace \(1/2\).
   The ring \(A\) is exactly the rational functions in \(u\) regular at the atom \(z=1\), isomorphic to \(\mathbb C[z,z^{-1}]_{(z-1)}\).
   Its nonzero elements are actual affiliated units precisely when their value at \(1\) is nonzero.
   In particular \(x\ne0\), \(\operatorname{ann}_A(x)=0\), and \(p\notin A\).
2. The bounded positive scalar
   \[
                       C=xx^*+vxx^*v^*
   \]
   is an actual affiliated unit, and
   \[
                  p=1-x^*C^{-1}x\in B\cap U_0\setminus A.
   \]
   Thus \(B\cap U_0\supsetneqq A\), \(xp=0\) with \(p\ne0\), and
   \[
                       E_{N_0}(pp^*)=p\notin A.
   \]
   No bounded inverse for \(C\) is asserted.
3. The map \(\mathbb C[F(s,t)]\to M\), \(s\mapsto u\), \(t\mapsto v\), is injective, so the unitary group representation is faithful.
   Its trace is not the canonical group trace: \(\tau(u)=1/2\).
   Moreover \(u\notin D(F(a,b))\), the actual canonical division ring of the original ambient free group.
4. Separately, suppose a finitely generated torsion-free group \(K\) has an actual \(x\in D_K\) whose right kernel projection \(p\) has trace \(1/2\).
   Then the same free-row mechanism, with the bounded normalization \(x_0=(1+xx^*)^{-1}x\), places \(p\) in \(D(K*F(a,b))\).
   This is a conditional implication: no such \(x\) is constructed, and no assertion that \(p\in D_K\) follows.

The first three assertions refute a generalized singular annihilator-descent mechanism based only on faithful tracial freeness, unitary generators and faithful group-algebra embedding.
They are not a counterexample to any of the canonical group-algebra Tasks.
The fourth assertion retains the precise missing canonical input rather than supplying it.

## Inputs and comparison scope

The [free-projection identity in C7 v13](Yin_C_A0007_v13.md#free-vertex-projections-with-a-common-kernel-of-full-expected-support) supplies the meet calculation for two free projections of trace one half.
The [finite centered-word normal form in C381 v2](Yin_C_A0381_v2.md#centered-words-and-the-actual-algebraic-free-product) supplies the bounded orthogonality mechanism, applied explicitly below to the two Laurent algebras with their faithful trace.
The [Lin93 free-group division theorem](../audits/literature/Lin93/Yin_U001.md#lin93-u001) is used only to exclude the new unitary from the ambient canonical division ring.
The spectral-law, local-ring, actual unit, support, unnormalized trace and Gram calculations are supplied directly.

[C388's accepted interior decision](Yin_C_A0388_v1.md#decision-reviewed-interior-annihilator) is the comparison target: its positive-square and annihilator conclusions retain a strict interior resolvent hypothesis and do not assert the generalized singular statement refuted here.
[C381 v3](Yin_C_A0381_v3.md#statement) retains its actual canonical free-factor division-ring hypothesis.
Neither result is weakened or contradicted by this construction.

## Argument

### The actual unitaries and their laws

Use the explicit function and unitaries from the statement.
Both \(u\) and \(v\) are unitaries.
Normalized Haar measure on the first half-circle is collapsed to the point \(1\), while normalized measure on the second half-circle is carried uniformly once around the circle.
Consequently the spectral law of \(u\) is
\[
                         \mu=\tfrac12\delta_1+\tfrac12 m_{\mathbb T}.
                                                               \tag{1}
\]
Endpoint choices change no operator because the spectral law of \(a\) is Haar.
Let
\[
                N_0=W^*(u),\qquad U_0=U(N_0),\qquad
                x=1-u,\qquad p=p_{\ker x}=1_{\{1\}}(u).
\]
Then \(x\ne0\), \(p\ne0\), and \(\tau(p)=1/2\).
Since \(x\) is normal, its right and left kernel projections are both \(p\), and the support of \(xx^*\) is \(1-p\).
Functional calculus identifies \(N_0\) with \(L^\infty(\mathbb T,\mu)\) and \(U_0\) with the corresponding algebra of measurable functions, modulo \(\mu\)-null sets.

### The first scalar division closure is a local domain

Define the actual scalar division closure
\[
                    A=\operatorname{Div}_{U_0}(\mathbb C[u^{\pm1}]).
\]
Under the functional-calculus identification, it is exactly
\[
 A=\left\{r(u):r\in\mathbb C(z)\text{ is regular at }z=1\right\}
       \cong\mathbb C[z,z^{-1}]_{(z-1)}.                  \tag{2}
\]
Here being regular at \(1\) means admitting a rational presentation with denominator nonzero at \(1\); its value there is the value on the atom in (1).
Poles elsewhere on the circle occur only at finitely many Haar-null points and define legitimate affiliated multiplication operators after arbitrary redefinition on those points.

The evaluation map from these rational functions is injective, since the Haar component of \(\mu\) has positive weight.
A rational function vanishing as an affiliated operator therefore vanishes almost everywhere for Haar measure, hence is the zero rational function.
For a nonzero rational function regular at \(1\), its zero set on the Haar component is finite.
It is an actual affiliated unit in \(U_0\) exactly when its value at \(1\) is nonzero.
In that event its reciprocal is again regular at \(1\).
Thus the ring on the right of (2) contains the Laurent polynomial algebra and is closed under every inverse that is actually defined in \(U_0\), proving one inclusion by minimality.
Conversely, every function regular at \(1\) can be written \(P(z)/Q(z)\), where \(P,Q\) are Laurent polynomials and \(Q(1)\ne0\).
The operator \(Q(u)\) is an actual affiliated unit, so this fraction belongs to \(A\), proving equality.

In particular \(A\) is an integral domain and
\[
                  \operatorname{ann}_{A}(x)=\{0\}.        \tag{3}
\]
No distinction between left and right annihilators is needed in this commutative ring.
The projection \(p\) does not belong to \(A\): a domain has no nontrivial idempotent, whereas \(p\) has trace \(1/2\).
Equivalently a rational function cannot vanish on the Haar part but take the value one at the atom.
The nonzero element \(x\) is not an actual unit, so this scalar division closure is not a division ring.

### Freeness of the two kernel projections

The von Neumann algebras \(W^*(u)\subset W^*(a)\) and \(W^*(v)=W^*(b)\) are free for \(\tau\).
Moreover \(W^*(u)\) and \(vW^*(u)v^*\) are free.
To check the latter assertion directly, write a centered element of the conjugate algebra as \(v c v^*\), where \(c\in W^*(u)\) is centered.
An alternating product of centered elements from the two algebras expands into a reduced alternating product of centered elements from \(W^*(a)\) and the letters \(v,v^*\in W^*(b)\), all of which have zero trace.
Original free-factor freeness makes its trace zero.
Thus \(p\) and \(vpv^*\) are free projections, each of trace \(1/2\).

Their meet is zero:
\[
                            p\wedge vpv^*=0.              \tag{4}
\]
Indeed, if its trace were positive, its scalar expectation would have full support.
The [free-projection identity in C7 v13](Yin_C_A0007_v13.md#free-vertex-projections-with-a-common-kernel-of-full-expected-support) would then give
\[
       \tau(p\wedge vpv^*)=\tau(p)+\tau(vpv^*)-1=0,
\]
a contradiction.
Faithfulness of the trace proves (4).
This uses the actual bounded free-projection theorem, not an independence assertion for arbitrary projections in the same factor.

### One actual affiliated inverse recovers the missing atom

Inside \(U(M)\), define
\[
 B=\operatorname{Div}_{U(M)}
       \big(\operatorname{alg}(\mathbb C[u^{\pm1}],\mathbb C[v^{\pm1}])\big),
 \qquad C=xx^*+vxx^*v^*,\qquad L=[x,\;vx].
\]
All entries of \(L\) and the positive scalar \(C=LL^*\) are bounded.
The kernel of a sum of bounded positive operators is the intersection of their kernels.
Therefore
\[
 p_{\ker C}=p\wedge vpv^*=0
\]
by (4).
The positive operator \(C\) has zero kernel and dense range, so it is an actual affiliated unit in \(U(M)\).
It follows from the definition of \(B\) that \(C^{-1}\in B\).
No bounded inverse for \(C\) is claimed or used.

The left support of \(L\) is the support of \(LL^*=C\), namely the unit.
Polar decomposition equates the traces of its left and right support projections.
For the unnormalized matrix trace \(\operatorname{Tr}_2\otimes\tau\), this gives
\[
                   \operatorname{Tr}_2(p_{\ker L})=2-1=1.
\]
Here and below \(\operatorname{Tr}_2\) denotes this unnormalized trace with \(\tau\) on entries.
Since \(xp=0\),
\[
                 L\operatorname{diag}(p,p)=0,
                 \qquad \operatorname{Tr}_2(\operatorname{diag}(p,p))=1.
\]
Thus \(\operatorname{diag}(p,p)\le p_{\ker L}\), and faithfulness applied to their positive projection difference gives the exact equality
\[
                             p_{\ker L}=\operatorname{diag}(p,p).
                                                               \tag{5}
\]

The actual affiliated Gram formula is
\[
                       p_{\ker L}=I_2-L^*C^{-1}L.          \tag{6}
\]
For example, the polar decomposition \(L=C^{1/2}V\) has \(VV^*=1\), while \(V^*V\) is the right support of \(L\).
Affiliated functional calculus gives \(L^*C^{-1}L=V^*V\), proving (6) and showing that the displayed affiliated expression is a bounded projection.
Its upper-left entry, together with (5), gives
\[
                              p=1-x^*C^{-1}x\in B.        \tag{7}
\]
All multiplication orders in (7) are determined by the row \([x,vx]\); replacing the middle scalar by an inverse on the opposite side would not be the same calculation.

Every actual unit of \(U_0\) remains an actual unit under its canonical von Neumann subalgebra inclusion into \(U(M)\).
Consequently \(A\subset B\cap U_0\), and (7), with \(p\notin A\), proves
\[
                              B\cap U_0\supsetneqq A.     \tag{8}
\]
In particular \(xp=0\) has a nonzero bounded rational solution in \(B\) although (3) forbids any nonzero solution in \(A\).
For the trace-preserving expectation \(E_{N_0}:M\to N_0\), there is also the exact positive-square failure
\[
                         E_{N_0}(pp^*)=p\notin A.         \tag{9}
\]
Thus the failure is already visible for a positive projection solution, not only an arbitrary unbounded annihilator.

### The abstract free-group algebra nevertheless embeds faithfully

The assignments of the two abstract infinite cyclic generators to \(u\) and \(v\) each induce injective Laurent-polynomial algebra maps.
For \(u\) this follows from the Haar component in (1), and for \(v\) from its Haar law.
To see that their joint free-group algebra map is injective, use the scalar trace on the two factor algebras.
Its restrictions are faithful positive inner products.
For alternating centered factor words \(w=x_1\cdots x_m\) and \(w'=y_1\cdots y_n\), freeness gives
\[
 \tau(w^*w')=0
\]
unless the lengths and factor patterns agree, and in the matching case
\[
                       \tau(w^*w')=\prod_{j=1}^m\tau(x_j^*y_j).
\]
The proof contracts the first factors, splits their product into scalar and centered parts, and iterates, exactly as in the [bounded normal form of C381 v2](Yin_C_A0381_v2.md#centered-words-and-the-actual-algebraic-free-product).
For any proposed finite relation, complex Gram--Schmidt in the finite-dimensional spans of its factor coefficients makes the corresponding product words orthonormal.
Their coefficients must vanish.
Hence the actual multiplication map from the algebraic free product of the two Laurent algebras is injective.

That algebraic free product is \(\mathbb C[F(s,t)]\), with \(s\mapsto u\) and \(t\mapsto v\).
Thus the group representation itself is faithful as well: a nontrivial reduced group word cannot map to the unit, since its difference from the unit would contradict group-algebra injectivity.
Both generators are unitary and the ambient trace is faithful.
Nevertheless
\[
                              \tau(u)=\tfrac12,
\]
whereas the canonical group trace of the nonidentity generator \(s\in F(s,t)\) is zero.
The represented free group therefore does not have its canonical regular trace in this model.

The distinction persists even though the ambient algebra \(M=N(F(a,b))\) itself was constructed canonically.
The new unitary \(u=f(a)\) is not in the ambient canonical division ring \(D(F(a,b))\).
Otherwise \(1-u\) would be a nonzero element of that actual division ring with the nonzero kernel projection \(p\), contradicting the [actual free-group division theorem](../audits/literature/Lin93/Yin_U001.md#group-class-and-exact-theorems).
Thus (7) uses input coefficients not permitted as rational group-ring data for that ambient canonical group.

### What the control rules out

Faithful tracial freeness, unitary generators and even a faithful abstract free-group algebra embedding do not suffice to extend annihilator descent from a strict interior resolvent class to every bounded element of the represented scalar division closure.
Equations (3), (7) and (9) give the precise failure.
Any proposed canonical-group proof must use additional information absent here; the canonical group-basis trace is one such indispensable distinction in interpreting the existing Tasks.
This does not assert that the canonical trace by itself proves the desired singular-boundary descent.

The example does not contradict [C381's actual free-factor descent](Yin_C_A0381_v3.md#statement): the retained \(u\)-factor here has the noncanonical atomic law (1), and its scalar closure (2) is not the actual free-group division ring required there.
It also does not contradict [C388](Yin_C_A0388_v1.md#statement), whose positive-square and annihilator conclusions are restricted to its strict interior resolvent class, rather than all bounded rational outputs.
No torsion-free canonical group-ring counterexample to A0001, A0002 or [A0003](../tasks/Yin_T_A0003_v3.md#contract) has been constructed.

### A conditional canonical comparison

There is a corresponding conditional calculation in the canonical model, without an existence assertion.
Suppose \(K\) is a finitely generated torsion-free group and an actual \(x\in D_K\) has right kernel projection \(p\) of trace \(1/2\).
Inside \(G=K*F(a,b)\), choose the new canonical Haar generator \(v=b\).
Replace \(x\) by the bounded normalization
\[
                       x_0=(1+xx^*)^{-1}x\in D_K\cap N_K.
\]
The left factor is an actual affiliated unit, so \(p_{\ker x_0}=p\), and polar decomposition gives the left kernel projection \(q=p_{\ker x_0^*}\) trace \(1/2\).
The projections \(q\) and \(vqv^*\) are free, so
\[
                    C_0=x_0x_0^*+vx_0x_0^*v^*
\]
is an actual affiliated unit, by the same meet calculation.
The bounded row \([x_0,vx_0]\) again has kernel \(\operatorname{diag}(p,p)\), by support and unnormalized trace.
Consequently
\[
                         p=1-x_0^*C_0^{-1}x_0\in D_G.
\]
This conditional construction does not prove \(p\in D_K\), and it does not produce an actual \(x\) with the stated trace in any torsion-free \(K\).
It is only a comparison showing where a genuine canonical input would be needed before the preceding mechanism could concern the original Tasks.


## Assessment history

### Decision noncanonical-singular-control-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-02T13:25 |
| status | open |
| reason | The explicit noncanonical control, faithful abstract group-algebra embedding and conditional canonical half-kernel comparison await independent inspection; no original-Task counterexample is asserted. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact atomic-Haar model, local division closure and unit criterion, zero base annihilator, strict intersection and expected-square failure, faithful noncanonical free-group representation and conditional actual half-kernel implication. |
| argument | [Argument](#argument) | Whole law and local-ring proof, conjugate freeness, free meet, actual inverse, support and unnormalized trace calculation, polar Gram order, group-algebra normal form, canonical distinction and bounded normalization. |
| dependency | [Free-projection identity](Yin_C_A0007_v13.md#free-vertex-projections-with-a-common-kernel-of-full-expected-support) | Actual bounded free projections; a hypothesized positive scalar meet would force its trace to be zero at the specified half traces. |
| dependency | [Bounded centered-word normal form](Yin_C_A0381_v2.md#centered-words-and-the-actual-algebraic-free-product) | Finite Gram-Schmidt and product-word orthogonality for two bounded free factor algebras with faithful scalar trace; no unbounded free-product injection is used. |
| dependency | [Canonical free-group division ring](../audits/literature/Lin93/Yin_U001.md#lin93-u001) | Actual canonical division-ring property for F(a,b), used to show u is not in that original rational input ring. |

### Decision reviewed-noncanonical-singular-control

| Field | Value |
| --- | --- |
| date | 2026-12-02T13:51 |
| status | proved |
| reason | Independent whole-proof review verifies the represented noncanonical control and the strictly conditional canonical half-kernel recovery; no canonical Task counterexample or original-factor descent is asserted. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact atomic-Haar model, local division closure and unit criterion, zero base annihilator, strict intersection and expected-square failure, faithful noncanonical free-group representation and conditional actual half-kernel implication. |
| argument | [Argument](#argument) | Whole law and local-ring proof, conjugate freeness, free meet, actual inverse, support and unnormalized trace calculation, polar Gram order, group-algebra normal form, canonical distinction and bounded normalization. |
| dependency | [Free-projection identity](Yin_C_A0007_v13.md#free-vertex-projections-with-a-common-kernel-of-full-expected-support) | Actual bounded free projections; a hypothesized positive scalar meet would force its trace to be zero at the specified half traces. |
| dependency | [Bounded centered-word normal form](Yin_C_A0381_v2.md#centered-words-and-the-actual-algebraic-free-product) | Finite Gram-Schmidt and product-word orthogonality for two bounded free factor algebras with faithful scalar trace; no unbounded free-product injection is used. |
| dependency | [Canonical free-group division ring](../audits/literature/Lin93/Yin_U001.md#lin93-u001) | Actual canonical division-ring property for F(a,b), used to show u is not in that original rational input ring. |
| review | [Whole independent finding](../audits/reviews/Yin_R_A0325_v1.md#whole-finding) | All four statements, the complete argument, every declared dependency interface and all canonical and noncanonical scope boundaries. |

## Current assessment

[Selected decision](#decision-reviewed-noncanonical-singular-control)

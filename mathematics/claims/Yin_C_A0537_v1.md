---
author: Yin
---

# Finite-rank changes of a permutation action and extensions with finite elementary abelian kernel

This project deduction was developed for Yin by the delegated researcher on 14 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [S27](../strategies/Yin_S_A0027.md#mechanism).
The [finite invariant subspace construction in C535](Yin_C_A0535_v1.md#a-finite-invariant-subspace) requires the quotient action to permute a basis.
For groups with property FW, correcting the graph of the coordinate functionals gives a quotient isomorphic to a finite-codimensional submodule of a permutation module.
Extending the action across the missing coordinates introduces a finite kernel.
Conversely, an extension with cyclic kernel of prime order already occurs with rank differences at most two.

## Statement

Use countable discrete groups and left convolution with group trace \(\tau\), summed on matrix diagonals.
Use the [rational division closure](../audits/literature/MSY23/Yin_U003.md#definitions-47-and-410-two-closures-in-one-ambient-algebra) \(D_{\mathbb Q}\) inside the affiliated operators, with actual inverses.
We distinguish three requirements for a group \(G\).

* A realization of the regular trace consists of a torsion-free group \(J\), a projection \(e\in D_{\mathbb Q}(J)\) of trace \(t>0\), and a representation by unitaries \(U_a\) of \(e\mathcal N(J)e\) satisfying
  \[
                 U_a\in D_{\mathbb Q}(J),\qquad U_1=e,\qquad
                 \tau(U_a)=t\,\mathbf1_{\{a=1\}} .                 \tag{1}
  \]
* For a given quotient \(\pi:G\to\Gamma\), a grading over \(\Gamma\) also requires a surjection \(\rho:J\to\Gamma\) with \(\operatorname{supp}\widehat U_a\subseteq\rho^{-1}(\pi(a))\), using the coefficients of \(U_a\delta_1\).
* Full grading for \(G\) means [C529, (2) and (2a)](Yin_C_A0529_v1.md#statement), with a surjection \(\rho:J\to G\) and
  \[
                      U_a j^{-1}\in D_{\mathbb Q}(\ker\rho)
                                  \quad(\rho(j)=a).                 \tag{2}
  \]
  In fact (2) puts the coefficients over the prescribed group element because the division closure of the kernel lies in its affiliated algebra.
  Thus it gives the support condition for the identity quotient and (1).

If \(\Gamma\) is torsion-free, (1) alone gives a grading over \(\Gamma\) after replacing \(U_a\) by \(U_a\otimes\pi(a)\) on \(J\times\Gamma\).
For any lift \((j,\pi(a))\), removing the lift gives \(U_a j^{-1}\otimes1\), rational over the kernel of projection to \(\Gamma\).
More generally, if \(\Gamma\) has full grading, tensoring with its chosen unitary for \(\pi(a)\) gives the same conclusion for the corresponding product cover, multiplying the trace factors.
The full grading in (2) still refers to all of \(G\).

### From a finite-rank difference to a finite kernel

Let \(p\) be prime and \(W=\mathbb F_p^{(I)}\) for a countable \(\Gamma\)-set \(I\).
Write \(P\) for the action permuting the basis and \(A\) for a linear action with
\[
                        \operatorname{rank}(A_g-P_g)<\infty
                                  \qquad(g\in\Gamma).               \tag{3}
\]
Suppose \(\Gamma\) has [property FW](Yin_C_A0531_v1.md#property-fw-and-torsion).
There is an equivariant linear map \(T:W_A\to W_P\) differing from the identity by a finite-rank map.
Write
\[
       U=\ker T,\quad V=T(W),\quad C=W_P/V,\quad
                       d=\dim U=\dim C<\infty .
\]
From this map we obtain an extension
\[
               1\longrightarrow M=\operatorname{Hom}_{\mathbb F_p}(C,U)
                 \longrightarrow E\xrightarrow{\eta}\Gamma
                 \longrightarrow1 .                               \tag{4}
\]
The construction from \(T\) works without FW whenever such a map is given.

Assume failure of [complex strong Atiyah for torsion-free groups](../tasks/Yin_T_A0001_v1.md#contract).
If \(E\) admits full grading (2) of trace \(s\), then \(G=W\rtimes_A\Gamma\) admits (1) with a grading over \(\Gamma\) and trace
\[
                         t=\frac{s(p-1)}{4p\,|M|},
                    \qquad |M|=p^{d^2}.                             \tag{5}
\]
In particular this holds if \(E\) is virtually torsion-free.
For torsion-free \(\Gamma\) it also suffices that every central extension by a cyclic group of order \(p\) of every finite-index subgroup of \(\Gamma\) admit (2).

### From a finite kernel to a finite-rank difference

Conversely let \(1\to U\to E\to\Gamma\to1\) be any extension with \(U\) elementary abelian of order \(p^d\), \(d\ge1\).
No FW or Atiyah hypothesis is needed.
There exists an action satisfying (3) on the regular permutation module of \(\Gamma\) with \(d-1\) extra fixed basis vectors, with
\[
                   \operatorname{rank}(A_g-P_g)\le d+1
                                  \qquad(g\in\Gamma),               \tag{6}
\]
such that \(E\) embeds in \(W\rtimes_A\Gamma\) compatibly with the projections to \(\Gamma\).
For \(d=1\) the extension in (4) for the specified map \(T\) is isomorphic to the original extension.
Any realization (1) for the semidirect product restricts to (1) for \(E\), retaining a grading over \(\Gamma\) if given.
Full grading for the semidirect product gives full grading for \(E\).

The forward implication uses full grading for the finite extension.
The reverse implication preserves each available grading.
The two implications do not establish an equivalence between (1) and (2).

### Transfers

Under the failure hypothesis, all groups and subgroups obtaining (1) above have the determinant and coefficient implications in [C535](Yin_C_A0535_v1.md#what-the-regular-trace-suffices-to-transfer).
In particular, an integral matrix with omitted-zero logarithmic determinant equal to \(-\infty\), or a transcendental eigenvalue of a square rational expression over \(\overline{\mathbb Q}G\), forces an injective positive integral Gram matrix of determinant zero over a finitely generated torsion-free group.

For a family of forward constructions fix \(p\) and the marking length.
Suppose \(\Gamma\) has a positive Kazhdan constant bounded away from zero for a finite symmetric generating set \(S\) of \(\Gamma\), with a uniform bound \(r\) on the number of coordinates supporting \((A_g-P_g)W\) for each \(g\in S\).
For each marked \((w,g)\) bound the support size of \(w\).
Use the maps \(T\) constructed below with the bound in (7).
Assume that (2) for the resulting \(E\)'s is available with fixed \(s\) and finitely many rational formulas for the unit, all kernel elements of (4), and one lift of each marked \(g\).
Then under individual integral determinant class on torsion-free groups each fixed integral word matrix has a uniform lower bound for its omitted-zero logarithmic determinant, and ranks of each fixed complex word matrix converge along convergent sequences of such markings.
The bound \(r\) here concerns output supports, which can be large even at rank one.

## Argument

### Correcting the coordinate functionals

Write \(\epsilon_i\in W^*\) for the \(i\)-th coordinate.
Let \(\Gamma\) act on pairs by
\[
                       g(i,\phi)=(gi,\phi\circ A_g^{-1}).
\]
Use just the countable invariant union of the orbits of the graph \(D=\{(i,\epsilon_i):i\in I\}\).
The pair with first coordinate \(gi\) in \(gD\) agrees with the one in \(D\) exactly when
\[
                         \epsilon_{gi}A_g=\epsilon_i
                                          =\epsilon_{gi}P_g.
\]
Only finitely many rows can differ, since the finite-dimensional image in (3) has a finite union of coordinate supports.
Thus \(D\) is commensurated.
Property FW supplies an invariant \(D'\) with finite symmetric difference from \(D\).
In the quantitative case [C536, (3)](Yin_C_A0536_v1.md#correcting-a-commensurated-subset) gives, for the Kazhdan constant \(\kappa\),
\[
                     |D'\triangle D|\le 8 r/\kappa^2 .               \tag{7}
\]
At a site with a singleton fiber use its functional \(\phi_i\), and otherwise use \(\phi_i=0\).
The nonsingleton and empty fibers form an invariant family, so \(\phi_{gi} A_g=\phi_i\) everywhere.
The set \(Z=\{i:\phi_i\ne\epsilon_i\}\) has cardinality at most \(|D'\triangle D|\).

Define \(Tw=(\phi_i(w))_i\).
It belongs to \(W\), since the entries agree with those of \(w\) outside \(Z\), and \(T A_g=P_g T\).
In the decomposition into coordinates on \(Z\) and its complement, \(T\) has block form
\[
                           \begin{pmatrix} B&F\\0&I\end{pmatrix}.
\]
An invertible row operation subtracting the second output multiplied by \(F\) from the first leaves the diagonal blocks \(B,I\).
The square finite matrix \(B\) has equal nullity and cokernel dimension.
Thus \(d\le |Z|\) and \(|\operatorname{supp}Tw|\le |\operatorname{supp}w|+|Z|\).
For any other \(T\) differing by finite rank from the identity one can likewise take \(Z\) supporting the entire image of the difference for the dimension calculation.

### Extending the action to the permutation module

Write \(L_g=A_g|_U\), let \(\bar P_g\) act on \(C\) and let \(q:W_P\to C\) be the quotient.
Choose a linear section \(j:V\to W_A\) of \(T\), by lifting a basis.
The identification \((v,u)\mapsto j(v)+u\) gives the action on \(V\oplus U\)
\[
 \begin{split}
      (v,u)&\longmapsto(P_gv, D_g v+L_g u),\\
      D_g v&= A_g j(v)-j(P_g v)\in U,\qquad
      D_{gh}=D_g P_h|_V+L_g D_h .                                    \tag{8}
 \end{split}
\]
The difference belongs to \(U\) by equivariance, and the last identity follows by inserting \(A_g j(P_h v)\).

Define \(E\) to consist of all pairs \((g,B_g)\) with \(B_g:W_P\to U\) linear and \(B_g|_V=D_g\).
Every \(D_g\) has such an extension, and the choices differ by an element of \(M\) composed with \(q\).
Use the product
\[
              (g,B_g)(h,B_h)=(gh,B_g P_h+L_g B_h).                 \tag{9}
\]
It respects the restriction by (8).
The product is associative by the two action laws, with unit \((1,0)\) and inverse \((g^{-1},-L_g^{-1}B_g P_g^{-1})\).
The map \(\eta(g,B_g)=g\) is onto, and the kernel consists precisely of \(\iota(m)=(1,mq)\), \(m\in M\).
This gives (4), with conjugation on \(M\) given by \(m\mapsto L_g m\bar P_g^{-1}\).

For the dependence on choices select extensions \(B_g\) with \(B_1=0\).
Writing their products as \(\iota(\beta(g,h))(gh,B_{gh})\) gives
\[
                  \beta(g,h)q=(B_g P_h+L_g B_h-B_{gh})P_{gh}^{-1}.
                                                                         \tag{10}
\]
Indeed the difference before multiplication by \(P_{gh}^{-1}\) vanishes on \(V\), and the factor on the right ensures the indicated order in (9).
Associativity gives \(\beta(g,h)+\beta(gh,k)=g\beta(h,k)+\beta(g,hk)\).
For \(a_g\in M\) with \(a_1=0\), replacing \(B_g\) by \(B_g+a_g q P_g\) replaces \(\beta(g,h)\) by \(\beta(g,h)+a_g+g a_h-a_{gh}\).
Consequently a homomorphic section exists exactly when some such change makes (10) zero.
If instead \(j\) changes to \(j+\ell\) for a linear map \(\ell:V\to U\), then \(D_g\) changes by \(L_g\ell-\ell P_g|_V\).
For any extension \(\widetilde\ell:W_P\to U\), sending \(B_g\) to \(B_g+L_g\widetilde\ell-\widetilde\ell P_g\) intertwines the products (9) by cancellation and fixes the kernel.
This gives an isomorphism of the two extensions over \(\Gamma\).

### From the larger action to a regular trace

The group \(E\) acts on \(W_P\oplus U\) by
\[
                 (g,B_g)(w,u)=(P_g w,B_g w+L_g u).
\]
This is an action by (9) and has a finite invariant subspace with permutation quotient.
Apply [C535, (4)–(5)](Yin_C_A0535_v1.md#a-finite-invariant-subspace) with acting group \(E\), using (2) for \(E\).
It gives a representation with regular trace of factor \(t_0=s(p-1)/(4p)\) for \((W_P\oplus U)\rtimes E\), supported over \(E\).
Restrict to \(G'=(V\oplus U)\rtimes E\) and denote the resulting corner unitaries by \(Y_a\).
By (8) the map
\[
               ((v,u),(g,B_g))\longmapsto (j(v)+u,g)
\]
is an epimorphism \(G'\to G\) with kernel the copy of \(M\).
We identify \(\iota(m)\) with \(((0,0),\iota(m))\) in this normal subgroup of \(G'\).

The average
\[
                     e=|M|^{-1}\sum_{m\in M}Y_{\iota(m)}
\]
is a projection in the rational division closure, commuting with all \(Y_a\), by the subgroup law and normality.
For \(b\in G\) take \(U_b=eY_a\) for any lift \(a\in G'\).
The average absorbs each kernel element, so the value is independent of the lift and the product and adjoint laws follow.
In the average computing \(\tau(eY_a)\), the identity occurs in the group labels exactly once if \(b=1\) and never otherwise.
This proves (1) with trace \(t_0/|M|\).
All terms have the same image \(\pi(b)\) after composing the supporting quotient onto \(E\) with \(\eta\).
Thus the grading over \(\Gamma\) follows.
This calculation uses full grading as an input to C535 and recovers support over the acting quotient only.

### Reduction of full grading to central extensions of prime order

First, full grading passes to finite direct products by using the products of the covering groups and tensor products of the corner projections and unitaries.
The kernel coefficients are then products of the corresponding rational expressions on the separate factors.
It passes to a subgroup by using its full preimage, as in [C529](Yin_C_A0529_v1.md#the-regular-representation-and-the-two-transfers).

Under the failure hypothesis it also passes to a finite-index overgroup.
Indeed suppose \(H\le E\) has finite index and full grading from \(J_0\to H\) with unit \(e_0\) and unitaries \(V_h\).
Let \(X=E/H\), \(D=\operatorname{Sym}(X)\).
By [C529](Yin_C_A0529_v1.md#statement) with a single finite site and trivial acting group, \(D\) has full grading from \(J_1\to D\) with unit \(e_1\) and unitaries \(Z_\sigma\).
For \(H^X\rtimes D\) take the covering group \(J_0^X\rtimes J_1\) with action through \(D\).
It is torsion-free and surjects by the indicated maps.
With \(V(f)=\bigotimes_{x\in X}V_{f_x}\) use
\[
                        V(f) Z_\sigma,\qquad
                        e_0^{\otimes X}e_1
\]
as unitaries and unit.
The kernel in \(J_1\) commutes with the first factor, so writing \(Z_\sigma=d j\) for \(j\) over \(\sigma\) gives \(Z_\sigma V(f)=V(\sigma f)Z_\sigma\).
The product trace on \(J_0^X\) times the kernel in \(J_1\) gives positive trace of the unit.
For \(k\in J_0^X\) over \(f\), the kernel coefficient after removing \(k j\) is \(V(f)k^{-1}d\), rational on the kernel.
Here we use the [subgroup inclusion and actual inverse calculation of C373](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients).
Choose representatives \(s_x\) for \(X\) with \(s_H=1\).
An element \(a\in E\) maps to its permutation of \(X\) with entry \(s_{ax}^{-1}a s_x\) at \(ax\).
Cancellation gives the product law, and an element in the kernel fixes \(H\) and is recovered at that coordinate.
Thus the [finite coset construction of C531](Yin_C_A0531_v1.md#group-constructions) embeds \(E\) into this semidirect product.
Restriction proves the finite-index claim, in particular the assertion for virtually torsion-free \(E\).

Suppose now that \(\Gamma\) is torsion-free and let \(\Gamma_0\) be the kernel of its action on the finite group \(M\).
It has finite index, and \(E_0=\eta^{-1}(\Gamma_0)\) is a central extension by \(M\).
When \(M=0\) the identity quotient works.
Otherwise choose a basis of \(M^*\).
For each basis functional \(\lambda\), the quotient \(E_0/\iota(\ker\lambda)\) is a central extension of \(\Gamma_0\) by a cyclic group of order \(p\).
The product of these quotient maps is injective since the kernels intersect trivially.
Thus full gradings of the indicated central extensions give one for \(E_0\) by products and restriction, and then one for \(E\) by finite index.
This proves the sufficiency in the statement.

### The reverse construction and its finite-rank bound

Take the extension in the reverse assertion, and write \(U\) additively inside \(E\).
Choose a section \(s:\Gamma\to E\) with \(s_1=1\).
Write \(L_g u=s_g u s_g^{-1}\) and \(s_g s_h=\alpha(g,h)s_{gh}\).
The action is independent of the lifts since \(U\) is abelian.
Associativity gives
\[
          \alpha(g,h)+\alpha(gh,k)=L_g\alpha(h,k)+\alpha(g,hk),
          \qquad \alpha(1,h)=\alpha(g,1)=0 .                        \tag{11}
\]

Let \(V\) be the augmentation ideal of \(\mathbb F_p\Gamma\), with \(b_h=\delta_h-\delta_1\), so \(b_1=0\) and the other \(b_h\) form a basis.
Left translation on \(V\) takes \(b_h\) to \(b_{gh}-b_g\).
Write \(D_g:V\to U\) for the linear map \(D_g b_h=\alpha(g,h)\).
On \(W_A=V\oplus U\) use
\[
                   A_g(v,u)=(gv,D_g v+L_g u).
\]
Indeed \(D_g(hb_k)+L_g D_h b_k=\alpha(g,hk)-\alpha(g,h)+L_g\alpha(h,k)=\alpha(gh,k)\) by (11).
Thus \(A_g A_h=A_{gh}\) and \(A_1=I\).
This is the splitting module construction with the free summand taken over \(\mathbb F_p\).

The map
\[
             u s_g\longmapsto ((b_g,u),g)
                              \quad\text{in } W_A\rtimes\Gamma       \tag{12}
\]
is an embedding.
The product of the displayed images for \(u s_g\) and \(u' s_h\) has first coordinates \(b_g+g b_h=b_{gh}\) and \(u+L_g u'+\alpha(g,h)\), the multiplication in \(E\).
The group coordinate and the \(U\)-coordinate recover the element.
If the section changes to \(a_g s_g\), \(a_1=0\), the cocycle changes by \(a_g+L_g a_h-a_{gh}\).
Put \(\ell(b_h)=a_h\).
Then \(D_g\) changes by \(L_g\ell-\ell g\) on \(V\), and \((v,u)\mapsto(v,u+\ell(v))\) takes the new action and embedding to the old ones.

Split the vector space \(U=\mathbb F_p u_0\oplus U'\), with \(u_0\ne0\).
Identify \(W_A\) as a vector space with \(W_P=\mathbb F_p^{(\Gamma)}\oplus U'\) by
\[
                (v,a u_0+u')\longmapsto(v+a\delta_1,u').
\]
Let \(P\) be regular translation on the first summand and trivial on the second.
On \(V\) the difference \(A_g-P_g\) has image in the copy of \(U\), as it does on \(U'\).
The remaining vector \(\delta_1\) contributes at most one more dimension.
This proves (6).
The map \(T(v,u)=v\in W_P\) is equivariant and differs from this identification by rank \(d\).
Its kernel is \(U\) and its cokernel is the trivial module \(\mathbb F_p\oplus U'\), via augmentation on the regular summand.

Take the original section \(j(v)=(v,0)\) of \(T\) and the extensions \(B_g\) of \(D_g\) vanishing on \(\delta_1\) and \(U'\).
In (10) the right-hand side vanishes on \(U'\) and on \(V\).
The difference \(B_g P_h+L_g B_h-B_{gh}\) itself has value \(D_g b_h=\alpha(g,h)\) on \(\delta_1\).
The final \(P_{gh}^{-1}\) in (10) leaves that value unchanged since it acts trivially on the quotient.
For \(d=1\), evaluation at the class of \(\delta_1\) identifies \(\operatorname{Hom}(C,U)\) with \(U\) and intertwines the actions.
Thus \(u s_g\mapsto\iota(m_u)(g,B_g)\), with \(m_u\) sending the class of \(\delta_1\) to \(u\), is a bijection preserving the section multiplication and the conjugation action.
This gives the asserted isomorphism.

Restriction of (1) to (12) preserves the trace factor and any support over \(\Gamma\).
For (2) restrict the surjection to the preimage of the subgroup as before.
These conclusions require no property of the ambient action beyond the indicated representation.

### Coefficients and marked families

Apply the [regular trace argument in C535](Yin_C_A0535_v1.md#what-the-regular-trace-suffices-to-transfer) directly to (1).
The negative logarithmic integral of any finite integral matrix, multiplied by \(t\), is at most that of some finite integral matrix on a finitely generated torsion-free group.
Every scalar in \(D_{\mathbb Q}(G)\) lies in the field \(F_{\rm tf}\) of [C497, (1)](Yin_C_A0497_v1.md#statement).
For \(k\subseteq\mathbb C\) a subfield, every eigenvalue of a square rational expression over \(kG\), using actual inverses, is algebraic over \(kF_{\rm tf}\).
Here an eigenvalue means a nonzero affiliated kernel after subtracting the parameter.
This gives the two divergence implications of the statement under the failure hypothesis.
Under individual determinant class throughout the torsion-free class, the algebraic rank comparison and its bounded-torsion implication for [A0005](../tasks/Yin_T_A0005_v1.md#contract) hold as in C529 by the same trace comparison on all finite powers.

In the stated family, (7) bounds \(d\), the size of \(M\) and the support of \(Tw\) uniformly.
The element represented by a marked \((w,g)\) is formed in \(G'\) from the lamp vector \((Tw,w-j(Tw))\) and the selected lift of \(g\) in \(E\).
The second coordinate belongs to \(U\), whose size is bounded.
In [C535, (11)](Yin_C_A0535_v1.md#the-construction-with-a-finite-invariant-subspace) this requires boundedly many digit projections and finite matrix units of bounded size.
The possibly infinite translations there enter only in the action on the bit positions.
The unitary of the acting element comes from its formula in (2) multiplied by the fixed auxiliary projection of C535.
The kernel average uses boundedly many such formulas, with bounded denominators and with no lamp vector.
Consequently the corner and marked generators admit finitely many formula patterns.
The possible positive traces (5) form a finite set.
Use the [fixed-formula comparison of C529](Yin_C_A0529_v1.md#fixed-formulas-and-marked-convergence), which needs only (1) for the word traces as explained in C535.
Take a constant pattern and trace on a further subsequence of every subsequence to obtain the convergence assertion.

### Source scope

The search of 14 December 2026 UTC covered commensurated subspaces, finite-rank differences, augmentation ideals, group and module extensions and splitting modules.
I checked [Milne, Mil96, version 4.03, Chapter II, Example 1.18(b), printed p. 65](../literature/pdf/Mil96--v4.03.pdf#page=74) for the order of the section factors in (10) and (11), and [Remark 1.21, printed p. 66](../literature/pdf/Mil96--v4.03.pdf#page=75) for the comparison with the boundary of a lifted cochain.
The [proof of Theorem 3.11, printed p. 84](../literature/pdf/Mil96--v4.03.pdf#page=93) gives the splitting module formula \(g x_h=x_{gh}-x_g+\alpha(g,h)\) with free abelian symbols for a finite group.
Here the cocycle is normalized, the kernel has exponent \(p\), and we verify the action directly for a countable group with the symbols over \(\mathbb F_p\).
These citations identify the conventions and construction.
No classification of extensions or conclusion of Tate's theorem is assumed.

## Current assessment

[Selected decision](#decision-reviewed-finite-kernels)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-14T01:34 |
| status | open |
| reason | The finite-kernel reduction and its reverse, the different grading hypotheses, finite-index construction and transfers await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both directions, trace factors, reduction to central cyclic kernels, rank bound, grading distinctions, coefficients and marked families. |
| argument | [Argument](#argument) | Whole proof including the corrected coordinate graph, choices in (8)–(10), finite kernel average and the embedding (12). |
| dependency | [C529](Yin_C_A0529_v1.md#argument) | Grading, finite group lift, restriction to a subgroup and fixed-formula comparison. |
| dependency | [C535](Yin_C_A0535_v1.md#argument) | The construction with finite invariant subspace, trace factor and transfers under the regular trace alone. |
| dependency | [C536](Yin_C_A0536_v1.md#correcting-a-commensurated-subset) | Quantitative correction of a commensurated graph using a positive Kazhdan constant. |
| dependency | [C531](Yin_C_A0531_v1.md#group-constructions) | Coset construction for the embedding in a finite permutation wreath product. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Subgroup inclusion, reflection of units and preservation of affiliated inverses. |
| dependency | [C497](Yin_C_A0497_v1.md#statement) | Torsion-free field, eigenvalues and conditional determinant obstruction. |
| support | [Mil96](../literature/pdf/Mil96--v4.03.pdf#page=93) | Splitting module in Chapter II, proof of Theorem 3.11, with the section and boundary conventions of Example 1.18(b) and Remark 1.21. |

### Decision reviewed-finite-kernels

| Field | Value |
| --- | --- |
| date | 2026-12-14T01:43 |
| status | proved |
| reason | The corrected graph of the coordinate functionals gives the finite kernel. Its average gives the stated trace after lifting. For the reverse construction the augmentation basis realizes the cocycle and recovers the cyclic extension. Both hypotheses on strong Atiyah failure and torsion-free determinant class apply in the uniform family conclusion. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both directions, trace factors, reduction to central cyclic kernels, rank bound, grading distinctions, coefficients and marked families. |
| argument | [Argument](#argument) | Whole proof including the corrected coordinate graph, choices in (8)–(10), finite kernel average and the embedding (12). |
| dependency | [C529](Yin_C_A0529_v1.md#argument) | Grading, finite group lift, restriction to a subgroup and fixed-formula comparison. |
| dependency | [C535](Yin_C_A0535_v1.md#argument) | The construction with finite invariant subspace, trace factor and transfers under the regular trace alone. |
| dependency | [C536](Yin_C_A0536_v1.md#correcting-a-commensurated-subset) | Quantitative correction of a commensurated graph using a positive Kazhdan constant. |
| dependency | [C531](Yin_C_A0531_v1.md#group-constructions) | Coset construction for the embedding in a finite permutation wreath product. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Subgroup inclusion, reflection of units and preservation of affiliated inverses. |
| dependency | [C497](Yin_C_A0497_v1.md#statement) | Torsion-free field, eigenvalues and conditional determinant obstruction. |
| support | [Mil96](../literature/pdf/Mil96--v4.03.pdf#page=93) | Splitting module in Chapter II, proof of Theorem 3.11, with the section and boundary conventions of Example 1.18(b) and Remark 1.21. |
| review | [Independent finding R480](../audits/reviews/Yin_R_A0480_v1.md#finding) | Both directions, quantitative claims, finite index, source use, the three grading requirements and transfers. |
| dependency | [C531 on property FW](Yin_C_A0531_v1.md#property-fw-and-torsion) | Invariant correction of a commensurated subset and the Kazhdan implication used through C536. |

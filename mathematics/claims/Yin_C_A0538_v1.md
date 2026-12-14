---
author: Yin
---

# Full grading for central extensions with a permutation action on the quotient

The main agent for Yin developed this construction on 14 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S27](../strategies/Yin_S_A0027.md#mechanism).
A group acting on a direct sum can add a central coordinate depending on infinitely many input coordinates.
The [invariant-subspace construction in C535](Yin_C_A0535_v1.md#a-finite-invariant-subspace) handles these additions at the level of the regular trace.
To control the degree of every group element, we introduce an independent choice of a section at each finite subgroup in an orbit.
The same section determines a group letter and its central correction.
Changing both transports the degree even if the addition affects infinitely many sites.

## Statement

Assume failure of [complex strong Atiyah for torsion-free groups](../tasks/Yin_T_A0001_v1.md#contract).
All groups and index sets are countable, with discrete groups acting by automorphisms.
Use left convolution and group trace, summed on matrix diagonals.
Use the [division closure](../audits/literature/MSY23/Yin_U003.md#definitions-47-and-410-two-closures-in-one-ambient-algebra) \(D_{\mathbb Q}\) with actual inverses inside the affiliated operators.
Full grading of a group \(G\) with trace \(t\) means a surjection \(\rho:J\to G\) from a torsion-free group and a representation by unitaries \(U_g\) of a corner of \(\mathcal N(J)\) with
\[
          U_1=e,\qquad \tau(e)=t>0,\qquad
          U_g j^{-1}\in D_{\mathbb Q}(\ker\rho)
                              \quad\text{for every }j\in\rho^{-1}(g).       \tag{1}
\]
In particular \(e\in D_{\mathbb Q}(\ker\rho)\).
See the [three requirements in C537](Yin_C_A0537_v1.md#statement).

Let \(C\) be finite abelian, written additively, and take a central extension
\[
       1\longrightarrow C\longrightarrow B\xrightarrow{\lambda}
                   V=\bigoplus_{i\in I} H_i\longrightarrow1
\]
with each \(H_i\) finite.
Assume the preimages of distinct sites commute elementwise.
Let \(\Gamma\) act on \(B\) preserving \(C\), with actions \(L_\gamma\) on \(C\) and \(A_\gamma\) on \(V\).
Suppose there is also an action \(P\) of \(\Gamma\) on \(V\) by isomorphisms \(\pi_{\gamma,i}:H_i\to H_{\gamma i}\) over a permutation action, such that for each \(\gamma\)
\[
                     A_\gamma|_{H_i}=P_\gamma|_{H_i}
                           \quad\text{for all but finitely many }i.        \tag{2}
\]
No condition of finite support applies to the change of central coordinates.
If \(\Gamma\) has (1) with trace \(s\), then \(B\rtimes\Gamma\) has (1) with trace \(s/4\).
This includes arbitrary torsion-free \(\Gamma\), with \(s=1\).

In particular, for a permutation module \(W=\mathbb F_p^{(I)}\), a finite-dimensional \(\mathbb F_p\)-space \(C\) and any action
\[
             \gamma(w,c)=(A_\gamma w,F_\gamma w+L_\gamma c)
\]
satisfying (2) on \(W\), there is full grading of \((W\oplus C)\rtimes\Gamma\) under the same hypothesis on \(\Gamma\).
Here \(F_\gamma\) can have arbitrary rows consistent with the action law.
The construction also applies to central products with nonsplit finite site extensions.

### Pairings between arbitrarily many sites

Let \(X,Y\) be two direct sums as for \(V\), each with an action satisfying (2).
For any biadditive pairing \(\beta:X\times Y\to C\) satisfying
\(\beta(\gamma x,\gamma y)=L_\gamma\beta(x,y)\), use the group law
\[
   (c,x,y)(c',x',y')
         =(c+c'+\beta(x,y'),x+x',y+y').                             \tag{3}
\]
Here \(X,Y\) are abelian.
There is no bound on how many sites pair nontrivially with a given one.
Extension by the diagonal action of \(\Gamma\) gives a group with (1) of trace \(s/16\).

Thus if \(X\) is a direct sum of finite abelian groups as above and \(b:X\times X\to C\) is equivariant and biadditive, the central extension with factor \(b\), followed by the diagonal action of \(\Gamma\), also has (1) with trace \(s/16\).
Even the preimages of distinct sites of \(X\) in this last extension can fail to commute.
In all these assertions one can pull back the resulting group along any surjection with torsion-free kernel, with the same trace.

### Consequences for determinants and ranks

The [transfers in C529](Yin_C_A0529_v1.md#statement) and [C532](Yin_C_A0532_v1.md#statement) apply on each of the groups and their subgroups.
In particular a divergent omitted-zero negative logarithmic integral for an integral matrix, or a transcendental eigenvalue of a square rational expression over \(\overline{\mathbb Q}\) and the group using actual inverses, would force an injective positive integral Gram matrix of determinant zero over a finitely generated torsion-free group.
Under individual integral determinant class throughout the torsion-free class the algebraic rank comparison applies on these groups, including the passage from algebraic to complex coefficients for [A0005](../tasks/Yin_T_A0005_v1.md#contract) in the bounded-torsion case.

For a marked family fix a positive trace \(s\) and finitely many rational formulas for the initial corner and actor generators.
Bound the marking length, \(|C|\), the site orders, the numbers of sites in the marked entries and the sizes of finite sets \(F\) containing the exceptional sites in (2) and satisfying \(A_\gamma V_F=V_{\gamma F}\) for the marked actors, where \(V_F=\bigoplus_{i\in F}H_i\).
In the pairing construction impose the bounds for both modules.
The quantitative conclusion concerns the groups before arbitrary pullback.
Under the same individual determinant-class hypothesis, each fixed integral word matrix has a uniform lower bound for its omitted-zero logarithmic determinant.
For each fixed complex word matrix its ranks converge to the limiting rank along convergent sequences of those markings.

## Argument

### Sections and the finite coordinates

Identify each site with its image in \(V\) and suppress trivial sites.
Choose a section \(s_i:H_i\to B\) with \(s_i(1)=1\).
The product \(s(x)=\prod_i s_i(x_i)\) is well defined by commutation, with \(s(1)=1\).
In this argument a section \(s(x)\) is distinguished by its argument from the trace \(s\).
Write central factors on the left, so
\[
 \begin{split}
   s(x)s(y)&=f(x,y)s(xy),\\
   \gamma(s(x))&=d_\gamma(x)s(A_\gamma x).
 \end{split}                                                         \tag{4}
\]
The first factor is the sum of the normalized factors at individual sites and vanishes on disjoint supports.
The identities used below are
\[
 \begin{split}
   f(x,y)+f(xy,z)&=f(y,z)+f(x,yz),\\
   L_\gamma f(x,y)+d_\gamma(xy)
        &=d_\gamma(x)+d_\gamma(y)+f(A_\gamma x,A_\gamma y),\\
   d_{\gamma\delta}(x)&=L_\gamma d_\delta(x)+d_\gamma(A_\delta x).
 \end{split}                                                         \tag{5}
\]
They follow by multiplying three lifts, applying \(\gamma\) to a product, and composing the actions in (4), respectively.
In particular \(d_\gamma\) is additive across disjoint supports whose images are disjoint.

Use the [equivariant digit construction of C532](Yin_C_A0532_v1.md#digits-equivariant-under-all-permutations).
We specify the required finite alphabets and their permutations.
All their partitions have a common unit \(q\) of trace \(1/4\).

* At each site take a digit with labels \(x\in H_i\) and projections \(Q_{i,x}\).
  Its transport by \(\gamma\) is by \(\pi_{\gamma,i}\).
* Use one further digit with labels \(c\in C\) and projections \(P_c\), transported by \(L_\gamma\).
* Take the countable set of finite subgroups \(D\) of \(V\) obtained as \(A_\gamma H_i\).
  At each such \(D\) take as labels all sections \(r:D\to\lambda^{-1}(D)\) carrying \(1\) to \(1\).
  Write the projections as \(W_{D,r}\).
  Transport \(r\) to the section \(\gamma r\) on \(A_\gamma D\) defined by
  \[
                          (\gamma r)(A_\gamma x)=\gamma(r(x)).
                                                                       \tag{6}
  \]
  There are \(|C|^{|D|-1}\) labels, and these transports form a genuine permutation action even when \(A_\gamma D\) is not one of the original sites.

Use distinct digit lines for the three lists, even when their labels happen to coincide.
A singleton digit just uses \(q\).
For clarity, C532 uses copies of a torsion-free group with a rational projection of trace \(1/2\), available by [C414](Yin_C_A0414_v1.md#a-computable-list-of-expressions-for-projections).
The bits at two reserved positions give \(q\).
Each other digit records a label at the next strictly positive block with trivial stabilizer in the permutation group of its alphabet.
The action on the bits transports positive blocks by the indicated permutations, with the original identifications for nonpositive blocks and the reserved pair fixed.
The [first-return formulas of C532, (4)–(5)](Yin_C_A0532_v1.md#digits-equivariant-under-all-permutations) make all these projections rational over the bit groups and auxiliary letters.
They lie in the commuting bit algebra by the expansion there.
Actions on positive blocks carry the projections as specified even when they move infinitely many lines.

### A torsion-free group with a map to the central extension

Use group generators \(t_{b,i,x}\) for \(b\in B,\ 1\ne x\in H_i\).
Impose only commutations at distinct sites when the two first labels commute in \(B\).
Use \(t_{1,i,1}=1\) for the identity entry, without a new generator.
Each generator acts on the bits by left multiplication by \(x\) on the digit at \(i\), fixing the other digits and \(q\).
The map to \(B\) sends it to \(b\).
The action of \(\gamma\) on these letters is
\[
                t_{b,i,x}\longmapsto
                   t_{\gamma(b),\gamma i,\pi_{\gamma,i}x}.
\]
It respects the relations and the actions on the bits, since \(\pi_{\gamma,i}\) is an isomorphism.

In a commuting direct factor take free generators \(u_c\) for \(0\ne c\in C\), with \(u_0=1\).
They act by translation of the central digit, map to \(c\in C\le B\), and are sent to \(u_{L_\gamma c}\).
Commutation between the two factors is respected on the bits and in \(B\).
Take the free product of this direct product with a free group on auxiliary symbols for the shifts and block permutations needed by C532 and all their \(\Gamma\)-translates.
These symbols map to \(1\), act by the indicated permutations and are permuted by \(\Gamma\).
Finally take the semidirect product \(K\) of the restricted direct sum of the bit groups by the resulting group, mapping the bit groups to \(1\).
The action \(\alpha\) of \(\Gamma\) on \(K\) is well defined by the compatibility just checked.
The map \(\sigma:K\to B\) is equivariant and onto by the central and site labels.
Torsion-freeness follows from the [graph product argument of C532](Yin_C_A0532_v1.md#group-letters-for-the-two-actions), reduced words in a free product and projection to each torsion-free quotient in a semidirect product.

Say that a bounded operator \(T\) has degree \(b\) if \(Tk^{-1}\in D_{\mathbb Q}(\ker\sigma)\) for one, equivalently every, lift \(k\) of \(b\).
Products have the product degree and adjoints the inverse degree by invariance of this division closure under conjugation by \(K\) and under adjoints.
Finite sums of one degree have that degree.
The digit projections have identity degree by construction.
All remaining formulas before adjoining the actor are in the corner of unit \(q\).

### Homogeneous columns

The central digit supplies the regular matrices
\[
                    Z_c=\sum_{a\in C}u_{c+a}P_0 u_a^* .
\]
Indeed the columns \(u_a P_0\) have initial projection \(P_0\) and range projections \(P_a\) partitioning \(q\).
We get \(Z_c Z_{c'}=Z_{c+c'}\), degree \(c\), and \(\alpha_\gamma(Z_c)=Z_{L_\gamma c}\).
They commute with the other digit projections and the \(t\)-letters compressed by \(q\), by their disjoint actions on positive blocks and the imposed commutations.

For \(x\in H_i\) write \(r(x)=a_r(x)s_i(x)\) for a section label on \(H_i\), with \(a_r(x)\in C\).
Set
\[
       T_{i,x}=\sum_r W_{H_i,r}\, Z_{-a_r(x)}\, t_{r(x),i,x},
       \qquad T_x=\prod_{i:x_i\ne1} T_{i,x_i}\quad(x\in V).           \tag{7}
\]
The projections defining the choice of section commute with all the operators in the sum.
Consequently \(T_{i,x}\) is unitary in the corner, with \(T_{i,1}=q\).
Every summand has degree \(s_i(x)\), since the correction cancels the central factor in \(r(x)\).
Different sites commute because their first labels belong to commuting preimages.
The empty product is \(q\).
Thus \(T_x\) has degree \(s(x)\), transports the identity digits on the support of \(x\) to those of \(x\), and acts trivially on the other site digits.

If \(A_\gamma=P_\gamma\) on \(H_i\), equation (6) gives
\[
        a_{\gamma r}(A_\gamma x)=L_\gamma a_r(x)+d_\gamma(x).
\]
Using (7) and the action on the letters then gives
\[
                    \alpha_\gamma(T_{i,x})
                       = Z_{d_\gamma(x)} T_{\gamma i,A_\gamma x}.   \tag{8}
\]
It holds for products supported on good sites with \(T_x,T_{A_\gamma x}\) in place of the single-site terms, by disjointness and (5).
The projections for sections on all \(A_\gamma H_i\) were essential for defining the action globally.
Only the original site projections are needed to write (7).

### The group law and the exceptional sites

For finite \(F\subset I\) put \(V_F=\bigoplus_{i\in F}H_i\) and \(q_F=\prod_{i\in F}Q_{i,1}\), with empty product \(q\).
The columns \(T_xq_F\) for \(x\in V_F\) have initial projection \(q_F\) and orthogonal range projections with sum \(q\), by their exact transport of the site digits.
For \(b\in V_F\) define
\[
           V(b)=\sum_{x\in V_F} Z_{f(b,x)} T_{bx} q_F T_x^*.        \tag{9}
\]
On enlarging \(F\), the additional coordinates sum out by the same partition, since \(f\) is the sum of the site factors.
Thus this is a well-defined unitary of degree \(s(b)\), by (4).
It commutes with the \(Z_c\).
It takes the column \(T_xq_F\) to \(Z_{f(b,x)}T_{bx}q_F\), so the first identity in (5) gives
\[
                   V(b)V(b')= Z_{f(b,b')}V(bb').
\]
Thus \(c\,s(b)\mapsto Z_c V(b)\) is a representation of \(B\) of the required degrees.

For \(\gamma\), choose \(F\) containing all its exceptional sites with \(A_\gamma V_F=V_{\gamma F}\).
Such a set exists by [C532](Yin_C_A0532_v1.md#correcting-the-action-by-a-finite-sum).
One adds to the exceptional sites the inverse translates under the permutation of the supports of their images, and uses equality of finite orders.
Every finite enlargement works.
Put
\[
      R_\gamma=\sum_{x\in V_F}
        Z_{d_\gamma(x)} T_{A_\gamma x}\,
                  q_{\gamma F}\,\alpha_\gamma(T_x)^* .              \tag{10}
\]
It has identity degree by (4).
The columns in the two families have the same initial projection \(q_{\gamma F}=\alpha_\gamma(q_F)\), since the central unitaries fix the site digits.
In particular \(R_\gamma\) is unitary.
For the added coordinates in an enlargement the images are disjoint from \(\gamma F\).
The factors \(d_\gamma\) add across the two parts by (5).
Equation (8) on the added part cancels its central factor in (10), and the sum over that part collapses by the partition of its digit events.
Thus (10) does not depend on \(F\).
All terms commute with the \(Z_c\).

Comparing the actions on the columns gives
\[
 \begin{split}
     R_\gamma\alpha_\gamma(V(b))R_\gamma^*
            &=Z_{d_\gamma(b)}V(A_\gamma b),\\
     R_\gamma\alpha_\gamma(R_\delta)&=R_{\gamma\delta}.             \tag{11}
 \end{split}
\]
For the first identity take \(F\) including the support of \(b\).
Apply the intertwining identity after moving \(R_\gamma^*\) to the right to the column \(\alpha_\gamma(T_x)q_{\gamma F}\).
The two central factors on the resulting column \(T_{A_\gamma(bx)}q_{\gamma F}\) are
\(L_\gamma f(b,x)+d_\gamma(bx)\) and \(d_\gamma(b)+d_\gamma(x)+f(A_\gamma b,A_\gamma x)\), equal by (5).
For the second, take \(F\) suitable for \(\delta\) so large that \(\delta F\) is suitable for \(\gamma\).
It also works for \(\gamma\delta\), by composing both the finite subgroups and the actions outside the exceptional sites.
Each path from \(\alpha_{\gamma\delta}(T_x)q_{\gamma\delta F}\) to \(T_{A_{\gamma\delta}x}q_{\gamma\delta F}\) gives the same central factor by the third identity in (5).
These columns have range projections summing to \(q\).

### Passing to the actor and to other groups

Take initial data \(\rho_0:J_0\to\Gamma,\ e_0,\ U_\gamma^0\) as in (1).
Set
\[
     J=K\rtimes_{\alpha\circ\rho_0} J_0,\qquad
     \rho=(\sigma,\rho_0),\qquad e=q e_0,\qquad
     U_{(c\,s(b),\gamma)}=Z_c V(b) R_\gamma U_\gamma^0 .             \tag{12}
\]
Equivariance makes \(\rho\) a surjection, and \(J\) is torsion-free.
The kernel of \(\rho_0\) commutes with \(K\) and their group product is direct, so \(\tau(e)=s/4\).
For \(j\in J_0\) over \(\gamma\), write \(U_\gamma^0=h j\) with \(h\in D_{\mathbb Q}(\ker\rho_0)\) bounded and \(h h^*=e_0\).
The coefficient \(h\) commutes with \(\mathcal N(K)\), so (11) and the transformation of \(Z_c\) give the semidirect product law.
These unitaries have (1), since \(Z_c V(b)\) has degree \(c\,s(b)\), \(R_\gamma\) has identity degree and after removing a lift \(k j\) the extra factor \(h\) belongs to the kernel algebra and commutes with \(k\).
Here and below the [subgroup inclusion of C373](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) preserves actual inverses.

For (3) first apply [C532](Yin_C_A0532_v1.md#statement) to obtain the actor \(X\rtimes\Gamma\) at trace \(s/4\).
On \(C\oplus Y\) let \(x\) act by \((c,y)\mapsto(c+\beta(x,y),y)\) and let \(\Gamma\) act diagonally.
Biadditivity and equivariance give the action law.
The first result applies to this action with quotient \(Y\) and with the comparison action through \(\Gamma\).
Its semidirect product is (3) with the stated actor, of trace \(s/16\).
Taking \(Y=X,\ \beta=b\) and the diagonal \(x\mapsto(x,x)\) gives the claim for \(b\).
Restriction to a subgroup uses its preimage as the new covering group and retains the same kernel.
For a surjection with torsion-free kernel the [pullback in C531](Yin_C_A0531_v1.md#argument) uses the fiber product of the surjection with \(\rho\).
Its projection to \(J\) has torsion-free kernel, so the fiber product is torsion-free.
The kernel of the new grading identifies with \(\ker\rho\), and the same coefficients after removing corresponding lifts give (1).

In fact to see the last representation law directly, for the surjection \(\pi:G'\to G\) choose a lift \(j\in J\) of \(\pi(g')\).
Use \((U_{\pi(g')}j^{-1})(j,g')\) in the fiber product, embedding \(\ker\rho\) in its first coordinate.
This is independent of \(j\).
Conjugation on the embedded kernel is conjugation by \(j\), so multiplication follows by multiplying lifts and coefficients.
The adjoint and unit relations follow as well.

### An extension without a torsion-free subgroup of finite index

Let \(\Lambda\) be any torsion-free subgroup of \(\operatorname{SL}_2(\mathbb Z)\).
On \(M=(\mathbb Z^2)^{(\mathbb Z)}\) let \(\Lambda\) act diagonally and let \(\mathbb Z\) act by shift.
For an odd prime \(p\) form the extension \(E_p\) of \(M\rtimes(\Lambda\times\mathbb Z)\) by \(\mathbb F_p\) using
\[
                    b(v,w)=\sum_i\det(v_i,w_i)\pmod p                \tag{13}
\]
on \(M\) and the unchanged actor.
The extension is central by invariance.
Reduction of all the vectors modulo \(p\), keeping the central coordinate and actor, is a surjection with torsion-free kernel \(pM\).
In the reduced group the preimages of distinct sites commute, so the first construction and pullback give (1) at trace \(1/4\).
When \(\Lambda\) is finitely generated, \(E_p\) is finitely generated by the actor, the center and the two basis vectors at one site.
Its torsion consists of the central subgroup because the quotient by that subgroup is torsion-free.

Every finite-index subgroup of \(E_p\) contains the central subgroup.
Indeed its intersection with the preimage of \(M\) projects to a finite-index subgroup of \(M\), whose reduction has finite codimension in \(M/pM\).
On the sum of \(m\) sites the intersection of this reduction with the finite symplectic space has dimension at least \(2m\) minus that codimension.
For large \(m\) this exceeds \(m\), so the pairing there cannot vanish identically, since an isotropic space is contained in its symplectic orthogonal.
Two elements of the intersection subgroup lifting such vectors have commutator \(2b(v,w)\ne0\) in \(\mathbb F_p\).
This proves the assertion independently of the failure hypothesis.
The grading assertion still uses that hypothesis.

### Transfers and uniformity

Equation (1) implies the scaled regular trace since the Fourier coefficients lie over the specified group element.
Apply [C529, parts 1–3](Yin_C_A0529_v1.md#statement) and the [eigenvalue comparison in C532](Yin_C_A0532_v1.md#statement).
For the uniform conclusion the orders of the alphabets at all sites, including the section sets, are bounded by the stated parameters.
Consequently the formulas for each digit and each column in (7) have finitely many patterns.
The bound on the sizes of the finite sets used in (10) bounds the number of columns there, and the support bound on the marked entries does the same for (9).
A bound just on the number of exceptional sites need not bound the supports of their images.
In (3) the \(X\)-action changes no site of \(Y\) modulo the center, so the same bounds suffice at the second step.
The central values themselves have boundedly many possibilities.
In the diagonal restriction the chosen expressions can be computed in the ambient torsion-free group when comparing traces.
This gives the finite lists of patterns required for [C529](Yin_C_A0529_v1.md#fixed-formulas-and-marked-convergence), proving the claim.

The argument uses no positive solution to the remaining question in [C537](Yin_C_A0537_v1.md#statement) for arbitrary cyclic central extensions of torsion-free actors.
That question concerns the actor itself.
Here the actor already has (1) and the additional central extension is on the indicated normal subgroup.

## Current assessment

[Selected decision](#decision-reviewed-central-sections)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-14T01:48 |
| status | open |
| reason | The section labels, degrees, exceptional-site corrections, pairings, example and transfers await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Full grading, two applications, pullback, determinants, coefficients and marked families. |
| statement | [Example](#an-extension-without-a-torsion-free-subgroup-of-finite-index) | The group in (13), its torsion and the conditional full grading. |
| argument | [Argument](#argument) | Whole proof including (4)–(13) and both uniformity steps. |
| dependency | [C414](Yin_C_A0414_v1.md#a-computable-list-of-expressions-for-projections) | The half projection under failure of complex strong Atiyah. |
| dependency | [C532](Yin_C_A0532_v1.md#argument) | Equivariant digits, graph product, admissible sets, the first step in the pairing construction and the eigenvalue implication. |
| dependency | [C529](Yin_C_A0529_v1.md#argument) | First returns, trace and rank transfers and the comparison using fixed formulas. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Subgroups, traces and preservation of actual inverses. |
| support | [C531](Yin_C_A0531_v1.md#argument) | Pullback of a grading, also checked directly. |
| support | [C537](Yin_C_A0537_v1.md#statement) | The three distinct requirements and the remaining case for actors. |

### Decision reviewed-central-sections

| Field | Value |
| --- | --- |
| date | 2026-12-14T02:08 |
| status | proved |
| reason | The section label and its central correction transform together. This gives the required degree on the unchanged sites and a finite correction on the exceptional ones. The second application to the triangular action gives the pairing and the stated scaling. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Full grading, two applications, pullback, determinants, coefficients and marked families. |
| statement | [Example](#an-extension-without-a-torsion-free-subgroup-of-finite-index) | The group in (13), its torsion and the conditional full grading. |
| argument | [Argument](#argument) | Whole proof including (4)–(13) and both uniformity steps. |
| dependency | [C414](Yin_C_A0414_v1.md#a-computable-list-of-expressions-for-projections) | The half projection under failure of complex strong Atiyah. |
| dependency | [C532](Yin_C_A0532_v1.md#argument) | Equivariant digits, graph product, admissible sets, the first step in the pairing construction and the eigenvalue implication. |
| dependency | [C529](Yin_C_A0529_v1.md#argument) | First returns, trace and rank transfers and the comparison using fixed formulas. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Subgroups, traces and preservation of actual inverses. |
| support | [C531](Yin_C_A0531_v1.md#argument) | Pullback of a grading, also checked directly. |
| support | [C537](Yin_C_A0537_v1.md#statement) | The three distinct requirements and the remaining case for actors. |
| review | [Independent finding R481](../audits/reviews/Yin_R_A0481_v1.md#finding) | Complete construction, all transfers, the example and uniformity for the marked actor coordinates before arbitrary pullback. |

---
author: Yin
---

# First-order tests for a square-zero matrix and for a scalar zero product

## Statement

### Rings and tensor powers

Let \(G\) be any discrete group and put \(A=\mathbb CG\).
All rings are unital, all homomorphisms preserve the identity, and all tensor products here are algebraic.
Let \(X\in M_m(A)\) satisfy \(X^2=0\).
Use a [free flag retraction as in C423](Yin_C_A0423_v1.md#square-zero-matrices) with \(r\) levels.
Such an \(r\) can be bounded in terms of the number of group labels alone, or in terms of the numbers of terms per row and per column, independently of \(m\).

For rectangular matrices with composable sizes and entries in successive bimodules, write \(Y_1\cdots Y_l\) for the matrix of sums of **balanced tensors** of the products of entries in that order.
Thus the middle indices are summed as in ordinary matrix multiplication, with \(\otimes\) over the intermediate rings in place of scalar multiplication.
For a repeated bimodule write \(Y^{[l]}\).

1. For ring maps \(\rho_j:A\to B_j\) and \(B_{j-1}\)-\(B_j\)-bimodules \(M_j\), let
   \[
        \partial_j:A\longrightarrow M_j,\qquad
        \partial_j(a b)=\rho_{j-1}(a)\partial_j(b)+\partial_j(a)\rho_j(b)
                                                                    \tag{1}
   \]
   be additive derivations, for \(1\le j\le r\).
   Suppose \(\rho_j(X)=0\) for \(0\le j\le r\).
   Then
   \[
                     \partial_1(X)\cdots\partial_r(X)=0.            \tag{2}
   \]
   No flatness assumption is needed.

2. Suppose \(A\to B=A/I\) is surjective, \(J=I/I^2\), and \(X\) is over \(I\).
   Let \(Y\) denote its matrix of classes in \(J\).
   If \(J\) is projective on the left over \(B\), then
   \[
                             Y^{[r]}=0
                      \quad\text{over }J^{\otimes_B r}.             \tag{3}
   \]
   The same holds for right projectivity.
   No ring section of \(A/I^2\to B\) is required.
   In particular if \(B\) is a division ring, every **scalar** square-zero element of \(A\) is in \(I^2\).
   The same scalar membership holds if \(B\) is a domain and \(J\) is free on both sides.

3. Let \(\rho:A\to L\) be a homomorphism to a division ring.
   Put \(d=\rho(X)\), and let \(W=\ker d/\operatorname{im}d\) on right columns over \(L\).
   There is **one** flag of right vector spaces
   \[
              0=W_0\subset W_1\subset\cdots\subset W_b=W,\qquad
                             b\le\min(r,\dim_L W),                 \tag{4}
   \]
   with strict inclusions when \(b>0\), working simultaneously for every \(L\)-bimodule \(M\) and every derivation \(\partial\) as in (1) with both maps equal to \(\rho\).
   The matrix \(\partial(X)\) induces \(\theta_\partial:W\to W\otimes_L M\), and
   \[
                          \theta_\partial(W_i)
                                      \subseteq W_{i-1}\otimes_L M.
   \]
   Thus if \(\dim_L W=1\), every such map is zero.
   This conclusion concerns the first variation on homology even when \(d\ne0\).

### Consequences at a group quotient

Let \(N\lhd G,\ Q=G/N\), with \(\mathbb CQ\) a domain, and let \(I\) be the kernel of \(A\to\mathbb CQ\).
Take any representatives \(s(q)\) for \(q\in Q\), with \(s(1)=1\).
Then any square-zero scalar
\[
                        x=\sum_{q\in Q,\ n\in N} c_{n,q} n s(q)
\]
satisfies
\[
       \sum_n c_{n,q}=0,\qquad
       \sum_n c_{n,q}\bar n=0
                    \quad\text{in } V=\mathbb C\otimes_{\mathbb Z}N_{\rm ab}
                          \qquad(q\in Q),                          \tag{5}
\]
where \(\bar n\) is the class tensored with \(1\).
For a torsion-free abelian \(N\), every nonempty fiber of its support is therefore an affinely dependent set of at least three points.
These are quotient tests on a putative scalar witness for [A0002](../tasks/Yin_T_A0002_v1.md#contract).

More generally, suppose \(x_1,\ldots,x_l\in I\setminus I^2\) satisfy \(x_i x_{i+1}=0\) for all successive pairs.
Write \(v_{i,q}=\sum_n c^{(i)}_{n,q}\bar n\) for their nonconstant data in (5).
Then
\[
       l\ \le\ \dim_{\mathbb C}\operatorname{span}\{v_{1,q}:q\in Q\}
       \ \le\ |\operatorname{supp}x_1|/2 .                         \tag{6}
\]
There is the same bound at the last entry using \(x_l^*\) in place of \(x_1\).
In particular, for \(a,b\in I\setminus I^2\) with \(ab=0\) one has
\[
                       b c a\ne0\qquad(c\in A\setminus I).         \tag{7}
\]
This test requires no equality of an annihilator with a principal ideal.

If \(N\) is torsion-free abelian and \(a b=0,\ a,b\ne0\) in \(A\), then \(a,b\in I\).
Thus if every fiber of each of the two supports is affinely independent, the pair necessarily satisfies (6) at length two and (7).
We will give the full leading-term test for this case, retaining the action of \(Q\) on \(V\).
These conclusions do not exclude an arbitrary pair in \(I^2\).

## Argument

### Differentiating a retraction

Write \(F\) for a free module with flag, \(D\) for its differential, and \(i,p\) for the inclusion and projection of the retract.
Thus \(D i=i X,\ pD=Xp,\ pi=I_m\), and \(D^2=0\).
For any of these matrices a subscript \(j\) denotes the image under \(\rho_j\).
Let \(D'_j=\partial_j(D)\), \(Y_j=\partial_j(X)\).
Differentiation gives
\[
          D'_j i_j=i_{j-1}Y_j-D_{j-1}\partial_j(i),\qquad
          D'_{j-1} D_{j-1}=-D_{j-2}D'_{j-1}
                           \quad\text{in the second identity for }j\ge2.
\]
Use the first formula at the right end of \(p_0 D'_1\cdots D'_r i_r\).
In the error term move \(D_{r-1}\) to the left by the second formula and use \(p_0D_0=0\).
The remaining term has the same form with one fewer \(D'_j\) and with \(Y_r\) on the right.
Iterate and use \(p_0 i_0=I_m\) to obtain
\[
             Y_1\cdots Y_r=p_0 D'_1\cdots D'_r i_r=0 ,
\]
since every factor \(D'_j\) strictly lowers the same \(r\) levels.
All changes in parentheses are tensor associativity and balancing.
This proves (2).

### A quotient without a section

The conormal bimodule \(J\) is the kernel of \(A/I^2\to B\), with square zero.
For each projective left \(B\)-module \(V_0\) there is a short exact sequence of left \(A\)-modules
\[
                0\longrightarrow J\otimes_B V_0
                       \longrightarrow T\longrightarrow V_0
                       \longrightarrow0                           \tag{8}
\]
in which \(a\in I\) sends any lift of \(v\) to \([a]\otimes v\).
For a free module use a direct sum of copies of \(A/I^2\to B\).
For a summand \(V_0\) of a free module \(F_0\) first pull back the free sequence along the inclusion and then push out its kernel along the split projection \(J\otimes_B F_0\to J\otimes_B V_0\).
Equivalently quotient the preimage by \(J\) tensored with the complementary summand.
This proves (8) and the asserted action without requiring a splitting of rings.

If \(J\) is projective as a left module then \(J\otimes_B V_0\) is also projective on the left, being a summand of a direct sum of copies of \(J\).
Starting with \(V_0=B\), repeat (8) with successive kernels, obtaining \(J^{\otimes_B j}\) at step \(j\).
In the [connecting maps of C423](Yin_C_A0423_v1.md#successive-connecting-maps) for \(X\) the differential on the submodule and quotient of (8) is zero.
The connecting homomorphism on columns is precisely \(v\mapsto Y v\), using the tensor convention.
The composite after \(r\) steps is zero by C423 and has matrix \(Y^{[r]}\) on the original basis.
For right projectivity transpose the retraction over the opposite ring, exchange the two maps of the retract and reverse the flag.
Reversing the order of tensors and transposing returns (3).

For a scalar \(x\) over \(I\) with nonzero class \(u\in J\), the map \(b\mapsto u b\) from \(B\) is injective when \(B\) is a domain and \(J\) is free on the right.
Tensor with the flat left module \(J^{\otimes_B j}\).
This makes \(w\mapsto u\otimes w\) injective at every step, contradicting (3).
A division ring kills any square-zero scalar, as does a domain.
This proves the two scalar conclusions.

### One flag for all bimodules

For any single derivation in part 3, \(d\,\partial(X)+\partial(X)d=0\), with the first \(d\) acting on columns with entries in \(M\).
The kernel modulo the image on those columns is \(W\otimes_L M\), since tensoring vector spaces over the division ring is exact.
Thus \(\theta_\partial\) is defined and is right \(L\)-linear.
Every \(r\)-fold iterate of this map with tensoring by the identities on the earlier factors vanishes.
To see this differentiate \(D i=i X\) without dropping the term \(\partial(i)d\).
It vanishes on cycles.
Consequently on homology the map from \(\partial(D)\) intertwines the one from \(\partial(X)\) by the inclusion of the retract.
The same is true after tensoring by any earlier coefficient factors.
The iterates for \(\partial(D)\) vanish in length \(r\) by strict decrease of levels, and the inclusion remains split on homology after tensoring.

Use this argument for a universal bimodule and derivation.
Explicitly take the free \(L\)-bimodule on symbols \([a]\) for \(a\in A\), using tensor products over \(\mathbb Z\) in the free construction, modulo the additive and Leibniz relations (1) for \(\rho\).
The map \(a\mapsto[a]\) is a derivation and every one under consideration factors by an \(L\)-bimodule map.
Write \(M_*\) for this quotient, \(\theta\) for the induced map and \(\theta^{[j]}\) for its iterates, starting with the identity.
Put \(W_j=\ker \theta^{[j]}\).
We have
\[
           W_j=\{w:\theta(w)\in W_{j-1}\otimes_L M_*\}
\]
by exactness of tensoring on the right by \(M_*\).
These subspaces increase to \(W\) by step \(r\), and once two consecutive ones are equal there is no further increase by the displayed recursion.
Thus the first occurrence of \(W\) gives the bound in (4), with \(b=0\) when \(W=0\).
Applying the coefficient map from \(M_*\) to the target of any other derivation proves the common flag assertion.

### The first moment on the kernel of a group quotient

Put \(B=\mathbb CQ\) and denote the augmentation ideal of \(\mathbb CN\) by \(\mathfrak a\).
Since \(N\) is normal,
\[
           I=\mathfrak a A=A\mathfrak a,\qquad
           I^l=\bigoplus_{q\in Q}\mathfrak a^l s(q)\quad(l\ge1).
\]
Indeed the projection to the quotient takes the coefficient sum in each coset separately, and conjugation preserves the powers of \(\mathfrak a\).
Identify \(\mathfrak a/\mathfrak a^2=V\) by \(n-1\mapsto\bar n\), the complex form of [Milne, Chapter II, Lemma 2.6, pp. 76–77](../literature/pdf/Mil96--v4.03.pdf#page=85).
For completeness, \(nm-1=(n-1)+(m-1)+(n-1)(m-1)\) makes \(n\mapsto n-1\) modulo the square additive on the abelianization.
The inverse sends a sum of coefficients times \(n\) with coefficient sum zero to the corresponding linear combination of \(\bar n\)'s.
It kills the products \((n-1)(m-1)\), proving the identification.

In these coordinates the bimodule is
\[
        J=V\otimes_{\mathbb C} B,\qquad
        h\cdot(v\otimes q)=(h v)\otimes h q,\qquad
        (v\otimes q)\cdot h=v\otimes qh                            \tag{9}
\]
for \(q,h\in Q\), where \(h v\) uses conjugation by any lift.
It is well-defined since inner automorphisms of \(N\) are trivial on the abelianization.
The factor \(s(h)s(q)s(hq)^{-1}\in N\) from a change of representatives acts as the identity on the first-order coefficient modulo \(\mathfrak a^2\).
This gives (9), including the formula for the right action.
Thus \(J\) is free on the right, and also on the left by using \(q\otimes v\mapsto(qv)\otimes q\) from the ordinary free left module.
Since \(B\) is a domain, part 2 proves (5).
When \(N\) is torsion-free abelian it injects into \(V\), so the assertion about affine dependence follows, in each nonempty fiber of the support separately.

### Alternation along an actual zero product

For \(x\in I\) let \(u(x)\in J\) be its class.
For any \(x,y\in I\) with \(xy=0\), the balanced tensor \(u(x)\otimes_B u(y)\) belongs to
\[
                 \bigwedge\nolimits^2 V\otimes_{\mathbb C} B
                      \subseteq V^{\otimes_{\mathbb C}2}\otimes_{\mathbb C}B
                          \simeq J\otimes_B J .                    \tag{10}
\]
Use alternating tensors for the exterior power.
In this formula \((v\otimes g)\otimes_B(w\otimes h)\) maps to \(v\otimes(gw)\otimes gh\).
The inverse on \(v\otimes w\otimes q\) places the sole group label in the last slot.
Indeed this follows by balancing the first label and using (9).
For (10) take the degree-two part of the expansion on \(\mathbb CN\) given by
\[
                n\longmapsto 1+\bar n+\tfrac12\bar n^2
                        \quad\text{in }\operatorname{Sym}^{\le2}V,
\]
with higher degrees discarded.
This is a ring homomorphism after linear extension, since the abelianization is additive.
The constant coefficient is zero for each coset of \(x,y\).
In the product the two degree-one terms therefore multiply with the indicated conjugation, and a change of coset representative contributes only its constant term one.
The degree-two part vanishes by \(xy=0\).
Thus the tensor is in the kernel of symmetrization, proving (10).

Consider now the balanced product of \(u(x_i)\), with \(x_i\) as in (6).
It is nonzero.
Indeed each nonzero \(u(x_i)\) gives an injection \(B\to J\) of right modules by left multiplication, and tensoring by the remaining modules preserves this injection by left freeness.
Iterate starting at the last factor.
Balancing all labels to the right as in (10) identifies the product with an element of \(V^{\otimes_{\mathbb C}l}\otimes B\).
Each adjacent exchange of the vector positions acts by minus one.
This follows from (10) because the labels moved past the preceding positions act by the same linear change on both members of the pair.
The tensor is therefore alternating in all its vector factors.
The first belongs to \(V_1=\operatorname{span}_{\mathbb C}\{v_{1,q}:q\in Q\}\), and alternation puts all positions in \(V_1\).
By choosing a basis extending a basis of \(V_1\), this means that the tensor belongs to \(\bigwedge^l V_1\otimes B\).
Nonvanishing gives the first inequality of (6), and each fiber contributing a nonzero vector needs at least two support elements since its coefficient sum vanishes.
Apply this also to the reversed adjoints, using the invariance of \(I,I^2\) under the involution.
For (7), \(bc\) has nonzero first-order class by right freeness and the domain property.
If \(bca=0\) we can repeat the pair \(a,bc\) indefinitely, contradicting (6).

### Leading terms for an abelian kernel

Let \(N\) now be torsion-free abelian.
There is an expansion into the product of the symmetric powers of \(V\), given on the group by \(n\mapsto\exp(\bar n)\).
It is injective on the group algebra.
For a nonzero finite sum choose a complex linear functional separating its distinct exponents on the finite support.
Evaluating the homogeneous terms of degrees zero through one less than the support size in this functional gives a Vandermonde system after multiplication by the factorials.
Thus the terms cannot all vanish.
Use the expansion separately in each coset and let \(L(x)\) for any nonzero \(x\) be the sum of its first nonzero homogeneous components, using the common least degree across the cosets and putting zero at that degree when a coset starts later.
Include the label \(q\) on the right of each such term.

The full product rule at the sum of these two least degrees is multiplication of \(L(x),L(y)\) in
\[
       \operatorname{Sym}(V)\rtimes Q,\qquad
                (f g)(p h)=f(g p)\,gh
                    \qquad(g,h\in Q;\ f,p\in\operatorname{Sym}V).   \tag{11}
\]
The action on polynomials comes from (9).
The factor in \(N\) from the section contributes exactly its constant term at this degree.
This proves in particular that
\[
                 xy=0,\quad x,y\ne0 \quad\Longrightarrow\quad
                             L(x)L(y)=0 .                          \tag{12}
\]
Each homogeneous component of (11) is free as a left and as a right \(B\)-module by the argument for (9).
Therefore if one of \(L(x),L(y)\) is in degree zero their product is nonzero, proving that both factors in any zero product of nonzero elements must belong to \(I\).
A nonzero factor with affinely independent support in each fiber cannot then have all its first moments zero.
This proves the remaining assertion after (7).

The leading product rule holds without assuming that the group extension splits.
The argument would establish the domain property for \(A\) if the algebra in (11) were a domain.
The tensor in (3) and the symmetric product in (11) are different operations.
For instance (10) allows a nonzero alternating tensor when only the symmetric product vanishes.
There is no assertion that the first-order obstruction alone eliminates all higher-degree products.

## Assessment history

### Decision first-order-tests

| Field | Value |
| --- | --- |
| date | 2026-12-13T03:07 |
| status | open |
| reason | The common flag, conormal products and quotient tests await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All ring and bimodule quantifiers, nilpotent products, the common flag and all quotient and support assertions (1)–(7), including higher leading terms. |
| argument | [Proof](#argument) | Whole argument including (8)–(12), homology under coefficient change, nonsplit ring and group extensions, the right-handed case and the finite support argument. |
| dependency | [Free flags](Yin_C_A0423_v1.md#decision-reviewed-free-flags) | Both bounds for all group rings, retractions with the same levels on changing coefficients and vanishing of the connecting composites. |
| support | [Augmentation ideal](../literature/pdf/Mil96--v4.03.pdf#page=85) | Milne, Class Field Theory v4.03, Chapter II, Lemma 2.6, printed pp. 76–77, for the integral abelianization calculation, with the complex formula given here. |
| support | [Derivations](../audits/literature/BD78/Yin_U001.md#f0001-derivation-extension-20261012) | Comparison with universal bimodules, with the construction for the specified homomorphism given directly. |

### Decision reviewed-first-order-tests

| Field | Value |
| --- | --- |
| date | 2026-12-13T03:26 |
| status | proved |
| reason | The independent review verifies the balanced products, the simultaneous flag, all first moments and the leading product rule without a section homomorphism. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All ring and bimodule quantifiers, nilpotent products, the common flag and all quotient and support assertions (1)–(7), including higher leading terms. |
| argument | [Proof](#argument) | Whole argument including (8)–(12), homology under coefficient change, nonsplit ring and group extensions, the right-handed case and the finite support argument. |
| dependency | [Free flags](Yin_C_A0423_v1.md#decision-reviewed-free-flags) | Both bounds for all group rings, retractions with the same levels on changing coefficients and vanishing of the connecting composites. |
| support | [Augmentation ideal](../literature/pdf/Mil96--v4.03.pdf#page=85) | Milne, Class Field Theory v4.03, Chapter II, Lemma 2.6, printed pp. 76–77, for the integral abelianization calculation, with the complex formula given here. |
| support | [Derivations](../audits/literature/BD78/Yin_U001.md#f0001-derivation-extension-20261012) | Comparison with universal bimodules, with the construction for the specified homomorphism given directly. |
| review | [Whole independent finding](../audits/reviews/Yin_R_A0367_v1.md#first-order-tests) | All assertions, all proof branches in (1)–(12), the source interfaces and limits. |

## Current assessment

[Selected decision](#decision-reviewed-first-order-tests)

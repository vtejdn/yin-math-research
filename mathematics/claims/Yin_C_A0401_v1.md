---
author: Yin
---

# Principal ideals in one and two Laurent variables and the three torsion-free questions

## Statement

Let \(A\) be a unital algebra over a field \(k\).
Write
\[
 S_1(A)=A[z^{\pm1}],\qquad S_2(A)=A[z^{\pm1},w^{\pm1}]
\]
with central variables.
These are rings of **finite** Laurent polynomials, with no additional inverses.
For a ring \(S\) and \(P,Q\in S\) use the algebraic multiplication map
\[
              m_{P,Q}:PS\otimes_S SQ\longrightarrow S .
\]
An element \(x\) of \(A\) is regular in the sense used here if \(xdx=x\) for some \(d\in A\).

### One variable

For any \(x\in A\) put \(a=z-1\) and take in \(S=M_2(S_1(A))\)
\[
       P=\begin{pmatrix}x&a\\0&0\end{pmatrix},
       \qquad Q=\begin{pmatrix}a&0\\-x&0\end{pmatrix}.             \tag{1}
\]
The following conditions are equivalent.

1. \(x\) is regular in \(A\).
2. \(PS\) is projective as a right module.
3. \(PS\) is flat as a right module.
4. \(P\otimes Q=0\) in \(PS\otimes_S SQ\).

The product \(PQ\) is always zero.
If \(A\) is regular, every right or left ideal of \(M_n(S_1(A))\) is flat, for every \(n\ge1\).

### Two variables

Suppose \(x,y\in A\) satisfy
\[
                         x^2=y^2=0,\qquad xyxyx\ne0.              \tag{2}
\]
In \(S=S_2(A)\) take relatively prime nonzero \(a,b\) in the central ring \(T=k[z^{\pm1},w^{\pm1}]\) with \((a,b)\ne T\).
Set
\[
          P=ax+bxy,\qquad Q=ax-byx,\qquad B=yx .
                                                                    \tag{3}
\]
Then \(PQ=0,\ QB\in SQ\), and
\[
     \xi=P\otimes QB\in\ker m_{P,Q},\qquad
                   \operatorname{ann}_T(\xi)=(a,b).                \tag{4}
\]
In particular \(PS\) and \(SQ\) are not flat on their respective sides.
The same is true with the tensor \(P\otimes Q\) as a witness to noninjectivity, without the assertion about its full annihilator.
For \(a=z-1,\ b=w-1\), both \(P,Q\) use at most the three positions \(1,z,w\).
For \(a=(z-1)^m,\ b=(w-1)^n\) the cyclic \(T\)-module in (4) has dimension \(mn\) over \(k\).

Suppose now that \(A\) is a unital adjoint-closed subalgebra of the operators affiliated to a finite von Neumann algebra, with \(k=\mathbb Q\) or \(\mathbb C\).
Use \(z^*=z^{-1}, w^*=w^{-1}\).
One can take \(y=x^*\) for every nonzero square-zero \(x\).
In (4) one can also use the positive generators \(P^*P,QQ^*\) and the tensor
\[
                  P^*P\otimes QBQ^* .                              \tag{5}
\]
It has the same annihilator in \(T\).
In (1), vanishing of \(P^*P\otimes QQ^*\) for the corresponding principal ideals gives the very same test for regularity.

### Group applications

Use \(U_H=L^0(\mathcal N(H))\) in the left regular representation, \(D_H=\operatorname{Div}_{U_H}(\mathbb CH)\), \(D_{\mathbb Q}(H)=\operatorname{Div}_{U_H}(\mathbb QH)\), and let \(R_H\) be the \(*\)-regular closure of \(\mathbb CH\) in \(U_H\).
For each ring \(S\) below, consider the condition that all principal right ideals of \(S\) are flat.
Equivalently in each group test below, one can require injectivity of \(m_{P,Q}\) for all \(P,Q\), or just for all positive generators \(P^*P,QQ^*\).

* For any finitely generated \(H\), the condition on \(M_2(S_1(D_H))\) is equivalent to complete deletion of the local test in [A0003](../tasks/Yin_T_A0003_v3.md#contract).
  For each \(x\in D_H\), (1) tests exactly whether \(\pi_{\ker x}\in D_H\).
* For each torsion-free \(H\), the condition on \(S_2(\mathbb CH)=\mathbb C[H\times\mathbb Z^2]\) is equivalent to \(\mathbb CH\) being a domain.
  In the test over **all** torsion-free groups, a failure of [A0002](../tasks/Yin_T_A0002_v1.md#contract) gives (3)–(4) over \(\mathbb Q\) and over \(\mathbb C\) with both \(P,Q\) signed integral, meaning that all nonzero group coefficients are \(1\) or \(-1\).
  The group in this last assertion may change.
* For each finitely generated torsion-free \(H\), put \(F=H*\langle u\rangle\) with a free infinite cyclic factor.
  Complex strong Atiyah for \(H\) is equivalent to the condition on \(S_2(R_F)\).
  It is also equivalent to the **conjunction** of the conditions on
  \[
                   M_2(S_1(D_H))\qquad\text{and}\qquad S_2(D_F).
                                                                    \tag{6}
  \]
  In the test of (6) one needs only (1) and the three-position pairs (3).
* Over all finitely generated torsion-free \(H\), [A0001](../tasks/Yin_T_A0001_v1.md#contract) is equivalent to the condition on \(S_2(D_{\mathbb Q}(H))\) alone.
  If it fails, one may take \(x,y\) in (3) to be the two opposite off-diagonal matrix units of a unital copy of \(M_2(\mathbb Q)\) for a possibly different \(H\).
  Even \(P\otimes Q\) then has central annihilator \((a,b)\).

In particular, one Laurent variable with a matrix amplification detects regularity.
Two variables can detect square-zero elements even in a regular ring.
These statements do not decide whether a torsion-free group violates any of the three tests.

## Argument

### Testing a pure tensor

Write \(K=\{c\in S:Pc=0\}\).
The right module \(PS\) is \(S/K\), so for \(d\in S\)
\[
     P\otimes dQ=0
       \quad\Longleftrightarrow\quad
     dQ\in K(SQ)
       \quad\Longleftrightarrow\quad
     \exists\,c\in S,\quad Pc=0,\quad cQ=dQ.                         \tag{7}
\]
Indeed \(K\) is a right ideal, so a finite sum of terms \(c_i s_i Q\) with \(c_i\in K\) has this form.
If \(PS\) is flat, tensoring \(SQ\hookrightarrow S\) shows that \(m_{P,Q}\) is injective.
The same is true if \(SQ\) is flat, by using \(PS\hookrightarrow S\).

In the affiliated setting all the Laurent rings embed in the affiliated algebra after tensoring the von Neumann algebra with the regular algebra of the corresponding free abelian group.
For a finite sum with coefficients \(d_i\), right multiplication by
\((1+\sum_i d_i^*d_i)^{-1/2}\)
makes the coefficients bounded without losing injectivity.
Acting on an arbitrary vector tensored with the identity vector of the abelian group, the distinct Laurent monomials give mutually orthogonal components.
This is the [subgroup coordinate calculation](Yin_C_A0158_v3.md#subgroup-and-cyclic-coordinates), also valid for finite matrices.
Properness of the involution gives \(Pc=0\) exactly when \(P^*Pc=0\).
It also gives \(cQ=dQ\) exactly when \(cQQ^*=dQQ^*\), by multiplying the latter difference by \((c-d)^*\) on the right.
Thus (7) for a specified \(d\) has precisely the same answer after changing to the two positive generators.

### A split kernel in one variable

Apply (7) with \(d=1\) to (1).
Write \(c=(c_{ij})\).
The second column of \(Pc=0\) gives \(xc_{12}+a c_{22}=0\).
Taking the coefficient of \(a\) at \(z=1\) gives \(c_{22}(1)=-x c'_{12}(1)\).
Here only reduction modulo \(a^2\) is needed, including in positive characteristic.
At \(z=1\) the second row of \(cQ=Q\) gives \(c_{22}(1)x=x\).
It follows that \(x(-c'_{12}(1))x=x\).

Conversely, if \(xdx=x\), then
\[
                      c=\begin{pmatrix}
                          1-dx&-ad\\0&xd
                        \end{pmatrix}
\]
satisfies \(Pc=0\).
On any column \((v,r)^{\mathsf T}\) with \(xv+ar=0\) it acts by the identity.
Indeed the first coordinate is \(v-d(xv+ar)=v\), and \(a(1-xd)r=-(1-xd)xv=0\) implies \(xdr=r\) since \(a\) acts injectively.
Thus left multiplication by \(c\) splits off the kernel of \(S\to PS\) as a direct summand.
The quotient \(PS\) is projective, hence flat, and flatness implies the tensor condition by (7) and \(PQ=0\).
This proves all the implications.

For completeness let \(A\) be regular.
Then so is \(M_n(A)\) and every module over a regular ring is flat, as in [Reich, Definition 12.1(i), (iii)–(v) and Proposition 12.2(i), p. 95](../literature/pdf/Rei98.pdf#page=99).
One way to see the module assertion is to test tensor injectivity on inclusions in free modules.
Every finitely generated submodule of a finite free module is a summand by taking an inner inverse to a rectangular generator matrix, available by [matrix regularity](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions) or by splitting one coordinate at a time.
For the latter argument the image in the first coordinate is a finitely generated right ideal, hence a summand.
Indeed \(xA=xdA\) with \(xd\) idempotent, and after splitting a summand \(eA\) the next generator contributes \((1-e)yA\), itself a summand of \((1-e)A\).
Split the coordinate image back into the submodule, shear its graph off the remaining coordinates, and apply induction to the finitely generated kernel.
The left module argument uses the opposite ring.
Every tensor has finite support, so the resulting injectivity holds for all inclusions in free modules.
For an arbitrary inclusion use a free module mapping onto the larger module, take the preimage of the smaller one and use right exactness on the common kernel.

Write \(C=M_n(A)\), \(S=C[z^{\pm1}]\).
Every right \(S\)-module \(M\) has the exact sequence
\[
  0\longrightarrow M\otimes_C S
    \xrightarrow{\ \Delta\ } M\otimes_C S
    \xrightarrow{\ \mu\ } M\longrightarrow0,\quad
  \Delta(m\otimes s)=m\otimes zs-mz\otimes s,\quad
  \mu(m\otimes s)=ms .
\]
Injectivity follows by the highest power, and the cokernel relation moves every power, positive or negative, to \(M\).
Both induced modules are flat over \(S\) by associativity of tensor products and flatness over \(C\).
For a right ideal \(I\) take \(M=S/I\) and pull back \(\mu\) along \(S\to M\).
The pullback is flat since the surjection to \(S\) splits and its kernel is the first induced module.
Its other projection has kernel \(I\) and flat quotient the second induced module, so \(I\) is flat.
For instance this last implication follows by tensoring with a monomorphism, using exactness on the left in both rows because the quotient is flat.
The opposite-ring proof applies to left ideals.
This proves the stated one-variable bound without any coherence assumption.

### The two central relations

In (3), the cross terms of \(PQ\) cancel, and the two other terms vanish by \(x^2=y^2=0\).
Put \(d=xy+yx\).
Then
\[
        QB=dQ,\qquad QyQ=aQB,\qquad Q^2=-bQB .
\]
Since \(P(Qy)=P(-Q)=0\), (7) shows that \(a,b\) kill \(\xi\).
To prove the reverse inclusion let \(f\in T\) kill it and find \(c\in S\) with
\[
               a x c + b xy c=0,\qquad
               a(c x-f x B)-b(c B-f B^2)=0.                       \tag{8}
\]
The Laurent ring \(T\) is a unique factorization domain and \(S\) is a free \(T\)-module on a \(k\)-basis of \(A\).
Consequently \(a u+b v=0\) in \(S\) implies \(u\in bS,\ v\in aS\), by coprimality in every coordinate.
Reducing (8) modulo \((a,b)S\) gives \(xc=0\) and \(cB=fB^2\) there.
Hence \(f xB^2=0\) in that quotient.
Since \(xB^2=xyxyx\ne0\), some \(k\)-linear functional on \(A\) takes it to \(1\), and applying that functional coefficientwise gives \(f\in(a,b)\).
The same reasoning proves (5) by (7), with the same \(d\) and its multiples \(fd\).

For \(P\otimes Q\) use \(d=1\) in (7).
Its vanishing would force \(xc=0\) and \(cB=B\) modulo the proper ideal, contradicting \(xB\ne0\).
For opposite matrix units \(x=e_{12}, y=e_{21}\), one has \(QB=Q\), so (4) applies to this tensor itself.
The dimension assertion follows from the basis \((z-1)^i(w-1)^j\), \(0\le i<m,\ 0\le j<n\), of the quotient, since \(z,w\) are units already in the truncated polynomial ring.
Finally for nonzero square-zero affiliated \(x\), the choice \(y=x^*\) gives \(xB^2=x(x^*x)^2\ne0\) by polar decomposition.

### Division, regularity and free products

For \(x\in D_H\), an inner inverse \(d\in D_H\) gives \(e=1-dx\), whose image on affiliated columns is the kernel of \(x\).
Thus \(ee^*\) has support \(p=\pi_{\ker x}\), and \(x^*x+ee^*\) is an affiliated unit.
The identity \(p=ee^*(x^*x+ee^*)^{-1}\) gives \(p\in D_H\).
Conversely if \(p\in D_H\), the element \((x^*x+p)^{-1}x^*\) is an inner inverse in \(D_H\).
These formulas use only division closure, including when \(x\) is unbounded, as in the [scalar annihilator criterion](Yin_C_A0133_v1.md#decision-scalar-annihilators).
By the [unrestricted finite-rank criterion](Yin_C_A0131_v1.md#which-rationality-is-detected), regularity for all \(x\in D_H\) is exactly complete deletion, giving the first group test by (1).

A domain stays a domain under either Laurent extension by the largest term in lexicographic order.
Every nonzero principal right ideal in a domain is free on its generator.
For a torsion-free \(H\), if \(\mathbb CH\) is not a domain it contains a nonzero square-zero element by the [fixed-group primeness argument](Yin_C_A0095_v1.md#from-a-single-element-back-to-a-domain).
This proves the second test, using \(y=x^*\).

For its signed assertion first use [coefficient alternation](Yin_C_A0096_v1.md#decision-alternating-coefficients) to obtain nonzero signed \(r,s\) with \(rs=0\) in the integral group ring of a finitely generated torsion-free group \(K\).
In \(K*\langle v\rangle*\langle l\rangle\) take \(x=svr\) and \(y=l x l^{-1}\).
Every label of \(x\) is nonidentity and signed with no repetitions by the position of \(v\).
The same is true of \(y\).
The two subgroups \(K*\langle v\rangle\) and \(l(K*\langle v\rangle)l^{-1}\) generate their free product by reduced words.
Thus all alternating products of \(x,y\) are nonzero and signed by uniqueness of the reduced syllables, while \(x^2=y^2=0\).
The supports of \(x,xy,yx\) are disjoint.
Taking \(a=z-1,\ b=w-1\) proves the signed assertion even at the common Laurent position \(1\).
All groups used are torsion-free by free-product normal forms, since a cyclically reduced word of length at least two has powers of unbounded length.
This construction makes no assertion that the changed group is amenable.

For the third test, if \(H\) satisfies complex strong Atiyah, then so does \(F\).
Apply the [graph theorem with division coefficients](Yin_C_A0399_v1.md#the-condition-on-a-single-incidence) with one trivial edge.
Indeed the infinite cyclic vertex has the usual Laurent fraction field, and for a trivial edge every input projection is already a complex matrix, hence itself the unique optimizer for \(0<t<1\) in both vertex rings.
To see uniqueness, increasing the intersection trace toward the trace of the input gains weight \(1-t>0\), while any dimension beyond that intersection costs \(t>0\).
By the [torsion-free division criterion](../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface), both \(D_H,D_F\) are division rings and agree with the respective regular closures.
Thus the required flatness follows from the one-variable result and the domain property.

If strong Atiyah fails for \(H\), then \(D_H\) contains a nonzero \(x\) which is not an affiliated unit.
Otherwise \(D_H\) would be a division ring by division closure.
Its kernel projection \(p\) satisfies \(0<\tau_H(p)<1\) and belongs to \(R_H\).
All these operations and inclusions are preserved in \(U_F\) by [subgroup inclusion](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients).
Now \(p u(1-p)\in R_F\) is square-zero and nonzero.
Indeed the trace of its squared modulus is \(\tau_H(p)(1-\tau_H(p))\), since \(u^{-1}pu\) and \(1-p\) are supported in subgroups intersecting in the identity and the trace pairing is the Fourier inner product.
This contradicts flatness in the two-variable test with \(R_F\).
For (6), either \(p\notin D_H\), when (1) detects the failure, or \(p\in D_H\), when this same square-zero element belongs to \(D_F\).
This use of the free factor also works for central \(p\).

Finally under universal complex strong Atiyah every \(D_{\mathbb Q}(H)\) is a subring of a division ring.
In case of failure the [matrix-unit consequence of the nullity construction](Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) supplies the indicated rational matrix units in an actual division closure, proving the last equivalence.
None of the tests replaces \(S_i(D_H)\) by the full division closure of \(\mathbb C[H\times\mathbb Z^i]\).
Even \(z-1\) is inverted in that larger ring, which would remove the test at \(z=1\).

### Sources and limits

This calculation for Yin on 2026-12-12 UTC takes the [finite-extension tensor calculation](Yin_C_A0036_v4.md#scalar-idempotents-and-a-tensor-calculation) and the [principal ideal obstruction over the affiliated ring](../ledger/Yin_L_A0077_v1.md#the-obstruction-for-one-principal-right-ideal) as starting points.
Here both ideals are internal to the finite Laurent ring.
A search on flat principal ideals, polynomial extensions of regular rings and weak dimension motivated checking the bound in one variable.
The module calculations are given above and use no classification of polynomial rings.
The test (1) still ranges over the actual division closure.
The two-variable construction gives a specific obstruction from a supposed counterexample, without proving that the obstruction is absent.

## Assessment history

### Decision laurent-ideals

| Field | Value |
| --- | --- |
| date | 2026-12-12T22:49 |
| status | open |
| reason | The tensor calculations and their exact group tests await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All four group tests, the two tensor calculations, flatness, positivity, integer coefficients and central annihilators with their stated quantifiers. |
| argument | [Proof](#argument) | Whole proof of (1)–(8), the split kernel, induced modules, finite support and both uses of free products. |
| dependency | [Affiliated coefficients](Yin_C_A0158_v3.md#subgroup-and-cyclic-coordinates) | Common multiplier and independence in the actual finite Laurent extension, repeated for general coefficient algebras. |
| dependency | [Kernel projection](Yin_C_A0133_v1.md#decision-scalar-annihilators) | Recovery by a positive inverse and regularity, repeated here for one element. |
| dependency | [Unrestricted equation](Yin_C_A0131_v1.md#which-rationality-is-detected) | Exact equivalence with membership of all scalar kernel projections in the division closure. |
| dependency | [Primeness](Yin_C_A0095_v1.md#from-a-single-element-back-to-a-domain) | Nonzero square-zero element in the same torsion-free group algebra on failure of the domain property. |
| dependency | [Alternation](Yin_C_A0096_v1.md#decision-alternating-coefficients) | Signed zero products after passage to finite direct powers. |
| dependency | [Free-product integrality](Yin_C_A0399_v1.md#the-condition-on-a-single-incidence) | Arbitrary two torsion-free vertices with integral ranks and the trivial edge. |
| dependency | [Division criterion](../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) | Equivalence of complex strong Atiyah with the division-ring property of the actual division closure. |
| dependency | [Subgroup inclusion](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Preservation of relative inverses and ordinary affiliated units in the free product. |
| dependency | [Matrix units](Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) | Unital rational two-by-two matrix units after changing the group on failure of the universal statement. |

### Decision reviewed-laurent-ideals

| Field | Value |
| --- | --- |
| date | 2026-12-12T22:58 |
| status | proved |
| reason | Independent review confirms the splitting in one variable, the exact central annihilator in two variables, both positive tests and the distinct group quantifiers. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All four group tests, the two tensor calculations, flatness, positivity, integer coefficients and central annihilators with their stated quantifiers. |
| argument | [Proof](#argument) | Whole proof of (1)–(8), the split kernel, induced modules, finite support and both uses of free products. |
| dependency | [Affiliated coefficients](Yin_C_A0158_v3.md#subgroup-and-cyclic-coordinates) | Common multiplier and independence in the actual finite Laurent extension, repeated for general coefficient algebras. |
| dependency | [Kernel projection](Yin_C_A0133_v1.md#decision-scalar-annihilators) | Recovery by a positive inverse and regularity, repeated here for one element. |
| dependency | [Unrestricted equation](Yin_C_A0131_v1.md#which-rationality-is-detected) | Exact equivalence with membership of all scalar kernel projections in the division closure. |
| dependency | [Primeness](Yin_C_A0095_v1.md#from-a-single-element-back-to-a-domain) | Nonzero square-zero element in the same torsion-free group algebra on failure of the domain property. |
| dependency | [Alternation](Yin_C_A0096_v1.md#decision-alternating-coefficients) | Signed zero products after passage to finite direct powers. |
| dependency | [Free-product integrality](Yin_C_A0399_v1.md#the-condition-on-a-single-incidence) | Arbitrary two torsion-free vertices with integral ranks and the trivial edge. |
| dependency | [Division criterion](../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) | Equivalence of complex strong Atiyah with the division-ring property of the actual division closure. |
| dependency | [Subgroup inclusion](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Preservation of relative inverses and ordinary affiliated units in the free product. |
| dependency | [Matrix units](Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) | Unital rational two-by-two matrix units after changing the group on failure of the universal statement. |
| review | [Whole independent finding](../audits/reviews/Yin_R_A0343_v1.md#whole-finding) | All statements, arguments, exact source uses and restrictions on the group and the Laurent rings. |

## Current assessment

[Selected decision](#decision-reviewed-laurent-ideals)

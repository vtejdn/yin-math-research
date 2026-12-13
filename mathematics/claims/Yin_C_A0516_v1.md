---
author: Yin
---

# Both logarithmic tails in the regular closure and the coefficient field for free products

This project deduction was developed for Yin by the delegated researcher on 13 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract), [S13](../strategies/Yin_S_A0013.md#route) and [S24](../strategies/Yin_S_A0024.md#route).
The [Schur system of C347](Yin_C_A0347_v3.md#an-actual-linear-system-and-its-spectral-comparison) controls small positive singular values when the auxiliary system has an affiliated inverse.
We use the [graph equations of C158](Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems) to allow arbitrary relative inverses and auxiliary kernels.
The input and output coordinates give separate estimates at infinity and at zero.
A bounded search that day for determinant class, regular closures, relative inverses and logarithmic integrability in group algebras located no external result used for this extension.

## Statement

Let \(J\) be a discrete group.
Use left convolution, \(M=\mathcal N(J)\) with group trace \(\tau\), \(U=L^0(M)\) and the trace \(\operatorname{tr}\) obtained by summing \(\tau\) on matrix diagonals.
For a conjugation-stable subfield \(K\subseteq\mathbb C\), let \(R_K(J)\) be the actual [\(*\)-regular closure](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions) of \(KJ\) in \(U\).
We use finite expressions with relative inverses, without rank completion.
For an affiliated matrix \(X\) put \(n_X(S)=\operatorname{tr}\mathbf 1_S(|X|)\) for Borel \(S\subseteq[0,\infty)\), and let
\[
             L_\pm(X)=\int_{(0,\infty)}\max(0,\pm\log t)\,dn_X(t).
\]
For bounded \(X\) write \(\mathcal P(X)=L_+(X)-L_-(X)\) as in the [omitted-zero convention](../audits/literature/Luc22/Yin_U001.md#luc22-kernel-removed-determinant).
For a subring \(S\subseteq\mathbb C\) write \(\mathrm{DC}_S(J)\) for finiteness of \(L_-\) for every finite matrix over \(SJ\).
Rectangular matrices can be padded with zeros, and clearing scalar denominators gives \(\mathrm{DC}_{\mathbb Z}(J)\Longleftrightarrow\mathrm{DC}_{\mathbb Q}(J)\).

### Regular closure and scalar extension

For each finite rectangular \(X\) over \(R_K(J)\) there are two bounded finite matrices \(B_x,B_y\) over \(KJ\), independent of \(t>0\), such that
\[
 \begin{split}
 n_X((0,t])&\le n_{B_y}\big((0,t/\sqrt{1+t^2}]\big),\\
 n_X([t,\infty))&\le n_{B_x}\big((0,1/\sqrt{1+t^2}]\big).
 \end{split}                                                                  \tag{1}
\]
For \(K=\mathbb Q\) one can take both matrices integral.
In particular \(L_-(X)\le L_-(B_y)\) and \(L_+(X)\le L_-(B_x)\).

Write \(F_K(J)=R_K(J)\cap\mathbb C\) and use \(\overline{F_K(J)}^{\,\mathrm{alg}}\) for the field of all elements of \(\mathbb C\) algebraic over this field.
The following are equivalent.

1. \(\mathrm{DC}_K(J)\).
2. Every finite rectangular matrix over \(R_K(J)\) has \(L_++L_-<\infty\).
3. \(R_K(J)\subseteq M^\Delta=\{a\in U:\tau\log^+|a|<\infty\}\), with \(\log^+0=0\).
4. \(\mathrm{DC}_{\overline{F_K(J)}^{\,\mathrm{alg}}}(J)\).

No condition on ranks or torsion is imposed in these assertions.

### Applications to graphs and free products

For a [connected graph of groups with finite edges](Yin_C_A0515_v1.md#statement), suppose each vertex group \(J\) has \(\mathrm{DC}_{\mathbb Z}(J)\).
Suppose there is a common algebraically closed, conjugation-stable \(k\subseteq\mathbb C\) contained in \(\overline{F_{\mathbb Q}(J)}^{\,\mathrm{alg}}\) for every vertex, and every coefficient automorphism of \(\mathbb C\) fixing \(k\) preserves the ranks of all complex group-ring matrices at every vertex.
Then the fundamental group \(G\) has \(\mathrm{DC}_k(G)\), hence \(\mathrm{DC}_{\mathbb Z}(G)\).
In particular, invariance under all automorphisms fixing the algebraic numbers suffices with the integral vertex hypothesis.

Now let \(G=*_{v}J_v\) where at least two factors are nontrivial, each \(J_v\) is torsion-free and every complex group-ring matrix at every factor has integer rank.
For such a group \(J\), use the [coordinate field \(E(J)\) of C496](Yin_C_A0496_v1.md#statement).
It is generated over \(\mathbb Q\) by the coefficients in all relations \(y=\sum_i c_i x_i\) with \(x_i,y\) in the [division closure](../audits/literature/MSY23/Yin_U003.md#definitions-47-and-410-two-closures-in-one-ambient-algebra) \(D_{\mathbb Q}(J)\) of \(\mathbb QJ\) in the affiliated ring and the \(x_i\) linearly independent over \(\mathbb C\).
Let \(E\) be the compositum inside \(\mathbb C\) of the \(E(J_v)\) and \(k=\overline E^{\,\mathrm{alg}}\).
Then
\[
 \begin{split}
   E(G)&=D_{\mathbb Q}(G)\cap\mathbb C=E,\\
   \mathrm{DC}_{\mathbb Z}(G)&\quad\Longleftrightarrow\quad
                      \mathrm{DC}_{k}(J_v)\quad\text{for every }v .           \tag{2}
 \end{split}
\]
In particular a free product of arbitrarily many copies of one torsion-free ICC group with integer complex ranks and integral determinant class has integral determinant class.
Here ICC means that every nonidentity element has infinite conjugacy class.
The same applies to a free product of subgroups of a common such group.
For distinct factors in (2), integral determinant class of each factor gives the scalar extension in part 4 above separately.
The argument leaves open whether each factor must admit the extension to the joint field \(k\).

## Argument

### A single graph for both tails

Write \(X\) as an \(m\)-by-\(p\) matrix.
Apply the [finite systems argument of C399](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) with initial ring \(KJ\).
There is a finite matrix \(D\) over \(KJ\) with designated input and output coordinates \(x,y\) such that the coordinate image of its kernel on right affiliated columns is exactly
\[
                      \{(x,Xx):x\in U^p\}.                                    \tag{3}
\]
For clarity, addition and multiplication of scalar expressions use sums of outputs and composition of the equations, with separate auxiliary coordinates.
Treat each expression and its adjoint together.
The graph of the relative inverse of \(a\), applied to \(v\), is given by imposing
\[
                      y=a^*w,\qquad a^*(ay-v)=0
\]
with a new variable \(w\).
Indeed the first equation puts \(y\) on the initial support of \(a\), and the second prescribes \(ay\) as the projection of \(v\) onto its range module.
The relative inverse solves these equations since \(a^*U\) is the initial support module.
The adjoint is the relative inverse of \(a^*\).
These are the [relative inverse identities of JZ19](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions) in the actual \(*\)-regular ring.
Using the scalar equations entrywise with output sums gives (3).
For \(K=\mathbb Q\), clear denominators in \(D\) before continuing.
There is no uniqueness requirement on the auxiliary variables.

Let \(P=\pi_{\ker D}\), let \(J_x,J_y\) select the disjoint coordinate blocks and stack them in the matrix \(J_0\).
The right module of \(P\) is the affiliated kernel of \(D\).
In particular (3) identifies the left support of \(J_0 P\) with the graph projection \(Q\) of \(X\).
Explicitly the bounded isometry
\[
         V=\binom{I}{X}(I+X^*X)^{-1/2}
\]
has image projection \(Q=VV^*\).
Its affiliated image is exactly (3) because the right factor has an affiliated inverse.
Thus \(J_0 P J_0^*\le Q\) with equal supports, by contractivity of the coordinate selection.
Taking the two diagonal blocks gives
\[
 \begin{split}
          J_x P J_x^*&\le (I+X^*X)^{-1},\\
          J_y P J_y^*&\le X(I+X^*X)^{-1}X^* .
 \end{split}                                                                  \tag{4}
\]
In both comparisons the supports agree.
For positive operators with equal support, their compressions have equal kernels since the original quadratic forms vanish on precisely the same vectors.
Equivalently the two left supports in (4) are the entire input projection and the left support of \(X\), respectively.
No closed Hilbert space image of \(J_0P\) is required.

For bounded positive \(A\le B\) with the same support, the trace of \(\mathbf 1_{(0,u]}(B)\) is at most that of \(\mathbf 1_{(0,u]}(A)\).
Otherwise, inside the common support, the former subspace meets the spectral subspace of \(A\) in \((u,\infty)\) nontrivially by the dimension formula, contradicting the quadratic forms.
By polar decomposition, \(X(I+X^*X)^{-1}X^*\) has on the positive half-line the spectral distribution of \(|X|^2/(I+|X|^2)\).
Using the second comparison in (4) and taking square roots of the spectral thresholds gives
\[
              n_X((0,t])\le n_{J_yP}\big((0,t/\sqrt{1+t^2}]\big).
\]
The decreasing function \(u\mapsto(1+u^2)^{-1/2}\) in the first comparison gives
\[
              n_X([t,\infty))\le n_{J_xP}\big((0,1/\sqrt{1+t^2}]\big).
\]
The value at zero is one here and is excluded by \(t>0\).

For \(i=x,y\) put \(B_i=\binom{D}{J_i}\).
The restriction of \(B_i\) to \(P\) has the singular values of \(J_iP\) off zero.
This restriction contains the whole kernel of \(B_i\) in its domain.
The trace of its singular subspace in \([0,a]\) is at most \(n_{B_i}([0,a])\), since that subspace cannot meet the singular subspace of \(B_i\) in \((a,\infty)\) nontrivially.
Subtract the equal kernel dimensions before extending by zero outside \(P\).
This gives \(n_{J_iP}((0,a])\le n_{B_i}((0,a])\) and proves (1).

In the first inequality of (1) take \(t=e^{-u}\), in the second \(t=e^u\), and integrate over \(u>0\).
Both right-hand thresholds are at most \(e^{-u}\).
Integration of the nonnegative spectral counts gives the two asserted logarithmic estimates.
For either \(B_i\) the upper bound can also be written
\[
       L_-(B_i)\le \operatorname{rk}(B_i)\log\max(1,\|B_i\|)
                                                 -\mathcal P(B_i).
\]

### Scalar and matrix logarithms

The first condition of the equivalence now gives the second, and the second gives the third by restriction to scalar matrices.
Conversely assume the third.
For any finite matrix \(X\) over \(R_K(J)\), its relative inverse has entries in the same ring by [matrix regularity](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions).
Use a square off-diagonal embedding for a rectangle.
By the [logarithmic ring property of Haagerup and Schultz](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms), positive logarithmic integrability of entries gives the same for the matrices, by placing each entry in one corner and summing.
The cited unit checks this ring property from the fraction argument for finite tracial von Neumann algebras.
On the supports, the singular values of the relative inverse have the reciprocal distribution by polar decomposition.
Thus both logarithmic parts are finite away from zero, proving the second condition and in particular the first.

The scalar intersection \(F_K(J)\) is a conjugation-stable field because the ring contains adjoints and the actual inverses of all its elements invertible in \(U\).
It contains \(K\) and the scalar intersection of \(D_K(J)\) by the same inverse property.
Under the second condition every matrix over \(F_K(J)J\) is of determinant class since its entries belong to \(R_K(J)\).

Determinant class of bounded group-ring matrices passes from any coefficient field \(F\) to each algebraic extension inside \(\mathbb C\).
For a simple extension \(F(\theta)\) replace each coefficient by its matrix of multiplication on the power basis, as in the [number field calculation of C352](Yin_C_A0352_v1.md#one-lower-bound-for-all-scalar-multiples).
Over \(\mathbb C\) this gives the direct sum of the coefficient transforms at all conjugates over \(F\), up to bounded invertible scalar changes of coordinates on the two sides.
Indeed the minimal polynomial is separable in characteristic zero and evaluation at its roots is an invertible Vandermonde matrix intertwining all the multiplication operators.
Such changes preserve determinant class by comparing Gram matrices on their common support for a left multiplier, then taking adjoints for a right multiplier.
Each summand therefore has determinant class, including the original matrix.
This needs no equality of ranks at the conjugates.
Iterate over the finitely many coefficients of the given matrix.
This proves the fourth condition, which implies the first by inclusion.

### The common scalar field

Under the graph hypotheses, the fourth condition with \(K=\mathbb Q\) gives \(\mathrm{DC}_k(J)\) at each vertex.
The [two properties in C515](Yin_C_A0515_v1.md#statement) give the asserted transfer, including for groups with torsion.
Each field \(\overline{F_{\mathbb Q}(J)}^{\,\mathrm{alg}}\) contains the algebraic numbers, which gives the particular case.

For (2), the free product \(G\) is torsion-free by cyclic reduction of words.
Every nonidentity element of a factor has infinitely many conjugates by powers of a nonidentity element in another factor.
For a cyclically reduced word of syllable length at least two, conjugate by powers of a nonidentity element in its first factor.
The last syllable is in a different factor, and except for at most one power the first syllable combines with that power without cancellation.
The new last syllables distinguish the conjugates.
This proves the ICC assertion for \(G\).

Complex ranks on \(G\) are integers.
Indeed the [two-row reduction and (10) of C515](Yin_C_A0515_v1.md#the-graph-cuts-and-coefficient-automorphisms) for an ordinary free product use scalar matrix projections whose traces are integers and restricted matrices over the two complex factor rings.
The maximum is attained, so nullities and ranks are integers after undoing the identity summands.
Finite iteration and subgroup inclusion handle any number of factors.

By [C496, part 1](Yin_C_A0496_v1.md#decision-reviewed-coordinate-fields), the rank-preserving coefficient automorphisms of a torsion-free group with integer complex ranks are precisely those fixing its coordinate field pointwise.
For \(G\) they are exactly the automorphisms preserving the ranks at each factor.
One direction uses restriction by right coset decomposition.
For the other, the idempotent argument in [C515](Yin_C_A0515_v1.md#the-graph-cuts-and-coefficient-automorphisms) works for each single automorphism preserving the two factor ranks, with inverse also preserving them, independently of any chosen coefficient field.
The free product has the stated property by iteration over the finitely many factors used.
Hence
\[
            \operatorname{Aut}(\mathbb C/E(G))
               =\bigcap_v\operatorname{Aut}(\mathbb C/E(J_v))
               =\operatorname{Aut}(\mathbb C/E).
\]
Taking fixed fields gives \(E(G)=E\) by the [fixed-field argument of C7](Yin_C_A0007_v10.md#scalars-in-the-division-closure-on-a-sofic-group).
Here an element algebraic outside the given field admits a distinct conjugate, and a transcendental element can be translated in a transcendence basis.
Each embedding so obtained extends to an automorphism of \(\mathbb C\).
Since \(G\) is ICC, [C496](Yin_C_A0496_v1.md#the-icc-case) gives \(E(G)=D_{\mathbb Q}(G)\cap\mathbb C\).
Each \(E(J_v)\) is real by the same Claim, so \(k\) is conjugation stable.

If \(G\) has integral determinant class, then \(E\subseteq F_{\mathbb Q}(G)\) and the fourth condition gives \(\mathrm{DC}_k(G)\).
Right coset decomposition gives \(\mathrm{DC}_k(J_v)\) for every \(v\).
Conversely, assuming these latter properties, every coefficient automorphism fixing \(k\) fixes each \(E(J_v)\) and preserves ranks there by C496.
Apply C515 to the free product to obtain \(\mathrm{DC}_k(G)\), proving (2).

For copies of an ICC group \(J\) in (2) we have \(E=E(J)=D_{\mathbb Q}(J)\cap\mathbb C\), so the fourth condition on \(J\) already gives the required \(\mathrm{DC}_k(J)\).
A free product of subgroups of such a group embeds by normal form in a free product of copies, and determinant class passes to subgroups.
The cases of zero or one nontrivial factor in these last assertions are immediate.

## Current assessment

[Selected decision](#decision-reviewed-regular-logarithms)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-13T23:29 |
| status | open |
| reason | The two spectral comparisons, the regular closure criterion and the common field for free products await independent proof review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Spectral estimates (1) at all positive thresholds, equivalence for the actual regular closure, scalar extension and the graph and free product assertions. |
| argument | [Argument](#argument) | Affiliated graph images, Gram compressions with their exact kernels, both logarithmic integrals, field extension and the joint rank field. |
| dependency | [C158 v2](Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems) | Equations for a relative inverse on affiliated columns, allowing auxiliary kernels. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) | Finite systems over the initial unital star subring for (3). |
| dependency | [JZ19](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions) | Relative inverses, their iteration and the matrix regularity needed for the third condition. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Ring property of the logarithmic class for finite tracial algebras and finite matrices. |
| dependency | [C515](Yin_C_A0515_v1.md#argument) | Finite-edge transfer of the two properties and the per-automorphism idempotent calculation for free products. |
| dependency | [C496](Yin_C_A0496_v1.md#decision-reviewed-coordinate-fields) | Coordinate fields for torsion-free groups with integer complex ranks, rank-preserving automorphisms and scalar intersection for ICC groups. |
| dependency | [C7 v10](Yin_C_A0007_v10.md#scalars-in-the-division-closure-on-a-sofic-group) | The fixed field of automorphisms over a subfield of the complex numbers, independent of soficity. |
| support | [C347 v3](Yin_C_A0347_v3.md#an-actual-linear-system-and-its-spectral-comparison) | Earlier comparison at zero for a Schur system with unique auxiliary coordinates. |
| support | [C352](Yin_C_A0352_v1.md#one-lower-bound-for-all-scalar-multiples) | Multiplication matrices in a number field, used here over general characteristic zero fields without its integral lower bound. |

### Decision reviewed-regular-logarithms

| Field | Value |
| --- | --- |
| date | 2026-12-13T23:38 |
| status | proved |
| reason | Both coordinate compressions of the graph preserve the relevant supports and are bounded by finite group-ring systems. This controls the positive and negative logarithms and permits scalar extension. The free product criterion requires the common field. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Spectral estimates (1) at all positive thresholds, equivalence for the actual regular closure, scalar extension and the graph and free product assertions. |
| argument | [Argument](#argument) | Affiliated graph images, Gram compressions with their exact kernels, both logarithmic integrals, field extension and the joint rank field. |
| dependency | [C158 v2](Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems) | Equations for a relative inverse on affiliated columns, allowing auxiliary kernels. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) | Finite systems over the initial unital star subring for (3). |
| dependency | [JZ19](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions) | Relative inverses, their iteration and the matrix regularity needed for the third condition. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Ring property of the logarithmic class for finite tracial algebras and finite matrices. |
| dependency | [C515](Yin_C_A0515_v1.md#argument) | Finite-edge transfer of the two properties and the per-automorphism idempotent calculation for free products. |
| dependency | [C496](Yin_C_A0496_v1.md#decision-reviewed-coordinate-fields) | Coordinate fields for torsion-free groups with integer complex ranks, rank-preserving automorphisms and scalar intersection for ICC groups. |
| dependency | [C7 v10](Yin_C_A0007_v10.md#scalars-in-the-division-closure-on-a-sofic-group) | The fixed field of automorphisms over a subfield of the complex numbers, independent of soficity. |
| support | [C347 v3](Yin_C_A0347_v3.md#an-actual-linear-system-and-its-spectral-comparison) | Earlier comparison at zero for a Schur system with unique auxiliary coordinates. |
| support | [C352](Yin_C_A0352_v1.md#one-lower-bound-for-all-scalar-multiples) | Multiplication matrices in a number field, used here over general characteristic zero fields without its integral lower bound. |
| review | [Independent finding R459](../audits/reviews/Yin_R_A0459_v1.md#finding) | The spectral bounds, all four conditions, and the field assertions and applications with their individual hypotheses. |

---
author: Yin
---

# Two right translations and the action of a one-ended subgroup

On 27 December 2026 UTC I investigated the two right directions in [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions) as a delegated researcher for Yin.
The quotient of affiliated operators by the group ring has no nonzero finite-dimensional subspace invariant under a finitely generated one-ended subgroup.
The needed passage from the two translation equations to such a space fails for abstract modules, even with the numerical recurrence, noncommuting ratios and maximal overlap.
The example below distinguishes restriction to a single one-ended subgroup from simultaneous realization of the equations in the actual quotient.
It leaves the equality of the weights and the sign for the proposed class open.

## Statement

Let \(G\) be torsion-free and let \(H\le G\) be a finitely generated one-ended subgroup.
Then the right action of \(H\) on \(V_G=L^0(\mathcal N(G))/\mathbb CG\) has **no nonzero finite-dimensional invariant subspace**.
For the two directions of [C2063](Yin_C_A2063_v1.md#statement) this gives a sufficient condition for the nonnegative sign under the precise hypotheses below.

The identities (1)–(2) below in an abstract right module do not imply this finite-dimensional orbit condition, even with conjugate directions and noncommuting ratios containing a one-ended subgroup.
In the example, the coefficient module for the indicated one-ended subgroup embeds in the actual quotient, whereas the coefficient module for the whole ratio group cannot embed there.
We assert no realization of this example by a group-ring matrix.

## Argument

### The finite-dimensional step that would suffice

Use left convolution for a torsion-free discrete group \(G\), with its regular trace summed over the matrix diagonals.
Let \(X\in M_k(\mathbb ZG)\) and \(A\in M_{l,k}(\mathbb CG)\) both be injective on the regular Hilbert spaces, with bounded numbers of distinct labels in the collected matrices \(AX^{n_j}\) for an infinite strictly increasing sequence of positive integers.
Use the lattice, common powers and cosets of [C2057 (4)–(5)](Yin_C_A2057_v1.md#choosing-the-directions) and the notation of [C2063 (2)](Yin_C_A2063_v1.md#reduction-to-four-labels).
Suppose the right directions are precisely \(u,v\) and
\[
  \delta_n=u^n v^{-n},\qquad K=\langle\delta_n:n\ge0\rangle
\]
contains a finitely generated noncyclic one-ended subgroup \(H\).
Here \(K\) denotes the group of ratios, distinct in definition from the group of support labels in C2057.

Write \(U_G=L^0(\mathcal N(G))\) and use the right \(\mathbb CG\)-module \(V_G=U_G/\mathbb CG\), with quotient map \(\pi\).
Left multiplication by a group-ring matrix descends to these quotients.
Write \(a_{\lambda,j},b_{\lambda,j}\) for the entrywise images of \(A_{u,\lambda,j},A_{v,\lambda,j}\) from [C2063 (6)](Yin_C_A2063_v1.md#the-affiliated-coefficients-of-the-powers).
Define \(a(n)=\sum_{\lambda,j}\lambda^n n^j a_{\lambda,j}\) and likewise \(b(n)\), with \(n^0=1\).
Since \(X^{dn}v^{-n}\) has finite support, one has
\[
                    a(n)\delta_n+b(n)=0\qquad(n\ge0).                \tag{1}
\]
With \(T\) given by left multiplication by \(X^d\), one also has
\[
 T a_{\lambda,j}
   =\lambda\sum_{m\ge j}\binom mj a_{\lambda,m}u,\qquad
 T b_{\lambda,j}
   =\lambda\sum_{m\ge j}\binom mj b_{\lambda,m}v .                    \tag{2}
\]
Indeed the range property in C2063 (6) allows \(X^dD^\dagger\) to be replaced by \(D^\dagger Z\) on \(N^jD_{i,\lambda,u}\) and \(N^jD_{i,\lambda,v}\).
Expanding \(\exp(N)N^j/j!\) gives the coefficients \(\binom mj/m!\), and the left group direction passes to the right as \(u\) or \(v\).

For each left block \(i\) and root \(\lambda\), put
\[
                   e_{i,\lambda}=\sum_{w\in\Omega_i} A_{w,\lambda,0}.
\]
It would suffice that each entry of \(\pi(e_{i,\lambda})\) have a finite-dimensional span of right translates by \(H\).
Indeed the next argument would give \(e_{i,\lambda}\in M_k(\mathbb CG)\).
Then [C2063, recovering the ranks](Yin_C_A2063_v1.md#recovering-the-ranks) applies directly to these sums.
The equation \(De_{i,\lambda}=\pi_{i,\lambda}D\) gives the rank and uniqueness, finite coefficient comparison gives algebraic entries and transports them to the conjugate root, and the trace congruences give rationality.
Equality at conjugate roots yields \(\mathcal P_G(X)\ge0\) by (2) of that Claim.

### A finite-dimensional invariant space in the quotient is zero

Take a basis of such a space and lift it to a column \(B\) of \(m\) elements of \(U_G\).
For \(h\in H\) there are numerical matrices \(M_h\in\mathrm{GL}_m(\mathbb C)\) and columns \(F_h\in(\mathbb CG)^m\) with
\[
     B h=M_h B+F_h,\qquad M_{hk}=M_h M_k,\qquad
     F_{hk}=M_h F_k+F_h k .                                         \tag{3}
\]
The two composition identities follow by multiplying the first on the right by \(k\) and using independence modulo the group ring.

On a left coset \(gH\) write \([F]_y\) for the column of coefficients at \(y\) and set \(c_g(x)=-[F_x]_{gx}\) for \(x\in H\).
From (3),
\[
                    c_g(xh)-c_g(x)=-M_x[F_h]_{gxh}.                 \tag{4}
\]
For a finite symmetric generating set of \(H\), the differences on the corresponding edges are supported on finitely many edges.
Thus \(c_g\) is constant off a finite set.
Indeed deleting those edges leaves finitely many components with exactly one infinite component by one-endedness.
Equivalently, two infinite components would yield an infinite coinfinite subset with finite symmetric difference under each right translation.
Inversion converts this to the left translation convention in [Sta71 U001, ends](../audits/literature/Sta71/Yin_U001.md#ends).
Only finitely many cosets meet the supports of the \(F_h\) at the generators, and on the rest \(c_g\) is constant everywhere.

Subtract the eventual constant separately on each coset, writing \(c'_g\) for the result.
Define \(C\in(\mathbb CG)^m\) by \([C]_{gx}=M_x^{-1}c'_g(x)\) using one representative for each coset.
Equation (4) gives \(C h-M_h C=F_h\) by evaluation at \(gxh\).
Thus \((B-C)h=M_h(B-C)\).
For a nonidentity \(h\in H\) let \(p\) be the characteristic polynomial of \(M_h\).
Then \((B-C)p(h)=0\), and \(p(h)\) is invertible in \(U_G\) since \(h\) has infinite order and a nonzero polynomial is nonzero almost everywhere on the circle.
Consequently \(B=C\), as claimed.

### Why the recurrence does not supply finite-dimensionality formally

We test (1)–(2) as identities in a right group module with an endomorphism \(T\) commuting with the action.
The example even has two distinct conjugate roots for a single left direction.
All assertions about the coefficients in this example concern abstract module elements.

Let \(N\) consist of finitely supported integer sequences \(a=(a_j)_{j\in\mathbb Z}\) and an integer coordinate \(c\), with law
\[
          (a,c)(b,d)=\left(a+b,c+d+\sum_j a_j b_{j+4}\right).
\]
Bilinearity gives associativity, and the central extension of the two torsion-free abelian groups is torsion-free.
Let \(s_j\) have sequence the \(j\)-th basis vector and central coordinate zero.
The shift \(s_j\mapsto s_{j+1}\) fixing the central coordinate is an automorphism.
Take the torsion-free semidirect product \(G=N\rtimes\langle u\rangle\) with this shift given by conjugation by \(u\), and put \(v=s_0^{-1}u s_0\).
Then \(\delta_n=s_n^{-1}s_0\), so distinct times give distinct ratios and the directions are conjugate.
Write \(x=\delta_1,\ y=\delta_2,\ z=\delta_3\).
They form a basis of a free abelian subgroup of rank three by the law and their sequence coordinates.
In particular \(H=\langle x,y\rangle\) is one-ended since the lattice outside any sufficiently large square is connected.
The group \(K\) is nonabelian since \(x\) and \(\delta_4\) have nonzero commutator in the central coordinate.

For every finitely supported probability on times the overlap in [C2063 (4)](Yin_C_A2063_v1.md#an-obstruction-from-intersections-of-translates) is \(1/2\).
Indeed take the same set \(F\) at both directions, using all sequences supported in \([0,L]\) with entries of modulus at most \(R\) and \(|c|\le R^2\), for \(L\) at least the largest time.
Right multiplication by any of the finitely many ratios changes the sequence entries by at most one and the central coordinate by at most \(2R+1\).
Thus \(|F\delta_n\cap F|/|F|\to1\) for those times, and the upper bound follows from the smaller of the two set sizes.

Let \(\alpha=(3+\sqrt5)/2,\ \beta=(3-\sqrt5)/2,\ q=\beta/\alpha\).
The roots \(\alpha,\beta\) of \(t^2-3t+1\) have ratio of infinite order.
On \(W=\mathbb C(t)\) give the central coordinate trivial action and put
\[
 f\cdot u=f(q^{-1}t),\qquad f\cdot s_j=(1+q^j t)f(t).
\]
This is a right action since the multipliers commute and \(u s_j u^{-1}\) acts by \(1+q^{j+1}t\).
Consequently \(v\) acts by \(f(t)\mapsto(1+t)f(q^{-1}t)/(1+q^{-1}t)\), and \(\delta_n\) acts by multiplication by \((1+t)/(1+q^n t)\).

Take \(T=\alpha I\), only \(j=0\), and
\[
        a_\alpha=1,\quad a_\beta=t,\quad
        b_\alpha=-(1+t),\quad b_\beta=0 .
\]
Then \(a(n)=\alpha^n(1+q^n t)\) and \(b(n)=-\alpha^n(1+t)\) satisfy (1) at every time.
Equation (2) holds since \(u\) fixes \(1\) and scales \(t\) by \(q^{-1}\), while \(v\) fixes \(1+t\).
Nevertheless the two sums at the separate roots are \(-t\) and \(t\).
Every nonzero element of \(W\) has infinite-dimensional orbit span already under \(x\), because the powers of the nonconstant rational function \((1+t)/(1+qt)\) are linearly independent over \(\mathbb C\).
In particular (1)–(2) alone cannot turn these sums into elements of a finite-dimensional invariant space.

### The restriction to the one-ended subgroup and the missing global condition

The \(H\)-module generated by the four displayed coefficients embeds in the actual \(V_G\).
To see this, write \(R=\mathbb C H=\mathbb C[x^{\pm1},y^{\pm1}]\) and
\[
                     P=(1+q-qx)y-x.
\]
The action of \(R\) on \(W\) factors faithfully through \(R/(P)\).
Indeed the multiplier for \(x\) is transcendental over the constants, \(t=(1-x)/(qx-1)\) in terms of this multiplier, and the multiplier for \(y\) is \(x/(1+q-qx)\).
The quotient is the domain \(\mathbb C[x^{\pm1},(1+q-qx)^{-1}]\), since \(x,y\) are units and \(1+q-qx=x/y\) in the quotient.
Multiplication by \(qx-1\) embeds the indicated coefficient module in \(R/(P)\).
An injection \(R/(P)\to V_G\) sends the class of \(f\) to \(\pi(fP^{-1})\).
Here \(P\) is invertible in \(U_G\) by torus Fourier transformation as in [C2057](Yin_C_A2057_v1.md#an-idempotent-from-the-individual-summands).
If \(fP^{-1}\in\mathbb CG\), the identity \(f=(fP^{-1})P\) and decomposition on left cosets of \(H\) show \(fP^{-1}\in R\), proving injectivity.

There is no corresponding realization of the full module generated by the coefficients under \(K\) in \(V_G\).
In fact the additional multiplier for \(z\) gives the second annihilator
\[
                 P'=(1+q+q^2-(q+q^2)x)z-x.
\]
If a class in \(V_G\) is killed by both \(P\) and \(P'\), take a lift \(B\in U_G\) and let \(F=BP,\ F'=BP'\) belong to \(\mathbb CG\).
Then \(FP'=F'P\).
On each left coset of \(\langle x,y,z\rangle\) this is a Laurent polynomial identity.
The polynomial \(P\) is prime there by the domain computation above with \(z\) adjoined and inverted.
The image of \(P'\) modulo \(P\) has nonzero constant coefficient \(-x\) as a polynomial in \(z\).
Thus \(P\) divides each part of \(F\), giving \(B=FP^{-1}\in\mathbb CG\).

This last incompatibility rules out using the abstract example as a counterexample to the sign assertion.
The unresolved step is to exploit simultaneous finite support in the actual group ring or the specific identities of the intertwiner to control the separate root sums for general noncommuting ratios.
The finite-dimensional argument does not by itself address the negative logarithmic tail for unrestricted torsion-free inputs.

## Current assessment

[Selected decision](#decision-reviewed-one-ended-orbits)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T10:42 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exclusion of finite-dimensional submodules for a one-ended subgroup, the two-direction condition for the sign, the abstract countermodel and its distinct realization tests. |
| argument | [Argument](#argument) | The numerical recurrences, the finite-support correction on the Cayley graph, a shifted central extension, maximal overlap, the rational action and the two Laurent annihilators. |
| dependency | [C2057](Yin_C_A2057_v1.md#decision-reviewed-centralizer-weights) | The powered integer blocks, numerical spectral bases and centralizer construction. |
| dependency | [C2063](Yin_C_A2063_v1.md#decision-reviewed-four-observed-labels) | The expansion in (6), the overlap condition, the rank argument from group-ring idempotents and recovery of the sign. |
| support | [Sta71 U001](../audits/literature/Sta71/Yin_U001.md#ends) | The convention for ends in terms of almost invariant sets. |

### Decision reviewed-one-ended-orbits

| Field | Value |
| --- | --- |
| date | 2026-12-27T10:47 |
| status | proved |
| reason | I accept the vanishing for the finite-dimensional invariant subspaces, the conditional sign and the obstruction for abstract recurrences. The abstract data do not realize a group-ring counterexample. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exclusion of finite-dimensional submodules for a one-ended subgroup, the two-direction condition for the sign, the abstract countermodel and its distinct realization tests. |
| argument | [Argument](#argument) | The numerical recurrences, the finite-support correction on the Cayley graph, a shifted central extension, maximal overlap, the rational action and the two Laurent annihilators. |
| dependency | [C2057](Yin_C_A2057_v1.md#decision-reviewed-centralizer-weights) | The powered integer blocks, numerical spectral bases and centralizer construction. |
| dependency | [C2063](Yin_C_A2063_v1.md#decision-reviewed-four-observed-labels) | The expansion in (6), the overlap condition, the rank argument from group-ring idempotents and recovery of the sign. |
| support | [Sta71 U001](../audits/literature/Sta71/Yin_U001.md#ends) | The convention for ends in terms of almost invariant sets. |
| review | [R2035](../audits/reviews/Yin_R_A2035_v1.md#finding) | Independent review of the orbit correction, recurrences, example with maximal overlap and both module realization tests. |

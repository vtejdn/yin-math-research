---
author: Yin
---

# Integral matrix realizations of invariant rings over a torsion-free group

For [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#route), a trace preserving integral realization would transfer all singular laws, with a known change in the trace mass.
We determine when allowing matrices of arbitrary finite order makes this possible.
The argument uses discreteness of the coefficients together with a bound on ranks of orbit Gram matrices.
It applies without a bound on the number of generators of either group.

## Statement

Let \(G,H\) be discrete groups with \(H\) torsion-free.
Let a finite group \(A\) of order \(L\) act on \(G\) by automorphisms, with no freeness assumption.
Write
\[
           S(g)=\sum_{\alpha\in A}\alpha(g),\qquad R=(\mathbb ZG)^A ,
\]
counting repetitions.
Use regular traces \(\tau_G,\tau_H\) and denote by \(\mathrm t_s\) the trace **summed** on the \(s\) diagonal entries over \(H\).
The following conditions are equivalent.

1. For some \(s\ge1\) there is a unital star homomorphism
   \[
                    \Phi:R\longrightarrow M_s(\mathbb ZH),
                   \qquad s^{-1}\mathrm t_s\Phi=\tau_G .
   \]
2. For some \(s\ge1\) there is a family \(F(g)\in M_s(\mathcal N(H))\) having all the same joint star moments in \(s^{-1}\mathrm t_s\) as the \(S(g)\) in \(\tau_G\).
   The real and imaginary parts of the group coefficients of all entries of the family are integer multiples of \(1/D\) for one positive integer \(D\).
3. There is a subgroup of finite index in \(G\) isomorphic to a subgroup of \(H\).

In (2) one needs only the indicated family, without assuming that division by the stabilizer orders gives integral images.
Condition (3) gives (1) with \(s\) equal to the subgroup index, even on the whole group ring.
In (1), every square matrix of order \(k\) over \(R\) has its singular law and its omitted logarithm multiplied by \(s\) in the summed trace for the matrix of order \(ks\).
This includes a logarithm of \(-\infty\).

## Argument

### Easy implications and the trace convention

For a subgroup \(K\) of index \(s\) as in (3), take representatives \(r_i\) of \(G/K\).
Put in column \(i\) of the matrix of \(g\) just the label \(r_j^{-1}g r_i\in K\) in row \(j\) for \(g r_i K=r_jK\), using the given embedding in \(H\).
The coset rule gives multiplication and the inverse permutation with inverse labels gives the adjoint.
An identity label on a diagonal requires \(g=1\), proving the trace identity.
Restrict to \(R\) for (1), which in turn gives (2) with \(D=1\).
The moments of every matrix Gram operator scale by \(s\), including the zeroth moment.
Polynomial approximation on a common compact spectral interval gives equality of the measures with that scaling, also after taking square roots and integrating the logarithm on the strictly positive part.

Assume now (2).
It implies all linear and star algebra relations among the \(S(g)\) for the corresponding \(F(g)\), by taking the trace of the adjoint square of a relation.
In particular \(F(1)=L I_s\).
Each entry of \(F(g)\) has finite support by square summability and the denominator condition.

### The Hilbert space and its finite spans

Use inner products linear in the second variable.
Form a Hilbert space \(\mathcal H\) with total family \(v(g,i,h)\), \(g\in G,\ 1\le i\le s,\ h\in H\), by the kernel
\[
 \langle v(g,i,h),v(g',j,h')\rangle
       =\langle \delta_{i,h}, F(g^{-1}g')\delta_{j,h'}\rangle .       \tag{1}
\]
To see positivity, take a finite list \(g_1,\ldots,g_m\).
The matrix \([S(g_i^{-1}g_j)]\) is the Gram of \([\alpha(g_j)]_{\alpha,j}\), so is positive of summed rank at most \(L\) over \(G\).
Its image \([F(g_i^{-1}g_j)]\) is selfadjoint and has the same spectral measure scaled by \(s\), by the same moment argument.
It is positive by faithfulness, with summed rank at most \(sL\).
Thus (1) defines the Hilbert space after taking the quotient by zero vectors and completing.

Write \(E\) for the closed span belonging to such a finite list, with all \(i,h\).
It is isometrically identified with the closed range of the square root of that image matrix in \(\ell^2(H)^{ms}\), by sending the listed generators to the square root applied to the corresponding coordinate vectors.
This identification respects right translation in \(H\).
In particular its range projection has summed trace at most \(sL\).
As the finite sets increase the projections \(P_E\) on the original Hilbert space converge strongly to the identity, by density.

Left translation of \(g\) and right translation of \(h\) give commuting isometric group actions by (1), written \(xv\) and \(v y\) respectively.
Left convolution in \(H\) commutes with the right translations.
Each action has all matrix coefficients vanishing at infinity.
For \(H\) check this on the displayed generators by finite support.
For \(G\), distinct \(A\)-orbits give orthogonal elements \(F(g)\) in the trace Hilbert space, of uniformly bounded norm by the source calculation \(\|S(g)\|_2\le L\).
Thus each fixed scalar coefficient tends to zero off finite sets of orbits by Bessel's inequality, and the orbits are finite.
Formula (1) gives the assertion on generators and density gives it on arbitrary vectors for both actions.
Consequently every nonzero vector has finite stabilizer for each action separately, hence trivial stabilizer in \(H\).

The \(G\)-action is faithful.
For \(x\ne1\),
\[
 \sum_{i=1}^s\langle v(1,i,1),x v(1,i,1)\rangle
                     =s\tau_G(S(x))=0,
\]
while the sum of the squared norms is \(sL\).

### From a discrete set of pairings to finitely many orbits

Let \(G'\le G\) and let \(v\ne0\) be any integral linear combination of the generators (1).
Consider the weak closure \(W\) of its orbit under \(G'\) and \(H\).
It is weakly compact in the closed ball of radius \(\|v\|\).
Every two members have pairing in \(D^{-1}(\mathbb Z+i\mathbb Z)\), by (1) and two successive weak limits, holding one vector fixed at a time.
There is therefore a nonzero \(w\in W\) with least positive squared norm \(d\).
Let \(X=\{xw y:x\in G',\ y\in H\}\), counting distinct vectors only.

Only finitely many members of \(X\) have nonzero pairing with \(w\).
Otherwise there is a weak cluster point along distinct such vectors with pairing of modulus at least \(1/D\).
It is in \(W\), has squared norm at most \(d\), and is nonzero.
Equality of the norms would imply norm convergence along the convergent subnet.
This is impossible since squared distances of distinct members are at least \(1/D\).
A smaller positive norm contradicts minimality.
By transitivity the same finite bound \(b\) on the number of nonzero pairings holds at every member of \(X\).
The Gram entries have modulus at most \(d\).
Thus for finitely supported scalar coefficients,
\[
                     \left\|\sum_{\xi\in X}c_\xi\xi\right\|^2
                            \le bd\sum_\xi |c_\xi|^2                 \tag{2}
\]
by bounding twice each absolute cross product by the sum of two squares.

Take representatives \(w_1,\ldots,w_q\) of any \(q\) distinct \(H\)-orbits in \(X\).
Their right translates are all distinct, so the synthesis map
\(T:\ell^2(H)^q\to\mathcal H\) sending \(\delta_{i,h}\) to \(w_i h\) has squared norm at most \(bd\) and intertwines right translations.
After projection to \(E\) and the identification above, \(T_E=P_E T\) is a bounded right-equivariant rectangular operator.
Hence
\[
 \sum_{i=1}^q \|P_E w_i\|^2
    =\mathrm t_q(T_E^*T_E)
    =\mathrm t_{ms}(T_E T_E^*)\le bd\,sL .
\]
Here one can compute the two traces as sums of diagonal coefficients at the identity.
Their equality follows by summing squared matrix entries and using right translation to exchange summation over the input and output labels, replacing each group element by its inverse.
The bound uses the trace of the range projection of \(E\) and (2).
Passing to increasing finite sets gives \(qd\le bd\,sL\).
Thus \(X\) has only finitely many \(H\)-orbits.

The subgroup \(U\le G'\) preserving the \(H\)-orbit of \(w\) has finite index in \(G'\).
The equations
\[
                              xw=w\,\rho(x)\quad(x\in U)
\]
define a homomorphism \(\rho:U\to H\) by commutation of the actions and freeness on the right.
Its kernel is the finite stabilizer of \(w\) on the left.

### Removing the finite kernel

First use \(G'=G\) and a single generator in (1), obtaining \(U\) and its finite kernel \(K_0\).
For each \(k\in K_0\setminus\{1\}\) the centralizer \(C_G(k)\) has finite index in \(G\), since \(K_0\) is finite and normal in \(U\) and \(U\) has finite index.
Faithfulness gives a generator \(u\) with \(u-ku\ne0\).
Use the preceding argument again with \(G'=C_G(k)\) and \(v=u-ku\).
Its orbit and weak closure are orthogonal to the \(k\)-fixed space since both actions commute with \(k\).
The new subgroup \(U_k\) has finite index in \(G\) and cannot contain \(k\).
Indeed \(k\) has finite order and would have trivial image in the torsion-free group \(H\), making the chosen nonzero vector \(w\) fixed by \(k\).
Intersect \(U\) with all these finitely many \(U_k\).
The restriction of the original \(\rho\) is injective there, proving (3).

## Current assessment

[Selected decision](#decision-reviewed-finite-index)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T04:43 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equivalence of a trace preserving integral realization, joint orbit moments with a uniform denominator and embedding a finite-index subgroup. Scaling of singular laws. |
| argument | [Argument](#argument) | Finite right ranks from joint moments, weak closure of orbits with discrete pairings, uniform Gram bound, finite orbit count and separation of the finite kernel. |

### Decision reviewed-finite-index

| Field | Value |
| --- | --- |
| date | 2026-12-31T04:46 |
| status | proved |
| reason | The discrete pairings persist under successive weak limits. The finite right ranks bound the number of orbits of a shortest nonzero limit, and the argument with centralizers removes the entire finite kernel. The isolated review checked these steps for arbitrary discrete groups, the joint moment passage and the trace convention. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equivalence of a trace preserving integral realization, joint orbit moments with a uniform denominator and embedding a finite-index subgroup. Scaling of singular laws. |
| argument | [Argument](#argument) | Finite right ranks from joint moments, weak closure of orbits with discrete pairings, uniform Gram bound, finite orbit count and separation of the finite kernel. |
| review | [R2654](../audits/reviews/Yin_R_A2654_v1.md#finding) | Independent review of both directions, including the bounded denominators, finite right dimensions, stabilizers and singular laws. |

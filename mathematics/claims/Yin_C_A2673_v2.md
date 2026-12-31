---
author: Yin
---

# Recovering the individual coordinates and the regular action from integral orbit sums

For [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#route), the finite-index result of [C2672](Yin_C_A2672_v1.md#statement) has an exact form for integral coefficients.
This version specifies the action by group automorphisms used in [v1](Yin_C_A2673_v1.md#statement) and recovers a partition of the basis together with the action on each part.
The proof uses a weak limit of projections, with no bound on the number of generators of either group.

## Statement

Let \(G,H\) be discrete groups with \(H\) torsion-free, and \(A\) a group of order \(L<\infty\) acting on \(G\) **by group automorphisms**.
Write \(S(g)=\sum_{\alpha\in A}\alpha(g)\), with repetitions.
Assume there is an infinite sequence \(u_m\in G\) such that
\[
                        |A\cdot(u_m^{-1}u_n)|=L\qquad (m\ne n).       \tag{1}
\]
Suppose the family \(F(g)\in M_s(\mathbb Z[i]H)\) has exactly the joint star moments of \(S(g)\), using the regular group traces and normalized matrix trace on the target.
Take the Hilbert space of [C2672 (1)](Yin_C_A2672_v1.md#the-hilbert-space-and-its-finite-spans) with generating vectors \(v(g,j,h)\) and its commuting left \(G\) and right \(H\) actions.
Use also the action of \(\alpha\in A\) taking \(v(g,j,h)\) to \(v(\alpha(g),j,h)\).

There is an orthonormal basis \(e_{j,a,h}\) indexed by
\(\{1,\ldots,s\}\times A\times H\), with
\[
       e_{j,a,h} y=e_{j,a,hy},\qquad
       \alpha e_{j,a,h}=e_{j,\alpha a,h},\qquad
       v(1,j,h)=\sum_{a\in A} e_{j,a,h}.                              \tag{2}
\]
Every \(g\in G\) permutes this basis up to fourth roots of unity, with signs sufficient for integral inputs.
In particular \(G\rtimes A\) acts by monomial matrices of order \(sL\), with a single label in \(\{1,-1,i,-i\}H\) in each row and column, on these right regular copies.
Every point stabilizer for the action of \(G\) on the \(sL\) indices \((j,a)\) maps to \(H\) with finite kernel.
If no nonidentity torsion element of \(G\) has finite conjugacy class, these homomorphisms are injective and no such element fixes a point.

## Argument

### A weak limit of projections

Use [C2672](Yin_C_A2672_v1.md#the-hilbert-space-and-its-finite-spans) with \(D=1\).
The generating inner products are
\[
 \langle v(g,j,h),v(l,k,t)\rangle
       =\langle \delta_{j,h},F(g^{-1}l)\delta_{k,t}\rangle.             \tag{3}
\]
They are unchanged by the stated \(A\)-action, since \(F(\alpha(x))=F(x)\) follows from the moment identities.
Thus these are unitaries normalizing the left action of \(G\), with the prescribed semidirect product rule, and commuting with the right translations.

For \(u\in G\) write \(P(u)\) for the projection onto the closed span of \(v(u,k,t)\) for all \(k,t\).
For this fixed \(u\) the vectors are orthogonal of squared norm \(L\) by \(F(1)=L I_s\).
We claim that
\[
                               L P(u_m)\ \longrightarrow\ I            \tag{4}
\]
in the weak operator topology.
The matrix entry of \(L P(u_m)\) on the two generators of (3) is the corresponding coefficient of
\(F(g^{-1}u_m)F(u_m^{-1}l)\).
On the source side,
\[
 S(g^{-1}u_m)S(u_m^{-1}l)
       =S(g^{-1}l)+
          \sum_{\beta\in A\setminus\{1\}}
                S\big(g^{-1}u_m\beta(u_m)^{-1}\beta(l)\big).
\]
For each \(\beta\ne1\), the labels \(u_m\beta(u_m)^{-1}\) are pairwise distinct, since a coincidence would make \(\beta\) fix \(u_m^{-1}u_n\) for distinct indices.
The identity among the orbit sums holds also among their images, by the joint moments and faithfulness.
Each extra term tends to zero coefficientwise in the image by orthogonality across distinct finite orbits as in C2672.
This proves (4) on the generators, hence everywhere by the uniform bound \(L\).

### The unit vectors

Take all nonzero weak limits \(w\) of sequences of vectors \(v(u_m,k_m,t_m)\) along subsequences with \(m\to\infty\).
Their pairings with generators, with one another and with the translates of these limits under both group actions and \(A\) are Gaussian integers, by taking two successive weak limits of pairings of generators.
For integral inputs they are integers.
With \(d=\|w\|^2\), we have \(d\) a positive integer and
\[
             d^2=\lim_m|\langle v(u_m,k_m,t_m),w\rangle|^2
                         \le\lim_m L\|P(u_m)w\|^2=d
\]
along the selected subsequence, by (4).
Thus \(d=1\).

Any two of these unit limits are orthogonal or differ by a unit of the coefficient lattice.
Select one on each line among them.
Each generator projects onto their closed span by a finite sum, since the nonzero pairings have modulus at least one.
If the residual vector \(x\) of a generator were nonzero, (4) would give \(L\|P(u_m)x\|^2\to\|x\|^2>0\).
For all large \(m\) some \(v(u_m,k_m,t_m)\) would have nonzero pairing with \(x\).
These pairings are in the same coefficient lattice by the finite projection formula.
The selected vectors have a weakly convergent subsequence by boundedness on their separable closed span.
Its limit has pairing of modulus at least one with \(x\), contrary to orthogonality to all the nonzero limits.
Consequently the selected vectors form an orthonormal basis.
Their lines are permuted by every action, since every translated unit vector has integral or Gaussian integral pairings with this basis and hence just one nonzero coordinate, of unit modulus.

### The partition and the number of orbits

Right translation acts freely on these lines, since line stabilizers are finite by vanishing of the right action coefficients at infinity in C2672, and \(H\) is torsion-free.
There are at most \(sL\) right orbits.
Indeed for any \(q\) distinct orbits choose one unit vector per orbit.
They and their right translates give an isometry from \(q\) regular copies.
Project it to the closed spans given by finite lists of \(G\)-labels in C2672.
Their range projections have summed trace at most \(sL\).
The trace comparison in [C2672](Yin_C_A2672_v1.md#from-a-discrete-set-of-pairings-to-finitely-many-orbits) bounds the sum of squared norms of the \(q\) projected vectors by \(sL\).
Strong convergence of the projections to the identity gives \(q\le sL\).

For every chosen basis vector \(w\) the integer
\[
                      \sum_{j,h}|\langle w,v(u_m,j,h)\rangle|^2
                                  = L\|P(u_m)w\|^2
\]
tends to one by (4).
It is constant on right orbits of lines for each fixed \(m\).
There are finitely many such orbits, so for a single sufficiently large \(m\) it equals one on every line.
Translate by \(u_m^{-1}\) on the left.
As this permutes the lines, the same assertion holds with \(u_m\) replaced by \(1\).
Thus the basis supports of \(v(1,j,h)\) are disjoint, cover the basis and have unit coefficients, with exactly \(L\) lines each by the squared norm.
Orient the vectors on these lines so the coefficients are one.
This choice respects right translations because the vectors \(v(1,j,h)\) are right translates for fixed \(j\).
There are exactly \(sL\) right orbits, represented by the lines at \(h=1\).

### The action on each part

The average of the \(A\)-action is \(P(1)\).
Indeed its matrix entry on (3) agrees with that of \(P(1)\) by the identity
\[
                     \sum_{\alpha\in A} S(g^{-1}\alpha(l))
                                      =S(g^{-1})S(l)
\]
and its moment transfer.
The action fixes every \(v(1,j,h)\) and therefore permutes the oriented basis vectors in that part with no phases.
On the span of each part the projection \(P(1)\) has rank one.
There is just one orbit in the part, since the sum on each orbit is fixed.
There are \(L\) vectors, so the permutation action of \(A\) there is regular.
Index the part at \((j,1)\) by \(A\) using this action and carry the choice by right translations.
This gives (2) and the monomial description.

For the stabilizer in \(G\) of a right orbit, the displacement of its representative line on the right is unique and gives a homomorphism by commutation of the actions.
The kernel fixes a line and is finite by vanishing of the left action coefficients at infinity.
It is normal in a finite-index subgroup and hence consists of elements with finite conjugacy class in \(G\).
Under the extra assumption it is trivial, giving the last conclusion.

## Current assessment

[Selected decision](#decision-reviewed-parts)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T04:53 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Monomial action on exactly sL right copies with the identity vectors partitioning the basis, the regular action of A on each part and the stabilizer criterion for G. |
| argument | [Argument](#argument) | Weak projection limit by the full difference orbits, unit vectors, finite orbit bound, simultaneous partition and the projection onto the fixed vectors. |
| dependency | [C2672](Yin_C_A2672_v1.md#decision-reviewed-finite-index) | Hilbert space realization of the orbit sums, trace bound on finite spans, vanishing on both sides and right-equivariant trace comparison. |

### Decision reviewed-parts

| Field | Value |
| --- | --- |
| date | 2026-12-31T04:57 |
| status | proved |
| reason | With the automorphism hypothesis explicit, the weak limit controls the squared norm of every extracted vector. Finiteness of the right orbit count yields one index valid on all lines and the group average identifies the regular action in each part. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Monomial action on exactly sL right copies with the identity vectors partitioning the basis, the regular action of A on each part and the stabilizer criterion for G. |
| argument | [Argument](#argument) | Weak projection limit by the full difference orbits, unit vectors, finite orbit bound, simultaneous partition and the projection onto the fixed vectors. |
| dependency | [C2672](Yin_C_A2672_v1.md#decision-reviewed-finite-index) | Hilbert space realization of the orbit sums, trace bound on finite spans, vanishing on both sides and right-equivariant trace comparison. |
| review | [R2657](../audits/reviews/Yin_R_A2657_v1.md#finding) | Independent review of the entire new argument, the partition and action, the stabilizers and the finite-span results used from C2672. |

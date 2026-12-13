---
author: Yin
---
# Three limits on reducing the size of Nielsen models

A research delegate for Yin developed and checked these exploratory tests for [A0007](../tasks/Yin_T_A0007_v1.md#contract) on 13 December 2026 UTC along [S19](../strategies/Yin_S_A0019.md#route).
They concern the [component sets of C490](../claims/Yin_C_A0490_v1.md#statement), the [finite-index obstruction of C487](../claims/Yin_C_A0487_v1.md#statement) and the [intersection estimates of C486](../claims/Yin_C_A0486_v1.md#statement).
The issue is whether one can use the smaller models to exclude growing intersections.

## The countable union has almost invariant sets

Assume the hypotheses of [C490](../claims/Yin_C_A0490_v1.md#statement) and use the minimal sofic quotient \(Q\) and a sofic approximation on \(V_n\) there.
For each fixed \(m\ge46\) let \(A_m\) be the image of the first \(m\) indices.
It is infinite and Kazhdan by [C483](../claims/Yin_C_A0483_v1.md#conclusions) and survival of a nontrivial image of \(P\).
Choose an edited expander decomposition for each restriction.

For every fixed \(m\), the largest \(A_m\)-component has size \(o(|V_n|)\).
Indeed, choose \(r\) distinct elements \(b_j\) in one coordinate outside those indices.
For uniform \(v\), the points \(\sigma_n(b_j)v\) have pairwise distinct \(A_m\)-labels with probability tending to one.
This follows from [C490, (1) and (3)](../claims/Yin_C_A0490_v1.md#consequences-for-component-sizes) applied to their pairwise differences.
At most one of the \(r\) points then belongs to a prescribed largest component.
Since each point is uniform, the limiting upper proportion of that component is at most \(1/r\) for every \(r\).

Take a union of such components until its proportion first reaches \(1/2\).
For this fixed \(m\) the proportion tends to \(1/2\), and each fixed element of \(A_m\) preserves the union up to vanishing relative error by the generator edits and the word tests.
Choose \(m=m(n)\to\infty\) sufficiently slowly to retain these estimates on increasing finite lists exhausting \(Q\).
This gives sets \(U_n\) of limiting proportion \(1/2\) with
\[
          |U_n\mathbin{\triangle}\sigma_n(g)U_n|=o(|V_n|)
                             \qquad(g\in Q\text{ fixed}).
\]
In particular the associated Loeb action of the countable group has a nontrivial invariant set, so fails even ergodicity.
Expansion of a chosen approximation at each fixed rank does not give a single expanding approximation of the union.
This concerns the action of \(Q\) itself, independently of ergodicity questions for its permutation centralizer.

## Restriction to a free factor and the support of a cocycle

At fixed \(m\ge46\) let \(\Gamma=N_m(G)\) with the coefficients of [C483](../claims/Yin_C_A0483_v1.md#nielsen-transformations-with-constants), before taking a quotient.
Let \(\Lambda\) be the subgroup preserving the free factor
\[
                      U=G*\langle X_1,\ldots,X_{m-1}\rangle
\]
setwise.
Restriction to \(U\) defines a homomorphism \(f:\Lambda\to\operatorname{Aut}(U)\).
It kills both translations of \(X_m\), while it preserves the translations of every earlier index faithfully by free product normal form.
The coset space \(Y=\Gamma/\Lambda\) is infinite.
Indeed, the powers of the transvection \(X_1\mapsto X_m X_1\) give distinct translates of \(U\).
A nonzero power sends \(X_1\) outside \(U\).
Thus the [finite-index argument of C487](../claims/Yin_C_A0487_v1.md#passing-between-two-labels) does not preclude this separation.

The problem occurs when one tries to encode \(f\) using only finitely supported functions on \(Y\), as would be useful for the [restricted wreath product construction in C460](../claims/Yin_C_A0460_v1.md#the-base-of-a-permutational-wreath-product).
Choose representatives \(s_y\in\Gamma\) with \(s_\Lambda=1\).
The cocycle
\[
                  c(g,y)=f(s_{gy}^{-1}g s_y)
\]
satisfies \(c(gh,y)=c(g,hy)c(h,y)\), and \(c(h,\Lambda)=f(h)\) for \(h\in\Lambda\).
No choice of representatives makes \(c(g,\cdot)\) finitely supported for every \(g\).

Indeed, let \(F=f(\Lambda)\), and suppose such finite support holds, meaning that all but finitely many values are the identity for each \(g\).
On \(Y\times F\) the maps
\[
                  (y,u)\longmapsto(gy,c(g,y)u)
\]
give a permutation action by the cocycle identity.
Use its permutation representation on real functions.
The indicator \(\xi\) of \(Y\times\{1\}\) need not be square summable, but \(g\xi-\xi\) is square summable by finite support.
Thus the affine Hilbert space \(\xi+\ell^2(Y\times F;\mathbb R)\) carries an isometric action.
The discrete group \(\Gamma\) is Kazhdan by [C483, part 2](../claims/Yin_C_A0483_v1.md#conclusions).
By the [Delorme–Guichardet theorem](../literature/pdf/BHV08--draft-2007.pdf#page=145) the action has a fixed point \(\eta\).
For some \(y\in Y\), the vector \(\eta(y,\cdot)\) has distance less than \(1/3\) from \(\delta_1\), since \(Y\) is infinite and the squared errors are summable.
It has a unique largest coefficient.
Invariance transports this uniqueness to every fiber by transitivity.
Every \(h\in\Lambda\) must therefore fix the unique maximizer at the base fiber by left multiplication by \(f(h)\).
This forces \(f(h)=1\) for all \(h\), a contradiction.

For this application I checked and accept [Bekka, de la Harpe and Valette, 23 February 2007 draft, Definition 2.1.4](../literature/pdf/BHV08--draft-2007.pdf#page=87) and [Theorem 2.12.4(i)](../literature/pdf/BHV08--draft-2007.pdf#page=145), printed pp. 81 and 139.
The action is continuous because the group is discrete.
I checked the statement and the displayed proof of that implication without auditing its earlier inputs.
This excludes the exact finitely supported cocycle mechanism.
It leaves open approximate constructions with growing supports and constructions using functions on the entire coset space.

## Orbit sizes after quotienting by additional coordinates

Even imposing small relative intersections and growing absolute intersections after every fixed number of coordinate quotients is consistent with the elementary orbit counts and Nielsen conjugacies.
Here is a finite example with varying abelian coefficient groups.

For \(n\ge2\) choose a prime \(q=q_n>n^5 2^n\), and put \(K_n=\mathbb F_q^n\) with addition.
Let \(W=\bigoplus_{k=1}^n\mathbb F_q^k\), and let \(\pi_k\) be projection to the first \(k\) coordinates.
On the finite set \(\operatorname{GL}_n(\mathbb F_q)\times W\) write a point as \((M,z)\).
For \(x\in K_n\) the \(i\)-th left translation fixes \(M\) and adds to \(z\) the vector
\[
                       (x_k\pi_k M e_i)_{k=1}^n .
\]
Right translations use the negative of that vector.
A linear substitution with matrix \(R\) on the tuple indices sends \(M\) to \(MR^{-1}\) and leaves \(z\) unchanged.
These formulas define an action of \(N_n(K_n)\).
Indeed the [tuple action of C483](../claims/Yin_C_A0483_v1.md#conjugation-and-finite-actions) on \(K_n^n\) is affine with linear part acting on the tuple indices, since \(K_n\) is abelian.
The displayed translations add under composition, and conjugation by the substitution replaces \(M e_i\) in the added vector by \(M R e_i\).
This is precisely the semidirect product relation for that affine image.

With probability tending to one for uniform \(M\), the following rank property holds simultaneously for every \(k\) and each of the indicated lists.
Take any subset of the coordinate vectors and optionally append \(e_i+e_j\) or \(e_i-e_j\) for distinct unused indices.
If the resulting list has length \(r\), its image under \(\pi_k M\) has rank \(\min(k,r)\).
In fact the input list is independent.
For a matrix with independent uniform entries the projected images form a uniform \(k\)-by-\(r\) matrix, by extending the list to a basis.
Exposing the shorter family of rows or columns, the probability of dependence is at most
\(\sum_{h=0}^{\min(k,r)-1}q^{h-\max(k,r)}\le1/(q-1)\).
Conditioning on invertibility costs a factor at most two by the same estimate for the square matrix.
There are at most \(n2^n(1+2n^2)\) tests, which gives the claim.

On this event the orbit of \(s\) distinct coordinate groups in a fixed \(M\)-fiber is a translate of a space of dimension
\[
                 d(s)=\sum_{k=1}^n\min(k,s)=ns-s(s-1)/2.
\]
Indeed the parameters \(x_k\) vary independently for every coordinate and every \(k\).
Divide \(W\) by this span.
Each unused coordinate and each diagonal of two unused coordinates with either sign has orbit size \(q^{d(s+1)-d(s)}=q^{n-s}\).
The combined orbit of two distinct unused coordinates has dimension \(d(s+2)-d(s)=2(n-s)-1\).
Thus their two orbits through the same point intersect in exactly \(q\) points.
For every fixed \(s\) this size diverges while its ratio to either orbit size tends to zero.
More generally two disjoint additional blocks of fixed positive sizes \(u,v\) have intersection dimension \(d(s+u)+d(s+v)-d(s)-d(s+u+v)=uv\), again negligible in relative size.

The example supplies actual commuting orbit partitions and the diagonal conjugacies.
It uses varying finite abelian groups, with no requirement of uniform expansion or detection of \(d(P)\).
It supplies no approximation of the group in C490.
A contradiction based on successive quotients would need further constraints on the intersections, such as a restriction on their internal actions using the fixed non-LEF coefficient image.

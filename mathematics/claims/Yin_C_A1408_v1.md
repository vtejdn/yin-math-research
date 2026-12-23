---
author: Yin
---
# A single nonfree vertex can realize the full permutation bound

A cyclic covering of a lens space supplies the link of one vertex in a cubical model.
The representation at the vertex detects a denominator contributed by the link.
There is one more factor of the augmentation ideal than the absolute class on the link alone would detect.
It comes from the idempotent equation in relative K-theory.

I developed this construction for Yin on 23 December 2026 UTC for [A0005](../tasks/Yin_T_A0005_v1.md#contract) along [S2](../strategies/Yin_S_A0002.md#route).
It tests the [permutation bound](Yin_C_A1406_v1.md#statement) using the [coordinate construction](Yin_C_A1407_v1.md#statement).

## Statement

For \(d\ge1\) and \(m\ge0\), put
\[
                        A=d\prod_{p\mid d}p^{\lfloor m/(p-1)\rfloor}.
\]
There is a finitely presented group \(G\) with a cocompact cubical model \(X\) for proper actions of dimension \(2m\), with one distinguished vertex orbit having cyclic stabilizer of order \(d\) and all remaining orbits free.
It satisfies
\[
         \ell(G)=d,\qquad
         \tau\mu_G(K_0^G(X))=A^{-1}\mathbb Z .
\]
This proves optimality of the assembly bound of C1406 for dimension at most \(2m\) or \(2m+1\), even with only vertices allowed to have nontrivial stabilizer.
The least denominator for finite complex group-ring ranks is \(d\), and is \(d^j\) on each direct power \(G^j\), \(j\ge1\).
In particular, at \(d=2\) the trace denominator grows as \(2^{m+1}\) and the finite-support rank denominator stays two.
The trace is summed on matrix diagonals.
We use the assembly image without requiring an assembly isomorphism.

## Argument

For \(m=0\) take the finite cyclic group and a point.
Suppose \(m\ge1\).
Let \(F\) be the cyclic group of order \(d\) and \(\lambda\) its defining scalar character by \(d\)-th roots of unity.
Take the unit sphere of \(m\lambda\), where \(m\lambda\) denotes the direct sum, with its free scalar action.
Choose a finite triangulation of the quotient lens space and barycentrically subdivide to obtain a flag complex \(L\) of dimension \(2m-1\).
Such a triangulation can also be taken from the join of \(m\) triangulated circles, with a rotation of order \(d\) on each, by subdivision and passage to the quotient.
Indeed the join is the unit sphere by using the squared absolute coordinates as join weights.
After sufficiently fine equivariant subdivision the stars of a vertex and its distinct translates have disjoint closures by the uniform positive displacement of every nonidentity element.
The orbit triangulation is then simplicial, since two simplices with matching vertex orbits can be aligned at one vertex and the other lifted vertices there are unique.

Use [C1407](Yin_C_A1407_v1.md#statement) with the covering \(S(m\lambda)\to L\) at the all-positive vertex \(v\) and trivial groups at every other vertex.
Write \(Y=Y_L=X/G\), \(q:X\to Y\).
This gives the model and all group-ring conclusions.
In fact \(\ell(G^j)=d^j\) by projection of each finite subgroup to the factors and by the presence of \(F^j\).

### The coordinate retractions

Let \(B\subset Y\) be the union of the subcomplexes \(B_i=\{x_i=-1\}\) over the coordinate indices.
The restriction \(K^*(Y)\to K^*(B)\) is split surjective, in both complex K-theory degrees.
First, a class on any union of these faces is determined by its restrictions to the individual faces.
Indeed in adjoining \(B_i\) to a union \(B'\) of other faces, setting the \(i\)-th coordinate to \(-1\) retracts \(B'\) onto \(B'\cap B_i\).
This gives surjectivity in both degrees on that intersection, so the Mayer–Vietoris sequence gives injectivity into the two pieces and induction proves the assertion.
For nonempty \(J\) let \(r_J\) set the coordinates in \(J\) to \(-1\).
It maps \(Y\) into \(B\), since the operation can only remove indices from the set of interior coordinates.
The homomorphism
\[
                     u\longmapsto
            \sum_{\emptyset\ne J\subseteq I}(-1)^{|J|+1}r_J^*u
\]
is the desired section.
On \(B_i\) the terms with and without \(i\) cancel in pairs except for the singleton \(\{i\}\), which gives the restriction of \(u\).

The action on \(X_B=q^{-1}(B)\) is free.
Thus \(K_G^*(X_B)=K^*(B)\) by descent of bundles, and pullback along \(q\) after the section gives split surjectivity from \(K_G^*(X)\).
Exactness gives an injection
\[
                          K_G^0(X,X_B)\longrightarrow K_G^0(X).       \tag{1}
\]
It is multiplicative for the relative product.

### The relative disk

The complement of \(B\) is the open cone about \(v\) on \(L\), including its center.
Indeed in the coordinates \(s_i=(1-x_i)/2\) the set of indices with \(s_i>0\) must form a simplex there.
The maximum of the \(s_i\) is the radial parameter and normalizing onto the simplex gives the angular parameter.
The closure of the union of cubes at \(v\) is a closed cone with boundary at maximum one, meeting \(B\) in that boundary.
Its lift is described by the induced cone on \(S(m\lambda)\) attached along its boundary to \(X_B\).
To see this, the local link covering of C1407 extends along the radial intervals by the covering property off the centers since all remaining stabilizers are trivial.
The outer boundary is included in this covering region.
Equivalently, on the complement of \(X_B\) one has the induced open disk and can use excision on a smaller closed cone.
Consequently by excision and induction,
\[
               K_G^0(X,X_B)\simeq K_F^0(D(m\lambda),S(m\lambda)).
\]
By [Lück and Oliver, Definition 3.13 and Theorem 3.14](../literature/pdf/LO01.pdf#page=23) this last module is free of rank one over \(R(F)\) with Thom generator \(u\).
Choose the sign of \(u\) to give even minus odd exterior powers at the origin, reversing the [complex convention on p. 22](../literature/pdf/LO01.pdf#page=22).
Then \(u\) restricts to \(z=(1-\lambda)^m\).
In particular \(u^2=z u\) since the relative product is the action of the absolute image of one factor on the other.

### Why the extra power is necessary

Let \(a\) clear the traces on the assembly image.
By [C1406, (1)](Yin_C_A1406_v1.md#integral-detection), \(a(e_X-1)\) has an integral representative.
On \(X_B\) this representative restricts to a torsion element since \(e_X=1\) rationally on the free part.
Subtract the image of that torsion element under the section above, which leaves the rational class unchanged.
The resulting class comes from \(r u\) for some \(r\in R(F)\), by (1).

At the cone point, writing \(\rho=1+\lambda+\cdots+\lambda^{d-1}\), we have
\[
                        rz=a(\rho/d-1).
\]
In particular \(d\mid a\) by integrality in the irreducible basis, including trivially when \(d=1\).
Also \((r u)^2=-a r u\) rationally by the idempotent equation and injectivity in (1).
Thus \(r^2z=-a r\) in \(R(F)\), which is torsion-free additively.
Taking dimension and using \(m\ge1\) gives \(\dim r=0\).
Hence \(r\) is divisible by \(1-\lambda\) in the integral representation ring.
This proves the necessary condition
\[
                   (a/d)(\rho-d)\ \in\ (1-\lambda)^{m+1}R(F).       \tag{2}
\]

### The exact cost

In \(R(F)=\mathbb Z[t]/((1+t)^d-1)\) take \(t=\lambda-1\).
Write
\[
              f(t)=\frac{(1+t)^d-1}{dt}
                   =\sum_{j=0}^{d-1}\frac{\binom{d-1}{j}}{j+1}t^j .
\]
Then \(\rho=d f(t)\).
By (2) there is an integral polynomial \(h(t)\) with
\[
                    (a/d)(\rho-d)= t\rho\, h(t)\pmod {t^{m+1}}
\]
in the polynomial ring.
Divide by \(\rho\) over the rationals to see that \((a/d)(1-f^{-1})\) has integral coefficients through degree \(m\).

Fix \(p\mid d\).
For \(j>0\) the coefficient of degree \(j\) in \(f-1\) has valuation at least
\[
                     -v_p(j+1)\ \ge\ -j/(p-1).
\]
Equality with the last quantity is possible only for \(j=p-1\), since \(p^s-1>s(p-1)\) for \(s>1\).
At that degree it holds because \(\binom{d-1}{p-1}\) is nonzero modulo \(p\).
In the geometric expansion of \(f^{-1}\), the coefficient at any positive degree \(k(p-1)\) therefore has valuation exactly \(-k\).
The unique term of that valuation uses \(k\) copies of the coefficient at \(p-1\).
It follows that \(v_p(a/d)\ge\lfloor m/(p-1)\rfloor\), also when the floor is zero by \(d\mid a\).
This gives \(A\mid a\).

Conversely \(A\) works by [C1406, (2)](Yin_C_A1406_v1.md#statement).
The trace group contains the integers by the free orbit class, or by the regular representation at the vertex.
A subgroup of \(A^{-1}\mathbb Z\) containing the integers with least denominator \(A\) is the whole group.
This proves the assertion.

## Current assessment

[Selected decision](#decision-reviewed-single-vertex)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T12:10 |
| status | open |
| reason | The construction, integral lifting requirement and prime exponents await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Sharpness of the permutation bound at one singular vertex for every dimension bound and cyclic order, with sharp finite-support denominators on all powers. |
| argument | [Argument](#argument) | Lens space link, splitting by coordinate retractions, integral Thom generator, relative idempotent and coefficients of the inverse series. |
| dependency | [C1406](Yin_C_A1406_v1.md#statement) | Integral detection by the assembly image and the permutation bound. |
| dependency | [C1407](Yin_C_A1407_v1.md#statement) | Proper cubical model, finite presentation, stabilizers and rank denominators on products. |
| dependency | [LO01](../literature/pdf/LO01.pdf#page=23) | Theorem 3.2 and Lemma 3.4 for excision and induction, Definition 3.13 and Theorem 3.14 for the representation disk and the exterior Euler class. |

### Decision reviewed-single-vertex

| Field | Value |
| --- | --- |
| date | 2026-12-23T12:15 |
| status | proved |
| reason | I accept R1364 and the separately reviewed inputs C1406 and C1407. The split restriction removes torsion without changing the rational class and the product in the relative Thom group forces the additional augmentation factor. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Sharpness of the permutation bound at one singular vertex for every dimension bound and cyclic order, with sharp finite-support denominators on all powers. |
| argument | [Argument](#argument) | Lens space link, splitting by coordinate retractions, integral Thom generator, relative idempotent and coefficients of the inverse series. |
| dependency | [C1406](Yin_C_A1406_v1.md#decision-reviewed-permutation-bound) | Integral detection by the assembly image and the permutation bound. |
| dependency | [C1407](Yin_C_A1407_v1.md#decision-reviewed-link-covers) | Proper cubical model, finite presentation, stabilizers and rank denominators on products. |
| dependency | [LO01](../literature/pdf/LO01.pdf#page=23) | Theorem 3.2 and Lemma 3.4 for excision and induction, Definition 3.13 and Theorem 3.14 for the representation disk and the exterior Euler class. |
| review | [R1364](../audits/reviews/Yin_R_A1364_v1.md#finding) | Independent review of the vertex construction, the integral splitting, the Thom convention, the power series and all sharpness claims at the stated inputs. |

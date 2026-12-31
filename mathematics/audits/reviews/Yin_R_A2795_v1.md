---
author: Yin
---

# Uniform power bounds and cyclic sections in the triangle groups

## Finding

At 2026-12-31T20:16 UTC an isolated agent working for Yin independently checked the entire statement and argument of C2806 v1.
The reviewer had no role in proof development and received only the mathematical text, the specified input sections below and the review instructions, without prior findings or development discussion.
Both (1) and (2) hold with an absolute constant.
The radius assertion for the data groups also follows.
The check of their weight bound has one input limitation described below.

### Uniform displacement and the quotient

The right angles at the first type and the angles of \(\pi/4\) at the two other types give circuit lengths at least \(2\pi\) under the stated link hypotheses of C787.
Choosing length one for an edge outside all faces affects no angle.
Each of the six small triangles has area \(1/12\) and longest side at most \(\sqrt 2\).
Thus the reciprocal altitudes are at most \(6\sqrt 2\), which also bounds the coordinate slopes on separate half edges.
The length metric gives \(C_1=6\sqrt 2\) regardless of incidence degrees.
At displacement less than \(1/(4C_1)\), a vertex of coordinate at least \(1/3\) and its translate would both have positive coordinate at the image point.
A chain of faces has at most one face of each dimension, so this forces a fixed vertex.

For \(a(g)=\inf_x d(x,gx)\), the two midpoints give \(2a(g)\le a(g^2)\).
Iteration bounds \(d(x,g^{2^k}x)\) below by \(2^k/(4C_1)\) for every nonidentity deck transformation.
Division with remainder by fixed positive \(n\) leaves an error at most \((n-1)d(x,gx)/2^k\) after normalization.
This proves the required linear bound, including negative powers by inversion.

Killing \(\zeta\) has kernel exactly its cyclic subgroup by centrality.
Each edge projects to at most three syllables, at most two free letters under the free retraction and a loop of length at most \(\sqrt 2(2R+1)\) under the other retraction.
Retraction onto the factor containing a nontrivial conjugate preserves nontriviality because the projected element is still conjugate to that factor element.
Free reduction after cyclic reduction gives the free length bound, and the deck estimate applies to the actual projected element at the chosen lift.
For a cyclically reduced conjugate of syllable length \(h\ge2\), taking the \(j\)-th power of the projected \(n\)-th power gives \(jh|n|\le 3jL+2\ell\), where \(\ell\) is the conjugator length.
Letting \(j\) increase removes the dependence on the conjugator.

### The central correction and the count

After killing the tree path letters, write \(v\) for the based loop word and \(e\) for the explicit central exponent.
In the quotient of C787, equality with \(\zeta^{bn}\) puts \((v,e-bn)\) in the graph of \(-\theta\).
This gives a closed lift and the sign \(bn=e+\theta(v)\).
There are at most \(2(2R+1)L\) subdivided steps, including the tree paths, and an empty path contributes zero.

For \(N>0\) the two coordinate speeds of the geodesic contraction are bounded by \(\sqrt2 N\).
The choice \(K=73\) gives \(2\sqrt2 C_1/K<1/3\), so the three selected vertices on each mesh triangle lie in the support of a single image point.
Degenerate images contribute zero as oriented two-chains.
The mesh includes every path breakpoint, with choices forced there.
Between successive breakpoints any changes of endpoint telescope to the prescribed oriented edge, and the other three sides are constant.
Every interior subdivision edge of an old face has exactly two incident small triangles.
The absence of boundary there forces their coefficients to agree in consistent orientations and hence forces equality on all six triangles.
The resulting old chain has the specified boundary and absolute coefficient sum at most \(2(KN)^2\).
Uniqueness in the contractible two-dimensional cover identifies it with the chain used by \(\theta\).
Consequently \(|n|\le L+32BK^2(1+R)^2L^2\) for \(b\ne0\).

One can take \(C_0=1+32K^2\) in both parts of (1).
Taking the inverse of the first representative times each representative cancels both left multipliers and leaves an element of intrinsic length at most \(2L\) in the intersection subgroup.
If the intersection is nontrivial it is infinite cyclic, and the exponents give distinct powers since \(z\) has infinite order.
Counting both signs and zero in (1) at \(2L\) gives \(C=1+8C_0\) for both assertions, including the empty or singleton cases and \(L=0\).

### Application and source scope

C2801 retains the point and auxiliary construction of C1108.
From one original apex every tip is adjacent and every other apex is reached through a tip, so a breadth-first tree has radius at most two.
The specified C1108 section gives weights zero and \(-\delta_z\), and the specified C2801 section retains the original exponents.
Neither section defines \(\delta_z\).
To certify \(B=1\) for this application one still needs to check \(|\delta_z|\le1\) in the definition used in C1108 (7).
This limitation affects only the numerical specialization.

The review uses the universal cover and cellular filling results in the specified C787 argument at their stated scope.
It checks their applicability here without a separate audit of the external sources cited there.
The Task contract was read to distinguish the counting estimate from the determinant questions, which remain outside this finding.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2806_v1.md#statement) | All hypotheses and conclusions, with the indicated limit on the circuit weight specialization. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2806_v1.md#argument) | Whole proof of (1) and (2), including uniformity, the filling and both circuit parameters at the stated input scope. |
| [Finding](#finding) | [Triangle groups](../../claims/Yin_C_A0787_v1.md#a-central-element-for-prescribed-triangular-relations) | Metric, cover, tree paths, quotient and unique signed filling used in (1). |
| [Finding](#finding) | [Final columns](../../claims/Yin_C_A2801_v1.md#costs-and-the-final-columns) | Reuse of the triangle construction and original exponents. |
| [Finding](#finding) | [Off-diagonal terms](../../claims/Yin_C_A1108_v1.md#organizing-all-off-diagonal-terms) | Incidences and reported weights, subject to the missing definition above. |
| [Finding](#finding) | [Contract](../../tasks/Yin_T_A0006_v2.md#contract) | Scope comparison only. |

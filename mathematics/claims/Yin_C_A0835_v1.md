---
author: Yin
---

# Exact finite observations of a faithful reduced trace

For [A0009](../tasks/Yin_T_A0009_v1.md#completion-criteria) we change the information requirement in the [fixed amalgam test](Yin_C_A0834_v1.md#statement).
This time allow exact real numbers from finitely many singular or nonsingular analytic observations.
We also impose continuity and faithfulness on the entire reduced group \(C^*\)-algebra.
We keep the regular trace on the free subgroup but release the full edge trace.
This matters by the [positive characterization](Yin_C_A0834_v1.md#positive-regimes).

## Statement

Use \(G=F\rtimes H,\ K=F\times T,\ T=\mathbb Z^3\) and the marking of [C834](Yin_C_A0834_v1.md#statement).
Fix the following data in any combination.

* A positive integer complexity bound \(k\) in the sense of [C833](Yin_C_A0833_v1.md#statement).
* A countable subfield \(E\subset\mathbb C\), and finitely many subgroups \(L\le T\) of rank at most two.
* Finitely many scalar observations of the following kind.
  At \(z\in\mathbb T^3\) represent a group-ring matrix by its four-coset matrix over \(K\), evaluate the three central variables at \(z\), and use the free regular trace with normalized coset trace and summed external matrix trace.
  Choose any Borel real functions of this fiber parameter that are integrable for Haar measure.
  For each, the observation is its integral in this specified model.
  One may also request integrals of extended real functions that are infinite with one part integrable.
  Complex integrable functions are allowed by separating components.

For any \(0<\delta<1\) there is a faithful tracial state \(\sigma\) on \(C_r^*(G)\), given by the same coset construction with a different probability measure on \(\mathbb T^3\), satisfying all the following conditions.

1. Its norm distance from the regular trace on this \(C^*\)-algebra is at most \(2\delta\).
   The associated GNS trace is faithful and normal on the generated von Neumann algebra.
   Its restriction to every listed \(F\times L\) is regular, as is the restriction to \(F\).
   Every nonidentity group element is diffuse, and every such element of word length at most \(k\) is Haar.
2. All matrix ranks at complexity at most \(k\), for arbitrary complex coefficients, are exactly regular.
   All matrix ranks over \(E G\), in **all** sizes and with every finite support, are exactly regular.
3. All requested scalar observations agree exactly, including infinite values with their signs.
   In particular one may ask for any finite list of regularized or omitted-zero logarithms, traces of bounded Borel spectral functions, mixed moments of kernel or graph entries, and any fixed finite list of derivatives at positive regularization, with arbitrary matrix coefficients and no size restriction on this list.
4. A single element of \(\mathbb C T\) has kernel trace \(\delta\) while its regular kernel trace is zero.

An observation defined using a particular disintegration is understood in the same four-coset model on both sides.
For intrinsic spectral expressions the value is their actual tracial value, independently of this description.
No assertion of extremality of the alternative is made.
In fact the induced rank is a nontrivial convex combination.
No sound test selecting integer rank among these faithful reduced tracial points can accept the regular input by a finite adaptive transcript of the indicated exact observations.
Testing the entire edge trace in addition would exclude every alternative by C834.

## Argument

### Coset fibers

Use the left action on a right \(K\)-basis of the group algebra as in [C834](Yin_C_A0834_v1.md#greatest-tracial-rank).
In the regular representation the same basis rearranges \(\ell^2(G)\) as four copies of \(\ell^2(K)\).
Fourier transform on \(T\) then gives the continuous operator-valued matrices
\[
  P_z\in M_4(C_r^*(F)),\qquad z\in\mathbb T^3,\quad P\in\mathbb C G .
\]
Each fiber is a \(*\)-representation.
The reduced norm is the supremum of the norms of the fibers because the regular representation uses Haar measure of full support and the functions are norm continuous.
Every probability measure on this torus therefore defines a reduced tracial state by integrating the fiber traces, and Haar gives the regular trace.
A measure containing a positive multiple of Haar gives a faithful state by faithfulness of the regular trace.
The tracial GNS construction gives a faithful normal trace on its von Neumann algebra, since the trace vector is separating by the commuting right action.

For calculations realize the matrices in the finite von Neumann algebra of essentially bounded fields of four by four matrices over \(\mathcal N(F)\) with the chosen measure.
Its trace restricted to the generated von Neumann algebra gives the GNS model.
Spectral calculus there agrees with fiberwise spectral calculus.
For example bounded continuous functions follow by polynomial approximation on a common spectral interval, and bounded Borel functions by bounded monotone limits and linear combinations.
For logarithms apply truncations separately to the two signs.
The bounded positive-scale derivatives are traces of products of bounded resolvents and directions on fixed compact parameter sets.
Kernel entries follow from the spectral projection at zero.
Graph projections of rational expressions on their actual domains can also be evaluated fiberwise, by the spectral inverse on the support and taking sums and products in the affiliated algebra.
Equivalently use the graph as the closure of the coordinate projection of the kernel of a bounded Schur system, taking its range support by bounded spectral calculus.
If rational pivots are among the requested observations, include their rank tests and all coefficients of their finite expressions in the countable field, enlarging it if necessary.

### Exceptional sets for ranks

For each group-ring matrix the free rank of its coset matrix after Laurent evaluation is a constant integer outside a proper Laurent zero set.
Moreover at fixed complexity the exceptional polynomial can be taken to have uniformly bounded exponents, independently of the complex coefficients.
Here is the argument.

By the [affine border calculation](Yin_C_A0833_v1.md#free-ranks-and-substitutions) replace the coset matrix by a square or rectangular affine pencil in the free generators, subtracting a constant pivot size.
The Laurent degrees in each coordinate of the coefficients are bounded by a constant determined by the finite word ball and the chosen representatives.
One may keep each Laurent coefficient on the output of its chain, so the bound is uniform.
Take the largest free rank attained on the torus for the affine pencil.
If it is positive take a square submatrix of that size full at a maximizing \(z\).
For each possible size \(b\) there is a finite integer \(d_b\) such that every full complex affine pencil of size \(b\) in the two free variables has some invertible substitution by \(d_b\)-by-\(d_b\) scalar matrices.
In fact finite substitutions exist by [the homogeneous test](../audits/literature/GGOW20/Yin_U001.md#exact-interface-and-definitions) and the dehomogenization in C833.
For each dimension the nonvanishing of some coefficient of the substituted determinant polynomial is a Zariski open condition on the pencil.
The union of these open sets has a finite subcover by Noetherianity of the affine coefficient space, and one may take a common multiple by repeating blocks.

Fix an invertible substitution at that maximizing \(z\) and vary only the Laurent coordinates.
Its determinant is a nonzero Laurent polynomial with exponents bounded in absolute value by the coefficient bound times \(b d_b\).
Where it is nonzero the submatrix is full by the free upper bound, proving the assertion.
For largest rank zero take the constant polynomial one.
In particular the regular trace of a kernel is the generic value in this model after normalizing the four cosets.
At complexity \(k\) use a single bound \(D\) for the exceptional exponents.
Increase \(D\) if necessary to bound the offsets of each term of the word ball in the coset matrices.

### A family of surfaces

Let \(f(s)=s(s+a)/(1+a s)\) with \(0<a<1\).
Use coordinates \((x,s,y)\) on the three-torus and, for positive integers \(N,M\), the map
\[
  \Phi(x,s,y)=(x,s,y x^N f(s)^M).
\]
It carries product Haar measure to itself by rotation in the third coordinate.
Write \(\nu_y\) for the pushforward of Haar measure in the first two coordinates at fixed \(y\).
Choose \(N>2D\).
For each \(y\) a nonzero Laurent polynomial with exponents bounded by \(D\) remains nonzero almost everywhere for \(\nu_y\).
Indeed the powers \(x^{j+Nl}\) distinguish every pair of exponents \(j,l\) of the first and third variables.
Each nonzero group of coefficients is a nonzero Laurent polynomial in \(s\) times a nonvanishing factor \(y^l f(s)^{M l}\).
The conclusion follows by Fubini.
Consequently every \(\nu_y\) gives the correct ranks for all matrices of complexity at most \(k\), simultaneously.
For the countably many matrices over \(E G\), remove a single Haar-null set of \(y\)'s.
This works by the exceptional-set description and Fubini under \(\Phi\), without any common degree bound for that family.

Enlarge the list of lattices by their four sign transforms under \(H/T\).
Put each into a rational plane \(A j+B l_2+C l=0\) in the exponent lattice, where \(l_2\) is the exponent of the second variable.
Increase \(N\) to avoid \(C=A N\) for each plane with \(B=0\).
Choose \(M>\max_{B\ne0}|(A N-C)/B|\), taking an arbitrary positive \(M\) for an empty list.
Every nonconstant character from a listed plane then has zero mean for every \(\nu_y\).
Indeed if \(j+Nl\ne0\) integrate in \(x\).
If \(j+Nl=0\) and \(l=0\), use the nonzero second power.
Otherwise \(B\ne0\) and \(|l_2|<M|l|\).
Since \(f\) has Fourier support at positive integers, \(s^{l_2} f(s)^{M l}\) has zero mean, using conjugation for \(l<0\).
This gives the required regular traces on \(F\times L\), because the four diagonal entries on \(K\) correspond to the four conjugate words and lattice characters.

For any nonzero exponent vector, without the plane condition, the character on a surface has no atoms.
This follows by integrating in \(x\) when the first power \(j+Nl\) is nonzero.
In the remaining case the function \(s^{l_2} f(s)^{M l}\) is nonconstant rational by the zero at \(-a\) or by its nonzero second power.
If all three exponents are bounded by \(D\) the character is Haar, since a nonzero \(l\) gives \(j+Nl\ne0\) and the other cases are individual nonzero powers or a product of them.

For \(g\ne e\) in \(G\), \(g^4\in K\) is nonidentity.
If its free component is nontrivial, every diagonal fiber of \(g^4\) is Haar by free regularity.
Otherwise use the preceding character calculation.
Diffuseness of the fourth power implies diffuseness of \(g\).
For the short-word Haar assertion take \(D\) initially large enough for the four coset offsets of all words of length at most \(4k\).
The trace of any power of \(g\) outside \(K\) vanishes by the coset matrix.
For powers in \(K\) use the smallest positive power \(g^r\in K\), \(r\le4\), and the preceding Haar calculation on that power.
Thus each \(\nu_y\) gives the short-word assertion as well.

### Exact integrals and a missing kernel

For a finite real vector of integrable observations write \(F(y)\) for its averages under \(\nu_y\).
Discard a null set so it is finite, the countable rank tests hold and the finite parts of any requested one-sided infinite integrals are finite.
The target vector is \(\int F(y)\,dy\) for Haar probability \(dy\).
It is a convex combination of finitely many actual values at points in this conull set.
This is the probability case of [Bayer and Teichmann, Corollary 2 and Remark 2](../literature/pdf/BT06--author.pdf#page=3) with the constant coordinate included.
To verify this fact, the expectation lies in the closed convex hull by separation.
If it is on a relative supporting hyperplane there, the signed distance has one sign and mean zero, so we may restrict to a conull set in that hyperplane and reduce the affine dimension.
Otherwise the expectation lies in the relative interior.
A small simplex in the hull with this point in its relative interior can have its vertices approximated by points of the convex hull before closure, without losing the point.
Dimension zero is immediate.
This proves the assertion, including when prescribed exceptional points must be avoided.

Choose those points \(y_i\) and probability weights \(\alpha_i\), and use the measure
\[
    \eta=(1-\delta)\,dz+\delta\sum_i\alpha_i\nu_{y_i}
\]
with \(dz\) Haar probability on \(\mathbb T^3\).
Exact finite integrals are preserved.
The original Haar summand keeps divergent one-sided integrals divergent with the correct sign.
All the preceding rank and trace conclusions now hold and the state norm bound follows from convexity.

In the Laurent variables \(z_1,z_2,z_3\) take the product, over the chosen \(y_i\) and all four sign transforms, of the transforms of
\[
  z_3(1+a z_2)^M-y_i z_1^N\big(z_2(z_2+a)\big)^M .
\]
This is a nonzero element of \(\mathbb C T\).
It vanishes in every coset entry on every selected surface, and is nonzero in each of the four diagonal entries almost everywhere for Haar measure.
Thus its kernel trace is exactly \(\delta\).
The rank decomposition separates the regular component from the surface component and is nontrivial.
This also explains why the full edge law could not be among the observations.

For a finite adaptive transcript at the regular input take the finite union of its scalar queries and lattice lists, the largest complexity and the field generated by all its requested countable coefficient fields.
The same construction produces exactly the same replies.
Consequently the finite procedure cannot certify integrality on the indicated class.

## Current assessment

[Selected decision](#decision-reviewed-exact-observations)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T01:43 |
| status | open |
| reason | The simultaneous exact integrals, unrestricted ranks over a countable field and hidden complex nullity await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact observation classes and faithful reduced tracial alternatives with an arbitrarily prescribed scalar nullity. |
| argument | [Argument](#argument) | Coset fields, uniform exceptional exponents, rotation along algebraic surfaces and exact finite integrals. |
| dependency | [C834](Yin_C_A0834_v1.md#decision-reviewed-amalgam-tests) | The fixed torsion-free group, coset matrix convention and reduced characterization. |
| dependency | [C833](Yin_C_A0833_v1.md#decision-reviewed-free-pair) | Free-pair matrix ranks, bounded affine presentations and dehomogenization. |
| dependency | [GGOW20](../audits/literature/GGOW20/Yin_U001.md#exact-interface-and-definitions) | Existence of finite nonsingular substitutions for the two-variable affine pencils by Theorem 1.4 with the constant slot included. |

### Decision reviewed-exact-observations

| Field | Value |
| --- | --- |
| date | 2026-12-20T01:48 |
| status | proved |
| reason | A finite positive combination of nonsingular specializations preserves the specified integrals and rank tests, and its union of supporting surfaces carries a common Laurent kernel. The fixed Haar component retains faithfulness and the prescribed infinite observations. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact observation classes and faithful reduced tracial alternatives with an arbitrarily prescribed scalar nullity. |
| argument | [Argument](#argument) | Coset fields, uniform exceptional exponents, rotation along algebraic surfaces and exact finite integrals. |
| dependency | [C834](Yin_C_A0834_v1.md#decision-reviewed-amalgam-tests) | The fixed torsion-free group, coset matrix convention and reduced characterization. |
| dependency | [C833](Yin_C_A0833_v1.md#decision-reviewed-free-pair) | Free-pair matrix ranks, bounded affine presentations and dehomogenization. |
| dependency | [GGOW20](../audits/literature/GGOW20/Yin_U001.md#exact-interface-and-definitions) | Existence of finite nonsingular substitutions for the two-variable affine pencils by Theorem 1.4 with the constant slot included. |
| support | [BT06](../audits/literature/BT06/readme.md#unaudited-discovery-overview) | Corollary 2 and Remark 2 for the probability case proved in the argument. |
| review | [R789](../audits/reviews/Yin_R_A0789_v1.md#finding) | Independent review of all simultaneous quantifiers, free ranks, degree bounds, finite moments and the separating matrix. |

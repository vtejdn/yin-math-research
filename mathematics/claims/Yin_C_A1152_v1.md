---
author: Yin
---
# Continuity at moving scalar parameters for exact points

For an arbitrary Sylvester rank, the order of every scalar polynomial controls the limiting distribution of matrix orders.
When the rank also varies, the exact condition for this continuity is uniform convergence on matrices from each finite-dimensional coefficient space.
Convergence on the individual matrices alone does not suffice.

I developed this comparison for Yin on 21 December 2026 UTC, applying the [exact points of C1078](Yin_C_A1078_v1.md#definition) to the scalar limits of [A0005](../tasks/Yin_T_A0005_v1.md#contract) and [A0008](../tasks/Yin_T_A0008_v2.md#original-question).
In the tracial case [C1145](Yin_C_A1145_v1.md#independence-and-continuity) used a regular realization of the greatest extension to the residue field.
Here the crucial estimate uses the small orders of a finite basis before passage to that field.
There is no regularity or characteristic assumption.

## Statement

Let \(k\) be algebraically closed, \(R\) a unital \(k\)-algebra and \(r\) a normalized Sylvester matrix rank on \(R\).
For \(Z\) a matrix polynomial over \(R\) in \(p\) commuting variables \(z\), let
\[
                        \alpha\longmapsto\mu_{r,Z,\alpha}
\]
be the [measure of C1151](Yin_C_A1151_v1.md#the-distribution-for-any-exact-point) on \([0,\infty]\), of mass the number of columns.
Use all nonnegative semivaluations on \(k[z]\) trivial on \(k^\times\), with pointwise convergence including the infinite value.
This map is continuous for the weak topology.

Let \(r_i\) be a net of ranks.
For a finite-dimensional \(k\)-space \(U\subset R\) and an integer \(N\ge1\) set
\[
     \Delta_{U,N}(r_i,r)=\sup\{|r_i(Y)-r(Y)|:Y\in M_N(U)\}.
\]
The following are equivalent.

1. For every \(U,N\), \(\Delta_{U,N}(r_i,r)\rightarrow0\).
2. For each fixed \(Z\), the difference between the two distribution functions for \(r_i,r\) tends to zero uniformly in both \(\alpha\) and the threshold.
3. For each \(Z\), on the net and every subnet, whenever \(\alpha_i\rightarrow\alpha\),
   \[
                   \mu_{r_i,Z,\alpha_i}
                           \longrightarrow\mu_{r,Z,\alpha}
                          \quad\text{weakly}.
   \]

If \(Z\) has size \(m\)-by-\(n\), degree at most \(d\) and coefficients in \(U\), include \(1\) in \(U\).
For every \(\ell\ge0\), the error in 2 is at most
\[
      \boxed{\quad \frac{npd}{\ell+d+1}
                   +2\Delta_{U,N}(r_i,r),
        \qquad N=(m+n)\binom{\ell+d+p}{p}.\quad}                  \tag{1}
\]
Here \(m,n,p\) may be taken positive.

## Argument

### Passing to an ultraproduct of residue fields

For any extension \(L/k\), let \(r_L\) be the greatest extension of \(r\) to \(R\otimes_k L\), by [C1028](Yin_C_A1028_v1.md#decision-reviewed-maximal-extension).
It restricts along field inclusions to the corresponding greatest rank by composition of natural extensions.
For a fixed matrix polynomial \(Y\) over \(R\) and a tuple \(c\) in \(L\), put \(V_c\) equal to the set of \(k\)-tuples satisfying every polynomial equation over \(k\) true at \(c\).
We use
\[
                        r_L(Y(c))=\sup_{u\in V_c} r(Y(u)).         \tag{2}
\]
Here is a proof in the present generality.
One may enlarge \(L\) to an algebraically closed extension.
In that field each rank sublevel is Zariski closed by [C1022](Yin_C_A1022_v1.md#polynomial-sublevels) and invariant under all automorphisms over \(k\), by greatestness.
As in [C1028](Yin_C_A1028_v1.md#invariance-and-order), a reduced echelon basis of its vanishing polynomials through any fixed degree is fixed coefficientwise.
The fixed field is \(k\) since any element outside it is transcendental and can be translated by one in a transcendence basis.
This gives equations over \(k\).
The sublevel through \(c\) contains \(V_c\), and every equation over \(k\) on \(V_c\) holds at \(c\), by specializing the finitely generated algebra of the coordinates with an inverse adjoined for any nonzero value.
Here we use the [weak Nullstellensatz](../audits/literature/The26b/Yin_U002.md#residue-fields-of-finite-type-algebras).
The sublevel at the supremum thus contains \(c\), proving (2).

If \(L=\prod_{\mathcal U} l_i\) is a field ultraproduct over \(k\) and \(c=[c_i]\), then
\[
                       \lim_{\mathcal U}r_{l_i}(Y(c_i))
                                             =r_L(Y(c)).           \tag{3}
\]
The left side defines a rank over \(R\otimes_k L\) by using representatives of scalar coefficients and finite sums in a \(k\)-basis of \(R\).
So it is at most the right side.
If the left side is less than \(a\), then almost all \(c_i\) along \(\mathcal U\) satisfy every individual equation over \(k\) of the \(k\)-sublevel at \(a\).
Indeed if one failed, specializing the coordinates with the inverse of that polynomial would contradict (2).
It follows that \(c\) satisfies all those equations.
The \(k\)-sublevel is closed by C1022, so (2) gives the reverse inequality on letting \(a\) decrease.

### The rank at one height in a limiting field

Take arbitrary scalar parameters \(\alpha_i\) converging to \(\alpha\) along an ultrafilter \(\mathcal U\).
Use the realizations of [C1151](Yin_C_A1151_v1.md#realizing-the-parameters-and-a-single-variable) in algebraically closed valued fields \(K_i\) with real value groups and coefficient fields \(l_i\) over \(k\).
Write \(v_i\) for the valuations and \(O_i\) for their rings.
For a fixed height \(T>0\), write \(\rho_{i,T}\) for the ranks of C1151.
As in [C1144](Yin_C_A1144_v1.md#continuity), take in the field ultraproduct the elements of limiting order greater than \(-\infty\), modulo elements of limiting order \(+\infty\).
This gives a field \(K\) with the limiting valuation \(v\), since a nonzero class has finite real order and admits inversion.
It is algebraically closed by lifting monic equations and choosing roots in the individual fields.
Their orders stay bounded below along the ultrafilter since at sufficiently negative order the highest power would be the unique term of least order.
The real value group is unchanged and \(K\) contains \(L=\prod_{\mathcal U}l_i\) with trivial valuation.
Its valuation ring \(O\) has a coefficient section of its residue field \(l\) containing \(L\), by the transcendence basis construction in C1151.
The classes of the scalar tuples realize \(\alpha\).

The ultralimit of the ranks defines a rank \(\sigma\) over \(R\otimes_k A_T\), \(A_T=O/\{v\ge T\}\).
To see this first use representatives integral at the individual indices.
A scalar of limiting order at least \(T\) contributes zero rank in the limit, and multiplying by a scalar of limiting order zero does not change it, by the product inequality.
The integral representatives form a subring of \(A_T\).
Every element of \(A_T\) is a fraction from this subring by a scalar of limiting order zero, since an order tending to zero from below can be corrected by multiplication by scalars of opposite order.
Here and below finitely many such corrections use a common denominator by taking the largest necessary order.
These denominators are units in \(A_T\) and have limiting rank one.
Thus clearing them gives the asserted rank, using the product inequality and the rank axioms after clearing common denominators.
It restricts to \(r\) on \(R\).

We claim that \(\sigma\) restricts to \(r_l\) on the coefficient section and satisfies (1) of C1151 there.
The upper bounds are automatic.
The restriction is at most \(r_l\) by greatestness, and multiplication by a scalar of order \(T/2\) retains at most half of the rank by the triangular comparison of C1151.
For the lower bounds we prove, for any matrix \(X\) over \(R\otimes_k O\) and \(0\le s<T\),
\[
                         \sigma(u_s X)
                           \ge(1-s/T)r_l(\bar X).                 \tag{4}
\]
Here again \(u_s\) has value \(s\) and bars denote the residues.
It suffices to consider \(X\) given by integral representatives.
Clearing a denominator as above does not change the rank of the residual matrix since its residue is nonzero.
Write \(X_i=Y(x_i)\) for these representatives with a fixed polynomial matrix \(Y\) over \(R\) of degree at most \(d\), and let \(x\) be their scalar tuple in \(O\).

### Many independent coefficients of small order

Fix \(\ell\ge0\).
Use the \(L\)-spans of monomials at \(\bar x\) through degrees \(\ell\) and \(\ell+d\) in \(l\), of dimensions \(h\) and \(q\) respectively.
Choose nested monomial bases.
Write \(D\) for the matrix over \(R\otimes_k L\) obtained by multiplying by \(Y(\bar x)\) from the first scalar space to the second.
By [the finite restriction estimate in C1028](Yin_C_A1028_v1.md#every-finite-restriction-bounds-the-competitor),
\[
                             r_L(D)\ge h r_l(\bar X).              \tag{5}
\]
Indeed \(L\) is algebraically closed by taking roots at the indices and \(r_l\) is the greatest extension of \(r_L\), by restriction and greatestness over \(r\).
Apply the row estimate to the transpose over the opposite ring, as in C1151.

Represent each of the finitely many scalar multiplication constants by a tuple from \(l_i\), and use \(D_i\) for the resulting matrices.
Use the same basis monomials evaluated at \(x_i\) in \(O_i\).
The following facts hold along \(\mathcal U\).

* Errors in the finitely many multiplication formulas on basis monomials have order bounded below by some fixed \(c>0\), since their residues in \(l\) vanish.
* All nontrivial \(l_i\)-linear combinations of the \(q\) lifted basis elements have orders tending **uniformly** to zero.
  Otherwise choose nonzero vectors of coefficients giving order at least a fixed \(\epsilon>0\) on a set in the ultrafilter.
  Their classes give a nonzero vector over \(L\) and a zero combination of the chosen basis in \(l\), a contradiction.

Thus, at the relevant indices, change the output basis over \(l_i\) to have strictly increasing orders \(\beta_{i,j}\), all tending uniformly to zero.
This is possible since \(l_i\) is the whole residue field, by cancellation of equal leading residues.
It preserves the error bound \(c\), by the ultrametric inequality, and does not change \(r_{l_i}(D_i)\).
We continue to write \(D_i\) in these coordinates.

Choose any \(0<\epsilon<\min(c,T-s)\).
For almost all indices along \(\mathcal U\) the corresponding order measures satisfy
\[
                        \mu_{X_i}([0,\epsilon])
                                  \ge r_{l_i}(D_i)/q .             \tag{6}
\]
Here is the row comparison with the errors included.
Stack the output blocks of \(D_i\) in the chosen order.
At a block with basis scalar \(e\), impose the earlier block equations on the input coefficients.
The image dimension of this block on their kernel is the rank increment, by [C982](Yin_C_A0982_v1.md#dimensions-of-projected-equations).
Sum the input blocks with the input basis scalars and multiply by \(u_\epsilon/e\), now using an element \(u_\epsilon\) of order \(\epsilon\) in \(O_i\).
This quotient is integral for the indices in question.
The output under \(X_i\) is \(u_\epsilon\) times the chosen block, up to later blocks of strictly larger order and errors of order at least \(c\).
At height \(\epsilon+\delta\) all these other terms vanish for small enough \(\delta>0\) at this index.
By [C1151 (6) and (10)](Yin_C_A1151_v1.md#reading-the-two-sides-of-a-threshold) the right derivative of \(F_{X_i}\) at \(\epsilon\) therefore bounds the block increment from above.
The derivative is at this individual index and there is no need to choose \(\delta\) uniformly.
Averaging over the \(q\) blocks proves (6).

Taking the scalar of order \(s\) at each index, (6) and the height identity give
\[
  \rho_{i,T}(u_s X_i)
      =F_{X_i}(T-s)/T
      \ge\frac{T-s-\epsilon}{T}\,\frac{r_{l_i}(D_i)}q .
\]
In this expression (3) applies to \(D_i\) **before** the changes of basis, which preserve the ranks.
Take the ultralimit, use (5) and let \(\epsilon\downarrow0\).
For fixed \(\ell\) this gives the lower bound in (4) multiplied by \(h/q\).
Let \(\ell\rightarrow\infty\), using the [polynomial dimension estimate of C1150](Yin_C_A1150_v1.md#counting-polynomial-dimensions) over \(L\).
This proves (4).

The claim about the section follows by applying (4) there with \(s=0,T/2\).
By [the uniqueness in C1151](Yin_C_A1151_v1.md#a-single-multiplier), \(\sigma\) is the selected rank at height \(T\).
This holds for every \(T>0\), so the integrals of \((T-x)_+\) tend along the ultrafilter to those of the measure for \(\alpha\).
Together with total mass these determine weak convergence.
Indeed piecewise linear continuous functions constant beyond a finite endpoint approximate all continuous functions on the compact half-line uniformly, and are linear combinations of those tests and constants.
This proves continuity since the ultrafilter was arbitrary.

### Allowing the rank to vary

In [C1151 (4)](Yin_C_A1151_v1.md#the-distribution-for-any-exact-point) the \(H_{\ell+d}\) output increments are each differences of two ranks on matrices over \(U\) of sizes at most \(N\), by the monomial count.
Rectangles can be padded by zeros.
Thus the lower bounds for \(r_i\) and \(r\) there differ by at most \(2\Delta_{U,N}(r_i,r)\).
Each distribution function lies between its lower bound and that bound plus the first term of (1).
This proves (1), and 1 implies 2 by first choosing \(\ell\) large and then using convergence at the indicated fixed \(N\).
Condition 2 together with continuity for \(r\) gives 3 by integration on every finite interval.

If 1 fails, a subnet has \(N\)-by-\(N\) matrices over one fixed \(U\) separating the ranks by a fixed positive amount.
Write them as a single affine matrix \(Z(z_i)\) using scalar coordinates in a basis of \(U\).
Pass to another subnet on which the profiles of evaluation at \(z_i\) converge.
These profiles give order zero to nonzero values and infinity to zero.
Compactness follows from the closed semivaluation conditions on the product of compact intervals.
Their order measures consist of the two masses at zero and infinity, with the mass at zero equal to the matrix rank by C1151.
Condition 3 and the fixed-rank continuity would give the same weak limit for both nets of measures, contradicting separation by the continuous function \((1-x)_+\).
This proves 1.

For the distinction from pointwise convergence, take \(R=k[y]\) and the ranks of evaluation at distinct scalars \(a_i\), indexed by the positive integers.
These converge pointwise to rank over \(k(y)\), by minors.
But \(y-a_i\) has value zero for the rank at index \(i\) and value one for the limiting rank.
Even the two-dimensional space spanned by \(1,y\) detects the failure of 1.

## Current assessment

[Selected decision](#decision-reviewed-moving-exact-points)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-21T20:21 |
| status | open |
| reason | Check the residue field and the lower bound for moving lifts, as well as both directions of the uniform convergence criterion. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Continuity, equivalence of 1–3, uniform error and the pointwise distinction. |
| argument | [Argument](#argument) | Whole proof, in particular the use of changing bases in (6) and the order of the limits. |
| dependency | [C1028](Yin_C_A1028_v1.md#decision-reviewed-maximal-extension) | Greatest natural ranks over algebraically closed fields, restriction, invariance, finite restriction on the opposite ring. |
| dependency | [C1022](Yin_C_A1022_v1.md#decision-reviewed-generic-center) | Polynomial rank sublevels for all ranks. |
| dependency | [The26b](../audits/literature/The26b/Yin_U002.md#residue-fields-of-finite-type-algebras) | Specializations at closed points preserving nonzero elements. |
| dependency | [C1151](Yin_C_A1151_v1.md#decision-reviewed-abstract-orders) | Multiplier characterization, existence in chosen fields, height identities, bounds on distribution functions, row lifting and (6) there. |
| dependency | [C1144](Yin_C_A1144_v1.md#decision-reviewed-valued-orders) | Limiting field of bounded orders and rank after clearing limiting units. |
| dependency | [C982](Yin_C_A0982_v1.md#decision-reviewed-arbitrary-base) | Increments from the image on the preceding kernel. |
| dependency | [C1150](Yin_C_A1150_v1.md#decision-reviewed-finite-orders) | Growth bound for polynomial spaces and width of the mass interval. |
| support | [C1145](Yin_C_A1145_v1.md#decision-reviewed-tracial-orders) | Continuity in the tracial case. |

### Decision reviewed-moving-exact-points

| Field | Value |
| --- | --- |
| date | 2026-12-21T20:26 |
| status | proved |
| reason | The independent reader confirms continuity, the estimate and necessity of the uniform rank condition when arbitrary finite numbers of scalar variables are used. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Continuity, equivalence of 1–3, uniform error and the pointwise distinction. |
| argument | [Argument](#argument) | Whole proof, in particular the use of changing bases in (6) and the order of the limits. |
| dependency | [C1028](Yin_C_A1028_v1.md#decision-reviewed-maximal-extension) | Greatest natural ranks over algebraically closed fields, restriction, invariance, finite restriction on the opposite ring. |
| dependency | [C1022](Yin_C_A1022_v1.md#decision-reviewed-generic-center) | Polynomial rank sublevels for all ranks. |
| dependency | [The26b](../audits/literature/The26b/Yin_U002.md#residue-fields-of-finite-type-algebras) | Specializations at closed points preserving nonzero elements. |
| dependency | [C1151](Yin_C_A1151_v1.md#decision-reviewed-abstract-orders) | Multiplier characterization, existence in chosen fields, height identities, bounds on distribution functions, row lifting and (6) there. |
| dependency | [C1144](Yin_C_A1144_v1.md#decision-reviewed-valued-orders) | Limiting field of bounded orders and rank after clearing limiting units. |
| dependency | [C982](Yin_C_A0982_v1.md#decision-reviewed-arbitrary-base) | Increments from the image on the preceding kernel. |
| dependency | [C1150](Yin_C_A1150_v1.md#decision-reviewed-finite-orders) | Growth bound for polynomial spaces and width of the mass interval. |
| support | [C1145](Yin_C_A1145_v1.md#decision-reviewed-tracial-orders) | Continuity in the tracial case. |
| review | [R1105](../audits/reviews/Yin_R_A1105_v1.md#finding) | All claims, equations (1)–(6), the counterexample and dependencies. |

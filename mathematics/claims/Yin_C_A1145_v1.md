---
author: Yin
---
# Orders at valued parameters for tracial ranks

A real valuation on scalar parameters records which polynomial combinations are small and by how much.
For matrices with coefficients in a tracial algebra it determines a whole distribution of orders.
This distribution will require no information about the coefficients beyond the ranks of matrices over the original algebra.
An additional scalar residue field in the valuation has to act with the greatest rank over the original one.
We show that this requirement suffices, even if the center of the regular closure is diffuse.

I developed this application of the exact observations of [C1078](Yin_C_A1078_v1.md#definition) for Yin on 21 December 2026 UTC, in connection with [A0003](../tasks/Yin_T_A0003_v3.md#contract) and [A0006](../tasks/Yin_T_A0006_v2.md#contract).
For a group satisfying the determinant bound, [C1144](Yin_C_A1144_v1.md#statement) uses a valuation on integer polynomials.
Here we use polynomials with all complex coefficients.
There is no group or determinant hypothesis.

## Statement

### The extension at one height

Let \(R\) be a unital complex star algebra and let \(r\) be the matrix rank obtained from a unital star homomorphism
\[
            R\longrightarrow L^0(M)
\]
for a finite von Neumann algebra with a faithful normal tracial state.
We sum the trace on matrix diagonals.
We allow a kernel of the map.
Write \(E\) for the rank closure of the star-regular closure of the image, and \(C=Z(E)\).
Also write \(r\) for the trace rank on \(E\).
For a field extension \(L/\mathbb C\), let \(r_L\) be the greatest normalized Sylvester rank extending \(r\) on \(R\otimes_{\mathbb C} L\), which exists by [C1028](Yin_C_A1028_v1.md#decision-reviewed-maximal-extension).
Use the analogous notation on \(E\).

Take an algebraically closed field \(K\) with real additive valuation \(v\) onto \(\mathbb R\) on nonzero elements, containing the trivially valued field \(\mathbb C\).
Set \(v(0)=\infty\), \(O=\{v\ge0\}\), \(k=O/\{v>0\}\), \(A_t=O/\{v\ge t\}\) for \(t>0\).
Use bars for reduction to \(k\) and use only coefficient field sections over \(\mathbb C\).
Tensor products in the statement are over \(\mathbb C\).

There is a unique normalized Sylvester matrix rank \(\rho_t\) on \(R\otimes A_t\) satisfying
\[
     \boxed{\quad \rho_t(1\otimes c)=(1-v(c)/t)_+,\qquad
                   \rho_t|_{R\otimes k}=r_k.\quad}                 \tag{1}
\]
Use any integral lift for the scalar and any one section for \(k\).
The result works for every section simultaneously.
For \(E\) in place of \(R\), the rank in (1) restricts to that of \(R\).
On \(E\) the second requirement can be replaced by agreement with \(r\) on \(E\) and the central tests
\[
   \rho_t\left(\sum_{j=1}^b z_j\otimes c_j\right)
                    = r([\,z_1\ \cdots\ z_b\,])
       \quad(z_j\in C,\ c_j\in A_t,\
              \bar c_1,\ldots,\bar c_b
                        \text{ linearly independent over }\mathbb C).          \tag{2}
\]
Prescribing the values of (2) only on a coefficient field section suffices.
In this test linear independence refers to the coefficients of the single sum, with no bound on their number.

### A measure from the ranks

For \(X\) over \(R\otimes O\) with \(n\) columns there is a unique positive Borel measure \(\mu_X\) of mass \(n\) on \([0,\infty]\) given by
\[
     F_X(t)=t\rho_t(X\bmod \{v\ge t\})
               =\int(t-s)_+\,d\mu_X(s),\qquad t>0.                \tag{3}
\]
It satisfies
\[
           \mu_X(\{0\})=r_k(\bar X),\qquad
                    \mu_X([0,\infty))=r_K(X).                     \tag{4}
\]
The two product inequalities and the additivity of \(\int s\,d\mu_X(s)\) for square matrices in [C1144 (2)–(3)](Yin_C_A1144_v1.md#products-and-the-rank-lattice) hold here too.
If all matrix values on \(R\) belong to \(h^{-1}\mathbb Z\), \(h\) a positive integer, the measure consists of \(nh\) masses of weight \(1/h\) with repetitions allowed.
Each finite location belongs to the value group of any field between \(\mathbb C\) and \(K\) over which the coefficients are defined.

Let \(Z(z)\) be a matrix polynomial with coefficients in \(R\) in finitely many central variables.
For \(z_*\in O^b\) the measure of \(Z(z_*)\) depends only on the rank \(r\) on \(R\) and the values
\[
                 \alpha(f)=v(f(z_*)),\qquad f\in\mathbb C[z].
\]
Every nonnegative semivaluation \(\alpha\) of these polynomials trivial on \(\mathbb C^\times\), as in [C1144 (4)](Yin_C_A1144_v1.md#varying-the-group-and-the-valued-parameters), occurs.
At fixed \(r\) the map from \(\alpha\) with pointwise convergence to measures with weak convergence on \([0,\infty]\) is continuous.
For a fixed matrix and fixed scalar parameter the measures are also independent of the particular tracial representation giving \(r\).

### One parameter

Take \(w\in O\) of value one.
For \(X(w)=\sum_{j\ge0}X_jw^j\) a matrix polynomial over \(R\) define
\[
             T_m(X)=(X_{i-j})_{0\le i,j<m},\qquad
                          a_m=r(T_m(X)),\quad a_0=0,
\]
with missing coefficients zero.
Then the only possible orders are nonnegative integers and infinity, and
\[
               \mu_{X(w)}([0,m))=a_m-a_{m-1},\qquad m\ge1.         \tag{5}
\]
In particular for \(X(w)=A-w I_n\),
\[
          \boxed{\quad \mu_{X(w)}([m,\infty])
                         = r(A^{m-1})-r(A^m)
                             \quad (m=1,2,\ldots).\quad}           \tag{6}
\]
This measure has no mass at infinity and its first moment is \(n-\lim_m r(A^m)\).
These formulas refine the limiting rank of [C1046](Yin_C_A1046_v1.md#statement) and the local divisor of [C1052](Yin_C_A1052_v1.md#local-orders) in the tracial case.

## Argument

### Testing the center after a scalar extension

We use [C1139](Yin_C_A1139_v1.md#central-scalars-and-rank-distance) on \(E\).
It applies since rank closure preserves the star-regular operations by [C417](Yin_C_A0417_v1.md#operations-and-limits).
For every algebraically closed extension \(L/\mathbb C\), consider a normalized rank \(\theta\) extending \(r\) on \(E\otimes L\).
We claim
\[
  \theta=r_L
   \ \Longleftrightarrow\
   \theta\left(\sum z_j\otimes c_j\right)
           =r([\,z_1\ \cdots\ z_b\,])
      \quad(z_j\in C,\ c_j\in L
                          \text{ independent over }\mathbb C).     \tag{7}
\]
Moreover \(r_L\) is realized in a star-regular ring and extends to the star-regular closure there by the actual rank.

Write \(p\) for the join of the supports of the \(z_j\).
This is a central projection of \(E\).
One can compute it using relative inverses and finite joins over \(E\).
The right side in (7) is \(r(p)\), and this upper bound is automatic by factoring through \(p\).
For a rank satisfying the displayed tests every central element \(a\in C\otimes L\) satisfies \(\theta(a^2)=\theta(a)\).
Indeed expand it in independent \(c_j\) and expand its square in a basis of the span of their pairwise products.
The union of the supports of the coefficients does not change.
To see this use the commutative von Neumann algebra of the bounded spectral projections of the \(z_j\).
Equivalently, on the complement of the support for the square, all coefficients of the square vanish.
At each complex list of values of the \(z_j\) the vanishing of the square in the field \(L\) implies vanishing of every \(z_j\), by independence.
Applying this implication in the simultaneous measurable functional calculus gives the stated equality of supports.
Now C1139 gives uniqueness from the central values.

Here is a regular realization attaining the bound.
Choose an embedding of \(L\) over \(\mathbb C\) into an ultrapower of \(\mathbb C\), with image closed under conjugation.
Map a transcendence basis to algebraically independent classes of real numbers.
For this take as indices finite lists of nonzero polynomials in the basis symbols over \(\mathbb C\), use real assignments avoiding their zeros, and extend the filter of tails to an ultrafilter.
Such assignments exist by the polynomial root bound over the infinite real subset, applied in one variable at a time.
The ultrapower is algebraically closed by coordinatewise factorization.
Use the relative algebraic closure of the generated field there, which is invariant under conjugation.

Use the same ultrafilter to map \(E\otimes L\) to the rank ultraproduct of copies of \(E\), by constant elements and scalar sequences.
The latter ring is star-regular by taking coordinatewise inner inverses and using \(r(XX^*)=r(X)\) to check properness of the involution modulo rank zero.
Its ultralimit rank is faithful on elements.
We check (7) for this pullback by a finite-dimensional argument that we will also use for continuity.

### A subspace estimate

For fixed \(z=(z_1,\ldots,z_b)\) as above and a complex subspace \(V\subseteq\mathbb C^b\), let \(p_V\le p\) be the largest central projection there on which \(z\) lies in \(V\).
Use the simultaneous kernels of a finite set of linear equations for \(V\).
In particular \(p_0=0,\ p_{\mathbb C^b}=p\) and \(p_{V\cap W}=p_Vp_W\).
Suppose \(V_i\) is a family along an ultrafilter such that no fixed nonzero vector belongs to \(V_i\) on a set in the ultrafilter.
Then
\[
                           \lim_\omega r(p_{V_i})=0.              \tag{8}
\]
Otherwise choose a fixed \(W\) of least dimension with \(\lim_\omega r(p_{V_i\cap W})=c>0\).
On a set in the ultrafilter the intersections are proper subspaces of \(W\).
Having selected finitely many of them, select another with weight greater than \(c/2\) and intersections with the earlier ones of total weight less than \(c/4\).
This is possible since every fixed proper subspace of \(W\) gives limiting intersection weight zero.
Their central projections would gain more than \(c/4\) in the join at every step, a contradiction.

For independent \(c_j\in L\) use the hyperplanes or whole spaces
\[
                      V_i=\{x:\ \sum_j c_{ji}x_j=0\}
\]
defined by their representatives in the scalar ultrapower.
They satisfy the hypothesis of (8).
Thus \(r(\sum_j c_{ji}z_j)=r(p)-r(p_{V_i})\) tends along the ultrafilter to \(r(p)\).
This proves attainment in (7).
Since the greatest rank dominates this pullback, it too satisfies the test, proving (7).
The star-regular closure \(J\) of the image in this ultraproduct is an epic target of \(E\otimes L\) by [JZ19, Proposition 6.1](../audits/literature/JZ19/Yin_U001.md#epic-rank-linearization) applied to the image and by surjectivity onto the image.
The involution on \(L\) here is only used to construct this target.

### Passing from the residue field to the valuation ring

Choose a coefficient field lifting \(k\) over \(\mathbb C\) as in [C1144](Yin_C_A1144_v1.md#sections-and-ranks).
For \(E\) apply (7) with \(L=k\).
By [C1040 (2)](Yin_C_A1040_v1.md#arbitrary-other-factors) over \(k\), the ranks on \(E\otimes A_t\) restricting to \(r_k\) on \(E\otimes k\) come by restriction from \(J\otimes_k A_t\) with the actual rank on \(J\).
Consequently [C1136 (1)](Yin_C_A1136_v1.md#scalar-extension) with valuation \(v/t\) gives existence and uniqueness under (1).

The resulting rank satisfies (2).
For the coefficients lifted from the residue field this follows from (7).
All powers of the resulting central sum have the same rank \(r(p)\) by the square identities and monotonicity of the ranks of powers.
Changing the lifts changes the sum by a nilpotent central element since the finitely many differences have positive order.
Thus some power of the original sum is a multiple of the new one.
The upper bound \(r(p)\) still holds, proving (2).
This also proves independence of section and the asserted converse by (7).

The map \(R\to E\) factors as a ring epimorphism to the actual star-regular closure followed by a rank dense inclusion, by the same result of JZ19.
Use C1040 over \(\mathbb C\) with \(A_t\) and with \(k\) as the other tensor factor.
The order isomorphism for \(k\) identifies the two greatest ranks on the residue rings, since they are greatest among the ranks with the prescribed restrictions to \(E\) and \(R\), respectively.
The two extension correspondences commute with restriction, by uniqueness.
This proves (1) on \(R\), and makes it independent of the particular representation.

### A formula for central sums

Take a finite-dimensional complex subspace of \(K\).
It has a basis \(b_1,\ldots,b_d\) of nondecreasing values \(s_j\) such that at each common value \(s\) the elements \(b_j/u_s\) have independent residues over \(\mathbb C\), with \(v(u_s)=s\).
Indeed the filtration by value has only finitely many jumps since elements of distinct values are independent.
Choose bases in the successive quotients.
Hence the order of every nonzero linear combination is the least value used.
If the space is spanned by integral elements we may take all \(s_j\ge0\).

For \(z_j\in C\) and such an integral basis let \(p_s\) be the part of the join of the supports at value \(s\) outside the joins at lower values.
These are disjoint central projections.
Then
\[
                  \rho_t\left(\sum z_j\otimes b_j\right)
                            =\sum_s r(p_s)(1-s/t)_+.              \tag{9}
\]
Indeed on \(p_s\) divide by \(u_s\) before truncation, using only the nonvanishing coefficient terms there.
The resulting element has rank \(r(p_s)\) by (2) for the terms of order zero and the same nilpotent argument for the higher terms.
For that argument the sum at order zero can first use the section, ensuring full rank of all its powers in the corner.
Multiplication by \(u_s\) gives rank exactly \(r(p_s)(1-s/t)_+\).
For the scalar times \(p_s\) use [C1136 (4)](Yin_C_A1136_v1.md#disjoint-intervals-in-the-valuation) in \(J\).
Multiplication in that corner by an element of full corner rank does not change the rank by the product inequality, or by adding the identity of the complementary corner first.
Ranks on the disjoint central parts add.

### Compatibility and the endpoints

We explain how the arguments of C1144 apply and where they require the stronger central test here.
On \(E\otimes A_t\), for \(0<a\le t\), the rank of \(X\) at height \(a\) equals \(t/a\) times the rank of \(u_{t-a}X\) at height \(t\), with any lift.
This follows in \(J\otimes_k A_t\) by [C1144 (6)](Yin_C_A1144_v1.md#comparing-the-heights), whose proof uses only regularity of the ring of coefficients, the scalar values and uniqueness in C1136.
In detail, the proposed shorter rank has the shorter scalar values, and the rank of a scalar times any matrix over \(J\) factors by the scalar rank since that matrix factors through its image idempotent and conversely.
Thus it has the required restriction to \(J\), proving the claim by uniqueness.
Restriction gives the same compatibility on \(R\).
The convexity, Lipschitz bound, distribution formula and product argument of [C1144](Yin_C_A1144_v1.md#multiplication) use only this compatibility and the Sylvester axioms.
These prove (3) and both product assertions, and \(F_X(t)/t\) for small positive \(t\) is the rank of the lifted residue since only finitely many coefficients occur.
This gives the first equality of (4).

The limit of \(F_X(t)/t\) for \(t\rightarrow\infty\) again gives a rank extending to the full field by clearing denominators, since each nonzero scalar has limiting rank one.
It suffices to identify it on \(E\otimes K\).
Apply (9) after clearing denominators and choosing an adapted basis for the span of the scalar entries of a central sum as in (7).
Changing the basis does not change the joint support of the \(z_j\).
Hence the limiting rank satisfies (7) for \(K\).
The restriction to \(R\otimes K\) gives the second equality of (4) by C1040.

If \(r\) on \(R\) has values in \(h^{-1}\mathbb Z\), so does \(r\) on \(E\) by [C1040 (3)](Yin_C_A1040_v1.md#arbitrary-other-factors) and closedness of the lattice.
The ultraproduct rank on \(J\) has the same property since each matrix rank is an ultralimit of ranks on \(E\).
Use the proof of [C1144 on a rank lattice](Yin_C_A1144_v1.md#what-a-rank-lattice-implies) with \(J\) as regular ring of coefficients over \(k\), taking the field of definition in the statement as \(F\).
The section in that proof extends the given complex scalars, and (1) holds for the resulting section.
The proof only uses the faithful regular ring rank with the lattice, the scalar formula for each idempotent, and diagonalization in the completed valued division rings of the simple blocks.
It therefore gives the stated masses and locations.

### Independence and continuity

Apply [the valued field construction of C1144](Yin_C_A1144_v1.md#realizing-and-comparing-scalar-parameters) over \(\mathbb C\) to realize \(\alpha\).
Two realizations share a valued subfield containing the given tuple with full value group, algebraically closed residue field and a section over \(\mathbb C\), by the same normal extension and independent value construction.
There is no size bound needed in (7).
On the smaller field (1) and (2) still give existence and uniqueness, since its residue field is algebraically closed and a section exists.
Restriction preserves (2), because independence of residues over \(\mathbb C\) persists and the lifts are immaterial.
Thus the measures agree.

For continuity take any convergent family of scalar tests along an ultrafilter, using realizing fields \(K_i\).
This suffices since a failure of continuity would admit an ultrafilter containing the inverse images of all neighborhoods of the limiting tests but missing a neighborhood of the asserted measure.
Form the limiting valued field as in [C1144](Yin_C_A1144_v1.md#continuity), taking elements of limiting order greater than \(-\infty\) modulo those of limiting order \(+\infty\).
It is algebraically closed by the same monic root bound, contains \(\mathbb C\) with trivial valuation and has all real values.
For every \(t\) the ultralimit of ranks on \(E\otimes A_{i,t}\) gives a rank on \(E\otimes A_t\) with the required scalar and \(E\) restrictions.
Indeed tensoring the constant \(E\) with the ultraproduct of the scalar rings gives a map into the ultraproduct of the tensor rings.
Scalar differences of limiting order at least \(t\) are killed in rank, and inverting central denominators of limiting order zero gives all required scalars by clearing negative orders tending to zero.

To check (2), clear one such denominator and choose integral representatives \(c_{ij}\).
Although their residues in the individual fields may be dependent, for every \(0<\epsilon<t\) the spaces
\[
           V_i=\{x\in\mathbb C^b:
                       v_i(\textstyle\sum_j x_j c_{ij})\ge\epsilon\}
\]
satisfy (8) by independence of the limiting residues.
With \(p\) as before, equation (9) gives
\[
  (1-\epsilon/t)\big(r(p)-r(p_{V_i})\big)
        \le \rho_{i,t}\left(\sum z_j\otimes c_{ij}\right)\le r(p).
\]
In fact a change to an adapted basis identifies \(V_i\) by vanishing of the coordinates of values below \(\epsilon\).
This argument also allows relations among the \(c_{ij}\) by taking a basis of their span.
Use (8) and let \(\epsilon\) decrease to zero.
Thus the ultralimit is the unique rank of (1).
The functions \((t-s)_+\) and constants span a uniformly dense subspace on \([0,\infty]\), by piecewise linear interpolation with constant tails, so this gives weak continuity.

### Calculating the orders in one variable

Let \(q\ge1\) be an integer and choose \(u^q=w\).
At height \(j/q\), \(j\ge1\), the image of the subring \(\mathbb C[u]\) is \(\mathbb C[u]/u^j\), since distinct powers have distinct values.
The rank on the tensor product of this ring with \(E\) is normalized rank on the \(j\) multiplication coordinates over \(E\).
Indeed the discrete proof in [C1137](Yin_C_A1137_v1.md#the-ring-of-moving-scalars) applies to \(E\) and this ring, with scalar values \(1-i/j\) for \(0\le i\le j\).
Write \(j=mq+c\), \(0\le c<q\).
Multiplication by \(X(u^q)\) separates the monomials in \(u\) by their exponents modulo \(q\).
It has \(q-c\) triangular blocks \(T_m(X)\) and \(c\) blocks \(T_{m+1}(X)\), allowing blocks with no coordinates.
Consequently
\[
                         F_X(j/q)=(1-c/q)a_m+(c/q)a_{m+1}.
\]
Continuity gives linear interpolation between integer heights.
The left derivative at \(m\) proves (5).

For \(A-w I_n\) the kernel of \(T_m\) on affiliated columns consists of
\[
                  (A^{m-1}x,\ldots,Ax,x),\qquad A^m x=0.
\]
Projection to the last coordinate is an isomorphism onto the indicated kernel, so \(a_m=mn-(n-r(A^m))\).
Equation (5) gives (6).
The tails at integers tend to zero since \(r(A^m)\) decreases to a limit.
Their sum gives the first moment.

## Current assessment

[Selected decision](#decision-reviewed-tracial-orders)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-21T19:33 |
| status | open |
| reason | Inspect the rank at a residue extension, extension through the regular closure, continuity in all polynomial orders and the one-variable calculation. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Characterization (1)–(2), measure, endpoints, products, lattice assertion, continuity and (5)–(6). |
| argument | [Argument](#argument) | Whole argument including (7)–(9) and the transfer of the valued field and lattice calculations. |
| dependency | [C417](Yin_C_A0417_v1.md#operations-and-limits) | Operations on rank-closed regular subrings. |
| dependency | [C1028](Yin_C_A1028_v1.md#decision-reviewed-maximal-extension) | Greatest scalar extension over the complex numbers. |
| dependency | [C1139](Yin_C_A1139_v1.md#decision-reviewed-central-rows) | Uniqueness from central values with the square identities. |
| dependency | [JZ19](../audits/literature/JZ19/Yin_U001.md#epic-rank-linearization) | Epimorphisms into star-regular closures of the images. |
| dependency | [C1040](Yin_C_A1040_v1.md#decision-reviewed-base-change) | Order and restriction through the regular closure, tensor factors and additive rank groups. |
| dependency | [C1136](Yin_C_A1136_v1.md#decision-reviewed-valuation-product) | Product rank for the regular ring over the lifted residue field and scalar times idempotent formula. |
| dependency | [C1144](Yin_C_A1144_v1.md#decision-reviewed-valued-orders) | Sections, height comparison, products, lattice proof, valued field construction and limiting field argument as specified above. |
| dependency | [C1137](Yin_C_A1137_v1.md#the-ring-of-moving-scalars) | Grid version of the valuation ring product in the one-variable calculation. |
| support | [C1078](Yin_C_A1078_v1.md#definition) | Exact observation of rank differences. |
| support | [C1046](Yin_C_A1046_v1.md#statement) | Comparison with increasing triangular ranks. |
| support | [C1052](Yin_C_A1052_v1.md#local-orders) | Comparison with local multiplicity at a scalar point. |

### Decision reviewed-tracial-orders

| Field | Value |
| --- | --- |
| date | 2026-12-21T19:38 |
| status | proved |
| reason | The independent inspection confirms uniqueness under the central tests, passage to all coefficient parameters, both endpoints and the one-parameter calculation. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Characterization (1)–(2), measure, endpoints, products, lattice assertion, continuity and (5)–(6). |
| argument | [Argument](#argument) | Whole argument including (7)–(9) and the transfer of the valued field and lattice calculations. |
| dependency | [C417](Yin_C_A0417_v1.md#operations-and-limits) | Operations on rank-closed regular subrings. |
| dependency | [C1028](Yin_C_A1028_v1.md#decision-reviewed-maximal-extension) | Greatest scalar extension over the complex numbers. |
| dependency | [C1139](Yin_C_A1139_v1.md#decision-reviewed-central-rows) | Uniqueness from central values with the square identities. |
| dependency | [JZ19](../audits/literature/JZ19/Yin_U001.md#epic-rank-linearization) | Epimorphisms into star-regular closures of the images. |
| dependency | [C1040](Yin_C_A1040_v1.md#decision-reviewed-base-change) | Order and restriction through the regular closure, tensor factors and additive rank groups. |
| dependency | [C1136](Yin_C_A1136_v1.md#decision-reviewed-valuation-product) | Product rank for the regular ring over the lifted residue field and scalar times idempotent formula. |
| dependency | [C1144](Yin_C_A1144_v1.md#decision-reviewed-valued-orders) | Sections, height comparison, products, lattice proof, valued field construction and limiting field argument as specified above. |
| dependency | [C1137](Yin_C_A1137_v1.md#the-ring-of-moving-scalars) | Grid version of the valuation ring product in the one-variable calculation. |
| support | [C1078](Yin_C_A1078_v1.md#definition) | Exact observation of rank differences. |
| support | [C1046](Yin_C_A1046_v1.md#statement) | Comparison with increasing triangular ranks. |
| support | [C1052](Yin_C_A1052_v1.md#local-orders) | Comparison with local multiplicity at a scalar point. |
| review | [R1096](../audits/reviews/Yin_R_A1096_v1.md#finding) | All items, including the ultraproduct realization, formulas (7)–(9), the continuity argument and the dependencies and comparisons. |

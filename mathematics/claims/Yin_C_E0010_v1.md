---
author: Yin
---
# Ordinary ranks across a closed graph and the trace of its vacuum compression

For [E0003](../tasks/Yin_T_E0003_v1.md#contract) on [S7](../strategies/Yin_S_E0007.md#route) I use the part of an operator that carries a solution out of the solution space.
Its rank is computed on Hilbert space, before taking any quotient by trace-class approximation.
Both a system of linear equations and a commutator boundary have this form.

## Statement

### Displacement of an observed space

**Definition of the displacement rank.**
Write \(\operatorname{rk}\) for ordinary complex rank, with value \(\infty\) for any infinite-dimensional range.
For an operator \(D\) on a complex Hilbert space \(H\), use \(D^{(m)}\) for its diagonal action on \(H^m\).
For a closed subspace with projection \(E\) of \(H^m\) and a bounded \(D\) set
\[
             K_D(E)=(I-E)D^{(m)}E,\qquad d_D(E)=\operatorname{rk}K_D(E).
\]
For a bounded \(T:H^a\to H^b\) let \(\Gamma_T\) denote the projection onto its graph in \(H^{a+b}\).
The same notation applies to a closed densely defined \(T\).

Let \(F:H^q\to H^p\) be a bounded matrix and let \(J:H^q\to H^m\) select visible coordinates.
Put \(EH^m=\overline{J\ker F}\).
This is a full projected solution, with arbitrarily many hidden variables.
For any finite arrays \(x_j\in EH^m,\ y_i\in(I-E)H^m\), set \(B_{ij}=\langle y_i,D^{(m)}x_j\rangle\), taking the inner product linear in its second entry.
Then
\[
 \operatorname{rank}_{\mathbb C} B
       \le d_D(E)
       \le\operatorname{rk}\big((D^{(p)}F-FD^{(q)})|_{\ker F}\big).
                                                                        \tag{1}
\]
One can equivalently test the finite arrays with the images of \(D^{(m)}x_j\) modulo the whole solution space, using arbitrary linear functionals on their finite span there.
In particular, for a graph any collection \((0,\zeta_j)\) obtained in this way retains the full dimension of the span of the \(\zeta_j\), even if the graph operator is unbounded.

A scalar linear presentation may use free linear connections over a bounded algebra commuting with \(D\), and individual multiplications \(y=A x\).
It follows that
\[
        d_D(E)\le\sum_{\text{multiplications}}\operatorname{rk}[D,A].
                                                                        \tag{2}
\]
The bound holds for every presentation and for each of any number of observers on the same presentation.
Graphs of sums, products and actual inverses in a finite tracial affiliated ring have such presentations using just the initial letters.
Adjoints need only be included if used.
For a starred alphabet this also covers kernels, images and all matrix relative inverses in the regular closure.
There is no uniform bound required on the norms of the inverses.

For bounded \(T\),
\[
                  d_D(\Gamma_T)=\operatorname{rk}(D^{(b)}T-TD^{(a)}).
                                                                        \tag{3}
\]
There are domain-restricted versions of (1)–(3) for unbounded duals specified in the proof.
They give upper bounds on the actual tested ranges, without inferring graph density of lifts from density of the visible coordinates.

### Tensor powers and the two traces

For \(r\ge1\) use the lift \(K_D(E)^{\otimes r}\).
It has rank \(d_D(E)^r\).
With different choices the ranks multiply, and \(\bigwedge^r K_D(E)\) has rank \(\binom{d_D(E)}r\) for finite \(d_D(E)\).
These are powers of the **off-diagonal map itself**.
Tensoring a finite-rank map with an infinite-dimensional identity would destroy the finiteness needed here.

In the tracial case let \(H=L^2(M,\tau)\) for a finite von Neumann algebra with faithful normal probability trace, \(\Omega=1\) and \(e=P_\Omega\).
Take \(E\in M_m(M)\).
Define
\[
 C=(\mathrm{id}\otimes\tau)E,\quad
 t=(\operatorname{Tr}_m\otimes\tau)E,\qquad
 f=\operatorname{rank}_{\mathbb C}(C-C^2).
\]
Here \(\operatorname{Tr}_m\) and the ordinary operator trace \(\operatorname{Tr}\) are unnormalized.
Then
\[
 \operatorname{Tr}(Ee^{(m)}E)=t,\qquad
   \mathbf1_{t\notin\mathbb Z}\ \le\ f=d_e(E)\le m.                   \tag{4}
\]

**Definition of the two rank tests on tensor powers.**
Adjoin the complementary space before tensoring, put \(E_r=(E\oplus(I-E))^{\otimes r}\), \(e_r=P_{\Omega^{\otimes r}}\), and take the direct sum
\[
 \mathcal T_{r,D}(E)= K_D(E)^{\otimes r}\ \oplus\ K_{e_r}(E_r).
\]
Here \(e_r\) is repeated on the \((2m)^r\) matrix coordinates in the second term.
If \(b\) is any observed lower rank in (1), \(k\) is the cost in (2), and \(\theta=\mathbf1_{t\notin\mathbb Z}\), one obtains
\[
 \begin{split}
 b^r+(m+\theta)^r-(m-\theta)^r
   &\le\operatorname{rk}\mathcal T_{r,D}(E)\\
   &=d_D(E)^r+(m+f)^r-(m-f)^r\\
   &\le k^r+(m+f)^r-(m-f)^r<\infty                                  \tag{5}
 \end{split}
\]
for a finite presentation cost.
The second term measures the ordinary rank associated to the compression, which can grow exponentially also at integer \(t\).
In particular no integrality claim follows just by seeing this growth.

### The boundary inequality for the same graph rank

For any finite list of bounded \(D_s\) and **strictly finite-rank** \(T_s\) on \(H\), write \(F_0=\sum_s[D_s,T_s]\).
Let \(P,Q\) project onto the sums of the ranges of the \(T_s\) and the \(T_s^*\), respectively.
Put
\[
   l=\operatorname{rk}((I-P)\textstyle\sum_s D_s T_s),\qquad
   h=\operatorname{rk}((I-Q)\textstyle\sum_s D_s^*T_s^*).
\]
The direct sum of the maps in (3) admits the boundary as a compression by the diagonal injection and summation, after the graph identifications in the proof.
For every \(r\ge1\),
\[
 (l+h)^r\le\operatorname{rk}(F_0^{\otimes r})
       \le\left(\sum_s d_{D_s}(\Gamma_{T_s})\right)^r
       \le\left(2\sum_s\operatorname{rk}T_s\right)^r .                 \tag{6}
\]
In particular with a single \(D\) such that neither \(D\) nor \(D^*\) has eigenvectors, the following uniform bound holds:
\[
         2^r\le d_D(\Gamma_T)^r
                    =\operatorname{rk}([D,T]^{\otimes r})
                \qquad(0\ne T\text{ of finite rank}).                \tag{7}
\]
No bound on the rank of the input is assumed.
The conclusion is sharp, and false with right side one for a smooth operator belonging to every positive Schatten class.

For the group calibration take a torsion-free discrete group with canonical trace and group-like comultiplication \(\Delta_0(g)=g\otimes g\).
Write \(\rho_g\) for right multiplication by \(g\).
For every \(g\ne e_G\),
\[
  \operatorname{Tr}|[e,\rho_g]|^2=d_{\rho_g}(\Gamma_e)=2,\qquad
             d_{\rho_g}(\Gamma_T)^r\ge2^r
               \quad(0\ne T\text{ of finite rank}).                  \tag{8}
\]
In particular the second test is valid on every nonzero finite-rank test formed from the individual witnesses, not only on a given sum.
The two tests together fail both on the binary lamplighter witness and on the faithful distorted trace below.
The calibration excludes neither general rank-one sums nor fractional nullities.

### Provenance and comparisons

This project deduction uses the [regular elimination in E7](Yin_C_E0007_v1.md#regularity-and-exact-linear-elimination) for the affiliated interface.
The finite-rank fraction criteria of [C131 v4](Yin_C_A0131_v4.md#statement) and [the rational dual calculation](Yin_C_F0107_v1.md#2-a-rational-l2-element-has-a-bounded-finite-rank-core-commutator) concern related maps.
The question here is the amount of rank seen across an entire closed solution with arbitrary hidden dimensions, including when a composition on arbitrary vectors would be undefined.
No converse to a general finite-commutator test is assumed.

## Argument

### Passing to an observation

On \(W=\ker F\) the map \(x\mapsto (I-E)J D^{(q)}x\) vanishes whenever \(F D^{(q)}x=0\).
Its rank is therefore at most the rank of \(F D^{(q)}|_W\), which is the right side of (1).
Since \(J D^{(q)}=D^{(m)}J\), the map is exactly the off-diagonal test on \(JW\).
If this rank is finite the range lies in a fixed finite-dimensional, hence closed, subspace.
Continuity extends the bound to \(\overline{JW}\).
If the upper rank is infinite it gives no restriction.
Compression by the finite arrays gives the lower bound.
The Hilbert quotient by the observed space is represented by \(I-E\).
For a graph its intersection with the vertical subspace is zero, so the map from the vertical subspace to the quotient is injective.
A bounded inverse of this last map is not needed.

For (2), the free rows contribute zero to the commutator in (1).
A multiplication row contributes a range of dimension at most \(\operatorname{rk}[D,A]\), even with repeated or identified input coordinates.
For (3), identify a bounded graph with its input and the quotient by that graph with the output via \((x,y)\mapsto y-Tx\).
On \((x,Tx)\) the induced map is \(D^{(b)}Tx-TD^{(a)}x\).

For a densely defined \(D\) with an invariant linear test space \(\mathcal E\subseteq\operatorname{dom} D\) for the entries of \(F\), use \(W=\ker F\cap\mathcal E^q\).
The same factorization proves (1) on \(JW\), measuring the dimension of \((I-E)D^{(m)}JW\) with \(E\) still the original full solution projection.
The estimate passes to a larger subset of \(EH^m\cap\operatorname{dom}D^{(m)}\) if every vector there is a graph-norm limit of vectors in \(JW\).
For bounded \(T\) use (3) on \(x\in\operatorname{dom}D^{(a)}\) with \(Tx\in\operatorname{dom}D^{(b)}\).
For example on a common invariant polynomial core with \([X_j,D_i]=\delta_{ij}P_\Omega\), a multiplication by \(X_j\) costs at most \(\delta_{ij}\) for observer \(D_i\).
This does not extend an adjoint domain by fiat or append the generators' adjoints.

### Full kernels and rational depth

For a system over \(M\), the projection onto \(\overline{J\ker_H F}\) is the range projection of \(J(I-F^\dagger F)\).
In \(U=L^0(M)\) the image of this same map is exactly its range projection times the affiliated column module, by the polar inverse on its support.
Consequently one may check the eliminated equations algebraically in \(U\).
For \(T\in M_{b,a}(U)\) the affiliated graph has the same projection as the closed Hilbert graph.
Indeed with \(v=(I+T^*T)^{-1/2}\) the column \((v,Tv)^{\mathsf t}\), written in two blocks, is an isometry onto the graph since \(v\) maps onto the domain of \(T\).
In the affiliated ring \(v\) is invertible, giving the whole algebraic graph too.

Thus composition of graphs, addition and swapping coordinates for an invertible matrix use just the indicated graph presentations.
The graph of an inverse requires no extra multiplication, even for an unbounded inverse.
The full kernel of \(T\) uses the output constraint zero.
Its projection is \(I-T^\dagger T\), and more generally \(TP=0,\ I-ZT=P\) for a projection \(P\) force this same space by the two inclusions.
This is why the calculation cannot be applied to an arbitrarily selected part of the kernel.

For a starred alphabet use the [relative inverse equations of E7](Yin_C_E0007_v1.md#regularity-and-exact-linear-elimination).
They realize \(z=T^\dagger y\) by \(z=T^*u,\ T^*(Tz-y)=0\).
For a matrix expression written using sums, products, blocks and relative inverses, push adjoints down to its letters.
If an expression tree has \(N\) charged letter occurrences, each with commutator rank at most \(k_0\) including any adjoints used, and at most \(d\) nested relative inverses, the resulting cost is at most \(3^d k_0 N\).
Indeed an inverse step uses one copy of the input graph and two of its adjoint, and the other operations add the costs of their separate occurrences.
Count applications to distinct columns separately.
Actual inverses can be omitted from this depth count by swapping coordinates.
The projected graph lower bounds in (1) apply even to a more economical presentation after reorganization.

### Ordinary and vacuum ranks

For a finite-rank map the range of its tensor power is the tensor power of its range, and similarly for the exterior power.
This follows by taking preimages of a basis.
The same reasoning on arbitrarily large finite independent sets proves infinite rank for each positive tensor power of an infinite-rank map.
For mixed products a zero factor makes the result zero.

Let \(J_0:\mathbb C^m\to H^m\) insert the vacuum.
Then \(C=J_0^*EJ_0\) is a positive contraction of ordinary trace \(t\), and \(Ee^{(m)}E=(EJ_0)(EJ_0)^*\).
This gives the trace in (4).
The range of \(J_0^*E\) is the support of \(C\).
The kernel of \((I-E)J_0\) is the eigenspace of \(C\) for eigenvalue one.
Factoring \(K_e(E)=(I-E)J_0 J_0^* E\) therefore gives exactly the number \(f\) of eigenvalues strictly between zero and one, with multiplicity.
If \(f=0\) the trace is integral.
For \(E\oplus(I-E)\) the vacuum compression becomes \(C\oplus(I-C)\).
It has \(m+f\) nonzero eigenvalues and \(m-f\) eigenvalues one.
In the tensor power these counts become \((m+f)^r,(m-f)^r\), proving (5).
This is a finite-dimensional rank test even when the visible solution has no bounded inverse on its orthogonal complement.

### Boundary ranks and strict discontinuity

The map \((I-P)F_0\) has rank \(l\) since the terms \(T_sD_s\) have images in \(P\).
The restriction \(F_0|_{Q^\perp H}\) has image in \(P\) of dimension \(h\), by adjointing the restriction, since \(T_s Q^\perp=0\).
These give independent dimensions by projecting onto \(P^\perp H\).
For the opposite inequality, sum the output components in the direct sum of (3) on the same input.
Each commutator has rank at most twice that of its \(T_s\).
Tensor powers give (6).
The middle rank is unchanged by adding any cycle from the kernel of the boundary map.
The outside bounds apply to every representative individually and do not require a parametrization of the cycle space.

For one nonzero \(T\), if \(l=0\) its finite-dimensional range is invariant under \(D\), furnishing an eigenvector.
Similarly \(h=0\) gives an eigenvector of \(D^*\).
This proves (7).
For a rank-one \(T\) the upper bound also gives equality.
More generally \(l\) for a single operator equals \(\dim(V+DV)-\dim V\) with \(V=\operatorname{ran}T\), and \(h\) has the analogous formula for \(T^*\) and \(D^*\).
They require no lower bound on singular values.

For \(G=\mathbb Z\) use the Fourier model \(D=M_z\) on the circle with probability Haar measure.
There are no eigenvectors for either multiplier \(z,\bar z\).
In the [smooth boundary of L168](../ledger/Yin_L_A0168_v1.md) take nonzero smooth functions \(u,w\) supported in disjoint closed subarcs.
The integral operator with kernel
\[
                        K(z,z')=\frac{u(z)\overline{w(z')}}{z-z'}
\]
has smooth extension zero near the diagonal, and \([M_z,T]=|u\rangle\langle w|\).
For every \(N\) truncation to output Fourier modes of size at most \(k\) has Hilbert–Schmidt error \(O_N(k^{-N})\), by differentiating the kernel in the output variable.
The approximants have rank at most \(2k+1\), so the singular values decrease faster than any power.
In particular \(T\) is in all positive Schatten classes, and the rank in (7) is \(1<2^r\) on the commutator side.
It cannot have finite rank.
In fact the truncations converge in trace norm too, since the trace norms of the individual Fourier rows are summable.
Their nonzero commutators satisfy (7) while the limiting commutator violates it.
This is strict discontinuity of the same graph test.

### A fractional projection and a gapless integer kernel

On \(\ell^2(F(a,b))\) take \(D\) to be the projection retaining the identity and the reduced words **not** ending in \(a^{-1}\).
Left multiplication by \(a\) changes that condition only at \(a^{-1}\), by \(a^{-1}\) only at the identity, and by \(b^{\pm1}\) nowhere.
Thus (2) is finite on every finite group-ring presentation and its regular operations.
Take instead \(E\) to be left multiplication by the semicircle indicator in the spectral variable of \(a\).
It has trace \(1/2\).
Compress \([D,E]\) between columns \(\delta_{a^{-j}}\), \(j\ge1\), and rows \(\delta_{a^k}\), \(k\ge0\).
For odd \(j\) and even \(k\) the entries are a common nonzero constant times \(1/(k+j)\) by Fourier integration on \([0,\pi]\).
Every square array on distinct such indices is invertible.
Indeed a dependence gives a rational function with simple poles \(-j\), a numerator of degree at most the array size minus one, and as many distinct zeros \(k\) as there are columns.
It vanishes identically and every residue is zero.
Since \(D,E\) are projections, the two nonzero possible off-diagonal blocks of \([D,E]\) are negatives of adjoints, giving \(d_D(E)=\infty\).

This is a diffuse-factor example of [C1355 (2)](Yin_C_A1355_v1.md#statement).
The free group has infinite nontrivial conjugacy classes, for instance by conjugating a cyclically reduced nonidentity word by arbitrarily high powers of a letter avoiding end cancellations.
An \(L^2\) central coefficient vector is therefore scalar, and this infinite-dimensional finite factor is diffuse.
With one label, C1355 gives distance \(|1/2-n|\) to rank \(n\) projections modulo finite-rank boundaries, \(n=0,1\).
Even with that finite trace distance and a rank-one \(EeE\), the actual first summand of (5) has infinite rank.
It violates finiteness if the presentation requirement is dropped and certifies that no such presentation exists for this \(E\).

For [C2238](Yin_C_A2238_v1.md#statement) take the integral alternating three-by-three pencil on \(\mathbb Z^3\times H\).
Its kernel projection at \(x=(z_i-1)_i\ne0\) is \(xx^*/\|x\|^2\) tensored with the identity.
Thus \(t=1\).
Both this projection and its complement have positive definite vacuum compression.
Indeed no fixed nonzero vector is perpendicular to almost all \(x\) by independence of the three coordinate functions, or parallel to almost all \(x\) since their span is three-dimensional on every conull set.
Hence \(f=3\) and the vacuum contribution is \(6^r\) despite integer nullity.
For any bounded \(D\) with finite commutators on the letters used, the other term is finite by (1).
The compressed derivative cycles of C2238 are finite-rank inputs in (6) even though their actual projected rows admit no bounded-factor finite-rank relator filling.
A cycle has zero boundary, so no contradictory positive lower bound is inferred from its individual components.
Likewise [C1899](Yin_C_A1899_v1.md#statement) permits an infinite-rank least-norm corner lift even for point differences on the indicated integer example.
The argument uses the full kernel of the finite matrix and, when needed, actual finite-rank witnesses.
It does not replace them by that least-norm lift or infer their rank from one diagonal.

### Calibration on groups

In the regular representation, \(\Delta_0\) is trace-preserving and satisfies both Haar identities on the group basis.
For \(g\ne e_G\), the unit vectors \(\Omega,\rho_g\Omega\) are orthogonal, as are \(\Omega,\rho_g^*\Omega\).
Thus the two off-diagonal commutator blocks of \(e\) have rank one and singular value one.
For torsion-free \(G\), \(\rho_g\) and its adjoint have no eigenvectors by the infinite cyclic orbits of every basis vector.
This proves (8).

To test the two assumptions separately, in a faithful nonregular group-algebra trace \(\sigma\), some \(g\ne e_G\) has \(0<|\sigma(g)|<1\).
The strict upper inequality follows by faithfulness on \(g-\sigma(g)\).
The squared Hilbert–Schmidt norm in (8) is now \(2(1-|\sigma(g)|^2)<2\) while the rank is two.
Also product-trace preservation of the algebraic diagonal would give \(\sigma(g)^2=\sigma(g)\).
This is the failure on [C834](Yin_C_A0834_v1.md#statement), even with faithfulness on the algebra.

For [C173](Yin_C_A0173_v1.md#statement) let \(a\) be the positive group-ring scalar and \(p\) its kernel projection outside the division closure of the binary lamplighter.
It belongs to the regular closure by \(p=I-a^\dagger a\).
Here is an explicit passage to strict finite-rank witnesses.
Set \(s=t=(I+(a^\dagger)^2)^{-1/2}\), a bounded affiliated unit commuting with \(a,p\), with \(sa^\dagger\) bounded.
In algebraic tensors of bounded elements write \(x\otimes y\) for \(x e y\).
The defect for the fractions \(p=s^{-1}sp=pt\,t^{-1}\) is
\[
 \begin{split}
  s\otimes pt-sp\otimes t
   &=(s a^\dagger a\otimes pt-s a^\dagger\otimes a pt)\\
   &\quad +(sp a\otimes a^\dagger t-sp\otimes a a^\dagger t).
 \end{split}
\]
Indeed \(ap=pa=0\) and both support products of \(a,a^\dagger\) are \(I-p\).
For a letter \(g\), \(xg\otimes y-x\otimes gy=[\rho_g,x e y]\) by traciality.
Telescope each finite word, using the negative of the relation with \(xg^{-1},g^{-1}y\) for an inverse letter.
This gives a strict finite-rank tuple in the equation of [C131 v4](Yin_C_A0131_v4.md#statement).
Its boundary is nonzero since \(p\) is nonscalar and the two elementary tensors cannot agree.

Now choose a lamp involution \(g\) and a nonzero component \(T_j\) of this tuple.
At least one \(B=(I\pm\rho_g)T_j/2\) is nonzero.
The finite-rank test \(T=BB^*\) commutes with \(\rho_g\), since the range of \(B\) lies in one eigenspace.
Thus the second bound of (8) fails on a test formed from the strict witnesses, with rank zero in place of the lower bound \(2^r\).
This does not challenge (6), and no implication from passing the calibration to complete deletion or integrality is claimed.

## Current assessment

[Selected decision](#decision-reviewed-graph-displacement)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T15:18 |
| status | open |
| reason | The general graph comparison and its strict rank boundaries await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Displacement bounds, tensor and trace ranks, boundary inequality, strict failures and gapless examples. |
| argument | [Argument](#argument) | Projection and domain arguments, two-sided rank tests, simultaneous calibration and countermodels. |
| dependency | [E7](Yin_C_E0007_v1.md#decision-reviewed-support-interval) | Projected solution modules over the affiliated ring and the relative-inverse equations. |
| dependency | [C1355](Yin_C_A1355_v1.md#decision-reviewed-local-correction) | Trace-norm distance in the factor example, with one label. |
| dependency | [C2238](Yin_C_A2238_v1.md#decision-reviewed-skew-thresholds) | Skew kernel and the actual finite-rank cycles without bounded-factor fillings. |
| dependency | [C1899](Yin_C_A1899_v1.md#decision-reviewed-diagonal-lifts) | The separation between diagonal data and least-norm ordinary rank on the integer example. |
| dependency | [C834](Yin_C_A0834_v1.md#decision-reviewed-amalgam-tests) | Faithfulness and nonregularity of the tracial deformation. |
| dependency | [C173](Yin_C_A0173_v1.md#decision-two-run-kernel) | The positive scalar on the binary lamplighter whose kernel projection lies outside the division closure. |

### Decision reviewed-graph-displacement

| Field | Value |
| --- | --- |
| date | 2026-12-29T15:25 |
| status | proved |
| reason | R10 verifies the ordinary-rank and vacuum bounds on full solutions, including the precise domain restrictions, both strict failures and the group tests. No multi-term cancellation exclusion is inferred. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Displacement bounds, tensor and trace ranks, boundary inequality, strict failures and gapless examples. |
| argument | [Argument](#argument) | Projection and domain arguments, two-sided rank tests, simultaneous calibration and countermodels. |
| dependency | [E7](Yin_C_E0007_v1.md#decision-reviewed-support-interval) | Projected solution modules over the affiliated ring and the relative-inverse equations. |
| dependency | [C1355](Yin_C_A1355_v1.md#decision-reviewed-local-correction) | Trace-norm distance in the factor example, with one label. |
| dependency | [C2238](Yin_C_A2238_v1.md#decision-reviewed-skew-thresholds) | Skew kernel and the actual finite-rank cycles without bounded-factor fillings. |
| dependency | [C1899](Yin_C_A1899_v1.md#decision-reviewed-diagonal-lifts) | The separation between diagonal data and least-norm ordinary rank on the integer example. |
| dependency | [C834](Yin_C_A0834_v1.md#decision-reviewed-amalgam-tests) | Faithfulness and nonregularity of the tracial deformation. |
| dependency | [C173](Yin_C_A0173_v1.md#decision-two-run-kernel) | The positive scalar on the binary lamplighter whose kernel projection lies outside the division closure. |
| review | [R10](../audits/reviews/Yin_R_E0010_v1.md#finding) | Independent review of the statement, argument, actual dependencies and scope for the original Task. |

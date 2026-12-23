---
author: Yin
---
# Splitting the observations of one lamp among several finite sets

A single variable can occur in two neighboring groups of equations even when those groups have to be treated separately.
We give a rank formula allowing this overlap.
For one term of width four, failure to recover the rank from the acting group would require short linear dependences in the kernel and again in the adjoint kernel.
In each case at most five lines suffice, drawn from two cosets of one infinite cyclic group.

I developed this argument for Yin on 23 December 2026 UTC for [A0001](../tasks/Yin_T_A0001_v1.md#contract) and [A0004](../tasks/Yin_T_A0004_v2.md#contract) along [S114](../strategies/Yin_S_A0114.md#route).
It uses [the finite images in C1376](Yin_C_A1376_v1.md#finite-dimensional-images-of-the-kernel) and extends [the resampling argument of C1379](Yin_C_A1379_v1.md#the-cost-of-the-remaining-equations).
Resampling the variables of one set now changes the equations of several sets.
We choose a lift on which all the other changed entries vanish.

## Statement

### Overlapping sets

Let \(\Gamma\) be a countable torsion-free discrete group, \(k\ge1\) and
\[
  W=\left(\bigoplus_{g\in\Gamma}\mathbb Z^k\right)\rtimes\Gamma
\]
with left translation on positions.
Use the \(k\) generators \(u_i\) at the identity, left convolution, and ranks given by the group trace of the range projection summed on diagonals.
For matrices over \(\mathcal N(\Gamma)\) take
\[
      T=A+\sum_{i=1}^k B_i(u_i I_{r_i})C_i,\qquad
      A:m\times n,\quad B_i:m\times r_i,\quad C_i:r_i\times n.       \tag{1}
\]
Use the [Fourier coordinates of C1376](Yin_C_A1376_v1.md#fourier-coordinates-and-rank-comparisons).
On \(\ell^2(\Gamma)^n\) put \(K(\omega)=\ker T(\omega)\), with \(u_i\) acting at \(g\) by \(x_{i,g}\), independent Haar variables on the circle.
For \(a=(i,g)\in I=\{1,\ldots,k\}\times\Gamma\) set
\[
   c_a\xi=(C_i\xi)(g),\qquad V_a=c_aK,\qquad
   H_a=\operatorname{ran}(P_K c_a^*)\subset K .
\]
For a finite set \(E\subset I\) use the tuple map \(c_E=(c_a)_{a\in E}\) with codomain \(D_E=\bigoplus_{(i,g)\in E}\mathbb C^{r_i}\).
Write \(Z_E(x_E)\) for multiplication in each summand by its own \(x_a\).
Dimensions of finite observed images and hence of sums of finitely many \(H_a\) are almost surely constant by [C1376 (4)](Yin_C_A1376_v1.md#finite-dimensional-images-of-the-kernel).
All conditions on the random spaces below are almost sure.

Let \(\mathcal E\) be a family of nonempty finite subsets of \(I\) invariant under right translation on positions, with each position in only finitely many members.
For \(E\in\mathcal E\) suppose we have a measurable subspace
\[
                       U_E=U_E(x_E)\subseteq c_E K
\]
of constant dimension \(q_E\), using only the variables of \(E\), with the same rule on translates.
Write \(U_{a,E}\) for its coordinate image at \(a\in E\).
Assume the following conditions.

* For two distinct intersecting members \(E,F\), neither contains the other and the projection of \(U_E\) to each individual coordinate in \(E\) is injective.
* At each \(a\), \(V_a=\bigoplus_{E\ni a} U_{a,E}\) as a direct sum of complex vector spaces.
* For every \(\xi\in K\), taking the \(E\)-component of \(c_a\xi\) at each \(a\in E\) gives a tuple in \(U_E\).

We allow an empty sum for \(V_a=0\).
The projections associated with the direct sum need not be orthogonal or uniformly bounded.
Then there is a finite matrix \(M\) over \(\mathcal N(\Gamma)\) with
\[
             \operatorname{rk}_W T
                =\operatorname{rk}_\Gamma M
                       -\sum_{E\in\mathcal R}q_E,                    \tag{2}
\]
where \(\mathcal R\) is a finite set of representatives of the orbits of \(\mathcal E\).
The entries of \(M\) lie in \(\mathbb C\Gamma\) when the original coefficients do.
In particular integer ranks on \(\Gamma\) imply integer ranks and nullities for these group-ring matrices.

### A criterion using subspaces of the kernel

Here is a sufficient condition for these assumptions with the required dependence on \(x_E\).
Assume no member of \(\mathcal E\) properly contains another.
Put
\[
       L_E=\bigcap_{a\in E}H_a,\qquad
       H_a=\bigoplus_{E\ni a}L_E,                                  \tag{3}
\]
where the second equality is a hypothesis.
Require each \(L_E\) to have constant dimension \(q_E\).
For \(J\subset I\) put \(N(J)=\{F\in\mathcal E:F\cap J\ne\varnothing\}\).
For each \(E\) and \(b\notin E\) assume
\[
 L_E\cap\left(\sum_{F\in N(E),\,F\ne E}L_F+H_b\right)=0.            \tag{4}
\]
Require the same with \(H_b\) omitted, also when \(E=I\).
For \(a\in E,\ F\ne E,\ a\in F\), choose \(c\in F\setminus E\).
Require for this choice and every \(b\notin E\) that
\[
 L_E\cap\left(\sum_{J\ni a,\,J\ne E} L_J+H_c+H_b\right)=0,          \tag{5}
\]
where \(J\) in the sum belongs to \(\mathcal E\).
Then (2) holds.

### One term of width four

Take \(k=1,\ r_1=4\), identifying \(I\) with \(\Gamma\).
Use \(H_g\) as above, and \(H'_g\) from \(T^*\) with observation \((B_1^*\xi)(g)\) on its kernel and conjugated variables.
Suppose the coefficients are in \(\mathbb C\Gamma\) and the rank of \(T\) is **not** of the form
\(\operatorname{rk}_\Gamma M-j\) for any matrix over \(\mathbb C\Gamma\) and any nonnegative integer \(j\).

Then all \(H_g\) and \(H'_g\) are planes.
The following assertions hold for each family separately.

1. Some \(s\ne e\) satisfies \(H_e\cap H_s\ne0\) almost surely.
2. For every such \(s\), the spaces \(L_g=H_g\cap H_{sg}\) are distinct lines.
   All finite lists of distinct lines in one right coset of \(\langle s\rangle\) are independent.
3. For every such \(s\), there are \(v,w\) in different right cosets such that the five lines
   \[
        L_v,\quad L_{sv},\quad L_{s^2v},\quad L_w,\quad L_{sw}       \tag{6}
   \]
   are linearly dependent almost surely.
   A dependence may use fewer than five lines.

Thus in the presence of integer ranks on \(\Gamma\), these tests apply to every nonintegral rank in this class.
The calculation also treats the case of two terms of width three in [C1379 (11)](Yin_C_A1379_v1.md#an-infinite-component-with-two-terms-of-width-three).
Both that example and a width-four example below require infinite parts in the partition test of C1379 in both orientations.

## Argument

### Fixed equations and local graphs

Every member of \(\mathcal E\) is a translate of one of the finite list of members meeting \(\{1,\ldots,k\}\times\{e\}\).
Each has trivial stabilizer since right multiplication by a nonidentity element has only infinite orbits.
Thus each member is uniquely \(Eg\) with \(E\in\mathcal R,\ g\in\Gamma\).
For \(E\in\mathcal R\) take the smallest fixed linear space \(P_E\subseteq D_E\oplus D_E\) containing
\[
       G_E(t)=\{(w,Z_E(t)w):w\in U_E(t)\}                           \tag{7}
\]
for almost every \(t\in\mathbb T^E\).
It is the range of the integral of the orthogonal projections onto these graphs.
In particular the graphs span \(P_E\) after deleting any null set and restricting to where the inclusion holds.
Use orthonormal coordinates on \(P_E\), of dimension \(l_E\), and denote its two coordinate maps by \(W_E,N_E\).

Use unknowns \(\xi\) and \(\eta_E\in\ell^2(\Gamma,P_E)\).
For a translate \(Eg\) use the coordinates
\((w_{Eg},z_{Eg})=(W_E\eta_E(g),N_E\eta_E(g))\), labeled by the translated positions.
Add the contributions at each position to get
\[
      w_a=\sum_{F\ni a}(w_F)_a,\qquad z_a=\sum_{F\ni a}(z_F)_a,\qquad
      z_i=(z_{i,g})_{g\in\Gamma}.
\]
The bounded maps from the auxiliary variables to these sums use finitely many translations and scalar matrices.
In fact the coordinate labeled by \((i,h)\in E\) goes from position \(g\) to \(hg\) by left translation by \(h\).
Let \(M\) be the constant matrix of the equations
\[
      A\xi+\sum_i B_i z_i=0,\qquad C_i\xi=w_i
             \quad (w_i=(w_{i,g})_{g\in\Gamma}).                      \tag{8}
\]
This gives the asserted coefficient control and \(n+\sum_E l_E\) inputs with the sum over \(\mathcal R\).
On these inputs define the further bounded operator
\[
      \Delta_{Eg}=z_{Eg}-Z_{Eg}(x_{Eg})w_{Eg}.                       \tag{9}
\]
Together these rows form a matrix over \(\mathcal N(W)\), since a shifted variable acts on \(g\) by the conjugate of the corresponding lamp by left translation.

### Lifts when the component projections are unbounded

For now restrict each \(\eta_E(g)\) to the graph (7) at the actual variables.
Call the subspace satisfying (8) and these restrictions \(Y\).
Its projection to the \(\xi\)-coordinate lies in \(K\), by summing the graph identities.
The projection is injective there, by uniqueness in the direct sum at each \(a\).
All rows and graph restrictions have kernel projections over the group von Neumann algebra.
Indeed a bounded measurable matrix on a finite set of lamp variables acts diagonally by its translates through the joint spectral calculus of the corresponding shifted lamps.
The projection onto a graph in (7) has this form.

At \(a\) let \(D_a\) be the map sending \(v\in V_a\) to its list of direct sum components, extended by zero on the orthogonal complement.
These are measurable matrices, for instance by taking the relative inverse of the addition map on the orthogonal external sum of the subspaces.
For each integer \(j\ge1\) require additionally of \(\xi\in K\) that
\[
           c_a\xi=0\qquad\text{wherever }\|D_a\|>j.
\]
Write \(K_j\) for the resulting closed subspace.
The additional rows are given by \(C_i\) followed by the diagonal projections onto the indicated events at \(a=(i,g)\).
These too are over \(\mathcal N(W)\), since only finitely many sets contain a position.
Thus
\[
           \dim K-\dim K_j
                   \le\sum_i r_i\,\Pr(\|D_{(i,e)}\|>j)\longrightarrow0
\]
in von Neumann dimension.
Each \(\xi\in K_j\) lifts to \(Y\), since the components of its observations have square sum at most \(j^2\sum_i\|C_i\xi\|^2\) and the graph adds a second copy of this square sum.
The compatibility hypothesis puts each tuple in \(U_E\).
The projections onto the increasing \(K_j\) therefore converge to the kernel projection by faithfulness of the trace.
The same is true on almost every fiber, since the fiberwise increasing limit gives the projection onto the closure of the union.
In particular the \(\xi\)-coordinates from \(Y\) are dense in \(K\) on almost every fiber.
The polar decomposition of coordinate projection on \(Y\) gives \(\dim Y=\dim K\).

Fix a fiber where these facts hold.
Every \(w\in U_F\) is the joint observation \(c_F\xi\) of some \(\xi\in K\).
It can be realized with a lift in \(Y\), since \(c_F\) has finite-dimensional target and the images from the increasing \(K_j\) have dense union in \(c_F K\).
On such a lift, every contribution from another set to any position in \(F\) vanishes by uniqueness of the components.
By injectivity at a shared position, each such other pair vanishes on its entire set.

### Resampling one set

Fix \(F=Eg\).
For almost every original configuration we can replace the variables of \(F\) by almost every \(t\), keeping the preceding conclusions at the new configuration by Fubini.
For any \(w\in U_E(t)\), use the preceding lift with the relabeled observation \(w\).
Equation (8) is unchanged.
Equation (9) tested with the original variables holds away from the single set \(F\), even at every other set meeting \(F\), by the vanishing just proved.
The pair at \(F\) is \((w,Z_E(t)w)\).

Linear combinations realize every pair in \(P_E\) at \(F\) while (8) and all the other equations (9) hold.
The same statements hold simultaneously for all \(F\) by countability.
Consequently the closed image of \(\Delta\) on \(\ker M\) on this fiber is the direct Hilbert sum of the local images of \(P_E\) under \((w,z)\mapsto z-Z_E(x_F)w\).
Indeed the realized outputs include all single-set outputs in those images.


The kernel on \(P_E\) of the local map at \(F\) equals \(G_E(x_F)\).
For the nontrivial inclusion, take a pair with local output zero and choose the linear combination above realizing it.
This solution satisfies (8) and (9) everywhere, so its original input \(\xi\) belongs to \(K\).
Every pair at a distinct set meeting \(F\) is identically zero by construction.
At sets disjoint from \(F\), all the lifted pairs still lie on the original graphs (7), since those graphs depend only on their own variables.
Thus for every \(b\notin F\) the displayed contributions to \(c_b\xi\) are the unique direct sum components for the original variables.
Each other member meeting \(F\) contains such a \(b\), by noncontainment.
Its tuple of true components belongs to the corresponding \(U\) by compatibility and vanishes at \(b\).
It vanishes everywhere by coordinate injectivity.
It follows that the realized \(w\) at \(F\) is exactly the tuple of true components there, so \(w\in U_E(x_F)\).
This proves the inclusion, and the reverse follows from (7).

The simultaneous kernel of (8) and (9) is therefore \(Y\), since every single pair in it must lie in the computed local kernel.
The trace of the closed image projection of \(\Delta P_{\ker M}\) is \(\sum_{E\in\mathcal R}(l_E-q_E)\) by the local image calculation at the identity.
Hence
\[
  n-\operatorname{rk}_W T=\dim Y
        =n+\sum_{E\in\mathcal R}l_E-\operatorname{rk}_\Gamma M
                  -\sum_{E\in\mathcal R}(l_E-q_E),
\]
proving (2).

### Producing the independent components

Assume (3)–(5).
Use inner products linear in the first variable and denote the space of conjugate-linear functionals on a finite-dimensional Hilbert space \(H\) by \(H^\vee\).
Identify \(V_a\) with \(H_a^\vee\) by sending \(c_a\xi\) to \(h\mapsto\langle \xi,h\rangle\) for \(\xi\in K\).
This is well defined and injective by the definition of \(H_a\), and every functional occurs.
For \(a\in E\), a functional on \(L_E\) extends to \(H_a\) by zero on the other summands in (3).
Write \(U_{a,E}\) for its space of possible values in \(V_a\).
Use the **same** functional for all \(a\in E\) to define the tuple space \(U_E\).
These choices are covariant and measurable by finite-dimensional linear algebra on the columns \(P_K c_a^*\), using Gram matrices to compute intersections and solve the finite systems.
For example a kernel of a finite matrix is obtained by the pointwise limit of \((1+jX^*X)^{-1}\), and a basis for a range can be obtained by taking the first independent columns in any fixed order.

The component and compatibility assertions follow from (3) by restricting a functional to each summand.
The individual coordinate maps on \(U_E\) are injective.
Moreover (4) with \(H_b\) omitted allows extension of any functional on \(L_E\) by zero on all the other spaces indexed by \(N(E)\).
The functional on this finite sum is represented by some \(\xi\in K\).
Hence \(U_E\subseteq c_EK\).
With \(H_b\) included we can do this with \(c_b\xi=0\).

It remains to show that \(U_E\) uses only \(x_E\).
Resample \(x_b\) for \(b\notin E\), denoting the new spaces by tildes.
Any \(\xi\in K\) for which \(c_b\xi=0\) remains a solution since the change of (1) at \(b=(i,g)\) is a scalar times \(B_i((c_b\xi)\delta_g)\).
We first prove \(U_{a,E}=\widetilde U_{a,E}\) for \(a\in E\).
If \(a\) lies in no other member, the lift by (4) already gives the inclusion, and the dimensions agree.
Otherwise take a value in \(U_{a,E}\).
For each \(F\ne E\) containing \(a\), use (5) to realize that value by some \(\xi\in K\) with \(c_c\xi=c_b\xi=0\), extending the prescribed functional by zero just as before.
The lift may differ for different \(F\).
After resampling, the value at \(a\) therefore belongs to \(\widetilde V_a\) and its functional vanishes on \(\widetilde L_F\subseteq \widetilde H_c\).
This holds for every such \(F\), proving inclusion in \(\widetilde U_{a,E}\) and equality by dimension.

Now use (4) to lift a whole tuple of \(U_E\) with \(c_b\xi=0\).
After resampling it still lies in the joint observed image, and all its coordinates are in the new \(E\)-summands by the preceding paragraph.
Compatibility places it in \(\widetilde U_E\), giving equality again.
For the entries of the orthogonal projection onto \(U_E\), successive independent replacements show that conditioning on \(x_E\) and any finite list of outside variables agrees with conditioning on \(x_E\) alone.
Density of cylinder functions proves the stated dependence, with the same version on translates by covariance.
This finishes the sufficient criterion.

### The short dependence

Use the single width-four term.
The [orthogonality calculation of C1379](Yin_C_A1379_v1.md#why-two-columns-and-two-rows-suffice) gives \(\dim H_e+\dim H'_e\le4\).
When either dimension is at most one, the [partition into equal lines](Yin_C_A1379_v1.md#grouping-observations-that-cannot-be-varied-separately) or singleton zero spaces already gives a rank of the required form.
If all distinct pairs of planes on one side meet trivially, the singleton partition satisfies C1379 (5) with the same conclusion.
Thus we must have planes on both sides and an intersecting pair on each side.

We give details on which statements of dependence are deterministic.
For a finite set \(J\) the projection onto \(c_JK\) has entries rational in finitely many variables by C1376 (4).
The adjoint of the observation on \(K\) identifies \(c_JK\) linearly with \(\sum_{a\in J}H_a\), carrying the images of the individual coordinate blocks under this projection to \(H_a\).
All dimensions of finite sums and intersections formed from these spaces are therefore almost surely constant, since Gaussian elimination uses only rational operations and tests for vanishing of rational functions.
Any nonzero rational function of finitely many independent phases is nonzero almost surely.
These dimensions are unchanged by simultaneous right translation by covariance.
We may use all the finitely described incidences here at once by countability.

Two distinct \(H_g\) cannot be equal almost surely.
Indeed equality would propagate by right translation along the powers of a nonidentity element, giving infinitely many equal planes.
Their defining columns \(P_K c_g^*\) tend weakly to zero at distinct positions on each fixed fiber, because the columns before projection are translates of fixed square-summable vectors.
In one fixed plane their norms would then tend to zero.
The column matrices have identically distributed positive norms, a contradiction.

Fix an \(s\) as in assertion 1, so that \(L_g=H_g\cap H_{sg}\) are lines.
For any collection of these lines contained in a common finite-dimensional space on a given fiber, the norms of the maps \(c_g|_{L_g}\) tend to zero along distinct indices in the collection.
Indeed \(c_g\) tends to zero on every fixed vector, hence uniformly on the unit ball of a finite-dimensional space.
These norms are positive because \(L_g\subset H_g\) and have identical distributions.
As a result, no fixed infinite set of these lines can almost surely span a finite-dimensional space.
In particular distinct indices give distinct lines by the same translation argument.

Any dependence along the coset \(\langle s\rangle v\) would give a minimal dependent family at indices \(s^j v\) with finitely many integer exponents \(j\).
Translate to get the same dependence pattern with all exponents shifted by any integer.
The line at the largest exponent belongs to the sum of the others, and so does the line at the smallest exponent.
Induction in each direction puts the entire coset in the span of the lines in one finite interval.
This is impossible by the preceding paragraph, proving assertion 2.
Consequently
\[
                        H_g=L_{s^{-1}g}\oplus L_g .                 \tag{10}
\]

Suppose every list (6) on two different cosets is independent.
Use the sets \(E_g=\{g,sg\}\), with lines \(L_g\), in the criterion.
They are distinct and meet only at adjacent positions along each coset.
Equation (10) gives (3).
In (4), the line for \(E_g\) and the two other incident lines form a string of three consecutive positions along the coset.
The extra \(H_b\) adds the two consecutive lines of (10), neither of which has index \(g\) since \(b\notin E_g\).
This gives (4) by independence within one coset or by the assumption on (6).
In (5) the other pair at \(a\) has one endpoint \(c\) outside \(E_g\).
Its line and the two lines of \(H_c\), after removing repetitions, together with \(L_g\) again give three consecutive positions.
As before \(H_b\) adds at most two consecutive lines, neither equal to \(L_g\).
This gives (5), and then (2) contradicts the assumed failure.
This proves assertion 3.
The adjoint has the same rank and its variables have the same joint law after conjugation, proving the statements on both sides.

### Two examples with infinite components

In [C1379 (11)](Yin_C_A1379_v1.md#an-infinite-component-with-two-terms-of-width-three), the kernel is the graph over a free input \(\xi\).
Let \(D_g'\) be the line in the Hilbert kernel representing the functional \(\xi\mapsto \xi(g)\) in this parametrization.
All finite sets of these lines are independent by testing finitely supported inputs.
The computed observations there give
\[
           H_{1,g}=D_g',\qquad H_{2,g}=D_g'\oplus D_{s^{-1}g}'.
\]
Use \(E_g=\{(1,g),(2,g),(2,sg)\}\).
The intersection for \(E_g\) is \(D_g'\), and (3)–(5) follow by independence since \(D_g'\) occurs only at the positions of \(E_g\).
This handles that example despite the failure of every partition into finite parts in both orientations.

For one lamp \(X\) and a nonidentity \(s\in\Gamma\), write \(S=\lambda_s\) and \(Y=SXS^{-1}\).
Use
\[
         T=\begin{pmatrix}X&-I&0\\Y&0&-I\\0&Y&-X\end{pmatrix},
\quad C(\xi,p,q)=(\xi,q,S^{-1}\xi,S^{-1}p),
\quad B(a,b,c,d)=(a,Sc,Sd-b).
\]
This has form (1) with \(r_1=4\).
The kernel has \(p=X\xi,\ q=Y\xi\) with arbitrary \(\xi\), since \(X,Y\) commute.
Thus the rank is two.
The observation at \(g\) is the plane of
\[
               (u,x_{s^{-1}g}u,v,x_{sg}v).
\]
The adjoint kernel has the form \((Y^*d,-X^*d,d)\) and the observation by \(B^*\) at \(g\) is the plane of
\[
               (\overline{x}_{s^{-1}g}u,-u,-\overline{x}_{sg}v,v).
\]
Each recovers both neighboring phases.
Hence in either orientation a part determining its own joint image would have to contain both neighbors of every position it contains, by independence and the absence of atoms.
This forces infinite parts.
On the original side \(H_g=D_g'\oplus D_{sg}'\) with independent lines for the free input just as above.
The pairs \(\{g,sg\}\) again satisfy (3)–(5).

The short dependence test gives a necessary pattern for an obstruction.
It does not show that the pattern itself forces a fractional rank, or that it can occur in an obstructed system.
The general rank transfer for arbitrary repetitions remains open.

## Current assessment

[Selected decision](#decision-reviewed-overlapping-sets)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T09:04 |
| status | open |
| reason | The lift argument with overlapping positions and the short dependence test await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Overlapping sets, a subspace criterion and a necessary dependence on at most five lines for one width-four term. |
| argument | [Argument](#argument) | Fixed graph spans, dense lifts, the local kernel, invariance under replacement, two cosets and two examples. |
| dependency | [C1376](Yin_C_A1376_v1.md#decision-reviewed-regular-lamp-rank) | Fourier coordinates, trace and rational finite images for the kernel and its adjoint. |
| dependency | [C1379](Yin_C_A1379_v1.md#decision-reviewed-lamp-parts) | Orthogonality, partition criterion on either side and the two-term example. |

### Decision reviewed-overlapping-sets

| Field | Value |
| --- | --- |
| date | 2026-12-23T09:09 |
| status | proved |
| reason | A finite trace cutoff gives dense lifts even for unbounded component projections. Injectivity at the shared positions allows resampling, and the two-coset condition controls the required intersections for width four. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Overlapping sets, a subspace criterion and a necessary dependence on at most five lines for one width-four term. |
| argument | [Argument](#argument) | Fixed graph spans, dense lifts, the local kernel, invariance under replacement, two cosets and two examples. |
| dependency | [C1376](Yin_C_A1376_v1.md#decision-reviewed-regular-lamp-rank) | Fourier coordinates, trace and rational finite images for the kernel and its adjoint. |
| dependency | [C1379](Yin_C_A1379_v1.md#decision-reviewed-lamp-parts) | Orthogonality, partition criterion on either side and the two-term example. |
| review | [R1339](../audits/reviews/Yin_R_A1339_v1.md#finding) | Independent review of the complete rank argument, subspace criterion, necessary dependence and examples. |

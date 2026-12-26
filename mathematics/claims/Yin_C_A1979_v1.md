---
author: Yin
---

# Central characters seen on finite subspaces of infinite-dimensional representations

A delegated researcher for Yin found the compression estimate and its consequence for repeated rational kernels on 26 December 2026 UTC for [A0003 v3](../tasks/Yin_T_A0003_v3.md#contract) on [S13](../strategies/Yin_S_A0013.md#next-discriminating-step-and-decision-conditions).
I checked these arguments and added recovery of the translated graph, the obstruction to a central root and an example where these representations distinguish the center although finite-dimensional representations kill it and relative property (T) holds.
The example separates the representation tests.
It gives no failure of deletion.

## Statement

### A compression with the original trace

Let \(H\) be a finitely generated torsion-free group, \(A\le Z(H)\) and \(K=\widehat A\) with Haar probability \(m\).
Use the left regular representation, group trace \(\tau\) summed on matrix diagonals as \(\mathrm t\), von Neumann algebra \(M_H\), and affiliated algebra \(U_H\).
Use the division closure \(D\) and star-regular closure \(R\) of \(\mathbb CH\) in \(U_H\), and the closure \(E\) of \(R\) in rank distance.
For any affiliated matrix \(C\), let \(f_C\in L^\infty(K)\) be the conditional expectation onto \(M_A\) of the range projection, summed on the diagonal.
Use additive notation for characters and \(\theta_\chi u(t)=u(t+\chi)\), writing \(\chi(a)\) multiplicatively for its value on \(a\in A\).

Take a unitary representation \(\sigma\) of \(H\) on a possibly infinite-dimensional Hilbert space with \(\sigma(a)=\chi(a)I\) for \(a\in A\).
For a group-ring matrix \(C\), let \(S\) be a finite set containing the identity and the support of \(C\).
For a nonzero finite-dimensional subspace \(L\) put \(L'=\sum_{g\in S}\sigma(g)L\), \(n=\dim L\), \(n'=\dim L'\).
Replace each label \(g\) of \(C\) by \(g\otimes(\sigma(g)|_{L}:L\to L')\), taking orthonormal bases.
The resulting rectangular group-ring matrix satisfies
\[
             n f_C(t+\chi)\le f_{C_L}(t)\le n'f_C(t+\chi)
                          \quad\text{almost everywhere}.              \tag{1}
\]

Let \(W\le K\) consist of all \(\chi\) for which every finite \(S\) containing the identity and every \(\varepsilon>0\) admit such \(\sigma,L\) with \(n'/n<1+\varepsilon\).
The representation may depend on all these data.
It is a subgroup by using conjugates and tensor products of representations with their subspaces, since the expanded tensor space lies in the product of the expanded spaces.
It contains the central weights of finite-dimensional unitary representations by taking a joint eigenspace, which is invariant since \(A\) is central.

### Consequence for the repeated optimum

Use the Boolean space \(X\) of the central projections of \(R\), measure \(\mu\), ranks \(r_x\), point ideals \(P_x\) and sets \(Y_x\) of [C1974](Yin_C_A1974_v1.md#the-two-formulas) for \(H\).
Assume \(\iota(R)<\infty\), a finite bound on scalar nilpotence indices, and that all central projections of \(R\) lie in \(M_A\).
Suppose \(W\) is dense in \(K\).
For \(\mu\)-almost every \(x\), every probability \(\nu\) on \(X\) satisfying
\[
                \int_X r_y(C)\,d\nu(y)\le r_x(C)
                   \quad(C\text{ any group-ring matrix})              \tag{2}
\]
is \(\delta_x\).
Consequently \(x\in\overline{Y_x}\) almost everywhere and
\[
             \bar\kappa_H(p)=\mathrm t(p)
             \quad(p=\operatorname{lp}(B),\ B\text{ over }D).          \tag{3}
\]
Here \(\operatorname{lp}\) denotes range projection.
Thus the supremum of trace dimensions of kernels of matrices over \(D\) inside \(p^{\oplus k}\), divided by \(k\), tends to the full input value \(\mathrm t(p)\).
At any such \(x\), a strict successor \(P_w\supsetneq P_x\) forces unbounded ratios \(r_w(T)/r_x(T)\) among square matrices \(T\) over \(D\) with \(r_x(T)>0\).
The argument does not prove single-copy attainment.

### Translation of affiliated elements

For this part do not assume any nilpotence bound or density.
If \(u\in R\cap U_A\) and \(\chi\in W\), then for every \(\varepsilon>0\) there is a projection \(e\in R\) with
\[
               f_e\ge1-\varepsilon\quad\text{almost everywhere},
                 \qquad (\theta_\chi u)e\in R .                    \tag{4}
\]
In particular \(\theta_\chi(R\cap U_A)\subseteq E\cap U_A\).
If \(\iota(R)<\infty\) and every central projection of \(R\) belongs to \(M_A\), then
\[
                          \theta_\chi(R\cap U_A)=R\cap U_A.            \tag{5}
\]
This does not assert invariance of \(D\cap U_A\).

In particular, suppose for some \(g\in A\) and integer \(m_0\ge2\) there is a root
\[
                  u\in R\cap U_A,\qquad u^{m_0}=g,\qquad\tau(u)\ne0.
\]
If **any** \(\chi\in W\) is nontrivial on the Fourier support of \(u\), in particular if \(\chi(g)\ne1\), some complex group-ring matrix on \(H\) has nonconstant conditional rank on \(A\).
By [C541](Yin_C_A0541_v1.md#statement) this would disprove universal deletion on a finitely generated torsion-free group.
The root is assumed carried by \(A\), which is stronger than just commuting with \(H\) in [C1956](Yin_C_A1956_v1.md#statement).

### Scope of the characters

If \(H\) has property (T), \(W\) consists just of the finite-dimensional weights.
In contrast, there exists a finitely generated torsion-free \(H\) with
\[
         A=Z(H)=\operatorname{FC}(H)=\langle g\rangle\simeq\mathbb Z
\]
such that the pair \((H,A)\) has relative property (T), all finite-dimensional unitary representations of \(H\) kill \(g\), and \(W\) is exactly the group of all roots of unity on \(g\).
In fact no homomorphism to an amenable group can detect \(g\) in this example.
Thus a dense subgroup as used in (2) can be supplied even in the joint presence of the two obstructions in [C1904](Yin_C_A1904_v1.md#joint-obstruction-and-coverage).

## Argument

### The two projections

The twist \(g\mapsto g\otimes\sigma(g)\) extends normally by conjugation of the amplification with \(\delta_h\otimes v\mapsto\delta_h\otimes\sigma(h)v\).
For the initial or final projection \(P\) of \(C\), compress its twist to any finite-dimensional subspace \(V\) in the second factor.
The trace of this compression on the central cut \(1_E\) for measurable \(E\subset K\) equals
\(\dim V\int_E f_C(t+\chi)\,dm(t)\).
For a label outside \(A\) both functionals vanish by Fourier orthogonality.
For \(a\in A\) the twist multiplies the label by \(\chi(a)\), giving translation, and normality extends the identity.
Initial and final projections have identical central traces by polar decomposition.
On the input \(L\), the kernel of \(C_L\) is contained in the twisted kernel.
Thus the initial projection of \(C_L\) dominates the compression of the twisted initial projection.
Its final projection is dominated by the compression of the twisted final projection to \(L'\), since its range is in the twisted range.
Taking traces on all the cuts proves (1).

### Translations of the comparison

Use a countable dense subgroup of \(W\), keeping the notation \(W\) in this proof of (2) and (3).
For every group-ring matrix \(C\), its center-valued rank equals \(f_C\) by the clopen partitions of [C788](Yin_C_A0788_v1.md#the-points-and-their-ranks) and the assumption on the central projections.
By [C788](Yin_C_A0788_v1.md#countability-and-the-trace), there are countably many clopens.
The finite-valued rational rank functions on \(X\) which are locally constant therefore form a countable family.
Use one group-ring matrix per distinct such rank arising from group-ring matrices.
Agreement on these ranks distinguishes points by [C409 (7)](Yin_C_A0409_v1.md#central-supports-and-dimension-differences), applied to every central projection of \(R\).
For almost every \(t\), evaluation of the Boolean algebra gives \(x_t\) of law \(\mu\) as in [C790 (10)](Yin_C_A0790_v1.md#open-representatives-of-supports).
Every \(y\in X\) has a compatible \(s\in K\), meaning that \(s\) is in the measure support of each central projection taking value one at \(y\).
This follows by compactness as in C790.

For each selected \(C\) and \(\chi\in W\), (1) makes \(f_C(\cdot+\chi)\) a uniform essential limit of \(f_{C_L}/n\).
The corresponding functions \(r_y(C_L)/n\) converge uniformly on \(X\), since a nonempty clopen has positive measure.
Write \(F_\chi\) for their limit, keeping \(C\) implicit.
It is continuous and takes only the finitely many essential values \(c_1<\cdots<c_b\) of \(f_C\), by full support of \(\mu\).
It satisfies (2) in place of \(r(C)\) by passage to the limit.

Put \(Z_j=\operatorname{supp}(1_{\{f_C\le c_j\}}m)\).
These closed sets represent the indicated sublevels modulo null sets.
Indeed \(f_C\) has a lower semicontinuous representative by the polynomial approximation in [C790](Yin_C_A0790_v1.md#open-representatives-of-supports), so each sublevel has a closed representative containing its measure support.
If \(s\) is compatible with \(y\), then
\[
                 F_\chi(y)\le c_j\ \Longrightarrow\ s+\chi\in Z_j,
\]
by the clopen sublevel of \(F_\chi\).
For almost every \(t\), simultaneously for our countably many choices,
\(F_\chi(x_t)\le c_j\) exactly when \(t+\chi\in Z_j\), and \((t+W)\cap Z_j\) is dense in \(Z_j\).
The latter assertion follows by taking a countable open base and translating every positive-measure intersection with \(Z_j\) by \(W\), using ergodicity as in [C790 (11)](Yin_C_A0790_v1.md#almost-every-point-is-maximal).

Fix such a \(t\), \(x=x_t\), and \(\nu\) as in (2).
For every \(y\in\operatorname{supp}\nu\) and every compatible \(s\), we show by ascending induction on \(j\) that translation by \(s-t\) preserves \(Z_j\).
For \(t+\chi\in Z_j\setminus Z_{j-1}\), with \(Z_0=\varnothing\), the previous step gives \(s+\chi\notin Z_{j-1}\) for all these \(y,s\).
Hence \(F_\chi(y)\ge c_j=F_\chi(x)\) throughout the support.
By (2) and continuity equality holds throughout the support, so \(s+\chi\in Z_j\).
The preceding step already handles \(t+\chi\in Z_{j-1}\).
By density the translation sends \(Z_j\) into itself, hence onto itself by Haar invariance and full support of the restricted measure.
This proves the induction.
In particular \(F_0(y)=F_0(x)\) at each such \(y\), for every selected \(C\).
This proves \(\nu=\delta_x\).

### The limit and the strict successors

By [C1974 (1) and (3)](Yin_C_A1974_v1.md#the-two-formulas), the class of probabilities in (2) carried by \(\overline{Y_x}\) is nonempty.
The uniqueness just proved forces \(x\in\overline{Y_x}\), and evaluates the pointwise minimum as the rank at \(x\).
Integration gives (3).
At these \(x\), a strict successor \(P_w\supsetneq P_x\) would force unbounded rank ratios on matrices over \(D\).
Choose \(b\in P_w\setminus P_x\) and replace it by the positive contraction in [C788](Yin_C_A0788_v1.md#the-points-and-their-ranks) with both supports equal to its central support.
Its rank is one at \(x\) and zero at \(w\).
By the pointwise formula of C1974 and its [product construction](Yin_C_A1974_v1.md#proof-of-the-formulas), there are rational \(k\)-square matrices \(T=I_k-bI_k Z\) with \(r_x(T)/k\) arbitrarily small, whereas \(r_w(T)=k\).
Vanishing of \(r_x(T)\) would put all entries in \(P_x\subseteq P_w\), which is impossible.
This rules out a strict successor whenever \(r_w(T)\le C_{x,w}r_x(T)\) for all rational matrices with a finite constant independent of size.
The argument supplies no such constant and cannot replace \(\overline{Y_x}\) by \(Y_x\).
No assertion of single-copy attainment or complete deletion follows.

### Recovering a translate on a large projection

Let \(u\in R\cap U_A\).
By [C158 v2](Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems) there is a group-ring matrix \(T=[B_1,B_2,C]\) with its first two coordinates scalar such that
\[
            B_1 x+B_2 y+C v=0\text{ for some }v
                  \quad\Longleftrightarrow\quad y=u x
\]
on affiliated columns.
Thus \(f_T-f_C=1\), by taking dimensions of the two kernels and of the coordinate image on every measurable central cut.
Write \(u'=\theta_\chi u\), allowing unbounded functions.

Compress \(T\) as in (1), with the same \(L,L'\) also for \(C\).
The image of the new kernel on its first two blocks is contained in the graph of \(u'I_n\).
Indeed the original graph projection is the range projection of the two-coordinate map on the kernel of \(T\), by the affiliated column formula.
Apply the normal twist to these bounded operators, preserving support projections.
The graph projection has entries in \(M_A\) by spectral calculus, so its twist is the graph projection for \(u'\) amplified by the identity.
Every vector of the new Hilbert kernel is in the twisted kernel under the inclusion of the input spaces, and its displayed two coordinates are in the indicated graph.
Passing to the closed coordinate image proves the inclusion, also for the modules on these projections.
No extension of the twisting rule to arbitrary unbounded operators of an infinite amplification is needed.

Let \(P\) be the projection on the first input image and let \(Y\) denote the output map there extended by zero on the complement, so \(Y=u' P\) with entrywise scalar action.
Both \(P,Y\) have entries in \(R\).
Indeed use the kernel projection of \(T_L\), take the relative inverse of its first coordinate block, and compose with its second coordinate block to get \(Y\).
The left support of the first block is \(P\).
Here and below matrix relative inverses are taken in the regular closure as in [C398](Yin_C_A0398_v1.md#factoring-a-matrix-across-a-cut).
Since the input projection is injective on the graph as a coordinate map, (1) now gives
\[
 \begin{split}
            f_P&=2n+f_{C_L}-f_{T_L}\\
                &\ge n-(n'-n)\theta_\chi f_T .
 \end{split}
\]
Choose \(n'/n\) sufficiently close to one to have \(f_P\ge n(1-\varepsilon)\), using the row count of \(T\).
The join \(e\) of the scalar range supports of the entries of \(P\) lies in \(R\).
It is the range support of the row listing those entries.
Since \(P\le e I_n\), we have \(f_e\ge1-\varepsilon\).
Applying the corresponding row of entries of \(Y\) to the relative inverse of that row of \(P\) gives \(u'e\).
This proves (4), hence membership of \(u'\) in \(E\) as \(\varepsilon\) decreases to zero.

Under the additional hypotheses of (5), take \(\varepsilon<1\).
The central support of \(e\) is in \(R\) by [C420 (2)](Yin_C_A0420_v1.md#central-ranks-and-points), hence in \(M_A\).
It must be one by the lower bound on \(f_e\).
By the same formula finitely many group conjugates of \(e\) have join one.
Multiplying each by \(u'\) still gives an element of \(R\) by centrality.
Use the relative inverse of the row of these conjugate projections to recover \(u'\) exactly.
Applying this also to \(-\chi\) gives (5).

For the root assertion \(u\) is a unitary since its modulus in the commutative algebra has \(m_0\)-th power one.
Then \(v=u'u^{-1}\) takes values among the roots of \(w^{m_0}=\chi(g)\).
It cannot be constant, since \(\tau(u')=\tau(u)\ne0\) would make that constant one, whereas a Fourier coefficient changes.
Let \(q\) be one of its spectral projections of trace strictly between zero and one.
With \(e\) from (4) and \(\varepsilon<1\), the element \(v e\) belongs to \(R\).
Polynomial interpolation on the finite values, with constant term acting on \(e\), gives \(q e\in R\).
Its conditional rank is \(q f_e\), nonconstant by the choice of \(q\) and the uniform lower bound.
By C409 (7) and expectation onto \(M_A\), this function is a difference of conditional nullities on group-ring matrices.
One of the matrices has nonconstant conditional rank, hence nonconstant center-valued rank.
If \(\chi(g)\ne1\), fixing every Fourier coefficient of \(u\) would fix \(g\) as well, so the support condition holds.

### Two limitations of finite-dimensional tests

If \(H\) has property (T), use the projection onto \(L\) divided by \(\sqrt n\) as a unit vector for the conjugation representation on Hilbert–Schmidt operators.
Its squared displacement at \(s\in S\) is at most \(2(n'-n)/n\), since \(L\) and \(\sigma(s)L\) intersect in dimension at least \(2n-n'\).
For \(\chi\in W\) a Kazhdan set thus gives a nonzero commuting Hilbert–Schmidt operator in one of these representations.
A positive eigenvalue of its modulus yields an invariant nonzero finite-dimensional subspace with the same central character.
This argument alone cannot use relative property (T) for \(A\), which already acts trivially by conjugation.

Here is an example distinguishing the tests.
Use an additive group
\[
          V=\mathbb Z^2\oplus\mathbb Z^{(\mathbb Z)}
\]
with finitely supported sequences in the second summand.
Let \(V'\) be a second copy, paired with \(V\) by the dot product.
Form the group
\[
 (x,y,c)(x',y',c')=(x+x',y+y',c+c'+x\cdot y')
       \qquad(x,x'\in V,\ y,y'\in V',\ c,c'\in\mathbb Z).
\]
Bilinearity gives associativity, the inverse is \((-x,-y,-c+x\cdot y)\), and \(g=(0,0,1)\) generates the center by nondegeneracy of the pairing.
This group is torsion-free by projection to \(V\oplus V'\).

Let a free group on five generators act.
The first two use the [two shears in C540](Yin_C_A0540_v1.md#an-integral-extension-and-its-finite-central-quotients) on the first \(\mathbb Z^2\) and their inverse transposes on the paired copy.
The other three permute the two sequence bases in the same way.
For this take a coloring of the edges of the integer line in three colors, with neighbors different, containing every finite word without consecutive repetitions along a segment.
To obtain it concatenate a list of the words, separating consecutive blocks by one color different from the two meeting ends, and extend to the left without repetitions.
Each of the three generators interchanges the endpoints of every edge of its own color, fixing the remaining points.
All five actions preserve the pairing, hence give automorphisms fixing \(g\).
Write \(H\) for the semidirect product.

The line action is transitive, so two lamps at zero, generators of both rank-two coordinate groups and the five free letters generate \(H\), since \(g\) occurs as a commutator.
The group is torsion-free by the extension.
No element with nonidentity free image has finite conjugacy class, since powers of a free generator not commuting with a given nonidentity reduced word give infinitely many conjugates.
One may choose a letter avoiding the first and last letters in either sign.
In the kernel, a nonzero \(x\) or \(y\) gives infinitely many conjugates by taking powers of a paired element with nonzero pairing.
Thus the finite conjugacy subgroup is exactly the indicated center.

If \(g\) had nontrivial image in an amenable quotient, the images of the \(V\) basis vectors on the line would all be distinct, by commuting with the corresponding \(V'\) basis vectors.
The subgroup generated by the last three free letters in this quotient would still act on the distinct images and would map onto the permutation group just constructed.
That group is the free product of three groups of order two, since each nonempty reduced word moves a point along its segment in the coloring, reading in the order of application.
It is nonamenable.
Indeed partition its nonidentity reduced words according to their first letter, with parts \(E_i\).
A left translation by the \(i\)-th involution maps the complement of \(E_i\) onto \(E_i\), forcing three disjoint sets of invariant mean \(1/2\).
A mean passes to quotients by pullback of functions and to subgroups by repeating a function on right cosets by left subgroup coordinates.
This proves the assertion about amenable quotients.

On any finite-dimensional unitary central weight space with \(\chi(g)\ne1\), the images of the infinitely many \(V\) basis vectors are linearly independent matrices.
Indeed conjugation by the paired \(V'\) element fixes all the others and multiplies that one by \(\chi(g)^{-1}\).
Applying this difference in a finite relation proves independence, which is impossible.

### Relative property and the possible weights

Denote by \(X,Y\) the abelian subgroups on the two paired finite-rank coordinate groups in \(V,V'\).
For the first two free generators together with \(X\) we use the shear estimate in C540.
It says that unit vectors almost invariant under these generators and the two basis elements of \(X\) approach the \(X\)-fixed space.
In detail, if their distances were bounded below, project off that invariant space and normalize.
The spectral measures of the two commuting unitaries would concentrate near the identity in the two-torus without any atom there.
As in C540 their projective directions would then give in the limit a probability on the real projective line invariant under the two inverse transpose shears with off-diagonal entries of absolute value three.
Each forces support at its own fixed line by translation on the complement, and the lines differ.
This proof needs only the indicated conjugations and therefore applies to the free acting group, and also to \(Y\) with the two roles interchanged.
An approximating sequence thus has displacement uniformly small on \(X\) and on \(Y\), by approximation by the corresponding fixed vectors.
Every \(g^n\) is a commutator of an element of \(X\) and one of \(Y\).
Its displacement is uniformly small as well, by telescoping the four factors.
A sufficiently invariant unit vector therefore has a nonzero \(A\)-fixed component, for instance by taking the vector of least norm in the closed convex hull of its \(A\)-orbit.
This proves relative property (T) for the pair.

Apply the same two estimates to the Hilbert–Schmidt unit vectors for any \(\chi\in W\) with tolerances tending to zero.
In these conjugation representations \(X,Y\) commute with each other, since their commutators act by scalars in the original representation.
The two fixed-space projections therefore commute, and the vectors approach their intersection by the triangle inequality.
A nonzero Hilbert–Schmidt operator in that intersection gives a finite-dimensional nonzero space invariant under both \(X,Y\), by the modulus argument above.
Taking determinants of a commutator equal to \(g\) on this space proves that \(\chi(g)\) is a root of unity.

### Obtaining all the roots of unity

Let \(\omega=\chi(g)\) have order \(d\).
Use the Hilbert space with orthonormal basis indexed by
\[
             (r,z)\in (\mathbb Z/d)^2\times(\mathbb Z/d)^{(\mathbb Z)} .
\]
An \(x\) acts by addition of its reduction, a \(y\) acts on the basis by the phase \(\omega^{-(r,z)\cdot y}\), and \(g\) acts by \(\omega\).
Then \(X_x Y_y=\omega^{x\cdot y}Y_y X_x\) for these two actions.
Represent \((x,y,c)\) by \(\omega^c Y_y X_x\), which gives the displayed group law.
The five letters act by the indicated changes of the basis index, using the transformation on \(V\), so conjugation implements both actions on \(V,V'\).

It suffices to find nonempty finite sets of indices whose union of translates by a prescribed finite set of group elements has cardinality at most \(1+\varepsilon\) times their own.
Their coordinate spans then give the required dimension estimate since all actions are monomial.
Use the entire first factor.
On the sequence coordinates let \(e\) be the unit mass at zero in \(\ell^2(\mathbb Z/d)\), and let \(u\) be the unit constant function.
For an integer \(N\ge1\) set
\[
 t_i=(1-|i|/N)_+,\qquad
           \xi_i=\frac{(1-t_i)e+t_i u}{\|(1-t_i)e+t_i u\|}.
\]
All denominators are at least \(1/\sqrt2\), so adjacent vectors have distance at most \(4/N\).
The product \(\xi(z)=\prod_i\xi_i(z_i)\) is a finitely supported nonnegative unit vector on the sequence indices.
Translation at site zero fixes it since \(\xi_0=u\).
For each of the three line permutations the inner product with the translated product is the product of the site inner products.
Only \(O(N)\) factors differ from one, each by \(O(N^{-2})\).
Thus the norm distances tend to zero.
Use the constant unit vector on the first factor and ignore phases for this calculation, which concerns the permutations alone.
Telescoping gives the same conclusion for each fixed word in the generators, uniformly on any prescribed finite list.

The squared functions are finitely supported probabilities almost invariant in the sum of absolute differences, by Cauchy–Schwarz.
Integrate the sizes of their superlevel sets and the sizes of the symmetric differences with translates over the level.
The first integral is one and each of the latter tends to zero.
Some nonempty level set has the sum of the indicated differences at most \(\varepsilon\) times its size, proving the desired union bound.
This finishes the example.

The construction uses a free quotient with a two-step nilpotent kernel.
In particular it separates the representation hypotheses without claiming a previously undecided instance of deletion.
Indeed both the kernel and the free quotient are locally indicable, which here follows for the kernel by its projection onto the abelian coordinates and for free groups by the action of each subgroup freely on the Cayley tree.
Indeed in its quotient graph a spanning tree gives a free basis of the fundamental group by the edges outside that tree, and lifting paths identifies this group with the subgroup.
Every nontrivial finitely generated subgroup of the extension therefore maps onto the integers by using its image if nontrivial and otherwise using the kernel.
The [locally indicable case of C513](Yin_C_A0513_v1.md#statement) therefore already gives a division ring on this example.

## Current assessment

[Selected decision](#decision-reviewed-central-weights)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-26T17:02 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite restrictions of twists, dominated probabilities, repeated kernels and strict successors, recovery of central translates, root obstruction and the example separating the character tests. |
| argument | [Argument](#argument) | Conditional rank bounds, translations and compatible points, graph compression, shear rigidity, amenable and finite quotients, and finite sets of sequence indices. |
| dependency | [C1974](Yin_C_A1974_v1.md#decision-reviewed-repeated-kernels) | Probability and product formulas for the repeated kernel optimum and existence of a minimizing measure. |
| dependency | [C788](Yin_C_A0788_v1.md#decision-reviewed-maximal-ideals) | Point spaces, central ranks, countability, ideals and positive elements with prescribed central support. |
| dependency | [C409](Yin_C_A0409_v1.md#decision-reviewed-nilpotence-index) | Central projection dimensions as differences of group-ring kernel dimensions. |
| dependency | [C790](Yin_C_A0790_v1.md#decision-reviewed-detection) | Typical evaluations and their law, compatible points, semicontinuous representatives and orbit density on the closed sublevels. |
| dependency | [C158 v2](Yin_C_A0158_v2.md#decision-reviewed-exact-subgroup-supports) | Finite graph systems for entries of the regular closure. |
| dependency | [C398](Yin_C_A0398_v1.md#decision-reviewed-graph-localization) | Affiliated matrix images and relative inversion in the regular closure. |
| dependency | [C420](Yin_C_A0420_v1.md#decision-reviewed-central-rank-tests) | Central support as a finite join of conjugates under the nilpotence bound. |
| dependency | [C541](Yin_C_A0541_v1.md#decision-reviewed-central-descent) | Implication of a nonconstant central rank for the universal deletion problem. |
| dependency | [C540](Yin_C_A0540_v1.md#decision-reviewed-kernel-characters) | The spectral argument for relative property (T) for the two shears, with both coordinate groups checked here. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Division for the locally indicable class, only to locate the example among known cases. |
| support | [C1956](Yin_C_A1956_v1.md#statement) | Comparison with the wider assumption on the support of a central root. |
| support | [C1904](Yin_C_A1904_v1.md#joint-obstruction-and-coverage) | Comparison with joint restrictions from relative property (T) and finite-dimensional representations. |

### Decision reviewed-central-weights

| Field | Value |
| --- | --- |
| date | 2026-12-26T17:17 |
| status | proved |
| reason | I accept the proof for the regular trace and the stated hypotheses on the center in each assertion.
The root in the obstruction must belong to the affiliated algebra of the central subgroup.
The example distinguishes the character tests and has no failure of deletion. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite restrictions of twists, dominated probabilities, repeated kernels and strict successors, recovery of central translates, root obstruction and the example separating the character tests. |
| argument | [Argument](#argument) | Conditional rank bounds, translations and compatible points, graph compression, shear rigidity, amenable and finite quotients, and finite sets of sequence indices. |
| dependency | [C1974](Yin_C_A1974_v1.md#decision-reviewed-repeated-kernels) | Probability and product formulas for the repeated kernel optimum and existence of a minimizing measure. |
| dependency | [C788](Yin_C_A0788_v1.md#decision-reviewed-maximal-ideals) | Point spaces, central ranks, countability, ideals and positive elements with prescribed central support. |
| dependency | [C409](Yin_C_A0409_v1.md#decision-reviewed-nilpotence-index) | Central projection dimensions as differences of group-ring kernel dimensions. |
| dependency | [C790](Yin_C_A0790_v1.md#decision-reviewed-detection) | Typical evaluations and their law, compatible points, semicontinuous representatives and orbit density on the closed sublevels. |
| dependency | [C158 v2](Yin_C_A0158_v2.md#decision-reviewed-exact-subgroup-supports) | Finite graph systems for entries of the regular closure. |
| dependency | [C398](Yin_C_A0398_v1.md#decision-reviewed-graph-localization) | Affiliated matrix images and relative inversion in the regular closure. |
| dependency | [C420](Yin_C_A0420_v1.md#decision-reviewed-central-rank-tests) | Central support as a finite join of conjugates under the nilpotence bound. |
| dependency | [C541](Yin_C_A0541_v1.md#decision-reviewed-central-descent) | Implication of a nonconstant central rank for the universal deletion problem. |
| dependency | [C540](Yin_C_A0540_v1.md#decision-reviewed-kernel-characters) | The spectral argument for relative property (T) for the two shears, with both coordinate groups checked here. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Division for the locally indicable class, only to locate the example among known cases. |
| support | [C1956](Yin_C_A1956_v1.md#statement) | Comparison with the wider assumption on the support of a central root. |
| support | [C1904](Yin_C_A1904_v1.md#joint-obstruction-and-coverage) | Comparison with joint restrictions from relative property (T) and finite-dimensional representations. |
| review | [R1946](../audits/reviews/Yin_R_A1946_v1.md#finding) | Independent review of both compressions, the simultaneous measure comparison, graph recovery, the conditional obstruction, the character tests and the example, with all selected inputs. |

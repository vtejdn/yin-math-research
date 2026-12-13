---
author: Yin
---

# Filtrations for amenable actions and graphs in the quotient

## Statement

### Ranks, subgroups and quotient classes

For a discrete group \(J\) write \(M_J=\mathcal N(J)\), \(U_J=L^0(M_J)\), and let \(D_J,R_J\) be the division closure and the \(*\)-regular closure of \(\mathbb CJ\) in \(U_J\).
Use the group trace and its **unnormalized** matrix extensions, the additive nullity group \(\Lambda(J)\) and its denominator \(d(J)\) as in [C399 v4](Yin_C_A0399_v4.md#rings-rank-groups-and-filtrations).
Thus \(d(J)<\infty\) means \(\Lambda(J)=d(J)^{-1}\mathbb Z\).
For \(K\le J\) with \(d(J)<\infty\), **agreement** means that for every finite matrix projection \(p\) over \(M_K\) the maximizing projections for
\[
           \operatorname{tr}(W\wedge p)-t\operatorname{tr}W,
                        \qquad 0<t<1,                             \tag{1}
\]
over \(R_K\) and over \(R_J\) coincide off a finite set of parameters depending on \(p\).
Here \(W\) has the size of \(p\), and the meet projects onto the intersection.
The generic maximizers exist and are unique.
We also use the assertion
\[
    s(\mathbb E_K(p))\text{ is over }R_K
      \qquad\text{for every finite matrix projection }p
                                        \text{ over }R_J.          \tag{2}
\]
Here \(\mathbb E_K\) is the subgroup expectation and \(s\) is support.
Agreement implies (2).
Assertion (2) makes sense without either denominator being finite.

Call an action on a nonempty set \(X\) amenable if for each finite \(S\) in the group and each \(\varepsilon>0\) some finite nonempty \(F\subset X\) satisfies
\[
                    \sum_{s\in S}|sF\triangle F|<\varepsilon |F|.
\]
For a graph of groups use the [connected graph convention with injective edge maps](Yin_C_A0398_v1.md#coefficients-and-edge-supports).
There are no countability, finiteness of graph or local finiteness requirements.

Define two increasing hierarchies up to isomorphism.
Start \(\mathcal A\) with the trivial group, and \(\mathcal A^+\) with all locally indicable groups, including the trivial group.
At a successor stage in either hierarchy include the following.

* Take a group acting amenably on a set with all point stabilizers in the preceding stage.
* Take the fundamental group of a graph of groups with all vertex groups in the preceding stage.
* Take an extension with both normal subgroup and quotient in the preceding stage.

Use unions at nonzero limit stages and write \(\mathcal A,\mathcal A^+\) for the respective unions over the ordinals.
The trivial action on a singleton gives monotonicity.
These classes include all amenable groups and are closed under subgroups and directed unions.
In particular \(\mathcal A^+\) includes both quotient classes of [C399 v3](Yin_C_A0399_v3.md#two-classes-of-quotients).

### Conclusions

1. **Amenable actions.**
   Let \(G\) act amenably on \(X\), with point stabilizers \(G_x\), and let \(H\le G\).
   Suppose \(d(G)<\infty\).
   Then
   \[
    \left(\text{agreement for } H\cap G_x\le G_x\text{ for every }x\right)
                    \ \Longrightarrow\ \text{agreement for }H\le G. \tag{3}
   \]
   Also, \(D_{G_x}=R_{G_x}\) for all \(x\) implies \(D_G=R_G\).
   These two implications have separate hypotheses.
   For a transitive action on \(G/K\), (3) uses all conjugates of \(K\).
   For the implication concerning division closures, the single equality for \(K\) suffices in this case.

2. **Relative agreement.**
   Let \(N\lhd G,\ Q=G/N,\ H\le G\) and \(B=H\cap N\).
   Assume either
   \[
    \begin{aligned}
           &d(G)<\infty,\quad Q\in\mathcal A,\qquad\text{or}\\
           &G\text{ torsion-free},\quad d(G)=1,\quad Q\in\mathcal A^+.
    \end{aligned}
   \]
   Then
   \[
           \text{agreement for }H\le G
               \quad\Longleftrightarrow\quad
           \text{agreement for } B\le N.                           \tag{4}
   \]
   In both cases \(D_N=R_N\) implies \(D_G=R_G\).
   Whenever agreement holds, so do (2) and
   \[
          R_G\cap U_H=R_H,\qquad
          R_G\otimes_{R_H}U_H\longrightarrow U_G
                            \text{ is injective by multiplication}.  \tag{5}
   \]
   In particular all subgroup inclusions into a member of \(\mathcal A\) of finite denominator have agreement, and its two closures coincide.
   If also torsion-free, its regular closure is a single matrix ring of size \(d(G)\) over a division ring.

3. **Graphs and the three questions.**
   For a graph with vertex groups \(A_v\in\mathcal A\) each of finite denominator, the fundamental group \(\Gamma\) satisfies
   \[
         \Lambda(\Gamma)=\sum_v\Lambda(A_v),\qquad D_\Gamma=R_\Gamma.
                                                                        \tag{6}
   \]
   In particular \(d(\Gamma)=\operatorname{lcm}_v d(A_v)\), possibly infinite.
   Vertices may also be torsion-free members of \(\mathcal A^+\) with denominator one.
   There is no condition on the incidences beyond injectivity.
   All the graph conclusions of [C399 v4, part 1](Yin_C_A0399_v4.md#the-two-operations) hold.
   In particular this gives the unrestricted criterion of [A0003](../tasks/Yin_T_A0003_v3.md#contract) when \(\Gamma\) is finitely generated and torsion-free, including for amenable vertices of finite denominator.

   Start another class \(\mathcal P\) with **all** torsion-free amenable groups and all locally indicable groups.
   Close it under graphs of groups, directed unions, and extensions with kernel in this class and quotient in \(\mathcal Q^+\) of [C399 v3](Yin_C_A0399_v3.md#two-classes-of-quotients).
   The latter quotient class starts from locally indicable and torsion-free elementary amenable groups and uses graphs, directed unions and extensions.
   Equivalently, for \(\mathcal P\) use the same ordinal convention, requiring preceding stages for the vertices, the subgroups in the union, or the kernel, respectively.
   Every \(G\in\mathcal P\) is torsion-free and satisfies
   \[
      d(G)=1\quad\Longleftrightarrow\quad \mathbb CG\text{ is a domain}
          \quad\Longleftrightarrow\quad
          \mathbb CJ\text{ is a domain for every amenable }J\le G.  \tag{7}
   \]
   Thus [A0001](../tasks/Yin_T_A0001_v1.md#contract) and [A0002](../tasks/Yin_T_A0002_v1.md#contract) are equivalent on each such group.
   A failure there would give a failure of both on an amenable subgroup of the same group.
   Formula (7) includes graphs of arbitrary torsion-free amenable groups with **no** denominator assumption.

We do not prove the domain assertion for arbitrary torsion-free amenable groups, or deduce a finite denominator in (3) or (4) from the respective hypotheses on the smaller groups.

## Argument

### Finite windows in an amenable action

We use [preservation of affiliated operations under subgroup inclusion](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients).
We first prove a support implication with weaker assumptions on the ranks.
Suppose \(W\) acts amenably on \(X\), let \(L\le W\) with \(d(L)<\infty\), and assume (2) for
\[
                       L\cap W_x\ \le W_x\quad(x\in X).
\]
Then (2) holds for \(L\le W\), even without a denominator bound for \(W\).

Take a finite matrix \(A\) over \(\mathbb CW\) with \(n\) inputs and kernel projection \(p\).
The exact solutions supported on finitely many left cosets of some \(W_x\), allowing all \(x\), span \(\ker A\) after closure.
Here is the [coset estimate of C145](Yin_C_A0145_v1.md#restrictions-of-a-group-ring-kernel-to-an-edge), with [the rank bound of C134](Yin_C_A0134_v1.md#finite-coset-matrices).
Choose a finite \(S\) containing \(1\) and all supports.
The Følner set can be chosen in one orbit by taking a component with at most the initial ratio.
On that orbit \(W/K,\ K=W_x\), restrict the inputs to \(F\) and the outputs to \(SF\), writing the resulting rectangular matrix as \(A_F\) over \(\mathbb CK\) with coset coordinates.
A term \(s\) from \(c\) to \(sc\) has coefficient \(g_{sc}^{-1}s g_c\) for the chosen representatives \(g_c\).
The closed global span of all the indicated solutions is invariant under right translations since right translation only conjugates the stabilizer and changes the finite list of cosets.
Write \(p_0\le p\) for its projection.
Then
\[
       n|F|-|SF|\operatorname{rk}_W(A)
           \le \dim_K\ker A_F\le |F|\operatorname{tr}(p_0).         \tag{8}
\]
Indeed the range projection of \(A_F\) is dominated by the compression of the global range projection to \(SF\), and its kernel projection on \(F\) by the compression of \(p_0\).
These inequalities follow by compression of the respective global inclusions of the supported spaces.
Each compressed diagonal block has the trace of the original projection summed over its matrix coordinates, by right translation of the trace vector.
Thus (8) holds and the Følner bound gives \(p=p_0\) by faithfulness.
All estimates use finite traces on finite coset lists, without a separability hypothesis.

For any such finite window let \(B=L\cap K\) and take \(g_c\in L\) for cosets meeting \(L\).
The kernel projection \(Q\) of \(A_F\) has entries in \(R_K\).
Select the input coordinates on cosets meeting \(L\), by a matrix \(J\).
The closure of their image on \(\ker A_F\) has projection \(q=\operatorname{lp}(JQ)\) over \(R_K\).
Next restrict each selected \(K\)-coordinate to \(B\).
The closure of this coordinate image has projection \(s(\mathbb E_B(q))\), since for extension by zero \(I\) its defining operator \(I^*q\) has product with its adjoint \(I^*q I=\mathbb E_B(q)\).
Empty selections contribute zero.
The resulting projection \(q'\) lies over \(R_B\) by hypothesis.

The closed right \(L\)-span after transporting these coordinates to \(L\) is the closed range of the matrix
\[
                      V_{ia}=\sum_c g_c q'_{(i,c),a}                 \tag{9}
\]
over \(R_L\), where \(c\) runs through the selected cosets.
Indeed restriction to \(L\) in \(g_c K\) is precisely restriction to \(g_c B\).
Right \(B\)-translates of the column vectors \(q'\delta_1\) span its image after closure, and (9) then uses all right \(L\)-translates as in [lifting kernel columns](Yin_C_A0134_v1.md#lifting-kernel-columns).
Thus the projection onto each such span is over \(R_L\).
Their join is \(s(\mathbb E_L(p))\) by the density just proved and the same compression formula, since the total image closure is right \(L\)-invariant.
Finite joins are over \(R_L\) and strict increases cost at least \(1/d(L)\) in trace by [C399 v4, (8)](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures).
The join is therefore a finite join.

For a general matrix projection over \(R_W\) take the coordinate image of a group-ring kernel given by that same formula.
The closure of the Hilbert space image has the prescribed projection, by taking the left support of the coordinate operator composed with the kernel projection.
Coordinate selection commutes with restriction to \(L\).
Thus the new support is the left support of the selected rows of the recovered support, still over \(R_L\).
This proves the support implication.

For the division-closure assertion of part 1 apply the same density in \(W=G\) directly, with \(d(G)<\infty\) and \(R_{G_x}=D_{G_x}\).
Take the entire window projection \(Q\), with no restriction, and lift its columns as in (9) to \(G\).
These are bounded columns over \(D_G\) in the kernel of \(A\).
Their range supports are over \(R_G\), and by the finite join argument a finite list \(Y\) has \(\operatorname{lp}(Y)=p\).
Then \(A^*A+YY^*\) is an affiliated unit, giving
\[
                   p=YY^*(A^*A+YY^*)^{-1}\quad\text{over }D_G .
\]
Inversion of a positive definite affiliated unit over \(D_G\) uses scalar diagonal pivots and Schur complements as in [C132](Yin_C_A0132_v1.md#argument).
This proves \(D_G=R_G\) by [the group-ring kernel criterion](Yin_C_A0132_v1.md#consequences-for-the-unrestricted-equation).
For clarity, every \(x\in D_G\) is \(A_0-B_0 Q_0^{-1}C_0\) with a group-ring border and a square affiliated unit \(Q_0\).
The bordered group-ring kernel projects to \(\ker x\) and the auxiliary input is uniquely determined.
If \(P\) is its projection and \(J\) selects the original input, then \(Y=JP\) has left support \(\pi_{\ker x}\) by this affiliated image identity.
The same positive inverse formula with \(x^*x\) in place of \(A^*A\) puts \(\pi_{\ker x}\) in \(D_G\), hence so is the relative inverse of \(x\).
These are finite operations for all cardinalities.

### An amalgam of copies

Fix now \(d(G)<\infty\) and \(H\le G\).
Let \(\Omega=*_{H,\,j\ge1}G_j\) be the amalgam of countably many copies and \(f:\Omega\to G\) the fold.
The graph can be taken to be a ray with vertices the copies, all edges the common \(H\), and the underlying graph itself as spanning tree.
Call its Bass–Serre tree \(Y\).
We use [the tree action and stabilizer conventions of C399 v3](Yin_C_A0399_v3.md#classes-and-tree-actions), including the graph presentation of any action on a tree without inversions.
We need the following implication from [the permutation argument](Yin_C_A0399_v4.md#the-iteration).
\[
      d(\Omega)<\infty,\qquad R_\Omega\cap U_H=R_H
                \quad\Longrightarrow\quad\text{agreement for }H\le G .
                                                                    \tag{10}
\]
Indeed for an input over \(M_H\) the generic optimizer over \(R_\Omega\) is fixed by all finite permutations of the copies.
Every element outside \(H\) has infinite orbit by moving the finite list of copies in its reduced word to disjoint lists.
The bounded entries of the optimizer have square-summable Fourier coefficients and therefore lie in \(M_H\).
The intersection places them in \(R_H\), and maximization over \(R_G\) is intermediate.

For the action of part 1 use \(X\) as an \(\Omega\)-set via \(f\).
For a point \(x\) let \(V=f^{-1}(G_x)\).
Consider the action of \(V\) on \(Y\).
An edge represented by \(uH\) with endpoint \(uG_j\), \(u\in\Omega\), has incidence
\[
             V\cap uHu^{-1}\ \le\ V\cap uG_j u^{-1}.
\]
Conjugating back by \(u\) and identifying the copy with \(G\) gives
\[
               H\cap G_y\le G_y,\qquad y=f(u)^{-1}x .
\]
This covers both endpoints and all incidences.
By hypothesis they have agreement and the vertex denominators divide \(d(G)\).
By [the graph theorem, C399 v4, part 1](Yin_C_A0399_v4.md#the-two-operations) we have \(d(V)\mid d(G)\), and (2) for \(H\cap V\le V\) by choosing \(u=1\).
The support implication just proved applies to the amenable action of \(\Omega\) with \(L=H\).
Here \(d(H)\mid d(G)\) and the stabilizers are the \(V\)'s.
We obtain (2) for \(H\le\Omega\).

Use [C398, parts 1–3](Yin_C_A0398_v1.md#conclusions) on the original ray with its actual vertex and edge regular closures.
Its evaluated regular closure is \(R_\Omega\), since the group ring is contained in the graph image and that image lies in \(R_\Omega\).
Condition (H) there is exactly the support assertion just obtained.
The surjections in (4) there imply that all matrix projection traces over \(R_\Omega\) are in \(\Lambda(G)\).
Indeed dimension of projectives over the affiliated ring is additive, and the vertex projective dimensions lie in this group by representing the modules by projections and using C399 v4, (8).
Thus \(d(\Omega)=d(G)\) by subgroup inclusion.
For \(z\in R_\Omega\cap U_H\), its graph projection is over \(R_\Omega\) and \(M_H\), so (2) places it over \(R_H\).
Its first column has entries \(a=(1+z^*z)^{-1}\) and \(za\), recovering \(z\) in \(R_H\).
This gives (10) and proves (3).

### Passage through the quotient hierarchy

Both hierarchies are subgroup closed at each stage.
For actions on sets restrict the action, which preserves the Følner condition and intersects each stabilizer with the subgroup.
For graphs restrict the action on the Bass–Serre tree and use the graph presentation with these smaller stabilizers.
For extensions intersect with the kernel and take the image in the quotient.
The initial stages are subgroup closed.
A directed union of groups at bounded stages acts on the disjoint union of its left coset spaces by those subgroups.
Each finite subset of the union fixes some point there, and the stabilizers are conjugates of the chosen subgroups.
This proves closure under directed unions by taking a common ordinal bound.
An amenable group acts amenably on itself by left translation.
Thus both classes contain all amenable groups.
In particular \(\mathcal A^+\) contains the classes stated, using also the description by finite and abelian groups in [C399 v3](Yin_C_A0399_v3.md#two-classes-of-quotients).

We prove the right-to-left implication of (4) by induction on the quotient in the two hierarchies in parallel.
The ambient rank and torsion assumptions in each case pass to subgroups.
For the trivial quotient the implication is immediate.
For a locally indicable initial quotient in \(\mathcal A^+\), [C399 v3, conclusion 2](Yin_C_A0399_v3.md#conclusions) applies since \(G\) is torsion-free with denominator one.
All its subgroup division rings are the regular closures by the [division criterion](../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface).
In this second hierarchy \(D_G=R_G\) follows already from the hypothesis on \(G\).

Suppose \(Q\) acts amenably on \(X\) with stabilizers in the preceding stage, and use the action of \(G\) via the quotient \(\pi:G\to Q\).
Each \(G_x=\pi^{-1}(Q_x)\) contains \(N\).
Induction for the inclusion \(H\cap G_x\le G_x\) applies with intersection \(B\) in \(N\).
Thus (3) gives the result.
For the division-closure assertion, induction from \(D_N=R_N\) gives \(D_{G_x}=R_{G_x}\) for each stabilizer, and part 1 applies again.

For an extension \(Q_1\lhd Q\) with \(Q_1,Q/Q_1\) in the preceding stage, put \(J=\pi^{-1}(Q_1)\).
Apply induction first to \(N\lhd J,\ H\cap J\le J\), then to \(J\lhd G,\ H\le G\), with the same two steps for the division-closure assertion.
At limits take an earlier stage.

### Two tree actions in the graph step

Suppose \(Q\) acts without inversions on a tree \(X\) with vertex stabilizers in the preceding stage.
For \(D_N=R_N\) use the action of \(G\) on \(X\) through \(\pi\).
The vertex stabilizers \(G_x\) contain \(N\), so have \(D_{G_x}=R_{G_x}\) by induction.
The stabilizer of any incident edge contains \(N\) as well.
Hence induction for the vertex group at this incidence gives agreement, using \(N\le N\) as the starting inclusion.
The graph theorem gives \(D_G=R_G\).

For (4) use the [two trees of C399 v3](Yin_C_A0399_v3.md#from-agreement-in-the-kernel-to-agreement-in-the-group).
Take \(\Omega,Y,f\) as in (10), and let \(\rho=\pi f,\ V=\ker\rho\).
The action of \(\Omega\) on \(X\) through \(\rho\) has vertex and edge stabilizers \(\Omega_x,\Omega_e\) containing \(V\).
For a vertex \(x\), first let \(\Omega_x\) act on \(Y\).
As in the computation for (3), the incidence represented by \(uH\) at \(uG_j\) identifies with
\[
                  H\cap \pi^{-1}(Q_y)\le\pi^{-1}(Q_y),
                              \qquad y=\rho(u)^{-1}x.
\]
Induction for this extension with kernel \(N\) gives agreement, since the intersection with \(N\) is \(B\), the group on the right is a subgroup of \(G\), and \(Q_y\) belongs to the preceding stage.
The graph theorem now gives \(d(\Omega_x)\mid d(G)\), with torsion-freeness in the second hierarchy since a finite-order element fixes a vertex of \(Y\).
It also gives the localization of C398 for \(\Omega_x\) with all the actual regular closures.

Next apply induction to \(V\lhd\Omega_x\) and \(\Omega_e\le\Omega_x\) at each incidence of \(X\).
The quotient \(Q_x\) belongs to the preceding stage.
The ambient hypotheses were just verified and the starting inclusion is \(V\le V\).
This gives agreement at both incidences of every edge, so the graph theorem on \(X\) gives \(d(\Omega)\mid d(G)\) and the localization for \(\Omega\).
In particular neither rank calculation requires advance knowledge of agreement for \(H\le G\).

### Extending a derivation without equality of closures

We verify the other hypothesis of (10) without assuming \(D_J=R_J\) on the stabilizers of either tree.
This is the extra point needed in the first hierarchy.
We use the triangular extension method of [Bergman and Dicks](../audits/literature/BD78/Yin_U001.md#f0001-derivation-extension-20261012).

Put \(R=R_\Omega,\ M=R\otimes_{R_H}R\) with the outer bimodule actions.
Use the conjugate-linear involution
\[
             (a\otimes b)^\#=-b^*\otimes a^* .
\]
It respects balancing since \(R_H\) is closed under the involution.
It satisfies \((a m b)^\#=b^*m^\# a^*\).
The triangular ring of pairs \((a,m)\in R\oplus M\) with
\[
       (a,m)(b,n)=(ab,an+mb),\qquad (a,m)^*=(a^*,m^\#)
\]
is therefore a \(*\)-ring.
A complex derivation \(\delta\) on a subalgebra gives a \(*\)-homomorphism \(a\mapsto(a,\delta(a))\) when \(\delta(a^*)=\delta(a)^\#\).

Fix a finite set \(I\) of indices and take
\[
   \delta(a)=
        \begin{cases}
           a\otimes1-1\otimes a,&a\in\mathbb CG_j,\ j\in I,\\
           0,&a\in\mathbb CG_j,\ j\notin I .
        \end{cases}
\]
These prescriptions agree on \(\mathbb CH\) by balancing and glue on \(\mathbb C\Omega\) via the triangular maps.
They are inner on the copies, of the form \(a m-m a\) with \(m=1\otimes1\) or zero, both satisfying \(m^\#=-m\).
On a conjugate by \(u\in\Omega\) the product rule gives implementer \(u m u^{-1}-\delta(u)u^{-1}\), again skew since \(\delta(u^{-1})=-u^{-1}\delta(u)u^{-1}\).
Thus each vertex stabilizer of \(\Omega_x\) on \(Y\) has a \(*\)-homomorphism to the triangular ring extending the prescription to its whole regular closure by this inner rule.

Two \(*\)-homomorphisms out of a regular closure agreeing on its generators agree on that closure provided their target is any \(*\)-ring.
Indeed the four Moore–Penrose equations for \(b=a^{[-1]}\) are preserved by such maps, and their solution when it exists is unique.
For two solutions \(b,c\), one has \((ab)(ac)=ac,\ (ac)(ab)=ab\).
Taking adjoints gives \(ab=ac\), and similarly \(ba=ca\).
Then \(b=bab=cab=cac=c\).
This proves uniqueness without positivity of the target.
The closure is generated by the starting ring under the algebra operations, adjoints and these relative inverses.

Consequently the triangular maps on the vertex regular closures and the prescribed triangular units on stable letters respect the edge relations.
Indeed the relations hold on the group algebras and conjugation by the triangular image of a group element preserves the involution since it is unitary.
The two maps from an edge regular closure thus agree by uniqueness.
This gives a homomorphism on the graph of rings.
Every matrix inverted in the localization has triangular image with invertible diagonal, since the inverse of its actual diagonal lies in the corresponding matrix ring over \(R\) by regularity.
The inverse of \((T,C)\) with invertible matrix \(T\) is \((T^{-1},-T^{-1}CT^{-1})\).
The universal property gives the extension, still preserving the involution by uniqueness upon applying the two involutions before and after the map.
Its first component is still inclusion by the same uniqueness.

Apply this argument first to each \(\Omega_x\) on \(Y\), then with those vertex extensions to \(\Omega\) on \(X\).
This gives the extended derivation on \(R\).
For \(z\in R\cap U_H\), take \(I\) containing all indices used in one finite expression for \(z\) using relative inverses.
On the regular closure generated by these copies the triangular map agrees with the inner rule for \(1\otimes1\) by the uniqueness just proved.
Permuting \(I\) to a disjoint list fixes \(U_H\) pointwise, giving a second expression on which the rule is zero.
Thus \(z\otimes1=1\otimes z\).
Since \(d(H)<\infty\), \(R_H\) is semisimple Artinian and the right \(R_H\)-module inclusion \(R_H\subset R\) has a retraction \(r\), as in [C399 v4](Yin_C_A0399_v4.md#the-iteration).
Applying \(a\otimes b\mapsto r(a)b\) gives \(z=r(z)\in R_H\).
This proves the intersection and (10) completes this induction step.

### Converse and applications

For the converse in (4), use the proved direction for \(B\lhd H\), with quotient \(\pi(H)\) in the same hierarchy and tested subgroup \(B\).
The identity inclusion \(B\le B\) gives agreement for \(B\le H\).
If \(H\le G\) has agreement, transitivity gives it for \(B\le G\), and restriction to the intermediate ambient group \(N\) gives it for \(B\le N\).
These two properties follow from equality of the value functions for (1) by [C399 v4, (9)–(10)](Yin_C_A0399_v4.md#filtrations-with-finitely-many-possible-traces), which also gives (2) and (5).

Taking \(N\) trivial gives agreement for every subgroup of the indicated groups, since an input over the trivial group is itself the maximizer for \(0<t<1\).
It also gives equality of the closures.
For the torsion-free case of finite denominator, the [single-block proof in C399 v4](Yin_C_A0399_v4.md#the-torsion-free-case-and-the-applications) now applies.
Indeed every central idempotent is a projection supported by its Fourier expansion on the subgroup of finite conjugacy classes, which is torsion-free abelian by the finite-index center argument there.
By (5) the projection belongs to the regular closure of this subgroup, a field, so it is zero or one.
Semisimplicity gives a single block, whose minimal projections have trace reciprocal to its size, identifying this size with \(d(G)\).

Apply the graph theorem with these vertex conclusions to obtain (6), including the unbounded case.
For finitely generated groups the A0003 consequence follows from [the unrestricted equation](Yin_C_A0131_v1.md#which-rationality-is-detected).
Every member of \(\mathcal P\) is in \(\mathcal A^+\) by the stated closures, and is torsion-free by the initial groups, the tree fixed-point property for finite subgroups, and preservation under directed unions and extensions by torsion-free groups.

For (7), the division criterion gives the first implication to the domain assertion, which restricts to subgroups.
Assume the assertion for every amenable subgroup and prove \(d(G)=1\) in \(\mathcal P\) by induction.
For an amenable initial group, any matrix of nonintegral nullity would already give one in a finitely generated subgroup by finite support.
[The scalar descent in C1 v2](Yin_C_A0001_v2.md#finite-scalar-descent-and-a-complete-conditional-kernel-witness) would give a scalar zero product of nonzero group-ring elements there, a contradiction.
For locally indicable groups use [the complex case](../audits/literature/JZLA20/Yin_U001.md#atiyah-proof).
For a graph, all the vertices inherit the hypothesis and so have denominator one by induction.
They are in \(\mathcal A^+\), giving (6) and hence integrality.
Directed unions preserve integrality by finite support.
For an extension, the kernel inherits the hypothesis and has denominator one by induction.
Apply [C399 v3, conclusion 1](Yin_C_A0399_v3.md#conclusions) to the quotient in \(\mathcal Q^+\).
This completes the proof.

### Scope

The amenable-action step uses the full family of stabilizers in the rank comparison, and uses no normality among them.
It extends the [finite restriction argument](Yin_C_A0145_v1.md#restrictions-of-a-group-ring-kernel-to-an-edge) to possibly infinite stabilizers in the tested subgroup by retaining their own support assertions.
The graph quotient step uses the *two* localizations from the two tree actions.
The involution permits passing across regular edge rings even when only their relative inverses are known to be available.
This does not settle finite-index ascent of integrality for an arbitrary torsion-free overgroup.

## Assessment history

### Decision amenable-actions

| Field | Value |
| --- | --- |
| date | 2026-12-13T00:09 |
| status | open |
| reason | The stabilizer criterion, relative inductions and applications to arbitrary amenable vertices await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both classes, all three conclusions including infinite graphs, (1)–(7), every incidence and all hypotheses on ranks. |
| argument | [Proof](#argument) | Whole argument including windows with conjugate stabilizers, the two tree actions, localization of the triangular maps, the converse and the induction for (7). |
| dependency | [Subgroup inclusion](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Preservation of trace, support and actual affiliated operations. |
| dependency | [Finite supports](Yin_C_A0145_v1.md#restrictions-of-a-group-ring-kernel-to-an-edge) | Choice of an orbit and the spanning estimate, reproduced for arbitrary cardinalities with stabilizer supports. |
| dependency | [Coset windows](Yin_C_A0134_v1.md#finite-coset-matrices) | Rank estimate (8) and lifting columns, with the extra restriction in (9) proved here. |
| dependency | [Kernel criterion](Yin_C_A0132_v1.md#consequences-for-the-unrestricted-equation) | Matrix inversion and reduction to a scalar rational expression. |
| dependency | [Schur realization](Yin_C_A0012_v1.md#rational-expressions-and-explicit-polynomial-schur-realizations) | Finite group-ring presentation of a scalar division-closure element. |
| dependency | [Graph localization](Yin_C_A0398_v1.md#decision-reviewed-graph-localization) | Hypothesis (H) on all projections, universal property and both surjections on projective classes. |
| dependency | [Filtrations and graph theorem](Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Dimension groups, coordinate systems, agreement, graph theorem, permutation argument, semisimplicity, retraction and the single-block argument. |
| dependency | [Quotients](Yin_C_A0399_v3.md#decision-reviewed-relative-graph-quotients) | Classes, Bass–Serre convention, stabilizer computation, locally indicable initial quotient in (4), and integrality for extensions used in (7). |
| dependency | [Scalar descent](Yin_C_A0001_v2.md#decision-reviewed-complete-localization) | Group-ring zero divisors from a noninteger rank in a finitely generated amenable group. |
| dependency | [Locally indicable case](../audits/literature/JZLA20/Yin_U001.md#atiyah-proof) | Integrality for torsion-free locally indicable groups over the complex numbers. |
| dependency | [Division criterion](../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) | Group-ring domain and the two closures from integrality in the torsion-free case. |
| dependency | [Unrestricted equation](Yin_C_A0131_v1.md#which-rationality-is-detected) | All affiliated inputs for the selected finitely generated groups. |
| support | [Bergman and Dicks](../audits/literature/BD78/Yin_U001.md#f0001-derivation-extension-20261012) | Attribution for the triangular extension argument. |

### Decision reviewed-amenable-actions

| Field | Value |
| --- | --- |
| date | 2026-12-13T00:16 |
| status | proved |
| reason | The independent review verifies the action and quotient implications, the graph localization with its involution and the reduction to amenable subgroups without any rank assumption in (7). |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both classes, all three conclusions including infinite graphs, (1)–(7), every incidence and all hypotheses on ranks. |
| argument | [Proof](#argument) | Whole argument including windows with conjugate stabilizers, the two tree actions, localization of the triangular maps, the converse and the induction for (7). |
| dependency | [Subgroup inclusion](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Preservation of trace, support and actual affiliated operations. |
| dependency | [Finite supports](Yin_C_A0145_v1.md#restrictions-of-a-group-ring-kernel-to-an-edge) | Choice of an orbit and the spanning estimate, reproduced for arbitrary cardinalities with stabilizer supports. |
| dependency | [Coset windows](Yin_C_A0134_v1.md#finite-coset-matrices) | Rank estimate (8) and lifting columns, with the extra restriction in (9) proved here. |
| dependency | [Kernel criterion](Yin_C_A0132_v1.md#consequences-for-the-unrestricted-equation) | Matrix inversion and reduction to a scalar rational expression. |
| dependency | [Schur realization](Yin_C_A0012_v1.md#rational-expressions-and-explicit-polynomial-schur-realizations) | Finite group-ring presentation of a scalar division-closure element. |
| dependency | [Graph localization](Yin_C_A0398_v1.md#decision-reviewed-graph-localization) | Hypothesis (H) on all projections, universal property and both surjections on projective classes. |
| dependency | [Filtrations and graph theorem](Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Dimension groups, coordinate systems, agreement, graph theorem, permutation argument, semisimplicity, retraction and the single-block argument. |
| dependency | [Quotients](Yin_C_A0399_v3.md#decision-reviewed-relative-graph-quotients) | Classes, Bass–Serre convention, stabilizer computation, locally indicable initial quotient in (4), and integrality for extensions used in (7). |
| dependency | [Scalar descent](Yin_C_A0001_v2.md#decision-reviewed-complete-localization) | Group-ring zero divisors from a noninteger rank in a finitely generated amenable group. |
| dependency | [Locally indicable case](../audits/literature/JZLA20/Yin_U001.md#atiyah-proof) | Integrality for torsion-free locally indicable groups over the complex numbers. |
| dependency | [Division criterion](../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) | Group-ring domain and the two closures from integrality in the torsion-free case. |
| dependency | [Unrestricted equation](Yin_C_A0131_v1.md#which-rationality-is-detected) | All affiliated inputs for the selected finitely generated groups. |
| support | [Bergman and Dicks](../audits/literature/BD78/Yin_U001.md#f0001-derivation-extension-20261012) | Attribution for the triangular extension argument. |
| review | [Whole independent finding](../audits/reviews/Yin_R_A0353_v1.md#amenable-actions) | All three conclusions and proofs, including the two tree actions, every cardinality and the source qualifications. |

## Current assessment

[Selected decision](#decision-reviewed-amenable-actions)

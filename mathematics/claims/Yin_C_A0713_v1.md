---
author: Yin
---

# The center of a relative commutant at an abelian subgroup

On 16 December 2026 UTC I investigated the [subgroup comparisons of S45](../strategies/Yin_S_A0045.md#next-tests) for [A0005](../tasks/Yin_T_A0005_v1.md#contract), [A0001](../tasks/Yin_T_A0001_v1.md#contract), [A0003](../tasks/Yin_T_A0003_v3.md#contract) and [A0008](../tasks/Yin_T_A0008_v2.md#contract).
A delegated researcher and I both considered centralizers of finite-index subgroups of an abelian subgroup.
The researcher used an abelian group at each centralizer for the question about scalar coefficients.
I found that the corresponding finite orbits increase on overlapping levels.
Square summability makes them stabilize on every coefficient of the center.
This gives a single abelian group of frequencies, even though its labels in the original group need not commute.
The height and lattice estimate of [C711](Yin_C_A0711_v1.md#weighted-polynomials-at-the-embeddings) then applies to orbit products.

## Statement

Let \(G\) be a discrete group, \(A\le G\) torsion-free abelian.
Use left convolution, the group von Neumann algebra \(M_G\) with canonical trace \(\tau\), its affiliated algebra \(U_G\) and unnormalized trace \(\operatorname{tr}\) on matrices.
Write \(E_K(G)\) for the rank closure of the actual regular closure of \(KG\) in \(U_G\), over a conjugation-stable subfield \(K\subseteq\mathbb C\).
Set
\[
  J=M_A'\cap M_G,\qquad Z=Z(J),\qquad
  H_D=C_G(D)\quad(D\le A,\ [A:D]<\infty),\qquad
  H=\bigcup_D H_D .                                                  \tag{1}
\]
Thus \(H\) consists of the elements with finite conjugacy orbit under \(A\).
It is a subgroup since the union is directed on passing to smaller \(D\).
For a group \(V\) let \(\Delta(V)\) consist of its elements with finite conjugacy class.

Suppose that for a cofinal collection of the \(D\) in (1),
\[
          \Delta(H_D)\quad\text{and}\quad A\,Z(H_D)
                              \quad\text{are torsion-free}.          \tag{2}
\]
Cofinal means that each finite-index subgroup of \(A\) contains a member of the collection.
This holds if \(H\) is torsion-free, in particular if \(G\) is torsion-free.
It also holds if no nontrivial finite subgroup of \(H\) is normalized by \(C_G(A)\).
Indeed the conjugates in \(H_D\) of any torsion element of \(\Delta(H_D)\) generate a finite normal subgroup by [the finite conjugacy calculation of C412](Yin_C_A0412_v1.md#the-fourier-support-of-a-central-projection).
Every torsion element of \(A Z(H_D)\) commutes with \(C_G(A)\).

1. There is a torsion-free abelian group \(B\) containing \(A\), acted on by \(H\) by automorphisms fixing \(A\) pointwise, with all orbits finite.
   There is a unital trace-preserving normal \(*\)-isomorphism
   \[
                         M_B^H\ \longrightarrow\ Z                 \tag{3}
   \]
   onto the center, acting identically on \(M_A\).
   On finite sums it relabels the characters bijectively onto a subset of \(H\) and identifies \((KB)^H\) with \(Z\cap KG\), also for integer coefficients.
   The labels, under ordinary multiplication in \(G\), generate a locally virtually abelian subgroup \(L\le H\) containing \(A\).
   This part does not require any determinant bound.
2. Now assume \(D(G)\), meaning nonnegativity of the omitted-zero logarithm \(\mathcal P\) for integral square matrices over this one group, as in [C711](Yin_C_A0711_v1.md#statement).
   For every matrix projection \(P\) over \(E_{\mathbb C}(G)\) commuting with the diagonal \(A\),
   \[
                \operatorname{tr}(P z)=\operatorname{tr}(P)\tau(z)
                                      \qquad(z\in Z),                \tag{4}
   \]
   using \(z\) on the diagonal.
   Consequently \(E_{\mathbb C}(G)\cap U_Z\) is a field, where \(U_Z\) denotes the affiliated algebra of \(Z\).
   Both (3) and (4) hold after taking the product of \(G\) and \(A\) with a free abelian group of finite rank, with the corresponding direct product on \(B,L\) and trivial extra action.
3. For any matrix projection \(p\) over \(M_A\), the largest maximizers in the [complex filtrations of C417](Yin_C_A0417_v1.md#comparing-two-projection-lattices) over \(G\) have entries in \(Z\).
   Hence
   \[
      E_{\mathbb C}(G)\cap U_Z\ \subseteq E_{\mathbb C}(L)
         \quad\Longrightarrow\quad
      \text{the filtrations agree for } A\le G .                     \tag{5}
   \]
   This implication also does not use \(D(G)\).
   Part 2 alone does not give the left side in (5).

## Centralizers at finite index

Work with a cofinal collection satisfying (2).
It is directed since the intersection of two finite-index subgroups contains another member.
For such a \(D\) put \(C_D=\Delta(H_D)\) and \(A_D=A\cap C_D\).
The group \(C_D\) is abelian.
Indeed the commutator subgroup of a finitely generated subgroup of \(C_D\) is finite by [C412](Yin_C_A0412_v1.md#the-fourier-support-of-a-central-projection) and (2) forces it to be trivial.
The subgroup \(A_D\) is central in \(H_D\).
Every member has a power in \(D\), so all its conjugates have the same power and they lie in the torsion-free abelian \(C_D\).
By the same argument any \(c\in C_D\) with a positive power in \(A_D\) belongs to \(Z(H_D)\).

Use additive notation in the abelian group
\[
              B_D=(C_D\oplus A)/\{(x,-x): x\in A_D\}.
\]
It contains \(A,C_D\) with intersection \(A_D\).
It is torsion-free.
If \(q(c+a)=0\), \(q>0\), then \(qc=-qa\in A_D\), so \(c\) is central in \(H_D\).
Thus the element \(ca\) in \(A Z(H_D)\) has \(q\)-th power one.
By (2), \(ca=1\), which implies \(c\in A_D\) and \(c+a=0\) in \(B_D\).
Conjugation on \(C_D\) and the trivial action on \(A\) define an action of \(H_D\) on \(B_D\).
All its orbits are finite.

There is a bijection of sets
\[
             \ell_D:B_D\longrightarrow C_D A,\qquad
                         c+a\longmapsto ca .                        \tag{6}
\]
This is well defined by centrality of \(A_D\), and equality of two labels implies \(c'^{-1}c=a'a^{-1}\in A_D\).
The linear map taking monomials to these labels embeds \((\mathbb C B_D)^{H_D}\) as a unital \(*\)-subalgebra of \(\mathbb C H_D\).
Indeed an orbit sum goes to an \(H_D\)-conjugacy sum in \(C_D\) multiplied by \(a\).
Those conjugacy sums are central in \(\mathbb C H_D\), so the linear map preserves products of the orbit sums and commutes with the adjoint.
Injectivity and trace preservation follow from the bijection.
No assertion about a homomorphism on the entire group \(B_D\) is needed.

### The center at one level

Write \(J_D=M_A'\cap M_{H_D}\) and \(Z_D=Z(J_D)\).
We have
\[
                   Z_D=M_A\vee Z(M_{H_D}) .                        \tag{7}
\]
Here the join denotes the von Neumann algebra generated by the two indicated algebras.
Take representatives of the finite quotient \(A/D\).
The corresponding commuting group unitaries each have some positive power central in \(M_{H_D}\).
Divide by a central unitary root of that power by measurable functional calculus.
The resulting commuting finite-order unitaries have finitely many joint spectral projections \(e_i\).
Their commutant inside \(M_{H_D}\) is \(\bigoplus_i e_iM_{H_D}e_i=J_D\), since \(D\) itself is central there.
The center of each corner is \(e_i Z(M_{H_D})\), by [Anantharaman and Popa, Proposition 4.2.1, p. 61](../literature/pdf/AP18.pdf#page=67).
For a direct verification, a central projection \(q\) in a corner \(eMe\) satisfies \(qM(e-q)=0\).
The join of its unitary conjugates in \(M\) is central, dominates \(q\) and is orthogonal to \(e-q\), so its compression is \(q\).
The equality for all central elements follows by spectral resolutions.
Now each \(e_i\) is in the right side of (7), giving one inclusion.
Both generating algebras commute with \(J_D\) and lie in it, which proves the other inclusion.

Since a square-summable class function is supported on finite conjugacy classes, finite conjugacy sums span a trace \(2\)-norm dense subspace of \(Z(M_{H_D})\).
The span of their products with the elements of \(A\) is dense in \(Z_D\) by (7).
For instance its closed span in the trace Hilbert space contains the unit vector and is invariant under the generating operators and their adjoints, hence also under the von Neumann algebra they generate.
Thus \(Z_D\) consists of the bounded elements with coefficients supported on the labels in (6) and constant on the indicated \(H_D\)-orbits.
For the converse use the orthogonal projection given by trace-preserving expectation onto \(Z_D\), which fixes those vectors.
If \(z\in Z\) then \(\mathbb E_{H_D}z\in Z_D\), by bimodularity since \(A\le H_D\) and \(J_D\subseteq J\).

## A group of frequencies for all the levels

Use the inclusions \(H_D\le H_E\) when \(E\le D\).
We call such an \(E\) a finer level and continue to use only the cofinal collection in (2).
For \(g\in C_E A\cap H_D\) write \(g=ca\), \(c\in C_E,\ a\in A\).
Then \(c\in C_E\cap H_D\subseteq C_D\), by restricting its finite conjugacy orbit.
Hence \(g\) is a label also at level \(D\).
The labels in \(C_E A\cap H_D\) form a subgroup in \(B_E\), and their identification with labels in \(B_D\) is an injective homomorphism for the abelian laws.
In fact the sum of labels \(ca,c'a'\) is represented by \(cc'aa'\) at both levels, and the negative is represented by \(c^{-1}a^{-1}\).
Also for every \(h\in H_D\), the action on the label \(ca\) at either level gives
\[
                            (h c h^{-1})a .                          \tag{8}
\]
This need not be ordinary conjugation of the label \(ca\).

Let \(B_*\) be the set of \(g\in H\) for which \(g\in C_E A\) at all sufficiently fine levels, meaning all refinements of a single level.
Any finite list in \(B_*\) belongs to one \(H_D\) and remains in \(C_E A\) for every finer \(E\), by directedness.
Add and negate using that level and (6).
The overlap calculation shows that these operations agree on every refinement and have values again in \(B_*\).
Two choices of levels give the same result by comparing them with a common refinement.
The abelian group identities and torsion-freeness follow by checking a finite list in one \(B_D\).
This constructs a torsion-free abelian group \(B_*\) on those labels.
The same reasoning defines an action of \(H\) on \(B_*\) by (8), using a sufficiently fine level containing the finitely many acting elements in question.
The action is by automorphisms and fixes \(A\).

Let \(B\le B_*\) be the subgroup of elements with finite \(H\)-orbit.
It contains \(A\).
Every finite subset of \(B\) lies in a finitely generated \(H\)-invariant subgroup \(\Lambda\) of \(B\) on which the action has finite image.
Indeed take the subgroup generated by the finitely many finite orbits.
For later use the entire \(\Lambda\) embeds by its labels into one \(B_D\), and the action there of \(H_D\) on \(\Lambda\) can be taken to have the same image as \(H\).
Choose a level containing all the labels of the orbit generators, with membership at every finer level, and containing acting elements inducing the finite list of permutations.
All sums of those generators at that level have the same labels at every refinement by the overlap calculation.
This proves the assertion, including injectivity.

Let \(L\) be generated in \(G\) by the labels of \(B\), now using ordinary group multiplication.
Every finite set of labels lies in some \(C_D A\).
The latter is virtually abelian since \(C_D\) is abelian and normal in \(H_D\), and \(D\le A_D\) gives \([C_D A:C_D]<\infty\).
This proves local virtual abelianness of \(L\), since a finite list of words involves just finitely many labels.
It also shows that \(L\) contains \(A\) and is contained in \(H\).
No global choice of a finite-index abelian subgroup of \(L\) is required.

### Stabilization of the orbits

If a coefficient of \(z\in Z\) at \(g\) is nonzero, \(g\) belongs to \(H\) by commutation with \(A\).
For every sufficiently fine \(D\) the element \(g\) belongs to \(H_D\).
By (7) applied to \(\mathbb E_{H_D}z\) it belongs to \(C_D A\).
This puts \(g\) in \(B_*\).
The coefficient is constant on its \(H_D\)-orbit for (8).
Those orbits increase on refinement by the overlap calculation, and their union is the entire \(H\)-orbit.
The union is finite by square summability of the coefficients and nonvanishing of the fixed value.
Thus \(g\in B\) and the orbit is already attained at a finite-index level.

Conversely, an \(H\)-orbit sum on \(B\) gives a member of \(Z_D\) for all sufficiently fine \(D\), by (6)–(8).
It therefore commutes with every member of \(\mathbb CG\) commuting with \(A\).
Indeed each such member is supported on a finite union of finite \(A\)-conjugacy orbits, hence belongs to \(J_D\) for all sufficiently fine \(D\).
These members generate \(J\), by the same trace Hilbert space argument as for (7), since the coefficients of any member of \(J\) are square summable and constant on \(A\)-conjugacy orbits.
It follows that the orbit sum is in \(Z\).

We have identified all finite polynomials in the center, with exactly the same coefficients.
For products and adjoints use the finite lists in a single \(B_D\) as above.
The finite orbit sums are dense in trace \(2\)-norm on both sides by square summability and stabilization.
Thus the label map on their spans extends to a unitary between the two trace Hilbert spaces, preserving the unit vectors and intertwining left multiplication by the respective sums.
The von Neumann algebras generated are the two algebras of (3).
Indeed a von Neumann subalgebra with trace \(2\)-norm dense span is the whole algebra, by trace-preserving expectation.
This proves (3), including for arbitrary cardinalities.
For a product with a finite-rank free abelian group \(T\), use the cofinal levels \(D\times T'\) where \(T'\) has finite index in \(T\).
The new centralizers and their finite conjugacy subgroups are \(H_D\times T\) and \(C_D\times T\).
The new action on labels leaves the additional coordinate fixed.
This proves the assertion on products in part 1.

## Trace on the invariant polynomials

Assume \(D(G)\).
It suffices for (4) to show vanishing against the sums of the nonidentity orbits, by their density and trace continuity.
Fix such an orbit \(O\subset B\) of size \(l\), write \(v_b\) for its characters in \(M_B\) and let \(z_O\) be the image of \(\sum_{b\in O}v_b\) under (3).
It has norm at most \(l\) and trace zero.
We use (3) for invariant functions only.
The individual \(v_b\) have Haar measure since \(B\) is torsion-free, but they need not individually be represented by the proposed labels as a commuting family in \(M_G\).

Let \(\mathcal R=Z\cap\overline{\mathbb Q}G\), and for a subspace \(W\) in \(n\) coordinates with projection \(P_W\) over \(E_{\mathbb C}(G)\) put
\[
             \eta(W)=\sup_{b\in\mathcal R}
                    \operatorname{rk}((1-P_W)bP_W).
\]
Here and below \(b\) acts diagonally.
We prove the estimate
\[
                    |\operatorname{tr}(z_O P_W)|\le 2l\,\eta(W).    \tag{9}
\]
This is an estimate on \(G\) itself.
We give the change to [C711, (6)](Yin_C_A0711_v1.md#a-subspace-given-over-a-number-field).

First take \(W\) given by coordinate projection of a kernel over a number field \(K\) containing \(i\), with notation \(W_\sigma\) at the embeddings as there.
Using the order of [C711, (3)](Yin_C_A0711_v1.md#weighted-polynomials-at-the-embeddings), take a nonzero polynomial \(f_t\) for a positive integer \(t\to\infty\), with exponent \(j=1\), constant \(a\) at the given embedding where \(|a|\le1\), its conjugate at the conjugate embedding, and zero at all others.
Use the invariant product
\[
                        F_t=\prod_{b\in O} f_t(v_b).                \tag{10}
\]
It is nonzero almost everywhere because each \(v_b\) has Haar distribution.
Under (3) it is a group-ring element with coefficients in the order, since the finite invariant polynomials are relabeled coefficient by coefficient.
Each embedding acts just by changing the coefficients of \(f_t\).
By [C711, (7)](Yin_C_A0711_v1.md#a-uniform-logarithmic-lower-bound-for-scalar-polynomials) the sum of the logarithms of \(F_t^\sigma P_{W_\sigma}\) is bounded below independently of \(t\).
Here one uses its proof for the integral multiplication matrix of (10), or [C710, (3)](Yin_C_A0710_v1.md#a-lower-bound-independent-of-the-coefficient-frequencies) with one copy and \(T=F_t I_n\).
No choice of an individual \(v_b\) as an operator in \(G\) is made.

Write \(b_0=\operatorname{Re}(a z_O)\) and choose \(\delta_t\to0\) bounding the error after division by \(t\) in the sum of the \(l\) log estimates.
At the given embedding
\[
                       \log |F_t|\le t(b_0+\delta_t)
\]
as functions in \(Z\), and the other embeddings apart from the conjugate one have the upper bound \(t\delta_t\).
For \(e_v=1_{\{b_0\le v\}}\), \(-l\le v\le l\), we have
\[
            d(W\cap e_v\ell^2(G)^n)\ge\operatorname{tr}(P_W e_v)
                                                     -\eta(W).
\]
Indeed \(e_v\) is a trace \(2\)-norm limit of elements of \(\mathcal R\) by (3), finite orbit sums and density of algebraic scalars.
The bound for \(\operatorname{rk}((1-P_W)e_v P_W)\) follows by lower semicontinuity under such convergence, as in [C711, (8)](Yin_C_A0711_v1.md#spectral-subspaces-and-rank-loss).
Projecting the range of \(e_v P_W\) onto \(W^\perp\) gives the displayed inequality.

On this intersection the logarithm of the norm bound for \(F_t\) is \(t(v+\delta_t)\).
Integrate the resulting lower bound for the cumulative singular mass on the initial space \(W\) exactly as in [C711, (9)–(10)](Yin_C_A0711_v1.md#spectral-subspaces-and-rank-loss), on \([-l,l]\).
The total positive mass equals \(d(W)\) by injectivity.
Truncating the shifted log below at \(-l\) gives
\[
     t^{-1}\mathcal P(F_t P_W)
        \le \delta_t d(W)+\operatorname{tr}(b_0 P_W)+2l\,\eta(W).
\]
Indeed \(l-\int_{-l}^l 1_{\{b_0\le v\}}\,dv=b_0\).
The conjugate embedding has the same logarithm by conjugation in the group basis.
Every other summand is at most \(nt\delta_t\).
The uniform lower bound, followed by \(t\to\infty\) and the choice of phase \(a\), proves (9).

Now suppose \(P_W\) is over the actual regular closure of \(\mathbb CG\).
Present \(W\) by a coordinate selector \(s\) on the kernel of a finite group-ring matrix \(T\) as in C711.
Use the [simultaneous specializations of C711, (11)](Yin_C_A0711_v1.md#simultaneous-upper-bounds-under-specialization), with no conjugation of the scalar variables.
The estimate there holds for every finite matrix polynomial expression with coefficients over \(\overline{\mathbb Q}G\), so in particular for the block matrices with rows \((T,0),(0,T),(s,bs)\) for every \(b\in\mathcal R\).
The coordinate nullity calculation in [C711, (12)](Yin_C_A0711_v1.md#dimension-and-trace-control) now bounds the corresponding suprema for the algebraic approximations by \(\eta(W)+o(1)\).
The error involves just the two nullities determining the dimension of \(W\), independently of \(b\).
The approximating projections converge in trace \(2\)-norm by the same calculation, so (9) passes to \(W\).

Finally use rank approximation of any projection over \(E_{\mathbb C}(G)\) by projections over the actual regular closure as in [C711](Yin_C_A0711_v1.md#projections-in-the-rank-closure).
A rank change \(r\) increases the supremum by at most \(2r\) and changes the trace pairing in (9) by at most \(lr\) since the difference of the projections has norm at most one.
This proves (9) for the asserted rank closure.

If \(P_W\) commutes with the diagonal \(A\), its entries belong to \(J\).
They therefore commute with all of \(Z\), so \(\eta(W)=0\).
Equation (9) gives (4).
For a scalar projection in \(E_{\mathbb C}(G)\cap U_Z\) use that projection itself for \(z\).
Its trace equals its square, so the projection is zero or one.
The relative inverse and support operations in [C417](Yin_C_A0417_v1.md#operations-and-limits) now give the field assertion.
For the direct product in part 2, the determinant bound follows from [C559](Yin_C_A0559_v1.md#polynomial-tests-for-the-two-assertions) since the extra factor is residually finite, with reduction modulo sufficiently large integers separating any given finite list.

## The optimizing projection

Take a matrix projection \(p\) over \(M_A\) and \(0<t<1\).
Let \(W\) be the largest maximizer of
\[
                    d(W\cap p)-t d(W)
\]
over subspaces with projection over \(E_{\mathbb C}(G)\), as in [C417](Yin_C_A0417_v1.md#maximization-on-a-complete-projection-lattice).
Here \(p\) in the intersection denotes its range.
For an element \(b\in\mathbb CG\cap J\) choose a scalar \(c>\|b\|\).
Then \((c+b)I\) commutes with \(p\), is boundedly invertible and its inverse is over the regular closure by relative inversion.
Thus it acts bijectively and in an order-preserving way on the trial subspaces.
It preserves the objective since it takes the intersection onto the intersection with the new subspace and preserves both dimensions by polar decomposition.
It must preserve \(W\).
Subtracting \(cI\) gives invariance under \(bI\), and using \(b^*\) gives reduction.
The entries of \(P_W\) therefore commute with \(J\) since \(\mathbb CG\cap J\) generates \(J\).
They belong to \(J\) because \(M_A\subseteq J\), so they lie in \(Z\).

If the inclusion in (5) holds, \(W\) is a trial over \(E_{\mathbb C}(L)\).
The values of the maxima over \(G\) and \(L\) then coincide, with the same largest maximizer.
Every finitely generated subgroup of \(L\) is virtually abelian, hence amenable, so \(L\) is amenable.
For instance for a finite set use a normal finite-index free abelian subgroup of the subgroup it generates, taking the core of a torsion-free finite-index subgroup of a finitely generated abelian subgroup of finite index.
Use full coset representatives on the left times one common Følner box in this free abelian group on the right.
Left multiplication permutes the cosets and translates the box by one of finitely many elements, so the relative boundary can be made arbitrarily small.
By [C417, part 3](Yin_C_A0417_v1.md#conclusions) all inclusions in \(L\) have equality of filtrations, in particular \(A\le L\).
This gives (5).

## Scope

The proof of (3) uses (2) to make the groups in (6) abelian and torsion-free and their label changes compatible.
At the level of \(H_D\), merely knowing that each member of \(A\) has a central power would not put \(A\) in \(\Delta(H_D)\).
For example in the semidirect product with infinite cyclic generator \(a\) acting by inversion on an infinite cyclic group \(\langle b\rangle\), \(a^2\) is central but \(b^m a b^{-m}=b^{2m}a\) are distinct.
For \(A=\langle a\rangle\), take \(D=\langle a^2\rangle\).
The orbit calculation above keeps the extra \(A\)-coordinate.

On 16 December 2026 UTC comparison with the finite conjugacy arguments of C412, C418 and C646, the local draft of Anantharaman and Popa and a bounded search on centers of relative commutants, abelian subgroup algebras and finite conjugacy orbits supplied the corner formula and ordinary Fourier support argument.
I did not find the full level stabilization and trace calculation in those comparisons.
No priority claim is intended.

## Current assessment

[Selected decision](#decision-reviewed-central-orbits)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-16T00:16 |
| status | open |
| reason | Check the compatibility of the partial identifications in (8) and the eventual equality of the finite orbits, the trace argument on a whole orbit and the comparison of the two optimization problems. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The two torsion conditions on a cofinal collection, invariant polynomial model, trace law, product and criterion for equality of filtrations. |
| argument | [Centralizers](#centralizers-at-finite-index) | The law in each abelian group of labels, integral orbit sums and the center of the commutant on a level. |
| argument | [Frequencies](#a-group-of-frequencies-for-all-the-levels) | Compatibility, stabilization by square summability, generation and the locally virtually abelian support group. |
| argument | [Trace](#trace-on-the-invariant-polynomials) | The simultaneous estimate (9), products on whole orbits, complex coefficients and rank limits. |
| argument | [Maximum](#the-optimizing-projection) | Invariance under the integral orbit algebra and comparison through an amenable subgroup. |
| dependency | [C412](Yin_C_A0412_v1.md#the-fourier-support-of-a-central-projection) | The finite conjugacy subgroup and finite sets of torsion elements in it. |
| support | [Anantharaman and Popa](../literature/pdf/AP18.pdf#page=67) | Proposition 4.2.1 for the corner calculation, also given directly. |
| dependency | [C711](Yin_C_A0711_v1.md#weighted-polynomials-at-the-embeddings) | Formula (3), the spectral comparison and [uniform specialization of ranks](Yin_C_A0711_v1.md#simultaneous-upper-bounds-under-specialization), including the use of (12). |
| dependency | [C710](Yin_C_A0710_v1.md#a-lower-bound-independent-of-the-coefficient-frequencies) | Equation (3) on coordinate images for integral polynomials applied to an entire orbit. |
| dependency | [C417](Yin_C_A0417_v1.md#maximization-on-a-complete-projection-lattice) | Largest maximum, operations on the rank closure and [the comparison in an amenable group](Yin_C_A0417_v1.md#conclusions). |
| dependency | [C559](Yin_C_A0559_v1.md#polynomial-tests-for-the-two-assertions) | Preservation of the determinant bound under a free abelian direct factor. |
| support | [C646](Yin_C_A0646_v1.md#removing-the-elementary-amenable-multiplier) | Earlier use of the finite conjugacy subgroup in the torsion-free case. |
| support | [C418](Yin_C_A0418_v1.md#central-traces-on-the-finite-conjugacy-subgroup) | Comparison with central supports on the whole group. |

### Decision reviewed-central-orbits

| Field | Value |
| --- | --- |
| date | 2026-12-16T00:40 |
| status | proved |
| reason | The action on finite orbits is compatible under refinement even though the labels need not commute in the group. Square summability gives the global model. The trace and field conclusions require the single-group bound. The inclusion on the left of (5) is a separate premise there. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The two torsion conditions on a cofinal collection, invariant polynomial model, trace law, product and criterion for equality of filtrations. |
| argument | [Centralizers](#centralizers-at-finite-index) | The law in each abelian group of labels, integral orbit sums and the center of the commutant on a level. |
| argument | [Frequencies](#a-group-of-frequencies-for-all-the-levels) | Compatibility, stabilization by square summability, generation and the locally virtually abelian support group. |
| argument | [Trace](#trace-on-the-invariant-polynomials) | The simultaneous estimate (9), products on whole orbits, complex coefficients and rank limits. |
| argument | [Maximum](#the-optimizing-projection) | Invariance under the integral orbit algebra and comparison through an amenable subgroup. |
| dependency | [C412](Yin_C_A0412_v1.md#the-fourier-support-of-a-central-projection) | The finite conjugacy subgroup and finite sets of torsion elements in it. |
| support | [Anantharaman and Popa](../literature/pdf/AP18.pdf#page=67) | Proposition 4.2.1 for the corner calculation, also given directly. |
| dependency | [C711](Yin_C_A0711_v1.md#weighted-polynomials-at-the-embeddings) | Formula (3), the spectral comparison and [uniform specialization of ranks](Yin_C_A0711_v1.md#simultaneous-upper-bounds-under-specialization), including the use of (12). |
| dependency | [C710](Yin_C_A0710_v1.md#a-lower-bound-independent-of-the-coefficient-frequencies) | Equation (3) on coordinate images for integral polynomials applied to an entire orbit. |
| dependency | [C417](Yin_C_A0417_v1.md#maximization-on-a-complete-projection-lattice) | Largest maximum, operations on the rank closure and [the comparison in an amenable group](Yin_C_A0417_v1.md#conclusions). |
| dependency | [C559](Yin_C_A0559_v1.md#polynomial-tests-for-the-two-assertions) | Preservation of the determinant bound under a free abelian direct factor. |
| support | [C646](Yin_C_A0646_v1.md#removing-the-elementary-amenable-multiplier) | Earlier use of the finite conjugacy subgroup in the torsion-free case. |
| support | [C418](Yin_C_A0418_v1.md#central-traces-on-the-finite-conjugacy-subgroup) | Comparison with central supports on the whole group. |
| support | [Anantharaman and Popa on Fourier series](../literature/pdf/AP18.pdf#page=15) | Example 1.3.8 and the proof of Proposition 1.3.9 for ordinary conjugacy classes. |
| support | [Anantharaman and Popa on expectations](../literature/pdf/AP18.pdf#page=145) | Definition 9.1.1, Theorem 9.1.2 and Remark 9.1.3. |
| support | [Donadze and García-Martínez](../literature/pdf/DG21--arxiv-v2.pdf#page=1) | Schur's theorem in the introduction, with the needed finiteness proved locally. |
| review | [R664](../audits/reviews/Yin_R_A0664_v1.md#finding) | Whole statement and argument including cofinality, the product version and the conditional use in (5). |

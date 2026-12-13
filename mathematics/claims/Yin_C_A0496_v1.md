---
author: Yin
---

# The smallest field of definition of regular ranks and the scalars on direct powers

This project deduction was developed for Yin by the delegated researcher on 13 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [S24](../strategies/Yin_S_A0024.md#route).
In the case where strong Atiyah holds, the [torsion-free argument of C491](Yin_C_A0491_v1.md#consequences) leaves open the comparison of individual ranks under field embeddings.
A scalar in a rational division closure is detected by a pencil with a unique rank drop.
The converse below uses the [alternating tensor of C96](Yin_C_A0096_v1.md#alternation-in-actual-affiliated-rings) to recover scalar coefficients of linear dependences.

## Statement

For a torsion-free discrete group \(J\), use the group trace summed on matrix diagonals, left convolution and rank given by the trace of the range projection.
For \(K\subseteq\mathbb C\) a subfield, write \(D_K(J)\) for the [division closure](../audits/literature/MSY23/Yin_U003.md#definitions-47-and-410-two-closures-in-one-ambient-algebra) of \(KJ\) in \(U(J)=L^0(\mathcal N(J))\).
Only actual affiliated inverses are used.
Write
\[
             D(J)=D_{\mathbb Q}(J),\qquad F(J)=D(J)\cap\mathbb C .
\]
This intersection is a field even without assuming \(D(J)\) is a division ring.
Let \(E(J)\) be the field generated over \(\mathbb Q\) by all the coordinates \(c_i\) in identities
\[
           y=\sum_{i=1}^{m} c_i x_i,\qquad
           y,x_1,\ldots,x_m\in D(J),\quad c_i\in\mathbb C,          \tag{1}
\]
where the \(x_i\) are linearly independent over \(\mathbb C\) in \(U(J)\).
Then \(F(J)\subseteq E(J)\subseteq\mathbb R\).

1. Suppose every matrix over \(\mathbb CJ\) has integer rank.
   The field automorphisms of \(\mathbb C\) preserving the rank of every such matrix under coefficientwise application are exactly
   \[
                         \operatorname{Aut}(\mathbb C/E(J)).        \tag{2}
   \]
   For any subfield \(L\subseteq\mathbb C\), all the rank sublevels of all rectangular polynomial matrices in commuting variables over \(\mathbb QJ\) are Zariski closed over \(L\) if and only if \(E(J)\subseteq L\).
   The automorphisms in (2) also preserve definedness and ranks of finite rational matrix expressions.
   Every eigenvalue of a square such output over \(KJ\) is algebraic over the compositum \(K E(J)\).
   Eigenvalues here include any scalar at which the affiliated output minus that scalar has nonzero kernel.
   If \(J\) is ICC, meaning every nonidentity element has infinite conjugacy class, then \(E(J)=F(J)\).

2. Suppose every integral matrix over every finite direct power of a torsion-free group \(G\) has integer rank.
   Put \(H=\bigoplus_{n\ge1}G\), with coordinatewise multiplication and finite support, and
   \[
              F_\infty=\bigcup_{j\ge1}F(G^j).
   \]
   Then
   \[
          E(H)=F(H)=F_\infty=\bigcup_{j\ge1} E(G^j).                \tag{3}
   \]
   For (1) on \(G^j\) each \(c_i\) already belongs to \(F(G^{jm})\).
   The ring \(D(H)\otimes_{F_\infty}\mathbb C\) embeds by multiplication into \(U(H)\) as an Ore domain with fraction division ring \(D_{\mathbb C}(H)\).
   Thus \(F_\infty\) is the smallest simultaneous field of definition in part 1 for the finite powers and their simultaneous rank-preserving automorphisms are exactly \(\operatorname{Aut}(\mathbb C/F_\infty)\).

   In particular the following are equivalent.
   * \(F_\infty\subseteq\overline{\mathbb Q}\).
   * On every finite direct power every rectangular pencil over the algebraic group ring \(\overline{\mathbb Q}[G^j]\) has maximal rank at every transcendental parameter.
   * On every finite direct power the maximality assertion (1) and the field and rational expression conclusions of part 2 of [C489](Yin_C_A0489_v1.md#statement) hold.

3. Assume only \(\mathsf{DC}_{\rm tf}\), individual finiteness of the logarithmic determinant with zero omitted for every integral square matrix on every torsion-free group.
   Then the last two conditions in part 2, quantified over all torsion-free groups, are equivalent to
   \[
           F(J)\subseteq\overline{\mathbb Q}
              \quad\text{for every finitely generated torsion-free ICC group }J.
                                                                    \tag{4}
   \]
   Without assuming \(\mathsf{DC}_{\rm tf}\), if (4) fails then either complex strong Atiyah holds for all torsion-free groups or there is a finitely generated torsion-free group with an injective positive integral Gram matrix of determinant zero.

The argument leaves (4) open.
Even the inclusion in (4) would permit real algebraic constants outside \(\mathbb Q\).
There is no assertion of marked convergence from rank integrality alone.

## Argument

### Coordinate fields and scalar extension

The one-element list \(x_1=1\) gives \(F(J)\subseteq E(J)\).
Complex conjugation on \(\ell^2(J)\) in the group basis gives a conjugate-linear automorphism of \(U(J)\) fixing \(\mathbb QJ\) pointwise.
It preserves the affiliated operations by conjugating graphs, and therefore fixes \(D(J)\) pointwise.
The uniqueness of the coordinates in (1) makes them real.

Assume first complex rank integrality on \(J\).
By the [division-closure criterion](../tasks/Yin_T_A0001_v1.md#contract), \(D_{\mathbb C}(J)\) is a division ring.
Its division-closed subring \(D(J)\) is also a division ring.
For a matrix over \(D_{\mathbb C}(J)\), elimination over this division ring computes the affiliated rank, since each elementary invertible operation is invertible in the affiliated algebra and the resulting identity block has its ordinary size as trace.
In particular a square matrix over this ring is invertible there exactly when it is invertible in affiliated matrices.

Let \(R\) be the complex linear span of \(D(J)\) in \(U(J)\).
This is a subring of \(D_{\mathbb C}(J)\) because the scalars commute with \(D(J)\), hence is a domain.
For \(\sigma\in\operatorname{Aut}(\mathbb C/E(J))\) set
\[
                     \sum_i z_i x_i\longmapsto
                     \sum_i \sigma(z_i)x_i,\qquad x_i\in D(J).     \tag{5}
\]
To test a zero sum, take a complex basis from the list of the \(x_i\) and expand each \(x_i\) in it.
All the expansion coefficients lie in \(E(J)\) by (1).
The zero sum is equivalent to the vanishing of the resulting scalar coordinates, and applying \(\sigma\) preserves these equations.
This proves well-definedness, including the case of two presentations by taking their difference.
Since products \(x_i x_j\) belong to \(D(J)\), (5) is multiplicative.
The rule for \(\sigma^{-1}\) gives its inverse.
If \(E(J)=F(J)\), the same basis expansion shows that \(D(J)\otimes_{F(J)}\mathbb C\to R\) is injective.
Indeed a tensor mapping to zero can be rewritten using this basis in the first factor and the vanishing scalar coordinates in the second.

For clarity the Ore argument applies to the whole span with arbitrary complex coefficients.
Given \(a,b\ne0\) in \(R\), take a finite tuple \(z\) of \(s\) scalars used in their presentations.
Let \(V_n\) be the right \(D(J)\)-space spanned by scalar monomials in \(z\) of total degree at most \(n\).
Then \(V_0=D(J)\), \(aV_n+bV_n\subseteq V_{n+1}\) and
\[
                          \dim_{D(J)}V_n\le \binom{n+s}{s}.
\]
Thus \(2\dim V_n>\dim V_{n+1}\) for some \(n\), since otherwise the dimensions grow at least as \(2^n\).
As in the [finite elimination of C96](Yin_C_A0096_v1.md#a-bound-for-the-direct-power-needed-by-a-prescribed-size), the map \((u,v)\mapsto au-bv\) has a nonzero kernel vector in \(V_n^2\).
Both components are nonzero since \(R\) is a domain.
This gives a common nonzero right multiple.
The identical dimension argument with left spaces and \(ua-vb\) gives a common nonzero left multiple.

Inside \(D_{\mathbb C}(J)\) the fractions \(ab^{-1}\) for \(a,b\in R,\ b\ne0\) therefore form a division ring.
A common right multiple of denominators gives addition and the equality test.
For multiplication use \(b u=c v\ne0\) to write \(b^{-1}c=u v^{-1}\) when \(c\ne0\).
Inversion of a nonzero fraction interchanges numerator and denominator.
The fraction ring contains \(\mathbb CJ\) and hence equals \(D_{\mathbb C}(J)\) by division closure.
Formula (5) acts on these fractions by the equality test, giving an automorphism of the division ring.
It preserves all matrix ranks by elimination.
Successive applications of the invertibility criterion prove the definedness and rank assertions for rational expressions, with scalar coefficients transported and no adjoint operation on a transported scalar.

### Detecting the field from ranks

For any (1), realize \(y-\sum_i t_i x_i\) as a Schur complement over \(\mathbb QJ\) with commuting parameters \(t_i\).
In detail use [C7 v10](Yin_C_A0007_v10.md#scalars-in-the-division-closure-on-a-sofic-group) to write \(y=u_0 A_0^{-1}v_0\) and \(x_i=u_i A_i^{-1}v_i\) with rows, columns and affiliated-invertible square matrices over \(\mathbb QJ\).
This construction uses just the finite expression, with no soficity needed.
For \(A=\operatorname{diag}(A_0,\ldots,A_m)\), stack the \(v_i\) in a column \(v\) and set \(u(t)=(u_0,-t_1u_1,\ldots,-t_m u_m)\).
Then
\[
        \begin{pmatrix} A&v\\-u(t)&0\end{pmatrix}                  \tag{6}
\]
has rank at most the size of \(A\) precisely at the single tuple \(c=(c_1,\ldots,c_m)\).
Indeed the extra rank is the rank of the displayed Schur complement, zero exactly for the zero operator by faithfulness.
In particular any rank-preserving automorphism of the coefficients fixes all these tuples.
This proves the reverse inclusion in (2).
For \(m=1,\ x_1=1\), every scalar \(y\in F(J)\) is a unique rank drop of a rational pencil.
This last conclusion uses no integrality assumption.

For a polynomial matrix over \(\mathbb QJ\) the rank sublevel at any real bound is Zariski closed over \(\mathbb C\) by [C128](Yin_C_A0128_v1.md#interpolation-on-the-coordinate-ring).
It is invariant under \(\operatorname{Aut}(\mathbb C/E(J))\) by (2).
At each fixed degree its vector space of vanishing polynomials of at most that degree is then invariant under the same automorphisms.
In the ordered monomial basis the unique reduced row echelon basis of that space is fixed entry by entry, since coefficient automorphisms preserve the reduced form.
The fixed field is \(E(J)\), by the [transcendence basis and conjugate argument of C7 v10](Yin_C_A0007_v10.md#scalars-in-the-division-closure-on-a-sofic-group).
Taking all degrees gives defining equations over \(E(J)\).
Conversely, if every such set is defined over \(L\), the singleton (6) is invariant under \(\operatorname{Aut}(\mathbb C/L)\), so its entries lie in \(L\) by the same fixed-field argument.

For a square rational output of size \(d\) over \(KJ\), the eigenvalues form a set of at most \(d\) elements.
Indeed for each eigenvalue elimination gives a nonzero right kernel vector over \(D_{\mathbb C}(J)\).
Vectors for distinct eigenvalues are right linearly independent there, as scalar Lagrange polynomials of the output select each vector from a finite list.
Automorphisms fixing \(K E(J)\) preserve the eigenvalue set by (5).
An element transcendental over this compositum has infinitely many images under such automorphisms, by translating that element by integers in a transcendence basis and extending to the algebraic closure.
This proves the claimed algebraicity.

### The ICC case

If \(J\) is ICC then the center of \(D(J)\) is \(F(J)\).
An element of that center commutes with the group unitaries.
Its bounded transform \(x(1+x^*x)^{-1/2}\) belongs to \(\mathcal N(J)\) and also commutes with them.
Its square-summable Fourier coefficients are constant on conjugacy classes, hence supported at the identity.
The bounded transform is therefore scalar, and so is \(x\) by the inverse transform.

To show \(E(J)=F(J)\), take any scalars \(z_1,\ldots,z_n\) independent over \(F(J)\).
They remain independent over \(D(J)\).
Otherwise take a shortest counterexample and multiply its nonzero relation on the left by the inverse of the first coefficient, obtaining
\[
                        z_1+\sum_{i=2}^n d_i z_i=0,\qquad d_i\in D(J).
\]
For \(b\in D(J)\) the commutator gives \(\sum_{i=2}^n (bd_i-d_i b)z_i=0\).
The shorter list is still independent over \(F(J)\), so by minimality all these commutators vanish.
Thus all \(d_i\) belong to \(F(J)\), a contradiction.
Now expand \(1,c_1,\ldots,c_m\) from (1) on an \(F(J)\)-basis of their span starting with \(1\).
Independence of that basis over \(D(J)\) forces the coefficient at each basis vector other than \(1\) to vanish in (1).
Since the \(x_i\) are independent over \(\mathbb C\), all the corresponding components of the \(c_i\) vanish.
This is the central division ring argument underlying the ICC case of [Jaikin-Zapirain and López-Álvarez, Corollary 6.12](../audits/literature/JZLA20/Yin_U001.md#the-actual-analytic-division-ring-and-the-consequences-in-section-6).
Their identification of the center with the original coefficient field uses local indicability, which we do not assume.

### Recovering the coordinates on powers

For the hypothesis in part 2, clearing denominators gives rational integrality on every finite power.
The [coefficient transfer in C96](Yin_C_A0096_v1.md#decision-alternating-coefficients) gives complex integrality on each, since all its finite powers are still powers of \(G\).
It holds on \(H\) as well, since the finite support of each matrix lies in some \(G^j\).
Inclusion of a subgroup preserves ranks by decomposition on right cosets, and the inclusion of affiliated algebras preserves actual inverses by the same decomposition.
An affiliated element in the subgroup becomes a unit in the larger affiliated algebra only if it was a unit already, by the kernel trace.
Thus every finite rational expression on \(H\) over \(\mathbb QH\) occurs on a finite power with the same definedness, and linear independence of any finite list of its values over \(\mathbb C\) is unchanged.
In particular \(F(H)\) and \(E(H)\) are the respective increasing unions in (3).

For (1) on \(G^j\), put \(m\) copies of that power in \(G^{jm}\).
With the coordinate embeddings denoted by \(\iota_h\), set
\[
         W(x_1,\ldots,x_m)=
            \sum_{\pi\in S_m}\operatorname{sgn}(\pi)
                     \prod_{h=1}^m \iota_h(x_{\pi(h)}).
\]
This is a nonzero element of \(D(G^{jm})\) by [C96](Yin_C_A0096_v1.md#alternation-in-actual-affiliated-rings).
For unbounded inputs the common left factor \((1+\sum_i x_i x_i^*)^{-1/2}\) is an affiliated unit making the entries bounded and preserving their independence.
After multiplying in every coordinate, the alternating expression on the identity vector is the nonzero alternating tensor of independent Hilbert space vectors.
Complex multilinearity and alternation give
\[
          W(x_1,\ldots,x_{i-1},y,x_{i+1},\ldots,x_m)
                       = c_i W(x_1,\ldots,x_m).
\]
Since \(D(G^{jm})\) is a division ring, right division puts \(c_i\) in \(F(G^{jm})\).
This proves (3).
Applying the scalar extension argument to \(H\) proves the Ore assertion, and part 1 gives the simultaneous statements.

If \(F_\infty\subseteq\overline{\mathbb Q}\), every rank sublevel for a rational template on each power has defining equations over \(\overline{\mathbb Q}\).
This remains true on substituting algebraic constants for extra parameters, hence for a pencil over the algebraic numbers.
A proper such sublevel in one variable contains no transcendental point.
Maximality for all pencils on all powers gives the third condition by [C489, parts 1 and 2](Yin_C_A0489_v1.md#decision-reviewed-complex-induction), applied to each power in turn.
The maximality in that condition includes the one-variable assertion because a transcendental parameter has no nonzero polynomial relation over \(\overline{\mathbb Q}\).
Finally (6) forbids any transcendental scalar on any power under the one-variable assertion.

### Consequences for torsion-free determinant class

A scalar in \(D(J)\) lies in the rational division closure of a finitely generated subgroup, by taking the finite supports in its defining expression.
Every finitely generated torsion-free group \(J_0\) embeds in the finitely generated torsion-free ICC group \(J_0*\langle a\rangle*\langle b\rangle\) with both cyclic factors infinite.
Indeed a cyclically reduced word of syllable length at least two has powers of unbounded length, and the factors are torsion-free.
For any nonidentity reduced word choose one of the two cyclic factors so the word has a syllable outside it.
Conjugation by increasing positive powers of that generator gives infinitely many distinct words by the reduced form, even when the initial or final syllable lies in that factor.
Consequently (4) is equivalent to the same scalar inclusion on all torsion-free groups.

Under complex integrality on all torsion-free groups, part 2 now gives the equivalences in part 3 without a determinant hypothesis.
If complex integrality fails and \(\mathsf{DC}_{\rm tf}\) holds, [C491, part 3](Yin_C_A0491_v1.md#decision-reviewed-torsion-free-circuit) gives both rank assertions throughout this class.
The singleton pencil (6) then gives (4).
Finally, without assuming determinant class, if (4) and complex integrality both fail, the same pencil violates maximality.
The preceding implication forces failure of \(\mathsf{DC}_{\rm tf}\), whence [C461](Yin_C_A0461_v1.md#decision-reviewed-uniform-nullities) gives the injective positive integral Gram example.
Restrict to its finitely generated support subgroup.

### Scope of comparison

The bounded search on 13 December 2026 UTC for the center conjecture, strong algebraic eigenvalues and scalar intersections of division closures led to the [locally indicable case](../audits/literature/JZLA20/Yin_U001.md#the-actual-analytic-division-ring-and-the-consequences-in-section-6) and [sofic case](Yin_C_A0007_v10.md#scalars-in-the-division-closure-on-a-sofic-group).
The former uses Hughes freeness and uniqueness for locally indicable groups, and the latter uses sofic approximation.
These give stronger scalar equalities under their respective hypotheses.
Neither cited argument supplies (4) from just rank integrality on direct powers.

## Current assessment

[Selected decision](#decision-reviewed-coordinate-fields)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-13T21:10 |
| status | open |
| reason | The coordinate recovery, scalar extension and two cases for torsion-free determinant class await independent proof review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Smallest fields of definition for a group and its powers, eigenvalues, the ICC case and the scalar criterion under individual determinant class. |
| argument | [Argument](#argument) | Whole argument including the simultaneous field, both Ore conditions, singleton rank drops, descent of closed sets and the two torsion-free cases. |
| dependency | [C96](Yin_C_A0096_v1.md#decision-alternating-coefficients) | Division-closure criterion, affiliated alternating tensors, transfer from rational integrality on all powers and the finite-dimensional multiplication test. |
| dependency | [C7 v10](Yin_C_A0007_v10.md#scalars-in-the-division-closure-on-a-sofic-group) | Realization of a finite rational expression and the fixed field of automorphisms, without using soficity for these steps. |
| dependency | [C128](Yin_C_A0128_v1.md#interpolation-on-the-coordinate-ring) | Complex Zariski closedness before descent to the coordinate field. |
| dependency | [C489](Yin_C_A0489_v1.md#decision-reviewed-complex-induction) | The transfer from maximality in one parameter on all powers to the conclusions for arbitrary complex coefficients. |
| dependency | [C491](Yin_C_A0491_v1.md#decision-reviewed-torsion-free-circuit) | Consequences of individual torsion-free determinant class in the case of failure of complex integrality. |
| dependency | [C461](Yin_C_A0461_v1.md#decision-reviewed-uniform-nullities) | Reduction to injective positive integral Gram matrices within the torsion-free class. |
| support | [JZLA20](../audits/literature/JZLA20/Yin_U001.md#the-actual-analytic-division-ring-and-the-consequences-in-section-6) | Comparison to the scalar, ICC, tensor product and Ore arguments for locally indicable groups. |

### Decision reviewed-coordinate-fields

| Field | Value |
| --- | --- |
| date | 2026-12-13T21:22 |
| status | proved |
| reason | Elimination over the scalar extension gives the rank-preserving automorphisms, and the alternating tensors recover each dependence coefficient on a finite power. The torsion-free dichotomy retains the stated determinant and integrality hypotheses. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Smallest fields of definition for a group and its powers, eigenvalues, the ICC case and the scalar criterion under individual determinant class. |
| argument | [Argument](#argument) | Whole argument including the simultaneous field, both Ore conditions, singleton rank drops, descent of closed sets and the two torsion-free cases. |
| dependency | [C96](Yin_C_A0096_v1.md#decision-alternating-coefficients) | Division-closure criterion, affiliated alternating tensors, transfer from rational integrality on all powers and the finite-dimensional multiplication test. |
| dependency | [C7 v10](Yin_C_A0007_v10.md#scalars-in-the-division-closure-on-a-sofic-group) | Realization of a finite rational expression and the fixed field of automorphisms, without using soficity for these steps. |
| dependency | [C128](Yin_C_A0128_v1.md#interpolation-on-the-coordinate-ring) | Complex Zariski closedness before descent to the coordinate field. |
| dependency | [C489](Yin_C_A0489_v1.md#decision-reviewed-complex-induction) | The transfer from maximality in one parameter on all powers to the conclusions for arbitrary complex coefficients. |
| dependency | [C491](Yin_C_A0491_v1.md#decision-reviewed-torsion-free-circuit) | Consequences of individual torsion-free determinant class in the case of failure of complex integrality. |
| dependency | [C461](Yin_C_A0461_v1.md#decision-reviewed-uniform-nullities) | Reduction to injective positive integral Gram matrices within the torsion-free class. |
| support | [JZLA20](../audits/literature/JZLA20/Yin_U001.md#the-actual-analytic-division-ring-and-the-consequences-in-section-6) | Comparison to the scalar, ICC, tensor product and Ore arguments for locally indicable groups. |
| review | [Independent finding R438](../audits/reviews/Yin_R_A0438_v1.md#finding) | Full proof including Ore fractions, the smallest fields, ICC and direct power comparisons, and the implications under the two hypotheses. |

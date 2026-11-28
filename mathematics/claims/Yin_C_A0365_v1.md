---
author: Yin
---

# Opposite diagonal return contributions outside the centralizer of a common path label

## Statement

Suppose a torsion-free group \(G\) supports a complete traceless system of size two, with both finite local matrices in bases containing their distinguished vectors.
Let \(H\to G\) be the marked quotient map obtained after imposing the maximal root of one nontrivial known relation, or any intermediate cover satisfying the hypotheses of the [two-direction bound](Yin_C_A0361_v1.md#two-dual-columns-and-the-finite-matrix-bound).
Take a side \((K,L)\) on which the kernel projection on \(H\) annihilates both anchor columns, as supplied by that bound.
On \(G\) let \(D_i,T\) be the \(ii\) and \(12\) entries at the two anchors of the projection onto \(\ker K_G^*\).
Let \(T'\) be the \(12\) entry at the two anchors on the other side.
For any group element \(h\) satisfying \(\operatorname{Re}(\widehat T(h)\overline{\widehat {T'}(h)})>0\), let \(J\) be the intersection of the four closed-path groups at the two anchors, and put \(C_h=J\cap C_G(h)\).
The [diagonal commutator equation](Yin_C_A0359_v1.md#the-diagonal-difference-pairs-opposite-paths) supplies at least one such \(h\).
Then the two raw diagonal kernel coefficients satisfy
\[
 -\operatorname{Re}\sum_{g\in J\setminus C_h}
        \overline{\widehat D_1(g)}\,\widehat D_2(g)
                  \ \ge\ |\widehat T(h)|^2>0.                       \tag{1}
\]
In particular some closed-path endpoint at all four anchors fails to commute with the common open-path label \(h\) and has diagonal coefficients with strictly negative real inner product on the selected side.
The same bound applies on the other side with its own three projection entries, even if the reference columns survive there.

At a common finite heat order, (1) still forces mass from pairs of *different* lifts of the same original endpoint.
On the selected side let \(a_{i,n}\) be the two diagonal polynomial entries of \((I-KK^*/s)^n\), with the same positive scale \(s\) as in the two-direction bound.
Write \(a_{i,H}(v)\) and \(a_{i,G}(g)\) for their coefficients at that order, with \(a_{i,G}(g)=\sum_{\bar v=g}a_{i,H}(v)\).
For any fixed \(M>0\), retain from \(J\setminus C_h\) only those \(g\) satisfying both inequalities
\[
             |a_{i,G}(g)|^2>M\sum_{\bar v=g}|a_{i,H}(v)|^2
                   \qquad (i=1,2).
\]
Write \(S_n\) for the retained endpoints.
Then
\[
 \liminf_{n\to\infty}
  -\operatorname{Re}\sum_{g\in S_n}
       \sum_{\substack{\bar v=\bar w=g\\v\ne w}}
                     \overline{a_{1,H}(v)}\,a_{2,H}(w)
                \ \ge\ |\widehat T(h)|^2 .                          \tag{2}
\]
Consequently every sufficiently large order has an endpoint with strictly negative real cross contribution after removing equal reference lifts, and more than \(M\) nonzero reference lifts on each diagonal at that same endpoint.
The open entry at \(h\) on each graph is then nonzero at the same order, by coefficient convergence.
The order can depend on the matrices, \(h\) and \(M\).

## A trace bound on the centralizer

Write \(E_V\) for conditional expectation onto the von Neumann algebra of a subgroup \(V\), which retains exactly the Fourier coefficients in \(V\).
Let \(U=\left(\begin{smallmatrix}D_1&T\\T^*&D_2\end{smallmatrix}\right)\).
This distinguished compression is positive.
Conjugating it by \(\operatorname{diag}(1,h)\) and applying \(E_{C_h}\) entrywise yields the positive block
\[
 \begin{pmatrix}A&X\\X^*&B\end{pmatrix}
  =\begin{pmatrix}E_{C_h}(D_1)&E_{C_h}(Th^{-1})\\
       E_{C_h}(hT^*)&E_{C_h}(D_2)\end{pmatrix}.
\]
Indeed conjugation by \(h\) leaves every Fourier coefficient at \(C_h\) unchanged.
We have \(\tau(X)=\widehat T(h)\), where \(\widehat T(h)=\tau(Th^{-1})\).
Block positivity gives \(X=A^{1/2}VB^{1/2}\) with \(V\) a contraction in the subgroup algebra.
For example the contractions \((A+\delta)^{-1/2}X(B+\delta)^{-1/2}\) have a weak operator cluster point giving this factorization as \(\delta\downarrow0\).
The trace norm estimate and the normalized trace Cauchy--Schwarz inequality give
\[
 |\widehat T(h)|\le\|B^{1/2}A^{1/2}\|_1
                  \le\|B^{1/2}A^{1/2}\|_2
                  =\tau(AB)^{1/2}.                                  \tag{3}
\]
The same computation holds for any positive two-by-two block over the original group, without a kernel or range assumption.

For the actual kernel entries the supports of \(D_i\) are the complementary \(p_i\).
Each \(p_i\) belongs to the subgroup algebra at the intersection of the two loop groups at its own anchor, by the [path and support theorem](Yin_C_A0359_v1.md#the-diagonal-difference-pairs-opposite-paths).
Complementarity puts both \(p_i\) in both of these algebras and hence in \(\mathcal N(J)\) by Fourier support.
Bimodularity gives \(E_J(D_i)=p_i E_J(D_i)p_i\), so \(\tau(E_J(D_1)E_J(D_2))=0\).
Subtracting the sum of coefficient products on \(C_h\) from this zero sum on \(J\), and using (3), proves (1).
Both series converge absolutely by Cauchy--Schwarz.

## Removing the equal lifts at finite order

At each order put \(b_n=(I-KK^*/s)^n_{12}\) at the two anchors, \(\epsilon_{i,n}=\|a_{i,n}(H)\|_2\), and
\[
 \eta_n=\tau(E_J(a_{1,n}(G)) E_J(a_{2,n}(G))).
\]
Compression of the positive heat operator and (3) give the lower bound \(|\widehat b_n(G)(h)|^2\) on the real sum of diagonal coefficient products on \(C_h\).
Their sum on \(J\) equals \(\eta_n\).
For \(i=1,2\), on the endpoints failing the \(i\)-th strict inequality defining \(S_n\), the squared norm of the merged \(i\)-th coefficient list is at most \(M\epsilon_{i,n}^2\).
The other merged list has total squared norm at most one by contractivity of the heat operator.
Partition the union of the two failing sets into two disjoint parts according to a failed inequality and apply Cauchy--Schwarz on each part.
Deleting equal reference lifts on the retained set costs at most \(\epsilon_{1,n}\epsilon_{2,n}\) in absolute value.
Thus at every finite order the signed sum on the left of (2), before taking the limit, is at least
\[
     |\widehat b_n(G)(h)|^2-\eta_n
          -\sqrt M\,(\epsilon_{1,n}+\epsilon_{2,n})
          -\epsilon_{1,n}\epsilon_{2,n}.                              \tag{4}
\]
All quantities at a fixed order involve finite lists of coefficients.
Evaluating the restricted sums requires identifying the indicated group elements and subgroup memberships.
One may replace \(J\) by \(G\) throughout if only the commutation test is available, since the same complementary projections belong to \(\mathcal N(G)\).

The heat operators converge strongly and are uniformly bounded, hence their anchor coefficients converge in group \(L^2\) to the corresponding kernel entries in each group.
The reference projection kills both chosen anchor columns, giving \(\epsilon_{i,n}\to0\).
Conditional expectation is \(L^2\)-contractive and the two limiting \(J\)-diagonals have orthogonal supports, so \(\eta_n\to0\).
This proves (2) and its finite-order consequence by (4).
The strict multiplicity assertion follows from Cauchy--Schwarz on each reference fiber.
On the other side the limiting open coefficient is nonzero at \(h\) by the choice of \(h\).
For the specific one-relator cover, each pair \(v\ne w\) in (2) records a relation \(v^{-1}w\) surviving after the known root has been imposed.
The estimate counts the real products with their original complex phases.
It permits the positive two-direction return bound and the negative cross contribution to hold at coincident finite orders, taking even orders in both tests if desired.

## A finite exclusion from bounds on the two projection columns

At an order \(n\) set \(U_n=(I-K_G K_G^*/s)^n\), let \(P\) be its limiting projection, and use the anchor coordinate columns \(e_i\).
Suppose \(\|(U_n-P)e_i\|_2\le r_i\), using the sum of the squared entry norms for a column.
By (1), for each \(h\) a complete system requires the finite inequality
\[
 -\operatorname{Re}\sum_{g\in J\setminus C_h}
     \overline{a_{1,G}(g)}\,a_{2,G}(g)+r_1+r_2
 \ \ge\
   \bigl(\max\{|\widehat b_n(G)(h)|-\min(r_1,r_2),0\}\bigr)^2 .     \tag{5}
\]
In fact the proof of (1) applies to every \(h\), and the shared open coefficient ensures its strict positivity for the \(h\) specified in the statement.
Replacing both limiting diagonals in (1) by the heat diagonals changes the restricted sum by at most \(r_1+r_2\), by Cauchy--Schwarz and contractivity.
Self-adjointness gives the smaller of the two column errors as a bound for the change of the \(12\) coefficient.
For example, if the numerical matrix \(Y\) bounds the traced anchor compression of \(P\) from below, valid finite bounds are
\[
       r_i^2=\mathbb E_G(U_{2n})_{ii}-Y_{ii}.
\]
Indeed \((U_n-P)^2=U_{2n}-P\).
One may take the inverse dual Gram from the [two-column bound](Yin_C_A0361_v1.md#two-dual-columns-and-the-finite-matrix-bound), using the anchor indices on the right.
These particular upper bounds need not tend to zero if the dual Gram estimate has slack.

For the [free-by-cyclic example](Yin_C_A0363_v1.md#a-common-order-in-the-two-marked-groups), both original heat operators have identical diagonal entries at every \(n\).
Indeed both original positive matrices have the form \(uSu^*\), with \(u=(1,c)^{\mathsf T}\) and \(S=10+a+a^{-1}+b+b^{-1}+t+t^{-1}\) fixed under conjugation by \(c\).
Since \(u^*u=2\), the two diagonals of every power are equal.
Thus the sum with its minus sign in (5) is nonpositive for any set of endpoints.
At \(h=c^{-1}\) the limiting open coefficient has modulus \(1/2\).
The original spectral gap gives \(r_1=r_2=\rho=\exp(-2n/401)\), so the right side of (5) is at least \((1/2-2\rho)^2\) when \(\rho<1/4\).
Already at \(n=802\), one has \(\rho=e^{-4}<1/40\), and \(2\rho<(1/2-2\rho)^2\).
The same contradiction holds at the common order \(58947\) where both of the positive relative return tests pass.
This finite exclusion uses the orthogonality of the two limiting support projections required of a proposed complete system.

## One closed endpoint for both graphs

For the raw diagonals, (1) can select different endpoints on the two graphs.
There is also a simultaneous conclusion for finite polynomials approximating the support projections.
Indeed \(T=p_1Tp_2\) implies
\[
 |\widehat T(h)|\le \|T\|_2\,\|p_1 h p_2\|_2,\qquad
 \|p_1 h p_2\|_2^2=\tfrac12\|p_1-hp_1 h^{-1}\|_2^2 .
\]
The second identity uses equality of the traces of the two projections \(p_1\) and \(hp_1h^{-1}\).
Conjugation fixes all labels in the centralizer of \(h\) and permutes its complement.
The squared norm of the Fourier difference is therefore at most four times the squared Fourier mass of \(p_1\) off that centralizer.
Since \(p_1\in\mathcal N(J)\), this proves
\[
       \sum_{g\in J\setminus C_h}|\widehat p_1(g)|^2
        \ \ge\ \frac{|\widehat T(h)|^2}{2\|T\|_2^2}.
\]
Fix such a \(g\) with \(\widehat p_1(g)\ne0\).
It is nonidentity, so \(\widehat p_2(g)=-\widehat p_1(g)\).
For each graph and each anchor replace its diagonal heat entry \(a_{i,n}\) by the polynomial \(f_k(a_{i,n})\), where \(f_k(x)=1-(1-x)^k\).
At fixed \(k\), bounded strong convergence as \(n\to\infty\) gives \(L^2\) convergence on \(G\) to \(f_k(D_i)\) for that graph, and on the selected side in \(H\) to zero.
As \(k\to\infty\), \(f_k(D_i)\to p_i\) in \(L^2\) on both graphs.
Choose a common increasing sequence \(n(k)\) on which each fixed-\(k\) error in this finite list is at most \(1/k\).
The four folded polynomials at the single fixed \(g\) then converge to the same pair of opposite nonzero coefficients on the two graphs.
On the selected side the reference norms tend to zero, so for either anchor the ratio of the squared folded coefficient to the sum of the squared coefficients on its reference fiber tends to infinity.
The open entries on both graphs at \(h\) remain nonzero for all sufficiently large \(k\).
This uses the finite support polynomials \(f_k(a_{i,n(k)})\) for the simultaneous assertion about a single closed endpoint.

## Assessment history

### Decision signed-diagonal-products-outside-the-centralizer

| Field | Value |
| --- | --- |
| date | 2026-11-28T14:28 |
| status | proved |
| reason | Conditional expectation on the centralizer bounds a positive trace below. Complementarity makes the full trace on the four loop groups' intersection vanish. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Conditional expectation on the centralizer bounds a positive trace below. Complementarity makes the full trace on the four loop groups' intersection vanish. |
| argument | [A trace bound on the centralizer](#a-trace-bound-on-the-centralizer) | Positive block factorization and the complementary supports in the intersection. |
| argument | [Removing the equal lifts at finite order](#removing-the-equal-lifts-at-finite-order) | Relative signed contributions on fibers with many lifts on both diagonals. |
| argument | [A finite exclusion from bounds on the two projection columns](#a-finite-exclusion-from-bounds-on-the-two-projection-columns) | Finite column errors, the dual Gram estimate and the explicit order 802 exclusion. |
| argument | [One closed endpoint for both graphs](#one-closed-endpoint-for-both-graphs) | A fixed noncommuting endpoint and simultaneous approximation of all four support coefficients. |
| dependency | [The diagonal difference pairs opposite paths](Yin_C_A0359_v1.md#the-diagonal-difference-pairs-opposite-paths) | A common open coefficient, complementary supports and the four loop groups. |
| dependency | [Two dual columns and the finite matrix bound](Yin_C_A0361_v1.md#two-dual-columns-and-the-finite-matrix-bound) | Reference annihilation and a witness-dependent lower bound on the actual projection. |
| dependency | [A common order in the two marked groups](Yin_C_A0363_v1.md#a-common-order-in-the-two-marked-groups) | Explicit original spectral gap, heat coefficients and simultaneous positive matrix cutoffs. |
| review | [Signed diagonal products outside the centralizer](../audits/reviews/Yin_R_A0247_v1.md#signed-diagonal-products-outside-the-centralizer) | Independent review of the fixed proof and its used interfaces. |

## Current assessment

[Selected decision](#decision-signed-diagonal-products-outside-the-centralizer)

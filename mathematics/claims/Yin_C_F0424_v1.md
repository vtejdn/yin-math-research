---
author: Yin
---

# Strict expansion, algebraic flags and compatibility with reflected edge directions

<a id="statement"></a>
## A coefficient test for arbitrary drift

For square complex matrices \(A=(D,B_1,\ldots,B_g)\) of order \(q\), write \(A U=D U+\sum_j B_jU\).
We use strict expansion in the following sense,
\[
        A\mathbb C^q=\mathbb C^q,\qquad
              \dim A U>\dim U\quad(0<\dim U<q).                         \tag{1}
\]
The drift \(D\) can be singular or zero.
The following facts will be used for [matrix pencils](../tasks/Yin_T_F0013_v2.md#contract).

1. The transpose and adjoint tuples also satisfy (1).
   If some noise coefficient is nonzero, both \(\sum B_j^*B_j\) and \(\sum B_j B_j^*\) are positive definite.
   For any subspace \(E\) of \(q\)-by-\(d\) matrices and the left multiplication action we have \(\dim A E\ge\dim E\).
   Equality occurs precisely when \(E\) consists of all matrices with rows in one prescribed subspace of \(\mathbb C^{1\times d}\).
   Thus there is strict expansion on every nonzero proper \(E\) with no common nonzero right kernel.
2. Let \(A(w)\) have rational entries and suppose that at some fixed size and some fixed matrices \(X_j\),
\[
                  D(w)\otimes1+\sum_j B_j(w)\otimes X_j
\]
   is invertible over \(\mathbb C(w)\).
   There is a block upper triangularization by separate source and target bases over one fixed finite extension of \(\mathbb C(w)\), with square diagonal tuples satisfying (1) on every sheet outside finitely many base points.
   Active sets and the existence and signs of the forms below are fixed on each block.
   The forms may be chosen over that extension.
3. Take a compact family satisfying (1), with fixed \(q,g\ge1\) and **all** \(B_j\) active, meaning nonzero.
   For a sign pattern \(\sigma\in\{1,-1\}^g\) define
\[
 r(A,\sigma)=\min_{\|T\|_{\rm HS}^2+\|H\|_{\rm HS}^2=1}
   \left(\|D T-H D^{\mathsf T}\|_{\rm HS}^2+
          \sum_j\|B_j T-\sigma_j H B_j^{\mathsf T}\|_{\rm HS}^2\right).
\]
   Vanishing is equivalent to the existence of an invertible \(S\) with
\[
               (S D)^{\mathsf T}=\tau S D,\qquad
               (S B_j)^{\mathsf T}=\tau\sigma_j S B_j,\qquad
                                         \tau\in\{1,-1\}.              \tag{2}
\]
   In this case \(S\) is unique up to scalar and \(\tau\) is unique.
   Consider any coefficients from the compact family at sizes \(n\to\infty\), numbers \(|\rho_{il,j}|\le1,\ \rho_{li,j}=\bar\rho_{il,j}\) for \(i\ne l\), and uniformly bounded pairs of site matrices \(T_i,H_i\) with \(\liminf n^{-1}\sum_i\|H_i\|_{\rm HS}^2>0\).
   Suppose
\[
 \begin{split}
  &\frac1n\sum_i\|D T_i-H_i D^{\mathsf T}\|_{\rm HS}^2\\
  &+\frac1{n^2}\sum_{i\ne l,j}
     \left(\|B_j T_l-\bar\rho_{il,j}H_i B_j^{\mathsf T}\|_{\rm HS}^2+
                   (1-|\rho_{il,j}|^2)\|H_i B_j^{\mathsf T}\|_{\rm HS}^2\right)
                                                        \longrightarrow0 .
 \end{split}                                                           \tag{3}
\]
   Then with the [physical phase distance](Yin_C_F0406_v3.md#statement)
\[
    d_n(\sigma)=\min_{|\lambda_i|=1}
        \frac1{n^2}\sum_{i\ne l,j}
                  (1-\Re(\sigma_j\bar\lambda_i\lambda_l\rho_{il,j}))
\]
   one has
\[
                         \min_\sigma(d_n(\sigma)+r(A,\sigma))\to0 .       \tag{4}
\]
   In particular a fixed positive lower bound for this minimum gives a fixed positive lower bound for the left side of (3) for large \(n\) with the indicated uniform bounds and mean lower bound.

<a id="pairs"></a>
## Pairs of maps

For (1), duality follows by annihilators as in [the affine argument](Yin_C_F0385_v12.md#low).
Indeed if a nonzero proper subspace has transpose image span no larger than itself, the annihilator of the span maps into the annihilator of the subspace.
This contradicts (1), also if the span is zero.
A nonzero common kernel vector for the original tuple is impossible, giving the full transpose image.
Conjugation gives the adjoint case.
A vector killed by all the noise coefficients generates a line mapped into at most a line, impossible for \(q>1\).
Apply this also to the adjoint and use nonvanishing of noise for \(q=1\).
Compactness makes the resulting joint margins uniform.

The same linear dimension arguments work over any algebraically closed extension of the field for the transpose operation.
If \(A_p U=V A'_p\) for two tuples satisfying (1) of the same size and all their corresponding coefficients including drift, either both maps \(U,V\) vanish or both are invertible.
Indeed the image of \(U\) maps under \(A\) into that of \(V\), and the kernel of \(U\) maps under \(A'\) into that of \(V\).
Comparing both dimensions gives equality for both, so \(U\) has rank zero or full.
When the tuples coincide the maps in such a pair are the same scalar times identity, by subtracting an eigenvalue of \(U\) from both.
Two invertible pairs for the same two tuples thus differ by a common scalar, by composing with the inverse pair.

Apply this to a nonzero solution \((T,H)\) in the definition of \(r\) with value zero, using the signed transpose tuple as \(A'\).
Transposition gives another solution \((H^{\mathsf T},T^{\mathsf T})\).
Hence this pair equals \(\tau(T,H)\) with \(\tau^2=1\).
Putting \(S=H^{-1}\) gives (2), and conversely \(H=S^{-1}, T=\tau H^{\mathsf T}\) give a solution before common normalization.
This proves the equivalence and uniqueness.

<a id="amplification"></a>
## Amplifying a strictly expanding tuple

Prove the dimension statement by induction on the column count \(d\), starting with (1).
Project \(E\) and \(A E\) to their first column, obtaining \(U\) and \(A U\), respectively.
If \(F\) is the kernel part of \(E\) on the remaining \(d-1\) columns, the corresponding kernel part of \(A E\) contains \(A F\).
Thus
\[
         \dim A E\ge\dim A U+\dim A F\ge \dim U+\dim F=\dim E .
\]
In equality, \(U=0\) or \(U=\mathbb C^q\), \(F\) has the claimed form by induction, and the kernel part of \(A E\) equals \(A F\).
In particular \(A F=F\), since the coefficient images span the target.
If \(U=0\) this proves the claim.
Otherwise change coordinates on the last \(d-1\) columns so that \(F\) consists of arbitrary vectors in some columns and zeros elsewhere.
Modulo those free columns \(E\) and \(A E\) are graphs over the first column.
In each other constrained column their two linear maps \(U',V'\) satisfy \(A_p U'=V' A_p\) for every coefficient.
Both are the same scalar times identity by the pair argument.
This proves the asserted description after returning to the original columns.
The converse follows from the full image condition, by a basis change on the columns.

In particular, uniformly over compact sets of tuples as in (1) and proper nonzero \(h\)-planes \(E\) in the matrix space satisfying
\[
                \inf_{\|v\|=1}\sum_{Y\in\mathcal B_E}\|Yv\|^2
                                           \ge c>0
\]
for an orthonormal basis \(\mathcal B_E\), the \((h+1)\)-st decreasing eigenvalue of
\(\sum_p\mathcal A_p\pi_E\mathcal A_p^*\) is bounded below positively.
Here \(\mathcal A_p\) denotes left multiplication by \(A_p\).
Indeed the image of the positive sum is the span of all the images of the plane.
The plane condition defines a closed set and the ordered eigenvalues are continuous.

<a id="flag"></a>
## Testing strict expansion on finitely many sheets

Work first over an algebraic closure \(\mathbb F\) of \(\mathbb C(w)\).
The invertible evaluation \(P=\sum_p A_p\otimes X_p\), with \(X_0=1_b\) and \(A_0=D\), implies \(\dim A U\ge \dim U\) by applying \(P\) to \(U\otimes\mathbb F^b\) over this field.
A nonzero proper space of equality gives two bases beginning with \(U,A U\) and a block upper triangular form.
The fixed evaluation remains invertible on both diagonal blocks.
Repeat to obtain the claimed diagonal tuples satisfying (1) over the algebraic closure.
All basis entries are contained in a common finite extension.

For each diagonal tuple, still denoted by \(A\), use the corresponding invertible evaluation \(P\).
Form the list of matrices
\[
                 P^{-1}(A_p\otimes E_{ab'})
           \qquad (0\le p\le g,\ 1\le a,b'\le b)
\]
using every matrix unit even for \(p=0\).
It is irreducible.
Indeed for a nonzero invariant subspace \(V\) let \(U\) be the span of the channel columns of its vectors expressed in the \(b\) site coordinates.
Then \(V\subset U\otimes\mathbb F^b\) and \(P V\supset A U\otimes\mathbb F^b\) by the matrix units.
Hence \(\dim A U\le\dim U\), so \(U\) and then \(V\) must be full.
Conversely in any specialization preserving invertibility, a proper nonzero space of equality for \(A\) makes \(U\otimes\mathbb F^b\) invariant under that list, since \(P(U\otimes\mathbb F^b)=A U\otimes\mathbb F^b\).
A strict dimension decrease is excluded by invertibility.

As in the [word-basis argument](Yin_C_F0423_v1.md#flag), irreducibility over the algebraically closed field gives a list of words forming a basis of the full matrix algebra by the density theorem cited there.
Excluding zeros and poles of the corresponding determinants and of the required invertibilities ensures irreducibility after specialization.
Only finitely many base points need be removed, by the [finite-extension zero test](Yin_C_F0423_v1.md#curve).
This proves strict expansion on every remaining sheet.
For activity exclude exceptional zeros and poles of the nonzero entries.
For each sign pattern use the linear system in the pair \((T,H)\) in part 3, dropping inactive letters.
Its dimension is zero or one by the pair argument, also over the algebraic closure.
Pivots over the extension give a solution there when one exists, and \(S\) and the transpose sign are obtained by the same identities as above.
Exclude exceptions to the ranks and invertibilities, again a finite set.
A block without active letters is scalar with nonzero drift and the same conclusion holds with empty pattern.

<a id="triangles"></a>
## Three sites determine a sign and synchronize the colors

Work along an arbitrary subsequence in (3), passing further so the tuple converges in the compact family.
Call a site good if its first summand is \(o(1)\) and it has, in both orders, all the second summands \(o(1)\) to every other site except \(o(n)\) exceptions.
One can use deterministic vanishing bounds common to the good sites and their good edges by Markov's inequality with sufficiently slowly decreasing thresholds.
All but \(o(n)\) sites are good.
An edge here is good when the bounds hold in both orders and every color.

Set \(u_{il,j}=\bar\rho_{il,j}/|\rho_{il,j}|\), taking value one at zero.
These phases satisfy \(u_{li,j}=\bar u_{il,j}\).
On every good edge
\[
                 B_j T_l=u_{il,j} H_i B_j^{\mathsf T}+o(1),             \tag{5}
\]
since \((1-|\rho|)^2\le1-|\rho|^2\).
Choose a good reference site \(r\) with \(\|H_r\|_{\rm HS}\) bounded away from zero by the mean lower bound, and a triangle of good edges with other good vertices \(a,b\).
Along a further subsequence let \(T_r,H_r\to T,H\).
Composing the relations on the three edges gives
\[
        B_j T_r
           = u_{ar,j}\bar u_{ab,j}u_{rb,j} H_r B_j^{\mathsf T}+o(1).
\]
Indeed the first two phases compare \(B_j T_r\) with \(B_j T_b\) through \(H_a B_j^{\mathsf T}\).
Reversing \(a,b\) gives the conjugate phase product.
Pass to limits of the finitely many products.
Together with \(D T=H D^{\mathsf T}\) for the limiting tuple, the first orientation gives a pair between two tuples satisfying (1), with nonzero \(H\).
Thus \(T,H\) are invertible.
Each \(H B_j^{\mathsf T}\) is nonzero, so the two orientations force the same product limit, a sign \(\sigma_j\).
This yields \(r(A,\sigma)\to0\) for the original tuples along this subsequence by common normalization of \(T,H\).

For every other good site \(l\) choose a common good neighbor \(a\) of \(r,l\).
Then (5) in the two orientations gives
\[
       B_j T_l=v_j B_j T_r+o(1),\qquad
       H_l B_j^{\mathsf T}=v_j H_r B_j^{\mathsf T}+o(1),
                        \qquad v_j=u_{al,j}\bar u_{ar,j}.
\]
The phases in these two equations agree by reflection.
We claim that there are unit scalars \(\lambda_l\) with
\[
                   (T_l,H_l)=\lambda_l(T_r,H_r)+o(1)                  \tag{6}
\]
uniformly over the good sites, with \(\lambda_r=1\).
Otherwise take limits for a sequence violating this with distance bounded below, denoting the other pair limit by \(T',H'\).
Write \(X=T'T^{-1},\ Y=H'H^{-1}\) and use the limiting phases \(v_j\).
The two identities and the drift comparisons give
\[
                    B_j X=v_j B_j=Y B_j,\qquad D X=Y D .
\]
For the equality on the right use \(B_j T=\sigma_j H B_j^{\mathsf T}\).
The pair argument yields \(X=Y\) scalar, and any active color forces the scalar to be a unit.
This contradicts the lower bound and proves (6).

Now all but \(o(n^2)\) ordered pairs are good edges between good sites.
On those pairs use the original errors in (3), (6) and the limiting reference identities.
The norms of \(H_r B_j^{\mathsf T}\) are bounded below positively, so
\[
                    \rho_{il,j}=\sigma_j\lambda_i\bar\lambda_l+o(1).
\]
Extend the phases arbitrarily on the other sites.
This proves \(d_n(\sigma)\to0\) on the same subsequence.
The subsequence criterion gives (4), and the uniform formulation follows by taking a violating sequence if necessary.

## Current assessment

[Selected decision](#decision-expansion-reviewed)

## Assessment history

### Decision expansion-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T18:35 |
| status | open |
| reason | Strict dimension inequalities give scalar endomorphisms, an amplified expansion margin and a certificate after specialization. Two orientations of one triangle select the signed transpose. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Strict tuples](#statement) | Amplification, specialization and deterministic phase identification for arbitrary drift. |
| argument | [Pairs](#pairs) | Full proof beginning with duality, scalar endomorphisms and transpose signs. |
| support | [Amplification](#amplification) | Equality spaces and uniform strict margin on capped planes. |
| support | [Specialization](#flag) | Two-sided flag and certificate from one fixed evaluation. |
| support | [Triangles](#triangles) | Orientations, comparison of maps at different sites and physical phases. |
| dependency | [Pencils](../tasks/Yin_T_F0013_v2.md#contract) | Affine coefficient convention. |
| dependency | [Phase distance](Yin_C_F0406_v3.md#statement) | Input sign convention. |
| support | [Duality](Yin_C_F0385_v12.md#low) | Dimension argument also given here. |
| dependency | [Density](Yin_C_F0423_v1.md#flag) | Full word algebra over the algebraic closure from a simple module. |
| dependency | [Field zeros](Yin_C_F0423_v1.md#curve) | Nonzero determinants specialize away from finitely many points. |

### Decision expansion-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T18:40 |
| status | proved |
| reason | The two-sided dimension condition supplies all the required margins and the scalar endomorphism property. Independent inspection verifies the specialization and both orientations of the triangle argument. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Strict tuples](#statement) | Amplification, specialization and deterministic phase identification for arbitrary drift. |
| argument | [Pairs](#pairs) | Full proof beginning with duality, scalar endomorphisms and transpose signs. |
| support | [Amplification](#amplification) | Equality spaces and uniform strict margin on capped planes. |
| support | [Specialization](#flag) | Two-sided flag and certificate from one fixed evaluation. |
| support | [Triangles](#triangles) | Orientations, comparison of maps at different sites and physical phases. |
| dependency | [Pencils](../tasks/Yin_T_F0013_v2.md#contract) | Affine coefficient convention. |
| dependency | [Phase distance](Yin_C_F0406_v3.md#statement) | Input sign convention. |
| support | [Duality](Yin_C_F0385_v12.md#low) | Dimension argument also given here. |
| dependency | [Density](Yin_C_F0423_v1.md#flag) | Full word algebra over the algebraic closure from a simple module. |
| dependency | [Field zeros](Yin_C_F0423_v1.md#curve) | Nonzero determinants specialize away from finitely many points. |
| review | [Independent review](../audits/reviews/Yin_R_F0428_v1.md#finding) | All three deterministic assertions, allowing singular and zero drift and a minimizing sign pattern depending on size. |

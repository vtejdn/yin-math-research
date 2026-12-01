---
author: Yin
---

# Full three-term changes and an index-two recovery criterion

## Statement

Retain the original finite-rank equation over a torsion-free group \(G\), with arbitrary finite rank on \(h\ne e\) and total external complex rank at most three.
Suppose all nonzero external terms have the same label \(g\notin H=\langle h\rangle\).
Put
\[
 B=\mathbb C(h),\qquad C=C_g=B\cap gBg^{-1},\qquad
 \sigma(c)=g^{-1}cg,\qquad K=\langle h,g\rangle.
\]
Assume an actual character \(\chi:K\to\mathbb Z\) with \(\chi(h)=0\), \(\chi(g)\ne0\).
The original binomial-unit assumptions of [C193 v2](../claims/Yin_C_A0193_v2.md#statement) hold here by the [character argument in C193 v1](../claims/Yin_C_A0193_v1.md#rotation-of-a-binomial).
No regular scalar injectivity assumption on \(\mathbb CK\) or \(\mathbb C\langle h,ghg^{-1}\rangle\) is imposed.

If either
\[
                      [B:C]\le2
                \quad\text{or}\quad [B:\sigma(C)]\le2,      \tag{1}
\]
the original detected element belongs to \(D_G\).
In particular, when
\[
 H\cap gHg^{-1}=\langle h^m\rangle,\qquad
 h^m=gh^ng^{-1},\qquad m>0,\quad n\ne0,
\]
condition (1) is \(\min(m,|n|)\le2\).
The cases with index one already have the stronger ascending-group coverage of C193 v6.
For the genuine index-two cases this proof uses the full three-term coefficient freedom.
The test \(m=2,|n|=3\) needs no additional character assumption: the actual commensuration ratio supplies it, as in C193 v6.

More precisely, under a hypothetical nonmember the proof identifies two intrinsic relation lines on each endpoint side.
The dimensions of the coefficient spans of their generators over the actual allowed fields completely decide whether a legal \(\operatorname{GL}_3(C)\) change can discard an external term or create a pairwise endpoint-plane intersection.
This is a criterion for that intersection mechanism, not a criterion for nonmembership in \(D_G\).
The two endpoint triples and all three simultaneous nonunit-difference conditions remain in the derivation.

## Argument

### One common normalization from the actual simultaneous bases

Assume for contradiction that \(u\notin D_G\).
Fewer than three nonzero external terms already give recovery by C193 v1.
Thus there are exactly three pairs \((l_i,r_i)\), all labelled by \(g\), and the right planes
\[
              E_i=l_i(B+gB)
\]
and the left planes
\[
              F_i=(B+Bg)r_i
\]
are each pairwise complementary in a four-dimensional total space over \(B\), on their indicated sides.
These are the two necessary endpoint configurations of C193 v2.

Choose the original simultaneous bases by projecting an ordered right \(B\)-basis \(w_3,z_3\) of \(E_3\) onto \(E_1\oplus E_2\):
\[
 w_3=w_1+w_2,\qquad z_3=z_1+z_2,\qquad
 w_i=l_i d_i,\quad z_i=l_i n_i,\quad f_i=d_i^{-1}n_i.       \tag{2}
\]
Each \((d_i,n_i)\) is a right \(B\)-basis of \(B+gB\), and every \(d_i\) is an actual affiliated unit.
Write
\[
 [d_i,n_i]=[1,g]Q_i,\qquad
 Q_i=\begin{pmatrix}a_i&c_i\\b_i&e_i\end{pmatrix}
                              \in\operatorname{GL}_2(B).   \tag{3}
\]
The fractions \(f_i\) lie outside \(B\), and all three differences \(f_i-f_j\) are nonunits, possibly zero.
This is the actual simultaneous construction of C193 v2, not a choice of unrelated binomial fractions.

For each pair \(1,i\), \(i=2,3\), apply the character matrix argument of [C193 v6](../claims/Yin_C_A0193_v6.md#two-simultaneous-fractions-at-the-same-label).
The nonunit difference forces the constant coefficient rows of \(Q_1,Q_i\) to be proportional, and separately forces their \(g\)-coefficient rows to be proportional.
Thus there are unique \(\alpha_i,\beta_i\in B^\times\), with \(\alpha_1=\beta_1=1\), such that
\[
                    Q_i=\operatorname{diag}(\alpha_i,\beta_i)Q_1
                         \qquad(i=1,2,3).                 \tag{4}
\]
The same \(Q_1\) works for all three terms.
No independent change of the bases in (2) has been made.

Put \(\eta_i=g\beta_i g^{-1}\), so \(\eta_1=1\).
The remaining pair \(2,3\), as well as the two pairs with \(1\), retains its exact obstruction:
\[
 \eta_j\eta_i^{-1}-\alpha_j\alpha_i^{-1}
                       \quad\hbox{is a nonunit}
                       \qquad(1\le i<j\le3).              \tag{5}
\]
Indeed the common normalization gives
\(Q_j=\operatorname{diag}(\alpha_j\alpha_i^{-1},
\beta_j\beta_i^{-1})Q_i\); the ordered Schur step in C193 v6 has precisely the scalar in (5), followed by multiplication by \(g\).
No zero-or-unit assertion is made for those scalars in the remaining general range.

### What the original coordinates force on the first factors

The two vector equalities in (2) give
\[
             l_1[d_1,n_1]+l_2[d_2,n_2]-l_3[d_3,n_3]=0.
\]
Insert (3)--(4) and multiply the row on the right by the actual \(Q_1^{-1}\).
The result is the pair of exact identities
\[
 \begin{split}
 l_1+l_2\alpha_2-l_3\alpha_3&=0,\\
 l_1g+l_2g\beta_2-l_3g\beta_3&=0.
 \end{split}                                               \tag{6}
\]
Multiplying the second equality on the right by \(g^{-1}\) also gives
\[
                 l_1+l_2\eta_2-l_3\eta_3=0.
\]
In particular the two nonunit differences with index \(1\) satisfy the actual coupling
\[
             l_2(\eta_2-\alpha_2)
                        =l_3(\eta_3-\alpha_3).             \tag{7}
\]
This coupling and the third scalar in (5) are retained; they are not replaced by a formal choice of three coefficients.

Define the right \(B\)-spaces
\[
 E_0=\sum_i l_iB,\qquad E_1^\circ=\sum_i l_i gB.
\]
Each identity in (6) is a nontrivial relation over \(B\), with every coefficient nonzero.
Thus both spaces have dimension at most two.
Their sum is the four-dimensional total endpoint space, so in fact
\[
 E=E_0\oplus E_1^\circ,\qquad
                    \dim_B E_0=\dim_B E_1^\circ=2.        \tag{8}
\]
This decomposition is an additional consequence of the actual character and the three nonunit differences.
It is not supplied by an arbitrary triple of complementary planes.

Let \(\ell=(l_1,l_2,l_3)\) and \(\ell_g=(l_1g,l_2g,l_3g)\), viewed as maps from \(B^3\) into the respective spaces in (8).
Their one-dimensional right kernels have the generators
\[
             a=\begin{pmatrix}1\\\alpha_2\\-\alpha_3\end{pmatrix},
       \qquad b=\begin{pmatrix}1\\\beta_2\\-\beta_3\end{pmatrix}.
                                                               \tag{9}
\]
The word “kernel” here concerns these finite \(B\)-linear maps of coefficient spaces, not a regular Hilbert-space kernel.

### The full three-term action on these relations

For any \(M\in\operatorname{GL}_3(C)\), the actual permitted change is
\[
             \ell'=\ell M,\qquad
             r'=\sigma(M)^{-1}r,\qquad
             r=(r_1,r_2,r_3)^{\mathsf T}.                 \tag{10}
\]
The original complex tensor error is a finite sum of \(h\)-boundaries by [C193 v6](../claims/Yin_C_A0193_v6.md#the-allowed-coefficient-orbit-and-the-nonmembership-constraints).
Common outer denominator clearing preserves the detected element and the external complex rank bound three.

Since \(c g=g\sigma(c)\), the shifted first row is
\[
                         \ell_g'=\ell_g\sigma(M).
\]
Both spaces in (8) are preserved, and the transformed kernel lines are therefore
\[
             a'=M^{-1}a,\qquad
             b'=\sigma(M)^{-1}b.                           \tag{11}
\]
These formulas use all three terms and allow the third plane to move.
They do not reduce to the fixed-third-plane fractional linear action in C193 v7.
Multiplication of all first factors by the same outer affiliated unit during bounded denominator restoration leaves both coefficient kernel lines unchanged.
The analogous common right multiplication of the second factors likewise leaves their adjoint coefficient kernel lines unchanged.

For a nonzero vector \(t=(t_1,t_2,t_3)^{\mathsf T}\in B^3\) and a subfield \(F\subset B\), write
\[
              d_F(t)=\dim_F\operatorname{span}_F\{t_1,t_2,t_3\}.
\]
This number depends only on the right \(B\)-line generated by \(t\), because multiplication of all coordinates by a nonzero element of the commutative field \(B\) is \(F\)-linear and invertible.
Equation (11) preserves
\[
                         d_C(a),\qquad d_{\sigma(C)}(b).  \tag{12}
\]
These are invariants of the complete legal three-term orbit on the first endpoint side.

### Exactly when that orbit produces a first-plane intersection

Suppose \(d_C(a)\le2\).
There is a nonzero row \(c\in C^{1\times3}\) with \(ca=0\).
Extend \(c\) to a basis of \(C^{1\times3}\), and choose \(M^{-1}\in\operatorname{GL}_3(C)\) with last row \(c\).
Then \(a'=M^{-1}a\) has last coordinate zero.
It is a nonzero relation between the first two transformed unshifted factors:
\[
                         l_1'a_1'+l_2'a_2'=0.             \tag{13}
\]
If one of these factors is zero, the corresponding external simple tensor disappears, and the two-rank recovery theorem applies.
Otherwise both relation coefficients are nonzero units of \(B\), and (13) gives
\[
                          l_1'B=l_2'B\ne0.
\]
The two transformed endpoint planes have a nonzero intersection in \(E_0\).
The necessary disjointness theorem of C193 v2 then contradicts \(u\notin D_G\).

If \(d_{\sigma(C)}(b)\le2\), use the same construction over the field \(\sigma(C)\).
The map \(\sigma:C\to\sigma(C)\) is onto that field, so the chosen invertible matrix lifts to an allowed \(M\) in (10).
The resulting relation between \(l_1'g,l_2'g\) either discards a term or gives a nonzero endpoint-plane intersection in \(E_1^\circ\).
The same original-witness recovery follows.

Conversely, suppose a change (10) produces an intersection of two nonzero first endpoint planes.
Each plane is the direct sum of its unshifted line in \(E_0\) and its shifted line in \(E_1^\circ\).
By the direct decomposition (8), a nonzero intersection vector has a nonzero component that is common to the corresponding two unshifted lines or the corresponding two shifted lines.
There is consequently a nonzero relation supported on those two coordinates of \(\ell'\) or of \(\ell_g'\).
The corresponding generator \(a'\) or \(b'\) has the third coordinate zero.
By (11), some nonzero row over \(C\) annihilates \(a\), or some nonzero row over \(\sigma(C)\) annihilates \(b\).
Thus at least one of the numbers in (12) is at most two.
A vanishing transformed first factor gives the same conclusion immediately from its coordinate kernel vector.

Therefore a legal change can discard a first factor or produce a first-plane intersection if and only if
\[
                       d_C(a)\le2
                  \quad\hbox{or}\quad d_{\sigma(C)}(b)\le2. \tag{14}
\]
When both numbers equal three, every legal three-term change preserves pairwise disjointness on this side.
This last statement concerns this intersection procedure only; it is not evidence that the detected element is outside \(D_G\).

### The second endpoint side is retained by the adjoint transformation

The preceding argument has an exact counterpart for the second factors.
On the complex tensor product use the conjugate-linear map
\[
                      J(x\otimes y)=y^*\otimes x^*.
\]
It sends \(\delta u\) to \(-\delta(u^*)\) and sends
\(\Psi_g(l_i,r_i)\) to \(-\Psi_{g^{-1}}(r_i^*,l_i^*)\).
Thus the original tensor equation yields a three-term equation for \(u^*\), with repeated label \(g^{-1}\), first factors \(r_i^*\), and subgroup label \(h^{-1}\).
The subgroup field is still \(B\).
Terms at \(h^{-1}\) can be written as terms at \(h\), with no imposed bound on that subgroup rank.
The division closure is closed under adjoints, so \(u\notin D_G\) implies \(u^*\notin D_G\).

The character has nonzero value at \(g^{-1}\), and the inverse-label binomial hypotheses follow from
\[
 B+g^{-1}B=g^{-1}(B+gB),\qquad
 B+Bg^{-1}=(B+Bg)g^{-1}.
\]
The actual conjugation field is
\[
 C_{g^{-1}}=B\cap g^{-1}Bg=\sigma(C),
\]
and conjugation by \(g\) maps it back to \(C\).
Applying the already proved common normalization to this adjoint witness shows that
\[
       \sum_i r_i^*B
       \quad\hbox{and}\quad
       \sum_i r_i^*g^{-1}B
\]
are complementary right \(B\)-spaces of dimension two.
Let \(c,d\in B^3\setminus\{0\}\) generate the respective coefficient kernel lines.
They retain the full simultaneous fraction conditions for the adjoint witness, just as (5)--(7) do on the first side.

Under (10), the adjoint row \((r_1^*,r_2^*,r_3^*)\) is multiplied on the right by
\[
                         N=(\sigma(M)^{-1})^*,
\]
where the matrix adjoint includes transposition.
The fields \(C,\sigma(C)\) are closed under adjoints.
As \(M\) ranges over \(\operatorname{GL}_3(C)\), \(N\) ranges over all of \(\operatorname{GL}_3(\sigma(C))\).
Hence the second-side counterpart of (14) is
\[
                 d_{\sigma(C)}(c)\le2
                       \quad\hbox{or}\quad d_C(d)\le2.     \tag{15}
\]
The adjoints of the original left planes are exactly
\(F_i^*=r_i^*(B+g^{-1}B)\), so (15) detects an actual original second-plane intersection or a vanished second factor.
The transformation remains coupled to the first side through (10); no independent choices of the two endpoint changes have been assumed.

Together, (14)--(15) give the announced exact criterion for a legal full three-term change to discard a term or create a pairwise intersection on either side.
If all four coefficient-span dimensions are three, no finite composition of legal \(\operatorname{GL}_3(C)\) changes produces that outcome, since each composition is another matrix in the same group.
The original nonunit-difference constraints still impose further conditions; no example realizing all of them outside \(D_G\) has been constructed.

### The index-two consequence and a concrete basis choice

If \([B:C]\le2\), any three coordinates of \(a\) are dependent over \(C\), so (14) proves recovery.
If \([B:\sigma(C)]\le2\), the same applies to \(b\).
This proves (1), without using the second-side test as an additional hypothesis.

For the actual nontrivial intersection, [C193 v5](../claims/Yin_C_A0193_v5.md#the-actual-coefficient-field) gives
\[
      C=\mathbb C(h^m),\qquad
      \sigma(C)=\mathbb C(h^n),\qquad
      [B:C]=m,\quad[B:\sigma(C)]=|n|.
\]
Thus \(\min(m,|n|)\le2\) is sufficient.
The passage from these indices to recovery does not identify
\(\langle h,ghg^{-1}\rangle\) with the group having only the one displayed power relation.
Additional mixed relations in the actual group are allowed throughout.

For \(m=2\), the required move is directly accessible from the actual normalized coefficients.
Write their unique central-field expansions as
\[
            \alpha_2=A_2+hB_2,\qquad
            \alpha_3=A_3+hB_3,\qquad A_i,B_i\in C.
\]
If \((B_2,B_3)\ne(0,0)\), the nonzero row
\[
                   (B_2A_3-B_3A_2,\ B_3,\ B_2)
\]
annihilates \(a=(1,\alpha_2,-\alpha_3)^{\mathsf T}\).
If both \(B_i\) vanish, the row \((-\alpha_2,1,0)\) does so instead.
Extending that row to the last row of \(M^{-1}\) gives the legal original-witness move in (13).
This is a finite field calculation on the actual simultaneous coefficients, not a search through an abstract plane model.

In particular, for minimal indices \(m=2,|n|=3\), the commensuration ratio \(m/n\) has a nonzero prime valuation.
The resulting actual character on \(K\) is precisely the one established in C193 v6.
The proof therefore removes \(P_0(L)\) for every original all-three-same-label witness in this range.
It does not assert rational recovery when only two of the three labels equal \(g\): the common normalization of all three \(Q_i\) is essential in (6).

### Remaining obstruction and allocation consequence

The full three-term action is substantially stronger than the fixed-third-plane action in C193 v7.
In the index-two range it yields a new explicit recovery step, so the earlier cross-ratio obstruction does not stop that investigation.
No new named group class is claimed, and the full A0003 contract remains open.

For an unresolved all-three-same-label witness with a nontrivial cyclic intersection, both indices must now be at least three, and all four coefficient-span dimensions in (12) and (15) must equal three.
Those are precise necessary conditions under the actual character, alongside the simultaneous nonunit differences and the couplings such as (7).
Within that residual configuration the entire legal three-term coefficient orbit cannot create the endpoint intersections used here.
A further argument must exploit the nonunit scalar constraints, change the witness beyond these coefficient transformations, or use another original-group property.
This is a concrete boundary for this mechanism, not a failure of rationality or an exhibited nonmember.

## Assessment history

### Decision candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T20:13 |
| status | open |
| reason | The original-witness index-two recovery and the exact full three-term orbit criterion await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All-three-same-label recovery with an actual character and either field index at most two, and the precise four-invariant orbit criterion. |
| argument | [Argument](#argument) | Whole simultaneous normalization, endpoint decomposition, coupled matrix action, adjoint-side transfer and original-witness recovery, with all residual constraints retained. |

### Decision reviewed-three-term-recovery

| Field | Value |
| --- | --- |
| date | 2026-12-01T20:39 |
| status | proved |
| reason | Independent review verifies the full coupled three-term mechanism criterion and index-two recovery for the original witnesses with all three external labels equal and the stated actual character. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Entire four-invariant mechanism criterion and original-witness recovery when either cyclic field index is at most two. |
| argument | [Argument](#argument) | Complete simultaneous normalization, endpoint decomposition, coupled and adjoint actions, explicit index-two construction and residual limits. |
| review | [Independent whole-argument finding](../audits/reviews/Yin_R_A0268_v1.md#three-term-mechanism-and-index-two-recovery) | Whole statement and argument with all original rank, actual-character, field and same-label hypotheses retained. |

## Current assessment

[Selected decision](#decision-reviewed-three-term-recovery)

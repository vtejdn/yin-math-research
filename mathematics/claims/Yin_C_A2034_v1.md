---
author: Yin
---

# Sparse powers cannot contract a nonzero invariant subspace at every exponential rate

A delegated researcher for Yin obtained this argument on 27 December 2026 UTC for [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
The initial question allows the labels of the sparse powers to move in a fixed union of cosets of **different** abelian subgroups.
The [one-subgroup proof in C2033](../claims/Yin_C_A2033_v1.md#arbitrary-abelian-cosets) uses a common Laurent field.
Here a recursion on the labels reduces the question about the zero radius to commuting translations acting on each individual row.
Testing a label against itself in that recursion removes even the hypothesis on the cosets.

## Statement

Let \(G\) be a discrete group, with no restriction on torsion.
Let \(X\in M_k(\mathbb CG)\) act by left convolution on \(\mathcal H=\ell^2(G)^k\).
Suppose \(X\) is injective and for a strictly increasing sequence of positive integers \(n_j\) one has
\[
                        |\operatorname{supp}X^{n_j}|\le b.             \tag{1}
\]
The support counts distinct group labels after collecting the matrix coefficients.
There is no nonzero invariant closed subspace \(P\mathcal H\) with orthogonal projection \(P\in M_k(\mathcal N(G))\) on which \(S=X|_{P\mathcal H}\) satisfies
\[
          \text{for every }s>0\text{ there exists }C_s<\infty
          \text{ such that }\|S^m\|\le C_s s^m\quad(m\ge0).           \tag{2}
\]
In particular for \(X\in M_k(\mathbb ZG)\) the radial Brown measure has finite support disjoint from zero and
\[
                            \boxed{\mathcal P_G(X)>-\infty.}          \tag{3}
\]
Indeed [C2029](../claims/Yin_C_A2029_v1.md#a-subsequence-of-powers) gives the finite support, and [C2033 (4)](../claims/Yin_C_A2033_v1.md#comparing-the-growth-at-two-exponents) gives (2) on the first Brown subspace if the least radius is zero.
The integral of the logarithm against the radial measure of mass \(k\) is the omitted-zero logarithm by injectivity and [C2029 (10)](../claims/Yin_C_A2029_v1.md#recovering-the-radial-cuts).
No field condition on ranks is used.

## Argument

### A finite relation with commuting translations

Assume \(P\) satisfies the invariance and estimate (2).
The operator \(S\) has dense range in \(P\mathcal H\), since it is injective in the finite corner with identity \(P\) and the two support projections have equal trace.
Let \(V:P\mathcal H\to\mathcal H\) be bounded.
Suppose there are fixed bounded maps \(F_1,\ldots,F_d:P\mathcal H\to\mathcal H\), an abelian subgroup \(H\le G\) and more than \(d\) distinct nonnegative exponents \(m\) with
\[
                           VS^m=\sum_{i=1}^d c_{m,i} F_i,\qquad
                                 c_{m,i}\in\mathbb CH .              \tag{4}
\]
The coefficients act by the same left convolution in each output coordinate.
Then \(V=0\).

Take \(d+1\) such exponents and replace \(H\) by the finitely generated subgroup containing just the needed generators from the coefficient supports.
Write it as \(H_0\times H_f\) with \(H_0\) finite and \(H_f\) free abelian of finite rank.
Decompose the left action of \(H_0\) on \(\mathcal H\) by its character projections.
They sum to the identity by finite Fourier inversion.
For each such projection \(e\), multiplying (4) by \(e\) on the left replaces each label of \(H_0\) by a scalar on \(e\mathcal H\).
Over the fraction field of \(\mathbb CH_f\) the resulting \(d+1\) rows of \(d\) coefficients are dependent.
Clear denominators and combine the identities to obtain
\[
                  a_0 W+\sum_{l=1}^t a_l W S^{q_l}=0,\qquad
                   W=eVS^{m_0},\quad q_l>0,\quad
                       0\ne a_0\in\mathbb CH_f,                     \tag{5}
\]
where \(m_0\) is the earliest exponent used with nonzero coefficient and all \(a_l\in\mathbb CH_f\).
The case \(d=0\) already follows by density.

The operator \(a_0\) is injective on \(\mathcal H\).
Decomposition into right cosets reduces this to Fourier multiplication by a nonzero Laurent polynomial on the torus of \(H_f\).
Its zero set has measure zero by induction on the number of variables, using any nonzero coefficient in the last variable for the exceptional set in the others and finitely many roots on each remaining circle.
The rank zero case is just a nonzero constant.

Let \(\pi_\delta=\mathbf1_{[\delta,\infty)}(|a_0|)\) for \(\delta>0\).
On its range the inverse of \(a_0\) has norm at most \(1/\delta\), and all coefficients commute with this projection.
Equation (5) writes \(W_\delta=\pi_\delta W\) as \(\sum_l D_l W_\delta S^{q_l}\) with bounded left factors \(D_l=-a_0^{-1}\pi_\delta a_l\).
Iterate \(m\) times and choose \(0<s<1\) so small that \(s\sum_l\|D_l\|<1\).
Every resulting right exponent is at least \(m\).
Thus
\[
               \|W_\delta\|
                 \le C_s\big(s\sum_l\|D_l\|\big)^m\|W_\delta\|,
\]
forcing \(W_\delta=0\).
As \(\delta\downarrow0\) the projections increase to the identity, so \(eVS^{m_0}=0\).
Density of the range of each power of \(S\) gives \(eV=0\).
Summing over \(e\) proves the assertion.

### Intertwiners indexed by a group action

Pass to an infinite sequence on which the number of distinct labels in (1) is constant, and write
\[
              X^{n_j}=\sum_{i=1}^a g_{i,j} M_{i,j},\qquad
                       M_{i,j}\in M_k(\mathbb C),\quad a\le b .
\]
For a set \(\Omega\) with a left \(G\)-action and a finitely supported family \(B=(B_p)_{p\in\Omega}\) of matrices over \(\mathbb CG\), define
\[
             (Y_\Omega B)_p=\sum_x xY_x B_{x^{-1}p}
                            \quad\text{if }Y=\sum_x xY_x .
\]
Multiplication of labels and composition of the permutations show that
\((YZ)_\Omega B=Y_\Omega(Z_\Omega B)\), and these operations commute with right multiplication of all entries by a fixed matrix.
Consider any such family satisfying
\[
                               X_\Omega B=BX.                         \tag{6}
\]
Then \((X^{n_j})_\Omega B=BX^{n_j}\).

For an infinite index set \(J\) and \(p\in\Omega\) put
\[
        I(p,J)=\{i:\text{some value of } g_{i,j}^{-1}p
                            \text{ occurs infinitely often in }J\}.
\]
It can only shrink when \(J\) is thinned.
We prove
\[
                               B_p P=0                               \tag{7}
\]
by induction on \(|I(p,J)|\), simultaneously for every action, finite family satisfying (6), row \(p\) and infinite set \(J\).
For \(p\) outside the finite support \(F\) of \(B\) this is automatic.
When \(I(p,J)\) is empty, the \(p\)-entry of \((X^{n_j})_\Omega B\) vanishes for all sufficiently late \(j\in J\), since only finitely many index positions and values in \(F\) are involved.
Thus \(B_p X^{n_j}=0\), which implies (7) by density on \(P\mathcal H\).

#### Simultaneous extractions

Suppose \(p\in F\) and \(|I(p,J)|>0\).
Thin \(J\) to an infinite set \(J'\) as follows.
All steps require only finitely many choices and all the stated properties persist under further thinning.

* For each \(r\in F\) and \(i\), make \(g_{i,j}^{-1}r\) constant or pairwise distinct.
  In the latter case discard the finitely many indices where it lies in \(F\).
  Thus the set of contributing positions
  \[
                 L_r=\{i:g_{i,j}^{-1}r=q(i,r)\in F
                                  \text{ for every }j\in J'\}
  \]
  has well-defined constant source rows \(q(i,r)\).
  In particular \(L_p\subset I(p,J)\).
* For \(x,y\) in \(\{1_G\}\cup\operatorname{supp}X\), all positions \(i,l\) and \(t,u\) in the finite union of the supports of \(B_r\) and \(B_r X\) for \(r\in F\), make each equality
  \[
                             xg_{i,j}t=yg_{l,j}u                     \tag{8}
  \]
  either true for every retained index or false for every retained index.
* For every pair of positions \(i,l\), including \(i=l\), consider the groups
  \[
           A_i(K)=\langle g_{i,j}g_{i,h}^{-1}:j,h\in K\rangle
  \]
  on infinite subsets \(K\) of the current set.
  If there is such a subset on which \(A_i(K)\) and \(A_l(K)\) centralize each other, pass to one.
  Otherwise leave the set unchanged.
  At the end each pair either centralizes on \(J'\) or fails to centralize on **every** infinite subset of \(J'\), since the groups can only shrink on thinning.

Fix any \(j_0\in J'\).
For each position put
\[
       a_i=(g_{i,h}g_{i,j_0}^{-1})_{h\in J'}\in G^{J'} .
\]
Its coordinates generate \(A_i(J')\).
If \(i\in L_r\) every coordinate fixes \(r\), since both \(g_{i,h}\) and \(g_{i,j_0}\) carry \(q(i,r)\) to \(r\).

#### An additional coordinate

Give \(G^{J'}\) the action of \(G\) by simultaneous conjugation, and put \(\Omega'=\Omega\times G^{J'}\) with diagonal action.
For each \(j\in J'\) define a finite family by
\[
         D^{(j)}_{r,c}=
             \sum_{\substack{i\in L_r\\ a_i=c}}
                  g_{i,j}M_{i,j}B_{q(i,r)}\quad (r\in F),
              \qquad D^{(j)}_{r,c}=0\quad(r\notin F).                 \tag{9}
\]
Summing over \(c\) gives \(B_r X^{n_j}\) at every row, including those outside \(F\), by (6) and the choice of \(L_r\).

We claim
\[
                          X_{\Omega'}D^{(j)}=D^{(j)}X.              \tag{10}
\]
Before separating \(c\), the identity is
\(X_\Omega(B X^{n_j})=(B X^{n_j})X\) by (6).
Expand each entry of \(B X^{n_j}\) by (9) summed over \(c\), using zero outside \(F\).
A term on the left coming from a label \(x\) of \(X\) and a position \(i\) has label \(xg_{i,j}t\) and new coordinate \(x a_i x^{-1}\).
A term on the right has the same description with \(x=1_G\) and \(t\) in the support of \(B_{q(i,r)}X\).
When labels of two terms agree, (8) holds also at every \(h\in J'\) and at \(j_0\).
Multiplying the equality at \(h\) by the inverse of the matching labels at \(j_0\) gives
\[
             xg_{i,h}g_{i,j_0}^{-1}x^{-1}
                  =yg_{l,h}g_{l,j_0}^{-1}y^{-1}.
\]
Thus all terms at a given old row and group label have the same new coordinate.
Their cancellations prove (10) separately at each coordinate.
This does not require the coefficient arrays at different indices to be proportional or to satisfy the same linear equations.

#### Decrease of the induction parameter

Say that \(i\in L_p\) is retained if \(A_i(J')\) centralizes every \(A_l(J')\) for \(l\in L_p\), including \(l=i\).
For each position not retained choose \(l\in L_p\) failing this test.
Then
\[
               I((p,a_i),J')\subset I(p,J)\setminus\{l\}.            \tag{11}
\]
The inclusion in \(I(p,J)\) follows by projection onto the old coordinate.
If \(l\) were in the set on the left, there would be an infinite \(K\subset J'\) on which \(g_{l,j}^{-1}a_i g_{l,j}\) is constant as a tuple.
Consequently every \(g_{l,j}g_{l,h}^{-1}\), \(j,h\in K\), commutes with every coordinate of \(a_i\).
This gives commutation of \(A_l(K)\) with \(A_i(J')\), hence with \(A_i(K)\), contradicting the last extraction.
This argument applies equally when \(l=i\).

By the induction hypothesis for (10) at \((p,a_i)\), every summand of the sum over new coordinates in (9) corresponding to a nonretained position vanishes on \(P\mathcal H\).
Here one uses the whole entry \(D^{(j)}_{p,a_i}\), including any coincidences of tuples.
Equal tuples generate the same group and therefore have the same retention test at this row.
We have proved this for every \(j\in J'\), with the same retained positions.

The groups \(A_i(J')\) for the retained positions generate an abelian subgroup \(H\) since each is abelian and they commute pairwise.
For \(V=B_p|_{P\mathcal H}\) we now have
\[
             VS^{n_j}
                  =\sum_{i\text{ retained}}
                    (g_{i,j}g_{i,j_0}^{-1})
                    g_{i,j_0} M_{i,j} B_{q(i,p)}|_{P\mathcal H}.
\]
Expand \(M_{i,j}\) in the fixed \(k^2\) ordinary matrix units.
This is (4) with finitely many fixed maps and coefficients in \(\mathbb CH\) at infinitely many exponents.
It gives \(V=0\), proving (7) and completing the induction.
Finally take the one-point action with \(B=I\) to get \(P=0\), as claimed.

### Scope

The argument excludes a zero radius without assuming any common rank field, spacing of the exponents or a fixed collection of cosets.
It leaves the contribution of the positive radii to the sign of the logarithm undetermined.
It does not prove a uniform estimate for unrestricted integral matrices on torsion-free groups.

## Current assessment

[Selected decision](#decision-reviewed-unrestricted-gaps)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T06:12 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exclusion of a nonzero invariant range with (2) for arbitrary sparse subsequences on discrete groups and the Brown and logarithmic conclusions (3). |
| argument | [Argument](#argument) | The finite commuting relation, conditional support of the permuted rows, extraction and lifting (6)–(11), and induction including the self-pair test. |
| dependency | [C2029](Yin_C_A2029_v1.md#decision-reviewed-sparse-powers) | Finite radial support and the Brown integral (10) of an injective integral matrix. |
| dependency | [C2033](Yin_C_A2033_v1.md#decision-reviewed-spacing-and-cosets) | The power norm estimate (4) on the first nonzero invariant cut and its use for a possible zero radius. |

### Decision reviewed-unrestricted-gaps

| Field | Value |
| --- | --- |
| date | 2026-12-27T06:17 |
| status | proved |
| reason | I accept the exclusion under (1) with arbitrary gaps, including the self-pair step, and the Brown conclusion for injective integral matrices. This proof alone gives no sign for the logarithm. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exclusion of a nonzero invariant range with (2) for arbitrary sparse subsequences on discrete groups and the Brown and logarithmic conclusions (3). |
| argument | [Argument](#argument) | The finite commuting relation, conditional support of the permuted rows, extraction and lifting (6)–(11), and induction including the self-pair test. |
| dependency | [C2029](Yin_C_A2029_v1.md#decision-reviewed-sparse-powers) | Finite radial support and the Brown integral (10) of an injective integral matrix. |
| dependency | [C2033](Yin_C_A2033_v1.md#decision-reviewed-spacing-and-cosets) | The power norm estimate (4) on the first nonzero invariant cut and its use for a possible zero radius. |
| review | [R2001](../audits/reviews/Yin_R_A2001_v1.md#finding) | Independent verification of the full statement and argument, the induction over actions and both direct dependencies. |

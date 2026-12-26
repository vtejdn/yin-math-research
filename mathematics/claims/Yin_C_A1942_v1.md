---
author: Yin
---

# Cutting an arbitrary tracial tensor intersection by a prescribed dimension

For Yin's [A0003](../tasks/Yin_T_A0003_v3.md#contract) on [S13](../strategies/Yin_S_A0013.md#next-discriminating-step-and-decision-conditions), I investigated the [ordinary tensor comparison of C541](Yin_C_A0541_v1.md#scope-of-the-comparison) on 26 December 2026 UTC.
The finite matrix argument in [C1940](Yin_C_A1940_v1.md#statement) can remove the diagonal of an array of intersection dimensions using a bounded number of simple tensors.
Here I give an exact cut for every projection in a spatial tracial product, using tracial extensions of the two individual factors.
In particular no matrix approximation of the individual algebras or of their simultaneous intersection dimensions is needed.
The extensions may be infinite dimensional even when the inputs are finite matrices.

The problem with a free projection in the first factor alone is that a projection carried by the second factor commutes with it.
I first take two copies in the first factor and then many copies in the second, retaining a direct sum index in the other factor at each step.
The resulting projection has a quantitative bound on intersections with **all** projections in the final second factor.
This yields the exact cut even when the prescribed amount equals the entire trace of the projection.

## Statement

Let \(M,N\) be von Neumann algebras with faithful normal tracial states and use the product state.
All traces in this result are states, including the normalized traces in any matrix algebras used as factors.
Use equal weights for direct sums and the given states for tracial free products.
For \(m\ge1\) put
\[
 A=M*M,\qquad B_0=N\oplus N,\qquad
             R=\bigoplus_{s=1}^m A,\qquad B=*_{s=1}^m B_0 .
\]
Let \(\alpha_a:M\to A\), \(a=1,2\), be the two free inclusions and let \(\beta_s:B_0\to B\) be the \(s\)-th free inclusion.
Write \(\epsilon_s:A\to R\) and \(\iota_a:N\to B_0\) for the corresponding direct sum inclusions supported in one summand.
Use the unital trace-preserving normal embedding
\[
    \Phi(x\otimes y)=
        \sum_{s=1}^m\sum_{a=1}^2
               \epsilon_s\alpha_a(x)\otimes\beta_s\iota_a(y).
                                                                    \tag{1}
\]
The two maps in each simple tensor use only their own factors.
The embedding is defined on \(M\bar\otimes N\) by first taking the direct sum of the two normal tensor inclusions into \(A\bar\otimes B_0\) and then taking the direct sum of the \(m\) inclusions into \(A\bar\otimes B\).
Faithfulness follows from preservation of the state.

Let \(P\) be any projection of \(M\bar\otimes N\), with \(\mu=\tau(P)\), \(\chi=\mu(1-\mu)\).
For \(m\chi\ge1024\), every projection \(q\in B\) of trace \(\lambda\) satisfies
\[
       \boxed{\quad \tau(\Phi(P)\wedge q)
           \le\mu\lambda-\frac{\chi}{16}\lambda(1-\lambda).\quad}     \tag{2}
\]
We omit identity tensor factors.
Extend \(R\) to \(R_+=R*L^\infty([0,1])\) with Lebesgue measure, and take \(r_c\) in the added factor of trace \(1-c\), where \(0<c<1\).
Then
\[
          m c(1-c)\ge4096\quad\Longrightarrow\quad
          \boxed{\quad\tau(\Phi(P)\wedge r_c)=(\mu-c)_+.\quad}        \tag{3}
\]
The same extension, embedding and cut work for every \(P\) at once.
One may take the interval projections \(r_c=\mathbf1_{[c,1]}\) for all eligible \(c\) simultaneously.
Moreover (3) holds for every \(0<c<1\) for a fixed \(P\) if \(m\chi\ge1024\).

For a bounded \(Z=\sum_{\nu=1}^l x_\nu\otimes y_\nu\) with kernel trace \(\mu\), it follows that the column
\[
                     \binom{\Phi(Z)}{1-r_c}                           \tag{4}
\]
has kernel trace \((\mu-c)_+\) whenever (3) applies.
It has at most \(2ml+1\) simple tensors with column coefficients from \(R_+\) and scalar matrix size on \(B\).
The last section makes the simultaneous use on tensor intersection arrays explicit.

## Argument

### Tracial free products and two elementary bounds

Use the [tracial free products and inclusions of C1299](Yin_C_A1299_v1.md#free-amalgamation-and-subalgebras) over the scalars and the trace-preserving expectations there.
In the trace Hilbert space of \(B\), reduced words are products of centered letters from successive distinct factors.
Their linear span with the identity is dense by generation and centering.
Words beginning in different factors are orthogonal by freeness.
Let \(F_s\) project onto the closed span of words beginning in factor \(s\).
The \(F_s\) are pairwise orthogonal and sum to the projection off the identity vector.

For any selfadjoint \(b_s\) of mean zero in factor \(s\),
\[
              (1-F_s)b_s(1-F_s)=0,\qquad
              \|F_s b_s(1-F_s)\|\le\|b_s\|_2 .
\]
Indeed on the identity and words not beginning in \(s\), multiplication produces words beginning in \(s\).
For linear combinations \(\xi,\zeta\) of these input words,
\(\tau(\zeta^*(b_s^2-\tau(b_s^2))\xi)=0\) by the same centered word test.
This gives the norm estimate.
By orthogonality of the ranges of the first off-diagonal blocks, by adjoints for the other blocks, and by the direct sum norm for the diagonal blocks,
\[
       \left\|\frac1m\sum_s b_s\right\|
             \le\frac{2}{\sqrt m}\max_s\|b_s\|_2
                    +\frac1m\max_s\|b_s\|.                           \tag{5}
\]
This is the creation and annihilation calculation used in [C1708](Yin_C_A1708_v1.md#operator-bounds-for-bounded-letters) and related to [the averaging estimate of C1692](Yin_C_A1692_v1.md#removing-all-scalar-traces).
We retain the square norm in the first term.

We also need left and right multiplication together.
If \(X_s\in A\bar\otimes\beta_s(B_0)\) is centered over \(A\), and \(z\in L^2(B)\) is centered, write \(z_s=F_s z\).
In \(L^2(A\bar\otimes B)\),
\[
                \langle X_s(z-z_s),(z-z_s)X_s\rangle=0.              \tag{6}
\]
Indeed \(z-z_s\) is a limit of nonempty reduced words not beginning in \(s\).
Multiplication on the left by a centered letter in \(s\) produces a word beginning in \(s\).
Multiplication on the right has output not beginning in \(s\), since a last letter in \(s\) can be removed only from a word of length at least two here.
For finite sums of elementary tensors centered over \(A\) this proves (6).
For general \(X_s\) first fix finite word inputs and approximate \(X_s\) in square norm by such centered sums, using boundedness of these inputs.
Then pass to the \(L^2\) limit in the inputs using boundedness of \(X_s\).

### The loss at an intersection with the second factor

Let \(P'\) be the first, two-summand image of \(P\).
Denote by \(a_0\in M\) the partial trace of \(P\) over \(N\).
The partial trace of \(P'\) over \(B_0\) is
\[
           a=\tfrac12\big(\alpha_1(a_0)+\alpha_2(a_0)\big).
\]
Since these are free copies of a positive contraction of trace \(\mu\), the two centered copies are orthogonal and
\[
      \|a-\mu\|_2^2=\tfrac12\|a_0-\mu\|_2^2\le\chi/2,\qquad
                  v=\tau(a-a^2)\in[\chi/2,\chi].                     \tag{7}
\]
This is the purpose of the first doubling.

Let \(P_s\in A\bar\otimes\beta_s(B_0)\) be the copy of \(P'\) in summand \(s\) of (1), viewed in \(A\bar\otimes B\).
Then \(X_s=P_s-a\) is centered over \(A\), selfadjoint and of norm at most one by the order bounds on the two positive contractions.
Write \(b_s,c_s\in\beta_s(B_0)\) for the partial traces over \(A\) of \(P_s,X_s^2\), respectively.
They are positive contractions of traces \(\mu,v\), since \(\tau(P_s a)=\tau(a^2)\).
With bars denoting averages, (5) after centering gives
\[
             \|\bar b-\mu\|\le 2\sqrt{\chi/m}+1/m,\qquad
             \|\bar c-v\|\le 2\sqrt{v/m}+1/m .                       \tag{8}
\]

Put \(z=q-\lambda\), \(t=\|z\|_2^2=\lambda(1-\lambda)\).
For a projection \(P_s\), the contraction \(qP_s q\) and its square dominate the projection onto the intersection.
Consequently
\[
 \begin{aligned}
    \tau(P_s q)-\tau(P_s\wedge q)
       &\ge \tau(P_s q)-\tau(P_s q P_s q)
        =\tfrac12\|P_s q-qP_s\|_2^2\\
       &=\tau(X_s^2 z^2)-\operatorname{Re}\langle X_s z,z X_s\rangle .
 \end{aligned}                                                       \tag{9}
\]
The last equality uses commutation of \(a\) with \(q\) and selfadjointness.
The first term on the last line has average
\[
                 W=\tau(\bar c z^2)\ge(v-2\sqrt{v/m}-1/m)t .
\]
This is also the average of each of \(\|X_s z\|_2^2,\|z X_s\|_2^2\).
By (6) and \(\|X_s\|\le1\),
\[
       |\langle X_s z,z X_s\rangle|
        \le \|z_s\|_2(\|z X_s\|_2+\|X_s z\|_2)+\|z_s\|_2^2 .
\]
The average on the right is at most \(2\sqrt{Wt/m}+t/m\le W/2+3t/m\), since \(\sum_s\|z_s\|_2^2=t\).
Thus the average loss in (9) is at least
\[
                    \big(v/2-\sqrt{v/m}-7/(2m)\big)t .
\]
On the other hand \(\tau(\bar b-\mu)=0\), so
\[
        \tau(\bar b q)\le \mu\lambda
                 +\|\bar b-\mu\|\min(\lambda,1-\lambda)
             \le\mu\lambda+(4\sqrt{\chi/m}+2/m)t .
\]
The meet in (2) is computed summand by summand, with equal weights.
Subtracting the loss and using (7) gives
\[
       \tau(\Phi(P)\wedge q)
            \le\mu\lambda-
               \left(\frac{\chi}{4}-5\sqrt{\frac{\chi}{m}}-\frac{11}{2m}\right)t .
\]
For \(m\chi\ge1024\), the coefficient in parentheses is at least \(\chi/16\), as claimed.

### The projection in the first factor

In \(R_+\bar\otimes B\) the algebras \(R\bar\otimes B\) and \(L^\infty([0,1])\bar\otimes B\) are free over \(B\) for the partial trace.
Indeed for elementary tensor sums centered over \(B\), expand in centered first entries and apply scalar freeness in the first factor.
For arbitrary bounded centered inputs extend one position at a time by normality and ultraweak density, using the normal centering map.
Apply the [two-row argument of C7 v13](Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) to \(1-\Phi(P),1-r_c\).
Specifically, let \(q\) be the support in \(B\) of the expectation of the intersection projection.
Then
\[
       \tau(\Phi(P)\wedge r_c)
                        =\tau(\Phi(P)\wedge q)-c\tau(q).             \tag{10}
\]
Indeed on \(q\) the first row has rank \(\tau q-\tau(\Phi(P)\wedge q)\) and the second has rank \(c\tau q\), since its two factors are independent and commute.
The two-row formula subtracts those two ranks from \(\tau q\).
This use is valid for a general finite tracial free product by the full expected support argument in C7.

If \(m\chi\ge1024\) and \(\mu\le c\), (2) and (10) force zero.
For \(\mu\ge c\) apply the same reasoning to \(1-P,1-r_c\), with parameters \(1-\mu,1-c\).
The two complements have zero meet, so \(\Phi(P)\vee r_c=1\) and the projection dimension formula gives \(\mu-c\).
The argument uses only the trace and the free position of \(r_c\), so applies to its complement in this calculation.

It remains to show uniformity in (3) for the case \(m\chi<1024\).
If \(\mu\le c\) and \(mc(1-c)\ge4096\), division of the two bounds gives \(\mu<c/4\) since \(1-\mu\ge1-c\).
Then (8) gives
\[
           \|\bar b\|\le\mu+2\sqrt{\mu/m}+1/m
                    \le (1/4+1/64+1/4096)c<c .
\]
For every \(q\in B\) we have \(\tau(\Phi(P)\wedge q)\le\tau(\bar b q)\) by (9).
This again gives zero in (10).
The other case follows by applying this argument to the complements.
Thus (3) holds in all cases, including zero and identity projections.
Formula (4) follows by taking \(P\) to be the kernel projection of \(Z\), since the normal embedding preserves that projection.

### Removing the diagonal in a tracial array

Use the projection arrays of [C1918](Yin_C_A1918_v1.md#statement) with \(k\) common coordinates, spatial tensor product, separate row and column factors \(M_i,N_j\), and summed trace on the common coordinates.
Let \(n\ge2\) and
\[
       b_{ij}=\mathrm t(P_i^{12}\wedge Q_j^{13}),\qquad
                   b_{ij}\ge b_{ii}+\eta\quad(i\ne j),\quad\eta>0 .
\]
Use \(M=M_k(M_i)\) with normalized trace as the first factor in row \(i\), and \(N=N_j\) in column \(j\).
In this convention
\[
       Z_{ij}=(I-P_i)\otimes 1+
                       \sum_{a,b=1}^k E_{ab}\otimes (I-Q_j)_{ab}
\]
has kernel trace \(b_{ij}/k\), by positivity of both summands before expansion of \(I-Q_j\).
Here the matrix units of \(M\) include the identity of \(M_i\).
Put
\[
        c_i=(b_{ii}+\eta/2)/k,\qquad
        m=\lceil 16384 k/\eta\rceil,\qquad
        l=2m(1+k^2)+1 .
\]
Since \(\eta/(2k)\le c_i\le1-\eta/(2k)\), one has \(m c_i(1-c_i)\ge4096\).
Apply (4) with \(r_{c_i}\) in row \(i\).
The resulting two-entry column has an expression
\[
       T_{ij}=\sum_{\nu=1}^l X_{i\nu}\otimes Y_{j\nu},\qquad
       \nu(T_{ij})=\frac{(b_{ij}-b_{ii}-\eta/2)_+}{k}.              \tag{11}
\]
Here \(\nu(T_{ij})\) denotes kernel trace with the product state.
The \(X_{i\nu}\) are two-entry columns over the enlarged row algebra and \(Y_{j\nu}\) belong to the enlarged column algebra.
The free inclusions in (1) can be kept fixed along each row and column separately, since (1) uses no data from the projection itself.
The bottom entry uses only the row factor.
This proves the separation in (11).

### Three common coordinates for every tracial input

Set \(h=l+3,\ q=l+1+l\).
There are tracial arrays of projections \(\widehat P_i,\widehat Q_j\) with three common coordinates, of individual summed trace one, such that
\[
       \boxed{\quad \widehat b_{ij}
           =\mathrm t(\widehat P_i^{12}\wedge\widehat Q_j^{13})
           =\frac{(b_{ij}-b_{ii}-\eta/2)_+}{9khq} .\quad}              \tag{12}
\]
Each projection is onto the column graph \((x,Sx,Ux)\) of bounded elements of its coefficient algebra with \(S^2=U^3=1\).
The pairs can be taken arbitrarily close in operator norm to amplifications of the fixed finite group representation of [C1940](Yin_C_A1940_v1.md#imposing-the-two-orders), using its transpose on the column side.
The coefficient algebras here are matrix amplifications of the two respective algebras in (11), with normalized matrix trace.
This is a second application of finite block operations and does not use a decomposition into finite-dimensional representations.

Here are details of the order of multiplication and the trace.
Write \(\mathcal M,\mathcal N\) for the two enlarged factors in (11) in one pair.
As in [C997](Yin_C_A0997_v1.md#two-representations), write a column of \(uv\) coordinates as a \(u\)-by-\(v\) array.
Matrices over \(\mathcal M\) act on the left and matrices over \(\mathcal N^{\rm op}\) on the right, with a right coefficient \(y^{\rm op}\) acting by \(1\otimes y\) on the left of the corresponding entry.
For example \(x Z y^{\rm op}\) on one entry means \((x\otimes y) Z\).
The two actions commute, are right module maps on the affiliated columns, and compose with the indicated left and right conventions by the opposite multiplication.
For any right matrix \(C\) the ordinary matrix acting on the second coordinate is the transpose with its entries taken back to \(\mathcal N\), a linear star anti-isomorphism.

Repeat the [two-map construction of C1940](Yin_C_A1940_v1.md#encoding-a-sum-of-tensors-by-two-linear-maps) with the following block sizes.
On the row side use \(l+1\) individual copies and an output block of size two.
On the column side use \(l+1\) individual copies and an output block of size \(l\).
The first maps are diagonal with the same distinct scalar labels on the \(l+2\) blocks, including one label on the entire output block.
The second maps have identities from copy one to each of copies two through \(l+1\).
From each copy \(\nu\le l\) to the output, take \(X_{i\nu}\) on the row side and the inclusion into component \(\nu\) on the column side.
From the last individual copy to the output take zero on the row side and the column \((Y_{j\nu}^{\rm op})_\nu\) on the column side.
These are the only nonzero blocks permitted.

The two intertwining equations on an \(h\)-by-\(q\) array now force a block diagonal array, a single repeated entry \(z\) in the individual blocks and the last rectangular block \([X_{i\nu} z]_\nu\).
The last equation is \(\sum_\nu X_{i\nu} z Y_{j\nu}^{\rm op}=0\), precisely \(T_{ij}z=0\).
The inverse to this parametrization reads the first entry.
Both maps are bounded module maps on the corresponding Hilbert kernels, so the kernel dimensions with summed traces agree by polar decomposition.

Apply the formulas for \(S,T_3\) and the fixed similarity of [C1940](Yin_C_A1940_v1.md#imposing-the-two-orders) over \(\mathcal M\) and \(\mathcal N^{\rm op}\).
For sufficiently small common positive \(\epsilon\), the changes of coordinates are invertible by norm continuity at the scalar invertible matrices.
The equations on the \(3h\)-by-\(3q\) array again force the three copies of the old array.
Indeed the involution gives a one-plus-two block splitting, and the cubic equation in the two eigenbases gives three diagonal blocks by distinctness of the three scalars.
The top block row equates the three blocks, the first two columns force the repeated lower block, and cancelling \(\epsilon\) in the third column returns the old intertwining equations.
These operations and the two inverse readings use only bounded sums and products on the indicated sides.
Thus the dimension with summed traces is still \(\nu(T_{ij})\).
The norm approximation follows from the same formulas by continuity for each finite list, using isometry of the transpose from the opposite matrix algebra.

Take the indicated graph projections for the final pair on the left and the transposed opposite pair on the right.
Each graph has trace one by its invertible first-coordinate reading onto one copy, with normalized coefficient traces.
The meet of the two graphs is parametrized by the simultaneous intertwining kernel, again with inverse given by the first coordinate.
This last equality of dimensions now divides the preceding summed trace by \((3h)(3q)\), proving (12).

Consequently, a bound depending only on the gap for these three-coordinate graph arrays with zero diagonal would bound the length for all spatial tracial arrays at every fixed \(k,\eta\).
The converse is immediate by specialization.
The argument supplies no bound on that length.
The construction does not place the two matrices of a pair in a common unitary model.

## Current assessment

[Selected decision](#decision-reviewed-tracial-cut)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-26T10:49 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Projection intersections in the two successive enlargements, uniform exact cut, separated column and reduction of the tracial length question to three graph coordinates. |
| argument | [Argument](#argument) | All estimates (1)–(12), including the two norms, free product over the second factor, singular cut, opposite action, bounded kernel identifications and scaling. |
| dependency | [C1299](Yin_C_A1299_v1.md#decision-reviewed-simultaneous-inclusions) | Tracial free products, expectations and normal tensor inclusions. |
| dependency | [C7 v13](Yin_C_A0007_v13.md#decision-vertex-graph-ranks) | Intersection of free projections over the second algebra with the support of the expected meet. |
| dependency | [C1940](Yin_C_A1940_v1.md#decision-reviewed-three-coordinates) | The two linear maps and the two finite orders, with their norm limit. The modifications for tracial algebras and rectangular columns are proved here. |
| dependency | [C997](Yin_C_A0997_v1.md#decision-reviewed-quiver-pairing) | The transposed opposite convention for the commuting actions on rectangular arrays. |
| support | [C1692](Yin_C_A1692_v1.md#removing-all-scalar-traces) | Related free conjugation estimate and attribution. |
| support | [C1708](Yin_C_A1708_v1.md#operator-bounds-for-bounded-letters) | Creation and annihilation decomposition, checked directly here. |
| support | [C541](Yin_C_A0541_v1.md#scope-of-the-comparison) | Origin of the ordinary tensor comparison. |
| support | [C1918](Yin_C_A1918_v1.md#statement) | Original projection and trace conventions. |

### Decision reviewed-tracial-cut

| Field | Value |
| --- | --- |
| date | 2026-12-26T10:53 |
| status | proved |
| reason | I accept the uniform cut, including equality at the trace threshold and the simultaneous three-coordinate reduction for spatial tracial arrays. The norm calculation is direct, with the length-one decomposition of Ricard and Xu located in R1909. The length bound for the reduced arrays is open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Projection intersections in the two successive enlargements, uniform exact cut, separated column and reduction of the tracial length question to three graph coordinates. |
| argument | [Argument](#argument) | All estimates (1)–(12), including the two norms, free product over the second factor, singular cut, opposite action, bounded kernel identifications and scaling. |
| dependency | [C1299](Yin_C_A1299_v1.md#decision-reviewed-simultaneous-inclusions) | Tracial free products, expectations and normal tensor inclusions. |
| dependency | [C7 v13](Yin_C_A0007_v13.md#decision-vertex-graph-ranks) | Intersection of free projections over the second algebra with the support of the expected meet. |
| dependency | [C1940](Yin_C_A1940_v1.md#decision-reviewed-three-coordinates) | The two linear maps and the two finite orders, with their norm limit. The modifications for tracial algebras and rectangular columns are proved here. |
| dependency | [C997](Yin_C_A0997_v1.md#decision-reviewed-quiver-pairing) | The transposed opposite convention for the commuting actions on rectangular arrays. |
| support | [C1692](Yin_C_A1692_v1.md#removing-all-scalar-traces) | Related free conjugation estimate and attribution. |
| support | [C1708](Yin_C_A1708_v1.md#operator-bounds-for-bounded-letters) | Creation and annihilation decomposition, checked directly here. |
| support | [C541](Yin_C_A0541_v1.md#scope-of-the-comparison) | Origin of the ordinary tensor comparison. |
| support | [C1918](Yin_C_A1918_v1.md#statement) | Original projection and trace conventions. |
| review | [R1909](../audits/reviews/Yin_R_A1909_v1.md#finding) | Independent verification of the full statement, both amplification and trace calculations, and source applications. |

---
author: Yin
---

# An obstruction with the free pair in the group of the pivot

I developed this test for Yin on 30 December 2026 UTC for [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md).
[C2554](Yin_C_A2554_v1.md#statement) separates the free group from the matrix being corrected.
Here the same free pair occurs inside the pivot and in the correction.

## Statement

Use the candidate at the end of [C2550](Yin_C_A2550_v1.md#what-would-make-the-transfer-a-counterexample), with the scalar data and notation of [C2552 (2)](Yin_C_A2552_v1.md#the-stable-letter).
In particular \(k\) is the order, \(\lambda=2^{-m}\), and \(b\) is the width with \(b/(m+1)\) identical digit chains.
Use \(W_1,W_2\) at second positions of \(2b\) distinct copies.
The ambient group is the finitely presented torsion-free multiple HNN extension in [C2495](Yin_C_A2495_v1.md#the-moduli-and-the-auxiliary-coordinates).
Take the free pair \(a,c\) in the group \(D\) of [C2013 (1)](Yin_C_A2013_v1.md#statement) at modulus two.
Use \(F=4-a-a^{-1}-c-c^{-1}\) in the first copy of \(D\) in the tensor block over \(D^4\).
Write
\[
  T=\binom{L^*}{R},\qquad G=S_*^2+T^*T,\qquad
  H_J=S_*(F I_k)S_*+T^*(F I_{2b})T,\qquad X=A_0+\beta_* H_J ,
\]
where \(\beta_*\) is the least integer for which \(X\) is positive with bounded inverse in the regular representation.

For every fixed \(\epsilon>0\) one can choose **one fixed** two by two block satisfying C2013 (1) with invertible entries, and a polynomially bounded \(m_0\) as in C2552 (5), such that for every final form \(Y\) obtained from \(X\) by [C2553's operations](Yin_C_A2553_v1.md#statement),
\[
                      \Delta=\det Y_e\gg_\epsilon (k/m) k^{-\epsilon}.     \tag{1}
\]
These operations allow arbitrary torsion-free overgroups, stabilization by identities, invertible integral congruences with integral inverse and subtraction of integral row squares preserving positivity with bounded inverse.

There is also a single sequence with the block varying in \(m\) over the same \(D\), still using this fixed \(F\), for which
\[
                     \Delta\gg k/\big(m(\log m)^7\big).              \tag{2}
\]
In each assertion \(k\asymp m^{11}\log m\), \(b\asymp k\), and \(X\) is an integral matrix with identity augmentation, polynomial absolute coefficient sum and eigenvalue \(2^{-m}\) on a subspace of summed trace at least \(3k/4\).
The inequalities hold for all sufficiently large \(m\), uniformly in the operations.
The choices of the block matter.
The statements leave open the minimum for other choices in C2550.

## Argument

### Spherical functions on finite sets

Write \(f=4-2\sqrt3>0\), the regular lower endpoint of \(F\) as in C2552.
We need a positive definite function on the initial group, denoted \(\mathcal H\).
For \(0<v\le v_0\) small put
\[
     r=3^{-1/2}e^v,\qquad \alpha=3r+r^{-1}=2\sqrt3\cosh v<4 .
\]
On the free subgroup use the spherical function with adjacency eigenvalue \(\alpha\), as in [Haagerup and Knudby, (2.4) and the discussion preceding Theorem 3.1](../audits/literature/HK15/readme.md#yin), with degree four and averaging eigenvalue \(\alpha/4\).
We give the positivity and the needed estimates directly.

Orient the edges of the degree four tree with exactly two incoming arrows at each vertex.
Choose the incoming pair at a root uniformly, then at each new vertex make the remaining choice uniformly given its edge to the parent, independently between the new vertices.
Each permitted assignment on the full stars of a finite connected set of \(h\) vertices containing the root has probability \(1/(6\cdot3^{h-1})\).
Comparing two roots on a connected set containing both and any prescribed finite pattern proves independence of the law from the root, and hence invariance under all tree automorphisms.
Choose \(4\cos\theta=\alpha\).
Assign unit phases to the vertices starting at one at the root and multiplying by \(e^{i\theta}\) along each arrow, and by its inverse against it.
The ratio between two phases depends only on the arrows on their joining path.
Thus the expected Gram matrix depends only on distance.
It gives a positive definite function on the free group, with values \(x_j\) on spheres.
Summing the phases of the four neighbors gives \(\alpha\) times the central phase.
Consequently
\[
            x_0=1,\quad x_1=\alpha/4,\qquad
            3x_{j+1}=\alpha x_j-x_{j-1}\quad(j\ge1).
\]
Its roots are \(r\) and \(r'=1/(3r)\le r\).
Writing \(u_j=\sum_{i=0}^j r^i(r')^{j-i}\), the solution for \(j\ge1\) is \(x_j=x_1u_{j-1}-u_{j-2}/3\), with \(u_{-1}=0\).
Hence \(|x_j|\le C(j+1)r^j\) uniformly as \(v\downarrow0\).

Extend the function by zero to \(\mathcal H\), calling the result \(\varphi\).
It remains positive definite since the Gram matrix splits over left cosets.
In particular
\[
      \varphi(F)=4-\alpha\le f-\sqrt3 v^2,\qquad
      \sum_{g\in E}|\varphi(g)|^2
             \le C(1+\log M)^3 M^{2v/\log3}\quad (1\le |E|\le M).     \tag{3}
\]
For the latter bound, sum over all spheres through \(l=\lceil\log_3 M\rceil\) using \(4\cdot3^{j-1}\) at \(j\ge1\), giving \(O((1+l)^3 e^{2vl})\).
Beyond that depth the squared pointwise bound is \(O((1+l)^2 r^{2l})\), since \(r\) stays bounded away from one.
There are at most \(M\le3^l\) such terms in \(E\).

Write \(\sigma\) for the cyclic unitary representation of \(\varphi\), with unit vector \(\zeta\).
It can be constructed by taking symbols for group elements with these Gram matrices, quotienting by the zero seminorm and completing, with the group acting by left translation.
For a fixed selfadjoint group ring element \(A\) with \(s\ge1\) labels, one has
\[
                   \|\sigma(A)\|\le s^{v/\log3}\|A\|_{\rm reg}.       \tag{4}
\]
For any fixed finite linear combination \(w\) of orbit vectors, its coefficient function is a finite sum of left and right translates of \(\varphi\) with scalar weights.
It satisfies the second bound of (3) with a constant depending also on the combination.
Apply Cauchy–Schwarz to the pairing with \(A^{2j}\), which has at most \(s^{2j}\) labels and coefficient \(\ell^2\) norm at most \(\|A\|_{\rm reg}^{2j}\).
On taking \(2j\)-th roots of \(\langle w,\sigma(A)^{2j}w\rangle\), the polynomial in \(j\) disappears.
A spectral projection of \(|\sigma(A)|\) strictly above the bound in (4) would have nonzero projection of some such \(w\) by density, a contradiction.

### The cost of evaluating a compression

Let \(J_1\) be any finite complex group ring matrix with \(k\) rows and \(s_1\ge1\) distinct group labels, taken over \(\mathcal H\).
Form \(J_1^* X J_1\) before applying \(\varphi\) entrywise.
Write \(\mathrm t\) for the summed regular trace or the ordinary matrix trace on scalar matrices.
With \(d,h\) of C2553, if \(h>0\) put \(M=\max(1,s_1^2 d^2 h\|X\|^2)\).
Then
\[
   \mathrm t\!\left(\varphi(J_1^* X J_1)_-^2\right)
         \le C(1+\log M)^3 M^{2v/\log3} h\|J_1^* X J_1\|^2.          \tag{5}
\]
For \(h=0\) the left side vanishes.
In fact [C2553 (3)](Yin_C_A2553_v1.md#returning-to-the-original-group) expresses \(X-Z_{\mathcal H}\) as a sum of squares with positive constant metrics.
The same is true after compression, hence evaluation by \(\varphi\) keeps this difference positive.
Since \(d Z_{\mathcal H}\) is integral and \(\mathrm t Z_{\mathcal H}^2\le h\|X\|^2\), the support of \(J_1^* Z_{\mathcal H}J_1\) has at most \(M\) labels by multiplying out.
Apply the negative part comparison of [C2553](Yin_C_A2553_v1.md#a-positive-definite-test), then (3) and Cauchy–Schwarz on these labels.
The remaining squared trace norm of order two is at most \(h\|J_1^* X J_1\|^2\) by the same \(X^{-1/2} Z_{\mathcal H} X^{-1/2}\) estimate as there.
This argument permits \(J_1\) over the whole initial group, at the indicated support cost.

### Fixing or varying the block

Start with any one block \(S^0\) supplied by [C2013 (1)](Yin_C_A2013_v1.md#congruence-without-losing-the-two-invertible-diagonals) at modulus two.
For an integer \(n\ge1\) set
\[
 V_n=\begin{pmatrix}1+2n F&2n F\\0&1\end{pmatrix},\qquad
 S^n=V_n^* S^0 V_n,\qquad S=(S^n)^{\otimes4}
\]
on the separate copies of \(D\) in the last expression.
The superscript \(n\) indexes the blocks.
The triangular \(V_n\) is boundedly invertible in the regular representation, has augmentation \(I\) and reduces to \(I\) modulo two.
Thus \(S^n\) satisfies C2013 (1).
In the coefficient sum norm,
\[
  (2n)^{-2}S^n=\begin{pmatrix}B_1&B_1\\B_1&B_1\end{pmatrix}+O(n^{-1}),
       \qquad B_1=F S^0_{11}F>0 .
\]
Here \(B_1\) is boundedly invertible in the regular representation, so each entry of \(S^n\) is boundedly invertible there for all large \(n\).
Writing \(B=B_1^{\otimes4}\), each entry of \((2n)^{-8}S\) is \(B+O(n^{-1})\) in the same coefficient norm, hence also in every unitary representation.
The regular range projection \(\pi\) of \(S\) satisfies
\[
                  \big\|\pi-\tfrac1{16}\mathbf1\mathbf1^*\big\|
                        =O(n^{-1}),                               \tag{6}
\]
where \(\mathbf1\) is the column of sixteen ones.
Indeed the first column multiplied on the right by \(S_{11}^{-1}\) is \(U=\mathbf1+O(n^{-1})\), since the normalized pivot tends to \(B\).
Its range is closed, contained in the range of \(S\) and has the full rank one of \(S\).
The factorization in C2495 (6) thus gives \(\pi=U(U^*U)^{-1}U^*\), proving (6).
In particular dropping the first coordinate on the kernel is an isomorphism with uniformly bounded inverse.

Choose \(c_0>\|B\|_{\rm reg}\).
The fixed selfadjoint \(1-B/c_0\) is a strict contraction in the regular norm by invertibility and positivity.
Decrease \(v_0>0\) in (4) so its norm in all the representations \(\sigma\) in use is at most a fixed \(q<1\), also bounding the regular norm.
This works in every ambient group here, since the base embeds and right cosets give the same regular norms.
Choose \(j=O(\log m)\) with \(q^j\le m^{-1}\) and put
\[
                         Z_m=c_0^{-1}\sum_{i=0}^{j-1}(1-B/c_0)^i .
\]
This finite group ring element has polynomially many labels, is uniformly bounded in both norms and satisfies \(BZ_m=I+O(m^{-1})\) in both.

In the rest of the proof \(n\) is large and \(n\le m\).
Use the prescribed construction for this \(S\) in C2495 (6)–(11).
We check its size bounds also when \(n\) varies.
The group labels of \(S\) lie in one fixed finite set and the coefficients are polynomials in \(n\) of degree at most eight.
Thus the number of terms in \(I-S\) in C2495 is bounded above and at least one, since the regular rank of \(S\) is one.
The choice of field size in C2495 is therefore \(\asymp m\) in all cases, with \(k\asymp m^{11}\log m,\ b\asymp k,\ 2b\le k/16\) by [C2552](Yin_C_A2552_v1.md#the-stable-letter).
The scalar coefficients of \(I-S\) are used modulo \(2^{m+1}\) in the digit factors.
They create no new labels, and all their digits are zero or one.
Consequently \(L_0,R_0\) in C2552 have polynomial total coefficient sum with a common exponent, by the label counts in C2495.
Choose a polynomially bounded integer
\[
             m_0\ge m(1+\|L_0\|_{\ell^1}+\|R_0\|_{\ell^1})^2 .
\]
This suffices for the inverse in C2495 at large \(m\), since the unperturbed inverse on the kernel is uniformly bounded by (6) and the perturbation after scaling is \(O(m^{-1})\).
The integrality and augmentation calculation of (8)–(11) there works separately at every \(m\).
In particular \(G\) has kernel \(E_J\) of trace \(J\ge3k/4\), \(A_0\) acts by \(2^{-m}\) there and \(H_J\ge fG\).
The gap on the complement follows by the same section argument of (10) there.
For existence of the least integer it suffices that the complement be nonzero and the gap be positive for each \(m\).

### The regular upper bound

Keep the notation \(P=2I-N,\ D_0=I+N^m,\ D_1=D_0P\) of C2552, with \(N\) the digit shift and \(M_0=P^{-1}D_0\).
Thus \(1/2\le\|D_1\|\le6\) and \(\|M_0\|\le2\).
A bar denotes augmentation.
The identity \(P M_0 P=D_1\) and the choice of \(m_0\) give
\[
       m_0^{-2}\bar L M_0\bar R=W_1^*D_1W_2+O(m^{-1}).
\]
For the repeated range projection \(\Pi\) of \(S_*\), the rows \(W_i\Pi\) have orthogonal initial spaces and squared norms \(\|\pi_{22}\|\).
As in [C2554](Yin_C_A2554_v1.md#the-leading-coefficient-of-the-regular-threshold), the norm of the compression to \(\Pi\) of \(\operatorname{sym}(W_1^* D_1 W_2)\) is at most \(\|D_1\|\,\|\pi_{22}\|\), where \(\operatorname{sym}(A)=A+A^*\).
The other connector \(\operatorname{sym}(LM_0R)\) costs at most \(2T^*T\) in absolute quadratic form.
Set \(e_m=n^{-1}+m^{-1}\).
Retaining the positive \(2^{-m}I\) of C2552 (2) gives
\[
     A_0\ge 2^{-m} I-2T^*T
             -m_0^2\big(\|D_1\|/16+O(e_m)\big)S_*^2 .
\]
Since \(H_J\ge fG\), rounding a sufficient coefficient up to the nearest integer gives
\[
                  \beta_* /m_0^2\le \|D_1\|/(16 f)+O(e_m).           \tag{7}
\]
Also \(\beta_*>0\) for large \(m,n\) by the negative direction calculation below with coefficient zero.
This yields a polynomial upper bound for the coefficient sum of \(X\) by C2552 (2), since \(P^{-1}\) has polynomial total entry sum.

### A finite matrix of test columns

For each of the \(2b\) selected copies take its first position.
Write \(I_0\) for the corresponding coordinate inclusion, ordered by \(W_1\) then \(W_2\), and set
\[
  W=\binom{W_1}{W_2},\qquad T_0=\binom{L_0^*}{R_0},\qquad
  P_0=\operatorname{diag}(P^*,P),\qquad T=T_0+m_0P_0 W .
\]
Let \(I_1\) send each selected coordinate to the column of sixteen ones in its own copy, zero elsewhere.
Thus \(I_1^*I_1=16 I\) and \(WI_1=I\).
Use
\[
   J_0=(2n)^{-8} I_0 (Z_m I_{2b}),\qquad
   J_1=J_0-m_0^{-1}W^*P_0^{-1}T_0 J_0 .
\]
All entries have polynomially many labels in total, counted over all positions.
In the regular representation and in \(\sigma\), we have
\[
  \begin{split}
       \|J_1\|&=O(n^{-8}),\qquad \|J_1-J_0\|=O(m^{-1}n^{-8}),\\
       \|TJ_1\|&=O(m^{-1}n^{-8}),\qquad S_* J_1=I_1+O(e_m).          \tag{8}
  \end{split}
\]
Indeed \(WJ_0=0,\ WW^*=I\), so \(TJ_1=-m_0^{-1}T_0 W^*P_0^{-1}T_0 J_0\).
Use \(\|P_0^{-1}\|\le1\) and the defining lower bound for \(m_0\).
The estimate for \(S_* J_0\) follows from the normalized first column and \(BZ_m=I+O(m^{-1})\) in each separate copy, and \(\|S_*\|=O(n^8)\) in both norms.

Apply C2552 (2), first with zero correction.
The first two terms of \(J_1^* A_0 J_1\) have bounded norm by (8), and the connector with \(M_0\) costs at most \(2\|TJ_1\|^2\).
For the remaining term use \(WS_*J_1=I+O(e_m)\).
In both representations
\[
       m_0^{-2}J_1^* A_0 J_1=
                 \begin{pmatrix}0&D_1\\D_1^*&0\end{pmatrix}+O(e_m),
       \qquad J_1^*H_JJ_1=16F I_{2b}+O(e_m).                       \tag{9}
\]
The second equality uses \(I_1^*(F I_k)I_1=16F I_{2b}\), without moving \(F\) through a group matrix.
Since the first main term has minimum at most \(-1/2\), the regular formula proves \(\beta_*>0\) as used above.
Together (7) and (9) give \(\|J_1^* X J_1\|_{\rm reg}=O(m_0^2)\).

### Finishing the two estimates

Compress the formula in \(\sigma\) to the vector \(\zeta\) in each of the \(2b\) coordinates.
We get
\[
  m_0^{-2}\varphi(J_1^* X J_1)=
                \begin{pmatrix}0&D_1\\D_1^*&0\end{pmatrix}
                 +16\varphi(F)\beta_* m_0^{-2} I_{2b}+O(e_m) .
\]
The block matrix has minimum \(-\|D_1\|\) with multiplicity at least \(b/(m+1)\), from the identical chains.
On this eigenspace the whole right side is at most \(-c v^2+C_1 e_m\) in quadratic form for fixed \(c,C_1>0\), by (3), (7), \(0\le\varphi(F)\le f\) and \(\|D_1\|\ge1/2\).
Whenever \(C_1 e_m\le c v^2/2\), the squared trace norm of order two of its negative part is at least \(c'v^4 k/m\).
Indeed the compression of the negative part dominates \(cv^2/2\) times that projection.

Suppose \(\Delta\le k\), as larger values already satisfy both bounds.
In (5) the case \(h=0\) is now excluded, and \(d\le\Delta,\ h\le4\Delta\).
We have \(M\le k^u\) for one fixed \(u\) by the polynomial counts and bounds above, independent of \(v\le v_0\) and large \(n\le m\).
Using (5) and dividing by \(m_0^4\) gives
\[
             v^4 k/m\ll (1+\log k)^3 k^{2uv/\log3}\Delta .            \tag{10}
\]
Given \(\epsilon>0\), first fix \(v>0\) small enough for \(2uv/\log3<\epsilon/2\), then fix \(n\) large enough for \(C_1/n<c v^2/4\).
For all sufficiently large \(m\), (10) yields (1).
For (2) take \(n=m\), \(v=1/\log m\).
Now \(e_m=2/m=o(v^2)\), and \(k^{2uv/\log3}\) is bounded since \(\log k\asymp\log m\).

The eigenvalue at the start implies \(\mathcal P(X)\le-3km\log(2)/4+O(k\log m)\) by the polynomial norm bound.
For these choices it cannot be used to produce bounded identity determinant by the indicated operations.
Neither the two torsion-free questions nor a general obstruction for all fixed pivots follows.

## Current assessment

[Selected decision](#decision-reviewed-inside-pivot)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T14:16 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The fixed choice for each exponent in (1), the moving choice in (2), both on the initial group, all allowed extensions and operations, and the size and spectral assertions. |
| argument | [Argument](#argument) | Tree phases, support cost (3)–(5), block selection and quantitative uniformity through (7), finite test columns, evaluated form and the losses in (8)–(10). |
| support | [C2550](Yin_C_A2550_v1.md#decision-reviewed-identity-determinant) | The candidate sequence and the role of bounded identity determinants. |
| dependency | [C2013](Yin_C_A2013_v1.md#decision-reviewed-congruence-graph) | The fixed group at modulus two with its free pair and the initial positive block of rank one with invertible entries. |
| dependency | [C2495](Yin_C_A2495_v1.md#decision-reviewed-low-spectra) | The tensor pivot, group extension, digit bounds, integral lift and the kernel dimension at (6)–(11). |
| dependency | [C2552](Yin_C_A2552_v1.md#decision-reviewed-character) | Scalar specialization (2), sizes, regular free pair endpoint and the estimate on the connector. |
| dependency | [C2553](Yin_C_A2553_v1.md#decision-reviewed-extension) | All operations, the remainder on the initial group in (3) and the metric estimate after compression. |
| dependency | [C2554](Yin_C_A2554_v1.md#decision-reviewed-free-factor) | The repeated projection compression and multiplicity from the digit chains, without its separate group assumption for the correction. |
| support | [HK15](../audits/literature/HK15/readme.md#yin) | The normalization and positive definiteness of the spherical functions in v2, (2.4) and the paragraph before Theorem 3.1, proved directly in the indicated range. |

### Decision reviewed-inside-pivot

| Field | Value |
| --- | --- |
| date | 2026-12-30T14:21 |
| status | proved |
| reason | I checked that the finite test uses the whole original group and that the constants in the inverse approximation, label count and weighted compression are uniform in the indicated ranges. I accept R2535 for both choices. Taking the exponent at most one half also ensures divergence in the fixed-block case. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The fixed choice for each exponent in (1), the moving choice in (2), both on the initial group, all allowed extensions and operations, and the size and spectral assertions. |
| argument | [Argument](#argument) | Tree phases, support cost (3)–(5), block selection and quantitative uniformity through (7), finite test columns, evaluated form and the losses in (8)–(10). |
| support | [C2550](Yin_C_A2550_v1.md#decision-reviewed-identity-determinant) | The candidate sequence and the role of bounded identity determinants. |
| dependency | [C2013](Yin_C_A2013_v1.md#decision-reviewed-congruence-graph) | The fixed group at modulus two with its free pair and the initial positive block of rank one with invertible entries. |
| dependency | [C2495](Yin_C_A2495_v1.md#decision-reviewed-low-spectra) | The tensor pivot, group extension, digit bounds, integral lift and the kernel dimension at (6)–(11). |
| dependency | [C2552](Yin_C_A2552_v1.md#decision-reviewed-character) | Scalar specialization (2), sizes, regular free pair endpoint and the estimate on the connector. |
| dependency | [C2553](Yin_C_A2553_v1.md#decision-reviewed-extension) | All operations, the remainder on the initial group in (3) and the metric estimate after compression. |
| dependency | [C2554](Yin_C_A2554_v1.md#decision-reviewed-free-factor) | The repeated projection compression and multiplicity from the digit chains, without its separate group assumption for the correction. |
| support | [HK15](../audits/literature/HK15/readme.md#yin) | The normalization and positive definiteness of the spherical functions in v2, (2.4) and the paragraph before Theorem 3.1, proved directly in the indicated range. |
| review | [R2535](../audits/reviews/Yin_R_A2535_v1.md#finding) | Independent review through (10), including the spherical function, the two growth regimes, the placement of the free pair, the original inputs and the scope of the conclusion. |

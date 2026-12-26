---
author: Yin
---

# A wide random row space determines diagonal changes up to a scalar

<a id="statement"></a>
## Uniformity at each scale and over all diagonals

Let \(X\) have zero diagonal and the [independent Hermitian strict uppers](../tasks/Yin_T_F0013_v2.md#input-model) of mean zero and second absolute moment \(1/n\), with (L-off).
Write \(\nu_t\) for the number of singular values strictly above \(t\).
Fix \(0<\eta<1/20\).
There is a constant \(\kappa>0\) depending only on \(\eta\) with the following property.
Fix \(0<\kappa_0\le\kappa\), \(A,K<\infty\), and at most \(e^{An}\) pairs of disjoint row and column sets \(I,J\) with
\[
           k=|I|\in[\kappa_0 n,\kappa n],\qquad |J|\ge n/4 .
\]
The list may repeat sets and is specified by independent data.
For each choice let
\[
                       U=X_{I,J}+H,\qquad \|H\|\le K ,
\]
where the translation \(H\) is given by the independent data and entries outside the unordered rectangle.

With failure at most \(e^{-c n}\), for all large \(n\), on all these tests simultaneously, every complex diagonal \(P=\operatorname{diag}(p_l)_{l\in J}\) and all \(t\ge0\) satisfy
\[
     \nu_t\binom{U}{UP}\le3k/2
       \quad\Longrightarrow\quad
      \exists z\in\mathbb C:\quad
                \#\{l:|p_l-z|> C(1+\|P\|)t\}\le\eta n .               \tag{1}
\]
Here \(c,C>0\) depend on the fixed parameters only and the eventual size may depend on the array laws.
The same is true with \(\bar X\) in place of \(X\).
The diagonal may use the tested entries.
This is a uniqueness test for a sitewise comparison in the [planar almost-sure problem](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg).

<a id="argument"></a>
## Large subrectangles

Put \(\lambda=\eta/10\).
Take \(\kappa<\min(\lambda/100,1/1000)\).
All estimates below allow the indicated list cost, and we condition on the data defining the rectangle translations when testing each fixed choice.
Common events about the original array are imposed without conditioning upon them.

Except with exponentially small failure, uniformly on the list,
\[
   \begin{split}
   &s^\downarrow_{k-\lfloor k/16\rfloor}(U_{:,J_0})\ge c_0
                                  &&(|J_0|\ge\lambda n,\ J_0\subseteq J),\\
   &\nu_{3+K}(U)\le k/16 .
   \end{split}                                                         \tag{2}
\]
For the second use the [upper singular count](Yin_C_F0547_v1.md#argument) on \(X\), with a fixed fraction smaller than \(\kappa_0/16\), and compression.
For the first we recall the [copied-column argument](Yin_C_F0414_v1.md#rectangle) with the translated outputs.

Take \(\rho>0\) sufficiently small depending on \(\kappa_0\).
For a vector \(v\) with at least \(\rho n\) coordinates of modulus at least one, consider the row \(v^{\mathsf T}U_{:,J_0}\).
Uniformly in \(v\) its norm exceeds \(c_1\sqrt n\) for some \(c_1>0\) with the required probability.
Indeed if the norm is small, \(\lfloor\lambda n/2\rfloor\) good columns have both real components below a small fixed bound in modulus, by the [row concentration test (6)](Yin_C_F0398_v1.md#proof) with its deterministic exceptional columns.
To see the uniform estimate, enumerate the tested columns and use countable approximation with half the input threshold and twice the output bounds.
At each fixed parameter the small-output probability on each column is below \(1/(4L)\) for any prescribed fixed \(L\) by choosing the bound small enough, using a containing disk and allowing a translation.
The [copied-row count](Yin_C_F0547_v1.md#exterior) applies with the \(2k\) real variables in \(v\), since the translation of the matrix produces a term still linear in \(v\).
With \(L\) copies the pattern count is at most \(\sum_{j\le 2k}\binom{4(L+1)n}{j}\) against the permutation factor \((2/(L+1))^{\lfloor\lambda n/2\rfloor}\).
The gap \(2\kappa<\lambda/2\) lets us take \(L\) sufficiently large for all the desired unions.
There is no conditioning on success of the original singular count.

If there were a left small-singular space of dimension at least \(k/16\), use the projection \(Q\) onto its conjugate for testing \(v^{\mathsf T}U_{:,J_0}\).
At least \(k/32\) diagonal entries of \(Q\) are at least \(1/32\), by the trace.
For a standard complex Gaussian column \(g\) at each such coordinate the probability that \(|(Qg)_i|\ge 1/8\) is at least \(e^{-1/2}\).
Thus for some choice \(\|Qg\|\le C_0\sqrt n\) and at least \(\rho n\) coordinates have this size, by the expected count and Markov with \(C_0\) sufficiently large.
Testing \(8Qg\) contradicts the preceding lower bound for sufficiently small \(c_0\).
This gives (2).

<a id="quadratic"></a>
## A test on four columns

The following event holds with exponentially small failure for any fixed \(l_0,L_0,R_0>0\).
Consider \(k\)-by-four matrices \(Z\) with \(\|Z\|_{\rm HS}\le R_0\) such that for some \(E\subseteq I\)
\[
                     Z_E^*Z_E\succeq l_0 I_4,\qquad
                   \max_{i\in E}\|Z_i\|\le L_0/\sqrt n .
\]
For each column \(u_l\) of \(U\), arrange the four entries of \(\sqrt n Z^{\mathsf T}u_l\) in a two by two matrix \(F_l(Z)\) by rows.
Given a fixed \(R_1<\infty\), there is a fixed \(\epsilon>0\) such that **no** such \(Z\) has at least \(n/6\) columns with
\[
                       \|F_l(Z)\|_{\rm HS}\le R_1,\qquad
                                 s_{\min}(F_l(Z))\le\epsilon .          \tag{3}
\]

First fix a net center inside this matrix class and a corresponding \(E\).
At that center, for all but \(o(n)\) deterministic columns the part from \(X\) on \(E\) couples at each fixed accuracy to a centered realified Gaussian of matching real covariance, by the [row comparison](Yin_C_F0399_v1.md#cross).
Indeed the summands in the scaled output are bounded by \(L_0|X_{il}|\), so the (L-off) argument there applies uniformly.
The complex covariance is between \(l_0 I_4\) and \(R_0^2 I_4\).
The other entries of the column and the prescribed translation simply add an independent shift.
For such a Gaussian with any shift, the probability of absolute determinant at most \(v\) in this arrangement is at most \(C_2\sqrt v\).
Here is a direct proof allowing singular real covariance.
Represent the Gaussian as \(T g\) with \(g\) a standard real eight-vector, \(TT^*\succeq l_0 I_4\).
If \(D\) is the symmetric matrix representing the determinant quadratic, the symmetric coefficient matrix \(T^{\mathsf T}DT\) has norm at least \(l_0\|D\|\) by a bounded right inverse.
Some real unit vector has quadratic value bounded below in modulus by a fixed positive number, testing the coordinate directions and their normalized pair sums.
Condition on all Gaussian directions orthogonal to that vector.
The remaining quadratic has the same nonzero leading coefficient regardless of the shift, so one of its two complex roots must be within \(C_3\sqrt v\) of the real Gaussian variable on the event in question.
The bounded one-dimensional density proves the estimate.

Consequently at a fixed net center the probability of the two bounds in (3) with the relaxed thresholds \(R_1+1,2\epsilon\) is at most \(C_4\sqrt\epsilon\) on good columns.
Use coupling accuracy \(\epsilon\), so the Gaussian event requires determinant at most \(3(R_1+2)\epsilon\), with coupling error probability taken below \(\epsilon\) for large \(n\).
The tested columns are independent.

Take a net of mesh \(c_2\epsilon\) inside the class in Hilbert–Schmidt norm, of size at most \((C_5/\epsilon)^{8k}\) by packing.
The [uniform leakage estimate](Yin_C_F0399_v1.md#proof), applied to the four zero-extended changes of columns after conjugation, and the bound \(\|H\|\le K\) show that the changes of \(F_l\) have norm at most \(\epsilon\) outside \(n/100\) columns for \(c_2\) sufficiently small.
For the deterministic part use the squared norm sum and Markov over columns.
For a violation there must therefore be at least \(n/8\) good columns meeting the relaxed conditions at a net center.
Use the union bound with the net, at most \(2^n\) column sets and the list.
The probability factor is at most \((C_4\sqrt\epsilon)^{\lfloor n/8\rfloor}\).
Since \(8\kappa<1/16\), this gives the claimed exponential bound by choosing \(\epsilon\) sufficiently small.
All estimates are uniform over the allowed \(H\).

<a id="directions"></a>
## Row rank for different column weights

Give every \(l\in J\) a unit vector \((a_l,b_l)\in\mathbb C^2\).
Suppose for every unit row \((\alpha,\beta)\) at least \(\lambda n\) of the columns have
\[
                            |\alpha a_l+\beta b_l|\ge 1/100 .           \tag{4}
\]
We claim for a sufficiently small fixed \(\gamma>0\) that
\[
       \nu_\gamma
          \begin{pmatrix}U\operatorname{diag}(a_l)\\
                          U\operatorname{diag}(b_l)\end{pmatrix}
                                                               >3k/2   \tag{5}
\]
simultaneously for all such choices on the preceding events, with the constants in the four-column test fixed below.

Otherwise the transpose of the stack is small, of norm at most \(\gamma\), on a subspace of dimension at least \(k/2\).
Restrict both halves to the low right singular space of \(U^{\mathsf T}\) at \(3+K\).
This costs at most \(k/8\) dimensions by (2).
Take an isometry \(\binom{V_1}{V_2}\) onto a remaining subspace of dimension \(d\ge k/4\).
The \(2\)-by-\(2\) Gram matrix of \(V_1,V_2\) in Hilbert–Schmidt inner product divided by \(d\) has smallest eigenvalue bounded below by \(c_3>0\).
Indeed make any unitary change on the two halves, changing the weight rows by the inverse so the tested linear forms do not change.
Condition (4) persists.
In these coordinates, if \(\|V_1\|_{\rm HS}^2\le d/4\), take \(J_0\) where \(|b_l|\ge1/100\).
Then
\[
 \begin{split}
   (1/100)\|U_{:,J_0}^{\mathsf T} V_2\|_{\rm HS}
                      &\le\gamma\sqrt d+(3+K)\|V_1\|_{\rm HS},\\
   \|U_{:,J_0}^{\mathsf T} V_2\|_{\rm HS}
                      &\ge c_0\sqrt{d-\|V_1\|_{\rm HS}^2-k/16}.
 \end{split}
\]
The lower bound uses (2) and \(\|V_2\|\le1\) on the discarded singular space.
For \(\gamma\) sufficiently small this bounds the first squared Hilbert–Schmidt norm below by \(c_3d\) in all coordinates, proving the assertion.

Take two independent standard complex Gaussian vectors \(g_1,g_2\) of length \(d\) and put
\[
             Z=d^{-1/2}
                  [V_1g_1,V_2g_1,V_1g_2,V_2g_2] .
\]
There are choices with
\[
   \|g_j\|\le 2\sqrt d,\qquad
   \|Z\|_{\rm HS}\le 3,\qquad Z_E^*Z_E\succeq(c_3/4)I_4,\qquad
                     \|Z_i\|\le L_0/\sqrt n\quad (i\in E)              \tag{6}
\]
for a fixed large \(L_0\) and some \(E\).
Indeed the expected Gram matrix consists of two copies of the preceding normalized Gram matrix.
Each entry has variance \(O(1/d)\) by the Gaussian second and fourth moments and \(\|V_j\|\le1\).
Thus the full Gram matrix has least eigenvalue at least \(c_3/2\) with probability tending to one.
The vector norm bounds give the stated Hilbert–Schmidt bound.
Also \(\mathbb E\|Z_i\|^4\le C/d^2\), so the expected squared norm lost on rows above the cap is at most \(C n k/(L_0^2 d^2)\).
Take \(L_0\) large in terms of \(\kappa_0,c_3\) and apply Markov.

On such a choice, \(\sum_l\|F_l(Z)\|_{\rm HS}^2\le9n(3+K)^2\) by the low space restriction.
By the small norm of the stack transpose on the isometry,
\[
                 \sum_l\|F_l(Z)(a_l,b_l)^{\mathsf T}\|^2
                                                           \le 8n\gamma^2 .
\]
Thus (3) holds on at least \(n/6\) columns for any sufficiently large fixed \(R_1\) and the corresponding \(\epsilon\), by taking \(\gamma\) sufficiently small afterwards.
Here the Gram lower bound and \(L_0\) were uniform for all small enough \(\gamma\).
This contradicts the four-column test and proves (5).

<a id="normalization"></a>
## The relative scale

For \(t>0\) let \(R\ge0\) be the smallest disk radius covering \(\lceil\eta n/4\rceil\) of the \(p_l\), allowing the value zero for coincident entries.
Choose a center \(z_0\) attaining the minimum, of modulus at most \(2\|P\|\), since \(R\le\|P\|\).
Set
\[
             S=\max\{R,M(1+\|P\|)t\},\qquad
             v_l=(p_l-z_0)/S,\qquad
            (a_l,b_l)=(1,v_l)/\sqrt{1+|v_l|^2}
\]
with a fixed large \(M\).
We may assume \(t<\gamma/4\), since for larger \(t\) (1) follows immediately by taking a sufficiently large \(C\).
From the premise of (1) the matrix in (5) has a rank at most \(3k/2\) approximation of norm error at most
\[
                      t\big(1+(1+|z_0|)/S\big)\le t+2/M .
\]
Indeed subtract \(z_0\) times the first half from the second and divide the latter by \(S\), then scale the columns by \(a_l\).
Choose \(M\) so the bound is below \(\gamma\).

Hence (4) fails for some unit row.
If \(|\alpha|\ge4/5\), all the \(\lceil\eta n/4\rceil\) points with \(|v_l|\le1\) satisfy (4) by \(|\beta|\le3/5\), an impossibility.
Otherwise \(|\beta|>3/5\), and every point failing the modulus bound satisfies
\[
                      |v_l|\le 2,\qquad |v_l+\alpha/\beta|<1/10 .
\]
This follows by the triangle inequality and then division by \(|\beta|\).
All but fewer than \(\lambda n\) points are therefore in one disk of radius \(S/10\) in the original coordinates.
If \(S=R>0\) this contradicts minimality of \(R\).
Thus \(S=M(1+\|P\|)t\), giving (1).
For \(t=0\) use the already simultaneous assertion for all positive \(t\) and pass to a limit of centers as \(t\downarrow0\) at fixed size, retaining a common subset by finiteness.
All existential tests here can be made Borel by [real quantifier elimination](../audits/literature/Cos00/readme.md#ordered-real-field).
This completes the proof.

## Current assessment

[Selected decision](#decision-diagonal-reviewed)

## Assessment history

### Decision diagonal-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T05:14 |
| status | open |
| reason | A small singular count on a stack forces a common scalar outside a fixed column fraction. The uniform estimates for sample-dependent diagonals await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Diagonal changes](#statement) | All right diagonals and scales and all listed translated rectangles. |
| argument | [Large restrictions](#argument) | Uniform lower singular count on column subsets and common upper count. |
| support | [Four columns](#quadratic) | Real Gaussian quadratic estimate, fixed meshes and independent columns. |
| support | [Weights](#directions) | From low rank to a joint Gram lower bound and a contradiction. |
| support | [Relative scale](#normalization) | Projective normalization and passage to exact rank. |
| support | [Array model](../tasks/Yin_T_F0013_v2.md#input-model) | Independence, scaling and off-diagonal tails. |
| support | [Task](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Unmodified planar problem. |
| dependency | [High directions](Yin_C_F0547_v1.md#argument) | Full input singular count with exponential failure. |
| dependency | [Wide rectangle](Yin_C_F0414_v1.md#rectangle) | Translated version of the row and random direction arguments. |
| dependency | [Concentration](Yin_C_F0398_v1.md#proof) | Uniform disk tests on the good columns. |
| dependency | [Copies](Yin_C_F0547_v1.md#exterior) | Independent copies and pattern counts. |
| dependency | [Row coupling](Yin_C_F0399_v1.md#cross) | Fixed-dimensional real Gaussian comparison. |
| dependency | [Leakage](Yin_C_F0399_v1.md#proof) | Transfer from an input mesh off a small fraction of columns. |
| dependency | [Real formulas](../audits/literature/Cos00/readme.md#ordered-real-field) | Borel sets of finite-size tests. |

### Decision diagonal-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T05:19 |
| status | proved |
| reason | The independent review verifies the simultaneous approximation of the diagonal by a scalar, at zero and at arbitrary positive scale. The translation is specified off the tested rectangle. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Diagonal changes](#statement) | All right diagonals and scales and all listed translated rectangles. |
| argument | [Large restrictions](#argument) | Uniform lower singular count on column subsets and common upper count. |
| support | [Four columns](#quadratic) | Real Gaussian quadratic estimate, fixed meshes and independent columns. |
| support | [Weights](#directions) | From low rank to a joint Gram lower bound and a contradiction. |
| support | [Relative scale](#normalization) | Projective normalization and passage to exact rank. |
| support | [Array model](../tasks/Yin_T_F0013_v2.md#input-model) | Independence, scaling and off-diagonal tails. |
| support | [Task](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Unmodified planar problem. |
| dependency | [High directions](Yin_C_F0547_v1.md#argument) | Full input singular count with exponential failure. |
| dependency | [Wide rectangle](Yin_C_F0414_v1.md#rectangle) | Translated version of the row and random direction arguments. |
| dependency | [Concentration](Yin_C_F0398_v1.md#proof) | Uniform disk tests on the good columns. |
| dependency | [Copies](Yin_C_F0547_v1.md#exterior) | Independent copies and pattern counts. |
| dependency | [Row coupling](Yin_C_F0399_v1.md#cross) | Fixed-dimensional real Gaussian comparison. |
| dependency | [Leakage](Yin_C_F0399_v1.md#proof) | Transfer from an input mesh off a small fraction of columns. |
| dependency | [Real formulas](../audits/literature/Cos00/readme.md#ordered-real-field) | Borel sets of finite-size tests. |
| review | [Independent review](../audits/reviews/Yin_R_F0556_v1.md#finding) | Independent review of numerical uniqueness of a right diagonal on a wide translated rectangle. |

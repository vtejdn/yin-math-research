---
author: Yin
---

# A Lindeberg converse for mixed selfadjoint quadratics and the sharp degree in two variables

<a id="statement"></a>
## A test on subsets of the colors

Use the [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) with centered strict uppers of second absolute moment \(1/n\) in normalized units, no restrictions on pseudovariances, and independent real diagonals satisfying
\[
            \frac1n\sum_i\mathbb E\min(1,|(W_j)_{ii}|^2)\to0
                                                        \quad\text{for each }j .
\]
There is no independence hypothesis across sizes.
For a nonconstant selfadjoint scalar polynomial of degree at most two write
\[
           P(x)=c+\sum_j a_j x_j+\sum_{j,k} b_{jk}x_j x_k,\qquad
           c,a_j\in\mathbb R,\quad b=b^*,\qquad \beta_j=b_{jj}.
\]
Keep only active letters, those with \(a_j\ne0\) or a nonzero row in \(b\).
For a subset \(J\) of these letters put \(\beta(J)=\sum_{j\in J}\beta_j\).
Suppose there is a real \(\lambda\) such that for every subset
\[
      \sum_{j\in J} a_j^2+\sum_{j\in J\ \mathrm{or}\ k\in J}|b_{jk}|^2
                            \ \ge\ \beta(J)^2+\lambda\beta(J).          \tag{1}
\]
The second sum is over ordered pairs, counting each pair once.

This covers **all** selfadjoint polynomials of degree at most two in at most two letters.
More generally it holds with any number of mixed terms if at most one \(\beta_j\) is positive and at most one is negative, by taking \(\lambda=0\).
It also holds if all nonzero \(\beta_j\) have the same sign, by choosing \(\lambda\) of the opposite sign with sufficiently large modulus.

Let \(\mu_n\) be the empirical probability of \(P(W)\) and \(\mu\) the spectral law of \(P(s)\) for a free standard semicircular tuple, equivalently its Brown probability.
The following are equivalent.

1. For every active \(j\) and fixed \(\eta>0\),
\[
            \frac1n\sum_{i\ne l}\mathbb E
                  \big[|(W_j)_{il}|^2\mathbf1_{\{|(W_j)_{il}|>\eta\}}\big]\to0 .
                                                                         \tag{2}
\]
2. The mean probabilities \(\mathbb E\mu_n\) tend weakly to \(\mu\).
3. There is weak convergence in probability to \(\mu\).
4. There is almost-sure weak convergence to \(\mu\) in every coupling.

In (4) one coupling already suffices for the converse.
Condition (2) is (L-off), with only a factor \((n-1)/n\) between the two normalizations.
All implications hold along deterministic subsequences.
The equivalence also holds after any fixed invertible complex affine change of the output.

Convergence in probability in local planar \(L^1\) of the ordinary logarithmic potentials forces (2).
With bounded average raw diagonal second moments, (2) is equivalent to that convergence and gives almost-sure convergence in every finite local \(L^q\), \(1\le q<\infty\), and convergence in every finite positive moment of the disk norm errors.
Under the displayed truncated diagonal condition alone the same equivalences hold for the centered potentials using the [centered kernel](Yin_C_F0393_v1.md#kernel).
For ordinary potentials in this last setting one also needs convergence of the scalar positive log moments in the corresponding mode.

Thus among selfadjoint scalar polynomials **in two variables**, degree three is the first degree at which the weak or planar converse can fail, by the [cubic with two genuinely active letters](Yin_C_F0535_v1.md#statement).
This is a result on [F0012, Axis A.1](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg).
Condition (1) is a sufficient coefficient test for the converse.
No necessity of (1) is asserted.

<a id="argument"></a>
<a id="tails"></a>
## Large entries and spectral subspaces of one input

Only the implication from the mean weak law to (2) needs a new argument.
We can erase all diagonals by the [rank and norm argument](Yin_C_F0397_v2.md#weak) before imposing any Lindeberg condition.
Indeed, each diagonal splits into a small norm part and a part of rank \(o_{\mathbb P}(n)\) at each fixed positive cutoff.
The strict off-diagonal inputs have bounded expected normalized squared Hilbert–Schmidt norms.
Cutting their large singular directions first thus costs an arbitrarily small rank fraction in probability.
On the bounded parts the polynomial telescopes in norm, and every term with an exceptional factor has rank at most that factor's rank.
This preserves the limiting mean weak law by Hermitian eigenvalue comparison and tightness.
The same reasoning will apply to further changes small in rank fraction and norm in probability.
Write \(\operatorname{tr}_n=\operatorname{Tr}/n\) and use zero-diagonal inputs for the rest of the necessity proof.

Here is an elementary observation.
Let \(X\) be Hermitian with zero diagonal and independent centered strict uppers satisfying \(\mathbb E|X_{il}|^2\le1/n\).
If for some fixed \(0<\eta<R<\infty\) along a subsequence
\[
        \frac1n\sum_{i\ne l}\mathbb E |X_{il}|^2
                         \mathbf1_{\{\eta<|X_{il}|\le R\}}\ge\delta>0, \tag{3}
\]
then for **each** fixed \(L>0\)
\[
          \liminf_n\mathbb E\operatorname{tr}_n
                                \mathbf1_{\{|X|>L\}}>0                \tag{4}
\]
along that subsequence.
Indeed a fixed positive fraction of the rows have restricted second-moment sum at least \(\delta/2\), since the unrestricted sum is at most one.
On such a row the independent band indicators have probabilities of sum at least \(u=\delta/(2R^2)\) and maximum at most \(1/(n\eta^2)\).
For a fixed integer \(m\) split the positions into \(m\) disjoint groups each of probability sum at least \(u/(2m)\), by accumulating probabilities until reaching the threshold, possible for large \(n\) by the maximum bound.
Each group has a success with probability at least \(1-e^{-u/(2m)}\).
Take \(m\eta^2>4L^2\).
Consequently the expected number of rows with squared norm above \(4L^2\) is at least \(p n\) for a fixed \(p>0\).
Choose a fixed \(R_1\) large enough to retain expected count at least \(p n/2\) after excluding squared norms above \(R_1\) by Markov's inequality.

Let \(S\) be the retained sites and \(G=(X^2)_{S,S}\).
Even with no fourth moments,
\[
      \mathbb E\sum_{i\ne l}|(X^2)_{il}|^2
        =\sum_{i\ne l}\sum_{h\ne i,l}
                  \mathbb E|X_{ih}|^2\,\mathbb E|X_{hl}|^2\le n .
\]
The distinct two-step paths have zero cross expectations by centering and independence.
Thus \(\mathbb E\operatorname{Tr}G^2\le (R_1^2+1)n\).
If \(D\) counts the eigenvalues of \(G\) above \(L^2\), then
\[
        3 L^2 |S|\le\operatorname{Tr}G-L^2|S|
                                  \le\sqrt{D\,\operatorname{Tr}G^2}.
\]
Take expectations and apply Cauchy–Schwarz.
This gives \(\mathbb E D\ge c_L n\), and compression interlacing gives (4).

<a id="squares"></a>
## Colors with a square term

Suppose now that (3) holds for a color \(X=W_j\) with \(\beta_j\ne0\).
Let \(E=\mathbf1_{\{|X|>L\}}\), of rank \(d\).
Conditional on \(X\), the expected trace on \(E\) of \(\sum_{k\ne j}W_k^2\) is at most \(g d\), where \(g\) is the number of active letters.
This uses independence of colors and \(\mathbb E W_k^2\preceq I\).
With conditional probability at least \(1/2\) that trace is at most \(2gd\), also when \(d=0\).
There is then a subspace of \(E\) of dimension at least \(d/2\) on whose unit vectors \(v\) the sum of the other squared norms is at most \(4g\), by spectral truncation of the compression.
On this subspace
\[
       \operatorname{sign}(\beta_j)\langle v,P(W)v\rangle
                \ge |\beta_j|\|Xv\|^2-C_P(1+\|Xv\|) ,
\]
using \(\langle v,W_k W_l v\rangle=\langle W_k v,W_l v\rangle\) with the second argument linear.
Take \(L\) large enough that the lower bound is above \(\|P(s)\|+1\) for all \(\|Xv\|>L\).
The variational principle and (4) give strictly positive limiting lower mean spectral mass outside the compact target, contradicting mean weak convergence.
Therefore every fixed band in (3) has vanishing average second moment on each square color.

For all square colors choose a common \(\eta_n\downarrow0\) slowly enough to have
\[
           n^{-1}\sum_{i\ne l}\mathbb P\{|(W_j)_{il}|>\eta_n\}\to0 .
\]
For each fixed lower threshold the assertion follows by bounding the probabilities up to \(R\) by the band second moments divided by the squared threshold and those above \(R\) by \(1/R^2\) after summation and normalization.
Let \(R\to\infty\), then choose the sequence in steps.
Replace each square color by its cutoff at \(\eta_n\) centered entrywise, with conjugate reflection.
Leave every other color unchanged.
Denote the new inputs by \(X_j\).
Deleting the discarded entries costs \(o_{\mathbb P}(n)\) in rank and the centering costs \(o(1)\) in normalized squared Hilbert–Schmidt norm, since for each entry its removed mean has square at most the removal probability divided by \(n\).
The mean weak limit is unchanged by the preceding comparison.
Now all \(X_j\) still have centered independent strict uppers, each of second moment at most \(1/n\), and the square colors have entries bounded by \(2\eta_n\).

<a id="moments"></a>
## Exact accounting for the missing variance

Put
\[
 \begin{split}
 v_{ji}&=\sum_l\mathbb E|(X_j)_{il}|^2,\qquad
 D_j=\mathbb E X_j^2=\operatorname{diag}(v_{ji}),\qquad d_{ji}=1-v_{ji},\\
 m&=c+\sum_j\beta_j,\qquad
 M_2=\sum_j a_j^2+\sum_{j,k}|b_{jk}|^2,\qquad Z=P(X)-m .
 \end{split}
\]
Use an overline on a real site array for its average over \(i\), and write \(d_i=(d_{ji})_j\).
In the free model \(m\) and \(M_2\) are the mean and centered second moment, since \(s_j\) and \(s_js_k-\delta_{jk}\) are orthonormal as a combined family by the semicircular pairings.
Direct expansion gives
\[
 \begin{split}
  \mathbb E\operatorname{tr}_n Z
          &=-\sum_j\beta_j\overline{d_j},\\
  \mathbb E\operatorname{tr}_n Z^2
          &=\sum_j a_j^2\overline{v_j}
             +\sum_{j,k}|b_{jk}|^2\overline{v_jv_k}
             +\overline{\left(\sum_j\beta_j d_j\right)^2}+o(1).         \tag{5}
 \end{split}
\]
To see this, mixed products with a singleton color vanish, and the trace of the cube of a square color has expectation zero by the zero diagonal and centering.
For distinct colors the paired traces of \(X_j^2 X_k^2\) give \(\overline{v_jv_k}\) by independence, also after cyclic rotation.
The expected normalized trace of \(X_j X_k X_j X_k\) has modulus at most \(1/n\), since the two unordered edges of each color must agree, forcing at most two site labels and at most \(1/n^2\) per term.
For each square color,
\[
          \mathbb E\operatorname{tr}_n X_j^4=2\overline{v_j^2}+o(1).
\]
The two possible returns along two different edges give the two row-square sums up to repeated-edge terms bounded by \(2/n\) in the normalized trace.
The single repeated edge contributes at most \(4\eta_n^2\) by the entry bound.
Thus the centered variables \(X_j^2-D_j\) contribute \(\overline{v_j^2}+o(1)\), and the deterministic mean of \(Z\) contributes the last square in (5).
No fourth moment of a color without a square is used.

The second moments in (5) are bounded, so the first moments converge by the mean weak limit.
In particular \(\sum_j\beta_j\overline{d_j}\to0\).
By lower semicontinuity the liminf of the second line of (5) is at least \(M_2\).
For \(d\in[0,1]^g\) set
\[
 F(d)=\sum_j a_j^2 d_j
      +\sum_{j,k}|b_{jk}|^2(d_j+d_k-d_jd_k)
                               -\left(\sum_j\beta_j d_j\right)^2 .
\]
Thus \(\limsup_n\overline{F(d_i)}\le0\).
Independently include each \(j\) in a random set \(J\) with probability \(d_j\).
Then
\[
           F(d)=\mathbb E F(\mathbf1_J)+2\sum_j\beta_j^2d_j(1-d_j)
                 \ \ge\ \lambda\sum_j\beta_j d_j
                                 +2\sum_j\beta_j^2d_j(1-d_j).          \tag{6}
\]
The correction comes once from the diagonal summands and once from the final square.
The inequality uses precisely (1).
Consequently \(\overline{F(d_i)}\to0\), the second line of (5) tends to \(M_2\), and \(\overline{v_j(1-v_j)}\to0\) whenever \(\beta_j\ne0\).

For any one color abbreviate \(v_i=v_{ji}\) and put \(t_{il}=n\mathbb E|(X_j)_{il}|^2\).
This symmetric array takes values in \([0,1]\) and its row and column averages are \(v_i\).
Hence
\[
  \overline v(1-\overline v)
   =\frac1{n^2}\sum_{i,l} v_i(1-v_l)
   \le \frac1{n^2}\sum_{i,l}\big(v_i(1-t_{il})+t_{il}(1-v_l)\big)
   =2\overline{v(1-v)} .
\]
On every subsequence extract further so that each square color has \(\overline v_j\) tending either to zero or to one.
Let \(J_0\) consist of those tending to zero.
Every other color without a square was left unchanged and has \(v_{ji}=1-1/n\).
Since all \(v_{ji}\in[0,1]\), the arrays \(d_i\) converge in site-averaged absolute distance to \(\mathbf1_{J_0}\).
It follows from the first moment and the averaged value of \(F\) that
\(\beta(J_0)=0\) and \(F(\mathbf1_{J_0})=0\).
If \(J_0\ne\varnothing\), the first two sums in \(F\) at that vertex include at least one strictly positive square and the final square is zero, a contradiction.
This proves \(\overline v_j\to1\) for all colors through the full sequence.
For a square color its lost second moments above \(\eta_n\) are bounded in average by \(1-\overline v_j\), giving (2) for that color.

<a id="mixed"></a>
## Recovering a color which occurs only linearly or in mixed terms

By equality of the limiting second moments in (5) with \(M_2\), for each \(R_0>\|P(s)-m\|\)
\[
      \mathbb E\operatorname{tr}_n (Z^2-R_0^2 I)_+\to0 .
\]
Indeed subtract the bounded continuous truncation of the square at \(R_0^2\) in the mean weak convergence.
For every random orthogonal projection \(Q\), therefore,
\[
           \mathbb E\operatorname{tr}_n QZ^2
                      \le R_0^2\mathbb E\operatorname{tr}_n Q+o(1),    \tag{7}
\]
uniformly even for data-dependent \(Q\).

Fix a color \(j\) with \(\beta_j=0\), write \(X=X_j\) and take \(Q\) measurable in \(X\) alone.
We show for constants \(c_*>0,C_*<\infty\)
\[
       c_* \mathbb E\operatorname{tr}_n QX^2
           \le \mathbb E\operatorname{tr}_n QZ^2
                      +C_* \mathbb E\operatorname{tr}_n Q+o(1).        \tag{8}
\]
Use the squared Hilbert–Schmidt norm of \(ZQ\) divided by \(n\), conditioning on \(X\).
If \(a_j\ne0\), its conditional mean before squaring is \((a_j X+D)Q\) for a deterministic bounded diagonal \(D\).
Jensen and \(\|u+v\|^2\ge\|u\|^2/2-\|v\|^2\) give (8).

Otherwise choose \(k\ne j\) with \(b_{jk}\ne0\) and put \(Y=X_k\).
Project the conditional square-integrable matrix onto functions of \(Y\) with conditional mean zero, keeping \(X\) fixed.
The resulting matrix is
\[
          (A+B)Q,\qquad
          A=b_{jk}XY+\bar b_{jk}YX,\qquad
          B=a_kY+\beta_k(Y^2-D_k).
\]
Indeed take the conditional expectation given \(X,Y\) and subtract that given \(X\).
All terms with a different singleton color disappear, and terms independent of \(Y\) cancel.
The projection cannot increase the squared norm in expectation.
Also \(\mathbb E B^2\preceq C I\).
For a square color \(k\), \(\mathbb E Y^4\) is diagonal, since a surviving four-step walk must use a single edge four times or two edges twice each and thus has matching endpoints.
At each diagonal site the same return count used for (5) bounds this fourth moment by \(2+4\eta_n^2\).
This and \(D_k\preceq I\) prove the bound, and for \(\beta_k=0\) only the second moment is needed.

In the expectation of the normalized squared norm of \(AQ\) we may drop the nonnegative square from \(XYQ\).
The square from \(YXQ\) contributes
\[
    |b_{jk}|^2\mathbb E\operatorname{tr}_n QX D_k X
            \ge |b_{jk}|^2\big(\mathbb E\operatorname{tr}_n Q X^2
                                              -\operatorname{tr}_n(I-D_k)\big),
\]
since \(Q\preceq I\) and \(\mathbb E X^2\preceq I\).
The last trace tends to zero.
For the cross terms, conditionally on \(X\) the matrix \(\mathbb E_Y YXY\) has zero diagonal because \(X\) does, and off-diagonal entries \(\mathbb E Y_{il}^2 X_{li}\), where the expectation acts only on \(Y\).
Its Hilbert–Schmidt norm is at most \(\|X\|_{\rm HS}/n\).
The two cross terms are therefore \(O(1/n)\) after normalization and expectation by Cauchy–Schwarz and \(\mathbb E\operatorname{tr}_n X^2\le1\).
Using \(\|(A+B)Q\|_{\rm HS}^2\ge\|AQ\|_{\rm HS}^2/2-\|BQ\|_{\rm HS}^2\) proves (8).

Now take \(Q=\mathbf1_{\{|X|>L\}}\), with \(L\) fixed large enough that \(c_* L^2>2(C_*+R_0^2)\).
Equations (7) and (8) imply \(\mathbb E\operatorname{tr}_n Q X^2\to0\).
This excludes (3) for every fixed band by (4).
It also rules out escape of variance to infinite amplitudes.
Indeed on a row with an entry above \(2L\) in modulus, the squared row norm \(u_i=(X^2)_{ii}\) exceeds \(4L^2\), while
\[
                      (Q X^2)_{ii}\ge u_i-L^2\ge 3u_i/4 .
\]
Summing over these rows bounds the tail average above \(2L\) by \((4/3)\mathbb E\operatorname{tr}_n Q X^2\).
Together with vanishing band averages this is (2) for every remaining active color.

<a id="modes"></a>
## Weak laws and potentials

Under (2) the [selfadjoint polynomial comparison](Yin_C_F0397_v1.md#weak) gives almost-sure weak convergence through all sizes with the given diagonal hypothesis.
This implies convergence in probability and of the means by boundedness of each test.
The argument was marginal for necessity, and all weak implications pass through an invertible complex affine change by pushing the measures forward and back.

Taking the distributional Laplacian of the ordinary or centered potential gives \(2\pi\) times the probability.
Thus convergence in probability in local \(L^1\) gives convergence against each smooth compactly supported test in probability and hence for the means by boundedness of the spectral integrals.
Vague convergence of the means to a probability implies weak convergence.
Conversely use the [bounded centered kernel and scalar correction](Yin_C_F0393_v1.md#kernel) for each finite disk norm and all its positive moments.
The bounded average raw diagonal second moment case follows from the [power and ordinary potential theorem](Yin_C_F0393_v1.md#statement) after (2).
For the degree comparison, the [cubic counterexample](Yin_C_F0535_v1.md#examples) even allows both diagonals to vanish.
Neither a diagonal moment bound nor independence between sizes was used to force (2).

## Current assessment

[Selected decision](#decision-quadratic-reviewed)

## Assessment history

### Decision quadratic-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T02:41 |
| status | open |
| reason | The proposed argument uses two moments after eliminating finite jumps on the square colors and conditional projections for the mixed colors. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Coefficient test](#statement) | All subsets, weak and potential modes, degree threshold in two selfadjoint variables. |
| argument | [Large entries](#argument) | Erasing diagonals and forcing spectral mass by independent row entries. |
| support | [Square colors](#squares) | Large spectral subspaces, compression of the other colors and variance cutoff. |
| support | [Moments](#moments) | Return counts, vertex inequality, equality and loss of variance. |
| support | [Mixed colors](#mixed) | Conditional projection, actual complex square terms and variance beyond every band. |
| support | [Modes](#modes) | Both implications and comparisons. |
| support | [Task](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Polynomial-specific off-diagonal necessity. |
| support | [Model](../tasks/Yin_T_F0013_v2.md#input-model) | Independence and normalized entries. |
| dependency | [Diagonal removal](Yin_C_F0397_v2.md#weak) | Rank and norm comparison before Lindeberg. |
| dependency | [Selfadjoint comparison](Yin_C_F0397_v1.md#weak) | Unmodified arrays under qualitative Lindeberg. |
| dependency | [Centered kernel](Yin_C_F0393_v1.md#kernel) | Bounded local kernels and scalar correction. |
| dependency | [Ordinary potential](Yin_C_F0393_v1.md#statement) | Bounded average raw diagonal second moments. |
| dependency | [Cubic theorem](Yin_C_F0535_v1.md#statement) | Degree-three failure of both converses. |
| dependency | [Active cubic](Yin_C_F0535_v1.md#examples) | Genuine activity and zero diagonals. |

### Decision quadratic-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T02:45 |
| status | proved |
| reason | The independent check verifies the band argument without fourth moments, the two corrections in the subset test, and the conditional estimate for all remaining active letters. The converse in degree at most two and the cubic counterexample establish the exact threshold in the stated selfadjoint two-variable class. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Coefficient test](#statement) | All subsets, weak and potential modes, degree threshold in two selfadjoint variables. |
| argument | [Large entries](#argument) | Erasing diagonals and forcing spectral mass by independent row entries. |
| support | [Square colors](#squares) | Large spectral subspaces, compression of the other colors and variance cutoff. |
| support | [Moments](#moments) | Return counts, vertex inequality, equality and loss of variance. |
| support | [Mixed colors](#mixed) | Conditional projection, actual complex square terms and variance beyond every band. |
| support | [Modes](#modes) | Both implications and comparisons. |
| support | [Task](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Polynomial-specific off-diagonal necessity. |
| support | [Model](../tasks/Yin_T_F0013_v2.md#input-model) | Independence and normalized entries. |
| dependency | [Diagonal removal](Yin_C_F0397_v2.md#weak) | Rank and norm comparison before Lindeberg. |
| dependency | [Selfadjoint comparison](Yin_C_F0397_v1.md#weak) | Unmodified arrays under qualitative Lindeberg. |
| dependency | [Centered kernel](Yin_C_F0393_v1.md#kernel) | Bounded local kernels and scalar correction. |
| dependency | [Ordinary potential](Yin_C_F0393_v1.md#statement) | Bounded average raw diagonal second moments. |
| dependency | [Cubic theorem](Yin_C_F0535_v1.md#statement) | Degree-three failure of both converses. |
| dependency | [Active cubic](Yin_C_F0535_v1.md#examples) | Genuine activity and zero diagonals. |
| review | [Independent review](../audits/reviews/Yin_R_F0540_v1.md#finding) | Independent review of the quadratic Lindeberg converse, the conditional estimates for mixed terms and the degree threshold in two variables. |

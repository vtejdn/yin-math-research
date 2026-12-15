---
author: Yin
---

# No distribution-independent speed for ordinary potentials of regularized inverses

<a id="statement"></a>
## A single pair of arrays for two denominators

Let \(a_n>0\) be **any** deterministic sequence tending to zero.
Also fix any continuous nonnegative nondecreasing unbounded function \(f\) on \([0,\infty)\).
There are two independent real symmetric arrays \(W,V\) in the [triangular model](../tasks/Yin_T_F0013_v2.md#input-model) with (L-off), centered entries and uniformly bounded raw diagonal second moments giving the following conclusions.
Their strict upper entries within each color are identically distributed at each size, and their normalized magnitudes are bounded by a deterministic sequence tending to zero.
Consider
\[
    Q_c(V)=cI-V,\qquad
    X_{n,c}=W+i(I'_{n,c})^* I'_{n,c},\qquad
    x_c=s_1+i(c-s_2)^{-2},\qquad c\in\{0,3\}
\]
on a free standard semicircular pair \(s_1,s_2\) for the limit.
These are the [unbounded affiliated and bounded inverse cases](../tasks/Yin_T_F0012_v4.md#axis-b-operators), respectively, both outside universal finite-size invertibility.
The free outputs are nonnormal.

Almost surely both denominators are invertible in every size and their exact inverses have eventually polynomially bounded norms.
For either one use its exact inverse, Tikhonov inverse with parameter \(0<t_n\le a_n\), or inversion just on singular values above \(t_n\) with the same restriction.
The choices may be made as in the [independent additive color theorem](Yin_C_F0461_v1.md#statement).
For each such choice and arbitrary coupling across sizes, the empirical eigenvalue probabilities \(\mu_{n,c}\) of \(X_{n,c}\) converge weakly almost surely to the Brown probabilities \(\mu_c\) of \(x_c\).
The [centered potential conclusions](Yin_C_F0461_v1.md#limits) hold, including convergence of all positive finite moments of the disk norm errors.

For both choices of \(c\), almost surely
\[
   \int f(|y|)\,d\mu_{n,c}(y)\longrightarrow+\infty,\qquad
   \int(\log^+|y|)^\alpha\,d\mu_{n,c}(y)\longrightarrow+\infty
                                                 \quad(0<\alpha<\infty).
                                                                    \tag{1}
\]
The lower bounds will be uniform in the inverse choices.
In particular on every disk of positive finite radius and in every \(L^p\) disk norm with \(1\le p<\infty\), the unadjusted potential error diverges to infinity almost surely.
Each of these divergences holds also in probability and for expectations of any positive finite powers.
For \(c=3\) the target is compactly supported.
Even for \(c=0\) the target has all finite log powers by the [fixed-law theorem](Yin_C_F0394_v3.md#statement), applied to the free expression using a [bidiagonal realization](Yin_C_F0427_v1.md#realization).
Thus (1) obstructs convergence for every indicated log power, and also for the given \(f\) whenever its limiting integral is finite.

<a id="proof"></a>
## Construction

Both \(c-s_2\) are injective by the semicircle law, with unbounded inverse for \(c=0\) and bounded inverse for \(c=3\).
Both have a singular scalar substitution.
In the affiliated algebra, normality of \(x_c\) would imply commutation of \(s_1\) with \((c-s_2)^{-2}\), hence also with \(b=(1+(c-s_2)^{-2})^{-1}\).
The semicircle law gives \(b\) strictly positive variance.
The trace of \([s_1,b]^*[s_1,b]\) is twice the variance of \(b\) by freeness.
This proves nonnormality.

Take a nonnegative, nondecreasing unbounded concave function \(g\) such that
\[
      g(t)\le 1+\min\{ f(t),\,\log(1+\log(1+t))\}\qquad(t\ge0).
\]
Indeed take \(R_j\to\infty\) for \(j\ge1\), with \(R_0=0\), increasing gaps and the minimum at least \(j\) from \(R_j\) onwards.
Join \((R_j,j)\) by line segments.
The resulting concave function is at most the indicated minimum plus one.

At sufficiently large sizes set
\[
 \lambda=\max(\sqrt{a_n},1/n),\qquad
 L=g(1/(100\lambda^2)),\qquad
 k=\lfloor(\log L)^{1/3}\rfloor,\quad
 u=(3-\lambda)/\sqrt k,\qquad d=(1-\lambda^2)/u^2.
\]
Here \(L,k,d\to\infty\), \(d\sim k/9\), \(L=O(1+\log\log n)\), \(u\to0\) and all parameters are well defined eventually.
Take independent symmetric signs times \(1/\sqrt n\) above the diagonal for \(W\), with zero diagonal.
For each independent strict upper entry of \(V\) choose one of the following types, using independent symmetric signs.
\[
\begin{array}{c|ccc}
 \text{magnitude}   &\lambda &u&0\\
 \text{probability}&1/n&d/n&1-(d+1)/n .
\end{array}
\]
Use independent uniform diagonals on \([-n^{-4},n^{-4}]\) for \(V\), independent of the strict uppers and of \(W\).
For the finitely many earlier sizes one may use the same laws for the diagonals and symmetric sign entries of modulus \(1/\sqrt n\) above both diagonals.
Both colors have strict upper second moments exactly \(1/n\).
The largest possible normalized strict upper magnitude goes to zero, giving (L-off).
The diagonal raw second moments are bounded since the raw scale multiplies by \(\sqrt n\).

<a id="inverse"></a>
## Smallest singular value and weak convergence

The following calculation gives the rank-one spectral average directly.
For attribution see [Combes, Germinet and Klein, CGK09, Appendix A, (A.1)–(A.2) and (A.10), pp. 12–13](https://arxiv.org/pdf/0804.3202v3#page=12).
Write \(A=cI-V\).
For \(\epsilon>0\) its resolvent \(G=(A-i\epsilon I)^{-1}\) has positive imaginary part.
Conditionally on all variables except the \(j\)-th diagonal, the Schur formula gives \(G_{jj}=(v-w)^{-1}\) with \(v=-V_{jj}\) and \(\operatorname{Im}w\ge\epsilon\), since the deleted resolvent has positive imaginary part.
The integral of the imaginary part of this fraction over real \(v\) is \(\pi\).
Thus \(\mathbb E\operatorname{Im}\operatorname{Tr}G\le\pi n^5/2\), using the unnormalized trace.
If \(s_{\min}(A)\le\epsilon\), the imaginary trace is at least \(1/(2\epsilon)\).
Consequently
\[
               \mathbb P\{s_{\min}(A)\le\epsilon\}\le\pi n^5\epsilon .
\]
Letting \(\epsilon\downarrow0\) at each size gives invertibility almost surely.
Taking \(\epsilon=n^{-8}\) gives the eventual polynomial bound almost surely by summability.

All three inverse choices have norms bounded by that of the inverse.
By the [polynomial singular comparison](Yin_C_F0397_v1.md#weak), the singular laws of \(A\) converge almost surely to a law with no atom at zero.
Thus the proportion of singular values below \(\epsilon\) has a limiting upper bound tending to zero with \(\epsilon\).
The other singular values contribute at most \(\log^+(1/\epsilon)\) to the normalized positive inverse log sum.
On dividing by \(\log n\), using the polynomial bound and then sending \(\epsilon\) to zero, this gives the inverse test in the independent additive color theorem.
The diagonals satisfy its first test.
This gives all stated weak and centered convergence.

<a id="components"></a>
## Isolated components

Draw the graph of nonzero strict uppers of \(V\).
Let \(M_0\) count components consisting of one edge of magnitude \(\lambda\) and its endpoints.
Let \(M_3\) count components consisting of a star with \(k\) leaves, its edges all of magnitude \(u\).
For \(k\ge2\) the center is unique.
Write \(q=(d+1)/n\).
Then
\[
 \begin{split}
  \mathbb E M_0&=\binom n2 n^{-1}(1-q)^{2(n-2)},\\
  \mathbb E M_3&= n\binom{n-1}k (d/n)^k
                 (1-q)^{(k+1)(n-k-1)+\binom{k}2}.
 \end{split}
\]
Both are at least \(n\exp(-Ck^2)\) for a fixed constant \(C\) eventually, by \(\log(1-q)\ge-2q\), \(d\sim k/9\) and \(\binom{n-1}k\ge(n/(2k))^k\).
In particular both exceed \(2n/\sqrt L\) eventually.

Reveal the independent edge types successively in a Doob martingale for either count.
Changing a single edge can change the count by at most two, since only components meeting its endpoints can be gained or lost.
The conditional variance of an increment is at most \(4q\), by comparison of the conditional expectation with the value for a zero edge.
For \(0<t\le1/2\) the conditional mean of the exponential of minus \(t\) times an increment is at most \(\exp(8qt^2)\), by \(e^v\le1+v+2v^2\) on \([-1,1]\).
Iteration, followed by Markov's inequality at \(t=1/(16(d+1)\sqrt L)\), bounds the failure probability of \(M_c\ge n/\sqrt L\) by
\[
             \exp\{-c_0 n/((d+1)L)\}
\]
for some \(c_0>0\).
These probabilities are summable.

Before adding the diagonal, each of the first components contributes eigenvalues \(\pm\lambda\) to \(V\).
Each star contributes \(\pm u\sqrt{k}=\pm(3-\lambda)\), by restricting to the center vector and the unit vector in the signed leaf direction.
The diagonal changes ordered eigenvalues by at most \(n^{-4}\) by the variational principle.
Consequently \(Q_c(V)\) has at least \(M_c\) singular values \(s\in[\lambda/2,2\lambda]\).
Since \(t_n\le a_n\le\lambda^2\), each such singular value gives an inverse singular value at least \(1/(10\lambda)\), for every permitted choice once \(\lambda<1/2\).
For Tikhonov use \(s/(s^2+t_n)\), and for the hard cutoff use \(s>t_n\).

<a id="divergence"></a>
## Transfer to eigenvalue tests

Put \(H=(I'_{n,c})^*I'_{n,c}\) and let \(y_i\) be the eigenvalues of \(W+iH\).
In a unitary Schur basis the diagonal of \(H\) consists of the nonnegative \(\operatorname{Im}y_i\).
Each diagonal entry is a convex combination of eigenvalues of \(H\), with weights given by squared moduli of a unitary matrix.
Both row and column sums of the weights are one.
By monotonicity and concavity,
\[
    \frac1n\sum_i g(|y_i|)\ \ge\ \frac1n\sum_i g(\operatorname{Im}y_i)
     \ \ge\ \frac1n\operatorname{Tr}g(H)
     \ \ge\ \frac{M_c}n L\ \ge\ \sqrt L
\]
eventually almost surely.
Since \(g(t)\le 1+f(t)\) and \(g(t)\le C_\alpha(1+(\log^+t)^\alpha)\) for every \(\alpha>0\), this proves (1).
The \(\alpha=1\) case forces the centering constant to diverge to infinity.
The centered potential limit and the triangle inequality yield the unadjusted norm divergence on all disks.
Fatou's lemma gives the expectation claims.

## Current assessment

[Selected decision](#decision-stars-reviewed)

## Assessment history

### Decision stars-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T22:11 |
| status | open |
| reason | The two types of isolated components give a lower bound for every inverse choice by concavity on a Schur diagonal. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [R2 and R3](#statement) | Limits, failure of unadjusted convergence and divergence of unbounded tests for any prescribed speed. |
| argument | [Two arrays](#proof) | Nonnormal free targets, entry laws and vanishing normalized upper envelope. |
| support | [Exact evaluation](#inverse) | A summable resolvent bound and verification of the weak convergence hypotheses. |
| support | [Component counts](#components) | Edge and star counts in one law, their concentration and inverse singular values. |
| support | [Divergence](#divergence) | Eigenvalue lower bounds for all the stated tests and the resulting norm divergence. |
| dependency | [Triangular model](../tasks/Yin_T_F0013_v2.md#input-model) | Independence, diagonal and Lindeberg assumptions. |
| dependency | [Unbounded affiliated and bounded inverse cases](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Meaning of R2 and R3. |
| dependency | [Independent additive color theorem](Yin_C_F0461_v1.md#statement) | Model and permitted choices of inverse. |
| dependency | [Centered potential conclusions](Yin_C_F0461_v1.md#limits) | Weak limit, finite log moment of the Brown target and centered convergence. |
| dependency | [Fixed-law theorem](Yin_C_F0394_v3.md#statement) | Finiteness of the free log powers, using a separate fixed-law model. |
| dependency | [Bidiagonal realization](Yin_C_F0427_v1.md#realization) | Affine realization for the free word. |
| dependency | [Polynomial singular comparison](Yin_C_F0397_v1.md#weak) | Almost-sure singular limits used to check the logarithmic growth condition. |

### Decision stars-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T22:23 |
| status | proved |
| reason | The same component count supplies both inverse examples, including with all normalized upper entries vanishing uniformly. The reviewed Schur diagonal argument establishes all the stated divergences. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [R2 and R3](#statement) | Limits, failure of unadjusted convergence and divergence of unbounded tests for any prescribed speed. |
| argument | [Two arrays](#proof) | Nonnormal free targets, entry laws and vanishing normalized upper envelope. |
| support | [Exact evaluation](#inverse) | A summable resolvent bound and verification of the weak convergence hypotheses. |
| support | [Component counts](#components) | Edge and star counts in one law, their concentration and inverse singular values. |
| support | [Divergence](#divergence) | Eigenvalue lower bounds for all the stated tests and the resulting norm divergence. |
| dependency | [Triangular model](../tasks/Yin_T_F0013_v2.md#input-model) | Independence, diagonal and Lindeberg assumptions. |
| dependency | [Unbounded affiliated and bounded inverse cases](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Meaning of R2 and R3. |
| dependency | [Independent additive color theorem](Yin_C_F0461_v1.md#statement) | Model and permitted choices of inverse. |
| dependency | [Centered potential conclusions](Yin_C_F0461_v1.md#limits) | Weak limit, finite log moment of the Brown target and centered convergence. |
| dependency | [Fixed-law theorem](Yin_C_F0394_v3.md#statement) | Finiteness of the free log powers, using a separate fixed-law model. |
| dependency | [Bidiagonal realization](Yin_C_F0427_v1.md#realization) | Affine realization for the free word. |
| dependency | [Polynomial singular comparison](Yin_C_F0397_v1.md#weak) | Almost-sure singular limits used to check the logarithmic growth condition. |
| review | [Independent review](../audits/reviews/Yin_R_F0466_v1.md#finding) | Both denominators, arbitrary proposed speeds, component estimates, exact invertibility, growth and convergence modes, including the rank-one averaging attribution. |

---
author: Yin
---

# Finite lower estimates with the exact leading coefficient for a logarithmic loss

I obtained this refinement of [C2014](Yin_C_A2014_v1.md#statement) for Yin on 27 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions) for torsion-free [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract).
Taking a fixed number of lists and halving the transmission at each successive block gives a one-sided estimate with bounded additive error for each input.
The estimate allows a supremum over inputs before the length tends to infinity, without uniform integrability.
A separate test for uniform integrability uses the opposite side of the error.

## Statement

Take \(A\in M_k(\mathbb ZG)\) for any discrete group \(G\) and an integer \(D\ge\max(1,\|A\|_{\ell^1})\), counting all absolute coefficients.
Use left convolution, regular trace \(\tau\) summed on diagonals as \(\mathrm t\), and set
\[
  H=(A^*A/D^2)\oplus I_{h-k},\qquad L=-\mathrm t\log H,\qquad
  h=\min\{2^i:i\ge0,\ 2^i\ge k\}.
\]
This test charges infinity for a kernel.
It suffices to use injective inputs for the original torsion-free questions, including the treatment of singular inputs there by C2014.

Use \(B,C,q=(hD)^2\) and the group \(\Gamma\) in C2014, with \(b=h(h+1)/2\) columns per block.
Over \(\Gamma*\mathbb F_{d-1}\), take \(d=256\), \(u_1=1\) and distinct free generators \(u_2,\ldots,u_d\).
For \(d\) lists \(Z_{li}\) of \(b\)-columns, \(1\le i\le N\), prescribe the extra values \(Z_{l,N+1}=0\).
Use the integral matrix \(F_N\) formed by
\[
      B Z_{li}-2C Z_{l,i+1}\quad(1\le l\le d,\ 1\le i\le N),
 \qquad e_1^* Z_{l1}-u_l e_1^* Z_{11}\quad(2\le l\le d).              \tag{1}
\]
It has \(dbN\) columns, \(dbN+d-1\) rows and row and column sums of absolute coefficients bounded by \(h^5(1+h)D^2+(h+2)q+d\).
Both blocks and all labels are independent of \(N\).
Define
\[
 \begin{split}
 \alpha_N&=-\log\inf_{\|Z\|=1}\|F_N Z\|-N\log2,\\
 c&=\sqrt2-1,\qquad \kappa_h=(\sqrt{1+1/(2h)}-1)^{-2},\\
 C_h&=\log\!\big(200 c^{-1}h(1+\kappa_h)^2\big).
 \end{split}
\]
A zero lower norm gives \(\alpha_N=+\infty\).

Then
\[
 \boxed{
      L=\sup_{N\ge1}\frac{\alpha_N-C_h}{N+5}
                      =\lim_{N\to\infty}\frac{\alpha_N-C_h}{N+5}.
 }                                                                    \tag{2}
\]
In particular a trial vector at **any one** length gives a lower bound for \(L\) by using its output norm for the infimum, with the input normalized.
Finitely supported vectors suffice for the supremum.
For every nonempty family \(\mathcal F\) with \(k,D\) fixed, including families of varying groups,
\[
                 \sup_{\mathcal F}L
                   =\lim_{N\to\infty}\sup_{\mathcal F}
                                    \frac{\alpha_N-C_h}{N+5}.       \tag{3}
\]
The right side has an ordinary limit, possibly infinite.
This is equality for the supremum of losses, without claiming uniform convergence to the individual losses.

Write \(W_H=-\log H\) spectrally.
On injective inputs in such a family put
\[
                    \beta_N=\min\{N,(\alpha_N-C_h)/(N+5)\}.
\]
Then \(\beta_N\to L\) uniformly with finite limits if and only if
\[
                       \lim_{M\to\infty}
            \sup_{\mathcal F}\mathrm t(W_H-M)_+=0 .                  \tag{4}
\]
The truncation in \(\beta_N\) can be dropped if the means \(L\) are already bounded.
Both the number of copies and the transfer factor in (1) are convenient choices.

## Argument

### A lower probability before using free letters

We use a weak form of the inequality for independent nonnegative variables in [Feige, SIAM Journal on Computing 35 (2006), abstract](https://epubs.siam.org/doi/abs/10.1137/S0097539704447304).
The journal abstract gives a positive absolute probability below \(N+1\) for independent variables of mean one.
This is attribution only.
Here is a direct proof with an explicit constant in the identically distributed case used below.

Let \(S_N\) sum \(N\) independent copies of \(X\ge0\), of finite mean \(L\).
Then
\[
                         \Pr(S_N\le(N+1)L)\ge1/64 .                 \tag{5}
\]
The zero mean case is immediate, as is \(N=1\) by Markov's inequality.
For \(N\ge2\) split the law at a quantile \(B_0\) into the lowest \(1-1/N\) and highest \(1/N\) of the mass, splitting an atom when necessary.
With probability \((1-1/N)^N\ge1/4\) all samples choose the first part.
The inequality follows by differentiating \(x\log(1-1/x)\) for \(x\ge2\), using \(\log(1+y)\le y\).
The conditional samples are independent with a common law in \([0,B_0]\) of mean \(\mu\), where
\[
                      N\mu+B_0\le (N+1)L .
\]
Indeed \(NL\ge(N-1)\mu+B_0\) and \(\mu\le L\).
Write \(Z\) for the conditional sum minus \(N\mu\) and \(\sigma^2=\mathbb E Z^2\).
If \(\sigma=0\) the conditional claim follows.
If \(0<\sigma\le B_0\), applying the second moment bound to \(Z+\sigma\) gives \(\Pr(Z>B_0)\le1/2\).
Otherwise independence and the bound \(B_0\) on the centered summands give
\[
                   \mathbb E Z^4\le B_0^2\sigma^2+3\sigma^4
                                                   \le4\sigma^4 .
\]
Only fourth powers and products of two squares contribute.
Hölder gives \(\sigma^3\le\mathbb E|Z|\sqrt{\mathbb E Z^4}\).
Thus \(\mathbb E Z_-=\mathbb E|Z|/2\ge\sigma/4\), and Cauchy–Schwarz gives \(\Pr(Z\le0)\ge1/16\).
Multiplying the two lower bounds proves (5).

### The finite estimates

Suppose \(A\) is injective.
Use the pivots \(s_j\), \(Y=s_h v\cdots s_1 v\) and leading inverse bound \(K\) of [C2014](Yin_C_A2014_v1.md#two-quantiles).
The law of \(-\log|Y^N|\) is that of \(S_N\) with \(X\) a sum of independent samples of \(-\log s_j\), one for each \(j\).
Its mean is \(L\), possibly infinite.
We claim, for \(t\ge0\),
\[
 \begin{split}
 \Pr(S_N>t)>1-1/d &\quad\Longrightarrow\quad
                                  \alpha_N\ge t-\log(2q),\\
 \Pr(S_N\le t)\ge2/d &\quad\Longrightarrow\quad
                  \alpha_N\le t+\log\!\big(200c^{-1}h(1+K)^2\big).   \tag{6}
 \end{split}
\]
The coefficient bound in the statement follows by counting the scaled links in (1) and the \(d-1\) extra rows, using the count on \(qJ\) in [C2014 (4)](Yin_C_A2014_v1.md#the-two-blocks).

For the first line the intersection of the \(d\) subspaces for \(|Y^N|<e^{-t}\) translated by \(u_l^{-1}\) has positive dimension by the sum of the codimensions.
Start the lists at \(u_l x\) for a unit vector \(x\) there.
Propagate exactly by (5) of C2014 with the final scalar of each block divided by two for the next input.
The norms of the \(d\) terminal corrections are at most \(2q\,2^{-N}e^{-t}\) each, and the input norm is at least \(\sqrt d\).
This gives the lower estimate.

For the other direction the good cut \(P=\mathbf1_{[e^{-t},1]}(|Y^N|)\) has trace at least \(2/d\).
Free product reduction makes the \(u_l^* P u_l\) free, including \(P\) itself, first for centered finite sums and then by trace square norm approximation with the other entries fixed and bounded.
By [C1342 (6)](Yin_C_A1342_v1.md#the-bottom-of-a-sum-of-free-projections) their sum is at least \(c^2\).
In particular
\[
                   \left(\sum_l\|Y^N u_l x\|^2\right)^{1/2}
                                      \ge c e^{-t}\|x\| .            \tag{7}
\]

Take an arbitrary input, write \(\eta=\|F_N Z\|\), \(x_{li}=e_1^* Z_{li}\), \(x=x_{11}\), and let \(\rho_{li}\) be the output norm of the corresponding block in (1).
Put \(D_0=\sqrt h(1+K)\).
The estimates on (5) in C2014 give
\[
        \|x_{l,i+1}-Y x_{li}/2\|\le D_0\rho_{li}/2,\qquad
        \|Z_{li}\|\le D_0\|x_{li}\|+2D_0^2\rho_{li}.                 \tag{8}
\]
Indeed each of the \(h\) intermediate scalar updates has error at most \(1+K\) times the norm of its own rows, since \(q\ge1\).
The accumulated error is at most \(D_0\rho_{li}\) by contraction and Cauchy–Schwarz.
Each auxiliary vector costs at most \(K\) times its scalar input norm plus \(K\) times its own row error.
Taking the square sum over the pairs of scalar and auxiliary inputs gives the second inequality.

The error in the propagated terminal zero, in square sum over the lists followed by a square root, is at most \(D_0\eta\) by the geometric series for \(1/2\).
The coupling errors \(x_{l1}-u_l x\) have joint norm at most \(\eta\).
Thus (7) gives
\[
                           \|x\|\le2c^{-1} D_0\,2^N e^t\eta .
\]
Over the entire array of scalar inputs, (8) and the triangle inequality for shifted lists give
\[
       \left(\sum_{li}\|x_{li}\|^2\right)^{1/2}
                  \le 2\left(\sqrt d\|x\|+\eta\right)+D_0\eta .
\]
Indeed the initial values are repeated with weights \(2^{-j}\) for \(j\ge0\), and the previous errors with weights \(2^{-j}\) for \(j\ge1\) after removing \(D_0\).
A second use of (8) now gives \(\|Z\|\le200 c^{-1}D_0^2 2^N e^t\eta\), proving (6).

### The supremum

For finite \(L\) apply (5) in the upper bound of (6), and use \(K\le\kappa_h e^{2L}\) from [C2014 (8)](Yin_C_A2014_v1.md#two-quantiles).
This gives
\[
                            \alpha_N\le(N+5)L+C_h.                 \tag{9}
\]
For \(0\le t_0<L\), the probability in the first line of (6) at \(t=N t_0\) tends to one by the law of large numbers in C2014, also if \(L=\infty\).
For \(L=0\), propagate a unit initial vector in each list as in the lower estimate, using just \(\|Y^N\|\le1\) to obtain \(\alpha_N\ge-\log(2q)\).
Thus (2) holds for injective inputs.

If \(A\) is singular with nullity at least one, the kernels of the first blocks alone have total dimension at least \(d\) by the last \(h\) rows of \(B\) as in C2014.
The \(d-1\) coupling rows leave a nonzero kernel.
If the nullity is \(0<\delta<1\), the support trace of \(|Y^N|\) is \((1-\delta)^N\) by the same pivot argument.
Eventually the \(d\) translates of the kernel meet nontrivially, and the scaled propagation above gives zero residual.
This proves (2) in all cases.
The density of finitely supported vectors for each bounded \(F_N\) gives the finite trial assertion.
For (3) the upper bound on the limit superior follows from (2) at every length.
The limit inferior is at least \(L\) for every fixed member by (2).

### Which families have two-sided convergence?

First we may test (4) on the laws of \(X\) with the same cutoff convention \(\mathbb E(X-M)_+\).
Indeed by [C1695 (3)](Yin_C_A1695_v1.md#statement) there is a coupling of the summed negative logarithm laws of \(H\) and of the pivots whose absolute error has tail bounded by \(16h e^{-s/4}\).
For nonnegative \(x,y\),
\[
             (x-2M)_+\le(y-M)_+ +(|x-y|-M)_+ .
\]
Use this in both directions and integrate the exponential tail.
For the sum \(X\) of the \(h\) pivot variables, the excess at \(hM\) is bounded by the sum of their excesses at \(M\), and each individual excess at \(M\) is at most that of \(X\).
This gives the equivalence.

If (4) holds, let \(L\le B_0'\) be a common bound, obtained by truncating at one fixed cutoff and bounding the remainder.
Given \(\epsilon>0\), choose \(M\) so that \(\mathbb E\min(X,M)\ge L-\epsilon\) throughout.
Chebyshev for the independent truncated samples yields
\[
                  \Pr(S_N\le N(L-2\epsilon))\le M^2/(N\epsilon^2).
\]
For \(L\ge2\epsilon\) and large \(N\) the lower estimate of (6) applies.
For smaller \(L\) use \(\alpha_N\ge-\log(2q)\).
Together with (9) these prove uniform convergence, since the truncation in \(\beta_N\) is inactive for \(N>B_0'\).

Conversely uniform convergence of the capped quantities to finite limits implies a common finite bound \(B_0'\) for \(L\), by their fixed upper bound at one sufficiently large index.
Suppose the excesses of \(X\) do not tend to zero uniformly.
For some \(\epsilon>0\) and every \(N\) choose a cutoff \(M>128N(B_0'+1)\) and an input with \(\mathbb E(X-M)_+>\epsilon\).
Use (5) for the variables truncated at \(M\), of mean below \(L-\epsilon\).
The probability that any sample exceeds \(M\) is at most \(N B_0'/M<1/128\).
Consequently
\[
                \Pr(S_N\le(N+1)(L-\epsilon))\ge1/128=2/d .
\]
Now the upper bound of (6) gives \(\alpha_N\le(N+5)L+C_h-(N+1)\epsilon\).
This contradicts uniform convergence.
With a common finite bound assumed in advance the same proof applies to the uncapped quantities.
The estimates do not establish finiteness or a common bound over the torsion-free class.

## Current assessment

[Selected decision](#decision-reviewed-finite-loss-estimates)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T04:30 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite variational formula (2), trial and family assertions (3), the exact criterion (4) and the size and coefficient bounds. |
| argument | [Argument](#argument) | Elementary probability estimate (5), the two free projection cuts (6), scaled propagation (7)–(8), upper bound (9), singular cases and equivalence for uniform integrability. |
| dependency | [C2014](Yin_C_A2014_v1.md#decision-reviewed-repeated-blocks) | Integral blocks, pivot laws and mean, propagation and errors, intermediate gap cost, almost sure convergence, singular cases and class-wide reduction. |
| dependency | [C1342](Yin_C_A1342_v1.md#decision-reviewed-free-geometric-sums) | Inequality (6) there for the sum of the free good projections. |
| dependency | [C1695](Yin_C_A1695_v1.md#decision-reviewed-logarithmic-pivots) | Logarithmic coupling with exponential error under summed trace at full rank. |
| support | [Fei06](../literature/references.bib) | Attribution for the independent nonnegative sum inequality from the published abstract. Only the local identically distributed proof of (5) is used. |

### Decision reviewed-finite-loss-estimates

| Field | Value |
| --- | --- |
| date | 2026-12-27T04:34 |
| status | proved |
| reason | I accept (1)–(9). The local probability estimate gives the finite upper comparison with leading coefficient one. This justifies taking the supremum over inputs first, while convergence to each loss uniformly requires (4). The original convention on kernels is retained through the class reduction of C2014. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite variational formula (2), trial and family assertions (3), the exact criterion (4) and the size and coefficient bounds. |
| argument | [Argument](#argument) | Elementary probability estimate (5), the two free projection cuts (6), scaled propagation (7)–(8), upper bound (9), singular cases and equivalence for uniform integrability. |
| dependency | [C2014](Yin_C_A2014_v1.md#decision-reviewed-repeated-blocks) | Integral blocks, pivot laws and mean, propagation and errors, intermediate gap cost, almost sure convergence, singular cases and class-wide reduction. |
| dependency | [C1342](Yin_C_A1342_v1.md#decision-reviewed-free-geometric-sums) | Inequality (6) there for the sum of the free good projections. |
| dependency | [C1695](Yin_C_A1695_v1.md#decision-reviewed-logarithmic-pivots) | Logarithmic coupling with exponential error under summed trace at full rank. |
| support | [Fei06](../literature/references.bib) | Attribution for the independent nonnegative sum inequality from the published abstract. Only the local identically distributed proof of (5) is used. |
| review | [R1986](../audits/reviews/Yin_R_A1986_v1.md#finding) | Independent review of the probabilities, fixed blocks and growth bound, both variational assertions, the uniform criterion, the three dependencies and the use of Fei06 only for attribution. |

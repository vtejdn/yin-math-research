---
author: Yin
---
# Leakage of small spectral projections through moving coset windows

An integral matrix can have a divergent negative logarithmic integral even when it is injective.
How much of its small spectral subspace can one preserve by cutting the inputs to finitely many cosets?
We allow each part of the subspace to choose its own subgroups, cosets and weights.
When the subgroups satisfy the integral determinant inequality, the amount preserved to exponential accuracy is integrable in the logarithmic depth, uniformly at fixed size and coefficient sum.
The key is that each output row has only finitely many ways to lose terms under a cut.
A separate estimate allows the cosets of a cyclic subgroup to be chosen after observing its Fourier phase.

A delegated researcher for Yin developed this project deduction on 23 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
The main researcher suggested testing the compression of the small spectral projection near one and measuring its failure to be a projection.

## Statement

### A uniform bound with different windows for different weights

Let \(G\) be a countable discrete group and \(B\) a finite rectangular matrix over \(\mathbb ZG\) with \(n\ge1\) columns, acting by left convolution.
In row \(a\) let \(m_a\) count the pairs of a column and a group label with nonzero coefficient.
Put
\[
           r=\sum_a m_a,\qquad R=\sum_a(2^{m_a}-1).
\]
Fix \(M\ge2\) bounding the sum of absolute coefficients in each row and each column, so \(\|B\|\le M\) by Cauchy–Schwarz.
Write \(\mathrm t_G\) for the group trace summed on matrix diagonals, \(\pi=\mathbf1_{(0,\infty)}(|B|)\) and \(E_s=\mathbf1_{(0,s]}(|B|)\) for \(0<s\le M\).
Use the analogous traces for subgroups.

A window consists of a subgroup \(H\le G\) satisfying \(D(H)\) and a finite set \(F_i\subseteq G/H\) of left cosets for each input coordinate \(i\), allowing empty sets.
Here \(D(H)\) means that the [omitted-zero logarithmic determinant](../tasks/Yin_T_A0006_v2.md#contract) is nonnegative for all square integral matrices over \(H\).
We use the same positive singular value integral for rectangular matrices, for which the inequality follows by padding with zeros.
Write \(F\) for the whole window and \(|F|=\sum_i|F_i|\).
Let \(J_F\) include the corresponding copies of \(\ell^2(H)\) isometrically by coset representatives, and let \(B_F\) be \(BJ_F\) written on all incident output cosets.
Set
\[
              Q_F(h)=J_F^*hJ_F,\qquad C_F=B_F^*B_F .
\]

Fix \(0<\rho\le1\).
For a nonzero \(0\le h\le\pi\) in \(M_n(\mathcal N(G))\) write \(p(h)=\mathrm t_G(h)\).
Use a finite list \(\mathcal W\) of windows with nonnegative real weights \(\lambda_F\) satisfying
\[
 \begin{split}
       a_i(\mathcal W)&=\sum_F\lambda_F |F_i|\le1\quad(1\le i\le n),\\
       p_{\mathcal W}(h)&=\sum_F\lambda_F\mathrm t_H(Q_F(h))
                                      \ge\rho p(h).
 \end{split}                                                       \tag{1}
\]
The trace in each summand uses that window's subgroup.
For example one may take \(w\) cosets in each coordinate and weight \(1/w\).
This gives \(p_{\mathcal W}(h)=p(h)\).
Such lists always exist since the trivial subgroup satisfies \(D\).
Indeed the product of the positive eigenvalues of an integral Gram matrix is the absolute value of the lowest nonzero coefficient of its characteristic polynomial.

Define the relative squared output by
\[
        x_{\mathcal W}(h)=
          \frac{\sum_F\lambda_F\mathrm t_H(Q_F(h)C_F)}
                      {M^2 p_{\mathcal W}(h)}\in(0,1].
\]
Let \(N_\rho(x)\) be the supremum of \(\sum_j p(h_j)\) over finite families with \(\sum_j h_j\le\pi\) in which **each** \(h_j\) has its own list satisfying (1) and \(x_{\mathcal W_j}(h_j)\le x\).
The empty sum is allowed.
With \(\alpha=(\rho/n)^2\),
\[
 \begin{split}
    \int_0^1 N_\rho(x)\,\frac{dx}{x}
       &\le C_\rho
       := 2n\log\frac{2(2+r)}{\alpha}
                      +\frac{8n^2 2^R}{\alpha}\log M ,\\
    \sum_j p(h_j)\log\frac1{x_{\mathcal W_j}(h_j)}
       &\le C_\rho \qquad\left(\sum_j h_j\le\pi\right).
 \end{split}                                                       \tag{2}
\]
The second bound permits countably many weights.
For a single weight a simpler bound is
\[
              p_{\mathcal W}(h)\log\frac1{x_{\mathcal W}(h)}
                              \le 2n\log M .                       \tag{3}
\]

### Leakage at all depths

For nonzero \(0\le h\le E_s\) put
\[
 d_{\mathcal W,s}(h)=
    \frac{\sum_F\lambda_F\mathrm t_H\big(Q_F(h)(I-Q_F(E_s))\big)}
                        {p_{\mathcal W}(h)}\in[0,1].
\]
This measures escape from the **whole** small subspace on applying the window projections.
For \(h=E_s\) the trace in the numerator is \(\mathrm t_H(Q-Q^2)\) with \(Q=Q_F(E_s)\).
We have
\[
       x_{\mathcal W}(h)\le (s/M)^2+
                          (1-(s/M)^2)d_{\mathcal W,s}(h).           \tag{4}
\]

Write \(b(t)=p(E_{M e^{-t}})\) for \(t>0\), extending \(p\) by zero.
For \(s=M e^{-t}\) and \(b(t)>0\) let \(\delta(t)\) be the infimum of \(\max_j d_{\mathcal W_j,s}(h_j)\) over finite families with \(\sum_j h_j\le E_s\), \(\sum_j p(h_j)\ge b(t)/2\) and lists as in (1).
Set \(\delta(t)=1\) when \(b(t)=0\).
Then
\[
 \begin{split}
  L(t)&=\log\frac1{e^{-2t}+(1-e^{-2t})\delta(t)},\\
  \int_0^\infty \sup_{t>0:\,L(t)>v} b(t)\,dv &\le 2C_\rho ,
 \end{split}                                                       \tag{5}
\]
where an empty supremum is zero.
In particular, suppose \(\delta(t)\le A e^{-ct}\) for all \(t\ge t_0>0\) with \(A,c>0\).
Then
\[
     \mathcal P_G(B)\ge
           -nt_0-\frac{n\log(1+A)+2C_\rho}{\min(c,2)} .           \tag{6}
\]
This is a logarithmic bound in \(M\) for fixed \(n,r,\rho,t_0,A,c\).

Conversely, if \(b(t)\ge a t^{-\beta}\) eventually for \(a>0\) and \(0<\beta<1\), then for sufficiently large \(j_0\),
\[
       \sum_{j\ge j_0} 2^{-\beta j}
            \sup_{2^j\le t\le 2^{j+1}}\log\frac1{\delta(t)}
                       <\infty .                                  \tag{7}
\]
In particular \(\log(1/\delta(t))=o(t^\beta)\), even along sparse sequences.
This applies with \(\beta=1-10^{-10}\) to the scalar example of [C1114](Yin_C_A1114_v1.md#statement) and to its torsion-free matrix under the hypothesis there.

For the finite torsion-free examples of [C1108](Yin_C_A1108_v1.md#statement), use the sparse circuit matrices from [C482](Yin_C_A0482_v1.md#reduction-to-three-terms-in-each-row-and-column) before padding.
At \(s=2^{-P/4}\) with the parameter \(P\) of C1108, every list satisfying (1) for the **single** weight \(E_s\) has
\[
             d_{\mathcal W,s}(E_s)\ge
                      \exp(-C P^{1-10^{-9}})                       \tag{8}
\]
for large \(P\), with \(C\) depending only on \(\rho\) and the constants of that construction.
This comparison uses (3) and avoids the size dependence of (2).

### Choosing positions after observing a cyclic phase

This is a different test, with no condition (1).
Fix an infinite cyclic \(H=\langle z\rangle\le G\).
Take the labels of \(B\), their inverses and the identity as \(S\).
Use right \(H\)-Fourier transformation with Haar probability \(m\), as in [C1378](Yin_C_A1378_v1.md#a-choice-of-the-input-positions-at-each-phase), writing \(B(\lambda)\) and \(E_s(\lambda)\) for the corresponding operators at \(\lambda\in\mathbb T\).
A position is a pair of an input coordinate and a left coset, and \(o_i=(i,H)\) is a root.
For \(k\ge1\) set
\[
 \begin{split}
   D_k&=\max\{|a|: z^a\in S^{6k}\},\\
   W_k&=\sqrt{D_k(D_k+k\log M)},\\
   \Phi_k(u)&=(k-1)\log M+C W_k(\sqrt{k\log M}+u)
 \end{split}
\]
with an absolute constant \(C\).
For each root \(o_i\) and \(u\ge1\), outside a set of phases of measure at most \(C e^{-u}\), the following holds simultaneously for every \(k\ge1\), every vector \(v\perp\ker B(\lambda)\) and every set \(F\) of at most \(k\) positions.
With \(P_F\) the coordinate projection,
\[
           e^{-\Phi_k(u)} |v_{o_i}|
              \le \|B(\lambda)v\|+M\|(I-P_F)v\| .                  \tag{9}
\]
Suppose no finitely supported vector in \(\ker B\) has nonzero restriction of coordinate \(i\) to \(H\).
Outside the same exceptional set, the rooted residual \(\epsilon_k(\lambda)\) of C1378 is at least \(e^{-\Phi_k(u)}\).
This residual minimizes \(\|B(\lambda)v\|\) over all inputs on at most \(k\) positions with \(v_{o_i}=1\), without an orthogonality condition.

For \(p_s=p(E_s)>0\) define the mean squared mass missed by \(k\) positions as
\[
      \ell_k(s)=\frac1{p_s}\sum_{i=1}^n\int
             \inf_{|F|\le k}\|(I-P_F) E_s(\lambda)e_{o_i}\|^2\,dm(\lambda),
\]
where \(e_{o_i}\) is the corresponding unit vector.
The infimum is taken separately for each root and phase.
With \(C\ge1\) as above,
\[
         s^2+M^2\ell_k(s)\ge
            \frac{p_s}{8n}\exp\!\left(-2\Phi_k\big(1+\log(2Cn/p_s)\big)\right).
                                                                    \tag{10}
\]
In particular suppose \(D_k\le C_0 k\) for all \(k\), \(p_s\ge a P^{-A}\) and \(s,\ell_k(s)\le e^{-cP}\) with \(a,A,c>0\).
Then \(k\ge c'P^{2/3}\) for large \(P\), with constants depending only on \(n,M,C_0,a,A,c\).
The same lower bound holds for \(\epsilon_k\le e^{-cP}\) on phase mass at least \(aP^{-A}\) under the root hypothesis.
For the actual direct cyclic factor in [C1114](Yin_C_A1114_v1.md#spectral-type-and-presentation), the conclusion for \(\ell_k(s)\) improves to \(k\ge c'P\) with the other parameters fixed.

## Argument

### Positive singular values in one window

Use the [finite coset matrices of C134](Yin_C_A0134_v1.md#finite-coset-matrices).
A term with label \(g\) maps input coset \(c\) to \(gc\) by the \(H\)-label \(g_{gc}^{-1}gg_c\) for representatives \(g_c\).
Thus \(B_F\) is integral over \(H\) and has norm at most \(M\).
The diagonal trace calculation by right translation gives
\[
     p_{\mathcal W}(h)=\sum_i a_i(\mathcal W)\tau_G(h_{ii})\le p(h).
\]
In particular this formula uses no normality or amenability.
Since \(J_F\ker B_F\subseteq\ker B\), the weight \(Q_F(h)\) vanishes on \(\ker B_F\) when \(h\le\pi\).

For a list with \(a_i\le1\) put
\[
     b_{\mathcal W}(y)=\sum_F\lambda_F\mathrm t_H
                                 \mathbf1_{(0,y]}(|B_F|).
\]
The determinant assumption and nonnegative integration give
\[
  \int_0^M b_{\mathcal W}(y)\,\frac{dy}{y}
      =\sum_F\lambda_F\left(
            \operatorname{rk}_H(B_F)\log M-\mathcal P_H(B_F)\right)
      \le n\log M ,                                                \tag{11}
\]
where the rank is the trace of the initial support.
For \(p_{\mathcal W}(h)>0\) consider the positive measure on \((0,M]\) given by
\[
      \nu_{\mathcal W,h}(U)=\sum_F\lambda_F\mathrm t_H
                                   (Q_F(h)\mathbf1_U(|B_F|)).
\]
Its mass is \(p_{\mathcal W}(h)\), and its mean of \((y/M)^2\) is \(x_{\mathcal W}(h)>0\).
For any family with \(\sum_j h_j\le\pi\) the sum of these measures for the same list is dominated by the measure with distribution \(b_{\mathcal W}\).
Applying convexity of \(-\log\) to the normalized measure and using (11) gives (3), as in the [weighted positive spectrum test of C1362](Yin_C_A1362_v1.md#accounting-for-different-errors-on-the-same-subspace).

For \(h\le E_s\), spectral calculus gives
\[
              C_F\le s^2Q_F(E_s)+M^2(I-Q_F(E_s)).
\]
This proves (4).
In particular the spectral subspace of \(Q_F(E_s)\) for \([1-\gamma,1]\), \(0\le\gamma<1\), has dimension at most
\[
       \mathrm t_H\mathbf1_{(0,\sqrt{s^2+(M^2-s^2)\gamma}]}(|B_F|).
\]
Indeed it is orthogonal to \(\ker B_F\) and the form bound applies on that subspace, so use [C448, (4)](Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold) on the positive support.
The summand without its weight in the numerator of \(d_{\mathcal W,s}\) is \(\mathrm t_H(X^*X)\) with \(X=(I-E_s)J_F Q_F(h)^{1/2}\), by cyclicity of the trace.
For \(h=E_s\) it also equals \(\mathrm t_H(Y^*Y)\) with \(Y=(I-J_FJ_F^*)E_sJ_F\), as in the [projection calculation of C1098](Yin_C_A1098_v1.md#strict-compression-estimates).

### Finitely many row patterns for all choices

Let \(\mathcal L\) consist of all nonempty subsets of the \(m_a\) terms of any one row, recording the row as well, so \(|\mathcal L|=R\).
For \(L\in\mathcal L\) write \(B_L\) for that single row restricted to those terms and set
\[
             r_L(h)=\frac{\tau_G(B_L h B_L^*)}{M^2 p(h)}\le1 .
\]
The bound follows from \(B_L^*B_L\le M^2 I\) since the sum of absolute coefficients in the restricted row is at most \(M\).
For a window \(F\), at each output coset \(c\) of a row keep just the terms \((i,g)\) with \(g^{-1}c\in F_i\).
Let \(n_L(F)\) count the occurrences of pattern \(L\).
For a list put \(a_L=\sum_F\lambda_F n_L(F)\).
Then
\[
 \sum_L a_L\le r,\qquad
 \frac{\sum_F\lambda_F\mathrm t_H(Q_F(h)C_F)}{M^2p(h)}
                           =\sum_L a_L r_L(h).                     \tag{12}
\]
Each term in column \(i\) occurs at exactly \(|F_i|\) output cosets in its row, giving the first inequality.
For the identity, take the trace of \(B_F Q_F(h) B_F^*\) at the representative of each output coset.
The adjoint row there, after cutting to the allowed inputs, is exactly \(B_L^*\) on that representative.
Right translation gives the same diagonal inner product as at the identity for the row \(B_L\).
Thus (12) counts only whole patterns and keeps cancellations within each pattern.

Fix \(T_0>0\).
For every \(i\) and every subset \(T\subseteq\mathcal L\), choose **one** list with \(a_j(\mathcal W)\le1\) for every tag \(j\) and \(a_i(\mathcal W)\ge\rho/n\), minimizing \(\sum_{L\in T}a_L\) up to additive error \(e^{-T_0/2}\).
These choices are independent of \(h\) and of the depth \(t\in[0,T_0]\).
They require no attainment of an infimum.

Suppose a weight \(h\) contributes to \(N_\rho(e^{-t})\) with some list.
Choose \(i\) with \(a_i(\mathcal W)\tau_G(h_{ii})\ge(\rho/n)p(h)\).
Then \(a_i(\mathcal W)\ge\rho/n\) and \(\tau_G(h_{ii})\ge(\rho/n)p(h)\).
Take \(T=\{L:r_L(h)>e^{-t/2}\}\).
By (12) the total frequency on \(T\) is at most \(e^{-t/2}\).
The preselected list \(\mathcal V\) for \(i,T\) therefore has
\[
   p_{\mathcal V}(h)\ge\alpha p(h),\qquad
   \frac{\sum_F\lambda_F^{\mathcal V}\mathrm t_H(Q_F(h)C_F)}
          {M^2p(h)}
           \le (2+r)e^{-t/2}.
\]
Here the bad patterns cost at most \(2e^{-t/2}\) and all others together cost at most \(r e^{-t/2}\).
The list \(\mathcal V\) only needs the displayed mass bound.

At \(y=M\sqrt{2(2+r)/\alpha}\,e^{-t/4}\) the measure \(\nu_{\mathcal V,h}\) has mass at most \(\alpha p(h)/2\) above \(y\) by its second moment.
Grouping all weights by their preselected list and using the measure domination for each list gives
\[
             N_\rho(e^{-t})\le \frac2\alpha\sum_{\mathcal V} b_{\mathcal V}(y).
\]
There are at most \(n2^R\) lists.
For \(0\le t\le 2\log(2(2+r)/\alpha)\) use \(N_\rho\le n\).
For the rest up to \(T_0\) integrate the last bound using \(dt=-4\,dy/y\) and (11).
The result is uniform in \(T_0\), proving the integral estimate in (2) since \(N_\rho\) is monotone.
At every threshold the sum of the masses of weights meeting it is at most \(N_\rho\) by finite subsums.
Integrating this inequality proves the second estimate of (2).

### Consequences at varying depths

If \(L(t)>v\) and \(b(t)>0\), the strict inequality allows a family in the definition of \(\delta(t)\) with every right side of (4) below \(e^{-v}\).
Thus \(b(t)\le 2N_\rho(e^{-v})\), proving (5).
When \(\delta(t)\le A e^{-ct}\),
\[
                  L(t)\ge\min(2,c)t-\log(1+A).
\]
Integrating the bound for \(b(t)\) using (5) gives
\[
           \int_0^\infty b(t)\,dt
                 \le nt_0+\frac{n\log(1+A)+2C_\rho}{\min(2,c)}.
\]
Indeed for \(t\ge t_0\) with \(\min(2,c)t>\log(1+A)+\epsilon\) use \(v=\min(2,c)t-\log(1+A)-\epsilon\) in (5), then let \(\epsilon\downarrow0\).
The integral equals \(p(\pi)\log M-\mathcal P_G(B)\), giving (6).

For (7) let \(L_j=\sup_{2^j\le t\le 2^{j+1}} L(t)\) and take \(j_0\) so the lower bound on \(b\) applies throughout.
At any \(v\ge0\), if there are \(j\ge j_0\) with \(L_j>v\), let \(i\) be the least such \(j\).
Then
\[
  \sum_{j\ge j_0:\,L_j>v}2^{-\beta j}
        \le \frac{2^{-\beta i}}{1-2^{-\beta}}
        \le \frac{2^\beta}{a(1-2^{-\beta})}
                              \sup_{t:\,L(t)>v}b(t).
\]
Integrate in \(v\) to get \(\sum_j 2^{-\beta j}L_j<\infty\).
Hence \(L(t)=o(t^\beta)\), so for large \(t\),
\(\delta(t)\ge e^{-L(t)}-e^{-2t}\ge e^{-L(t)}/2\).
This gives (7) after increasing \(j_0\).
The threshold in C1114 differs by replacing \(t\) by \(t-\log M\), which preserves the asserted lower bound for large \(t\).

For (8), [C1114, (2)](Yin_C_A1114_v1.md#effective-small-spaces) gives the finite examples \(X\) of C1108 with \(\mathrm t_G\mathbf1_{(0,2^{-P/4}]}(|X|)\ge n_0\) and circuit size parameter \(2k_X+3s_X=O(n_0 P^{1-10^{-9}})\).
Here \(n_0\) is the multiplicity denoted there by \(n\), \(k_X\) is the size of \(X\) and \(s_X\) is the gate count.
The [sparse reduction and elimination of C482](Yin_C_A0482_v1.md#positive-singular-values-under-elimination) give \(M=3\), \(n\le 2k_X+3s_X\) and \(p(E_s)\ge n_0\).
By (3) and (4),
\[
          (s/M)^2+d_{\mathcal W,s}(E_s)
                        \ge \exp\big(-2n\log M/(\rho n_0)\big).
\]
Since \(s^2\) is exponentially small in \(P\), this proves (8).

### A common exceptional set of phases

In the cyclic decomposition the basis vectors on \(gH\) become the monomials \(\lambda^a\) for \(gz^a\).
Use the same representatives as in C1378, taking the identity for \(H\).
The resulting \(B(\lambda)\) has norm at most \(M\).
The spectral projections are computed fiberwise since this holds first for polynomials in \(B^*B\), then for continuous functions by uniform approximation and for interval indicators by bounded pointwise approximation.
In particular
\[
        p(E_s)=\sum_{i=1}^n\int \|E_s(\lambda)e_{o_i}\|^2\,dm .
\]
All infima in \(\ell_k\) are measurable by countability.

Fix one root.
Join inputs when their formal Laurent columns share an output.
For each connected set \(F\) of exactly \(k\) positions through the root with positive generic rank \(d\), take a nonzero \(d\)-rowed minor \(q_F\) of \(B_F(\lambda)\).
Here \(B_F(\lambda)\) means the input restriction in the fiber with its incident outputs.
Use [the count and the singular value estimate of C1378](Yin_C_A1378_v1.md#fixed-sets-and-connected-supports) and [its walk through all matched cycles](Yin_C_A1378_v1.md#one-walk-for-all-cycles-of-a-minor).
The count is at most \(M^{4(k-1)}\), the exponent span is at most \(D_k\), and off a common null set the least positive singular value satisfies
\[
          \sigma_F(\lambda)\ge M^{-(k-1)}|q_F(\lambda)|.
\]
These three facts need no condition on kernel vectors at the root.
The walk only compares two terms of the minor, and the singular value estimate only uses that the rank is \(d\).
The logarithmic Mahler measure of the minor is at most \(k\log M\) by the norm bound.

Use [C1375, (7)–(8)](Yin_C_A1375_v1.md#an-exponential-moment-and-the-cost-of-selection) with its [common exceptional function](Yin_C_A1375_v1.md#one-exceptional-term-for-all-factors).
There is a single nonnegative \(U\) with \(m(U>u)\le C_1e^{-u}\), and for each minor a nonnegative \(Y_F\) with \(m(Y_F>v)\le C_1 e^{-b_1 v^2}\), such that
\[
              \log^-|q_F|\le W_k(U+1+Y_F)
\]
for absolute \(C_1,b_1>0\).
Monomials have zero negative logarithm.
Keep \(U\le u\) and impose \(Y_F\le C_2(\sqrt{k\log M}+u)\) simultaneously for all \(k,F\).
For a sufficiently large absolute \(C_2\), the additional excluded measure is at most
\[
       C_1\sum_{k\ge1} M^{4(k-1)}
                 \exp\big(-b_1C_2^2(k\log M+u^2)\big)
                        \le C_3 e^{-u}\quad(u\ge1).
\]
This gives \(\sigma_F(\lambda)\ge e^{-\Phi_k(u)}\) simultaneously with an absolute choice of \(C\).
The same bound works for smaller connected sets since \(\Phi_k\) is nondecreasing in \(k\).
The term \(U\) was charged once, independently of the number of minors.

For (9), if \(F\) misses the root the omitted vector already has norm at least \(|v_{o_i}|\).
Otherwise let \(F_0\) be the connected component through the root in \(F\).
Then \(P_{F_0}v\) is orthogonal to the kernel of the restriction since every such kernel vector extends by zero to a kernel vector of \(B(\lambda)\).
If \(v_{o_i}\ne0\), this forces positive rank.
The other components have disjoint incident outputs, so
\[
 e^{-\Phi_k(u)} |v_{o_i}|
       \le \|B(\lambda)P_{F_0}v\|
       \le \|B(\lambda)P_F v\|
       \le \|B(\lambda)v\|+M\|(I-P_F)v\|.
\]
The case \(v_{o_i}=0\) is immediate.
For the rooted residual under the extra kernel hypothesis, C1378 gives zero root coordinate on each finite restriction kernel off a common null set.
Thus a trial with root coordinate one has distance at least one from that kernel.
The same component argument gives the asserted residual bound.

### Mass missed by a phase-dependent choice

Take \(v=E_s(\lambda)e_{o_i}\) and write \(q_i=\|v\|^2=v_{o_i}\in[0,1]\).
Use (9) with \(u=1+\log(2Cn/p_s)\), where \(p_s=p(E_s)\).
On the good phases for root \(i\),
\[
         e^{-2\Phi_k(u)} q_i^2
             \le 2s^2 q_i + 2 M^2\inf_{|F|\le k}\|(I-P_F)v\|^2 .
\]
Summing the integrals over these good sets retains at least \(p_s/2\) from the \(q_i\)'s because the sum of excluded measures is at most \(p_s/2\).
The good integrals of their squares therefore sum to at least \(p_s^2/(4n)\) by Cauchy–Schwarz.
This proves (10).

Under the linear distortion bound and the polynomial lower bound on \(p_s\),
\[
            \Phi_k(u)\le C_4\big(k^{3/2}+k\log(2+P)\big)
\]
with \(C_4\) depending only on the stated parameters.
Thus (10) at the indicated accuracy requires \(k^{3/2}+k\log(2+P)\ge c_4P\) for large \(P\).
For \(k\le P^{2/3}\) the second term is \(o(P)\) uniformly, proving the claimed lower bound.
For the rooted residual use \(u=1+\log(2CP^A/a)\) for large \(P\) when the event is possible, so the exceptional set cannot exhaust it.
The same comparison applies.

Finally C1114 takes \(B=W_0(1-z)^*(1-z)\) on a direct product with a fresh infinite cyclic factor, before any embedding into a finitely presented group.
Use representatives in the other factor.
Each fiber restriction is then \(|1-\lambda|^2\) times an integral scalar matrix obtained by restricting \(W_0\).
For positive rank on at most \(k\) inputs its least positive singular value is at least \(|1-\lambda|^2 M_0^{-(k-1)}\), by a nonzero integer maximal minor, with \(M_0=\max(2,\|W_0\|)\).
The arc \(|1-\lambda|<p_s/(4n)\) has measure at most \(p_s/(2n)\) by the chord length formula.
Repeat the proof of (10) with \(e^{-\Phi_k(u)}\) replaced by \((p_s/(4n))^2M_0^{-(k-1)}\).
The logarithm now costs \(O(k+\log(2+P))\) for fixed parameters, giving the linear requirement.

### Scope

The [crossing rank in C584, (6)](Yin_C_A0584_v1.md#the-logarithm-on-finite-sets-of-cosets) controls a single truncated integral.
Here the finite list of row patterns allows different windows at different depths and on different parts of a small subspace, even when the crossing ranks are large.
The cyclic estimate instead measures approximation of individual columns after observing the phase.
Neither estimate guarantees small leakage on a general torsion-free group.
They leave open divergence carried by sufficiently dispersed small spectral subspaces.

## Current assessment

[Selected decision](#decision-reviewed-moving-windows)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T09:00 |
| status | open |
| reason | The simultaneous estimate, its applications and the phase-dependent comparison await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Weighted windows, logarithmic bounds, leakage, cyclic phases and the two example families. |
| argument | [Argument](#argument) | Positive spectral measures, selection by row patterns, integration in depth and the common exceptional set. |
| dependency | [C134](Yin_C_A0134_v1.md#finite-coset-matrices) | Coset matrices and the diagonal trace calculation by right translation. |
| dependency | [C448](Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold) | Spectral comparison on the positive support. |
| dependency | [C482](Yin_C_A0482_v1.md#decision-reviewed-fixed-template) | Elimination and reduction to three terms per row and column before padding. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | The finite estimates in (2), the final heavy tails and the direct cyclic factor. |
| dependency | [C1375](Yin_C_A1375_v1.md#decision-reviewed-polynomial-information) | The common exceptional term and the separate Gaussian estimates in (7)–(8). |
| dependency | [C1378](Yin_C_A1378_v1.md#decision-reviewed-coset-precision) | Connected supports, maximal minors, exponent spans and the root kernel condition. |
| support | [C584](Yin_C_A0584_v1.md#the-logarithm-on-finite-sets-of-cosets) | Comparison with the crossing rank bound. |
| support | [C1098](Yin_C_A1098_v1.md#strict-compression-estimates) | The boundary calculation for a compressed projection. |
| support | [C1108](Yin_C_A1108_v1.md#statement) | The underlying finite torsion-free circuits tested using the small spaces of C1114. |
| support | [C1362](Yin_C_A1362_v1.md#accounting-for-different-errors-on-the-same-subspace) | Weighted use of a positive spectral measure. |

### Decision reviewed-moving-windows

| Field | Value |
| --- | --- |
| date | 2026-12-23T09:09 |
| status | proved |
| reason | The finite collection of row patterns permits one list for all weights of a given pattern and tag, with a uniform integral estimate. The common exceptional term for the cyclic minors gives the improved exponent at polynomial mass. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Weighted windows, logarithmic bounds, leakage, cyclic phases and the two example families. |
| argument | [Argument](#argument) | Positive spectral measures, selection by row patterns, integration in depth and the common exceptional set. |
| dependency | [C134](Yin_C_A0134_v1.md#finite-coset-matrices) | Coset matrices and the diagonal trace calculation by right translation. |
| dependency | [C448](Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold) | Spectral comparison on the positive support. |
| dependency | [C482](Yin_C_A0482_v1.md#decision-reviewed-fixed-template) | Elimination and reduction to three terms per row and column before padding. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | The finite estimates in (2), the final heavy tails and the direct cyclic factor. |
| dependency | [C1375](Yin_C_A1375_v1.md#decision-reviewed-polynomial-information) | The common exceptional term and the separate Gaussian estimates in (7)–(8). |
| dependency | [C1378](Yin_C_A1378_v1.md#decision-reviewed-coset-precision) | Connected supports, maximal minors, exponent spans and the root kernel condition. |
| support | [C584](Yin_C_A0584_v1.md#the-logarithm-on-finite-sets-of-cosets) | Comparison with the crossing rank bound. |
| support | [C1098](Yin_C_A1098_v1.md#strict-compression-estimates) | The boundary calculation for a compressed projection. |
| support | [C1108](Yin_C_A1108_v1.md#statement) | The underlying finite torsion-free circuits tested using the small spaces of C1114. |
| support | [C1362](Yin_C_A1362_v1.md#accounting-for-different-errors-on-the-same-subspace) | Weighted use of a positive spectral measure. |
| review | [R1337](../audits/reviews/Yin_R_A1337_v1.md#finding) | Independent inspection of the full estimates, uniformity, source interfaces and applications. |

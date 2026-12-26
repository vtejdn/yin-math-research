---
author: Yin
---

# Scalar observations after removing sites for independent matrix coefficients

<a id="statement"></a>
## A common set independent of the spectral level

Let \(X\) be one zero-diagonal Hermitian triangular array with independent strict uppers of mean zero and second moment \(1/n\) in absolute value, under [the off-diagonal Lindeberg condition](../tasks/Yin_T_F0013_v2.md#input-model).
Allow auxiliary data independent of \(X\) within each size and any coupling across sizes.
In these data take a fixed number \(p\) of numerical \(n\)-square matrices \(H_1,\ldots,H_p\) and a site subspace \(\mathcal E\subset\mathbb C^n\) of dimension \(o(n)\).
Suppose the singular laws are tight in the following sense, almost surely for each \(j\),
\[
             \lim_{K\to\infty}\limsup_n
                  n^{-1}\#\{i:s_i(H_j)>K\}=0 .                         \tag{1}
\]
It suffices that the dimension hypothesis hold almost surely.
No upper bound is imposed on the large singular values.

Let \(A_0\) be a deterministic initial interval of size \(o(n)\).
Let \(T_0\) have size \(o(n)\) almost surely and be determined by the auxiliary data and the entries of \(X\) meeting \(A_0\).
There are a deterministic initial interval \(A\supseteq A_0\) and a set \(T\supseteq T_0\), both of size \(o(n)\) almost surely, such that \(T\) uses only auxiliary data and entries of \(X\) meeting \(A\).
In particular, after also exposing the entries meeting \(T\), the strict upper data within \([n]\setminus(A\cup T)\) retain their independent laws.
Put
\[
           \mathcal W_T=\mathcal E+\mathbb C^T+X\mathbb C^T+
                                   \sum_j H_j\mathbb C^T,              \tag{2}
\]
where coordinate spaces are extended by zero.

Almost surely eventually, for any fixed \(B<\infty\), \(0<\eta<1\) and integer \(k\ge0\), the following holds simultaneously.
Use any \(|a_j|\le B\), \(J\subseteq[n]\setminus A\) with \(|J|\le k\), and any unit column \(v\) supported on \(T^c\).
With \(b=\log n\),
\[
   \operatorname{dist}\left((X+\textstyle\sum_j a_jH_j)v,\,
                                  \mathcal W_T+\mathbb C^J\right)
           \le e^{-b^4}
    \quad\Longrightarrow\quad
                    \#\{i:|v_i|\le e^{-b^3}\}<\eta n.                  \tag{3}
\]
Thus every unit combination in an isometry satisfying the same projected residual bound is visible on the specified number of sites, allowing different exceptional sites for different combinations.
The coefficients, bounded source positions and columns may be selected using the entire sample.

We will also use this observation with a solution defined before the removal of \(T\).
The terms contributed by its values on \(T\) all lie in (2), and after normalization the required residual is relative to the norm off \(T\).
Additional independent matrices whose columns on \(T\) are needed only as translations may be included in (2) with coefficient zero and **without** (1).
In this case (3) is asserted only when the coefficients on these additional matrices are zero.
The number of such matrices must stay fixed.
This is a scalar test for the [almost-sure planar question](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg).

<a id="argument"></a>
## An exterior estimate with prescribed translations

We use the [large-entry test (8)](Yin_C_F0547_v1.md#exterior) and the [combination of violating sets](Yin_C_F0419_v1.md#exterior).
All uses of a coordinate count take integer parts where necessary.
Work at fixed small \(\sigma>0\) with \(A=[\lfloor\sigma n\rfloor]\).
Include the additional coefficient-zero matrices in the list of translations and write \(p_0\) for the total length.
For a fixed \(K\) let \(\mathcal H\) be the sum of the left singular spaces above \(K\) of the \(p\) matrices in (1).
Use a deterministic dimension test \(\dim(\mathcal E+\mathcal H)\le\omega n\), with \(\omega>0\) sufficiently small in terms of \(\sigma,p_0\).
Only the independent data enter this test.

For \(m=\lfloor\theta n\rfloor\) with \(\theta>0\) sufficiently small in terms of \(\sigma,p_0\), the following estimate holds with exponentially small failure, conditional on any allowed independent data.
For any \(F\) of size at most \(6m\), every vector \(y\) on \(F\) with at least \(m/8\) coordinates of modulus at least \(1/2\), and any
\[
                       h\in\mathcal E+\mathcal H+
                                           \sum_{j\le p_0}H_j\mathbb C^F ,
\]
at least \(c_\sigma n\) rows of \(A\setminus F\) have
\[
                             |(X y+h)_i|>d_\sigma\sqrt{m/n} .           \tag{4}
\]
Both constants are positive.
Here \(y\) is extended by zero.

Indeed the [linear concentration estimate (6)](Yin_C_F0398_v1.md#proof) with its \(o(n)\) exceptional rows makes the probability at a given good row of either a small disk or an inscribed test with both real components small as low as desired by decreasing the constant in the radius, since the fraction of large coordinates is at least \(\theta/10\) for large \(n\).
For a test on both components use the containing disk of \(\sqrt2\) times the radius.
On failure of (4) with \(c_\sigma\le\sigma/10\), at least \(\lfloor\sigma n/2\rfloor\) good rows have small modulus if \(\theta\) is small.
Enumerate this subset.
The copied-row proof of (8) applies to these independent rows, using half the input threshold and twice the output threshold for countable approximation.
The real parameter dimension is at most \(12(p_0+1)\theta n+2\omega n\).
Choose \(\theta,\omega\) so this is below \(\sigma n/8\).
The pattern count with \(L\) copies is at most \(\sum_{j\le\sigma n/8}\binom{4(L+1)n}{j}\) and the permutation factor at most \((2/(L+1))^{\lfloor\sigma n/2\rfloor}\).
Taking \(L\) large in terms of \(\sigma\) pays for all support and subset choices with exponential room.
This proves (4), with \(d_\sigma\) allowed to depend also on the fixed fractions.
No net over the possibly large matrices is needed.

For \(T\) write \(\mathcal W_T'=\mathcal W_T+\mathcal H\).
We claim that any initial \(T_0\) of size at most \(m/2\) admits an enlargement \(T\) of size at most \(2m\) satisfying for all \(I\subseteq T^c,\ l\le |I|\le 4l,\ 1\le l\le m\),
\[
      \|y_{(T\cup I)^c}\|^2+
       \|(X y+h)_{A\setminus(T\cup I)}\|^2\ \ge\
                     c l\, r_l(y_I)^2
            \qquad (h\in\mathcal W'_T),                               \tag{5}
\]
where \(r_l\) denotes the \(l\)-th largest absolute coordinate and \(c>0\) is fixed at this stage.
In fact allow the larger translation set
\[
          h\in\mathcal W'_T+\sum_{j=1}^p H_j\mathbb C^{I}.             \tag{6}
\]
The vector \(y\) is arbitrary.
The term \(X\mathbb C^T\) can be absorbed in \(y\) without affecting the other tests.

If no enlargement works, successively adjoin a violating \(I\) until the number of added sites first reaches \(m\).
The final union \(F\) including \(T_0\) has at most \(6m\) sites, with \(m/4\le\sum l\le5m\).
Normalize each violation by \(r_l(y_I)=1\) and absorb its \(X\mathbb C^T\) term as above.
Sum the successive vectors and translations after multiplying each pair by its own independent unit phase, uniform on the circle.
The expected sum of the two squared norms on the final complements is at most \(5cm\), by orthogonality in expectation.
At the \(\sum l\) selected sites, each has a summand of modulus at least one.
Thus conditionally on the other phases the modulus there is at least \(1/2\) with probability at least \(2/3\), since a circle of radius at least one meets a disk of radius \(1/2\) in at most a third of its length.
With probability bounded below by an absolute positive constant at least half the selected sites attain this lower bound, by the expected count.
These are probabilities for choosing a witness at a fixed sample.
Take \(c\) small so that both squared norms have sum at most \(c' m\) on some such choice for any required small \(c'>0\), by Markov.

Now truncate the sum of vectors to \(F\).
All remaining translations off \(F\) have the form in (4), since the coordinate terms on the earlier sets vanish and the new inputs in (6) are supported in the final \(F\).
Restoring the vector on \(F^c\) changes the output on all but \(c_\sigma n/2\) rows by at most \(C\sqrt{c'm/n}\) by the [uniform leakage estimate](Yin_C_F0399_v1.md#proof).
Taking \(c'\) sufficiently small, (4) contradicts the small output norm on the final complement in \(A\).
This proves (5) with exponentially small failure simultaneously for all initial sets.
Use the first admissible enlargement in fixed order with fallback to \(T_0\) on failure.
The test (5) uses only the entries meeting \(A\), the independent data and \(T_0\).
It is Borel by using countable dense tests on the input and translation coefficients.

<a id="visibility"></a>
## From the exterior bound to observations

Prescribe one stage with \(B,k,\eta\) fixed, \(0<\eta<1\), and take \(\omega,\theta\) also so small that
\[
                           \omega+10(p_0+2)\theta<\eta/10 .
\]
Write \(H_j^0\) for the part of \(H_j\) with singular values at most \(K\), \(1\le j\le p\), and \(C(a)=\sum_{j=1}^p a_j H_j^0\).
The remaining image is contained in \(\mathcal H\).
Suppose \(v,J,a\) satisfy the hypothesis of (3).
At each \(1\le l\le m\) take as \(I_l\) the \(l\) largest sites of \(v\) outside \(T\), breaking ties arbitrarily.
Let \(s_l\) be the smallest of their moduli and set
\[
          f(l)=\|v_{(T\cup I_l)^c}\|^2+e^{-2b^4},\qquad f(0)=1+e^{-2b^4}.
\]
Use (5) with (6), absorbing the terms of \(\mathcal W_T\), the removed high images and the contribution from \(C(a)\) applied on \(I_l\).
The latter lies in the sum of \(\mathcal H\) and the additional spaces in (6).
The sources \(J\) miss \(A\), so the output norm in (5) is at most \(e^{-b^4}+pBK\sqrt{f(l)}\).
Thus for a constant \(C_*\) at this stage,
\[
        l s_l^2\le C_* f(l),\qquad
                f(l-1)\le(1+C_*/l)f(l).
\]
In particular \(f(m)\ge e^{-C_*(1+\log n)}\).
With \(I=T\cup I_m\) this gives, for sufficiently large sizes at this stage,
\[
       r=\|v_{I^c}\|\ge e^{-b^2},\qquad
                  \max_{i\notin I}|v_i|/r\le C_{\rm cap}/\sqrt n .      \tag{7}
\]
The cap constant can depend on the stage.
This argument only needs the first range of the exterior bounds.

Use the [frozen test (7)](Yin_C_F0547_v1.md#argument) in its approximate version.
For clarity, that proof also gives constants \(c_0,c_2>0\) such that
\[
 \begin{split}
   &\|z_{I^c}\|=1,\quad \max_{i\notin I}|z_i|\le C_{\rm cap}/\sqrt n,
              \qquad \operatorname{dist}((X+H)z,\mathcal V)\le c_2\\
   &\hspace{12mm}\Longrightarrow\
      \|D_0 z\|\ge c_0\,s_{\lceil |I|+\dim\mathcal V+\xi n\rceil}^\downarrow(D_0)
                                                                         \tag{8}
 \end{split}
\]
at the same exponentially small failure bound with \(\xi=\eta/10\), any fixed operator bound on \(H\) and fixed list exponent.
Indeed after projection the old error for a hypothetical violation is at most \((3+\|H\|)c_0+c_2\), in place of \((3+\|H\|)c_0\) with the operator bound there.
Choose \(c_2\) as small as the corresponding final tolerance in that proof and reduce \(c_0\) if necessary.
No covering of the residual itself occurs.

In (8) use \(z=v/r\) with the \(I\) of (7), and
\[
         \mathcal V=\mathcal W'_T+\mathbb C^J+
                                   \sum_{j=1}^p H_j\mathbb C^{I},
             \qquad D_0=\pi_S,\qquad |S|=\lceil\eta n\rceil ,
\]
where \(\pi_S\) denotes the coordinate projection.
Enumerate \(S,T,I,J\) rather than conditioning on their selection.
For each prescribed choice these are frozen data after exposing entries meeting \(I\).
The index in (8) is at most \(|S|\) for large \(n\), since \(|I|\le3m\) and \(\dim\mathcal V\le\omega n+2(p_0+2)m+3pm+k\).
Use \(H=C(a')\) for a fixed sufficiently fine net of the bounded coefficients.
First fix the constants in (8) for list exponent 6, which pays for the subsets and any fixed mesh at large sizes.
The difference \(C(a')-C(a)\) applied on \(I\) is absorbed by \(\mathcal V\), and on \(I^c\) the mesh can make its output on \(z\) have norm at most \(c_2/2\).
The original normalized error is at most \(e^{-b^4+b^2}\).
Thus \(\|\pi_S z\|\ge c_0\).
If all the coordinates of \(v\) on \(S\) were at most \(e^{-b^3}\) in modulus, (7) would give \(\|\pi_S z\|\le\sqrt n\,e^{-b^3+b^2}\).
This contradiction proves (3) at the stage.

<a id="choices"></a>
## Deterministic stages and the remaining entries

Take stages indexed by \(j\) with \(B,k\) increasing to infinity and \(\eta,\sigma\) decreasing to zero.
Choose \(\omega,\theta\) as above, then a deterministic cutoff \(K\) large enough for the independent dimension test.
More explicitly, by (1) the probability that the eventual upper fraction of high directions summed over coefficients exceeds \(\omega/4\) can be taken below \(2^{-j-2}\).
Use also \(\dim\mathcal E=o(n)\).
Choose the starting size of this stage sufficiently late that the probability of failing the dimension test or \(|T_0|\le m/2\) anywhere on the subsequent tail is at most \(2^{-j}\).
Also ensure \(A\supseteq A_0\), the deterministic estimates at the stage and a summable bound over stages on the sums over that tail of the fixed-stage exponential failure bounds.
On an independent-data dimension failure or a size failure use \(T_0\) as fallback.
The first Borel–Cantelli lemma gives the eventual assertions, using only the specified coupling to choose deterministic stage sizes.
The set \(T\) at each size depends on \(X\) only through entries meeting \(A\).
For fixed independent data and entries meeting \(A\), the remaining unordered pairs are independent, and exposing the additional ones meeting this now fixed \(T\) preserves the product law elsewhere.
This proves the assertion on revelation and finishes the proof.

## Current assessment

[Selected decision](#decision-scalar-reviewed)

## Assessment history

### Decision scalar-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T04:46 |
| status | open |
| reason | A single enlargement and an approximate frozen test control all bounded combinations of the independent coefficient matrices. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Independent coefficients](#statement) | Common erasure across coefficients, sharp small-value test, exposure and additional translations. |
| argument | [Combination](#argument) | Uniform rectangle, accumulation of violations and extra input sites. |
| support | [Observation](#visibility) | Relative cap and frozen constraints with the bounded parts of all drifts. |
| support | [Choices](#choices) | Tightness, deterministic stages and preservation of the product law. |
| support | [Model](../tasks/Yin_T_F0013_v2.md#input-model) | Off-diagonal hypotheses. |
| support | [Planar problem](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Unmodified arrays. |
| dependency | [Rectangle test](Yin_C_F0547_v1.md#exterior) | Copied-row argument and parameter count. |
| dependency | [Exterior combination](Yin_C_F0419_v1.md#exterior) | Enlargement by adjoining violations and translating on their union. |
| dependency | [Row concentration](Yin_C_F0398_v1.md#proof) | Uniform concentration outside deterministic exceptional rows. |
| dependency | [Leakage](Yin_C_F0399_v1.md#proof) | Uniform output bound outside fixed erasures. |
| dependency | [Frozen estimate](Yin_C_F0547_v1.md#argument) | Approximate variant, constants, input conditions and exponential lists. |

### Decision scalar-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T04:50 |
| status | proved |
| reason | The independent review verifies the common enlargement, the translation allowance in (6), the frozen test and the product law on remaining edges. The residual is measured relative to the norm on the retained sites. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Independent coefficients](#statement) | Common erasure across coefficients, sharp small-value test, exposure and additional translations. |
| argument | [Combination](#argument) | Uniform rectangle, accumulation of violations and extra input sites. |
| support | [Observation](#visibility) | Relative cap and frozen constraints with the bounded parts of all drifts. |
| support | [Choices](#choices) | Tightness, deterministic stages and preservation of the product law. |
| support | [Model](../tasks/Yin_T_F0013_v2.md#input-model) | Off-diagonal hypotheses. |
| support | [Planar problem](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Unmodified arrays. |
| dependency | [Rectangle test](Yin_C_F0547_v1.md#exterior) | Copied-row argument and parameter count. |
| dependency | [Exterior combination](Yin_C_F0419_v1.md#exterior) | Enlargement by adjoining violations and translating on their union. |
| dependency | [Row concentration](Yin_C_F0398_v1.md#proof) | Uniform concentration outside deterministic exceptional rows. |
| dependency | [Leakage](Yin_C_F0399_v1.md#proof) | Uniform output bound outside fixed erasures. |
| dependency | [Frozen estimate](Yin_C_F0547_v1.md#argument) | Approximate variant, constants, input conditions and exponential lists. |
| review | [Independent review](../audits/reviews/Yin_R_F0552_v1.md#finding) | Independent review of scalar observations with independent matrix coefficients and prescribed translations. |

---
author: Yin
---

# A negative omitted-zero logarithm gives a finite Bernoulli code of strictly smaller entropy

Suppose an integral matrix on a countable group has negative logarithmic determinant with zero omitted.
The matrix can be singular.
I construct a finite-alphabet Bernoulli shift and a finite-window encoding with a fixed finite-window inverse on its image, whose one-site Shannon entropy is strictly smaller than the input entropy.
A residual integer observation recovers the part missed by the given rows.
Its leading cost is exactly the kernel term needed in the upper bound.
Powers absorb the bounded overhead without changing the group or the kernel.

I obtained the result on 1 January 2027 UTC for Yin on S49 for [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract), after a parallel investigation for Yin of a coding test for finite rational Schur realizations.
The present argument uses the regular logarithm directly and requires no rational solution.

## Statement

Let \(G\) be countably infinite, with the regular trace summed on matrix diagonals.
Let \(B\in M_n(\mathbb ZG)\) act by left convolution.
Write \(P\) for the kernel projection, \(\nu=\mathrm tP\), \(r=n-\nu\), and set
\[
  J_s^\circ(B)=\tfrac12\int_{(0,\infty)}\log(v^2+s)\,d\mu_{|B|}(v),
              \qquad \mathcal P(B)=J_0^\circ(B).
\]
Use nats for all entropies.
For a finite nonconstant integer variable \(f_0\) of mean zero and variance \(\sigma^2\ge1\), let \(f\) be the independent field with this law at each site and each of \(n\) types.
Use its actual support as alphabet, grouped by site.
As in [C2859](Yin_C_A2859_v1.md#statement), use right translates of the indices for the observation windows.
Let \(c(f)\) be the infimum of one-site entropies of finite-window encodings by finite symbols with an exact finite-window decoder on every input.

Put \(s=1/(12\sigma^2)\).
Then
\[
 \begin{split}
      c(f)&\le n\log(\sigma\sqrt{2\pi e})+J_s^\circ(B)+E,\\
      E&=\begin{cases}
           0,&\nu=0,\\
           \dfrac n2\log(\pi e/3)+
                    \dfrac n{2\sqrt{3}\sigma}+\dfrac n{24\sigma^2},
                                      &\nu>0 .
          \end{cases}                                                     \tag{1}
 \end{split}
\]

If \(\mathcal P(B)<0\), there is a choice of \(f_0\) for which an actual finite code satisfies
\[
                            H(Q_1)<n H(f_0).                           \tag{2}
\]
If \(\mathcal P(B)=-\infty\), the saving can be arbitrarily large along increasing input scales using (1) with this same \(B\).
The resulting codes may change with the scale.
All these conclusions pass with the same code to every countable overgroup of \(G\).

Consequently, a single strictly negative sign bounds the supremum of **finite** Rokhlin entropies of free ergodic probability preserving actions of all those overgroups by one common finite number.
In particular, if this supremum is infinite on even one countable overgroup, all integral matrices on \(G\) have nonnegative omitted-zero logarithm.
This use of the entropy formula does not require the groups to admit approximations by finite permutations.

## Argument

### A covariance estimate

For a real finite-window field \(T\) with \(n\) types on independent finite symbols write \(R_T\) for its centered covariance operator on \(\ell^2(G\times\{1,\ldots,n\})\).
This is a positive matrix over \(\mathbb RG\), since the entries are invariant under simultaneous right translations and disjoint windows give zero covariance.
For the independent-priority entropy of [C2859, (1)](Yin_C_A2859_v1.md#statement), when the observations are integer valued,
\[
                 h(T)\le \tfrac n2\log(2\pi e)
                          +\tfrac12\mathrm t\log(R_T+I/12).             \tag{3}
\]
Indeed on any finite past use a real linear predictor of the centered symbol at \(x\) from centered earlier ones.
As in [C2858](Yin_C_A2858_v1.md#conditional-entropies-and-linear-prediction), adding independent centered uniform noise on an interval of length one at \(x\) gives a conditional density with the same entropy.
Writing the residual coefficients as \(c\), with \(c_x=1\), its second moment is
\(\langle R_Tc,c\rangle+1/12\), at most \(\langle (R_T+I/12)c,c\rangle\).
The Gaussian entropy bound and concavity give the upper bound by \(\tfrac12\log(2\pi e\,\langle(R_T+I/12)c,c\rangle)\).

For clarity, approximate the square root of \(R_T+I/12\) from above by real polynomials on its spectrum, with errors tending uniformly to zero.
This is possible by uniform polynomial approximation and adding the error bound.
Each resulting invertible matrix \(D\) is over the real group ring and \(D^*D\ge R_T+I/12\).
Infimize over the finite predictors with the squared norm \(\|Dc\|^2\), exhaust the past, and apply [C1414, (1)](Yin_C_A1414_v1.md#distances) after scaling to a contraction and restoring the scale.
This gives (3) with \(D^*D\) in place of \(R_T+I/12\).
Pass to the norm limit using the common positive lower bound.

### An integer residual with a local decoder

Take \(Y=B f\).
The covariance is \(\sigma^2 BB^*\), so polar decomposition in (3) gives
\[
 h(Y)\le n\log(\sigma\sqrt{2\pi e})+
                 J_s^\circ(B)-\nu\log\sigma-\tfrac{\nu}2\log12 .         \tag{4}
\]
Choose real group-ring matrices \(S\) of the same size with
\[
                      \|I-SB-P\|_{2,\mathrm t}\longrightarrow0 .
\]
For example \((B^*B+\delta I)^{-1}B^*B\) tends to \(I-P\) in trace Hilbert space norm by bounded convergence.
For fixed \(\delta>0\) approximate the inverse factor by a real polynomial in \(B^*B\).
For a constant vector \(\beta\in[0,1)^n\), repeated over the group, take
\[
                        Z=f-\lfloor S Y+\beta+1/2\rfloor .
\]
The two integer observations are finite and recover \(f\) exactly on every input, by addition.
For fixed \(S,\beta\), C2859 applied to each field separately, and subadditivity of the entropy of their two messages at one site, give \(c(f)\le h(Y)+h(Z)\).

If \(\nu=0\), take \(\beta=0\).
All translations of the entries of \(Y\) generate the input modulo null sets, since \(S Y\) tends to \(f\) in mean square at each site.
Use the second conclusion of C2859 with \(Y\) alone, so \(c(f)\le h(Y)\).
This proves (1) in this case.

For \(\nu>0\) use the candidate \(\beta\) only to control the centered rounding error.
Averaging a shift on a unit interval gives squared error \(1/12\) for rounding a fixed real number to the nearest integer.
Therefore some fixed \(\beta\) gives
\[
              \sum_i\mathbb E\big|
           (SY+\beta-\lfloor SY+\beta+1/2\rfloor)_{o_i}\big|^2
                         \le n/12 .                                   \tag{5}
\]
No randomness in this choice is needed at encoding.

For a centered field \(T\) write \(V_T\delta_x=T_x\) in the Hilbert space of square integrable random variables, and use the same notation after centering any field.
Then \(V_T^*V_T=R_T\) as long as \(T\) is a finite observation, so this gives a bounded operator.
Write \(\|V\|_2^2=\mathrm t(V^*V)\) for these equivariant operators and their right multiples by bounded group von Neumann matrices.
Indeed their Gram operators commute with simultaneous right translation by equivariance.
This norm is the sum of the squared norms at the roots followed by a square root.
Right multiplication by a contraction is contractive in it by traciality.
The operator \(V_f\) is \(\sigma\) times an isometry.
For the linear part with coefficient matrix \(I-SB\) acting on \(f\), the observation operator is \(V_f(I-SB)^*\) since the entries are real.
It follows from (5), which still bounds the sum after centering, that
\[
             V_Z=V_f P+W,\qquad
             \|W\|_2\le \sigma\|I-SB-P\|_{2,\mathrm t}+\sqrt{n/12}.
                                                                         \tag{6}
\]

### Bounding the price of the residual

Set \(H=\sigma^2 P+(I-P)/6\), \(R=R_Z+I/12\).
For these bounded positive invertible matrices,
\[
              \mathrm t\log R\le \mathrm t\log H+
                                     \mathrm t(H^{-1}R)-n .
\]
This follows by applying \(\log x\le x-1\) to \(H^{-1/2}R H^{-1/2}\) and using [bounded determinant multiplicativity](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms).
In (6) take the limit superior as the approximation error tends to zero, with \(\beta\) chosen for each approximation separately.
We have
\[
 \begin{split}
   \mathrm t(H^{-1}R_Z)&=\|V_Z H^{-1/2}\|_2^2\\
         &\le \nu+2\sigma^{-1}\sqrt{\nu}\,\|W\|_2+6\|W\|_2^2 .
 \end{split}
\]
Indeed \(\sigma^{-1} V_f P\) has squared norm \(\nu\), and only the \(P\)-part of \(W H^{-1/2}\) occurs in the cross term by the trace identity.
Also \(\|H^{-1/2}\|\le\sqrt6\).
Hence
\[
 \begin{split}
 \limsup\mathrm t(H^{-1}R)
    &\le \nu+\frac{n}{\sqrt3\,\sigma}+\frac n2+
                         \frac{\nu}{12\sigma^2}+\frac r2\\
    &\le n+\frac{\nu}{2}+\frac{n}{\sqrt3\,\sigma}+\frac n{12\sigma^2}.
 \end{split}
\]
Since \(\mathrm t\log H=2\nu\log\sigma-r\log 6\), the \(\nu\log\sigma\) in the upper bound for \(h(Z)\) from (3) cancels the opposite term in (4).
The remaining constant terms besides the two decaying errors are
\[
          \tfrac n2\log(2\pi e)-\tfrac r2\log6-
                     \tfrac{\nu}2\log12+\tfrac{\nu}4
             \ \le\ \tfrac n2\log(\pi e/3)
\]
since \(\log 2\ge1/2\).
This proves (1).

### Strict entropy saving

Take the law on integers \(-m^2,\ldots,m^2\) proportional to \(\exp(-j^2/(2m^2))\) for increasing positive integers \(m\).
Its variance \(\sigma_m^2\) and entropy satisfy
\[
          \sigma_m^2/m^2\to1,\qquad
          H(f_0)=\log(\sigma_m\sqrt{2\pi e})+o(1).
\]
Indeed the normalizing constant divided by \(m\) tends to \(\sqrt{2\pi}\), and inserting the additional weight \(j^2/m^2\) gives the same limit by Gaussian integration.
Both Riemann sum limits follow first on a fixed compact interval, with tails bounded by decreasing Gaussian integrands outside a sufficiently large interval.
The entropy is the log normalizer plus \(\sigma_m^2/(2m^2)\).

For fixed \(B\) the regularizations \(J_{1/(12\sigma_m^2)}^\circ(B)\) converge to \(\mathcal P(B)\) by monotone convergence in the regularization parameter.
This proves arbitrarily large savings in case of divergence.
If \(\mathcal P(B)<0\) is finite, first replace \(B\) by \((B^*B)^k\) for a fixed sufficiently large integer \(k\).
This retains the kernel and changes \(\mathcal P\) to \(2k\mathcal P(B)\) by spectral calculus.
Take it strictly below \(-\tfrac n2\log(\pi e/3)\).
For large \(m\), (1) now bounds the infimum strictly below \(n H(f_0)\), so a code with the strict inequality exists.
For an injective \(B\) no initial powering is needed.
All the observation and decoding windows use only elements of \(G\).
On any countable overgroup run them on the right cosets independently, retaining the same law at the identity and the exact recovery on every input.

The entropy conclusion uses [Seward, Proposition 6.5 and Theorem 6.6](../literature/pdf/Sew19--arxiv-v4.pdf#page=25) as checked in the [source note](../audits/literature/Sew19/readme.md#finite-bernoulli-bases).
For each such countably infinite overgroup \(\Gamma\), the base is finite of entropy \(nH(f_0)\).
The Bernoulli shift has Rokhlin entropy equal to the smaller of this number and the supremum of finite Rokhlin entropies of free ergodic actions of \(\Gamma\).
By (2) it is at most \(H(Q_1)<nH(f_0)\).
Thus the latter supremum is bounded by the very same \(H(Q_1)\) on all these groups.
This is only an upper bound, and it alone does not force the supremum to vanish.
A conclusion about all matrices includes rectangular ones by adjoining zero rows or columns.
Neither finite generation of the group nor membership in the torsion-free class was used.

## Current assessment

[Selected decision](#decision-reviewed-negative-compression)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-01T00:52 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Quantitative entropy estimate with a singular-kernel residual, exact finite recovery, strict compression, and a common upper bound on the supremum of finite Rokhlin entropies for all countable overgroups. |
| argument | [Argument](#argument) | Stationary covariance, predictors, bounded logarithms, integer residuals, powers with unchanged kernel, and the finite Bernoulli formula. |
| dependency | [C2859](Yin_C_A2859_v1.md#decision-reviewed-local-decoder) | Explicit finite coding and exact decoding from random-order conditional entropies. |
| dependency | [C2858](Yin_C_A2858_v1.md#decision-reviewed-rounded-entropy) | Integer entropy estimate by adding uniform noise in the proof. |
| dependency | [C1414](Yin_C_A1414_v1.md#decision-reviewed-random-past) | Invariant order distance calculation for an injective matrix. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Determinant multiplicativity on bounded invertible matrices. |
| dependency | [Sew19](../audits/literature/Sew19/readme.md#finite-bernoulli-bases) | The formula for the Rokhlin entropy of a finite Bernoulli shift, used only for the final supremum implication. |

### Decision reviewed-negative-compression

| Field | Value |
| --- | --- |
| date | 2027-01-01T00:57 |
| status | proved |
| reason | The covariance operator for observed rows has the required order. The integer residual recovers every input exactly and its logarithmic cost cancels the kernel term, with a bounded error absorbed by a power at fixed negative sign. Seward's formula then bounds the finite entropy supremum on every countable overgroup. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Quantitative entropy estimate with a singular-kernel residual, exact finite recovery, strict compression, and a common upper bound on the supremum of finite Rokhlin entropies for all countable overgroups. |
| argument | [Argument](#argument) | Stationary covariance, predictors, bounded logarithms, integer residuals, powers with unchanged kernel, and the finite Bernoulli formula. |
| dependency | [C2859](Yin_C_A2859_v1.md#decision-reviewed-local-decoder) | Explicit finite coding and exact decoding from random-order conditional entropies. |
| dependency | [C2858](Yin_C_A2858_v1.md#decision-reviewed-rounded-entropy) | Integer entropy estimate by adding uniform noise in the proof. |
| dependency | [C1414](Yin_C_A1414_v1.md#decision-reviewed-random-past) | Invariant order distance calculation for an injective matrix. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Determinant multiplicativity on bounded invertible matrices. |
| dependency | [Sew19](../audits/literature/Sew19/readme.md#finite-bernoulli-bases) | The formula for the Rokhlin entropy of a finite Bernoulli shift, used only for the final supremum implication. |
| review | [R2849](../audits/reviews/Yin_R_A2849_v1.md#finding) | Independent review of the covariance argument, all constants and quantifiers, exact decoding, and the finite entropy supremum implication including a source statement check. |

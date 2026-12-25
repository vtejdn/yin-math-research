---
author: Yin
---

# Kernel dimension and omitted logarithm from an injective pencil of determinant one

To a positive contraction we associate a two-level operator on an independent moving lamp.
The operator is injective with logarithmic determinant zero.
The kernel dimension of the input is visible in the leading inverse square term of its singular tail.
Subtracting the contributions of a kernel and a unit input from its truncated second logarithmic moment recovers the omitted-zero logarithm of the contraction, with a uniform error tending to zero.

I obtained the estimates on 25 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0004](../tasks/Yin_T_A0004_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
They use [the integrable profile error of C1849](Yin_C_A1849_v1.md#statement).

## Statement

Take a positive contraction \(A\) in a von Neumann algebra with a faithful normal finite trace \({\rm Tr}\) of total mass \(n\).
Write \(\mu_A\) for its spectral measure, \(d=\mu_A(\{0\})\), and use the tensor product with the group probability trace of \(L=\mathbb Z\wr\mathbb Z\), denoted by the same trace symbol when including the first factor.
With the lamp \(x\) at zero and the shift \(U\), let
\[
   Y_\lambda(A)=I-(I-\lambda A)(1-x)U,\qquad 0<\lambda\le1/2,\qquad
   W_\lambda(A)=(-\log|Y_\lambda(A)|)_+ .
\]
Then \(Y_\lambda(A)\) is injective with \({\rm Tr}\log|Y_\lambda(A)|=0\).
Use \(v,\Psi\) of C1849.
At every fixed \(\lambda\),
\[
      \lim_{t\to\infty} t^2 {\rm Tr}\,\mathbf1_{[0,e^{-t}]}(|Y_\lambda(A)|)
                              = v d/2 .                              \tag{1}
\]

For \(T>0\) put \(M_\lambda(A,T)={\rm Tr}\big[(W_\lambda(A)\wedge T)^2\big]\), using the trace of the square.
For \(a\in[0,1/2]\) put \(m(a,T)=\tau\big[((-\log|X_a|)_+\wedge T)^2\big]\) in the same convention, with the single lamp operator \(X_a\) of C1849 and probability trace \(\tau\).
Set
\[
  \begin{split}
      E_\lambda(A,T)&=M_\lambda(A,T)-d\,m(0,T)-(n-d)m(\lambda,T),\\
      H(s,u)&=2\int_0^s[\Psi(wu)-\Psi(w)]\,\frac{dw}{w}
                  \qquad(0<u\le1),\\
      \epsilon(\lambda)&=
       \sqrt{\frac{\log(2+\log(1/\lambda))}{1+\log(1/\lambda)}} .
  \end{split}
\]
Uniformly in all inputs and \(T>0\),
\[
  \left| E_\lambda(A,T)-
              \int_{(0,1]}H(\lambda T,u)\,d\mu_A(u)\right|
                    \le C n \epsilon(\lambda).                       \tag{2}
\]
Moreover \(H(s,u)\) increases to \(v\log(1/u)\) as \(s\to\infty\), and for \(s\ge1\)
\[
           |H(s,u)-v\min(\log s,\log(1/u))|\le C .                   \tag{3}
\]
The following identities hold in the extended reals.
\[
      \lim_{\substack{\lambda\downarrow0\\ \lambda T\to\infty}}
              E_\lambda(A,T)
      =\lim_{\lambda\downarrow0}\lim_{T\to\infty} E_\lambda(A,T)
      = v\int_{(0,1]}\log(1/u)\,d\mu_A(u).                            \tag{4}
\]
At each fixed \(\lambda\), the inner limit exists and differs from the last integral times \(v\) by at most \(C n\epsilon(\lambda)\) when finite, with simultaneous divergence otherwise.
Thus for injective \(A\), \({\rm Tr}\, W_\lambda(A)^2<\infty\) exactly when \({\rm Tr}\log A>-\infty\).

## Argument

### Disintegrating the profile

In the spectral measure of \(A\) at \(u\), the operator has the form \(X_{\lambda u}\).
Indeed for moments of the Gram operator expand into powers of \(A\) times independent lamp operators and use the tensor trace.
This identifies the bounded spectral laws by polynomial approximation and hence all nonnegative integrals.
Injectivity and the log identity now follow from C1849 by integration, since the positive parts of the logarithms are uniformly bounded.
Also
\[
  t^2 {\rm Tr}\,\mathbf1_{[0,e^{-t}]}(|Y_\lambda(A)|)
      =\int_{[0,1]}\Psi(t\lambda u)\,d\mu_A(u)
                                  + O(n\sqrt{\log t/t}) .            \tag{5}
\]
This gives (1) by dominated convergence as \(\Psi(0)=v/2\) and \(\Psi\) decays exponentially.
The atom contributes precisely \(d\,m(0,T)\) to the truncated second moment.
Thus
\[
   E_\lambda(A,T)=\int_{(0,1]}[m(\lambda u,T)-m(\lambda,T)]\,d\mu_A(u).
\]

### An error independent of the truncation

For fixed \(u>0\) the last integrand equals
\[
           2\int_0^T t(F_{\lambda u}(t)-F_\lambda(t))\,dt,
\]
by integrating the tail, using \(F_a\) of C1849.
For
\[
            B=2+\tfrac12\log(1/\lambda),\qquad S=\min(B,T)
\]
we first bound the portion through \(S\).
The norm distance of \(X_{\lambda u}\) and \(X_\lambda\) is at most \(2\lambda\).
A perturbation of norm \(\eta\) moves singular quantiles by at most \(\eta\).
This is the norm estimate in [Fack and Kosaki, proof of Proposition 2.7, p. 277](../literature/pdf/FK86.pdf#page=10) for bounded operators, with their decreasing singular numbers in [Definition 2.1 and Proposition 2.2, pp. 273–274](../literature/pdf/FK86.pdf#page=6) corresponding almost everywhere to reversed probability quantiles here.
Indeed the trace of the spectral subspace of the first modulus through \(x'\) is at most that of the second through \(x'+\eta\), since the former subspace has trivial intersection with the second subspace strictly above \(x'+\eta\).
Use the trace dimension inequality and then interchange the operators.
Taking increasing generalized inverses of the two distribution functions proves the assertion, including atoms.
The function \(w\mapsto((-\log w)_+\wedge S)^2\) extended by its limit at zero is \(2S e^S\)-Lipschitz on the positive half-line.
Integrating on common quantiles gives
\[
              |m(\lambda u,S)-m(\lambda,S)|\le 4 S e^S\lambda .
\]
The corresponding profile contribution is \(H(\lambda S,u)=O(\lambda S)\) since \(\Psi'\) is bounded.

For \(T>B\) use the second line of C1849 (1) on \([B,T]\).
The main terms integrate to \(H(\lambda T,u)-H(\lambda B,u)\).
The error after multiplication by \(2t\) has integral bounded by
\[
                 C\int_B^\infty \frac{\sqrt{\log t}}{t^{3/2}}\,dt
                             \le C'\sqrt{\log B/B}
\]
by summing over dyadic ranges beginning at \(B\).
Together these bounds give (2) since \(B e^B\lambda\le C\epsilon(\lambda)\).

### Removing the scale

The function \(\Psi\) decreases from \(v/2\) to zero since \(\sinh w/w\) increases.
Thus \(H(s,u)\) is nonnegative and nondecreasing in \(s\).
Substituting in the first term of its integral after cutting off at a positive lower endpoint gives
\[
             H(s,u)=v\log(1/u)-2\int_{su}^s\Psi(w)\,\frac{dw}{w}.
\]
This proves the stated limit.
For \(s\ge1\) the last integral with multiplier two differs by at most an absolute constant from \(v(\log(1/(su)))_+\).
Indeed \(2\Psi(w)-v\mathbf1_{\{w\le1\}}\) is absolutely integrable against \(dw/w\), by smoothness at zero and exponential decay.
This proves (3).

For \(\lambda>0\), \(m(\lambda,\infty)<\infty\) by C1849 (1).
The integral defining \(E_\lambda(A,T)\) after removing the atom is a nondecreasing term minus a term with a finite limit.
Thus the inner limit exists, and (2) and monotone convergence give its assertion including divergence.
Finally \(\epsilon(\lambda)\to0\), so both limits of (4) follow.
The scalar estimate (2) and its proof require no lower bound on the positive spectrum.

## Current assessment

[Selected decision](#decision-reviewed-log-recovery)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-25T03:24 |
| status | open |
| reason | Uniformity in the cutoff and treatment of the kernel and infinite moments await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Recovery of the kernel dimension and the omitted logarithmic integral by the singular tail and truncated second moments. |
| argument | [Argument](#argument) | Spectral disintegration, comparison of common quantiles at shallow levels and integration of the profile at depth. |
| dependency | [C1849](Yin_C_A1849_v1.md#decision-initial) | The single lamp logarithm and the integrable singular tail estimate (1). |

### Decision reviewed-log-recovery

| Field | Value |
| --- | --- |
| date | 2026-12-25T03:27 |
| status | proved |
| reason | I accept the proof with the uniform profile error now verified. Removing the kernel term exactly leaves a scalar comparison with an error integrable uniformly in the positive spectral parameter. I added the quantile attribution identified in R1813. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Recovery of the kernel dimension and the omitted logarithmic integral by the singular tail and truncated second moments. |
| argument | [Argument](#argument) | Spectral disintegration, comparison of common quantiles at shallow levels and integration of the profile at depth. |
| dependency | [C1849](Yin_C_A1849_v1.md#decision-reviewed-uniform-lamp) | The single lamp logarithm and the integrable singular tail estimate (1). |
| support | [FK86](../literature/pdf/FK86.pdf#page=10) | Attribution for the norm estimate in the proof of Proposition 2.7, with the quantile comparison proved locally. |
| review | [R1813](../audits/reviews/Yin_R_A1813_v1.md#finding) | Independent inspection of the full recovery argument using C1849 at the same scope as now accepted. |

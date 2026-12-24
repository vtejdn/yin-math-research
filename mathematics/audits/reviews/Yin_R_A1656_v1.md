---
author: Yin
---

# Negative moments of the final Schur complement

## Finding

At 2026-12-24T15:04 UTC an independent agent for Yin checked the full [proposal of 2026-12-24T15:02 UTC](../../claims/Yin_C_A1696_v1.md#decision-initial), including the examples.
The reviewer had no part in development and received the fixed proposal in isolation, then read the mathematical inputs at their cited uses.
No proposer dialogue, defense, other version or prior finding on this proposal entered the review.
The argument establishes (1)–(5) under the stated assumptions.
The checks below concern the cited interfaces and this proof, without a new audit of unrelated conclusions in the inputs or of Task completion.

### Spectral comparison

Freeness extends to the support projection \(Q\) of \(H\) by bounded approximation as in C1694.
The traces of \(P\) and \(I-Q\) sum to \(1+a+c-p>1\) in the strict case, so compressing C1342 (6) to \(Q\) gives the claimed \(h\).
At \(a+c=p=1\) faithfulness gives \(P=Q=I\).
In either case \(hH\le H^{1/2}PH^{1/2}\le H\) fixes the support trace at \(p\), and polar decomposition of \(PH^{1/2}\) transfers its positive law to \(PHP\).

Write \(V\) for the unit upper triangular matrix with upper right block \(-(EHE)^{-1}EHF\).
The leading gap in C1694 makes both \(V\) and its inverse bounded even when the full compression is singular.
Direct multiplication gives \(V^*PHPV=EHE\oplus B\), with just \(B\) and the identity change of coordinates if \(a=0\).
Put \(m_V=\|V^{-1}\|^{-2}\) and \(M_V=\|V\|^2\) in the \(P\) corner.
For \(A\le D\) the upper spectral space of \(A\) above \(x\) intersects the spectral space of \(D\) at or below \(x\) trivially, giving C1681's trace comparison even at atoms.
Subtracting those upper tails from equal support traces and applying the bounds \(m_V P\le VV^*\le M_V P\) gives, below the leading gap,
\[
 N_H(x/M_V)\le cN_B(x)\le N_H(x/(m_V h)).
\]
The factor \(c\) converts the last corner law to the original trace.
Taking \(C=\max(1,M_V,1/(m_V h))\) proves (1), and integration against \(s x^{-s-1}dx\) tests every inverse moment of order \(s>0\).

### Critical trace and endpoints

When \(p=a+c<1\), C1694 gives full support in the last corner.
For small \(x>0\), \(u=p-f_H(x)\) lies in \((a,p)\) and \(t=(u-a)/c\) lies in \((0,1)\).
The real inverse relation gives \(x_B(t)=x(1-t)u/[t(1-u)]\), exactly (2).
As \(x\) increases from zero, \(t\) decreases continuously from one, so \(z=x_B(t)\) parametrizes an interval from zero in increasing order.
Thus \(df_B\) on this interval is the image of \(df_H/c\) under \(z\), with \(z(x)/(xf_H(x))\to K=p/[c(1-p)]>0\).

For \(0<s<1\), integration of the positive kernel \(z^{-s}t/(t+z)^2\) in \(z\) gives a finite positive constant times \(t^{-s}\) for \(t>0\).
The part above one is bounded by one.
The change of parameter therefore tests finiteness of \(\int_0^\epsilon x^{-s}\,d(f_H^{1-s})\).
Writing \(x^{-s}\) as its value at \(\epsilon\) plus the integral of \(s u^{-s-1}\) gives the finite term \(\epsilon^{-s}f_H(\epsilon)^{1-s}\) plus \(s\) times the integral in (3) up to \(\epsilon\).
All exchanges use nonnegative integrands, so this also detects divergence without assuming a vanishing weighted boundary term.

The linear lower bound on \(f_H\) forces divergence at \(s=1/2\) and hence at all higher orders.
For \(s/(1-s)<\min(1,\beta_H)\) the intermediate exponent \(\lambda\) used in the proof gives a positive power \(\lambda(1-s)-s\) in (3).
In the reverse direction the integral over \([x,2x]\) dominates \(2^{-s}\log(2)\,x^{-s}f_H(x)^{1-s}\).
Finiteness thus gives \(N_H(x)=o(x^{s/(1-s)})\), sufficient for every strictly smaller positive order.
This proves (4) also for \(\beta_H=0\) and \(\beta_H=\infty\).
When \(0<\beta_B<1/2\), (3) tests the moment at \(\beta_B\) itself.

Finally \(z\sim KLx^{1+\gamma}\) gives the coefficient \(L^{1/(1+\gamma)}K^{-\gamma/(1+\gamma)}/c\) in (5).
For a finite first inverse moment, \(f_H(x)/x\) increases to that moment as \(x\downarrow0\).
For the projection \(f_H(x)=px/(1+x)\), so the coefficient reduces to \(\sqrt{(1-p)/c}\) as asserted.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1696_v1.md#statement) | All regimes, positive laws, inverse moments, threshold, asymptotics and examples in (1)–(5). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1696_v1.md#argument) | Whole proof including comparison, the inverse parameter, Stieltjes substitution, divergence, both threshold bounds and constants. |
| [Finding](#finding) | [C1342](../../claims/Yin_C_A1342_v1.md#decision-reviewed-free-geometric-sums) | Inequality (6) for the free pair with total trace \(1+a+c-p>1\). |
| [Finding](#finding) | [C1681](../../claims/Yin_C_A1681_v1.md#decision-reviewed-relative-logarithm) | Upper spectral tails for ordered bounded operators in a finite trace. |
| [Finding](#finding) | [C1694](../../claims/Yin_C_A1694_v1.md#decision-reviewed-schur-interval) | Tracial setting, leading gap and two-block elimination, normalized support and real inverse transform on the required interval. |

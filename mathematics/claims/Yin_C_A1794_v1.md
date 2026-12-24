---
author: Yin
---

# Uniform logarithmic moments below two with a cyclic quotient of any order

Let two nonidentity elements \(u,x\) of a torsion-free group satisfy the condition that all \(u\)-conjugates of \(x\) commute.
Every trinomial on \(1,u,ux\) with distinct labels has uniformly bounded negative logarithmic moments below two after normalization.
The estimate also holds for two products of linear factors with compatible orientations.
It allows the cyclic quotient by the conjugates to be finite and the phase of a full turn to be determined by the weights.

I obtained the estimates on 24 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
They use [C1793](Yin_C_A1793_v1.md#statement) for cancellation, [C1792](Yin_C_A1792_v1.md#binomial-fluctuations-without-a-logarithmic-factor) for fluctuations and [C1789](Yin_C_A1789_v1.md#statement) for an independent shift.

## Statement

Let \(\Gamma=\langle u,x\rangle\) be torsion-free with \(u,x\ne1\),
\[
      x_i=u^{-i}x u^i,\qquad
      H=\langle x_i:i\in\mathbb Z\rangle\ \text{abelian},
      \qquad d=[\Gamma:H]\le\infty .
\]
Use the regular probability trace and write \(\ell=\tau\log|\,\cdot\,|\), counting a kernel as \(-\infty\).
Let \(s\ge1\) and take
\[
  X=f(x)-u g(x),\qquad
  f(z)=a\prod_{j=1}^s(1+r_j z),\qquad
  g(z)=b\prod_{j=1}^s(1+q_j z),\qquad |r_j|,|q_j|\le1 .
\]
Put \(M=\max(|a|,|b|)>0\).
For \(t\ge2\) one has
\[
       \boxed{\quad \tau\mathbf1_{[0,M e^{-t}]}(|X|)
                        \le C_s t^{-2}(1+\log t)^2 .\quad}              \tag{1}
\]
Thus \(X\) is injective and all positive moments below two of \((-\log(|X|/M))_+\) are uniformly integrable.
The largest modulus of a group coefficient may replace \(M\), with an adjusted \(C_s\).

In particular (1) with an absolute constant and the largest coefficient modulus holds for any nonzero complex linear combination of three distinct labels \(1,u,ux\) as above.
The second logarithmic moment can be infinite even for integral coefficients and \(d=\infty\).

### Cost of the finite quotient

Write \(\widetilde X\) for the corresponding operator with \(u\) replaced by a generator of an independent infinite cyclic extension of \(H\) acting in the same way.
For \(d<\infty\) the rule \(h(x_i)=1\) defines a homomorphism \(h:H\to\mathbb Z\), and \(k=h(u^d)\ne0\).
With \(K=|k|\), one has
\[
   |\ell(X)-\ell(\widetilde X)|
      \le C_s\frac{\log(2d)}d,\qquad
   |\ell(X)-\ell(\widetilde X)|
      \le C_s\frac{\log(2K/d)}K\quad(K\ge 2sd).                       \tag{2}
\]
Here (2) uses the displayed factorizations of \(f,g\) with the indicated \(u,x\).

## Argument

### An infinite shift and one period

Right cosets preserve the regular law in a larger group.
If one weight vanishes the other acts, up to translation, as a scalar function on the Haar circle since \(x\) has infinite order.
The bound
\(\Pr(|1+r z|\le y)\le C y\) for \(0<y\le1\) and \(|r|\le1\) follows by measuring an arc.
The union bound on the factors gives (1) and the two logarithms coincide.
For the matrix argument below suppose \(ab\ne0\).

On the compact dual of \(H\) take Haar probability and put
\[
     F_i=\log|f(\chi(x_i))|,\qquad
     G_i=\log|g(\chi(x_i))|,\qquad
     H_i=G_i-F_i.
\]
Use \(\mu\) for the invariant conditional expectation of \(H_0\) under the dual action taking site \(i\) to \(i+1\).
The binomial bound [C1792 (3)](Yin_C_A1792_v1.md#binomial-fluctuations-without-a-logarithmic-factor) applied to each factor gives
\[
         \mathbb E\left|\sum_{i=j}^{j+n-1}(H_i-\mu)\right|^2
                         \le C_s n .                                  \tag{3}
\]
The two log weights are individually square integrable and the one with prefactor of modulus \(M\) has an exponential lower tail relative to \(\log M\) by the arc estimate.
Divide both weights by \(2^s M\) to apply [C1789 (3)](Yin_C_A1789_v1.md#statement), reversing the shift if needed.
This proves (1) for \(\widetilde X\), covering \(d=\infty\).

Now \(d<\infty\), \(v=u^d\in H\), and \(x_{i+d}=x_i\).
In the rational vector space of \(H\) the average projection onto the fixed space sends each \(x_i\) to the same vector \(w=d^{-1}\sum_{i=0}^{d-1}x_i\), using additive notation.
The vector \(v\) is fixed and nonzero by torsion-freeness.
Since the \(x_i\) generate \(H\), this implies \(w\ne0\) and the projection on \(H\) takes the form \(y\mapsto h(y)w\) for the claimed integer homomorphism.
In particular \(k=h(v)\ne0\) and \(d v=k\sum_{i=0}^{d-1}x_i\) in \(H\).

Use the sites \(u^i H,\ 0\le i<d\), writing basis elements as \(u^i y,\ y\in H\).
Fourier transform in \(y\) gives the matrix \(X_\chi\) with diagonal part \(f_i=f(\chi(x_i))\) and shift part sending column \(i\) to row \(i+1\bmod d\) with entry \(-g_i=-g(\chi(x_i))\), multiplied by \(\chi(v)\) at the wrap.
The two parts add also when \(d=1\).
The trace is the expected normalized matrix trace, as can be checked on each group element by testing for a fixed site and zero translation there.
For the independent shift, use the same matrices with the wrap phase replaced by an independent uniform circle variable.
This follows by the same decomposition over the abelian subgroup generated by \(H\) and the \(d\)-th power of the independent shift.

### Cancellation over one period

Set
\[
             Y=\chi(v)\prod_{i=0}^{d-1}g_i/f_i,\qquad
             B=\log\frac{\max(1,|Y|)}{|1-Y|}.
\]
All the weights are nonzero almost surely.
Multiply \(\chi\) by the character \(y\mapsto z^{h(y)}\) for an independent Haar circle variable \(z\).
This preserves the Haar law.
For each fixed original \(\chi\), the new \(Y\) has exactly the form of [C1793](Yin_C_A1793_v1.md#statement) with \(m=2sd\) and exponent \(k\).
In particular \(Y=1\) has probability zero, and
\[
      \mathbb E|B|\le C_s\log(2d),\qquad
      \mathbb E B^2\le C_s d\log^2(2d).                                 \tag{4}
\]
The determinant of \(X_\chi\) is \((1-Y)\prod f_i\).
Replacing the wrap phase by a Haar phase replaces the conditional mean of \(\log|1-Y|\) by \(\log\max(1,|Y|)\) by Jensen's formula as recalled in C1793.
Thus
\[
                \ell(\widetilde X)-\ell(X)=\mathbb E B/d .
\]
Integrability follows from (4) and the integrability of the log weights.
This proves (2), using also [C1793 (2)](Yin_C_A1793_v1.md#statement) for the second bound.

### The least singular value

For a fixed \(\chi\) off the exceptional sets, write
\[
          X_\chi=(I-U D_{g/f})D_f,\qquad
          X_\chi^{-1}=\frac{D_f^{-1}}{1-Y}
                                  \sum_{j=0}^{d-1}(U D_{g/f})^j ,
\]
where \(U\) is the cyclic shift with the given wrap and \(D\) denotes a diagonal matrix of values.
Indeed the \(d\)-th power of the weighted shift is \(Y I\).
Define
\[
           Z=\max_{0\le j\le d}
                 \left|\sum_{i=0}^{j-1}(H_i-\mu)\right| .
\]
Here \(\mu=d^{-1}\sum_{i=0}^{d-1}H_i\) because the action has period dividing \(d\).
Every cyclic interval of length \(j\le d\) has sum of \(H_i\) at most \(j\mu+2Z\) since the centered sum over the full period vanishes.
Thus its sum is at most \(\log\max(1,|Y|)+2Z\).

If \(M=|a|\), the formula for the inverse gives
\[
      \log^+(M\|X_\chi^{-1}\|)
            \le\log d+\max_{0\le i<d}(\log M-F_i)_++B_++2Z .           \tag{5}
\]
If \(M=|b|\), first multiply by \(-U^{-1}\) and use the inverse formula with \(g\) on the diagonal and the backward shift.
Then \(Y\) is inverted, leaving \(B\) unchanged, the centered interval sums still have modulus at most \(2Z\), and \(G_i\) replaces \(F_i\) in (5).
By the exponential lower tail the maximum in either case has second moment \(O_s(\log^2(2d))\).

We have \(\mathbb E Z^2\le C_s d\log^2(2d)\).
Extend the sequence to the least power of two \(N\ge d\) by periodicity.
Each initial interval is a union of aligned dyadic intervals with at most one at each size.
At any size the maximum absolute centered sum has squared expectation at most the sum of the second moments over the partition, hence at most \(C_s N\) by (3).
Taking the \(L^2\) triangle inequality over the sizes proves the bound.
Equations (4) and (5) now give
\[
                 \mathbb E\left[\big(\log^+(M\|X_\chi^{-1}\|)\big)^2\right]
                              \le C_s d\log^2(2d).                     \tag{6}
\]

Changing the wrap phase changes the matrix by rank at most one.
The number of singular values up to a given threshold therefore increases by at most one, by intersecting the small singular subspace with the kernel of the difference.
An increase requires the least singular value of the new matrix to be at most that threshold.
Consequently the left side of (1) is bounded by the independent shift estimate plus
\[
         d^{-1}\Pr\big(\log^+(M\|X_\chi^{-1}\|)\ge t\big)
           \le\min\left(\frac1d,\frac{C_s\log^2(2d)}{t^2}\right).
\]
Use the first bound for \(d>t^2\) and the second otherwise.
This proves (1).

### Consequences

The moment assertion follows by integrating (1), and the largest group coefficient modulus is at most \(2^{s+1}M\), so a bounded shift of \(t\) suffices for that normalization.
For a trinomial choose the larger of the two coefficient moduli at \(u,ux\) as the prefactor of the shifted weight.
If necessary replace \((u,x)\) by \((ux,x^{-1})\).
The conjugates still generate the same abelian subgroup since conjugation by \(x\) on it is trivial.
Both choices have nonidentity shift by distinctness.
If both shifted coefficients vanish the assertion is immediate.

Finally [C1206](Yin_C_A1206_v1.md#three-asymptotics) gives a positive leading term of order \(t^{-2}\) for \(1-a(1-a^{-1}b)\) on the integral Heisenberg group with generators \(a,b\) and central commutator.
Take \(u=a,\ x=a^{-1}b\).
The conjugates differ by central powers, and the homomorphism sending \(a,b\) both to one in the integers kills their ratio, so \(d=\infty\).
The lower asymptotic makes the second moment diverge.

## Current assessment

[Selected decision](#decision-reviewed-cyclic-moments)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T23:04 |
| status | open |
| reason | The finite trace, winding comparison, inverse bound and applications await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform normalized spectral tail, the finite quotient error and critical exponent for trinomials. |
| argument | [Argument](#argument) | The average projection gives a nonzero winding exponent. A cyclic inverse and a rank one comparison charge cancellation only to the least singular value. |
| dependency | [C1793](Yin_C_A1793_v1.md#decision-reviewed-winding) | Both moment estimates, the signed decay and the circle mean identity. |
| dependency | [C1792](Yin_C_A1792_v1.md#decision-reviewed-local-levels) | Binomial variance (3). |
| dependency | [C1789](Yin_C_A1789_v1.md#decision-reviewed-stationary-blocks) | Stationary tail (3) and reversal. |
| dependency | [C1206](Yin_C_A1206_v1.md#decision-reviewed-rotation-tail) | Positive leading asymptotic for the integral Heisenberg example. |

### Decision reviewed-cyclic-moments

| Field | Value |
| --- | --- |
| date | 2026-12-24T23:08 |
| status | proved |
| reason | I accept (1), (2) and the threshold example after independent inspection of the winding, trace, inverse and comparison estimates. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform normalized spectral tail, the finite quotient error and critical exponent for trinomials. |
| argument | [Argument](#argument) | The average projection gives a nonzero winding exponent. A cyclic inverse and a rank one comparison charge cancellation only to the least singular value. |
| dependency | [C1793](Yin_C_A1793_v1.md#decision-reviewed-winding) | Both moment estimates, the signed decay and the circle mean identity. |
| dependency | [C1792](Yin_C_A1792_v1.md#decision-reviewed-local-levels) | Binomial variance (3). |
| dependency | [C1789](Yin_C_A1789_v1.md#decision-reviewed-stationary-blocks) | Stationary tail (3) and reversal. |
| dependency | [C1206](Yin_C_A1206_v1.md#decision-reviewed-rotation-tail) | Positive leading asymptotic for the integral Heisenberg example. |
| review | [R1756](../audits/reviews/Yin_R_A1756_v1.md#finding) | Independent inspection of the whole statement, proof, degenerate cases and the invoked inputs. |

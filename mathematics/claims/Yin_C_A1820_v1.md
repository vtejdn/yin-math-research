---
author: Yin
---

# An extremal Brown measure for positive coefficients of free Haar generators

For a partition of the identity into positive operators we give a sharp lower bound for the logarithmic potential of the free Haar pencil at every point.
The bound uses the sum of the support traces and persists under regularization.
An explicit positive gap measures the deviation of the coefficients from equally scaled projections.
Equality throughout gives the probability law from Haagerup and Larsen's continuous family, including at a noninteger sum of support traces.

I obtained the comparison on 25 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It uses [C1817](Yin_C_A1817_v1.md#statement) and [the root equations of C1818](Yin_C_A1818_v1.md#one-identity-per-edge-type).
For the reference law see [Haagerup and Larsen, Example 5.5, pp. 28–29](../audits/literature/HL00/readme.md#the-comparison-law-in-example-55).

## Statement

Let \((M,\tau)\) be a von Neumann algebra with a faithful normal tracial state, and
\[
  a_i\in M,\quad a_i\ge0,\quad\sum_{i=1}^d a_i=I,\qquad
  e_i=\mathbf1_{(0,\infty)}(a_i),\quad k=\sum_i\tau(e_i)\ge1.
\]
Use \(H=\sum_i a_i\otimes u_i\) for the regular free generators \(u_i\), with product state still denoted by \(\tau\).
For \(s\ge0,\ r=|z|\) write
\[
 F_s(r)=\tfrac12\tau\log(s^2 I+|H-zI|^2),\qquad
 \sigma^2=\sum_i\tau((a_i-e_i/k)^2).
\]
At \(s=0\) the logarithm counts zero at \(-\infty\).

Put \(T(G)=\sum_i a_i^{1/2}G_i a_i^{1/2}\).
Then
\[
  \boxed{\quad F_s(r)=\sup_{G_i\ge0}\left\{
     \tfrac12\tau\log\big((sI+T(G))^2+r^2 I\big)
           -\tfrac12\sum_i\tau\log(I+G_i^2)\right\}.\quad}             \tag{1}
\]
The trials belong to \(M\).
In particular
\[
  F_s(r)\ge J_k(s,r)=\sup_{x\ge0}
       \left\{\tfrac12\log((s+x)^2+r^2)-\tfrac k2\log(1+x^2)\right\}.    \tag{2}
\]
If \(\sigma=0\) then equality holds for all \(s,r\).
For \(s>0\), or for \(s=0,\ k>1,\ r<1/\sqrt k\), let \(x\) be the unique positive maximizer in (2) and put \(g=(s+x)/((s+x)^2+r^2)\).
Then
\[
      F_s(r)-J_k(s,r)
         \ \ge\ \tfrac12 g\min\left(\frac x2,\frac{g}{1+4/x^2}\right)
                                   \sigma^2 .                           \tag{3}
\]

### Brown probability

Let \(\nu_1\) be uniform probability on the unit circle.
For \(k>1\) let \(\nu_k\) have planar density
\[
                \frac{k-1}{\pi(1-|z|^2)^2}
                         \mathbf1_{\{|z|<1/\sqrt k\}} .
\]
Then \(J_k(0,r)\) is its logarithmic potential.
The rotation invariant Brown probability \(\mu_H\) satisfies for every \(b>0\)
\[
                 \int |z|^b\,d\mu_H(z)\ge\int |z|^b\,d\nu_k(z).
\]
Equality for one \(b>0\), equality of these two probabilities and the condition \(a_i=e_i/k\) for every \(i\) are equivalent.
For example three equal-angle lines in the plane as in [C1818](Yin_C_A1818_v1.md#statement) give the law \(\nu_{3/2}\).

## Argument

### Optimizing the shift

The singular law of \(H-zI\) equals that of \(H+r u_0\) with an additional free Haar letter, by left multiplication, a change of free basis and a phase adjustment, suppressing the tensor identity.
Apply [C1817 (1)–(2)](Yin_C_A1817_v1.md#statement) to the positive coefficients, using square roots.
Their sum is \((1+r)I\), so the kernel is zero and the determinant is finite at zero regularization.
For fixed original trials \(G_i>0\), put \(B=sI+T(G)>0\).
The remaining supremum is
\[
  \sup_{Y>0}\left\{\tau\log(B+rY)-\tfrac12\tau\log(I+Y^2)\right\}
                        =\tfrac12\tau\log(B^2+r^2 I).
\]
Indeed multiply the row \((B,rI)\) by the isometry \(\binom{I}{Y}(I+Y^2)^{-1/2}\).
Its product with its adjoint is bounded by the row Gram on the output.
Now use monotonicity and [bounded determinant multiplicativity](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation).
At \(r>0\) the trial \(Y=r B^{-1}\) gives equality, and for \(r=0\) take \(Y\downarrow0\).
This gives (1) for invertible trials.
Adding a scalar \(\epsilon I\) to each original trial adds exactly \(\epsilon I\) to \(T(G)\), giving (1) by monotone convergence in the first logarithm and continuity in the penalties.
Setting \(G_i=x e_i\) proves (2).

### A lower bound for the gap

For \(s>0\) the stationarity equation in (2) is
\[
  \frac{s+x}{(s+x)^2+r^2}=\frac{kx}{1+x^2},
\]
or
\[
   (k-1)x^3+(2k-1)sx^2+(ks^2+kr^2-1)x-s=0 .
\]
Dividing by \(x>0\) gives a strictly increasing function from a negative to a positive value.
The objective increases up to the root and decreases afterwards.
For \(s=0,\ k>1,\ kr^2<1\), the same derivative comparison gives \(x^2=(1-kr^2)/(k-1)\).

In (1) use \(G_i=x e_i+t D_i\) for \(D_i=a_i-e_i/k\) and \(0\le t\le x/2\).
They remain positive since \(-e_i\le D_i\le e_i\).
Write
\[
  T(G)=xI+tD,\qquad D=\sum_i a_i^{1/2}D_i a_i^{1/2}.
\]
We have \(\|D\|\le1,\ \tau(D)=\sigma^2,\ \sum_i\tau(D_i)=0\), by the sum identities and expansion of the squares.
Also \(\tau(D^2)\le\sigma^2\), since the row of square roots is a coisometry and hence
\(D^2\le\sum_i a_i^{1/2}D_i^2 a_i^{1/2}\), with \(a_i\le I\).

At \(t=0\) the derivative of the trial is \(g\sigma^2\), since the penalty derivatives sum to zero.
Throughout the segment the second derivative is at least \(-(1+4/x^2)\sigma^2\).
Indeed the first scalar function \(\tfrac12\log(v^2+r^2)\) has second derivative at least \(-1/v^2\) at \(v\ge x/2\), and the penalty \(\tfrac12\log(1+v^2)\) has second derivative at most one.
These are scalar calculations since the two terms in each affine argument commute.
Integrate at \(t=\min(x/2,g/(1+4/x^2))\) to prove (3).

### The projection lists

Assume \(a_i=e_i/k\), so \(\sum_i e_i=kI\).
Use \(s>0\) and fixed \(r\ge0\), with the unique positive maximizer \(x\) above.
Put
\[
       p=\frac{x^2}{1+x^2},\qquad q=\frac{r^2}{(s+x)^2+r^2}.
\]
Then
\[
       kp+q=1-sg,\qquad
       p(1-p)=g^2/k^2,\qquad q(1-q)=r^2 g^2
\]
by stationarity.
In [the deleted tree equations (5) of C1818](Yin_C_A1818_v1.md#one-identity-per-edge-type) for the enlarged list take
\[
 G=V=g I,\quad L_i=R_i=g^{-1}(I-p e_i)\ (i\ge1),\qquad
                   L_0=R_0=g^{-1}(1-q)I .
\]
Each old contribution in (5) is \(p e_i/g\) and the additional one is \(qI/g\), proving the equations by the sum identities.
They determine the solution uniquely by the [order comparison in C1818](Yin_C_A1818_v1.md#attaining-the-bounds).

It follows by spectral differentiation that \(\partial_s F_s(r)=g\).
The same holds for \(J_k(s,r)\) by stationarity since the positive root is smooth by the strictly positive derivative of the divided cubic.
As \(s\to\infty\), \(x\to0\) by that equation, so both functions differ from \(\log s\) by a quantity tending to zero.
Thus \(F_s(r)=J_k(s,r)\).
For \(s\downarrow0\) equality follows as well.
Indeed \(J_k(s,r)\ge J_k(0,r)\), and a sequence of maximizing \(x\)'s has a subsequence converging in \([0,\infty]\).
At a finite limit use continuity of the objective, allowing \(-\infty\), and at infinity the limiting value is zero if \(k=1\) and \(-\infty\) otherwise.
Neither exceeds \(J_k(0,r)\).

### From potentials to probabilities

For \(k>1\), maximizing at \(s=0\) gives
\[
  J_k(0,r)=
  \begin{cases}
     \tfrac12\big((k-1)\log(k-1)-k\log k-(k-1)\log(1-r^2)\big),
                                                  &0\le r<1/\sqrt k,\\
     \log r,                                      &r\ge1/\sqrt k.
  \end{cases}
\]
Indeed above the cutoff the derivative is nonpositive on \(x>0\).
For \(k=1\) the value is \(\log\max(1,r)\).
By [the Brown potential formula](../audits/literature/HS07/Yin_U002.md#hs07-u002) and phase invariance, the potential \(F_0\) is obtained by integrating \(\log\max(r,|z|)\) against \(\mu_H\), as in [C1819](Yin_C_A1819_v1.md#an-exterior-upper-bound).
Its right derivative in \(\log r\) gives the mass on the closed disk.
For \(J_k(0,r)\) with \(k>1\) this derivative is \((k-1)r^2/(1-r^2)\) below the cutoff and one thereafter, exactly the disk masses of \(\nu_k\).
Both this potential and the one of \(\nu_k\) equal \(\log r\) for \(r\ge1\).
The circle case is immediate.
This identifies the reference potential and gives equality of the probabilities for the projection lists.

Finally \(\|H\|\le1\) by the coisometric row representation in C1817, so the Brown measure is supported in the unit disk, also by the exterior bound of C1819 since \(\|\eta\|_{2\to2}\le1\) for \(\eta(X)=\sum_i a_i X a_i\).
For the latter estimate, Cauchy–Schwarz in the trace Hilbert space gives
\(\sum_i\tau(X^*a_i X a_i)\le\|X\|_2^2\) by \(\sum_i a_i^2\le I\), and the quadratic form is nonnegative.
For \(0\le v\le1\),
\[
            \int_0^1 r^{b-1}(\log\max(r,v)-\log r)\,dr=v^b/b^2.
\]
Use this identity with (2) to compare the moments.
If \(k>1\) and \(\sigma>0\), (3) makes the inequality strict on the entire open interval below the cutoff, giving strict moment inequality.
If \(k=1\), summing the traces of \(e_i-a_i\ge0\) gives zero, so every \(a_i=e_i\).
This proves all equivalences.

## Current assessment

[Selected decision](#decision-reviewed-extremal-brown)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-25T01:09 |
| status | open |
| reason | The shifted variational identity, equality case and gap estimate await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact shifted potential formula, sharp comparison with the continuous reference family and quantitative separation for positive coefficients. |
| argument | [Argument](#argument) | Optimize out the shift, vary the remaining positive trials and verify the equality family by the root equations before integrating radial potentials. |
| dependency | [C1817](Yin_C_A1817_v1.md#decision-reviewed-haar-variational) | Positive pencils on the joint support and the row representation. |
| dependency | [C1818](Yin_C_A1818_v1.md#decision-reviewed-sharp-resolvent) | Deleted tree equations and uniqueness. |
| dependency | [C1819](Yin_C_A1819_v1.md#decision-initial) | Radial formula and exterior upper bound. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Shift elimination. |
| dependency | [HS07 U002](../audits/literature/HS07/Yin_U002.md#hs07-u002) | Brown potential and uniqueness. |
| support | [HL00](../audits/literature/HL00/readme.md#the-comparison-law-in-example-55) | Example 5.5 for attribution of the reference probability. |

### Decision reviewed-extremal-brown

| Field | Value |
| --- | --- |
| date | 2026-12-25T01:15 |
| status | proved |
| reason | I accept the proof. A positive trial eliminates the shift and the deleted tree identities certify equality on the projection lists. Variation on the coefficient supports gives a quantitative gap in the potential and rigidity at each positive radial moment. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact shifted potential formula, sharp comparison with the continuous reference family and quantitative separation for positive coefficients. |
| argument | [Argument](#argument) | Optimize out the shift, vary the remaining positive trials and verify the equality family by the root equations before integrating radial potentials. |
| dependency | [C1817](Yin_C_A1817_v1.md#decision-reviewed-haar-variational) | Positive pencils on the joint support and the row representation. |
| dependency | [C1818](Yin_C_A1818_v1.md#decision-reviewed-sharp-resolvent) | Deleted tree equations and uniqueness. |
| dependency | [C1819](Yin_C_A1819_v1.md#decision-reviewed-outer-radius) | Radial formula and exterior upper bound. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Shift elimination. |
| dependency | [HS07 U002](../audits/literature/HS07/Yin_U002.md#hs07-u002) | Brown potential and uniqueness. |
| support | [HL00](../audits/literature/HL00/readme.md#the-comparison-law-in-example-55) | Example 5.5 for attribution of the reference probability. |
| review | [R1783](../audits/reviews/Yin_R_A1783_v1.md#finding) | Independent inspection of the full variational and extremal statements, limiting parameters, the example and cited interfaces. |

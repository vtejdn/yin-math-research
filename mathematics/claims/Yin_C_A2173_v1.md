---
author: Yin
---

# A one-sided test for a divergent logarithm and a length bound for polynomial identities

On 28 December 2026 UTC a delegated researcher for Yin proposed comparing \(I-T^2\) with \((I-U)^2\) for two selfadjoint contractions of the same law, and studied polynomial identities along nested subgroups.
I developed a trace test, a test on short spectral intervals and a finite support bound that needs no nesting.
This project deduction concerns [torsion-free A0006](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions).
It replaces the [exact Gram identity with a specified negative factor](Yin_C_A2074_v1.md#a-fixed-negative-factor-at-every-step) by sufficient conditions on a single pair.
Existence of such a group-ring pair is open.

## Statement

### Two tests at the upper endpoint

Let \(T,U\) be selfadjoint contractions of the same symmetric law in a finite von Neumann algebra with a faithful normal tracial state \(\tau\).
Assume \(T\ne0\) and \(I-T\) injective.
Put
\[
  A=I-T^2,\quad p_x=\mathbf1_{[1-x,1]}(U),\quad F(x)=\tau(p_x),
  \qquad W=(I+U)/2.
\]
Use the finite positive measure \(\nu(J)=\tau(A\mathbf1_J(U))\) and define
\[
       R=\int (1-u)^{-2}\,d\nu(u)
        =\frac14\sum_{n\ge0}(n+1)\tau(AW^n).                         \tag{1}
\]
The series is nonnegative term by term.

Either of the following conditions suffices.

1. \(R\le1\).
2. \(\|U\|=1\) and, for some \(C>0,\ d\ge0\), for all sufficiently small \(x>0\),
   \[
        \tau(Ap_x)\le C x^2(1+\log(1/x))^d F(x).                     \tag{2}
   \]

Then for some \(a>0\) and all sufficiently large \(t\),
\[
                F(e^{-t})\ge a/t,\qquad
                \tau\log(I-T)=-\infty .                              \tag{3}
\]
In particular \(A\le(I-U)^2\) suffices without assuming the norm is one.
When the norm is one, \(A\le C(I-U)^2\) suffices for any finite \(C>0\).
No commutation of \(T,U\) is assumed.

For matrices over \(\mathbb Q G\) use the normalized regular matrix trace.
Clearing a positive integer denominator of \(I-T\) gives a single injective integral matrix with omitted-zero logarithm \(-\infty\), refuting both bounds in the class containing \(G\).
In the scalar case on a torsion-free group, a nonzero kernel of \(I-T\) would itself give a nonintegral nullity since \(T\) has symmetric law.
In that case [C1114](Yin_C_A1114_v1.md#statement) gives a torsion-free counterexample to both bounds, potentially on a different group and at a different size.

### A bound on the number of polynomial steps

Let \(T_0,\ldots,T_m\), \(m\ge1\), be selfadjoint contractions in \(M_k(\mathbb Q G)\) for any discrete group \(G\), all of the same symmetric law with \(1\) in its support and no atom there.
Put \(X_j=T_j^2\).
For \(1\le j\le m\), require a sign character on \(G_j=\langle\operatorname{supp}T_j\rangle\) equal to \(-1\) on each label of \(T_j\).
Count a label once across all entries.
Write \(E_H\) for deletion of coefficients outside a subgroup \(H\).
There is no containment requirement on successive groups.

Suppose the same real polynomial \(f\) satisfies \(f(1)=1,\ f'(1)=0\) and
\[
                       X_{j-1}=f(T_j),\qquad 1\le j\le m.             \tag{4}
\]
Then
\[
        m\le\max\{|\operatorname{supp}T_0^2\setminus\{e\}|,
                    1+|\operatorname{supp}T_0^4\setminus\{e\}|\}.     \tag{5}
\]
If one assumes only \(E_{G_j}X_{j-1}=f(T_j)\), the bound
\(m\le|\operatorname{supp}T_0^2\setminus\{e\}|\) still holds whenever the even part of \(f\) is \(a+bz^2\) with \(b\ne0\).
In particular this excludes indefinite repetition with a quadratic compressed square.
Here the polynomial conditions at the endpoint in the exact or compressed setting are automatic when each pair \(T_{j-1},T_j\) satisfies either test above.

## Argument

### Passing from a trace to a tail

Use the joint probability measure of left multiplication by \(A\) and right multiplication by \(U\) at the unit vector \(I\) of \(L^2(\tau)\).
These are commuting selfadjoint operators.
Write \(v,u\) for the corresponding real variables.
Their marginal laws are the laws of \(A,U\), and integrating \(v\) against a bounded function of \(u\) gives integration of that function against \(\nu\).
In particular \(R=\mathbb E[v/(1-u)^2]\), and (1) follows by monotone convergence from the scalar power series.
The variables \(v\) and \(1-u\) are strictly positive almost surely by symmetry and injectivity.

If \(\tau\log(I-T)>-\infty\), symmetry and equality of laws give
\[
           \mathbb E\log v=2\mathbb E\log(1-u).
\]
Thus \(R\le1\) forces \(v=(1-u)^2\) almost surely by \(z-1-\log z\ge0\) with equality only at one.
This is impossible since their means are \(1-\tau(T^2)\) and \(1+\tau(T^2)\).
In particular the first test implies divergence, hence unit norm.
For every \(\delta>0\) it also gives arbitrarily large \(t\) with \(F(e^{-t})\ge e^{-\delta t}\), since an eventual exponential upper bound would make the negative logarithm integrable.
The operator comparisons in the statement imply the corresponding tests by taking traces against spectral projections of \(U\).

For \(0<x,y<1\), symmetry gives
\[
    2F(y)\ \ge\ \Pr[v\le y]\ \ge\ F(x)-\tau(Ap_x)/y .               \tag{6}
\]
Indeed \(1-T^2\le y\) in the scalar functional calculus means \(|T|\ge\sqrt{1-y}\ge 1-y\).
The second bound discards the part with \(v>y\) on the event \(u\ge1-x\).

Under the first test, \(\tau(Ap_x)\le x^2 R\le x^2\).
Take \(t_0\) arbitrarily large as above with \(\delta=1/4\) and \(s=-\log F(e^{-t_0})\le t_0/4\).
Define
\[
         t_{j+1}=2t_j-s-(2j+4)\log 2,\qquad j\ge0.
\]
Then \(t_j/2^j\ge t_0-s-6\log 2\ge t_0/2\) by summing the geometric series.
For sufficiently large \(t_0\) this also makes the sequence strictly increasing.
Set \(F_j=F(e^{-t_j})\).
Using \(x=e^{-t_j},\ y=e^{-t_{j+1}}\) in (6) gives
\[
                2^{j+1} F_{j+1}\ge 2^j F_j-2^{-j-4}F_0 .
\]
Thus \(F_j\ge(7/8)2^{-j} F_0\).

For the second test choose \(t_0\) large and \(F_0=F(e^{-t_0})>0\), using symmetry, unit norm and faithfulness.
Use instead
\[
               t_{j+1}=2t_j-(d+2)\log(1+t_j).
\]
At sufficiently large \(t_0\) the sequence grows by a factor at least \(3/2\).
Since \(t_j\le 2^j t_0\), the total decrease in \(t_j/2^j\) is at most \((d+2)(\log(1+t_0)+\log 2)\), so again \(t_j\ge 2^j t_0/2\).
Now (6) gives \(2F_{j+1}\ge F_j(1-C/(1+t_j)^2)\).
All factors are positive and their product is positive because the losses are summable.
In both cases monotonicity between \(t_j\) and \(t_{j+1}\) gives (3).
Integration proves divergence also under the second test.
Multiplication by a common denominator adds only a finite constant to the logarithm and passage to the summed matrix trace multiplies it by \(k\).
The supporting subgroup is finitely generated and has the same spectral measure by right coset decomposition.

### Endpoint contact and deletion of coefficients

In the compressed identity \(E_{G_j}X_{j-1}=f(T_j)\), the expectation is a positive unital compression, so \(0\le f\le1\) on the common spectrum.
Indeed it restricts the quadratic form to the subgroup and all other right cosets give equivalent copies of that restriction.
For the pair at this step, \(\nu\) has density \(1-f\) with respect to the common law, by trace preservation against the subgroup algebra.
Under the first test a nonzero constant or linear leading order for \(1-f\) at one contradicts finiteness of \(R\) by (3).
Under (2) either order would give \(1-f(u)\ge c(1-u)\) near the endpoint for some \(c>0\).
It follows that
\[
           F(x)-F(x/2)\le (2C/c)x(1+\log(1/x))^d F(x).
\]
Iteration on \(x/2^n\) starting at sufficiently small \(x\) would give a positive atom at one, again by a positive infinite product.
This proves the asserted contact.

Write \(K_j\) for the kernel of the sign character in \(G_j\).
On polynomials in \(T_j\), \(E_{K_j}\) retains exactly the even part.
Every succession of such expectations on a finite sum can change it at most once per occupied nonidentity label, since a deleted coefficient never returns.
If only the compressed identity holds and the even part is \(a+bz^2\), applying \(E_{K_j}\) to \(X_{j-1}\) gives \(aI+b X_j\).
There is a change because the odd part is nonzero by \(f'(1)=0,\ b\ne0\), and no nonzero polynomial vanishes on the infinite spectrum.
Since \(b\ne0\), successively applying \(E_{K_1},\ldots,E_{K_m}\) to \(X_0\) changes the result every time.
This proves the bound for compressions.

### Exact identities

Assume (4).
If \(f\) is even then \(X_{j-1}=P(X_j)\) where \(P(1)=1,\ P'(1)=0\).
For a sufficiently small \(r>0\), \(P\) carries the common spectrum in \([1-r,1]\) into \([1-r/2,1]\).
The common law of the \(X_j\) is invariant under \(P\), so this interval and all its successive halvings at one have the same positive mass.
That would give an atom.

Call a polynomial mixed here if it has both a positive even degree and an odd degree with nonzero coefficients.
Every nonconstant polynomial in a mixed polynomial is mixed.
In fact if the inner polynomial has degree \(l\) and its largest term of opposite parity has degree \(e>0\), composition on the left by a polynomial of degree \(r\ge1\) gives nonzero terms of degrees \(rl\) and \((r-1)l+e\).
The latter degree comes only from using the degree \(e\) term once in the leading power.
If \(f\) is mixed, start with \(X_0\).
At step \(j\), a nonconstant polynomial in \(X_{j-1}\) becomes a mixed polynomial in \(T_j\) by (4).
The expectation \(E_{K_j}\) deletes a nonzero odd part and leaves a nonconstant polynomial in \(X_j\).
This gives the first bound of (5).

The remaining case is \(f(z)=h+p(z)\) with \(p\) odd and nonzero.
Here \(h=\tau(X_j)\) by symmetry, so \(0<h<1\) and \(h\) is rational by the matrix coefficient hypothesis.
We have \(p(1)=1-h,\ p'(1)=0\).
Write
\[
            p(z)=zL(z^2),\qquad g(x)=x L(x)^2,\qquad
            l=\deg g=\deg p\ge3 .
\]
The degree \(l\) is odd.
We show below that \(g(h+y)\) is mixed.
Start with \(X_0^2\).
After the first expectation the result is \(h^2 I+g(X_1)\).
If the current polynomial is \(Q(g(X_j))\) for nonconstant \(Q\), then \(Q(g(h+y))\) is mixed.
Putting \(y=p(T_{j+1})\) and taking \(E_{K_{j+1}}\) deletes a nonzero odd part and leaves a nonconstant polynomial in \(p(T_{j+1})^2=g(X_{j+1})\).
This counts every step after the first against the support of \(T_0^4\), proving (5).

### The possible center of the odd polynomial

If \(g(h+y)\) were not mixed, its even part would be constant, so
\[
                      g(x)+g(2h-x)=2c,\qquad c=g(h)>0.
\]
Indeed \(g\) is nonnegative for \(x\ge0\), so \(c=0\) would give vanishing on \([0,2h]\).
The polynomials \(L(x)\) and \(L(2h-x)\) are coprime by the displayed identity.
Both divide \(g'(x)=g'(2h-x)\).
Their degrees sum to \(l-1\), so comparison of leading coefficients and squaring give
\[
                x(2h-x)g'(x)^2=l^2 g(x)(2c-g(x)).
\]
As \(g(1)=(1-h)^2>0\) and \(g'(1)=0\), we have \(g(1)=2c\).
Define \(H(z)=g(h+hz)/c-1\).
Then \(H(1)=1\) by \(g(0)=0\), and
\[
                    (1-z^2)H'(z)^2=l^2(1-H(z)^2).
\]
Differentiating and cancelling \(2H'\) gives \((1-z^2)H''-zH'+l^2 H=0\).
Thus \(H(\cos\theta)=\cos(l\theta)\) by the elementary second order equation with initial values \(1,0\).
The polynomial equation gives \(H'(1)=l^2\), and \(H(z)>1\) for \(z>1\) by the identity \(H(\cosh t)=\cosh(lt)\), obtained from the same equation.

Now \(z_*=1/h-1>0\) satisfies \(H(z_*)=1,\ H'(z_*)=0\).
Consequently \(0<z_*<1\) and \(z_*=\cos(2\pi j/l)\) for some integer \(j\).
The rational number \(2z_*\) is the sum of an \(l\)-th root of unity and its inverse, hence an algebraic integer.
It must be one, which would require a primitive sixth root and contradict odd \(l\).
This proves the required parity assertion.

### Scope

The obstruction uses the exact polynomial relation or the specified compression and the sign on each set of labels.
It permits different subgroups and coefficients at the successive steps.
The tests (1)–(2) require neither a polynomial relation nor a sign character.
For a probability-space calibration the [independent-sign construction of C2074](Yin_C_A2074_v1.md#why-a-scalar-selfadjoint-substitute-fails) has the same symmetric law at consecutive positions and gives \(A=(I-U)^2/8\).
Its functions are not asserted to be finite group-ring sums.

## Current assessment

[Selected decision](#decision-reviewed-one-sided-tests)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-28T08:31 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two sufficient tests, the lower tail, the distinction at an atom and the finite length estimates. |
| argument | [Argument](#argument) | Commuting left and right actions, spectral intervals, two iterations of (6), and deletion of coefficients with the parity and rationality argument. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Only the scalar kernel alternative uses the implication from a failure of complex strong Atiyah to a divergent torsion-free integral matrix. |
| support | [C2074](Yin_C_A2074_v1.md#decision-reviewed-repeated-gram) | The exact Gram question and the independent-sign example used for comparison. |

### Decision reviewed-one-sided-tests

| Field | Value |
| --- | --- |
| date | 2026-12-28T08:39 |
| status | proved |
| reason | The trace and interval tests imply a divergent logarithm, and the support counts limit exact polynomial repetition and the stated compressions. Realization on a torsion-free group remains open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two sufficient tests, the lower tail, the distinction at an atom and the finite length estimates. |
| argument | [Argument](#argument) | Commuting left and right actions, spectral intervals, two iterations of (6), and deletion of coefficients with the parity and rationality argument. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Only the scalar kernel alternative uses the implication from a failure of complex strong Atiyah to a divergent torsion-free integral matrix. |
| support | [C2074](Yin_C_A2074_v1.md#decision-reviewed-repeated-gram) | The exact Gram question and the independent-sign example used for comparison. |
| review | [R2138](../audits/reviews/Yin_R_A2138_v1.md#finding) | Independent check of both recursions, the endpoint and scalar kernel qualifications, deletion without nesting and the reflected polynomial calculation. |

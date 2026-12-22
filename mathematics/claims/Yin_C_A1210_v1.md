---
author: Yin
---
# The cost of bounding inverse moments on Heisenberg quotients

A fixed bound on one inverse moment has a limiting cost that splits into the cost on the infinite group and a term depending only on the lost logarithmic determinant.
When the bound itself grows with the quotient, the costs trace a sequence of linear segments.
Each segment records which central character orders still contribute to the loss.

I obtained these formulae for Yin on 22 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract).
They combine [the finite levels](Yin_C_A1205_v1.md#statement) with [the infinite spectral constant](Yin_C_A1206_v1.md#statement) using the [state variational formula](Yin_C_A1202_v1.md#minimizing-on-the-whole-extension).

## Statement

### Fixed bounds

Use the groups \(H,H_q\) of [C1205](Yin_C_A1205_v1.md#dependence-on-the-level), with \(q\ge3\) odd.
Take \(A=1-M(a-b)\) with \(M\ge2\) integral and \(r\ge1\) integral.
Use a subscript \(q\) on the quotient and no subscript on \(H\).
In either case let \(G\) be the group and use the normalized group trace \(\tau_G\).
Write
\[
  Y=|A|^{-2r},\qquad
  h(L)=\inf_{\varphi(Y)\le L}
                 H_{\mathbb CG}(\tau_G\mid\varphi|_{\mathbb CG}).
\]
Here \(\varphi\) runs through the algebraic states of the complex span of the rational regular closure in the affiliated algebra, with the [measured cost of C1201](Yin_C_A1201_v1.md#two-formulae-on-the-original-algebra).
Use \(+\infty\) for the infimum over the empty set.
Let \(c_M>0\) be [the constant in C1206, (3)](Yin_C_A1206_v1.md#three-asymptotics) for \(f(u)=M(1-u)\), and let
\[
        \alpha(q)=q^{-2}\sum_{m\mid q}m\phi(m),
        \qquad L_0=(\tau |A|^{2r})^{-1}
\]
with \(\phi\) Euler's totient and \(L_0\) computed on \(H\).

For every fixed \(L>L_0\),
\[
             h_q(L)=2r\,\alpha(q)\log M+h(L)+o(1)
                          \qquad(q\rightarrow\infty).               \tag{1}
\]
The cost \(h(L)\) is positive and finite but is never attained.
The finite-level optima are attained uniquely for all sufficiently large \(q\).
Writing \(c=c(L)>0\) for the unique solution of
\[
                     (\tau((c+Y)^{-1}))^{-1}=c+L ,
\]
one has
\[
          h(L)=\tau\log(c+Y)-\log(c+L),\qquad
          c(L)\sim \frac{L(\log L)^2}{4r^2c_M},\qquad
          h(L)\sim\frac{4r^2c_M}{\log L}                           \tag{2}
\]
with the asymptotics as \(L\rightarrow\infty\).

### Moving bounds

For **any** \(L_q\rightarrow\infty\),
\[
           h_q(L_q)=\frac{1}{q^2}\sum_{m\mid q}\phi(m)
                             (2rm\log M-\log L_q)_++o(1).           \tag{3}
\]
In particular along powers \(q=p^j\) of a fixed odd prime, if
\(q^{-1}\log L_q\rightarrow t\ge0\), then
\[
        h_q(L_q)\longrightarrow
             (1-p^{-1})\sum_{i\ge0}p^{-i}
                                (2r p^{-i}\log M-t)_+ .             \tag{4}
\]

All these groups satisfy \(D\), nonnegativity of the omitted-zero logarithm for every integral matrix.
Yet if \(\limsup\alpha(q)>0\) along a sequence tending to infinity, no assignment of states of bounded cost can give uniformly bounded expectations separately for **every** power of \(|A_q|^{-2}\).
Any finite list of such powers does admit an assignment of bounded cost with uniformly bounded expectations.

## Argument

### Optimizing under one bound

On each finite group \(D\) follows since the product of the nonzero eigenvalues of an integral Gram matrix in the regular representation is a positive integer by the characteristic polynomial, with the empty product one.
On \(H\) it follows from [C1203, (3)](Yin_C_A1203_v1.md#two-finite-lists-of-columns).
A violating list uses finitely many group-ring products, norms and equalities which persist on every sufficiently large quotient by the normal forms.
Thus the [finite cost criterion of C1201](Yin_C_A1201_v1.md#a-criterion-for-determinant-class) applies.
The operator \(A\) is injective by [C1205, (2)](Yin_C_A1205_v1.md#dependence-on-the-level), as is each \(A_q\).
In particular \(Y\) is a square in the indicated algebra, since \(|A|^{-2}=(A^*A)^{-1}=A^{-1}(A^{-1})^*\) and powers of this square are squares.
The same reasoning applies at finite levels.

For the next calculation suppress subscripts on either group and write \(J(\varphi)\) for its cost.
By [C1202, (1)–(3)](Yin_C_A1202_v1.md#minimizing-on-the-whole-extension), for each \(c>0\)
\[
       J(\varphi)\ge\tau\log(c+Y)-\log(c+\varphi(Y)).               \tag{5}
\]
States approaching equality exist.
For any such sequence,
\[
           \varphi(Y)\rightarrow u(c)
                    :=(\tau((c+Y)^{-1}))^{-1}-c
\]
by applying the ratio estimate there with the scalar part \(c\).
Equality holds exactly for an extension of the normal state of density
\((c+Y)^{-1}/\tau((c+Y)^{-1})\) when the domain criterion of C1202 holds.

When the law of \(Y\) is nonconstant, \(u\) is continuous and strictly increasing.
Its derivative is \(\tau((c+Y)^{-2})/\tau((c+Y)^{-1})^2-1>0\) by strict variance.
Its endpoints are \(1/\tau(Y^{-1})\) and \(\tau(Y)\), allowing infinity at the upper end.
For the latter use
\[
          u(c)=\tau(cY/(c+Y))/\tau(c/(c+Y))
\]
and monotone convergence.
If \(L=u(c)\), inequality (5) gives the claimed lower bound for \(h(L)\).
For the opposite inequality take \(c'<c\) tending to \(c\).
States approaching equality at \(c'\) eventually obey the bound \(L\), since their expectations tend to \(u(c')<L\).
The corresponding costs tend first to \(\tau\log(c'+Y)-\log(c'+u(c'))\) and then to the formula in (2), by continuity in the positive scalar parameter.
The result is strictly positive by the strict inequality between the logarithmic and harmonic means here, namely
\(\tau\log(c+Y)>-\log\tau((c+Y)^{-1})\).

On \(H\), the nonconstant law has \(\tau(Y)=\infty\) by [C1206, (2)–(3)](Yin_C_A1206_v1.md#three-asymptotics).
The minimizer would require equality in (5), which is impossible since
\(\tau(Y^2/(c+Y))=\infty\), violating the domain criterion with \(x=Y\).
On \(H_q\), the regular closure after complex span is just the whole finite group algebra.
Every density gives an extending state.

The singular laws of \(A_q\) converge weakly to the law of \(|A|\) by convergence of polynomial moments of \(A_q^*A_q\) on a bounded interval.
Thus \(u_q(c)\rightarrow u(c)\) for every \(c>0\), by continuity of
\(s^{2r}/(1+c s^{2r})\) even at zero.
For fixed \(L>L_0\) take two positive arguments bracketing \(c(L)\) as closely as desired.
Their finite-level values eventually bracket \(L\) strictly, in particular excluding a constant law.
Hence the finite-level solution \(c_q\) exists and tends to \(c(L)\).
Its density above attains the infimum uniquely.
Using
\[
        \tau_q\log(c_q+Y_q)
          =\tau_q\log(1+c_q|A_q|^{2r})-2r\mathcal P_{H_q}(A_q),
\]
apply weak convergence and [C1205, (2)](Yin_C_A1205_v1.md#dependence-on-the-level) to obtain (1).

### The correction on the infinite group

Put \(Z=\log Y,\ K=4r^2 c_M\).
The tail \(\tau(\mathbf1_{[s,\infty)}(Z))\) is asymptotic to \(K/s^2\) by C1206.
Writing \(b=\log c\rightarrow\infty\), one has
\[
 \begin{split}
        \epsilon(c)&:=\tau(Y/(c+Y))\sim K/b^2,\\
        \tau\log(1+Y/c)&\sim K/b .
 \end{split}
\]
For the first line bound the sigmoid above by the indicator at \(b-\sqrt b\) plus \(e^{-\sqrt b}\), and below by the indicator at \(b+\sqrt b\) times \(1-e^{-\sqrt b}\).
For the second, integrating the tail gives \(\tau((Z-b)_+)\sim K/b\).
The error in replacing \(\log(1+\exp(Z-b))\) by \((Z-b)_+\) is bounded by \(\exp(-|Z-b|)\), whose integral is \(O(b^{-2})\) by cutting at \(b/2\).
Consequently
\[
       L=\frac{c\,\epsilon(c)}{1-\epsilon(c)}
                     \sim\frac{c K}{(\log c)^2},\qquad
       h(L)=\tau\log(1+Y/c)+\log(1-\epsilon(c)).
\]
As \(\log L\sim\log c\), these give (2).

### Bounds growing with the level

For any \(b_q\rightarrow\infty\), let
\[
       S_q(b_q)=q^{-2}\sum_{m\mid q}\phi(m)(2r m\log M-b_q)_+ .
\]
Then
\[
                    \tau_q\log(1+e^{-b_q}Y_q)=S_q(b_q)+o(1).      \tag{6}
\]
Indeed \(\log Y_q\) is tight by weak convergence of the singular laws and injectivity of \(A\).
Thus the integral of the same exponential error as above tends to zero.
Now \((\log Y_q-b_q)_+=2r(\log^-|A_q|-b_q/(2r))_+\) for large \(q\).
Apply [C1205, (3)](Yin_C_A1205_v1.md#the-escaping-singular-values) and integrability of \(\log^-|A|\).

In (5) take \(c=L_q\exp(\sqrt q)\).
Every admissible cost is at least \(S_q(\log L_q+\sqrt q)+o(1)\) by (6).
For the upper bound take \(c=L_q/2\) and use the density giving equality in (5).
By tightness, \(\tau_q(c/(c+Y_q))\rightarrow1\), so its expectation of \(Y_q\) is at most \(L_q\) for large \(q\).
Its cost is at most \(S_q(\log L_q-\log 2)+o(1)\).
Since \(\sum_{m\mid q}\phi(m)=q\), the Lipschitz constant of \(S_q\) is at most \(1/q\).
This gives (3).
For \(q=p^j\), write \(m=q/p^i\), separate the negligible \(m=1\) term, and use the summable bound \(2r p^{-2i}\log M\) after division by \(q^2\).
This proves (4).

Finally, a uniform cost bound for a single assignment controlling all powers would dominate \(2r(\limsup\alpha(q))\log M\) by (1) for every \(r\), since the individual expectation bound can be enlarged past \(L_0\).
For a finite list take its largest power, apply (1) with a fixed sufficiently large \(L\), and use \(y^j\le1+y^r\) for \(0\le j\le r,\ y\ge0\).
Any remaining finitely many levels admit their group traces.

## Current assessment

[Selected decision](#decision-reviewed-constrained-cost)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T03:12 |
| status | open |
| reason | I submit the constrained value formula and its two regimes for proof inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Fixed and moving bounds, attainment, asymptotics and the contrast between finite and simultaneous moment bounds. |
| argument | [Argument](#argument) | One scalar parameter, transfer of the two spectral laws and upper and lower bounds on the moving costs. |
| dependency | [C1201](Yin_C_A1201_v1.md#decision-reviewed-measured-cost) | Definition of the cost and existence of states of finite cost for groups of determinant class. |
| dependency | [C1202](Yin_C_A1202_v1.md#decision-reviewed-energy-ratios) | Variational identity, criterion for attainment and convergence of the ratios. |
| dependency | [C1203](Yin_C_A1203_v1.md#decision-reviewed-integral-frames) | Finite witnesses for violation of the determinant bound. |
| dependency | [C1205](Yin_C_A1205_v1.md#decision-reviewed-odd-levels) | Normal forms, injectivity, the logarithmic determinants and the uniform formula for the escaping tail. |
| dependency | [C1206](Yin_C_A1206_v1.md#decision-reviewed-rotation-tail) | Infinite-group tail, positive constant and inverse moment divergence. |

### Decision reviewed-constrained-cost

| Field | Value |
| --- | --- |
| date | 2026-12-22T03:18 |
| status | proved |
| reason | I accept the optimization by varying the constant term, the failure of attainment on the infinite group and the asymptotics. The uniform tail identity also yields the formula for arbitrarily moving bounds. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Fixed and moving bounds, attainment, asymptotics and the contrast between finite and simultaneous moment bounds. |
| argument | [Argument](#argument) | One scalar parameter, transfer of the two spectral laws and upper and lower bounds on the moving costs. |
| dependency | [C1201](Yin_C_A1201_v1.md#decision-reviewed-measured-cost) | Definition of the cost and existence of states of finite cost for groups of determinant class. |
| dependency | [C1202](Yin_C_A1202_v1.md#decision-reviewed-energy-ratios) | Variational identity, criterion for attainment and convergence of the ratios. |
| dependency | [C1203](Yin_C_A1203_v1.md#decision-reviewed-integral-frames) | Finite witnesses for violation of the determinant bound. |
| dependency | [C1205](Yin_C_A1205_v1.md#decision-reviewed-odd-levels) | Normal forms, injectivity, the logarithmic determinants and the uniform formula for the escaping tail. |
| dependency | [C1206](Yin_C_A1206_v1.md#decision-reviewed-rotation-tail) | Infinite-group tail, positive constant and inverse moment divergence. |
| review | [R1161](../audits/reviews/Yin_R_A1161_v1.md#finding) | Full proof and statement, including the review of the five direct dependencies. |

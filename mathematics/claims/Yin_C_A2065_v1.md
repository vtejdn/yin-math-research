---
author: Yin
---

# Recovering a fixed primitive from mixed differences with small rank errors

In passing from approximation in measure to rank, one may have to choose an element on an abelian coset when only its mixed differences have been determined.
The errors can have small rank on sets moving with the approximation, and the functions can have no moment at all.
We show that pairwise control of these differences suffices to choose one fixed function.
A local identity at the vertices makes it possible to extend the values selected on most cubes to an actual mixed difference.

I obtained the result for Yin on 27 December 2026 UTC for [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions) and [A0003 v3](../tasks/Yin_T_A0003_v3.md#contract) along [S13](../strategies/Yin_S_A0013.md#next-discriminating-step-and-decision-conditions).
The [approximate rank test in C1931](Yin_C_A1931_v1.md#an-approximate-rank-test-in-any-inclusion) applies to one subalgebra.
Here the observed space is the image of a product of differences.

## Statement

Use the [notation of C2064](Yin_C_A2064_v1.md#statement).
Thus \(H\) is countable discrete abelian, \(X=\widehat H\), \(U_j=E_j^\perp\) for the cosets \(h_j+E_j\) in \(H\), and
\[
  \Delta f(w,z)=\left(\prod_{j=1}^m(T_{j,w_j}-1)\right)f(z),\qquad
                  T_{j,w_j}f(z)=w_j(h_j) f(z-w_j).
\]
Put \(\Omega=(\prod_j U_j)\times X\) with product Haar probability and
\(D_t(Y)=\int\min(1,|Y|^2/t^2)\) for \(t>0\) on the space of the argument.
Let \(S=\sum_j e_{h_j} L^0(X/U_j,\mathbb C)\), where \(e_h(z)=z(h)\).
Use a fixed list and arbitrary complex measurable functions \(f_n\) on \(X\).
Set
\[
         \rho=\sup_{t>0}\lim_{k\to\infty}
                    \sup_{n,l\ge k} D_t(\Delta f_n-\Delta f_l).      \tag{1}
\]
The tail limit is taken before the supremum in \(t\).

There is one \(g\in L^0(X,\mathbb C)\) such that
\[
         \boxed{\quad\sup_{t>0}\limsup_n D_t(\Delta f_n-\Delta g)
                                           \le C_m\rho.\quad}        \tag{2}
\]
The constant depends only on the list length.
There are \(s_n\in S\) and functions \(a_n,b_n\) on \(X\) with
\[
           f_n=g+s_n+a_n+b_n,\qquad
     a_n\longrightarrow0\ \text{in probability},\qquad
               \limsup_n\mu\{b_n\ne0\}\le C'_m\rho .                 \tag{3}
\]
In particular the fixed \(g\) works on the original sequence.
If \(\rho>0\) it can be chosen bounded.
If \(\rho=0\) no boundedness is asserted.

## Argument

If \(\rho=0\), [C2064 (1)](Yin_C_A2064_v1.md#statement) makes \(f_n\) Cauchy in probability modulo \(S\).
This quotient is complete.
Indeed take a subsequence with successive differences, after subtraction of elements of \(S\), summable in the metric \(\int\min(1,|b|)\).
The series of adjusted differences converges in probability and gives a limit \(g\) modulo \(S\) of the whole sequence.
The product of differences is continuous from probability on \(X\) to probability on \(\Omega\), by the uniform vertex marginals, and kills \(S\).
This proves (2) in this case.
Assume \(\rho>0\) until the last step.

### Selecting values by frequencies

Choose representatives and put \(F_n=\Delta f_n\), defined pointwise from them.
Select a subsequence \(n_j\) and increasing lengths \(L_i\to\infty\) such that at almost every \(\omega\in\Omega\) the frequencies
\[
           \frac1{L_i}\sum_{j=1}^{L_i}\mathbf1_{\{F_{n_j}(\omega)\in B\}}
\]
converge for all open complex balls \(B\) with rational centers and positive rational radii.
Here rationality refers to both coordinates.
Indeed enumerate the balls and stack their indicators for each \(n\), multiplied by \(2^{-l}\) in coordinate \(l\), in the Hilbert direct sum of the \(L^2(\Omega)\) spaces.
The bounded sequence has a weakly convergent subsequence by diagonal selection on an orthonormal basis of its closed separable span.
After subtracting the weak limit, thin further so the inner product of any term of index \(j\) in the new sequence with any earlier one has modulus at most \(2^{-j}\).
The squared norms of the averages then tend to zero by expansion.
Select lengths with summable squared errors.
Integration of the squared errors gives the required simultaneous convergence almost everywhere.

Write \(p_\omega(B)\) for these limits and \(c_r(\omega)\) for the supremum of \(p_\omega(B)\) over the listed balls of radius \(r\).
Use \(r=2^{-l}\) and put \(c=\lim_{r\downarrow0}c_r\), setting the functions to zero on the exceptional null set.
Then
\[
                               \int(1-c)\le\rho.                       \tag{4}
\]
Indeed for fixed \(n,r,\omega\), all values within \(r/2\) of \(F_n(\omega)\) belong to one ball of radius \(r\) on the list.
The lower limit of the empirical averages of the clipped squares of \((F_{n_j}-F_n)/(r/2)\) is therefore at least \(1-c_r\).
For \(n\ge k\) Fatou bounds its integrated lower limit above by \(\sup_{a,b\ge k} D_{r/2}(F_a-F_b)\), since finitely many early terms have asymptotically zero weight.
Let \(k\to\infty\), then \(r\downarrow0\), to get (4).

If \(c>1/2\) there is a measurable choice \(F(\omega)\) such that each neighborhood of it contains the sequence values with lower frequency at least \(c\), along these same lengths.
For small \(r\) take the first ball of radius \(r\) with frequency exceeding \(\max(1/2,c_r-r)\).
Any two of these balls meet because their frequencies add to more than one.
Their centers form a Cauchy sequence, and the limit has the claimed property since each neighborhood eventually contains the entire chosen ball.
The countable choices give measurability.
On the remaining set put \(F=0\).
With
\[
           b=1-c\ \text{ on }\ \{c>1/2\},\qquad
           b=1\ \text{ elsewhere},
\]
we have \(\int b\le2\rho\).
The upper frequency outside any fixed neighborhood of \(F(\omega)\) is at most \(b(\omega)\).
In particular for each \(t>0\),
\[
         \limsup_i\frac1{L_i}\sum_{j\le L_i}D_t(F_{n_j}-F)
                                                      \le 2\rho.    \tag{5}
\]
This follows by bounding the pointwise upper limit of the clipped averages by \(b\), using arbitrarily small neighborhoods, and then using boundedness by one.

### Subdivision forces exact identities on a large set

Write \(N=2^m\) and choose \(M<\infty\) with \(\mu_\Omega\{|F|>M\}\le\rho\).
Put \(\gamma=1/(8(N+1))\).
Discard from \(X\) the set \(B\) of \(z\) for which
\[
       \int\left(b(w,z)+\mathbf1_{\{|F(w,z)|>M\}}\right)\,dw
                                                    > \gamma/(2N).
\]
Its measure is at most \(6N\rho/\gamma\).
Use the [enlargement in C2064 (5)–(6)](Yin_C_A2064_v1.md#enlarging-the-exceptional-set), now with \(\eta=1/(8N^4)\).
For \(A\) the complement of the enlarged set,
\[
       \mu_X(A^c)\le N\eta^{-m}\mu_X(B),\qquad
       \Pr_w\{\text{some }z_I\notin A\}\le 1/(8N^2)
                                      \quad\text{for a.e. } z\in A,  \tag{6}
\]
where \(z_I=z-\sum_{j\in I}w_j\) are the vertices.
Call \((w,z)\) good when all these vertices lie in \(A\).

Given independent Haar increments \(v=(v_j)\), put \(v^I_j=v_j-w_j\) on \(I\) and \(v^I_j=v_j\) elsewhere, and write \(q_I=(-1)^{|I|}\prod_{j\in I}w_j(h_j)\).
For every \(n\) we have the exact identity
\[
                  F_n(w,z)=\sum_I q_I F_n(v^I,z_I) .                 \tag{7}
\]
This is the [subdivision formula of C2064](Yin_C_A2064_v1.md#subdivision-at-the-surviving-vertices), expanding \(T_w-1=(T_v-1)-T_w(T_{v-w}-1)\) in each direction.

For almost every good \((w,z)\) there is a choice of \(v\) with
\[
           \sum_I b(v^I,z_I)<\gamma,\qquad
                         |F(v^I,z_I)|\le M\quad\text{for all }I.
\]
Indeed the expected sum including the corresponding indicators is at most \(\gamma/2\), by the choice of \(B\) and Haar invariance for each \(v^I\).
All frequency assertions may be imposed on these points since under product measure each \((v^I,z_I)\) has law \(\mu_\Omega\).
By (7) each neighborhood of \(\sum_I q_I F(v^I,z_I)\) then contains \(F_{n_j}(w,z)\) with lower frequency at least \(1-\gamma\), using the union bound on the \(N\) errors.
This forces \(c(w,z)\ge1-\gamma\), by taking the listed balls of arbitrarily small radius containing a neighborhood.
The value with lower frequency greater than half in every neighborhood is unique.
Consequently on almost every good cube we have
\[
                           b(w,z)\le\gamma,\qquad |F(w,z)|\le NM.   \tag{8}
\]
Whenever the original cube and all \(N\) cubes on the right of (7) are good, the same identity holds for \(F\), for almost every such triple \((w,z,v)\).
Indeed the \(N+1\) bounds in (8) give total upper failure frequency at most \((N+1)\gamma<1\) for simultaneous approximation at any accuracy.
Use an index attaining that accuracy in (7) and let the accuracy tend to zero.

### Extending the corrected differences

Let \(R\) be a bounded function on the good cubes satisfying (7) there whenever all involved cubes are good, with the same almost everywhere convention.
Extend it by zero to average it and put
\[
                        h(z)=(-1)^m\int R(v,z)\,dv .
\]
Then \(\|h\|_\infty\le\|R\|_\infty\) and on the good cubes
\[
           \Delta h(w,z)=\int\sum_I q_I R(v^I,z_I)\,dv,\qquad
           \|R-\Delta h\|_{\infty,\mathrm{good}}
                                  \le\tfrac12\|R\|_\infty .           \tag{9}
\]
The sign is from expanding the original \(m\) factors and the change of variable \(v\mapsto v^I\) preserves the measure in each term.
For almost every good cube the conditional probability of at least one bad cube on the right is at most \(N/(8N^2)\) by (6) at its vertices.
On the other choices the integrand equals \(R(w,z)\).
The error on the exceptional choices is bounded by \((N+1)\|R\|_\infty\), proving (9).

The residual on good cubes still satisfies (7) since \(\Delta h\) satisfies it everywhere for a pointwise representative of \(h\).
Starting at \(F\) on the good cubes, iterate (9).
The sum \(g\) of the successive primitives converges in \(L^\infty(X)\) by (8) and the geometric bound.
Thus \(\Delta g=F\) almost everywhere on the good cubes.
The complement has measure at most \(N\mu_X(A^c)\) by the vertex marginals.
By (5) for each \(t>0\) the upper limit of the empirical averages of \(D_t(F_{n_j}-\Delta g)\) is at most \(2\rho+N\mu_X(A^c)\).
For \(n\ge k\), compare \(F_n\) to \(F_{n_j}\) and average, using
\[
                    D_t(Y+Z)\le2(D_t(Y)+D_t(Z)).
\]
The contribution from the first comparison is at most twice the supremum in (1) at \(k,t\) in the upper limit of these averages.
Letting \(k\to\infty\) and using (6) proves (2) uniformly in \(t\).

Finally use [C2064 (1)](Yin_C_A2064_v1.md#statement) on \(f_n-g\) to choose \(s_n\in S\) with the corresponding bound for \(D_t(f_n-g-s_n)\).
By (2), for \(t=1/l\) the tail costs are at most \(C'_m\rho+1/l\) from a sufficiently large index on.
Choose successively increasing starting indices and use height \(t_n=1/l\) between two consecutive starting indices.
Take \(a_n\) to be the residual restricted to modulus at most \(t_n\), and \(b_n\) the remaining part, with arbitrary positive heights in the finite initial segment.
This gives (3).
The selection at a positive \(\rho\) needed only bounded functions in (9), irrespective of the size of the original primitives.

## Current assessment

[Selected decision](#decision-reviewed-fixed-primitive)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T10:22 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Existence of a fixed primitive with (2) and the residuals in (3), including moving rank errors, boundedness for positive error and the original sequence. |
| argument | [Argument](#argument) | Selection by limiting frequencies, subdivision of good cubes, a contraction to extend the data, uniform bounds at fixed heights and the diagonal choice. |
| dependency | [C2064](Yin_C_A2064_v1.md#decision-reviewed-uniform-correction) | Clipped correction (1), the exceptional-set enlargement (5)–(6) with smaller thresholds, subdivision and the mixed character setup. |
| support | [C1931](Yin_C_A1931_v1.md#an-approximate-rank-test-in-any-inclusion) | Comparison with rank approximation in one von Neumann subalgebra. |

### Decision reviewed-fixed-primitive

| Field | Value |
| --- | --- |
| date | 2026-12-27T10:27 |
| status | proved |
| reason | I accept the recovery of a fixed primitive for the original sequence with the stated order of quantifiers. Only positive error allows the bounded choice asserted here. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Existence of a fixed primitive with (2) and the residuals in (3), including moving rank errors, boundedness for positive error and the original sequence. |
| argument | [Argument](#argument) | Selection by limiting frequencies, subdivision of good cubes, a contraction to extend the data, uniform bounds at fixed heights and the diagonal choice. |
| dependency | [C2064](Yin_C_A2064_v1.md#decision-reviewed-uniform-correction) | Clipped correction (1), the exceptional-set enlargement (5)–(6) with smaller thresholds, subdivision and the mixed character setup. |
| support | [C1931](Yin_C_A1931_v1.md#an-approximate-rank-test-in-any-inclusion) | Comparison with rank approximation in one von Neumann subalgebra. |
| review | [R2032](../audits/reviews/Yin_R_A2032_v1.md#finding) | Independent review of the full probability argument including the common subsequence, density estimates, subdivision, contraction and return to the original sequence. |

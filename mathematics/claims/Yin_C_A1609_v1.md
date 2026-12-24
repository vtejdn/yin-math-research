---
author: Yin
---
# Minimizing a logarithmic determinant over a free extension

Suppose a positive quadratic form and the operator defining a graph are free over a common algebra.
There is an explicit graph over the common algebra on which the logarithmic determinant of the form can only decrease.
This gives the same infimum before and after allowing arbitrary free extensions, at every regularization and at zero.
For arbitrary subspaces of integral dimension over a scalar matrix base, the corresponding comparison holds with an entropy cost.

I developed this result on 24 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It uses the [positive subordination identity in C1287](Yin_C_A1287_v1.md#the-cost-of-the-shared-inputs).
The question arose from the estimate at scalar translates in [C1607](Yin_C_A1607_v1.md#statement).
A search of local materials, the public project directory and external work on free addition and logarithmic potentials gave no minimization formula of the form below.

## Statement

### Replacing a graph

Let \(\mathcal A_1,\mathcal A_2\) be unital von Neumann subalgebras of a finite von Neumann algebra with faithful normal tracial state \(\tau\).
Suppose they contain a unital von Neumann subalgebra \(\mathcal B\) and are free over it for the trace preserving conditional expectation \(E\).
Use the same letter for the entrywise expectation on matrices.
Write \(\mathrm t\) for the trace summed on matrix diagonals and \(\ell(C)=\mathrm t\log C\) for a bounded positive operator, with the full logarithm including zero and inherited trace on each corner.
In particular a nonzero kernel gives \(-\infty\).

Fix \(n,k\ge1\) and \(A\in M_{n+k}(\mathcal A_1)\) positive.
For \(Y\in M_{k,n}(\mathcal A_2)\), set
\[
       V_Y=\binom IY,\qquad Q(Y)=V_Y^* A V_Y,\qquad
       R_s=(Q(Y)+sI)^{-1},\qquad b_s=E(Y R_s)E(R_s)^{-1}
                                      \quad(s>0).
\]
Then
\[
             \boxed{\quad \ell(Q(Y)+sI)\ \ge\ \ell(Q(b_s)+sI).\quad} \tag{1}
\]
For every \(s\ge0\),
\[
  \inf_{Y\in M_{k,n}(\mathcal A_2)}\ell(Q(Y)+sI)
       =\inf_{b\in M_{k,n}(\mathcal B)}\ell(Q(b)+sI).                  \tag{2}
\]
The formula holds for any free extension, with no size bound on \(Y\) in the infimum.

In particular put \(A=[X_0,X_1]^*[X_0,X_1]\) for arbitrary matrices over \(\mathcal A_1\) with the indicated column counts and the same number of rows.
Then (1) replaces \(X_0+X_1Y\) by \(X_0+X_1 b_s\) in the regularized logarithmic determinant of its Gram matrix.
At zero a finite lower bound for the latter over all base substitutions implies injectivity and the same lower bound for every free substitution.

In the scalar case, for every pair of free bounded operators \(X,Y\), every \(z\in\mathbb C\) and every \(s\ge0\),
\[
     \tfrac12\tau\log(|X+Y-z|^2+s)
               \ \ge\ \inf_{w\in\mathbb C}
                      \tfrac12\tau\log(|X-w|^2+s).                  \tag{3}
\]
This includes operators with arbitrary individual kernels or divergent logarithms.
The right side does not depend on \(Y\).

### Replacing a subspace

Take \(\mathcal B=\mathbb C1\), amplify to \(N\) coordinates, and let \(P\in M_N(\mathcal A_2)\) be a projection of **integer** trace \(h\), \(1\le h\le N\).
For any bounded positive \(T\in M_N(\mathcal A_1)\),
\[
 \boxed{\quad
    \ell_P(PTP)\ \ge\
      \inf_{\substack{p\in M_N(\mathbb C)\text{ projection}\\
                       \mathrm t(p)=h}} \ell_p(pTp)
                                -h\log(N/h).\quad}                  \tag{4}
\]
The subscripts indicate the corner in which the logarithm is taken.
The same comparison thus holds at all positive regularizations \(T+sI\).
It applies to the squared singular values of an arbitrary bounded rectangular matrix restricted to the indicated input subspace.
For example, uniform lower bounds on the logarithm of a measurement on all ordinary \(h\)-dimensional subspaces suffice for the full logarithm on every free subspace of the same dimension.

## Argument

### A pair of complementary compressions

All the matrix amplifications preserve freeness over the amplified base by expanding centered products entrywise.
Use [C1287 (3)](Yin_C_A1287_v1.md#the-cost-of-the-shared-inputs), with the [upper half-plane identity in BBL21](../audits/literature/BBL21/Yin_U001.md#upper-half-plane-subordination-without-a-kernel-hypothesis) there for general base.
The hypotheses hold for any bounded \(A_i\ge0\) in the respective amplified algebras.
For \(\epsilon>0\), putting \(W=A_1+A_2\), there are \(H_i\ge\epsilon I\) in the amplified base with
\[
 \begin{split}
   C&=E((W+\epsilon I)^{-1})^{-1},\qquad B_i=A_i+H_i,\\
   E(B_i^{-1})&=C^{-1},\qquad
   \ell(W+\epsilon I)=\ell(B_1)+\ell(B_2)-\ell(C).                  \tag{5}
 \end{split}
\]
Here and below positive invertibility means a bounded inverse.
For logarithms under congruence and Schur complements we use [bounded multiplicativity](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation).
In particular a block unit triangular factor contributes zero because changing the sign on one block conjugates it to its inverse.

Choose any invertible \(V\) in the amplified base such that \(V^* C V\) is block diagonal on a pair of complementary base projections \(p_1,p_2\).
Write \(V_i=V p_i\) on its input corner and \(C_i=V_i^* C V_i\).
For \(j\ne i\), the Schur complement factorization and the complementary block of the inverse give
\[
       \ell(V^* B_i V)
        =\ell_{p_i}(V_i^* B_i V_i)
             -\ell_{p_j}\big(p_j(V^* B_i V)^{-1}p_j\big)
        \ \ge\ \ell_{p_i}(V_i^* B_i V_i)+\ell_{p_j}(C_j).            \tag{6}
\]
Indeed the expectation of the complementary block of the inverse is \(C_j^{-1}\) by (5).
Taking expectation increases the traced logarithm by concavity, or by the tangent bound at the expectation whose linear correction has trace zero.
Sum the two estimates and use (5) and \(\ell(V^* C V)=\ell_{p_1}(C_1)+\ell_{p_2}(C_2)\).
It follows that
\[
        \ell(W+\epsilon I)+\ell(V^* V)
        \ \ge\ \sum_{i=1}^2\ell_{p_i}(V_i^* B_i V_i)
        \ \ge\ \sum_{i=1}^2\ell_{p_i}(V_i^* A_i V_i).               \tag{7}
\]
The last comparison follows by positive order and passage to zero regularization if needed.

### Forcing the graph

In the \(n,k\) splitting take \(p_i\) the two coordinate projections.
For \(s>0,\ d>0\), use
\[
       A_1=A+s p_1,\qquad A_2=d[-Y,I]^*[-Y,I],\qquad
       V=\begin{pmatrix}I&0\\b&I\end{pmatrix},
       \qquad b=(C^{-1})_{21}((C^{-1})_{11})^{-1}.
\]
This \(V\) diagonalizes \(C\) by congruence since \(b=-C_{22}^{-1}C_{21}\).
In (7) the two compressions of \(A_i\) are \(Q(b)+sI\) and \(dI\), and \(\ell(V^*V)=0\).
For fixed \(d,s\), \(W\) is positive invertible.
In fact congruence by \(V\) with \(Y\) in place of \(b\), denoted \(V'\), gives
\[
             V'^* W V'
              =\begin{pmatrix}Q(Y)+sI&K\\K^*&A_{22}+dI\end{pmatrix}
              \ \ge\ s p_1+d p_2                                   \tag{8}
\]
with \(K\) independent of \(d\).
Thus we can pass to \(\epsilon=0\) in the resulting inequality, with
\[
        b=b(d)=E((W^{-1})_{21})\,E((W^{-1})_{11})^{-1},\qquad
        \ell(W)-k\log d\ge\ell(Q(b(d))+sI).
\]
The Schur complement of the lower right block in (8) converges in norm to \(Q(Y)+sI\) as \(d\to\infty\).
Since \(\ell(A_{22}+dI)-k\log d\to0\), the left side converges to \(\ell(Q(Y)+sI)\).
By block inversion in (8),
\[
            W^{-1}\ \longrightarrow\
                 V'\begin{pmatrix}R_s&0\\0&0\end{pmatrix} V'^*
                      =V_Y R_s V_Y^*
\]
in norm.
Hence \(b(d)\to b_s\), as \(E(R_s)\) is positive invertible.
This proves (1).

For \(s>0\) equation (2) follows since the base is included in \(\mathcal A_2\).
For \(s=0\) take the infimum over \(s>0\) on both sides and exchange two infima.
The pointwise assertion at zero also follows by comparing (1) with the infimum over all base values at zero and then sending \(s\) down to zero.
Taking \(X_0=X-z,\ X_1=1\) gives (3).

### A subspace of integral trace

For (4) the case \(h=N\) is immediate.
Suppose first \(T\) is positive invertible and \(h<N\).
In (5) take \(A_1=T,\ A_2=d(1-P)\).
Here \(C\in M_N(\mathbb C)\).
Take \(p\) of rank \(h\) on its smallest eigenvalues, splitting a tie arbitrarily.
Apply (6) to \(B_1\) with \(V=I,\ p_1=p\), and put \(Z=C^{-1/2}B_2 C^{-1/2}\).
Then
\[
           \ell(W+\epsilon I)\ge
            \ell_p(p T p)+\ell_{1-p}((1-p)C(1-p))+\ell(Z).          \tag{9}
\]
Here \(\mathrm t(Z^{-1})=N\) by (5).

Let \(r\) be the range projection of \(C^{-1/2}(1-P)\), of trace \(N-h\).
By the exact complementary block identity used in (6), now without taking any expectation,
\[
 \begin{split}
  \ell(Z)
     &=\ell_r(r Z r)-\ell_{1-r}((1-r)Z^{-1}(1-r))\\
     &\ge (N-h)\log d
               +\ell_{1-P}((1-P)C^{-1}(1-P))-h\log(N/h).
 \end{split}                                                         \tag{10}
\]
The second term on the first line uses scalar Jensen on a corner of trace \(h\), with the compressed trace at most \(N\).
For the first term use \(Z\ge d C^{-1/2}(1-P)C^{-1/2}\) and identify the two supports by polar decomposition.

The trace logarithm of the compression of \(C^{-1}\) to \(1-P\) is at least the sum of the logarithms of the smallest \(N-h\) eigenvalues of \(C^{-1}\) with multiplicities.
Indeed the trace of its spectral subspace at or below any threshold is at most the full trace below or at the same threshold, by intersection with the complementary spectral subspace of \(C^{-1}\).
It is also at most \(N-h\).
These are exactly the two bounds whose minimum gives the counting function of the smallest \(N-h\) eigenvalues.
Consequently this logarithm offsets the term on \(1-p\) in (9).

Subtract \((N-h)\log d\), use the infimum over \(p\), let \(\epsilon\downarrow0\) and then let \(d\to\infty\).
By Schur complementation on \(P,1-P\) the resulting left side is \(\ell_P(PTP)\).
Finally apply the estimate to \(T+sI\) for \(s>0\) in the general positive case and decrease \(s\) to zero, using the infimum at zero as a common lower bound.
This proves (4).

## Current assessment

[Selected decision](#decision-reviewed-free-graphs)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T08:25 |
| status | open |
| reason | The sign and cost in the two compression arguments and the unregularized comparison await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Explicit replacement of a free graph over any base, equality of infima at each regularization, scalar shifts and an entropy bound for unnormalized logarithms on free subspaces. |
| argument | [Argument](#argument) | Complementary compressions of the two positive resolvents, a triangular change of variables, a graph constraint with a growing coefficient and a trace estimate for the other inverse. |
| dependency | [C1287](Yin_C_A1287_v1.md#decision-reviewed-path-bound) | Its formula (3) over a general tracial von Neumann base at positive regularization. |
| dependency | [BBL21](../audits/literature/BBL21/Yin_U001.md#upper-half-plane-subordination-without-a-kernel-hypothesis) | Upper half-plane conditional expectation interface used through C1287. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Multiplicativity on bounded invertible elements with finite trace and logarithmic derivatives. |
| support | [C1607](Yin_C_A1607_v1.md#decision-reviewed-free-concentration) | The earlier scalar shift comparison which prompted the question. |

### Decision reviewed-free-graphs

| Field | Value |
| --- | --- |
| date | 2026-12-24T08:28 |
| status | proved |
| reason | The complementary inverse blocks have a common base expectation. I accept both the graph replacement, where a triangular change of inputs removes the cost, and the subspace estimate, where Jensen charges the trace of the remaining corner. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Explicit replacement of a free graph over any base, equality of infima at each regularization, scalar shifts and an entropy bound for unnormalized logarithms on free subspaces. |
| argument | [Argument](#argument) | Complementary compressions of the two positive resolvents, a triangular change of variables, a graph constraint with a growing coefficient and a trace estimate for the other inverse. |
| dependency | [C1287](Yin_C_A1287_v1.md#decision-reviewed-path-bound) | Its formula (3) over a general tracial von Neumann base at positive regularization. |
| dependency | [BBL21](../audits/literature/BBL21/Yin_U001.md#upper-half-plane-subordination-without-a-kernel-hypothesis) | Upper half-plane conditional expectation interface used through C1287. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Multiplicativity on bounded invertible elements with finite trace and logarithmic derivatives. |
| support | [C1607](Yin_C_A1607_v1.md#decision-reviewed-free-concentration) | The earlier scalar shift comparison which prompted the question. |
| review | [R1569](../audits/reviews/Yin_R_A1569_v1.md#finding) | Independent verification of the two positive compressions, the limiting graph coefficient, the infima, the subspace cost and all cited interfaces. |

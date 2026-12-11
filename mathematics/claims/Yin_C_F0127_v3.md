---
author: Yin
---

# The Yin_C_F0126 infimum is attained exactly for boundedly invertible pencils, with unique minimizer; nonattainment detects the full operator spectrum

## Revision overview and proof-version status

Record kind: revised complete proof version of [Yin_C_F0127](Yin_C_F0127_v1.md#statement) with unchanged mathematical statement and hypotheses.
Date: 2026-12-11.
Goal: [Yin_T_F0008](../tasks/Yin_T_F0008_v1.md#yin_t_f0008).
This version preserves the original hermitization and analytic-continuation proof in [Yin_C_F0127_v1](Yin_C_F0127_v1.md) and the two-weight Fock-contraction proof in [Yin_C_F0127_v2](Yin_C_F0127_v2.md) untouched as historical alternative support, and retains the reviewed `v2` decision in `Current assessment` until this candidate proof passes isolated independent review.
The proof-version transitions and the refinement of Obstruction 3 distinguishing single-weight one-step contraction from direct power decay are recorded in the [affine proof-simplification ledger](../ledger/Yin_L_F0079_v2.md).

Compared with [Yin_C_F0127_v2](Yin_C_F0127_v2.md), this version retains the two-step positive-part trace proof of \(K=W=P=0\) and simplifies the Fock-space inversion and vacuum expectation calculation by removing the second weight \(P_2\), the separate spectral-radius argument for \(\widetilde\Psi\), both similarity conjugations and the word-by-word expansion:

- Direct induction from \(\ell_i^*\ell_j=\delta_{ij}1_{\mathcal F}\) gives the two power identities \(A_{\mathrm{ann}}^k(A_{\mathrm{ann}}^*)^k=\Psi^k(I_m)\otimes 1_{\mathcal F}\) and \((A_{\mathrm{cr}}^*)^kA_{\mathrm{cr}}^k=(\Psi^*)^k(I_m)\otimes 1_{\mathcal F}\).
- Setting \(q:=1-\|H_R\|^{-1}\in[0,1)\), the identity \(\Psi(H_R)=H_R-I_m\) directly yields \(0\le\Psi^k(I_m)\le\Psi^k(H_R)\le q^kH_R\), telescoping to \(\sum_{k=0}^\infty\Psi^k(I_m)=H_R\), and tracing the adjoint gives \(\|(\Psi^*)^k(I_m)\|\le\operatorname{Tr}((\Psi^*)^k(I_m))=\operatorname{Tr}(\Psi^k(I_m))\le q^k\operatorname{Tr}(H_R)\); both inverse series therefore converge absolutely in operator norm without similarity weights.
- Evaluating \(\langle\pi_m((S^*)^{-1})(u\otimes\Omega),\pi_m((S^*)^{-1})(v\otimes\Omega)\rangle\) by orthogonality of Fock levels and the first power identity yields \(E((S^*S)^{-1})=Y^*\bigl(\sum_{k=0}^\infty\Psi^k(I_m)\bigr)Y=Y^*H_RY=R\) directly without expanding into words.

## Statement

Let \((M,\tau)\) be a finite von Neumann algebra with faithful normal tracial state, and let \(s_1,\ldots,s_n\in M\) be freely independent standard semicircular elements, allowing \(n=0\).
For arbitrary complex coefficient matrices \(a,a_1,\ldots,a_n\in M_m(\mathbb C)\), set
\[
 S:=a\otimes 1+\sum_{j=1}^n a_j\otimes s_j\in M_m(M),\qquad
 \eta(X):=\sum_{j=1}^n a_jXa_j^*,\qquad
 \rho(X):=\sum_{j=1}^n a_jXa_j,
\]
and write \(\varphi:=\operatorname{tr}_m\otimes\tau\) and \(E:=\operatorname{id}_{M_m(\mathbb C)}\otimes\tau\).
For every positive definite \(R\in M_m(\mathbb C)\), define
\[
 H_R:=I_m+\eta(R),\qquad
 Y_R:=\bigl(Y\mapsto H_RYR^{-1}+\rho(Y^*)\bigr)^{-1}(a),
\]
using the uniquely solvable real-linear equation of [Yin_C_F0126](Yin_C_F0126_v2.md#statement), and put
\[
 \mathcal V_a(R):=\log\det H_R-\log\det R-m+\operatorname{Re}\operatorname{Tr}(a^*Y_R).
 \tag{1}
\]
The following conditions are equivalent:

1. The infimum of \(\mathcal V_a\) over all \(R>0\) is attained.
2. The function \(\mathcal V_a\) has a critical point in \(\{R>0\}\).
3. \(S\) has a bounded everywhere-defined inverse in \(M_m(M)\).

When these hold, the critical point and minimizer are unique and are given by
\[
 R_*=E\bigl((S^*S)^{-1}\bigr),\qquad
 Y_{R_*}=E\bigl((S^*)^{-1}\bigr).
 \tag{2}
\]
By the existing [Yin_C_F0095](Yin_C_F0095_v1.md#yin_c_f0095) criterion, these conditions are also equivalent to existence of an affiliated inverse \(S^{-1}\in L^2(M_m(M),\varphi)\).
That \(L^2\) equivalence is reused from [Yin_C_F0095](Yin_C_F0095_v1.md#yin_c_f0095) and not claimed as a new rational-boundedness theorem.

## Proof dependencies and inputs

The proof uses three direct inputs:

- [Yin_C_F0126_v2](Yin_C_F0126_v2.md#argument) (equivalently [Yin_C_F0126_v1](Yin_C_F0126_v1.md#the-inner-quadratic-form-is-positive-for-every-trial-matrix)) for the strict concavity and smoothness of the inner quadratic maximum defining \(Y_R\) and for the implication \((3)\Rightarrow(1)\) via the regularized minimizers.
- [NS06-U004](../audits/literature/NS06/Yin_U004.md#ns06-u004) for the noncrossing-pairing formula expressing joint moments of freely independent standard semicircular elements, used to identify the GNS representation of \(W^*(s_1,\ldots,s_n)\) with the full Fock space realization \(s_j^{\mathcal F}=\ell_j+\ell_j^*\).
- [Yin_C_F0095](Yin_C_F0095_v1.md#yin_c_f0095) solely for the affiliated-\(L^2\) restatement and canonical-sequence divergence test.

Unlike [Yin_C_F0127_v1](Yin_C_F0127_v1.md), the proof of \((2)\Rightarrow(3)\) and uniqueness does not invoke [Yin_C_F0123](Yin_C_F0123_v1.md), [Yin_C_F0119](Yin_C_F0119_v1.md) directly, the holomorphic implicit-function theorem or the completely positive map norm identity.

## Argument

### Two-step positive-part trace proof at a critical point

By the strict concavity of the inner quadratic form in [Yin_C_F0126_v2](Yin_C_F0126_v2.md#regularized-objective-and-strict-concavity-of-the-inner-quadratic-form) (at \(\varepsilon=1\)), \(Y_R\) is uniquely defined and smooth on \(\{R>0\}\), and
\[
 \mathcal V_a(R)
   =\log\det H_R-\log\det R-m
    +\max_{Y\in M_m(\mathbb C)}
     \bigl\{2\operatorname{Re}\operatorname{Tr}(a^*Y)-\operatorname{Tr}(Y^*H_RYR^{-1})-\operatorname{Re}\operatorname{Tr}(Y^*\rho(Y^*))\bigr\}.
\]
Suppose \(R>0\) is a critical point of \(\mathcal V_a\), and abbreviate \(Y:=Y_R\) and \(P:=H_R^{-1}-YR^{-1}Y^*\).
Since the inner derivative in \(Y\) vanishes at the maximizer \(Y_R\), differentiating \(\mathcal V_a\) in a Hermitian direction \(\delta R\) while holding \(Y\) fixed gives
\[
 R^{-1}=\eta^*(P)+R^{-1}Y^*H_RYR^{-1}.
 \tag{3}
\]
Define
\[
 U:=H_R^{1/2}YR^{-1/2},\qquad
 K:=I_m-U^*U,\qquad
 W:=I_m-UU^*,\qquad
 \Phi(X):=H_R^{-1/2}\eta(R^{1/2}XR^{1/2})H_R^{-1/2}.
\]
Then \(P=H_R^{-1/2}WH_R^{-1/2}\), and \(\Phi\) is a positive linear map on \(M_m(\mathbb C)\) satisfying
\[
 \Phi(I_m)=H_R^{-1/2}\eta(R)H_R^{-1/2}=I_m-H_R^{-1}\le(1-\delta)I_m,
 \qquad \delta:=\|H_R\|^{-1}\in(0,1],
 \tag{4}
\]
because \(H_R=I_m+\eta(R)\ge I_m\) implies \(H_R^{-1}\ge\|H_R\|^{-1}I_m=\delta I_m\).
Conjugating (3) by \(R^{1/2}\) yields
\[
 K=\Phi^*(W),
 \qquad\text{equivalently}\qquad
 U^*U-I_m=\Phi^*(UU^*-I_m).
 \tag{5}
\]

First we prove \(K\ge 0\) and \(W\ge 0\).
Let \(e_+:=\mathbf{1}_{(0,\infty)}(U^*U-I_m)\) be the spectral projection of the Hermitian matrix \(U^*U-I_m\) onto \((0,\infty)\), and write \(X_+:=\frac12(|X|+X)\) for the positive part of a Hermitian matrix \(X\).
Then \(e_+(U^*U-I_m)=(U^*U-I_m)_+\), \(UU^*-I_m\le(UU^*-I_m)_+\), and positivity of \(\Phi\) with \(0\le e_+\le I_m\) and (4) gives \(0\le\Phi(e_+)\le\Phi(I_m)\le(1-\delta)I_m\).
Multiplying the second form of (5) by \(e_+\) and taking the trace yields
\[
 \begin{aligned}
 \operatorname{Tr}\bigl((U^*U-I_m)_+\bigr)
   &=\operatorname{Tr}\bigl(\Phi(e_+)(UU^*-I_m)\bigr)\\
   &\le\operatorname{Tr}\bigl(\Phi(e_+)(UU^*-I_m)_+\bigr)\\
   &\le(1-\delta)\operatorname{Tr}\bigl((UU^*-I_m)_+\bigr).
 \end{aligned}
\]
Because \(U\) is square, \(U^*U\) and \(UU^*\) have the same eigenvalues with multiplicities, so \(\operatorname{Tr}((U^*U-I_m)_+)=\operatorname{Tr}((UU^*-I_m)_+)\).
Since \(\delta>0\), this forces \(\operatorname{Tr}((U^*U-I_m)_+)=0\).
As \((U^*U-I_m)_+\ge 0\), it follows that \((U^*U-I_m)_+=0\), so \(K=I_m-U^*U\ge 0\) and hence also \(W=I_m-UU^*\ge 0\).

Second, taking the trace of \(K=\Phi^*(W)\) directly and using (4) with \(W\ge 0\) gives
\[
 \operatorname{Tr}(K)=\operatorname{Tr}\bigl(\Phi(I_m)W\bigr)\le(1-\delta)\operatorname{Tr}(W).
\]
Since \(\operatorname{Tr}(K)=m-\operatorname{Tr}(U^*U)=m-\operatorname{Tr}(UU^*)=\operatorname{Tr}(W)\ge 0\) and \(\delta>0\), this forces \(\operatorname{Tr}(K)=0\).
Because \(K\ge 0\), we conclude \(K=0\).
Thus \(U^*U=I_m\), so the square matrix \(U\) is unitary, \(W=0\), \(P=0\), and \(Y=H_R^{-1/2}UR^{1/2}\) is invertible.

Using \(U^*U=I_m\) (equivalently \(Y^*H_RY=R\)) and \(H_RYR^{-1}=Y^{-*}\) (where \(Y^{-*}:=(Y^*)^{-1}\)), the inner equation \(H_RYR^{-1}+\rho(Y^*)=a\) simplifies to
\[
 R=Y^*\bigl(I_m+\eta(R)\bigr)Y,\qquad
 a=Y^{-*}+\rho(Y^*).
 \tag{6}
\]

### Fock-space realization and direct power-decay inversion

Define \(x_j:=a_jY^*\in M_m(\mathbb C)\) for \(1\le j\le n\), and define the positive linear map
\[
 \Psi(X):=\sum_{j=1}^n x_jXx_j^*
 \qquad\text{on }M_m(\mathbb C),
\]
with Hilbert--Schmidt adjoint \(\Psi^*(X):=\sum_{j=1}^n x_j^*Xx_j\) relative to the unnormalized inner product \(\langle X,Y\rangle:=\operatorname{Tr}(X^*Y)\).
Multiplying the second identity of (6) on the right by \(Y^*\) gives
\[
 aY^*=I_m+\sum_{j=1}^n x_j^2.
 \tag{7}
\]
By the first identity of (6), \(Y^*H_RY=R\), so
\[
 \Psi(H_R)=\sum_{j=1}^n a_j(Y^*H_RY)a_j^*=\sum_{j=1}^n a_jRa_j^*=\eta(R)=H_R-I_m.
 \tag{8}
\]
Because \(H_R=I_m+\eta(R)\ge I_m>0\), we have \(\|H_R\|\ge 1\) and \(I_m\le H_R\le\|H_R\|I_m\), hence \(I_m\ge\|H_R\|^{-1}H_R\).
Put \(q:=1-\|H_R\|^{-1}\in[0,1)\).
Then (8) gives
\[
 \Psi(H_R)=H_R-I_m\le H_R-\|H_R\|^{-1}H_R=qH_R.
\]
By positivity of \(\Psi\) and \(q\ge 0\), induction on \(k\ge 0\) (using \(0^0:=1\) when \(q=0\), i.e., when \(H_R=I_m\) and \(\Psi=0\)) yields \(0\le\Psi^k(H_R)\le q^kH_R\) for every \(k\ge 0\).
Since \(0\le I_m\le H_R\) and \(\Psi^k\) is positive, it follows that
\[
 0\le\Psi^k(I_m)\le\Psi^k(H_R)\le q^kH_R
 \qquad (k\ge 0).
 \tag{9}
\]
Moreover, telescoping \(I_m=H_R-\Psi(H_R)\) gives \(\sum_{k=0}^N\Psi^k(I_m)=H_R-\Psi^{N+1}(H_R)\) for every \(N\ge 0\).
Because \(0\le\Psi^{N+1}(H_R)\le q^{N+1}H_R\to 0\) in norm as \(N\to\infty\), the series converges in norm to
\[
 \sum_{k=0}^\infty\Psi^k(I_m)=H_R.
 \tag{10}
\]

Let \(\mathcal N:=W^*(s_1,\ldots,s_n)\subseteq M\).
When \(n=0\), \(\mathcal N=\mathbb C 1\), \(H_R=I_m\), \(a=Y^{-*}\) and \(R=Y^*Y\), so \(S=Y^{-*}\otimes 1\) is immediately invertible in \(M_m(M)\) with \(E((S^*)^{-1})=Y\) and \(E((S^*S)^{-1})=Y^*Y=R\).
Assume now \(n\ge 1\), and consider the full Fock space \(\mathcal F(\mathbb C^n):=\mathbb C\Omega\oplus\bigoplus_{k=1}^\infty(\mathbb C^n)^{\otimes k}\) with orthonormal basis \(e_1,\ldots,e_n\) of \(\mathbb C^n\), vacuum vector \(\Omega\), and left creation operators \(\ell_j\xi:=e_j\otimes\xi\), which satisfy \(\ell_j^*\ell_k=\delta_{jk}1_{\mathcal F}\) and \(\ell_j^*\Omega=0\).
Put \(s_j^{\mathcal F}:=\ell_j+\ell_j^*\).
Expanding \(s_{i_1}^{\mathcal F}\cdots s_{i_r}^{\mathcal F}\Omega\) into words in \(\ell_i\) and \(\ell_i^*\) shows that a word has nonzero inner product with \(\Omega\) precisely when, read from right to left, the tensor length stays nonnegative and returns to \(0\), with each \(\ell_{i_k}^*\) cancelling the most recently pushed unmatched \(\ell_{i_p}\) and producing \(\delta_{i_k,i_p}\).
This gives a bijection onto color-preserving noncrossing pair partitions of \(\{1,\ldots,r\}\), matching the joint semicircular moments \(\tau(s_{i_1}\cdots s_{i_r})\) of [NS06-U004](../audits/literature/NS06/Yin_U004.md#ns06-u004).
Because \(\tau|_{\mathcal N}\) is faithful, the map \(p(s_1,\ldots,s_n)\hat 1\mapsto p(s_1^{\mathcal F},\ldots,s_n^{\mathcal F})\Omega\) on noncommutative polynomials is a well-defined isometry from a dense subspace of the GNS space \(L^2(\mathcal N,\tau)\) into \(\mathcal F(\mathbb C^n)\).
Its range contains every simple tensor \(e_{j_1}\otimes\cdots\otimes e_{j_k}\) by induction on \(k\), using \(e_{j_1}=s_{j_1}^{\mathcal F}\Omega\) and \(e_{j_1}\otimes\cdots\otimes e_{j_k}=s_{j_1}^{\mathcal F}(e_{j_2}\otimes\cdots\otimes e_{j_k})-\delta_{j_1j_2}(e_{j_3}\otimes\cdots\otimes e_{j_k})\) for \(k\ge 2\) (taking the empty tensor to be \(\Omega\)).
Hence this isometry extends to a unitary \(V:L^2(\mathcal N,\tau)\to\mathcal F(\mathbb C^n)\) with \(V\hat 1=\Omega\) and \(V\lambda(s_j)V^*=s_j^{\mathcal F}\), where \(\lambda:\mathcal N\to B(L^2(\mathcal N,\tau))\) is the faithful normal left GNS representation.
Therefore \(\pi(x):=V\lambda(x)V^*\) is a faithful normal \(*\)-isomorphism of \(\mathcal N\) onto \(\mathcal N_{\mathcal F}:=W^*(s_1^{\mathcal F},\ldots,s_n^{\mathcal F})\subseteq B(\mathcal F(\mathbb C^n))\) satisfying \(\pi(s_j)=\ell_j+\ell_j^*\) and \(\tau(x)=\langle\Omega,\pi(x)\Omega\rangle\) for all \(x\in\mathcal N\).

Write \(\pi_m:=\operatorname{id}_{M_m(\mathbb C)}\otimes\pi:M_m(\mathcal N)\xrightarrow{\sim}M_m(\mathcal N_{\mathcal F})\subseteq B(\mathbb C^m\otimes\mathcal F(\mathbb C^n))\).
Set
\[
 A_{\mathrm{ann}}:=\sum_{j=1}^n x_j\otimes\ell_j^*,\qquad
 A_{\mathrm{cr}}:=\sum_{j=1}^n x_j\otimes\ell_j,\qquad
 F_1:=I_m\otimes 1_{\mathcal F}+A_{\mathrm{ann}},\qquad
 F_2:=I_m\otimes 1_{\mathcal F}+A_{\mathrm{cr}}.
\]
Using \(\ell_j^*\ell_k=\delta_{jk}1_{\mathcal F}\) and (7), direct expansion gives the exact factorization
\[
 \begin{aligned}
 F_1F_2
   &=I_m\otimes 1_{\mathcal F}
     +\sum_{j=1}^n x_j\otimes(\ell_j^*+\ell_j)
     +\sum_{j,k=1}^n(x_jx_k)\otimes(\ell_j^*\ell_k)\\
   &=\Bigl(I_m+\sum_{j=1}^n x_j^2\Bigr)\otimes 1_{\mathcal F}
     +\sum_{j=1}^n x_j\otimes s_j^{\mathcal F}
    =\pi_m(S)(Y^*\otimes 1_{\mathcal F}).
 \end{aligned}
 \tag{11}
\]

Rather than conjugating \(A_{\mathrm{ann}}\) and \(A_{\mathrm{cr}}\) to one-step contractions, we estimate their powers directly.
Observe that \(A_{\mathrm{ann}}^*=\sum_{j=1}^n x_j^*\otimes\ell_j\) and \(A_{\mathrm{cr}}^*=\sum_{j=1}^n x_j^*\otimes\ell_j^*\).
For every \(M\in M_m(\mathbb C)\), the relation \(\ell_i^*\ell_j=\delta_{ij}1_{\mathcal F}\) yields
\[
 A_{\mathrm{ann}}(M\otimes 1_{\mathcal F})A_{\mathrm{ann}}^*=\Psi(M)\otimes 1_{\mathcal F},\qquad
 A_{\mathrm{cr}}^*(M\otimes 1_{\mathcal F})A_{\mathrm{cr}}=\Psi^*(M)\otimes 1_{\mathcal F}.
\]
By induction on \(k\ge 0\) (starting from \(k=0\), where both sides equal \(I_m\otimes 1_{\mathcal F}\)),
\[
 A_{\mathrm{ann}}^k(A_{\mathrm{ann}}^*)^k=\Psi^k(I_m)\otimes 1_{\mathcal F},\qquad
 (A_{\mathrm{cr}}^*)^kA_{\mathrm{cr}}^k=(\Psi^*)^k(I_m)\otimes 1_{\mathcal F}.
 \tag{12}
\]
Because \((A^k)^*=(A^*)^k\), \(\mathcal F(\mathbb C^n)\ne\{0\}\) gives \(\|M\otimes 1_{\mathcal F}\|=\|M\|\), and the \(C^*\)-norm identity applies in \(B(\mathbb C^m\otimes\mathcal F(\mathbb C^n))\), the first identity of (12) and (9) give
\[
 \|A_{\mathrm{ann}}^k\|^2
   =\|A_{\mathrm{ann}}^k(A_{\mathrm{ann}}^*)^k\|
   =\|\Psi^k(I_m)\|
   \le q^k\|H_R\|
 \qquad (k\ge 0).
\]
For \(A_{\mathrm{cr}}^k\), positivity of \(\Psi^*\) implies \((\Psi^*)^k(I_m)\ge 0\), so its operator norm is bounded above by its unnormalized trace.
Since \((\Psi^*)^k=(\Psi^k)^*\) for \(\langle X,Y\rangle=\operatorname{Tr}(X^*Y)\) and \(\Psi^k(I_m)\) is Hermitian, the second identity of (12) and (9) give
\[
 \|A_{\mathrm{cr}}^k\|^2
   =\|(A_{\mathrm{cr}}^*)^kA_{\mathrm{cr}}^k\|
   =\|(\Psi^*)^k(I_m)\|
   \le\operatorname{Tr}\bigl((\Psi^*)^k(I_m)\bigr)
   =\operatorname{Tr}\bigl(\Psi^k(I_m)\bigr)
   \le q^k\operatorname{Tr}(H_R)
 \qquad (k\ge 0).
\]
Taking square roots yields \(\|A_{\mathrm{ann}}^k\|\le q^{k/2}\|H_R\|^{1/2}\) and \(\|A_{\mathrm{cr}}^k\|\le q^{k/2}(\operatorname{Tr}H_R)^{1/2}\) for all \(k\ge 0\).
Since \(q^{1/2}<1\), both series \(\sum_{k=0}^\infty(-1)^kA_{\mathrm{ann}}^k\) and \(\sum_{k=0}^\infty(-1)^kA_{\mathrm{cr}}^k\) converge absolutely in operator norm in \(B(\mathbb C^m\otimes\mathcal F(\mathbb C^n))\).
For either operator \(A\in\{A_{\mathrm{ann}},A_{\mathrm{cr}}\}\) with partial sums \(S_N:=\sum_{k=0}^N(-1)^kA^k\), the identity
\[
 (I_m\otimes 1_{\mathcal F}+A)S_N
   =S_N(I_m\otimes 1_{\mathcal F}+A)
   =I_m\otimes 1_{\mathcal F}+(-1)^NA^{N+1}
\]
converges in norm to \(I_m\otimes 1_{\mathcal F}\) as \(N\to\infty\) because \(\|A^{N+1}\|\to 0\).
Hence both \(F_1\) and \(F_2\) are invertible in \(B(\mathbb C^m\otimes\mathcal F(\mathbb C^n))\) with absolutely norm-convergent inverses
\[
 F_1^{-1}=\sum_{k=0}^\infty(-1)^k A_{\mathrm{ann}}^k,\qquad
 F_2^{-1}=\sum_{k=0}^\infty(-1)^k A_{\mathrm{cr}}^k.
 \tag{13}
\]

By (11) and invertibility of \(Y\), \(\pi_m(S)\) is boundedly invertible in \(B(\mathbb C^m\otimes\mathcal F(\mathbb C^n))\) with inverse
\[
 \pi_m(S)^{-1}=(Y^*\otimes 1_{\mathcal F})F_2^{-1}F_1^{-1}.
 \tag{14}
\]
Because \(M_m(\mathcal N_{\mathcal F})\) is a unital \(C^*\)-subalgebra of \(B(\mathbb C^m\otimes\mathcal F(\mathbb C^n))\), it is inverse-closed there (if \(T\in M_m(\mathcal N_{\mathcal F})\) is invertible in \(B(\mathbb C^m\otimes\mathcal F(\mathbb C^n))\), then \(T^*T\ge c\,I\) for some \(c>0\), so \((T^*T)^{-1}\in C^*(I,T^*T)\subseteq M_m(\mathcal N_{\mathcal F})\) and \(T^{-1}=(T^*T)^{-1}T^*\in M_m(\mathcal N_{\mathcal F})\)).
Hence \(\pi_m(S)^{-1}\in M_m(\mathcal N_{\mathcal F})\), and applying \(\pi_m^{-1}\) yields a bounded everywhere-defined inverse \(S^{-1}\in M_m(\mathcal N)\subseteq M_m(M)\).
This proves \((2)\Rightarrow(3)\).

### Direct vacuum identification, attainment and uniqueness

We now identify \(Y\) and \(R\) directly from (14).
Because \(\tau(x)=\langle\Omega,\pi(x)\Omega\rangle\) for all \(x\in\mathcal N\), every \(T\in M_m(\mathcal N)\) satisfies
\[
 \langle u,E(T)v\rangle=\langle u\otimes\Omega,\pi_m(T)(v\otimes\Omega)\rangle
 \qquad (u,v\in\mathbb C^m).
\]
Since \(\ell_j^*\Omega=0\) for all \(j\), every term with \(k\ge 1\) in \(F_1^{-1}\) annihilates \(v\otimes\Omega\), so \(F_1^{-1}(v\otimes\Omega)=v\otimes\Omega\).
In \(F_2^{-1}\), every term with \(k\ge 1\) maps \(v\otimes\Omega\) into \(\mathbb C^m\otimes(\mathbb C^n)^{\otimes k}\), which is orthogonal to \(\mathbb C^m\otimes\Omega\).
Norm convergence in (13) and applying (14) therefore give
\[
 \langle u,E(S^{-1})v\rangle
   =\langle u\otimes\Omega,(Y^*\otimes 1_{\mathcal F})F_2^{-1}(v\otimes\Omega)\rangle
   =\langle u,Y^*v\rangle
\]
for all \(u,v\in\mathbb C^m\), proving \(E(S^{-1})=Y^*\), i.e., \(Y=E((S^*)^{-1})\).

Next take adjoints in (14) to obtain
\[
 \pi_m\bigl((S^*)^{-1}\bigr)=(F_1^{-1})^*(F_2^{-1})^*(Y\otimes 1_{\mathcal F}).
\]
Since \((F_2^{-1})^*=\sum_{k=0}^\infty(-1)^k(A_{\mathrm{cr}}^*)^k\) converges in norm and \(A_{\mathrm{cr}}^*=\sum_{j=1}^n x_j^*\otimes\ell_j^*\) annihilates \((Yv)\otimes\Omega\), we have \((F_2^{-1})^*(Yv\otimes\Omega)=Yv\otimes\Omega\).
Using the norm-convergent series \((F_1^{-1})^*=\sum_{k=0}^\infty(-1)^k(A_{\mathrm{ann}}^*)^k\), we obtain
\[
 \pi_m\bigl((S^*)^{-1}\bigr)(v\otimes\Omega)
   =\sum_{k=0}^\infty(-1)^k(A_{\mathrm{ann}}^*)^k(Yv\otimes\Omega).
\]
Because \(A_{\mathrm{ann}}^*=\sum_{j=1}^n x_j^*\otimes\ell_j\) raises the Fock tensor degree by \(1\), the \(k\)-th summand lies in \(\mathbb C^m\otimes(\mathbb C^n)^{\otimes k}\) (with \((\mathbb C^n)^{\otimes 0}:=\mathbb C\Omega\)), and these subspaces are pairwise orthogonal for distinct \(k\ge 0\).
Since \((S^*S)^{-1}=((S^*)^{-1})^*(S^*)^{-1}\), norm convergence, orthogonality of the Fock levels, the first identity of (12), (10) and (6) yield
\[
 \begin{aligned}
 \langle u,E((S^*S)^{-1})v\rangle
   &=\bigl\langle\pi_m((S^*)^{-1})(u\otimes\Omega),\,\pi_m((S^*)^{-1})(v\otimes\Omega)\bigr\rangle\\
   &=\sum_{k=0}^\infty
     \bigl\langle(A_{\mathrm{ann}}^*)^k(Yu\otimes\Omega),\,(A_{\mathrm{ann}}^*)^k(Yv\otimes\Omega)\bigr\rangle\\
   &=\sum_{k=0}^\infty
     \bigl\langle Yu\otimes\Omega,\,A_{\mathrm{ann}}^k(A_{\mathrm{ann}}^*)^k(Yv\otimes\Omega)\bigr\rangle\\
   &=\sum_{k=0}^\infty
     \bigl\langle Yu\otimes\Omega,\,(\Psi^k(I_m)Yv)\otimes\Omega\bigr\rangle\\
   &=\Bigl\langle u,\,Y^*\Bigl(\sum_{k=0}^\infty\Psi^k(I_m)\Bigr)Yv\Bigr\rangle
    =\langle u,Y^*H_RYv\rangle
    =\langle u,Rv\rangle
 \end{aligned}
\]
for all \(u,v\in\mathbb C^m\).
Hence \(R=E((S^*S)^{-1})\), proving uniqueness of the critical point and establishing (2).

For the remaining two implications: \((1)\Rightarrow(2)\) holds because \(\mathcal V_a\) is smooth on the open cone \(\{R>0\}\), and \((3)\Rightarrow(1)\) is already proved in [Yin_C_F0126_v2](Yin_C_F0126_v2.md#rescaling-to-remove-regularization-ms24-recovery-and-bounded-inverse-attainment) by passing to the limit along the unique rescaled regularized minimizers \(R_\varepsilon=E[(S^*S+\varepsilon^2 I_m)^{-1}]\to R_*\).
Thus \((1)\Leftrightarrow(2)\Leftrightarrow(3)\), and whenever they hold \(R_*\) is the unique critical point and unique minimizer.

### Existing \(L^2\) criterion, variational spectrum test and positive-pencil relation

The remaining consequences follow directly without change from the proved equivalence and [Yin_C_F0095](Yin_C_F0095_v1.md#yin_c_f0095).
Because the entries of \(S\) are polynomials in the finite semicircular family \(s_1,\ldots,s_n\), any affiliated inverse \(S^{-1}\) lies in the matrix rational division closure, so [Yin_C_F0095](Yin_C_F0095_v1.md#yin_c_f0095) shows that \(S^{-1}\in L^2(M_m(M),\varphi)\) implies \(S^{-1}\in M_m(M)\); conversely every bounded inverse belongs to \(L^2(M_m(M),\varphi)\) in a finite tracial algebra.

For \(T:=\sum_{j=1}^n a_j\otimes s_j\) and \(a=-zI_m\), the equivalence \((1)\Leftrightarrow(3)\) reads
\[
 z\notin\sigma(T)
 \quad\Longleftrightarrow\quad
 \inf_{R>0}\mathcal V_{-zI_m}(R)\text{ is attained}.
 \tag{15}
\]
Thus failure of attainment detects the full operator spectrum \(\sigma(T)\), while the feasible cone \(\{R>0\}\) does not depend on \(z\).
Likewise, for the canonical regularized minimizers \(R_\varepsilon(z):=E[((T-z)^*(T-z)+\varepsilon^2 I_m)^{-1}]\), monotonicity as \(\varepsilon\downarrow 0\) and [Yin_C_F0095](Yin_C_F0095_v1.md#yin_c_f0095) give
\[
 z\in\sigma(T)
 \quad\Longleftrightarrow\quad
 \bigl\|E\bigl[((T-z)^*(T-z)+\varepsilon^2 I_m)^{-1}\bigr]\bigr\|\longrightarrow\infty
 \qquad(\varepsilon\downarrow 0),
 \tag{16}
\]
since \(\operatorname{tr}_m R_\varepsilon(z)=\varphi(((T-z)^*(T-z)+\varepsilon^2 I_m)^{-1})\) increases to the squared \(L^2\)-norm of the affiliated inverse (or \(+\infty\) if none exists), while \(R_\varepsilon(z)\ge(\|T-z\|^2+1)^{-1}I_m\) for \(0<\varepsilon\le 1\) stays uniformly away from the zero boundary.

Finally, when \(S>0\) is in the strictly positive selfadjoint regime of [Yin_C_F0121](Yin_C_F0121_v1.md#yin_c_f0121), its minimizer \(q=E(S^{-1})\) and the present minimizer \(R_*=E(S^{-2})\) are related by the first equation of (6), namely \(R_*=q^2+q\eta(R_*)q\); they are distinct finite matrices and no equality of the two variational domains is asserted.

## Scope and review boundary

This revision proves the exact same attainment equivalence, uniqueness, full-spectrum test, canonical-sequence divergence test and \(L^2\) restatement as [Yin_C_F0127_v1](Yin_C_F0127_v1.md) and [Yin_C_F0127_v2](Yin_C_F0127_v2.md), while replacing the two-weight similarity contractions and word-by-word expansion of `v2` with direct Fock power identities, geometric power-decay bounds and orthogonal Fock-level inner products.
No Brown-support/spectrum equality, convergence rate or formal machine verification is claimed.
The reviewed `v2` assessment remains selected from [Yin_C_F0127_v2](Yin_C_F0127_v2.md#decision-isolated-review-v2-20261211) until this revised proof passes isolated independent review.

## Current assessment
[Selected decision](#decision-isolated-review-v3-20261211)

## Assessment history

Prior decisions are retained in [Yin_C_F0127_v1](Yin_C_F0127_v1.md#assessment-history) and [Yin_C_F0127_v2](Yin_C_F0127_v2.md#assessment-history).

### Decision isolated-review-v3-20261211

| Field | Value |
| --- | --- |
| date | 2026-12-11T16:50 |
| status | proved |
| reason | Adopt the independently reviewed direct Fock power-decay proof in Yin_C_F0127_v3; the attainment equivalence, uniqueness, full-spectrum test and reused affiliated-L2 restatement are unchanged, and Yin_C_F0127_v1 and Yin_C_F0127_v2 remain preserved as historical alternative support. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Exact statement](#statement) | Exact attainment, critical-point and bounded-inverse equivalence, unique optimizer formulas and reused affiliated-L2 restatement for arbitrary complex affine semicircular pencils including empty noise. |
| argument | [Simplified trace and direct Fock power-decay proof](#argument) | Complete revised proof using the two-step positive-part trace proof of unitarity of U, direct geometric power-decay bounds and telescoping for Psi, full Fock GNS isomorphism, exact factorization, direct Fock power identities and norm-convergent inversions without similarity weights, spectral permanence, orthogonal Fock-level vacuum expectations, spectrum tests and positive-pencil relation. |
| dependency | [Yin_C_F0126_v2 general formula](Yin_C_F0126_v2.md#argument) | Smoothness and strict concavity of the inner quadratic maximum at epsilon equal to 1 and the regularized limiting attainment implication from bounded invertibility. |
| dependency | [NS06-U004 semicircular moments](../audits/literature/NS06/Yin_U004.md#ns06-u004) | Color-preserving noncrossing-pairing joint moment formula for freely independent standard semicircular elements used for the Fock GNS isomorphism. |
| dependency | [Yin_C_F0095 matrix rational L2 criterion](Yin_C_F0095_v1.md#yin_c_f0095) | Reused affiliated-L2 invertibility equivalence and canonical-sequence divergence test for matrix pencils in free semicircular generators. |
| review | [Isolated v3 whole-proof finding](../audits/reviews/Yin_R_F0392_v2.md#c-f0127-v3-finding) | Complete isolated independent mathematical review of Yin_C_F0127_v3 and its direct interfaces performed at 2026-12-11T16:48 UTC. |


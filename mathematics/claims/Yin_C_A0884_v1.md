---
author: Yin
---

# A power estimate for small nonzero singular values from bounded dual operators

The trace of an approximate kernel alone does not give a pair of finite-dimensional subspaces for a rank test.
Instead we look for a gap in the eigenvalues of its partial trace.
After a restriction to the larger eigenvalues and removal of one small subspace, a commutator estimate detects the two subspaces.

## Statement

### Constants and estimate

Let \(x_1,\ldots,x_d\) be bounded elements of a von Neumann algebra \((\mathcal N,\sigma)\) with a faithful normal tracial state.
On \(H=L^2(\mathcal N,\sigma)\) with trace vector \(\Omega\), assume there are bounded operators \(D_i\) with
\[
            [x_j,D_i]=\delta_{ij}P_\Omega,\qquad
                  \|D_i\|\le D,\qquad D\ge1 .
\]
Use the left representation for the \(x_j\).
Let \(A_0,\ldots,A_d\in M_{m,n}(\mathbb C)\), \(m,n,d\ge1\), be a list not identically zero.
Use the summed trace \(\mathrm t\) and put
\[
 \begin{split}
         T&=A_0\otimes I+\sum_{i=1}^d A_i\otimes x_i,\\
         \beta&=\max_p\big(\operatorname{rank}p-
                   \operatorname{rank}[A_0p,\ldots,A_dp]\big).
 \end{split}
\]
Here \(p\) ranges over orthogonal projections in \(M_n(\mathbb C)\).
Let \(r\) range over orthogonal projections in \(M_m(\mathbb C)\) and put
\[
   \kappa=\min_{\operatorname{rank}p+\operatorname{rank}r\ge m+\beta+1}
                   \max_{0\le i\le d}\|r A_i p\|.
\]
Then \(\kappa>0\).
Use upper bounds \(R\ge1+\sum_{i=1}^d\|x_i\|\), \(B\ge\max(1,\|T\|)\), and let
\[
    a=\frac{\min(1,\kappa)}{16\sqrt m\,D R},\qquad
    b=\frac{a}{8\sqrt n\,B},\qquad \gamma=2^{1-n}.
\]
The kernel dimension of \(T\) is \(\beta\).
For all \(\epsilon>0\) the spectral measure \(\mu\) of \(|T|\) under \(\mathrm t\) satisfies
\[
              \mu((0,\epsilon])\le
                        n\min\{1,b^{-1}\epsilon^\gamma\}.           \tag{1}
\]
In particular the omitted-zero logarithm \(P(T)=\int_{(0,\infty)}\log s\,d\mu(s)\) is finite and
\[
 \begin{split}
    P(T)&\ge-\frac n\gamma(1+\log b^{-1}),\\
    0\le \tfrac12\mathrm t\log(T^*T+\epsilon^2 I)
           -\beta\log\epsilon-P(T)
        &\le \frac n b\left(\frac1\gamma+\frac1{2-\gamma}\right)
                                                   \epsilon^\gamma .\tag{2}
 \end{split}
\]

### A partial trace bound

Write \(E={\rm id}\otimes\sigma\) on each matrix algebra and \(V=(T^*T+\epsilon^2 I)^{-1}\), \(W=(TT^*+\epsilon^2 I)^{-1}\).
For \(1\le i\le d\),
\[
         \epsilon^2\operatorname{Tr}_n\big(
              A_i^* E(W) A_i E(V)\big)
                   \le 4 D^2\operatorname{rank}(A_i).               \tag{3}
\]
There is no assumption of a spectral gap at zero, no self-adjointness assumption on the variables and no arithmetic hypothesis on the coefficients.

## Argument

### Dimension and a gap in a finite matrix

The [bounded dual argument and tensor rank formula in C883](Yin_C_A0883_v1.md#decision-reviewed-largest-tensor-rank) applied at scalar coefficients give \(\mu(\{0\})=\beta\).
Alternatively the bound below on \(\mu([0,\epsilon])-\beta\), together with the elementary rank inequality, gives the same conclusion.
Since at least one coefficient is nonzero, \(\beta<n\).
Thus the set in the definition of \(\kappa\) is nonempty.
It is compact, and simultaneous vanishing there would put every \(A_i p\) in the complement of \(r\), giving a value at least \(\beta+1\) in the defining maximum for \(\beta\).
Hence \(\kappa>0\).

Set
\[
        P=1_{[0,\epsilon]}(|T|),\qquad
        s=\mathrm t(P)-\beta,\qquad u=s/n .
\]
Assume \(s>0\), since otherwise there is nothing to prove.
We have \(s\le n-\beta\le m\), the second inequality by taking \(p=I\) in the rank maximum.
Write \(\lambda_1\ge\cdots\ge\lambda_n\ge0\) for the eigenvalues of \(E(P)\), let \(\lambda_{n+1}=0\) and \(w_j=\min(u,\lambda_j)\).
Then \(w_1=u\) by the trace.
Take the first \(k\) for which
\[
                         \lambda_{k+1}\le b^2 u w_k^2 .
\]
This choice exists by the final zero.
For \(j<k\), \(w_{j+1}>b^2 u w_j^2\), since \(b<1\) and \(u,w_j\le1\).
Induction gives
\[
                  w=w_k\ge u(bu)^{2^k-2}>0 .
\]
Let \(p\) be the projection onto the top \(k\) eigenspaces counted with multiplicity.
Then \(p E(P)p\ge w p\).
Put \(\delta=a\sqrt{u w}\), so
\[
        \lambda_{k+1}\le\frac{\delta^2 w}{64 n B^2},
        \qquad
        \frac{\delta}{4}\ge (b u)^{2^{k-1}}\ge (b u)^{2^{n-1}} .   \tag{4}
\]
We prove \(\epsilon>\delta/4\), which by (4) implies (1).

### A restriction that preserves most of the approximate kernel

Assume instead \(\epsilon\le\delta/4\).
The trace of \(P(I-p)P\) is at most \(n\lambda_{k+1}\).
Inside \(P\) remove its spectral subspace strictly above \((\delta/(4B))^2\), leaving \(P'\).
Then
\[
     \mathrm t(P-P')\le w/4,\qquad
     \|(I-p)P'\|\le\delta/(4B),\qquad
     \|T p P'\|\le\epsilon+\delta/4\le\delta/2 .                    \tag{5}
\]
In particular \(p\) on the range of \(P'\) is bounded below by more than \(1/2\), since \(\delta\le1\).
Its image has dimension \(\mathrm t(P')\) by polar decomposition.
Also
\[
                       p E(P')p\ge(3w/4)p                         \tag{6}
\]
since the norm of the positive matrix \(E(P-P')\) is at most its unnormalized trace.

Let \(Q=1_{[0,\delta]}(|(T p)^*|)\).
The low spectral projection of \(|T p|\) inside \(p\) has trace at least \(\mathrm t(P')\).
Indeed on the image \(pP'H^n\) the norm of \(T p\) is at most \(\delta\) by (5) and the lower bound on \(p\).
This image therefore meets the high spectral subspace above \(\delta\) only in zero, so projection onto the complementary low subspace in \(p\) preserves the dimension of the image after taking closure.
The high spectral projections of the two moduli have equal trace by polar decomposition.
Consequently
\[
                    \mathrm t(Q)\ge m-k+\beta+s-w/4 .
\]
Write \(Z=E(Q)\le I_m\) and \(r=1_{[s/(2m),1]}(Z)\).
Since \(\operatorname{Tr}_m Z\le\operatorname{rank}r+s/2\) and \(w\le s\), we have
\(\operatorname{rank}r>m-k+\beta\).
Thus \((p,r)\) is among the pairs defining \(\kappa\).

### Testing every coefficient

Write \(J_l:\mathbb C^l\to H^l\) for the vacuum embedding, so \(J_l^* Y J_l=E(Y)\) on the represented matrix algebra.
We use \(D_i\) also for the appropriate diagonal ampliations on \(H^n,H^m\).
For \(i>0\),
\[
        Q J_m A_i p J_n^* P'
                    =Q(T p D_i-D_i T p)P'.
\]
Here \(p\) commutes with the ampliations and the dual identity gives the vacuum factor.
The norm of the right side is at most \(2D\delta\), since \(\|Q T p\|\le\delta\) and (5) holds.
The norm of the left side equals
\[
                    \|Z^{1/2} A_i (p E(P')p)^{1/2}\|
\]
by polar decomposition of \(QJ_m\) and \(P'J_n p\).
Using (6) on \(p\) gives
\[
                  \|Z^{1/2} A_i p\|\le3 D\delta/\sqrt w .
\]
For \(i=0\) bound \(QJ_m A_0 p\) using \(Q T p J_n\).
In the other terms one has
\[
       Q(A_i p\otimes x_i)J_n
             =(I_m\otimes\rho(x_i)) Q J_m A_i p
\]
where \(\rho(x_i)\) is right multiplication by \(x_i\).
This is because the two multiplications agree on the vacuum and right multiplication commutes with \(Q\).
It follows that \(\|Z^{1/2}A_0p\|\le3D R\delta/\sqrt w\).
The same bound works for every \(i\).
Therefore
\[
           \|r A_i p\|\le
           3D R\sqrt{2m/s}\,\delta/\sqrt w
                 \le 3\sqrt{2m}\,D R a < \kappa
\]
for every \(i\), a contradiction.
This proves (1).

### Integration and the two inverse squares

The negative logarithmic integral is
\(\int_0^\infty \mu((0,e^{-v}])\,dv\).
Split the bound (1) at \(v=\gamma^{-1}\log b^{-1}\) to get the first estimate in (2).
The positive part is bounded by \(n\log B\).
By Tonelli the excess in the second estimate of (2) is
\[
          \int_0^\infty
            \mu((0,s])\,\frac{\epsilon^2}{s(s^2+\epsilon^2)}\,ds .
\]
Use the power bound on both sides of \(s=\epsilon\) and bound the denominator \(s^2+\epsilon^2\) by \(\epsilon^2\) from below on the first piece and \(s^2\) on the second.

For (3) the stated trace without \(\epsilon^2\) is the square of the ordinary Hilbert–Schmidt norm of the finite-rank operator
\[
             W^{1/2}J_m A_i J_n^* V^{1/2}
                   = W^{1/2}(T D_i-D_i T)V^{1/2} .
\]
The trace identity follows by cycling the rectangular factors through the two vacuum embeddings.
Each half inverse has norm at most \(1/\epsilon\), while \(\|W^{1/2}T\|,\|T V^{1/2}\|\le1\).
Thus the operator has norm at most \(2D/\epsilon\), and its rank is at most the ordinary rank of \(A_i\).
This proves (3).

## Current assessment

[Selected decision](#decision-reviewed-dual-power-estimate)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T06:49 |
| status | open |
| reason | Check the bound and its dependence on the dual norm across all singular and rectangular pencils. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Power tail above the algebraic kernel, determinant and regularization estimates and the uniform two-inverse trace bound for bounded duals. |
| argument | [Argument](#argument) | Finite-dimensional spectral gap selection, small loss restriction, the two vacuum compressions, right multiplication, trace integration and a Hilbert–Schmidt comparison. |
| dependency | [C883](Yin_C_A0883_v1.md#decision-reviewed-largest-tensor-rank) | Bounded duals imply the scalar coefficient rank formula. |
| support | [C637](Yin_C_A0637_v1.md#decision-reviewed-linearization-and-free-ito-drift) | The fourth term of the group interpolation motivates the partial trace expression. |

### Decision reviewed-dual-power-estimate

| Field | Value |
| --- | --- |
| date | 2026-12-20T06:53 |
| status | proved |
| reason | A gap in the ordered eigenvalues permits removal of a small part of the approximate kernel while retaining a lower bound on its partial trace. The two compressed commutator estimates then contradict the finite coefficient minimum. The same dual gives a direct Hilbert–Schmidt bound for the inverse product. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Power tail above the algebraic kernel, determinant and regularization estimates and the uniform two-inverse trace bound for bounded duals. |
| argument | [Argument](#argument) | Finite-dimensional spectral gap selection, small loss restriction, the two vacuum compressions, right multiplication, trace integration and a Hilbert–Schmidt comparison. |
| dependency | [C883](Yin_C_A0883_v1.md#decision-reviewed-largest-tensor-rank) | Bounded duals imply the scalar coefficient rank formula. |
| support | [C637](Yin_C_A0637_v1.md#decision-reviewed-linearization-and-free-ito-drift) | The fourth term of the group interpolation motivates the partial trace expression. |
| review | [R841](../audits/reviews/Yin_R_A0841_v1.md#finding) | Independent check of every constant and exponent, restriction with the zero atom retained, both vacuum factors, the constant term, trace integrals and the two-inverse estimate. |

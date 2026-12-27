---
author: Yin
---

# A polynomial lower bound for the gain from one scalar observation

<a id="statement"></a>
## Norms on products at a growing number of levels

For the [singular evaluation problem](../tasks/Yin_T_F0012_v4.md#axis-b-operators) use [the input and terminal products](Yin_C_F0706_v1.md#lists) for one site class.
We give an estimate when the dimension of their spans can grow.
It furnishes [the test on real subspaces (3)](Yin_C_F0733_v1.md#statement) without lower bounds for the nonzero minors in a list of products.

Take complex square matrices \(N_0,N_1,\ldots,N_g\) of the same size, with \(g\) fixed.
Take real \(r\)-square matrices \(U_j\) with \(r\) fixed such that
\[
        \mathcal A=N_0\otimes I_r+\sum_{j=1}^g N_j\otimes U_j
\]
is invertible.
Use a common fixed upper bound on the operator norms of the \(N_j\), including \(N_0\), the \(U_j\) and \(\mathcal A^{-1}\).
Write \(F_{ab}\) for the blocks of the inverse at the auxiliary coordinates.
Let
\[
       T_{abj}=F_{ab}N_j\quad (j>0),\qquad
       \mathscr R=\operatorname{span}_{\mathbb C}\{T_w\},\qquad
       \mathscr T=\sum_{a,b}\mathscr R F_{ab},
\]
where \(T_w\) is the product along a word in the triples \(a,b,j\), including the empty word with product \(I\).
Pad by [a separate identity coordinate](Yin_C_F0726_v1.md#orders) from the outset.
This means adjoining a scalar channel with drift one and noises zero, using zero input and force there in physical evaluations.
Thus every positive-length product vanishes on that scalar channel.
Assume this padding in the definitions, increasing the fixed bound to include one.

Use the complex-linear dual spaces \(V=\mathscr R^*,\ H=\mathscr T^*\).
For a sufficiently small fixed \(\omega>0\) depending only on the bounds, give them the Hilbert norms
\[
 \|y\|_V^2=\sum_w\omega^{2|w|}|y(T_w)|^2,\qquad
 \|z\|_H^2=\sum_{w,a,b}\omega^{2|w|}|z(T_w F_{ab})|^2.                 \tag{1}
\]
Put
\[
 \begin{split}
      (Dy)(P)&=y(PN_0),&\qquad
      (B_j y)(P)&=y(PN_j) \quad(P\in\mathscr T,\ j>0),\\
      (G_{ab}z)(L)&=z(LF_{ab}) \quad(L\in\mathscr R),&
          b_0y&=y(I).
 \end{split}
\]
In particular the input observation is a single complex scalar.
Then the maps are well-defined and uniformly bounded in (1), \(b_0\) has a right inverse of norm one, and
\[
     \mathcal D=D\otimes I_r+\sum_{j=1}^g B_j\otimes U_j:
                            V^r\longrightarrow H^r
\]
is invertible with uniformly bounded inverse \((G_{ab})\).
In particular \(p=\dim_{\mathbb C}V=\dim_{\mathbb C}H\).

Regard \(V,H\) now as real Hilbert spaces, with real parts of their inner products.
For every nonzero **real** subspace \(E\subseteq\ker b_0\) of real dimension \(k\), take a real isometry \(U_E\) onto \(E\).
Then
\[
             s_{k+1}\big([D U_E,\ B_1 U_E,\ldots,B_g U_E]\big)
                                \ge c(1+p)^{-3} .                      \tag{2}
\]
Here \(c>0\) depends only on the fixed data bounds and \(g,r,\omega\).
There is no lower bound on the angle between two distinct physical products in the original matrix coordinates.
When the tuple has \(h\) diagonal summands of bounded orders, \(p=O(h)\), even with arbitrary identical repetitions of that whole list.

<a id="argument"></a>
<a id="actions"></a>
## Right multiplication and loss of squared norm

Write \(m_*=g r^2\) and fix \(M\ge1\) bounding the norms of the \(T_{abj}\).
Choose \(0<\omega<1\) with \(m_*\omega^2 M^2\le1/4\).
The series (1) converge by the geometric bound and are positive definite by the spanning definitions.
Each norm is given by the inner product obtained from the indicated weighted coordinates.
The empty coordinate has norm at most one as a functional.
Evaluation on the padded scalar block has norm one in \(V\) and value one at \(I\), proving the claim about \(b_0\).

For every \(a,b\),
\[
                  F_{ab}N_0=\delta_{ab}I-
                            \sum_{j,c}(U_j)_{cb}F_{ac}N_j .             \tag{3}
\]
This follows from \(\mathcal A^{-1}\mathcal A=I\).
It shows \(P N_0\in\mathscr R\) for \(P\in\mathscr T\), and the same inclusion for \(N_j\) is immediate.
Each \(G_{ab}\) has norm at most one by (1).
Moreover
\[
           \omega^2\sum_j \|B_j y\|_H^2
                       =\|y\|_V^2-|b_0 y|^2                           \tag{4}
\]
by splitting off the last symbol of each nonempty word.
Thus the noise maps are uniformly bounded, and (3) and (1) give a fixed bound on \(D\) by the triangle inequality.
Using \(\mathcal A_{ab}\) for the corresponding blocks of \(\mathcal A\), the maps on a single block of the amplified equation are \(y\mapsto (P\mapsto y(P\mathcal A_{ab}))\).
Composing in the two orders with the \(G_{ab}\) gives evaluation on
\[
              \sum_c L F_{ac}\mathcal A_{cb}=\delta_{ab}L,\qquad
              \sum_c P\mathcal A_{ac} F_{cb}=\delta_{ab}P .
\]
This proves the inverse assertion and the dimension equality.
The dimension bound for a direct sum follows since its products are block diagonal, with repeated blocks still equal.

For a symbol \(\lambda=(a,b,j)\) set \(K_\lambda=\omega G_{ab} B_j\) on \(V\).
Thus \((K_\lambda y)(L)=\omega y(LT_{abj})\).
Equation (4) becomes
\[
                  \sum_\lambda\|K_\lambda y\|_V^2
                               =\|y\|_V^2-|b_0y|^2 .                  \tag{5}
\]
Here and below adjoints are for (1) unless another norm is specified.

<a id="powers"></a>
## Observation in quadratically many steps

On complex operators on \(V\) take the linear map
\[
                      \mathcal L(A)=\sum_\lambda K_\lambda^* A K_\lambda .
\]
It has norm at most one in the operator norm on its arguments by Cauchy–Schwarz and (5).
Its spectral radius is at most \(1/4\).
To check this, give \(\mathscr R\) temporarily the matrix Frobenius norm and \(V\) its dual norm.
Right multiplication by \(T_{abj}\) has norm at most \(M\) there, so \(K_\lambda\) has norm at most \(\omega M\) in the temporary dual norm.
Compute the map on sesquilinear forms by sending a form \(A(x,y)\) to \(\sum_\lambda A(K_\lambda x,K_\lambda y)\).
Its norm using that temporary Hilbert structure is at most \(m_*\omega^2 M^2\).
The operator description above uses the identification of the same forms with operators by (1), so the linear maps are similar and have the same eigenvalues.
The norm of the identifying change of basis is immaterial.

In particular there is an absolute integer \(C_*\) with
\[
                   \|\mathcal L^{q}(I)\|\le1/2,\qquad
                          q=C_* p^2 .                                  \tag{6}
\]
Indeed let \(a=p^2\), \(P(z)=\det(I-z\mathcal L)\).
The sum of absolute coefficients of \(P\) is at most \((5/4)^a\), and \(|P(z)|\ge 2^{-a}\) for \(|z|=2\).
By the adjugate formula \(P(z)(I-z\mathcal L)^{-1}\) is an operator polynomial of degree at most \(a-1\).
Each coefficient has norm at most \((5/4)^a\) by the power series at zero and the norm bound on \(\mathcal L\).
Thus on the circle the inverse has norm at most \(5^a\).
It is analytic on a neighborhood of the closed disk, so the Cauchy coefficient bound gives (6), for instance with \(C_*=5\).

<a id="subspaces"></a>
## Almost invariant real subspaces

Let \(\delta\) be the singular value on the left of (2).
There is a real subspace \(J\subseteq H\) of dimension \(k\) such that
\[
           \|P_{J^\perp}D|_E\|,\ \|P_{J^\perp}B_j|_E\|\le\delta .
\]
Indeed take the first \(k\) left singular vectors, extending inside \(H\) if necessary.
Since the \(U_j\) are real, the component of \(\mathcal D(E^r)\) perpendicular to \(J^r\) on unit inputs has norm at most \(C\delta\).
The inverse bound gives a constant \(c_0>0\) bounding the least stretch of \(\mathcal D\) from below.
When \(C\delta\le c_0/2\), the map \(P_{J^r}\mathcal D|_{E^r}\) is onto \(J^r\) with inverse norm at most \(2/c_0\) by equal real dimensions.
For \(z\in J^r\) take this preimage \(x\).
Then
\[
       \|\mathcal D^{-1}z-x\|
                   \le \|\mathcal D^{-1}\|\,\|z-\mathcal D x\|
                   \le C'\delta\|z\|.
\]
Apply this to \(P_J B_j y\) inserted in one auxiliary coordinate for \(y\in E\), and use the inverse norm bound on the component off \(J\).
Reading each output block gives
\[
                   \|P_{E^\perp}K_\lambda|_E\|\le C''\delta .          \tag{7}
\]
For \(C\delta>c_0/2\) the desired conclusion already holds by decreasing the final constant.

Start at any unit \(y\in E\) and for each word form \(y_\emptyset=y,\ y_{w\lambda}=K_\lambda y_w\).
At step \(j\) put
\[
     A_j=\sum_{|w|=j}\|y_w\|^2,\qquad
                   R_j^2=\sum_{|w|=j}\|P_{E^\perp}y_w\|^2 .
\]
By (5), \(A_j\le1\) and
\[
          A_j-A_{j+1}=\sum_{|w|=j}|b_0 y_w|^2\le R_j^2
\]
since \(b_0\) annihilates \(E\).
Split each \(y_w\) by the real orthogonal projection onto \(E\).
By (7) the projected parts give an off-space norm at the next step at most \(C''\sqrt{m_*}\delta\) in the direct sum.
The remaining parts cost at most \(R_j\) by (5).
Thus \(R_j\le C''\sqrt{m_*}\,j\delta\), using \(R_0=0\).
On the other hand
\[
           A_q=\langle y,\mathcal L^q(I)y\rangle\le1/2
\]
by (6).
Summing the losses gives \(1/2\le C'''q^3\delta^2\), proving (2).
The argument uses the complex operator powers for the total squared norms and real projections for the near invariance.
In particular it allows subspaces which are not invariant under multiplication by \({\rm i}\).

## Current assessment

[Selected decision](#decision-word-metric-reviewed)

## Assessment history

### Decision word-metric-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T10:52 |
| status | open |
| reason | The proposed estimate uses an exact squared norm loss at each word length, a resolvent bound on the space of forms and the real amplified inverse on a subspace of the observation kernel. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Polynomial lower bound](#statement) | Uniform weighted product norms and quantitative increase of the output dimension on the kernel of one observed scalar. |
| argument | [Normalized actions](#argument) | Inverse substitution, contraction on products, decay of powers and a contradiction for nearly invariant real subspaces. |
| support | [Iteration length](#powers) | Polynomial bound for the observation length independent of the condition number in physical coordinates. |
| support | [Real dimensions](#subspaces) | Amplified inverse on real subspaces and accumulation of the squared norm losses. |
| support | [singular evaluation problem](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Context for the matrix pencils. |
| dependency | [the input and terminal products](Yin_C_F0706_v1.md#lists) | Right multiplication convention for normalized products and terminal blocks. |
| support | [the test on real subspaces (3)](Yin_C_F0733_v1.md#statement) | Application and notation for the singular value test, established here by a deterministic argument. |
| dependency | [a separate identity coordinate](Yin_C_F0726_v1.md#orders) | Padding by the scalar drift with zero noise. |

### Decision word-metric-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T10:58 |
| status | proved |
| reason | The independent review verifies the dual maps and inverse, the spectral radius on forms irrespective of changes of norm, the bound on the number of powers and the three-power dimension loss for every real subspace. The real auxiliary coefficients are needed in the subspace argument. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Polynomial lower bound](#statement) | Uniform weighted product norms and quantitative increase of the output dimension on the kernel of one observed scalar. |
| argument | [Normalized actions](#argument) | Inverse substitution, contraction on products, decay of powers and a contradiction for nearly invariant real subspaces. |
| support | [Iteration length](#powers) | Polynomial bound for the observation length independent of the condition number in physical coordinates. |
| support | [Real dimensions](#subspaces) | Amplified inverse on real subspaces and accumulation of the squared norm losses. |
| support | [singular evaluation problem](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Context for the matrix pencils. |
| dependency | [the input and terminal products](Yin_C_F0706_v1.md#lists) | Right multiplication convention for normalized products and terminal blocks. |
| support | [the test on real subspaces (3)](Yin_C_F0733_v1.md#statement) | Application and notation for the singular value test, established here by a deterministic argument. |
| dependency | [a separate identity coordinate](Yin_C_F0726_v1.md#orders) | Padding by the scalar drift with zero noise. |
| review | [Independent review](../audits/reviews/Yin_R_F0738_v1.md#finding) | Independent review of the squared norm identity and quantitative real dimension gain for the weighted product spaces. |

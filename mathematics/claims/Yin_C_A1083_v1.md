---
author: Yin
---

# Limits of operator graphs at successive powers of a central parameter

On 21 December 2026 UTC a delegated researcher for Yin studied the critical scales between the intervals of [C1080](Yin_C_A1080_v1.md#statement) for [A0003](../tasks/Yin_T_A0003_v3.md#contract) and [A0009](../tasks/Yin_T_A0009_v2.md#contract).
The researcher and the main agent independently proposed using lifts from both sides of the matrix at higher orders.
At the first scale a variational argument works without any hypothesis on rational relations.
Applied to a bordered matrix, it differentiates a rational expression that vanishes at one character, even when the inverse used in the expression is unbounded.

## Statement

Take a finitely generated discrete group \(G\) and a central element \(h\) of infinite order.
As in [C1080](Yin_C_A1080_v1.md#statement), use the fibers on \(\mathcal H=\ell^2(G/\langle h\rangle)\) where \(h\) acts by \(e^{it}\).
Write \(M_t\) for the fiber von Neumann algebra, \(U_t=L^0(M_t)\) for its affiliated algebra, and \(\mathrm t_t\) for the trace at the identity vector, summed on matrix diagonals.
Use the same section at all characters.
At a fixed \(a\), write \(\theta=t-a\) in a local angular coordinate, \(d=|\theta|\) and take limits through \(t\ne a\).
Put \(X_t=\lambda_t(X)\) for \(X\in M_{m,n}(\mathbb CG)\).

Write \(\mathcal G(T)\) for the orthogonal projection onto the graph of a closed densely defined operator \(T\).
For orthogonal projections \(P,Q\) over \(M_a\) on the input and output spaces respectively, and an affiliated matrix \(B=QBP\) over \(U_a\), define \(\mathcal G(P,Q,B)\) to project onto
\[
  \{(x,Bx+z):x\in P\mathcal H^n\cap\operatorname{dom}B,\quad
                        z\in(1-Q)\mathcal H^m\}.
\]
Thus the vertical subspace is retained even when the limiting operator has a smaller domain space.
The upper left block is \(P(1+B^*B)^{-1}P\).
All sums and products of affiliated matrices below use affiliated closures.

### First order without algebraic hypotheses

Suppose \(h\) undistorted, meaning \(|j|\le C|h^j|\) for the word metric, and take the section of [C1080](Yin_C_A1080_v1.md#the-circle-and-the-first-variation) giving norm differentiability.
Let
\[
        P=\pi_{\ker X_a},\qquad Q=\pi_{\ker X_a^*},\qquad
        B=Q\dot X_aP .
\]
Then \(B\) is a bounded matrix over \(M_a\), and in the strong operator topology
\[
            \mathcal G(X_t/\theta)\longrightarrow
                           \mathcal G(P,Q,B).                       \tag{1}
\]
The graph convergence itself holds for any norm differentiable family of bounded operators between fixed Hilbert spaces, with the same definitions of \(P,Q,B\).

### All orders under the local algebraic hypotheses

Let \(A_a=\mathbb CG/(h-e^{ia})\), \(D_a\) its division closure in \(U_a\), and \(K_a\) the kernel of the map onto \(D_a\) from the universal localization of \(A_a\) at all square matrices invertible over \(U_a\).
Assume as in [C1080](Yin_C_A1080_v1.md#higher-orders) that every rectangular matrix over \(D_a\) has an inner inverse there, and either \(K_a=0\) or \(h\) is undistorted and \(K_a^2=K_a\).

For every integer \(k\ge1\) there are orthogonal projections \(P_k,Q_k\) and a possibly unbounded matrix \(B_k=Q_k B_k P_k\), all over \(D_a\), such that
\[
            \mathcal G(X_t/\theta^k)\longrightarrow
                            \mathcal G(P_k,Q_k,B_k)
                       \quad\text{strongly}.                       \tag{2}
\]
They are uniquely determined and can be found by [two finite recursions](#two-lifts-and-the-limiting-graph) over a universal localization.
We have
\[
 \begin{aligned}
 P_1&=\pi_{\ker X_a}, & Q_1&=\pi_{\ker X_a^*},\\
 P_{k+1}&=P_k-\operatorname{rp}(B_k),
 &Q_{k+1}&=Q_k-\operatorname{lp}(B_k),
 \end{aligned}                                                      \tag{3}
\]
where \(\operatorname{rp},\operatorname{lp}\) denote the initial and range supports.
In the undistorted case \(B_1=Q_1\dot X_aP_1\) for the differentiable section.

### Spectral data and the kernel projection

Use \(P_k,Q_k,B_k\) also for the data of (1) at \(k=1\) when only the first order assumptions hold.
For every \(\lambda>0\) the observation of [C1074](Yin_C_A1074_v1.md#spectral-measures-and-inverse-operations) satisfies
\[
 \lim_{t\rightarrow a}\left(n-W_t(I,\lambda^{-2}d^{-2k}X^*X)\right)
           =\mathrm t_a\!\left(P_k(1+\lambda^{-2} B_k^*B_k)^{-1}P_k\right).
                                                                    \tag{4}
\]
On the compact interval \([0,\infty]\) the spectral measures of \(|X_t|/d^k\) converge weakly to
\[
       \sigma_k+(n-\mathrm t_a(P_k))\delta_\infty,\qquad
       \sigma_k(E)=\mathrm t_a\!\left(P_k\mathbf1_E(|B_k|)P_k\right).                  \tag{5}
\]
In particular the absolute value distributions alone determine the rank lost at each order and the full distribution of its positive singular values.
The mass on \((0,\infty)\) in (5) equals \(\operatorname{rk}_a B_k\), with no contribution from the vertical part or the kernel.
Under the local algebraic hypotheses this mass is \(m_{k-1}(a)-m_k(a)\) in [C1080, (3)](Yin_C_A1080_v1.md#higher-orders).
Moreover
\[
       \mathbf1_{[0,s(t)]}(|X_t|)\longrightarrow P_{k+1}
       \quad\text{strongly if}\quad d^{k+1}=o(s(t)),\quad s(t)=o(d^k).
                                                                    \tag{6}
\]

Here is a test of a local hypothesis in the undistorted case.
If \(Q\dot X_aP\) has an entry outside \(D_a\), the two local algebraic hypotheses cannot hold together.
In particular, when \(D_a\) equals the \(*\)-regular closure of \(A_a\), this proves \(K_a^2\ne K_a\).
If \(D_a\) is a division ring, a nonintegral mass in \((0,\infty)\) at the first scale already proves \(K_a^2\ne K_a\).

For a second application assume the local algebraic hypotheses and
\[
       \liminf_{s\downarrow0} b_X(s)/s^\alpha<\infty
       \quad\text{for some }\alpha>0,
\]
where \(b_X(s)\) is the group trace of \(\mathbf1_{(0,s]}(|X|)\).
Then \(B_j=0\) for every \(j>k\) whenever \(k\ge1\) and \(k\alpha\ge1\).
Along any sequence \(t\rightarrow a\) on which the nullities of \(X_t\) tend to their punctured upper limit \(f(a)\), the actual kernel projections converge strongly to \(P_{k+1}\) over \(D_a\).
In particular this describes the limiting kernels away from exceptional characters when the nullity is almost everywhere constant.
It asserts rationality of the limiting projection in that fiber.

### A derivative of vanishing rational expressions

Let \(S\) be the universal localization of \(\mathbb CG\) at all square matrices invertible over \(U_a\) at \(a\), with evaluation \(\rho:S\rightarrow D_a\) and \(I=\ker\rho\).
The central parameter
\[
         u=(h-e^{ia})/(ie^{ia})
\]
has \(u_t=\theta+O(d^2)\).
Use representatives \(V_t\) of matrices over \(S\) obtained by relative inverses in the fibers, as in [C1080](Yin_C_A1080_v1.md#estimates-for-nearby-rational-evaluations).
Changing a representative costs rank tending to zero.

Assume only undistortion and the differentiable section.
There is a \(D_a\)-bimodule map
\[
     \partial:I/I^2\longrightarrow U_a,\qquad \partial u=1,
\]
applied entrywise to matrices, such that for every \(V\) over \(I\)
\[
                     \mathcal G(V_t/\theta)
                          \longrightarrow\mathcal G(\partial V)
                               \quad\text{strongly}.                 \tag{7}
\]
For \(V=L H^{-1}C\) over \(S\) with one group-ring pivot \(H\), form
\[
  X=\begin{pmatrix}H&C\\L&0\end{pmatrix},\qquad
  \alpha=\binom{-H_a^{-1}C_a}{1_n},\qquad
  \beta=\binom{-(H_a^*)^{-1}L_a^*}{1_m},
\]
where \(V\) has \(m\) rows and \(n\) columns.
With \(P,Q,B\) from (1) for this \(X\),
\[
                             \partial V=-\beta^* B\alpha .           \tag{8}
\]
In particular
\[
    \partial V=0 \quad\Longleftrightarrow\quad
                   V_t=o_{\mathrm{meas}}(d)
              \quad\Longleftrightarrow\quad B=0.                    \tag{9}
\]
Here and below the notation in measure refers to the separate fiber traces.
If \(K_a^2=K_a\), the map \(\partial\) has image \(D_a\) and is injective.
No regularity of \(D_a\) is needed for this implication.

For an individual \(V\) with \(\partial V=0\), the following sufficient condition gives the stronger bound \(V_t=O_{\mathrm{meas}}(d^2)\).
For every \(\epsilon>0\) suppose there are square matrices \(A,C'\) over \(S\) of the output and input sizes such that
\[
        A V C'\ \text{is over } I^2,\qquad
        \operatorname{rk}_a\rho(A)>m-\epsilon,\qquad
        \operatorname{rk}_a\rho(C')>n-\epsilon .                    \tag{10}
\]
Thus one can test the kernel of the derivative by multiplication in \(I/I^2\) on arbitrarily large parts in rank.
The vanishing of the derivative alone does not give a rate in the argument below.

## Argument

### The variational limit

Let \(A=X_a\), \(Y=\dot X_a\), and first work just with Hilbert spaces.
Project a fixed \((\xi,\eta)\) onto the graph of \(X_t/\theta\), writing the result as \((x_t,y_t)\).
These vectors are bounded.
Any weak subsequential limit \((x,y)\) satisfies
\[
           Ax=0,\qquad Qy=QYx,
\]
by \(X_tx_t=\theta y_t\) and \(QX_t/\theta=QY+o(1)\).
Conversely, for any pair satisfying these equations, \(y-Yx\in\overline{\operatorname{im}A}\).
Given \(\epsilon>0\), take \(w\) with \(\|Aw-(y-Yx)\|<\epsilon\).
The graph pairs with inputs \(x+\theta w\) converge to \((x,Yx+Aw)\), within \(\epsilon\) of the desired pair.
Consequently the upper limit of the distances to the varying graphs is at most the distance to the asserted limiting subspace.
Weak lower semicontinuity gives the reverse inequality along each weakly convergent subsequence and forces its limit to be the unique nearest point.
The distances converge, so weak convergence of the projections on this vector is strong convergence.
This proves (1).
In the group setting [C1080](Yin_C_A1080_v1.md#the-circle-and-the-first-variation) shows that the compressed derivative intertwines the right translations, giving its membership in the fiber algebra.

### Passing between measure and strong convergence

For affiliated matrices \(T_t\) over \(U_t\), write \(T_t\leadsto T\) for the following approximation property, with \(T_a=T\in M_{m,n}(U_a)\).
For every \(\epsilon>0\) there is a family \(F_t\) over \(M_t\) uniformly bounded near \(a\), including at \(a\), such that
\[
  F_t\longrightarrow F_a,\quad F_t^*\longrightarrow F_a^*
       \quad\text{strongly},\qquad
  \mathrm t_t\big(\mathbf1_{(\epsilon,\infty)}(|T_t-F_t|)\big)<\epsilon
                                                                    \tag{11}
\]
throughout a sufficiently small neighborhood including \(a\).
The following details justify calculations even when the various \(M_t\) have no joint trace.

Writing \(N_T(s)\) for the trace of the singular tail above \(s\) at one character, the bounds
\[
      N_{V+W}(r+s)\le N_V(r)+N_W(s),\qquad
      N_{VW}(rs)\le N_V(r)+N_W(s)
\]
follow by truncating each factor at the indicated threshold and discarding errors of rank at most the sum, as in [C1080](Yin_C_A1080_v1.md#estimates-for-nearby-rational-evaluations).
Positive singular counts agree for adjoints.
Any family with (11) is bounded in measure, meaning that its tail above some sufficiently large threshold is arbitrarily small near \(a\).
The same bound with a slightly increased threshold holds uniformly for sufficiently accurate approximants.
The inequalities therefore show that \(\leadsto\) respects sums, products and adjoints.
For the product, expand the error as the error in one factor times the other factor, plus the first approximant times the second error.
First bound the tails of the factors bounded in measure and then take the approximation thresholds small enough.
Convergence to zero for \(\leadsto\) is exactly convergence to zero in measure.
For the forward implication the approximants have singular measures converging to those at \(a\), by their uniform bounds and strong convergence of every moment on the fixed trace vectors.
Thus at threshold \(2\epsilon\) their upper limiting tail is at most the tail above \(\epsilon\) at \(a\).
The converse uses zero approximants.

For a closed densely defined affiliated limit \(T\) we have the equivalence
\[
          T_t\leadsto T
         \quad\Longleftrightarrow\quad
          \mathcal G(T_t)\longrightarrow\mathcal G(T)
                              \quad\text{strongly}.                 \tag{12}
\]
For the forward direction use the selfadjoint matrix
\[
       J(T)=\begin{pmatrix}0&T^*\\T&0\end{pmatrix}.
\]
The graph projection has diagonal blocks \((1+T^*T)^{-1}\) and \(1-(1+TT^*)^{-1}\) and lower left block \(T(1+T^*T)^{-1}\).
These are obtained from the real and imaginary parts of \((J(T)+i)^{-1}\) and the identity.
By the resolvent identity the difference from the resolvent for an approximant is the difference of the two \(J\)'s up to sign, multiplied on either side by contractions.
Thus the graph projections of the approximants approximate those of \(T_t\) in measure uniformly near and at \(a\).
They converge strongly for each fixed choice of approximants, by bounded continuous functional calculus on a common compact interval.
All these graph projections have norm at most one.
For uniformly bounded differences, smallness in measure gives smallness in trace square norm by splitting at the tail threshold.
At each \(t\), **every** group basis vector in a fixed coordinate gives the same state on \(M_t\) as the identity vector, by the commuting right translations.
Thus the trace square norm bounds the error on each basis vector.
This proves strong convergence and also uniqueness of the limit in (11).

Conversely write \(C_t,D_t'\) for the upper left and lower left blocks of the graph projection.
They converge strongly with their adjoints.
The positive contraction \(C_a\) is injective, so by moment convergence the masses of \([0,\epsilon]\) for \(C_t\) are arbitrarily small for small \(\epsilon\) and \(t\) close enough to \(a\).
Cutting the inverse continuously below such a threshold gives \(C_t^{-1}\leadsto C_a^{-1}\).
Now \(T_t=D_t'C_t^{-1}\) proves the converse.
In particular for uniformly bounded \(T_t,T\), (11) is equivalent to strong convergence of operators and adjoints, since the inverses of \(C_t\) are then uniformly bounded.

For every matrix \(V\) over \(S\) we have
\[
                                V_t\leadsto \rho(V).                \tag{13}
\]
Indeed group-ring matrices and their adjoints converge strongly by their action on basis vectors and uniform bounds.
For each inverse pivot use the continuous cutoff of its relative inverse near zero, since the pivot is full at \(a\).
The rank discarded is arbitrarily small near and at \(a\) by the same spectral argument.
This proves (13) for all finite expressions.
In particular differences of rank tending to zero do not affect (11).

### Two lifts and the limiting graph

Use \(u\) from the statement, with \(u^*=e^{ia}h^{-1}u\).
The localization is closed under adjoints by the inverse presentation.
For \(N=k+1\) use [C1080, (8) and (9)](Yin_C_A1080_v1.md#the-algebra-at-one-character), unchanged by scalar normalization of the central difference.
We have
\[
    I^j=u^jS+I^N\quad(0\le j<N),\qquad
    V_t=O_{\mathrm{meas}}(d^j)\quad(V\text{ over }I^j).
                                                                    \tag{14}
\]
The second expression means boundedness in measure after division by \(d^j\).
Start with \(p^{(0)}=1_n,\ X^{(0)}=X\).
For \(0\le j<k\) lift an inner inverse of \(\rho(X^{(j)})\) to \(Y_j\) over \(S\) and put
\[
 \begin{aligned}
 p^{(j+1)}&=p^{(j)}(1_n-Y_j X^{(j)}),\\
 Xp^{(j+1)}&=u^j(1_m-X^{(j)}Y_j)X^{(j)}
                       =u^{j+1}X^{(j+1)}\pmod{I^N}.
 \end{aligned}
\]
The choices of \(X^{(j+1)}\) exist by (14).
Apply the same procedure to \(X^*\) and take adjoints, absorbing the central unit in \(u^*\).
With \(p=p^{(k)}\), \(V=X^{(k)}\) and the corresponding left factors \(q,W\), this gives
\[
                  Xp=u^k V,\qquad qX=u^k W
                                  \pmod{I^{k+1}}.                  \tag{15}
\]
Write \(p_0,q_0,V_0,W_0\) for their images under \(\rho\).
Both \(p_0,q_0\) are idempotents.
Indeed the proof of [C1080, (11) and (12)](Yin_C_A1080_v1.md#extracting-the-idempotent-and-the-scale) applies through step \(k-1\) after reducing the congruences modulo \(I^k\).
Comparing the two products for \(qXp\), dividing by \(u_t^k\) and applying (13) and (14) gives
\[
                         q_0 V_0=W_0 p_0.                          \tag{16}
\]
Define
\[
              P_k=\operatorname{lp}(p_0),\qquad
              Q_k=\operatorname{rp}(q_0),\qquad
              B_k=Q_k V_0 P_k.                                     \tag{17}
\]
These matrices are over \(D_a\).
For an affiliated idempotent \(e\) the positive elements \(ee^*\) and \((1-e)^*(1-e)\) have complementary supports because \(\operatorname{im}e=\ker(1-e)\) over \(U_a\).
Multiplying the first by the inverse of their sum gives \(\operatorname{lp}(e)\).
All inversions of full matrices over \(D_a\) stay over \(D_a\) by the successive Gram block argument of [C131](Yin_C_A0131_v2.md#linear-pencils-for-scalar-rational-operations).
For affiliated entries, the Gram blocks are full by injectivity of the corresponding column maps over \(U_a\) and properness of the matrix involution, so the same elimination works.
This also gives the entries of the graph projections over \(D_a\).

Write \(\Gamma_t=\mathcal G(X_t/\theta^k)\).
In the next calculation an expression with subscript \(t\) for an element of \(D_a\) means a representative of any chosen lift to \(S\).
Two lifts differ by an element over \(I\) and hence by \(o_{\mathrm{meas}}(1)\) on evaluation.
From (15) we obtain
\[
  (1-\Gamma_t)\binom{p_t}{V_t}=o_{\mathrm{meas}}(1),\qquad
        \Gamma_t\binom{-W_t^*}{q_t^*}=o_{\mathrm{meas}}(1),         \tag{18}
\]
since \(u_t^k/\theta^k\rightarrow1\) and the divided remainders tend to zero in measure.
Here the second equation uses the graph complement of the bounded matrix \(X_t/\theta^k\).

Write the block rows of \(\Gamma_t\) as \(x_t,y_t\), so \(X_t x_t=\theta^k y_t\).
For \(0\le j<k\) one has
\[
                    (X^{(j)})_t x_t=O_{\mathrm{meas}}(d^{k-j}).
\]
This follows from the displayed identity at \(j=0\) and the recursion after multiplying by \(x_t\) and dividing by \(u_t^{j+1}\) at each step.
The remainders before each division are \(O_{\mathrm{meas}}(d^{k+1})\).
Telescoping \(p^{(j)}-p^{(j+1)}\) gives \((1-p_t)x_t=o_{\mathrm{meas}}(1)\).
Since \(P_kp_0=p_0\), also \((1-(P_k)_t)x_t=o_{\mathrm{meas}}(1)\).
The bottom block row of \(1-\Gamma_t\) satisfies the corresponding estimate with \(1-(Q_k)_t\), by the adjoint recursion.
Taking adjoints gives
\[
       \Gamma_t\binom{1-(P_k)_t}{0}=o_{\mathrm{meas}}(1),\qquad
       (1-\Gamma_t)\binom{0}{1-(Q_k)_t}=o_{\mathrm{meas}}(1).        \tag{19}
\]

Put \(P=P_k,\ Q=Q_k,\ B=B_k\) for this paragraph.
Since \(p_0P=P,\ q_0^*Q=Q\), (16) gives \(PW_0^*Q=PV_0^*Q=B^*\).
Thus the following identities hold over \(D_a\).
\[
 \begin{aligned}
       \binom{P}{B}
             &=\binom{p_0}{V_0}P-\binom0{1-Q}V_0P,\\
       \binom{-B^*}{Q}
             &=\binom{-W_0^*}{q_0^*}Q+\binom{1-P}0 W_0^*Q .
 \end{aligned}
\]
The first column matrix together with \(\binom0{1-Q}\) generates the image of \(\Gamma=\mathcal G(P,Q,B)\) over \(D_a\).
The second together with \(\binom{1-P}0\) generates the image of \(1-\Gamma\).
Indeed the graph block formulas use the factors \((1+B^*B)^{-1}\) and \((1+BB^*)^{-1}\) over \(D_a\).
For any lift \(R\) of \(\Gamma\), lift these identities and apply (18) and (19).
All evaluated coefficients are bounded in measure.
This gives
\[
           (1-\Gamma_t)R_t=o_{\mathrm{meas}}(1),\qquad
               \Gamma_t(1-R_t)=o_{\mathrm{meas}}(1).
\]
Subtracting gives \(\Gamma_t-R_t=o_{\mathrm{meas}}(1)\).
By (13) and boundedness of the projections, \(\Gamma_t\) converges strongly to \(\Gamma\).
This proves (2).
The closed horizontal domain space and the orthogonal complement of the vertical subspace determine \(P,Q\), and projecting the second coordinate to \(Q\) determines the closed operator \(B\) on \(P\).
Its zero extension to \(1-P\) is unique.

### Recovering the critical spectra and the limiting kernels

The top left blocks in (1) and (2) give strong convergence of the contractions
\((1+d^{-2k}X_t^*X_t)^{-1}\).
The map \(r\mapsto(1+r^2)^{-1}\) carries \([0,\infty]\) homeomorphically to \([0,1]\).
Thus for every continuous \(g\) on \([0,\infty]\),
\[
        g(|X_t|/d^k)\longrightarrow
           P_k g(|B_k|)P_k+g(\infty)(1-P_k)
                    \quad\text{strongly}.
\]
Testing the fixed trace vectors proves (5), and \(g(r)=(1+r^2/\lambda^2)^{-1}\) gives (4) by [C1074, (4)](Yin_C_A1074_v1.md#spectral-measures-and-inverse-operations).
At each finite positive continuity point of the limiting measure the corresponding spectral projections for \([0,r]\) converge strongly, by approximation on both sides by continuous functions and faithfulness of the trace at \(a\).

Under the local algebraic hypotheses the first recursion gives \(P_1=\pi_{\ker X_a}\) and \(Q_1=\pi_{\ker X_a^*}\).
The idempotent ranks of [C1080](Yin_C_A1080_v1.md#extracting-the-idempotent-and-the-scale) give \(\mathrm t_a(P_{k+1})=m_k(a)\).
The mass of (5) at zero is also \(m_k(a)\).
Indeed choose continuity points \(\delta_i\downarrow0\) and then \(t_i\rightarrow a\) with \(0<d_i=|t_i-a|<\delta_i^2\) such that the traces of the spectral projections below or at \(\delta_i d_i^k\) are within \(1/i\) of the limiting masses of \([0,\delta_i]\).
These thresholds are between the scales of [C1080, (3)](Yin_C_A1080_v1.md#higher-orders), giving the assertion.

For \(s(t)\) in (6), sandwich the spectral projection between those with thresholds \(L d^{k+1}\) and \(\delta d^k\) at continuity points of the respective limits.
Let \(L\) increase to infinity and \(\delta\) decrease to zero.
Every weak subsequential limit lies between \(P_{k+1}\) and \(P_k-\operatorname{rp}(B_k)\).
Their traces agree by the preceding calculation, so these two projections are equal.
This proves the first recursion in (3) and weak convergence in (6).
Weak convergence of projections to a projection is strong, by the formula for the squared norm on each vector.
For \(X^*\) the graph projections are obtained from the complementary projections by exchanging coordinates and changing one sign, so the limiting triple is \(Q_k,P_k,B_k^*\).
This gives the other recursion.
It also follows that the finite positive mass in (5) is precisely the asserted rank difference.

If \(D_a\) equals the \(*\)-regular closure, matrices over it have inner inverses by matrix regularity.
For completeness, image modules of rectangular matrices over a regular ring are direct summands of finite free modules.
For a finitely generated right ideal, a principal ideal is generated by an idempotent by the inner inverse identity.
Having generated the first terms by \(e\), project the next generator by \(1-e\) on the left and split its principal ideal inside \((1-e)D_a\) by that same identity.
This proves the ideal assertion by induction.
For more coordinates split the image of the first coordinate in this way, lift it into the given finitely generated submodule by projectivity and subtract that section.
The kernel is a finitely generated direct summand of the submodule and lies on the remaining coordinates, where induction applies.
A shear by the lifted section identifies the resulting direct sum with a coordinate splitting.
Finally split the map onto its projective image to get an inner inverse.
Thus the first-order exclusion tests follow from (1), (2) and uniqueness, using integer ranks over a division ring.

Under the power bound, [C1080, (4) and (5)](Yin_C_A1080_v1.md#higher-orders) imply \(m_j(a)=f(a)\) for every \(j\ge k\).
This gives the stated vanishing by (3) and faithfulness of the trace.
For a sequence realizing \(f(a)\) the difference of the projection in (6) and \(\pi_{\ker X_t}\) is a projection with trace tending to zero.
It tends strongly to zero by the basis vector estimate following (12).
This proves the asserted strong convergence of the kernels.
If the nullity equals \(c\) almost everywhere, then \(f(a)\ge c\) and a strict inequality would contradict the power bound by the one-sided assertion of [C1080, (5)](Yin_C_A1080_v1.md#higher-orders).

### Differentiation by a border

For \(V\) in the statement take the representative \(V_t=L_t H_t^\dagger C_t\), with relative inverse \(H_t^\dagger\).
Put \(\alpha_t=\binom{-H_t^\dagger C_t}{1_n}\) and let \(j\) embed the last \(m\) output coordinates of \(X\).
The image of \(\alpha\) over \(U_a\) is the kernel of \(X_a\), by elimination using \(V_a=0\), and the image of \(\beta\) is the kernel of \(X_a^*\).
Let
\[
  \Gamma_t=\mathcal G(X_t/\theta),\qquad \Gamma=\mathcal G(P,Q,B),
  \qquad
  Z_t=(1-\Gamma_t)
             \begin{pmatrix}\alpha_t&0\\0&-j\end{pmatrix},
  \qquad
  Z=(1-\Gamma)
             \begin{pmatrix}\alpha&0\\0&-j\end{pmatrix}.
\]
We have \(Z_t\leadsto Z\) by (1), (11) and (13).
The kernel of \(Z\) over \(U_a\) consists of the pairs satisfying
\[
                           -Qjy=B\alpha x .
\]
Indeed \(P\alpha=\alpha\), and these are the equations of the limiting graph on the two block coordinates.
Applying \(\beta^*\) is injective on the image of \(Q\), with \(\beta^*j=1_m\).
Thus the kernel projection of \(Z\) is \(\mathcal G(-\beta^* B\alpha)\) and has trace \(n\), since a graph of a densely defined affiliated matrix on \(n\) inputs has that dimension by its first coordinate.

Write \(\Pi_t=\mathcal G(V_t/\theta)\).
We have
\[
                   Z_t\Pi_t=o_{\mathrm{meas}}(1).                  \tag{20}
\]
In fact \(X_t\alpha_t=-j V_t\) up to the top block \((1-H_t H_t^\dagger)C_t\), of rank tending to zero even after scalar rescaling.
The defining identity of the graph of \(V_t/\theta\) now gives (20) in affiliated matrices.
The conclusion is unchanged if \(V_t\) is changed by a matrix of rank tending to zero.

For fixed \(l>0\) let \(F_{l,t}=(1+l Z_t^*Z_t)^{-1}\), with \(Z_a=Z\).
These contractions converge strongly to \(F_{l,a}\) by (12) applied to \(\sqrt l Z_t\).
By (20),
\[
        (1-F_{l,t})\Pi_t=l F_{l,t} Z_t^* Z_t\Pi_t=o_{\mathrm{meas}}(1),
\]
since \(l F_{l,t}Z_t^*\) has norm at most \(\sqrt l/2\).
The left hand side has norm at most one, so tends to zero also in trace square norm.
Using \(\mathrm t_t(\Pi_t)=n\) gives
\[
       \lim_{t\rightarrow a}\mathrm t_t((F_{l,t}-\Pi_t)^2)
                                 =\mathrm t_a(F_{l,a}^2)-n .
\]
The right hand side tends to zero as \(l\) increases to infinity, since \(F_{l,a}\) decreases strongly to the kernel projection of \(Z\).
Testing on the group basis as before proves (7) and (8).
In particular, by (12), \(V_t/\theta\leadsto\partial V\).
This also proves independence of the border and the representative.

The additivity, left and right module rules and vanishing on \(I^2\) follow from (13) and the multiplication rule for (11).
For the last assertion one factor divided by \(\theta\) has a limit and the other vanishing factor tends to zero in measure.
The normalization gives \(\partial u=1\).
Since \(\alpha\) maps onto the image of \(P\) and \(\beta^*\) is injective on that of \(Q\), (8) proves (9).

### The second order condition

The presentations give \(I/uS=K_a\), as in [C1080](Yin_C_A1080_v1.md#the-algebra-at-one-character).
In particular we have an exact sequence of \(D_a\)-bimodules
\[
  0\longrightarrow D_a\xrightarrow{\ b\mapsto u\widetilde b\ }
       I/I^2\longrightarrow K_a/K_a^2\longrightarrow0 ,
\]
where \(\rho(\widetilde b)=b\).
The first arrow is well defined modulo \(I^2\), and applying \(\partial\) to it gives \(b\), proving injectivity.
The last quotient is \(I/(uS+I^2)\).
This proves the assertion when \(K_a^2=K_a\).
More generally \(\ker\partial\) embeds in \(K_a/K_a^2\) with cokernel \((\operatorname{im}\partial)/D_a\), by the same calculation.

For (10), (7) and (12) imply \(V_t=O_{\mathrm{meas}}(d)\) for all matrices over \(I\), and hence \(O_{\mathrm{meas}}(d^2)\) for matrices over \(I^2\).
Choose \(A,C'\) as in (10).
By (13) and (12) the positive contractions \((1+A_t^*A_t)^{-1}\) converge strongly to the corresponding contraction at \(a\), and likewise for \(C'\).
Thus for some fixed \(r>0\) the traces of the singular subspaces in \([0,r]\) of \(A_t\) and \(C'_t\) are each below \(2\epsilon\) near \(a\).
Indeed the corresponding closed intervals of the contractions decrease to \(\{1\}\) as \(r\downarrow0\).
Use the inverse between the singular subspaces above \(r\), set to zero on the rest, for each of the two matrices.
These bounded inverses on the indicated subspaces have norm at most \(1/r\).
Multiplying \(A_t V_t C'_t\) by them on the left and right recovers \(V_t\) up to rank at most \(4\epsilon\).
After division by \(d^2\) the product with the two inverses is bounded in measure and the discarded ranks are unchanged.
Since \(\epsilon\) can be arbitrarily small, the desired bound follows.
The hypothesis concerns annihilation in the conormal module \(I/I^2\).
Approximation of \(\partial V\) in \(U_a\) alone does not provide the multipliers in this proof.

## Current assessment

[Selected decision](#decision-reviewed-critical-graphs)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-21T12:23 |
| status | open |
| reason | The two graph limits, spectral consequences and derivative through an unbounded pivot await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | First order without algebraic hypotheses, all orders under the local conditions, limiting kernels, derivative and second order test. |
| argument | [Argument](#argument) | Variational convergence, approximation across traces, the two recursions, critical spectra, differentiation of a border and large rank multipliers. |
| dependency | [C1080](Yin_C_A1080_v1.md#decision-reviewed-central-scales) | Fiber representation and section, compressed derivative, local algebra and estimates (8)–(12), idempotents, intermediate spectral counts and consequences of the power bound. |
| dependency | [C1074](Yin_C_A1074_v1.md#decision-reviewed-affiliated-laws) | Formula (4) and the spectral observations used at the critical scales. |
| dependency | [C131](Yin_C_A0131_v2.md#decision-division-closure-criterion) | Block realizations of scalar operations and the successive Gram block argument for matrix inversion, extended here to affiliated entries. |
| dependency | [AP18](../audits/literature/Miy26/Yin_U004.md#miy26-u004) | Spectral calculus and affiliated operators in finite tracial von Neumann algebras and matrix amplifications. |

### Decision reviewed-critical-graphs

| Field | Value |
| --- | --- |
| date | 2026-12-21T12:35 |
| status | proved |
| reason | The graph limits and derivative hold with the stated separate hypotheses. Formula (6) uses the local algebraic hypotheses and a positive threshold. For the finite-parameter identity in (4), use C1074 (2) and its spectral recovery calculation. C1074 (4) gives the subsequent rank limit. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | First order without algebraic hypotheses, all orders under the local conditions, limiting kernels, derivative and second order test. |
| argument | [Argument](#argument) | Variational convergence, approximation across traces, the two recursions, critical spectra, differentiation of a border and large rank multipliers. |
| dependency | [C1080](Yin_C_A1080_v1.md#decision-reviewed-central-scales) | Fiber representation and section, compressed derivative, local algebra and estimates (8)–(12), idempotents, intermediate spectral counts and consequences of the power bound. |
| dependency | [C1074](Yin_C_A1074_v1.md#decision-reviewed-affiliated-laws) | Formula (4) and the spectral observations used at the critical scales. |
| dependency | [C131](Yin_C_A0131_v2.md#decision-division-closure-criterion) | Block realizations of scalar operations and the successive Gram block argument for matrix inversion, extended here to affiliated entries. |
| dependency | [AP18](../audits/literature/Miy26/Yin_U004.md#miy26-u004) | Spectral calculus and affiliated operators in finite tracial von Neumann algebras and matrix amplifications. |
| review | [R1040](../audits/reviews/Yin_R_A1040_v1.md#finding) | The entire graph and differentiation argument, including scale conditions and the finite-parameter identity at its precise locator. |

---
author: Yin
---

# A linear loss on the boundary of a Toeplitz compression

On 30 December 2026 UTC I tested the second proposal of [Yin_S_E0003](../strategies/Yin_S_E0003.md#next-discriminating-step-and-decision-conditions) as a delegated researcher for Yin on [A0006](../tasks/Yin_T_A0006_v2.md#contract).
The two observations below use exactly the same boundary subspace.
Its compressed projection has a bounded negative logarithm, while an integral scalar observation on its trajectories forces a linear error in the height inequalities.
The computation also separates the trajectory length from the number of atoms tested in [C2296](../claims/Yin_C_A2296_v1.md#decision-reviewed-dyadic-recursion).

## Statement

Use left convolution, regular trace \(\mathrm t\) summed over matrix coordinates and over all finite height positions, and \(\mathcal P,L_-\) for the integral of \(\log\) and its negative part on strictly positive singular values.
All images on Hilbert space are taken with closure.
For a map restricted to a subspace, use the induced Hilbert space metric and the original trace on its support.

For the injective \(B\) of [C755 (1)](Yin_C_A0755_v1.md#statement) of size \(k\), take \(q=h^2\) for any positive integer \(h\) and set \(T=B^*B\), \(X=(T-q)(T+q)^{-1}\).
The projection onto the graph of \((z-X)(1-zX)^{-1}\) compressed to \(m\) successive heights has a defect of rank \(2k\) and a bounded negative logarithmic integral given in (1).
One half of the defect is the forward trajectory of \(X\) of length \(n=m-1\).
For \(n\ge1\) the integral equations defining this trajectory and the binomial observation in (2) force a total error at least
\[
             n\gamma,\qquad \gamma=-2\mathcal P(B)-k\log2>0,
\]
in the two height inequalities (3), even with no sign constraint on the height.
This loss is additive in the number of transitions despite summability of the changes in (1).

More generally, for a square affiliated operator presented by a finite graph system, (4) below gives a lower bound for the negative logarithmic integral of the indicated trajectory matrices in terms of its eigenspaces at \(2^{-2^j}\).
The bound holds on any discrete group.
It gives the sufficient condition (5) for excluding the exact recursion at positive trace, and the finite version below gives a uniform gap.
The condition on **all** integral presentations would already imply individual finiteness for arbitrary integral matrices on the same group.

## Argument

### The two boundary spaces

Take the injective integral matrix \(B\) of [C755 (1)](../claims/Yin_C_A0755_v1.md#statement) over the torsion-free hyperbolic group \(H_p\).
Write \(n_0,m_0\) for the parameters there and put
\[
 k=a(n_0+m_0),\qquad c=-\mathcal P(B)=a(n_0-m_0)\log p,\qquad
 \gamma=2c-k\log 2>0 .
\]
Indeed \(n_0>16m_0\) and \(p\ge2\).
Set \(T=B^*B\), so that \(\mathcal P(T)=-2c\).
Use \(q=h^2\) for a positive integer \(h\) and put
\[
             X=(T-q)(T+q)^{-1}.
\]
This is the negative of \(T_0\) in [the exact graph of C2210](../claims/Yin_C_A2210_v1.md#an-exact-example-for-every-square-matrix) with input \(B/h\).
The choice \(h=1\) gives the original graph and taking \(h>\|B\|_{\ell^1}\) gives the strict contraction \(T/q\) in [C2292 (8)](../claims/Yin_C_A2292_v1.md#group-inputs).
The graph equation of C2210 is integral after multiplication by \(q\), with blocks \(-((q+T)z+q-T)\) and \(q+T+(q-T)z\).
Neither endpoint \(1,-1\) is an eigenvalue of \(X\), by boundedness and injectivity of \(T\).

Compress the graph projection of \(U=(z-X)(1-zX)^{-1}\) to \(m\) successive heights starting at zero.
With \(U_m\) the corresponding compression of \(U\), the projection compresses to
\[
            P^{[m]}=\tfrac12\begin{pmatrix}I&U_m^*\\ U_m&I\end{pmatrix}.
\]
In a scalar spectral fiber \(X=x\), the lower triangular matrix \(U_m\) has diagonal \(-x\) and \(j\)-th subdiagonal \((1-x^2)x^{j-1}\) for \(j\ge1\).
Writing \(v=(1,x,\ldots,x^{m-1})^{\mathsf T}\) and \(R\) for reversal of the heights gives
\[
       I-U_mU_m^*=(1-x^2)vv^*,\qquad
       I-U_m^*U_m=(1-x^2)Rvv^*R.
\]
Indeed the omitted columns of the bilateral unitary on the left of the window are \((1-x^2)x^jv\), \(j\ge0\), and reversal interchanges the matrix and its adjoint.
Consequently the range of \(P^{[m]}(I-P^{[m]})\) is the orthogonal sum of the reversed trajectory in the input block and the forward trajectory in the output block,
\[
         R W_{m-1}\oplus W_{m-1},\qquad
         W_n=\{(u,Xu,\ldots,X^nu):u\in\ell^2(H_p)^k\}.
\]
It has rank \(2k\) at every width, since each trajectory has an identity coordinate.
The singular values of \(U_m\) in the fiber are \(1\) with multiplicity \(m-1\) and \(|x|^m\) once.
Each singular value \(s\) contributes \((1+s)/2,(1-s)/2\) to \(P^{[m]}\) by the singular vector decomposition.
It follows that
\[
        L_-(P^{[m]})=k\log 4+\Lambda_m,\qquad
        \Lambda_m=-\mathrm t\log(I-X^{2m}).
        \tag{1}
\]
Here \(\Lambda_1<\infty\) because \(I-X^2=4qT(T+q)^{-2}\) and \(\mathcal P(T)\) is finite.
By domination by the integrand at \(m=1\), \(\Lambda_m\downarrow0\).
In particular the sum of the decrements \(\Lambda_m-\Lambda_{2m}=\mathrm t\log(I+X^{2m})\) over \(m=1,2,4,\ldots\) is exactly \(\Lambda_1\).

### An integral observation on the same trajectories

For \(n\ge1\) use the integral maps
\[
 (D_n u)_i=(q-T)u_i+(q+T)u_{i+1}\quad(0\le i<n),\qquad
 E_n u=\sum_{i=0}^n\binom ni u_i .
\]
Then \(D_n\) is onto by forward substitution, \(\ker D_n=W_n\), and \(E_n\) maps the trajectory of \(u_0\) to \((I+X)^nu_0\).
This last operator is injective with dense image because \(I+X=2T(T+q)^{-1}\).
For \(h>\|B\|_{\ell^1}\) even the restriction norm of \(E_n\) is bounded by \((2\|T\|/(q+\|T\|))^n\), since the trajectory norm dominates the first coordinate norm.
The large integer coefficients of \(E_n\) have zero cost in [C769](../claims/Yin_C_A0769_v1.md#statement).

Put \(d_q=\mathrm t\log(q+T)\) and \(b_n=\tfrac12\mathrm t\log\sum_{j=0}^n X^{2j}\).
In each spectral fiber the rows \(u_{i+1}-xu_i\) have Gram determinant \(\sum_{j=0}^n x^{2j}\).
Indeed the tridiagonal determinant obeys \(g_n=(1+x^2)g_{n-1}-x^2g_{n-2}\), starting at \(g_0=1,g_1=1+x^2\).
The trajectory embedding has squared norm given by that same sum.
Therefore
\[
\begin{aligned}
  \mathcal P(D_n)&=n d_q+b_n,\\
  \mathcal P(E_n|_{W_n})&=n\mathrm t\log(I+X)-b_n=-n(\gamma+d_q)-b_n,\\
  \mathcal P(D_n)+\mathcal P(E_n|_{W_n})&=-n\gamma .
\end{aligned}                                                        \tag{2}
\]
In fact \(2b_n=\Lambda_1-\Lambda_{n+1}\) by the geometric series, so the part due to the trajectory metric is bounded and cancels exactly.

Suppose the inequalities of [C676 (1)](../claims/Yin_C_A0676_v1.md#statement) hold with additive errors \(\delta_D,\delta_E\), first for \(D_n\) on the full domain and then for \(E_n\) on \(W_n\).
If the height \(H\) vanishes on full and zero subspaces, this forces
\[
      H(W_n)\le \mathcal P(D_n)+\delta_D,\qquad
     -H(W_n)\le \mathcal P(E_n|_{W_n})+\delta_E,\qquad
      \delta_D+\delta_E\ge n\gamma .                               \tag{3}
\]
This uses neither submodularity nor a sign assumption on \(H\).
If the scalar test is free, the construction of the trajectory must absorb the full error.
One cannot pay a bounded amount per doubling for the entire construction and its scalar observations by counting just the boundary rank.
This tests the inequalities for all such observations, leaving open restrictions to particular eigenspaces.

For the relation to [C2294](../claims/Yin_C_A2294_v1.md#rectangular-pencils), change variables by \(y_j=\sum_{i=0}^j\binom ji u_i\) and apply the same triangular change to the \(n\) equation rows.
Pascal's identity gives \((q+T)y_{j+1}-2T y_j\) and the last observation is \(y_n\).
Eliminating \(y_n\) and reversing the remaining variables and rows gives \(\mathcal L_n(0)\) for the pencil \(-2T+z(q+T)\).
All scalar changes have determinant of modulus one in each fiber.
The pencil at zero is injective, so the generic nullity and the length-\(n\) nullity both vanish.
The chain logarithm is \(n\mathcal P(2T)=-n\gamma\) from its triangular diagonal in each fiber.
Thus \(\mathcal L_n(0)\) records no atom even though the determinant loss is linear.
The subspace carrying (2) is the power trajectory of [C2294 (6)](../claims/Yin_C_A2294_v1.md#the-graph-bound-over-the-rationals).
Writing \(a_n=n\gamma\) for the forced loss in (3), one has \(a_{2n}-a_n=n\gamma\) but \(a_{2n}-2a_n=0\).
Doubling the number of transitions repeats the same diagonal loss on the next \(n\) steps.
An estimate of the additional cost of joining two already charged copies could therefore hold without reducing the total loss.
With window widths doubled instead, the number of transitions goes from \(m-1\) to \(2m-1\).
In either convention this is repeated use of the same input, while the actual differences in (1) telescope.

### What linear estimate would control the dyadic recursion?

Here is a direct test of the required uniformity that avoids any global height.
Suppose \(Y\) has a graph on affiliated columns given by \(\{(x,y):L(x,y,v)=0\text{ for some }v\}\), as in [C837](../claims/Yin_C_A0837_v1.md#the-algebraic-operations).
Let \(Y\) be square of size \(l\) and \(L\) a group-ring matrix with total absolute coefficient sum \(s\).
For a rational expression we can take \(L\) integral by clearing denominators.
For a complex expression the argument also works with complex \(L\), without asserting any determinant lower bound for such coefficients.

Put \(\lambda_j=2^{-2^j}\), \(b_j'=\nu(Y-\lambda_j)\), and fix \(r\ge1\).
Write \(f(z)=\prod_{j<r}(2^{2^j}z-1)=\sum_{i=0}^r f_i z^i\), with the product starting at \(j=0\).
For \(n\ge r\) take the rectangular matrix \(M_{n,r}\) with outputs
\[
          \big(L(x_i,x_{i+1},v_i)\big)_{0\le i<n},
             \qquad \sum_{i=0}^r f_i x_i,\qquad x_n .
\]
Then without \(D(G)\) one has
\[
\begin{aligned}
         L_-(M_{n,r})&\ge n\log2\sum_{j<r}2^j b_j'-O_{r,l}(1),\\
     \mathcal P(M_{n,r})&\le n\left(s-\log2\sum_{j<r}2^j b_j'\right)
                                 +O_{r,l}(1).
\end{aligned}                                                        \tag{4}
\]
The constants are independent of \(n\), the group and the labels.

Indeed the kernel of all but the last observation projects onto the trajectories with initial coordinate in \(\ker f(Y)\).
On affiliated columns this kernel of \(f(Y)\) is the direct sum of the indicated eigenspaces by the polynomial Bezout identities.
The terminal map is injective on the projected trajectories because none of the \(\lambda_j\) vanish.
Hence \(\ker M_{n,r}\) consists precisely of the lift freedoms with every \(x_i=0\).
For \(0\le j<r\) restrict the initial coordinate to the sum of the eigenspaces with indices from \(j\) through \(r-1\), and take the orthogonal complement of those lift freedoms inside the resulting solution space before observing \(x_n\).
This has dimension \(\sum_{a=j}^{r-1}b_a'\) by the image and kernel formula in C837.
The same polynomial equations describe the closed spaces, including when \(Y\) is unbounded.

On these solutions \(x_i=\sum_{a=j}^{r-1}\lambda_a^i w_a\).
The inverse Vandermonde matrix on the first \(r-j\) positions recovers the \(w_a\) with total norm bounded by \(C_r\) times the full input norm, with \(C_r\ge1\) chosen for all \(j\).
These scalar formulas on affiliated columns pass to the Hilbert spaces since all coordinate combinations are bounded.
Thus \(M_{n,r}\) has norm at most \(C_r\lambda_j^n\) on the indicated subspace orthogonal to its kernel.
The spectral mass of \(|M_{n,r}|\) on \((0,C_r\lambda_j^n]\) is at least its dimension, by intersection with the upper spectral space if the mass were smaller.
Integrating these nested bounds on the negative logarithm gives at least \(\sum_{j<r} b_j'(n2^j\log2-\log C_r)_+\).
As \(\sum b_j'\le l\), this proves the first inequality.
The positive logarithm is bounded by the trace norm, at most \(ns+l(1+\sum_i |f_i|)\) by the triangle inequality on individual coefficient terms.
This proves (4).

In particular a sufficient hypothesis for a selected integral graph is
\[
     \limsup_{n\to\infty}\mathcal P(M_{n,r})/n\ge -K
                    \qquad\text{for every }r                         \tag{5}
\]
with one finite \(K\) independent of \(r\).
The upper limit can use just dyadic lengths at fixed \(r\).
For the size-one recursion
\[
 \operatorname{rk}\big(U(Y\oplus Y)U^{-1}-(Y^2\oplus e/2)\big)\le\epsilon,
\]
with \(U\) invertible in the affiliated ring and \(e\) a projection of trace \(d\), use [C2296 (7)](../claims/Yin_C_A2296_v1.md#two-immediate-rank-bounds).
The elementary rank inequalities \(b_j'\ge d\,2^{-j-1}-\epsilon\) give
\[
              s+K\ge\log2\,\big(dr/2-(2^r-1)\epsilon\big).
\]
Thus exact recursion at positive \(d\) is excluded for this graph under (5).
A uniform gap at \(d\ge d_*>0\) follows if \(s+K\) is bounded independently of the evaluated group, labels and coefficients within the form being tested.
More generally one common \(r\) at which the uniform bound \(B_r\) on \(s+K\) is strictly less than \(d_*r\log 2/2\) suffices, giving
\[
        \epsilon\ge \frac{d_*r/2-B_r/\log 2}{2^r-1}>0.
\]
The number of atoms must therefore be distinguished from the trajectory length even if both parameters are chosen dyadically.
For arbitrary complex coefficients a lower estimate confined to integral presentations does not furnish this uniformity.
The transfer in [C2296](../claims/Yin_C_A2296_v1.md#uniformity-with-arbitrary-complex-coefficients) uses additional convergence and pencil results under the determinant sign.

In the setting of C769 a finite rate \(\kappa\) would give (5) with \(K=\kappa c_S(L)\) by computing the \(n\) graph blocks separately and using free scalar maps.
The global rate already fails on a fixed torsion-free group by [C787](../claims/Yin_C_A0787_v1.md#statement).
Even asking (5) for **every** integral graph presentation contains the original finiteness problem.
Adjoin the independent equations \(Qw=0\) to a graph presentation, for any square integral \(Q\).
The graph is unchanged and the test acquires a direct summand of \(n\) copies of \(Q\).
By the upper estimate (4) for the original presentation, a lower bound (5) on the enlarged one implies \(\mathcal P(Q)\ge-K-s\).
Uniform bounds for all such presentations at fixed size and coefficient sum would likewise give the corresponding A0006 bounds by starting with a fixed graph.
This argument leaves open a bound for specially chosen presentations or a cost measured only on the projected trajectories.
For \(h>\|B\|_{\ell^1}\) the particular \(X\) in (2) has negative spectrum, so the positive dyadic atoms give no information about its loss.
The normalized Gram input itself has finite \(J(T/q)=2c/k+\log q\) in the normalized trace.
By [C2292 (3)](../claims/Yin_C_A2292_v1.md#a-single-test-for-divergence) it cannot supply a solution of that divergence test, and the forward construction there imposes no finite graph presentation on the auxiliary contraction.
Neither torsion-free question of A0006 follows from this boundary calculation.

## Current assessment

[Selected decision](#decision-reviewed-boundary-trajectories)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T06:22 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Fixed rank of the defect, logarithms (1)–(2), necessary error (3), general graph bound (4) and implications of (5). |
| argument | [Argument](#argument) | Spectral fibers, trajectory and integral observation, Pascal transformation, terminal map over affiliated columns and the uniformity required in the two parameters. |
| dependency | [C755](Yin_C_A0755_v1.md#decision-reviewed-hyperbolic-examples) | The injective matrix of part 2 and its logarithm on the torsion-free hyperbolic example. |
| dependency | [C2210](Yin_C_A2210_v1.md#decision-reviewed-logarithmic-crossing) | Unitary graph for the normalized input and its integral equation. |
| dependency | [C837](Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Graphs over affiliated operators, projected kernels and the dimension formula. |
| dependency | [C2296](Yin_C_A2296_v1.md#decision-reviewed-dyadic-recursion) | Rank inequalities (7) for the application of the trajectory estimate. |
| dependency | [C769](Yin_C_A0769_v1.md#decision-reviewed-pencil-height) | Meaning of the cost and the consequence of a finite rate. |
| dependency | [C787](Yin_C_A0787_v1.md#decision-reviewed-superlinear-loss) | Failure of such a global rate on a torsion-free group. |
| dependency | [C2292](Yin_C_A2292_v1.md#decision-reviewed-finite-chains) | Normalized Gram input in (8) and the scope of the divergence criterion (3). |
| support | [C676](Yin_C_A0676_v1.md#decision-reviewed-heights) | Form of the two height inequalities being tested. |
| support | [C2294](Yin_C_A2294_v1.md#decision-reviewed-eigenvalue-heights) | Trajectory (6) and notation for the triangular pencil. No determinant sign is imposed here. |

### Decision reviewed-boundary-trajectories

| Field | Value |
| --- | --- |
| date | 2026-12-30T06:28 |
| status | proved |
| reason | The two trajectory metrics cancel exactly. The binomial observation retains the loss per transition even on a boundary of constant rank. The separate recursion test requires the stated uniform bound in the number of atoms. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Fixed rank of the defect, logarithms (1)–(2), necessary error (3), general graph bound (4) and implications of (5). |
| argument | [Argument](#argument) | Spectral fibers, trajectory and integral observation, Pascal transformation, terminal map over affiliated columns and the uniformity required in the two parameters. |
| dependency | [C755](Yin_C_A0755_v1.md#decision-reviewed-hyperbolic-examples) | The injective matrix of part 2 and its logarithm on the torsion-free hyperbolic example. |
| dependency | [C2210](Yin_C_A2210_v1.md#decision-reviewed-logarithmic-crossing) | Unitary graph for the normalized input and its integral equation. |
| dependency | [C837](Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Graphs over affiliated operators, projected kernels and the dimension formula. |
| dependency | [C2296](Yin_C_A2296_v1.md#decision-reviewed-dyadic-recursion) | Rank inequalities (7) for the application of the trajectory estimate. |
| dependency | [C769](Yin_C_A0769_v1.md#decision-reviewed-pencil-height) | Meaning of the cost and the consequence of a finite rate. |
| dependency | [C787](Yin_C_A0787_v1.md#decision-reviewed-superlinear-loss) | Failure of such a global rate on a torsion-free group. |
| dependency | [C2292](Yin_C_A2292_v1.md#decision-reviewed-finite-chains) | Normalized Gram input in (8) and the scope of the divergence criterion (3). |
| support | [C676](Yin_C_A0676_v1.md#decision-reviewed-heights) | Form of the two height inequalities being tested. |
| support | [C2294](Yin_C_A2294_v1.md#decision-reviewed-eigenvalue-heights) | Trajectory (6) and notation for the triangular pencil. No determinant sign is imposed here. |
| review | [R2488](../audits/reviews/Yin_R_A2488_v1.md#finding) | Independent review of the full statement and argument, interfaces, signed identities, uniform implications and the effect of adjoining equations. |

---
author: Yin
---

# A constrained derivative for indefinite quadratic forms in the same letters

<a id="statement"></a>
## A test on the positive and negative eigenspaces

For [Axis A.1](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) take any Hermitian \(g\)-square matrix \(\mathcal B\) with no zero row and the scalar selfadjoint polynomial
\[
                        P(x)=\sum_{j,k}\mathcal B_{jk}x_jx_k .
\]
The two signs can now use the same letters, and \(\mathcal B\) can be complex.
For each nonempty subset \(I\) of the letters and every nonzero eigenvalue \(\lambda\), let
\[
        L_\lambda(I)=\operatorname{span}\{E_\lambda e_j:j\in I\},
           \qquad E_\lambda=\mathbf1_{\{\lambda\}}(\mathcal B).
\]
Use the nonzero spectrum with multiplicities \(\dim L_\lambda(I)\), discarding zero multiplicities.
If both signs occur, choose one of the two overall signs for this subset.
Write \(a\) for the largest resulting positive eigenvalue and \(-b_l\) for the negative eigenvalues counting these multiplicities.
The test requires that on every such subset some choice gives
\[
                                \sum_l\frac{b_l}{a+b_l}\le1 .          \tag{1}
\]
The strict test requires \(<1\) in place of \(\le1\).
In particular an arbitrary form having at most one negative eigenvalue counting multiplicities passes the strict test, and similarly with the signs reversed.

Use the [finite table moments and missing mass](Yin_C_F0840_v1.md#uniform).
For every sequence of symmetric variance tables in \([0,1]\), convergence of every fixed moment to the full-table moment forces \(\delta\to0\) under (1).
Under strictness there are a finite \(K\) and a \(c>0\), depending only on \(\mathcal B\), such that
\[
        \max_{1\le k\le K}|M_k(P;S)-M_k(P;J)|\ge c\delta              \tag{2}
\]
for all finite tables.
These assertions include arbitrary zero patterns on the diagonal of \(\mathcal B\).

For [the independent Hermitian arrays and modes](Yin_C_F0840_v1.md#statement), use (D-trunc) and no restrictions on pseudovariances.
If every diagonal entry of \(\mathcal B\) is nonzero, (1) gives the per-letter necessity of (L-off) from mean weak convergence to the free semicircular evaluation law and all the indicated mode implications.
The strict test gives the same conclusions throughout an operator norm neighborhood of \(P I_m\) among selfadjoint matrix quadratics on the same letters.
The radius can be chosen independently of the fixed output order \(m\).
For a letter with \(\mathcal B_{jj}=0\), these array conclusions here require on that letter the extra condition
\[
     \frac1n\sum_{i\ne l}\mathbb E |W_{j,il}|^2
               \mathbf1_{\{\eta\le |W_{j,il}|\le R\}}\longrightarrow0
                      \qquad(0<\eta<R<\infty).                        \tag{3}
\]
This permits variance escaping to infinity.
The deterministic assertions require no analogue of (3).

<a id="reduction"></a>
## An exact mean constraint

Use the [paired path formula (3)](Yin_C_F0841_v1.md#formal).
Its two-edge derivation uses only that the coefficient of a word is the corresponding matrix entry.
In particular it applies unchanged to the present \(\mathcal B\), without a coordinate splitting.
Recall the notation.
For an \(n\)-site table \(S_j\) let
\[
        (S_jh)(i)=E_l S_j(i,l)h(l),\quad D_j=J-S_j,\quad
        m_j=E_i(D_j\mathbf1)(i),\quad\delta=\sum_jm_j ,
\]
where \(E\) averages over uniform sites and \(J\) has all entries one.
Use \(S(h)=\operatorname{diag}_j(S_j h)\), \(D(h)=\operatorname{diag}_j(D_j h)\) as matrix fields on the sites.
Write \(\mathcal S(R)=\sum_j S_j(R_{jj})\), and use the unnormalized trace \(\operatorname{Tr}\) on letter coordinates.

Take a contradicting sequence with all fixed moment errors \(o(\delta)\), with \(\delta\) bounded below by a positive constant for a contradiction to the qualitative statement.
This is the [normalized contradiction](Yin_C_F0840_v1.md#formal).
Let \(I\) be the letters having positive limiting \(m_j/\delta\) after extraction.
Again make all tables outside \(I\) full, keeping the original \(\delta\).
The retained spectrum is nonempty since no active row vanishes.
It has both signs, since otherwise all \(\mathcal B_{jj}\) for \(j\in I\) have that same strict sign, contrary to \(\sum_j\mathcal B_{jj}m_j=o(\delta)\) from the first moment.
Choose the sign in (1), and use that orientation of the polynomial.

Let \(A\) equal the oriented coefficient matrix on the retained eigenspaces \(L_\lambda(I)\), extended by zero on their orthogonal complement.
For \(t\) near zero put
\[
 C=tA(I-tA)^{-1},\quad \gamma=1+\operatorname{Tr} C,\qquad
 R(Y)=tA(I-YtA)^{-1}.
\]
Introduce a scalar \(\eta\) and a site vector \(h\) determined by
\[
   \gamma+\eta-h^{-1}-\mathcal S(R(Y))=0,\qquad
                Y=S(h),\qquad E h=1 .                                \tag{4}
\]
The inverse of \(h\) is pointwise.
At \(t=0\) use \(h=\mathbf1,\ \eta=0\).
The linearization in \((h,\eta)\) is then \((u,e)\mapsto (u+e\mathbf1,E u)\), with inverse bounded independently of the number of sites.

The formal solution of (4) has \(\eta=o(\delta)\) at each Taylor coefficient.
Indeed the rooted series of the full oriented polynomial, composed with its full inverse series \(1/t+\operatorname{Tr}(\mathcal B(I-t\mathcal B)^{-1})\) and divided by \(t\), has mean \(1+o(\delta)\) at each coefficient, as in the paired path proof.
Normalize that column to mean one by dividing by its mean.
This costs \(o(\delta)\) per coefficient in sup norm, by the fixed-order tree bounds.
Then \(S(h)=I_g-D(h)\), so omitted eigenspaces, supported outside \(I\), see exactly identity there.
Their scalar contributions in \(\mathcal S\) cancel their traces in the full inverse series, as their projections are supported on full-table coordinates.
This gives (4) up to \(o(\delta)\) per coefficient with \(\eta=0\).
The linearization at zero and induction on coefficients prove the assertion.

<a id="tangent"></a>
## A derivative bound on the space of mean zero vectors

Fix a compact interval \(0\le t\le T<1/a\).
Write \(A=A_+-A_-\) and \(C=P_+-P_-\) for the positive and negative parts, and put
\[
           c_t=1-\operatorname{Tr}P_-
                 =1-\sum_l\frac{t b_l}{1+t b_l},\qquad c_*=\min_{[0,T]}c_t>0 .
\]
Consider a real solution of (4) with \(h>0,\ |\eta|\le c_*/2\).
Then \(X=D(h)=I_g-Y\), with \(0\preceq Y\preceq I_g\).
For \(R=R(Y)\) we have
\[
                    tA\preceq R\preceq C\preceq P_+ .                 \tag{5}
\]
Indeed \(I_g-Y^{1/2}tA Y^{1/2}\succeq(1-ta)I_g\).
This gives invertibility in the definition of \(R\) by the elementary product inverse formula, and
\[
              R=tA+tA Y^{1/2}(I_g-Y^{1/2}tA Y^{1/2})^{-1}Y^{1/2}tA
\]
is Hermitian.
Along a line of increasing \(Y\) the differential \(R\,dY\,R\) is positive semidefinite, proving (5) at the upper endpoint \(I_g\).
Consequently (4) gives
\[
          c_*/2\le 1/h\le 1+\operatorname{Tr}P_++c_*/2
                                               +t\operatorname{Tr} A_- ,
\]
where the lower bound uses \(\mathcal S(P_+)\le\operatorname{Tr}P_+\) and the upper bound uses \(R\succeq -t A_-\).
All these bounds are independent of site count.

For a real tangent \(u=h v\) with \(E u=0\) put
\[
              Z=S(u)=-D(u),\qquad
              M=S(hv^2),\qquad m=E(hv^2).
\]
Here and below squares of site vectors are pointwise.
The key local bound is the matrix order
\[
                             0\preceq M+Z R Z\preceq m I_g .          \tag{6}
\]
To see this, first note
\[
        Y^{1/2} R Y^{1/2}\succeq-I_g,\qquad
        X^{1/2} R X^{1/2}\preceq I_g .
\]
The first follows by applying \(r\mapsto r/(1-r)\) to \(Y^{1/2}tA Y^{1/2}\).
For the second, \(R=C(I_g+XC)^{-1}\) by multiplication and \(C\succeq-\|P_-\|I_g\) with \(\|P_-\|<1\).
Use \(r\mapsto r/(1+r)\) at \(X^{1/2} C X^{1/2}\).
In each letter Cauchy–Schwarz gives
\[
       Z_{jj}^2\le Y_{jj} M_{jj},\qquad
       Z_{jj}^2\le X_{jj}(m-M_{jj}) .
\]
The second inequality uses the **same** \(Z\) by the tangent condition.
Factor \(Z\) as \(Y^{1/2}\) times a diagonal matrix with square bounded by \(M\), using zero on the kernel.
This gives the lower bound in (6).
Factoring through \(X^{1/2}\) with square bounded by \(m I_g-M\) gives the upper bound.

Let \(\mathcal L u=h^{-2}u-\mathcal S(R S(u) R)\) be the derivative in the first component of (4) with \(\eta\) fixed.
It is real symmetric for the uniform inner product by symmetry of each table and cyclicity of trace.
For mean zero \(u\),
\[
 \begin{split}
 E u\,(\mathcal L u)
   &= E v^2-E\operatorname{Tr}(R Z R Z)\\
   &=(\gamma+\eta)m-E\operatorname{Tr}\big(R(M+Z R Z)\big)\\
   &\ge(c_t+\eta)m\ge(c_*/2)m .                                       \tag{7}
 \end{split}
\]
The second equality multiplies (4) by \(h v^2\) and averages.
For the inequality use the two bounds in (6) successively with \(R\preceq P_+\) and \(P_+\succeq0\).
In particular no commutation of the sign spaces with \(X\) or \(Y\) is required.

<a id="continuation"></a>
## Uniform continuation along the real interval

The full derivative
\[
                        (u,e)\longmapsto(\mathcal L u+e\mathbf1,E u)
\]
has inverse bounded in the product of the site sup norm and the scalar absolute value, uniformly under the preceding bounds.
Indeed prescribe \(E u\) and subtract that constant from \(u\), then project the first equation orthogonally to the mean zero space.
By (7) the resulting compression has a bounded inverse in normalized \(L^2\), since \(m=E(u^2/h)\) for a mean zero input and \(h\) is uniformly bounded above.
The operator \(\mathcal L\) is bounded in this \(L^2\) by (5), the bounds on \(h\), and \(\|S_j\|_{2\to2}\le1\).
Averaging the first equation determines \(e\) with the same type of bound.
To recover the sup norm use \(\|S_j u\|_\infty\le\|u\|_2\), from \(0\le S_j(i,l)\le1\).
Thus the second term of \(\mathcal L u\) has sup norm at most a fixed constant times \(\|u\|_2\).
Solving for \(h^{-2}u\) gives the desired bound.
The complexified inverse is bounded as well, by applying the real result to the two parts.

Therefore around each such real solution there is a holomorphic solution in a disk in \(t\) of radius independent of model and center.
More explicitly, on a sufficiently small common product neighborhood all matrix inverses above stay bounded since \((I_g-YtA)^{-1}=I_g+YR\) at the center.
Use only the original rational formulas for complex arguments.
They have uniformly bounded first and second derivatives in the indicated norms by the inverse rule and the fixed number of letters.
For the two equations with the second written as \(E h-1=0\), subtract their values acted on by the inverse derivative at the center from the current unknown pair.
The resulting iteration has zero derivative in the unknowns at the center.
On a small fixed ball and disk it has derivative norm at most \(1/2\), and its shift of the center can be made less than half the ball radius.
It converges uniformly to a unique local holomorphic branch.
The ball is chosen to keep all real solution vectors there positive, and the branch is real on the real interval by conjugation of the real analytic maps.
For complex Hermitian coefficients the diagonal entries of \(R\) are real at real arguments, which suffices for this conjugation assertion.

On any of these disks, including after a uniform reduction of radius, (4) gives
\[
           -\eta=\operatorname{Tr} C-E\operatorname{Tr}(R(Y)Y),
                 \qquad |\eta|\le C_T\delta .                         \tag{8}
\]
Indeed multiply by \(h\), average and use \(E h=1\).
We have \(E\|I_g-Y\|=E\|D(h)\|\le\delta\|h\|_\infty\).
The resolvent identity \(C-R=C(I_g-Y)R\) gives the bound.

At zero the branch has the prescribed Taylor coefficients.
By (8) the normalized functions \(\eta/\delta\) converge to zero locally uniformly in this first disk, by the [compactness argument for analytic functions](Yin_C_F0840_v1.md#extension).
Advance the real centers by steps less than half the fixed radius, starting at zero.
At the next center \(|\eta|\le c_*/2\) for all sufficiently late models, and \(h\) is positive, so all uniform bounds apply again.
The new solution agrees on an open overlap by local uniqueness at that center and the identity theorem.
By (8), any locally uniformly converging subsequence of normalized functions on the new disk has limit zero on the overlap, hence on the entire disk.
The common bound and Cauchy estimates give such a further subsequence from every subsequence, so the convergence persists.
A finite number of steps for the chosen \(T\) proves
\[
           \eta=o(\delta)\qquad\text{at each fixed }0<t<1/a .         \tag{9}
\]
There is no assertion of an interval independent of the model extending through the pole.

<a id="obstruction"></a>
## The trace obstruction at the pole

At real \(t\) in (9) use the positive solution just constructed.
Put \(f_t(r)=t r/(1-t r)\).
Cyclicity and the formula for \(R\) give
\[
           \operatorname{Tr}(R(Y)Y)
                    =\operatorname{Tr} f_t(Y^{1/2} A Y^{1/2}) .
\]
Compare the sums of \(f_t\) on the positive eigenvalues, padding lists with zeros, and likewise on the negative eigenvalues.

The positive sum for \(Y^{1/2} A Y^{1/2}\) is at most that for \(Y^{1/2} A_+ Y^{1/2}\) by the variational principle and monotonicity of \(f_t\).
For \(p=ta/(1-ta)\) and \(\Pi\) the retained projection at eigenvalue \(a\), the difference from the original positive sum therefore has the lower bound
\[
 \operatorname{Tr}P_+-\operatorname{Tr}f_t(Y^{1/2}A_+Y^{1/2})
        \ \ge\ \frac{p(1+p)}{M_t+p}\sum_j\Pi_{jj}d_j .                 \tag{10}
\]
Here \(d_j=D_j\mathbf1\) and \(M_t=2+\operatorname{Tr}P_++t\operatorname{Tr}A_-\), so \(h\ge1/M_t\) by (5) and (9) for all sufficiently late models at this \(t\).
For clarity, set \(W=P_+^{1/2}X P_+^{1/2}\).
The difference on the left equals
\(\operatorname{Tr}((I_g+P_+)W(I_g+W)^{-1})\), by the [positive trace identity](Yin_C_F0841_v1.md#average) with \(H=1\), or directly using \(tA_+(I_g-YtA_+)^{-1}=P_+(I_g+XP_+)^{-1}\).
We have \(X\succeq\operatorname{diag}(d_j)/M_t\) and \(0\le d_j\le1\).
Inverse order gives
\(W(I_g+W)^{-1}\succeq P_+^{1/2}\operatorname{diag}(d_j)P_+^{1/2}/(M_t+p)\).
Keeping just the contribution from \(\Pi\) gives (10).

The negative sums are bounded in absolute value by \(g\) for the entire interval.
More precisely, their absolute difference is at most \(2g t\|A\|\|X\|\).
Indeed \(r\mapsto f_t(\min(r,0))\) is \(t\)-Lipschitz, the corresponding ordered eigenvalues differ by at most \(\|A-Y^{1/2} A Y^{1/2}\|\), and \(\|I_g-Y^{1/2}\|\le\|X\|\).
Under strictness, (4) and (5) give a bound for \(\|h\|_\infty\) independent of \(t<1/a\) for all sufficiently late models at each fixed \(t\), since \(c_t\) stays bounded away from zero and \(\eta\to0\).
Thus the average difference of negative sums is \(O(\delta)\) with a constant uniform up to the pole.

The average of (10) contains \(\sum_j\Pi_{jj}m_j\), whose ratio to \(\delta\) has a positive limit by the definition of the retained projection.
As \(t\uparrow1/a\), \(M_t=O(1+p)\) and \(p\to\infty\).
In (8), first take the size limit at fixed \(t\) using (9).
If \(\delta\) stays bounded away from zero, the lower bound (10) contradicts the bounded negative contribution as \(t\) then increases to the pole.
Under strictness divide (8) by \(\delta\) before the size limit and use the uniform estimate on the negative contribution to obtain the same contradiction.
This proves both deterministic assertions.

<a id="transfer"></a>
## Transfer to the random matrices

Use [coefficient telescoping and tree convergence](Yin_C_F0840_v1.md#transfer).
For (2), the error from a coefficient perturbation of norm at most \(\epsilon\) in each slot is \(O_{\mathcal B,K}(\epsilon\delta)\) in the difference of the two moment lists, using normalized output traces.
Take the radius small enough also to keep all originally nonzero square coefficients nonzero.
Erasure of the diagonals and truncation of those square letters are valid by [the band and truncation arguments](Yin_C_F0825_v1.md#argument) under mean weak convergence.
For every remaining letter (3) gives exactly the band conclusion needed for the same truncation, including when a perturbation has added a square on that letter.
Hence all letters admit a common shrinking cutoff, followed by entrywise centering with unchanged mean weak limit.
The bounded tree moments then agree in the limit with all free moments.
The qualitative table conclusion, or (2) with the perturbation bound, forces all missing variances to tend to zero.
The rest of the mode assertions follow by the same comparisons as in the pole test.

## Current assessment

[Selected decision](#decision-constrained-pole-reviewed)

## Assessment history

### Decision constrained-pole-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T22:53 |
| status | open |
| reason | A scalar enforcing the exact mean makes both factorizations available on its tangent space. The resulting coercive derivative and the transfer to general Hermitian coefficients await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Indefinite forms](#statement) | Both tests with overlapping signs, uniform finite order and the specified array hypotheses. |
| argument | [Mean constraint](#reduction) | Formal normalization and cancellation outside the retained spaces. |
| argument | [Tangent estimate](#tangent) | Two factorizations of the same direction and coercivity. |
| argument | [Continuation](#continuation) | Uniform inverse in sup norm and the continuation of the normalized scalar difference. |
| argument | [Trace obstruction](#obstruction) | Positive pole estimate, negative comparison, and both orders of limits. |
| argument | [Arrays](#transfer) | Truncation with the indicated band hypotheses and coefficient stability. |
| support | [Axis A.1](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Per-letter necessity. |
| dependency | [finite table moments and missing mass](Yin_C_F0840_v1.md#uniform) | Table conventions and moment testing. |
| dependency | [the independent Hermitian arrays and modes](Yin_C_F0840_v1.md#statement) | Input hypotheses and mode conclusions. |
| dependency | [paired path formula (3)](Yin_C_F0841_v1.md#formal) | Two-edge recursion with a general Hermitian coefficient matrix and omission step. |
| dependency | [normalized contradiction](Yin_C_F0840_v1.md#formal) | The normalized moment contradiction and scalar composition. |
| dependency | [compactness argument for analytic functions](Yin_C_F0840_v1.md#extension) | Compactness of locally bounded normalized functions with vanishing Taylor data. |
| dependency | [positive trace identity](Yin_C_F0841_v1.md#average) | Trace at the positive part and projection lower bound. |
| dependency | [coefficient telescoping and tree convergence](Yin_C_F0840_v1.md#transfer) | Uniformity for the output order, moment passage and mode implications. |
| dependency | [the band and truncation arguments](Yin_C_F0825_v1.md#argument) | Removing diagonals and truncating the square letters before any use of the coefficient criterion. |

### Decision constrained-pole-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T22:58 |
| status | proved |
| reason | Independent review verifies the two matrix order estimates, uniform invertibility under the mean constraint, analytic continuation and both limiting comparisons. The array application here retains (3) at every zero square coefficient. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Indefinite forms](#statement) | Both tests with overlapping signs, uniform finite order and the specified array hypotheses. |
| argument | [Mean constraint](#reduction) | Formal normalization and cancellation outside the retained spaces. |
| argument | [Tangent estimate](#tangent) | Two factorizations of the same direction and coercivity. |
| argument | [Continuation](#continuation) | Uniform inverse in sup norm and the continuation of the normalized scalar difference. |
| argument | [Trace obstruction](#obstruction) | Positive pole estimate, negative comparison, and both orders of limits. |
| argument | [Arrays](#transfer) | Truncation with the indicated band hypotheses and coefficient stability. |
| support | [Axis A.1](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Per-letter necessity. |
| dependency | [finite table moments and missing mass](Yin_C_F0840_v1.md#uniform) | Table conventions and moment testing. |
| dependency | [the independent Hermitian arrays and modes](Yin_C_F0840_v1.md#statement) | Input hypotheses and mode conclusions. |
| dependency | [paired path formula (3)](Yin_C_F0841_v1.md#formal) | Two-edge recursion with a general Hermitian coefficient matrix and omission step. |
| dependency | [normalized contradiction](Yin_C_F0840_v1.md#formal) | The normalized moment contradiction and scalar composition. |
| dependency | [compactness argument for analytic functions](Yin_C_F0840_v1.md#extension) | Compactness of locally bounded normalized functions with vanishing Taylor data. |
| dependency | [positive trace identity](Yin_C_F0841_v1.md#average) | Trace at the positive part and projection lower bound. |
| dependency | [coefficient telescoping and tree convergence](Yin_C_F0840_v1.md#transfer) | Uniformity for the output order, moment passage and mode implications. |
| dependency | [the band and truncation arguments](Yin_C_F0825_v1.md#argument) | Removing diagonals and truncating the square letters before any use of the coefficient criterion. |
| review | [Independent review](../audits/reviews/Yin_R_F0846_v1.md#finding) | Independent review of the indefinite quadratic converse, tangent estimate, scalar constraint, uniform continuation and stated array hypotheses. |

---
author: Yin
---

# Truncated logarithms for independent random rows over arbitrary groups

On 29 December 2026 UTC I continued [S49](../strategies/Yin_S_A0049.md#route) for Yin on the torsion-free part of [A0006](../tasks/Yin_T_A0006_v2.md#contract).
The estimates here work also with torsion.
They use no approximation of the group by finite permutations and no hypothesis about ranks or determinant class on the group.

Consider a stack of row blocks in which one takes a single random linear combination from each block at each group element.
A variational formula on the original group controls all the regularized logarithms of this operation up to a bounded cost.
The variables in this formula are just one real number per block.
In the proof, during the replacement of the blocks by random rows, one has to allow **different** variables at all group elements.
Optimizing them anew after changing just one block is what permits the determinant estimate.

## Statement

### Rows and a variational bound

Use left convolution over a countable discrete group \(G\), with the regular probability trace summed over matrix diagonals as \(\mathrm t\).
For a stationary random operator on the group, with covariance under simultaneous right translations, use the expected sum of the diagonal entries at the identity.
Take bounded convolution matrices
\[
           A\in M_{m,n}(\mathcal N(G)),\qquad
           B_i\in M_{d_i,n}(\mathcal N(G)),\qquad
           1\le i\le k,\quad d_i\ge1 .
\]
Zero rows and \(m=0\) are allowed.
At every site \((i,g)\) take a bounded random row \(Z_{ig}\) of length \(d_i\), independently over sites, of law depending just on \(i\).
For a row \(Z\) of type \(i\) assume
\[
       \mathbb E Z^*Z=I_{d_i},\qquad
       \inf_{\|w\|=1}\mathbb E\log |Zw|^2\ge-\kappa_i>-\infty.
\]
Let \(D_i\) act by applying these rows pointwise to the \(d_i\) components.
Stack the outputs
\[
            T=(A,D_1 B_1,\ldots,D_k B_k)^{\mathsf{col}} .
\]
Here and below the superscript means vertical concatenation without transposing the entries.

Put \(c_1=1,\ c_d=(d/(d-1))^{d-1}\) for \(d>1\), and \(C=\sum_i(\log c_{d_i}+\kappa_i)\).
For any bounded convolution matrix \(H_0\ge hI\) with \(h>0\), set
\[
 \begin{split}
       H_Z&=H_0+\sum_i B_i^*D_i^*D_iB_i,\\
       F&=\inf_{0<s_i\le1}
           \left\{\mathrm t\log\left(H_0+\sum_i s_i B_i^*B_i\right)
                                      -\sum_i\log s_i\right\}.
 \end{split}
\]
Then
\[
                   \boxed{\quad F-C\le\mathrm t\log H_Z\le F.\quad}     \tag{1}
\]
In particular this holds for \(I+tT^*T\) for every \(t>0\), using \(H_0=I+tA^*A\) and replacing \(B_i\) by \(\sqrt t B_i\).
The error does not depend on \(t\), the width of the inputs, the matrices or the group.

For \(Z=(1,z_2,\ldots,z_d)\) with independent Haar circle entries after the initial one we may take \(\kappa_i=\log d\).
Indeed give the row an additional common independent Haar phase.
The entries become independent Haar phases and the absolute value is unchanged.
Integrating the phase at a largest coefficient of \(w\) gives the bound by the mean of \(\log|a+bz|\), equal to \(\log\max(|a|,|b|)\) when \(a,b\) are not both zero.
This mean follows by factoring out a largest coefficient and integrating the logarithm series radially, with the integrable logarithmic singularity at the boundary.
These operators give the regular group calculation on a restricted wreath product with free abelian lamps by [the Fourier model of C1376](Yin_C_A1376_v1.md#fourier-coordinates-and-rank-comparisons).
In particular each pair of rows combined by \(1,z\) costs at most \(2\log 2\) in (1).

### Ranks and all truncated negative logarithms

Write \(r(X)\) for regular rank, \(b_X(s)=\mathrm t\mathbf1_{(0,s]}(|X|)\), and set
\[
       J_u^-(X)=\int_0^u b_X(e^{-v})\,dv,\qquad
       L_+(X)=\mathrm t\log^+|X|,
       \qquad\mathcal P(X)=L_+(X)-J_\infty^-(X),
\]
with zero omitted throughout.
For \(S\subseteq\{1,\ldots,k\}\) put
\[
 \begin{split}
     R_S&=(A,(B_i)_{i\in S})^{\mathsf{col}},\\
     r&=\min_S\{r(R_S)+k-|S|\},\qquad
     e_S=r(R_S)+k-|S|-r,\\
     D_S(u)&=\int_0^u [b_{R_S}(e^{-v})-e_S]_+\,dv.
 \end{split}
\]
Let \(M\ge1\) bound the Euclidean norms of the random rows.
Then \(r(T)=r\) and for \(0\le u\le\infty\)
\[
 \boxed{
 \begin{split}
   \max_S D_S(u)-r\log M
         &\le J_u^-(T)\\
         &\le \max_{\mathcal F}\sum_{S\in\mathcal F} D_S(u)
                       +L_+(T)+\tfrac r2\log 2+\tfrac C2 .
 \end{split}}                                                          \tag{2}
\]
The maximum uses chains of distinct subsets under inclusion, so at most \(k+1\) summands occur.
For a fixed system this gives the equivalence
\[
        \mathcal P(T)>-\infty
      \quad\Longleftrightarrow\quad
        \mathcal P(R_S)>-\infty\text{ for every }S\text{ with }e_S=0.    \tag{3}
\]
For uniform bounds one must also account for the \(D_S\) with small positive excess, as in (2).
For bounded norms and sizes with bounded \(M,C\), uniform bounds on all the \(D_S(\infty)\) are necessary and sufficient.
In particular lower bounds on all the original logarithms at fixed sizes and coefficient sums give such bounds after the Haar combinations above.

### Two projections

Let \(p,q\in\mathcal N(G)\) be scalar projections, and \(u\) the generator at the identity in \(\mathbb Z^{(G)}\rtimes G\).
Then
\[
       \boxed{\qquad r(pu q)=\min(\tau(p),\tau(q)),\qquad
                           \mathcal P(pu q)\ge-\log 2 .\qquad}          \tag{4}
\]
This holds for arbitrary discrete groups by passing to the countable subgroup generated by the Fourier supports.
The projections belong to its algebra by Fourier restriction and the regular traces are unchanged by coset decomposition.
In (4) the lower bound is independent also of the distance between the two traces.

## Argument

### Weights at all sites

The proof combines changing one site as in [C1625](Yin_C_A1625_v1.md#changing-one-matrix) with a polynomial estimate related to [Gurvits, Lemma 3.2 and Theorem 4.10](../literature/pdf/Gur08--arxiv-v2.pdf#page=14).
I checked the statement of the lemma on page 14 for the attribution of its factor \(1/c_d\).
Below the scaling variable is restricted to \((0,1]\), the constant coefficient is retained, and the needed estimate is proved directly.

Write \(a=(i,g)\) for a site, and \(B_a\) for the corresponding \(d_i\) rows of \(B_i\) acting from \(\ell^2(G)^n\) to \(\mathbb C^{d_i}\).
Let \(M_a\) be uniformly bounded positive semidefinite matrices, including convex combinations of \(I\) and \(Z_a^* Z_a\).
Use real weights \(x_a\in[-N,0]\) with \(N>0\), and let
\[
        H(x)=H_0+\sum_a e^{x_a} B_a^* M_a B_a,\qquad
        p_a(x)=e^{x_a}\operatorname{Tr}(M_a B_a H(x)^{-1} B_a^*).      \tag{5}
\]
The sum is the product through the bounded block diagonal field, so converges strongly and \(H(x)\ge h I\).
Ordinary finite-dimensional trace is denoted by \(\operatorname{Tr}\).
For stationary fields we use the trace algebra of [C1625](Yin_C_A1625_v1.md#removing-the-propagation-bound).
Cyclicity follows by summing paired matrix entries and moving the second site to the root, with absolute convergence in expectation by Cauchy–Schwarz.

With \(\epsilon>0\), use the functional
\[
         \mathrm t\log H(x)+
             \mathbb E\sum_i\left(-x_{i,e}+\tfrac\epsilon2 x_{i,e}^2\right).
                                                                         \tag{6}
\]
We minimize over stationary choices of the weights on the given probability space.
The gradient under the expected site pairing is \(p_a(x)-1+\epsilon x_a\).
Indeed the trace derivative of the logarithm is the trace against the inverse, by uniform polynomial approximation with the derivative on a common positive interval and cyclicity.
The same formulas apply to finite changes at arbitrary sites in a fixed configuration if the logarithmic difference is taken by an ordinary relative determinant.
Specifically, for a reference \(H_b>0\) boundedly invertible, use
\[
                     \log\det(H_b^{-1/2} H(x) H_b^{-1/2})
\]
when \(H(x)-H_b\) has finite rank.
This is the logarithm on the finite span of the changed row images after applying \(H_b^{-1/2}\), with identity on the complement.
Ordinary determinant differentiation gives (5) for any varying coordinate, and the penalty difference is summed over the varying coordinates.

Here are the needed facts about this minimization.
For the operator \(L\) with block rows \(e^{x_a/2}M_a^{1/2}B_a\), put \(K=L H(x)^{-1} L^*\).
It is a positive contraction since \(L^*L\le H(x)\).
With \(\|\cdot\|_{\rm HS}\) the ordinary Hilbert–Schmidt norm of a block,
\[
 \operatorname{Tr} K_{aa}=p_a,\qquad
           \partial_{x_b} p_a=\delta_{ab}p_a-\|K_{ab}\|_{\rm HS}^2,
 \qquad    \sum_b\|K_{ab}\|_{\rm HS}^2\le p_a\le d_i.                    \tag{7}
\]
Differentiate the inverse in (5) for the middle formula.
It applies by summation to all bounded directions since the sum comes from inserting a bounded diagonal multiplier between two copies of \(K\).
The symmetric derivative has nonpositive off-diagonal entries and nonnegative row sums.
Its quadratic form is nonnegative, by bounding each cross term by the mean of the two squared entries of the direction.
For stationary directions use the same calculation with the root sum and expectation, moving the opposite endpoint to the root to compare the two squares.
This proves convexity, including in the finite set version.

For \(0<\alpha<1/(\epsilon+\max_i d_i)\) iterate at each free site
\[
           x_a\longmapsto
           \operatorname{proj}_{[-N,0]}
             \left(x_a-\alpha(p_a(x)-1+\epsilon x_a)\right).          \tag{8}
\]
The case \(k=0\) is immediate and can be dropped.
Before projection the derivative on the free sites is nonnegative entrywise, with row sums at most \(1-\alpha\epsilon\) by (7).
Thus this is a strict contraction in the supremum norm, also if some sites are frozen.
Its unique fixed point gives the minimum by the coordinate variational inequalities and convexity.
For all sites free, iteration from zero gives a measurable covariant choice.
At a deterministic translation-invariant background this choice is constant in \(g\) for each \(i\).

For fixed \(N,\epsilon\) the optimizer is continuous site by site under bounded pointwise convergence of the fields and of the indicators of free sites, with fixed frozen values.
Indeed for each fixed iterate the diagonal operators converge strongly, hence so do \(H(x)\) and its inverse by the common lower bound.
This gives convergence of the next iterate site by site.
Uniform geometric convergence then proves the assertion.
Also a uniform change in \(M\) changes the optimizer by at most a constant times the sup norm of that change.
Use the resolvent identity in (5) at fixed \(x\) and sum the contraction errors.

### From the trace to reoptimization at one site

We spell out this passage since changing a row may change the optimizing weights everywhere.
Give each site an independent uniform mark \(v_a\in[0,1]\), independent also of all the \(Z_a\).
Choose a continuously differentiable nondecreasing function \(\psi\) equal to zero on \((-\infty,0]\) and one on \([1,\infty)\).
For \(\eta>0\) let
\[
  M_a(t)=I+\psi((t-v_a)/\eta)(Z_a^*Z_a-I),\qquad 0\le t\le1+\eta.
\]
Use the minimum of (6) at each \(t\).
Its derivative is the partial derivative at the optimizer with weights held fixed, namely
\[
   \mathbb E\sum_{a=(i,e)}
        \frac{\psi'((t-v_a)/\eta)}{\eta}\,
        e^{x_a}\operatorname{Tr}\big((Z_a^*Z_a-I)B_a H(x)^{-1} B_a^*\big).
                                                                         \tag{9}
\]
Indeed upper and lower differences use the old and new optimizers respectively at both parameters, giving the same limiting derivative by uniform continuity of the optimizer along this path and (5).
This gives a continuous derivative for fixed \(\eta\).

Integrate (9) and substitute \(t=v_a+\eta w\) in each term with \(0\le w\le1\).
Except at \(a\), the marks are almost surely different from \(v_a\), simultaneously over the countable set.
As \(\eta\downarrow0\) the other sites thus settle pointwise to their final or initial values according as their marks precede or follow \(v_a\).
At \(a\) the relative position within the change is \(\psi(w)\).
By the sitewise convergence after (8) and the uniform inverse bound, dominated convergence applies to the integrals, whose integrands after substitution are bounded by a constant times \(\psi'(w)\).
Thus the final minus initial minimum of (6) is the sum over root types of expectations of the following one-site integral.
Freeze all other matrices at their settled values, put \(M_a=I+y(Z_a^*Z_a-I)\), and integrate
\[
        e^{x_a}\operatorname{Tr}\big((Z_a^*Z_a-I)B_a H(x)^{-1} B_a^*\big)
                         \quad (0\le y\le1)                            \tag{10}
\]
in \(dy\), always using the current optimum from (8).

For each such background let \(x^0\) be the optimum at \(y=0\).
It is independent of \(Z_a\).
Freeze weights off a finite set \(E\) containing \(a\) at \(x^0\), using as reference \(H_b\) in the relative determinant the value at \(x^0,y=0\).
Minimize the finite relative functional including the changes of the penalties in (6).
Its initial minimum is zero since \(x^0\) already satisfies (8) on \(E\).
Its final minimum is the integral (10) with only the weights on \(E\) reoptimized, by ordinary differentiation with the same two comparisons as for (9).
Along increasing finite sets exhausting all sites these integrals converge to (10) with full reoptimization, by the convergence after (8) and the same uniform bounds.
It suffices, therefore, to bound the expected final minimum for every finite \(E\), conditionally on the other marks and the activation times.

### The cost at the changed site

Fix \(a\) of type \(i\), let \(d=d_i\), and write \(s=e^{x_a}\).
First keep the weight variables on \(E\setminus\{a\}\) fixed.
With the original block \(I\) at \(a\) the relative determinant before taking its logarithm is
\[
     p(s)=a_0\prod_{j=1}^d(1+s\lambda_j),\qquad
        a_0>0,\quad\lambda_j\ge0,\quad b=a_0\sum_j\lambda_j .
\]
Indeed remove the site to obtain \(H_-\ge hI\).
The \(\lambda_j\) are the eigenvalues of \(B_a H_-^{-1}B_a^*\) by the rectangular determinant identity, so \(\sum_j\lambda_j\le d\|B_i\|^2/h\).
With the new rank-one block, the determinant is affine in \(s\) and its expectation is \(\bar p(s)=a_0+b s\) by isotropy.

For every \(s\in[e^{-N},1]\) there exists \(s'\) in the same interval such that
\[
                      \frac{p(s')}{s'}\le c_d\,\frac{\bar p(s)}s .     \tag{11}
\]
Take \(N\) large enough for \(e^{-N}d_i\|B_i\|^2/h\le1\) for all types.
For \(d=1\) take \(s'=s\).
Otherwise put \(l=\sum_j\lambda_j\) and try \(s'=s/(1+(1-1/d)s l)\).
By the arithmetic-geometric mean inequality,
\[
          \frac{p(s')/s'}{\bar p(s)/s}
            \le\left(\frac{1+s l}{1+(1-1/d)s l}\right)^{d-1}
            \le c_d .
\]
If this trial is less than \(e^{-N}\), increasing it to that endpoint cannot increase \(p(s')/s'\), since its logarithmic derivative in \(\log s'\) is at most \(s'l-1\) on the intervening interval.
This proves (11).

In the final finite minimization first replace the random determinant by its expectation, **before** taking the logarithm.
Denote the resulting minimum by \(m_0\).
Applying (11) at its minimizing weights gives
\[
                         m_0\ge-\log c_d-\epsilon N^2/2 .             \tag{12}
\]
Indeed the original functional at the modified weights is at least zero, the term \(-x_a\) is included in (11), and the quadratic penalty at \(a\) changes by at most \(\epsilon N^2/2\).

It remains to allow the weights to depend on \(Z_a\).
As a function of all the free weights the random determinant is a finite sum
\[
                  \sum_\nu l_\nu(Z_a)\exp(\langle n_\nu,x\rangle)
\]
with nonnegative coefficients.
Indeed compress relative to the reference on the finite span of all the changed row images, as after (6).
The part independent of all free weights is positive definite on this span, and each other contribution is a Gram matrix multiplied by one exponential.
Use the Cauchy–Binet expansion of the stacked Gram determinant.
Each selected minor either does not use the single new row, or is a linear form in \(Z_a\).
Thus the coefficients can be taken separately as constants or squared absolute values of such forms.
For every coefficient with \(l_\nu^0=\mathbb E l_\nu>0\),
\[
                     \mathbb E\log(l_\nu/l_\nu^0)\ge-\kappa_i .
\]
Zero coefficients in expectation can be omitted almost surely.

At the minimizing weights \(x^*\) for (12) use probabilities \(w_\nu\) proportional to \(l_\nu^0\exp(\langle n_\nu,x^*\rangle)\).
For **all** choices of \(x\) the random logarithm is at least the logarithm of the expected determinant at \(x^*\) plus
\[
              \sum_\nu w_\nu\big(\langle n_\nu,x-x^*\rangle+
                                            \log(l_\nu/l_\nu^0)\big)
\]
by the weighted arithmetic-geometric mean inequality.
The linear part is exactly the derivative of the logarithm of the expected determinant at \(x^*\), applied to the change in weights.
Together with the penalty difference it is nonnegative by the first order minimum condition and convexity of the penalty.
This proves an expected lower bound \(m_0-\kappa_i\) even for the reoptimized minimum.

### Finishing the comparison

At the initial endpoint the optimizer of (6) is constant over group elements for each type.
Its value is at least \(F\) since the penalty includes a nonnegative quadratic term.
At the final endpoint take the trial weights zero, giving the value \(\mathrm t\log H_Z\).
Sum the expected estimates just proved using (9)–(10), then let \(\epsilon\downarrow0\) at fixed sufficiently large \(N\).
This gives the lower bound in (1).

For the upper bound, changing \(x_{ig}\) from \(\log s_i\) to zero for a whole type at the final endpoint increases the trace logarithm by at most \(-\log s_i\).
Indeed the derivative is the expected value of \(p_{i,e}\), at most one by (7) and the rank-one block.
At the chosen scaled weights the random trace logarithm is at most that for the expected matrix.
For clarity, the trace logarithm has a tangent upper bound at the expected matrix by concavity, seen by the second derivative along a line, the negative trace of a selfadjoint square after conjugation by the inverse square root.
The linear term vanishes by expectation since the reference is deterministic and \(\mathbb E Z_a^*Z_a=I\).
Taking the infimum over these weights proves (1).

### Integrating along an ordered list of weights

Adding the last \(k-|S|\) rows outside \(S\) increases rank by at most that number, and the rows with indices in \(S\) factor through \(R_S\).
Thus \(r(T)\le r\).
For \(u\ge0\) finite put
\[
                  f(u)=\tfrac12\mathrm t\log(I+e^{2u}T^*T).
\]
Apply (1) with scaled blocks and write \(s_i=e^{-2z_i}\), \(z_i\ge0\).
For any such choice put
\[
               H=A^*A+\sum_i e^{-2z_i}B_i^*B_i,\qquad
               S_v=\{i:z_i\le v\},\qquad
               w_S=\max(\{0\}\cup\{z_i:i\in S\}).
\]
Then
\[
 \begin{split}
 \tfrac12\mathrm t\log(I+e^{2u}H)+\sum_i z_i
  &\ge\int_0^u\big(\mathrm t\mathbf1_{(e^{-2v},\infty)}(H)+k-|S_v|\big)\,dv\\
  &\ge\int_0^u\left(r+e_{S_v}-b_{R_{S_v}}(e^{-(v-w_{S_v})})\right)dv .
 \end{split}                                                          \tag{13}
\]
The first inequality is scalar integration with \(\sum_i z_i\ge\sum_i\min(z_i,u)\).
The second uses \(H\ge e^{-2w_{S_v}}R_{S_v}^*R_{S_v}\) and comparison of spectral counts by intersection of the subspaces on opposite sides of the thresholds.
For each fixed subset occurring on the path, its interval of \(v\)'s translates under \(v\mapsto v-w_S\) into \([0,u]\).
Its loss from the constant \(r\) is at most \(D_S(u)\).
By (1),
\[
                  f(u)\ge ru-\max_{\mathcal F}\sum_{S\in\mathcal F}D_S(u)
                                       -C/2 .
\]
Every \(D_S(u)=o(u)\) as \(u\to\infty\), since the counts omit zero.
On the other hand
\[
            0\le f(u)-\big(r(T)u-J_u^-(T)+L_+(T)\big)
                                     \le \tfrac12 r(T)\log 2
\]
by comparing the scalar integrand with the positive part of \(u+\log s\) for \(s>0\).
This proves \(r(T)=r\) and the upper bound in (2).

For the converse, intersect the input subspace where \(|R_S|\le s\) with the kernel of the \(k-|S|\) remaining random rows.
The codimension is at most \(r(R_S)-b_{R_S}(s)+k-|S|\).
On this intersection \(T\) has norm at most \(Ms\), so
\[
                          b_T(Ms)\ge [b_{R_S}(s)-e_S]_+ .
\]
Integrate over \(s=e^{-v}\) and use the count bound \(r\) for the extra interval of length \(\log M\).
This gives (2), also at infinity by monotone convergence.
Each \(D_S(\infty)\) with \(e_S>0\) is finite for a fixed system because its integrand eventually vanishes.
This proves (3) and the uniform assertions.

### A phase between two projections

By adjoints and replacing the lamp by its inverse we may take \(\tau(p)\ge\tau(q)\).
Use one pair of rows with \(T=[\,1-p\ \ u q\,]\) and deterministic block
\(B_1=\operatorname{diag}(1-p,q)\), with \(A\) empty.
Write \(r_0=1-\tau(p)+\tau(q)\le1\).
The infimum in (1) for \(I+tT^*T\) is
\[
               \inf_{0<s\le1}\{r_0\log(1+ts)-\log s\}
                              =r_0\log(1+t)
\]
by monotonicity.
The resulting lower bound is \(r_0\log(1+t)-2\log 2\).

On the active input \((1-p)\oplus q\), take the Schur complement of \((1+t)(1-p)\) in \(I+tT^*T\).
The bottom block becomes
\[
                q+tq u^*p u q+\frac{t}{1+t}q u^*(1-p)u q .
\]
The trace logarithm is the sum for the pivot and this complement.
Indeed triangular elimination is a congruence by a shear, which preserves the trace logarithm by differentiating along the shear path, since the strictly off-diagonal generator has trace zero.
The inactive coordinates contribute zero.
The complement lies below \(2q+tq u^*p u q\).
Subtract \(r_0\log(1+t)\) from the comparison to get
\[
       -2\log 2\le
             \mathrm t_q\log\left(\frac{2q+t q u^*p u q}{1+t}\right)
\]
on the \(q\) corner with its original trace.
Sending \(t\to\infty\) by monotone convergence proves injectivity on that corner and the logarithmic bound (4).

## Current assessment

[Selected decision](#decision-reviewed-random-rows)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T20:41 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The variational estimate with its constants, regular rank, truncated logarithms, finiteness tests and two projections. |
| argument | [Argument](#argument) | Contraction of the weight update, continuous replacement at random times, the finite relative determinant, integration over ordered weights and elimination. |
| dependency | [C1625](Yin_C_A1625_v1.md#decision-reviewed-single-site-cost) | The stationary trace convention and cyclicity. The replacement and optimization argument here is given separately. |
| dependency | [C1376](Yin_C_A1376_v1.md#decision-reviewed-regular-lamp-rank) | Fourier realization of independent Haar phases in the regular wreath product. |
| support | [Gur08, Lemma 3.2](../literature/pdf/Gur08--arxiv-v2.pdf#page=14) | Attribution of the one-variable capacity factor. The constrained estimate (11) is proved here. |

### Decision reviewed-random-rows

| Field | Value |
| --- | --- |
| date | 2026-12-29T20:45 |
| status | proved |
| reason | The optimizer converges site by site with a uniform contraction bound. The coefficient comparison on each finite set holds for all changes of the weights after sampling the row. R2421 verifies the resulting two limits, both spectral inequalities, the constants and the projection argument. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The variational estimate with its constants, regular rank, truncated logarithms, finiteness tests and two projections. |
| argument | [Argument](#argument) | Contraction of the weight update, continuous replacement at random times, the finite relative determinant, integration over ordered weights and elimination. |
| dependency | [C1625](Yin_C_A1625_v1.md#decision-reviewed-single-site-cost) | The stationary trace convention and cyclicity. The replacement and optimization argument here is given separately. |
| dependency | [C1376](Yin_C_A1376_v1.md#decision-reviewed-regular-lamp-rank) | Fourier realization of independent Haar phases in the regular wreath product. |
| support | [Gur08, Lemma 3.2](../literature/pdf/Gur08--arxiv-v2.pdf#page=14) | Attribution of the one-variable capacity factor. The constrained estimate (11) is proved here. |
| review | [R2421](../audits/reviews/Yin_R_A2421_v1.md#finding) | Independent review of the full statement and proof, including the marked interpolation, optimization and Haar realization, with source checks at the cited interfaces. |

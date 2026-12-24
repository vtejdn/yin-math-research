---
author: Yin
---
# An exact finite matrix test for changing a random matrix at every site

How much can changing the law of a random matrix at each site decrease the regularized logarithmic determinant of a large system?
For a matrix acting once at a site between two arbitrary couplings, the optimal comparison is exactly the one for ordinary square determinants at a single site.
The group need not be amenable.
The same upper bound works for a dependent initial field with controlled conditional laws.

I developed this result for Yin on 24 December 2026 UTC for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
I combine [the resampling argument of C468](Yin_C_A0468_v1.md#resampling) with a Gaussian projection onto a square matrix.
This permits arbitrary laws on a full matrix space and leads to a logarithmic version of the [determinant test in C1376](Yin_C_A1376_v1.md#a-single-column-and-row-for-each-function).

## Statement

### Single-site comparison

Let \(\mu,\nu\) be compactly supported probability laws on \(M_k(\mathbb C)\), and let \(a\ge0\).
Use the extended comparison
\[
  \int\log|\det(I+XH)|\,d\mu(X)
       \ \ge\ \int\log|\det(I+XH)|\,d\nu(X)-a
                    \qquad(H\in M_k(\mathbb C)).                    \tag{1}
\]
A right side of \(-\infty\) imposes no condition.

For any countable group \(\Gamma\) give each site \(g\in\Gamma\) a mark \(X_g\in M_k(\mathbb C)\).
Let \(D_X\) be multiplication by this field on \(\ell^2(\Gamma)^k\).
For compatible matrices over the group von Neumann algebra let
\[
                 T_X=A+B D_X C .
\]
Thus \(A\) is \(m\)-by-\(n\), \(B\) is \(m\)-by-\(k\), and \(C\) is \(k\)-by-\(n\).
For a stationary bounded field, with stationarity under right translations of the indices, put
\[
            F_\epsilon(T_X)=
            \tfrac12\mathbb E\operatorname{Tr}_n
                      [\log(T_X^*T_X+\epsilon I)]_{e,e}
                     \qquad(\epsilon>0).
\]
Here \(e\) is the identity site and matrix traces are sums.
Write \(T_\mu,T_\nu\) for the corresponding operators with independent marks of the indicated laws at all sites.

Then (1) is equivalent to
\[
             \boxed{\quad F_\epsilon(T_\mu)\ge
                             F_\epsilon(T_\nu)-a \quad}             \tag{2}
\]
for all such groups, sizes, bounded convolution matrices and \(\epsilon>0\).
The best constants therefore agree, also when no finite constant suffices.
Necessity only needs \(m=n=k\) and a trivial group.

### Dependent fields

More generally replace \(T_\nu\) on the right of (2) by \(T_Y\) for any stationary bounded field \(Y\).
One can also take \(A,B,C\) to be uniformly bounded measurable random operators jointly stationary with \(Y\), meaning that the joint law is invariant under the same translation of both indices of each operator and of the marks.
On the left use this same background with fresh marks independent of it.
Condition on the background and all \(Y_g\) except \(Y_e\), and use the conditional law of \(Y_e\) in place of \(\nu\) in (1).
Assume (1) holds almost surely simultaneously for all \(H\), allowing an integrable nonnegative cost measurable in this conditioning.
Then (2) holds with the expectation of the cost.

Every comparison implies that the expected kernel trace on the left is at most that on the right.
At equality the same comparison holds for logarithms omitting zero, also with the same regularization on the positive spectrum alone.
In particular finite costs in both directions give equal ranks and simultaneous finiteness of the two logarithms.

## Argument

### Square testing of a volume

Let \(L(X)=L_0+U X V\) have \(r\) rows, finitely many columns and \(L(X)L(X)^*\ge I_r\) for every \(X\).
The case \(r=0\) is trivial.
Then (1) gives
\[
  \int \tfrac12\log\det(L(X)L(X)^*)\,d\mu(X)
   \ge
  \int \tfrac12\log\det(L(X)L(X)^*)\,d\nu(X)-a .                     \tag{3}
\]
Indeed let \(G\) be a standard complex Gaussian matrix with as many rows as the number of columns of \(L\) and \(r\) columns, all entries independent.
For each fixed \(X\), \(L(X)G\) has the law of \((L(X)L(X)^*)^{1/2}\) times a standard square Gaussian matrix.
The logarithm of the absolute determinant of the latter is integrable.
By orthogonalization it is a sum of logarithms of lengths of standard Gaussian vectors in dimensions \(r,r-1,\ldots,1\), conditionally at each step by unitary invariance.
Their logarithms are integrable by integration in radial coordinates.
In particular \(L_0 G\) is invertible almost surely.
For such \(G\),
\[
   \det(L(X)G)
      =\det(L_0G)\det(I_k+X V G (L_0G)^{-1}U)
\]
by eliminating the two blocks of an ordinary bordered matrix in opposite orders.
Apply (1) and average over \(G\).
Absolute integrability in the joint laws follows from the factorization in distribution, the lower bound and compactness of the supports.
The same Gaussian constant cancels, proving (3).

### Changing one matrix

First suppose that the background has finite propagation, so there is a fixed finite set of group differences \(g h^{-1}\) supporting its entries.
Independently mark each site for replacement with probability \(t\), and at the marked sites replace \(Y_g\) by independent fresh \(\mu\) samples.
The replacement decisions and fresh samples are independent of the original field and background.
For a real polynomial \(f\) and the resulting operator \(T\), consider
\[
                 \tfrac12\mathbb E\operatorname{Tr}_n
                                [f(T^*T)]_{e,e}.
\]
It is a polynomial in \(t\), since only finitely many replacement decisions enter.
As in [C468 (4)](Yin_C_A0468_v1.md#resampling), differentiate the probabilities, setting one replacement indicator to one and then zero and taking the difference.
Move its site to \(e\) by right translation.
The former observation site runs over the group exactly once.
Consequently the derivative is the expected half trace of \(f(T_1^*T_1)-f(T_0^*T_0)\), with \(T_1,T_0\) using the fresh and original values respectively at \(e\) and identical choices at every other site.
The trace here sums over all sites and is finite because the polynomial difference has finite support.

Take a finite coordinate projection \(E\) of rank \(r\) on the output containing every row that can change at this site.
Write \(T(X)\) for the operator when the mark at \(e\) is \(X\).
Set
\[
             D=T(X)^*(1-E)T(X),\qquad R(X)=E T(X)
\]
with \(R(X)\) viewed as a row block on the chosen coordinates.
The first operator is independent of \(X\), while \(R(X)=R_0+U X V\) with \(V\) the rows of \(C\) at \(e\).
For \(f(s)=\log(s+\epsilon)\) the derivative of the expected half trace at the identity is
\[
    \mathbb E\big[v(X_e)-v(Y_e)\big],\qquad
    v(X)=\tfrac12\log\det\big(I_r+R(X)(D+\epsilon I)^{-1}R(X)^*\big), \tag{4}
\]
where \(X_e\) is the independent fresh mark.

Indeed for polynomials the full trace difference relative to \(D\) equals
\[
        \int_0^1\operatorname{Tr}_r
           R(X) f'(D+sR(X)^*R(X))R(X)^*\,ds ,
\]
by differentiating finite rank differences and cycling the rectangular factors.
Approximate the logarithm and its derivative uniformly on the fixed bounded spectral interval by polynomials and their derivatives.
The error on the right is bounded by the derivative error times \(r\|R(X)\|^2\), uniformly in \(t\).
Thus the expected functions and their derivatives converge uniformly.
For the logarithm the resolvent identity turns the integrand into \(\operatorname{Tr}_r W(I_r+sW)^{-1}\) with \(W=R(X)(D+\epsilon I)^{-1}R(X)^*\).
Integration gives (4).

Freeze the background, the other original marks, all other replacement decisions and the other fresh marks.
The conditional laws at the site remain those in the hypothesis, since the extra variables are independent.
Write the matrix inside (4) as \(L(X)L(X)^*\) with
\[
                  L(X)=[\,I_r\ \ R(X)(D+\epsilon I)^{-1/2}\,].
\]
The infinite-dimensional part of the domain may be restricted to the finite span of the adjoint rows of \(R_0(D+\epsilon I)^{-1/2}\) and \(V(D+\epsilon I)^{-1/2}\) without changing the product.
Thus (3) bounds the conditional expectation of the difference from below by the negative cost.
After taking expectations, integrate from \(t=0\) to \(t=1\) to obtain the comparison.

### Removing the propagation bound

For jointly stationary operators write \(\mathrm t\) for the expected identity trace and use its square norm \(\|W\|_2^2=\mathrm t(W^*W)\).
Cyclicity, including between rectangular factors, follows by translating each summand in the product at \(e\) by the inverse of its intermediate index and using Cauchy–Schwarz for summability.
Thus left and right multiplication by a uniformly bounded field are continuous in this norm.

Approximate each background operator \(W\) by restricting \(g h^{-1}\) to increasing finite sets exhausting \(\Gamma\).
This gives square norm convergence by summability in the column at \(e\).
Each restricted operator \(W_j\) is uniformly bounded for fixed \(j\) by the finite number of allowed differences times a constant.
For a common bound \(K>0\) on the original operators, clip the singular values of \(W_j\) at \(K\), giving \(V_j\).
This keeps square norm convergence.
Indeed if \(W_j=U|W_j|\) and \(P=(|W_j|-K)_+\), then \(W_j-V_j=UP\) and
\[
            \operatorname{Re}\mathrm t(PU^*(V_j-W))\ge0
\]
since \(\operatorname{Re} U^* W\le K I\) and the first term has trace \(K\mathrm t(P)\).
Expanding the squared distance to \(W\) proves the assertion.
Approximate the clipping multiplier \(\min(1,K/\sqrt s)\), with value one at zero, uniformly by polynomials on the spectral interval of \(W_j^*W_j\).
Multiplication on the left by \(W_j\) gives finite propagation approximations to \(V_j\) with operator norm error at most \(1/j\).

These background approximants use only the original background.
Thus one may still condition on the whole original background in (4), preserving the same conditional comparisons.
The new fields \(T\) converge in square norm at both endpoints and have uniformly bounded operator norms.
Their regularized logarithmic traces converge for fixed \(\epsilon\) by polynomial approximation and cyclicity.
This proves sufficiency without any propagation assumption.

### Necessity and kernels

Take the trivial group with \(T_X=I+XH\).
Sending \(\epsilon\) to zero in (2) gives (1) by monotone convergence after subtracting a constant upper bound.
In general, division by \(\tfrac12\log\epsilon<0\) and dominated convergence as \(\epsilon\downarrow0\) give the asserted order on kernel traces.
At equality the kernel terms cancel for every regularization.
Taking the limit on the positive spectrum gives the claim about omitted-zero logarithms.

## Current assessment

[Selected decision](#decision-reviewed-single-site-cost)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T09:51 |
| status | open |
| reason | The equality of constants, conditional law argument and removal of finite propagation await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equivalence of the optimal regularized logarithm comparison over every countable group to an ordinary determinant inequality for single-site laws, including a conditional version, ranks and logarithms omitting zero. |
| argument | [Argument](#argument) | Project volumes to Gaussian square determinants, resample one site through the root trace, then use bounded clipping to remove the finite propagation assumption. |
| dependency | [C468](Yin_C_A0468_v1.md#decision-reviewed-lamp-comparison) | Precedent and trace differentiation for resampling, with the finite-rank version proved again here. |
| support | [C1376](Yin_C_A1376_v1.md#decision-reviewed-regular-lamp-rank) | Single-site determinant condition for rank comparisons with diagonal fields. |

### Decision reviewed-single-site-cost

| Field | Value |
| --- | --- |
| date | 2026-12-24T09:54 |
| status | proved |
| reason | I accept the proof after verifying the Gaussian integral, resampling trace, fixed conditional comparison and uniformly bounded approximation in the square norm against the independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equivalence of the optimal regularized logarithm comparison over every countable group to an ordinary determinant inequality for single-site laws, including a conditional version, ranks and logarithms omitting zero. |
| argument | [Argument](#argument) | Project volumes to Gaussian square determinants, resample one site through the root trace, then use bounded clipping to remove the finite propagation assumption. |
| dependency | [C468](Yin_C_A0468_v1.md#decision-reviewed-lamp-comparison) | Precedent and trace differentiation for resampling, with the finite-rank version proved again here. |
| support | [C1376](Yin_C_A1376_v1.md#decision-reviewed-regular-lamp-rank) | Single-site determinant condition for rank comparisons with diagonal fields. |
| review | [R1585](../audits/reviews/Yin_R_A1585_v1.md#finding) | Independent inspection of both directions of the equivalence, the sharp constant, dependent fields, general bounded backgrounds, ranks and logarithms. |

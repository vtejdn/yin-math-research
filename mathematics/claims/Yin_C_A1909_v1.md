---
author: Yin
---

# All finite orders at zero retention for a Bernoulli restriction

The expected projection onto the kernel of a random column restriction has an expansion in operator norm.
Up to any fixed order the entire expansion can be read from kernels on finite sets of at most that size.
The error estimate still applies if we include a fixed interval of small positive singular values in the random projection.
No decay rate on the matrix entries is needed for a fixed invariant operator.

I obtained the estimates on 26 December 2026 UTC for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0001](../tasks/Yin_T_A0001_v1.md#contract).
The quadratic calculation for an invariant scalar projection in [C1661](Yin_C_A1661_v1.md#statement) detects parallel columns.
Here all finite dependent sets can contribute.
I use a rotation of the independent bits as in the orthogonal expansion of [C1901](Yin_C_A1901_v1.md#an-identity-for-the-sets-of-variables), and compare a smooth spectral function with an exact kernel built from small components.

## Statement

Let \(I\) be countable and let \(Y:\ell^2(I)\to\mathcal H\) be a contraction into a Hilbert space.
Write \(E_S\) for the diagonal projection of a set \(S\subset I\).
Let \(K_S\) project onto the kernel of \(Y\) on the columns in \(S\), extended by zero off \(S\).
Select sites independently with probability \(p\), writing \(D\) for the random set.
For \(t\ge0\), let
\[
             F(p,t)=\mathbb E\,\mathbf1_{[0,t]}
                                (|Y|_{\rm res,D}),\qquad
             |Y|_{\rm res,D}=(E_D Y^*Y E_D|_{E_D})^{1/2},
\]
again extending the spectral projection by zero on unselected inputs.
The expectation is weak, using the measurable field from bounded Borel functional calculus.
In particular \(F(p,0)=\mathbb E K_D\).

Fix an integer \(m\ge1\).
Assume that for every \(S\) of at most \(m\) sites each **nonzero** singular value of the column restriction is at least \(\gamma\), where \(0<\gamma\le1\).
Define
\[
       B_j=\sum_{|S|=j}\ \sum_{A\subseteq S}
                          (-1)^{j-|A|} K_A,\qquad 1\le j\le m .       \tag{1}
\]
Group by \(S\) before summing.
The outer summands are supported on \(S\times S\), only boundedly many nonzero ones meet each site, and the sums define bounded selfadjoint operators.
For an absolute constant \(C\) and
\[
                  0\le p\le\gamma^4/(C m^2),\qquad 0\le t\le\gamma/3
\]
we have
\[
            \boxed{\quad
            \left\|F(p,t)-\sum_{j=1}^m p^j B_j\right\|
                       \le (C m^2 p/\gamma^4)^{m+1} .\quad}          \tag{2}
\]
In particular the positive spectrum below the threshold contributes at most twice this bound in the norm of the expected projection.

### The invariant case

For \(I=G\times\{1,\ldots,n\}\) with \(G\) a countable group, suppose \(Y^*Y\) commutes with the simultaneous right translations.
Then a \(\gamma=\gamma(Y,m)>0\) always exists.
Every \(B_j\) belongs to \(M_n(\mathbb CG)\).
With the group trace \(\mathrm t\) summed on matrix diagonals,
\[
       \mathrm t B_j
        =\sum_{[S],\ |S|=j}
          \frac1{|\operatorname{Stab}_G S|}
           \sum_{A\subseteq S}(-1)^{j-|A|}\dim_{\mathbb C}\ker(Y|_{\ell^2(A)}).
                                                                        \tag{3}
\]
The outer sum uses one representative per translation orbit and has finitely many nonzero summands.
In particular on a torsion-free group these coefficients are integers.

If the least support size of a nonzero finitely supported vector in \(\ker Y\) is \(j_0\), the first nonzero trace coefficient is at order \(j_0\).
It is the sum of the reciprocal stabilizer orders over the orbits of such minimal supports.
In the absence of a finite support, \(\|F(p,0)\|=O_{Y,m}(p^{m+1})\) for every \(m\).
This does not give a zero kernel at an interior probability.

For \(Y=T/R\) with integral group-ring matrix \(T\) of norm at most \(R\ge2\), we may take \(\gamma=R^{-m}\) even when some columns have exact dependencies.
The same choice works for the orthogonal projection \(Y\) onto the complement of \(\ker T\).
In particular, for both choices one can take \(m=\lfloor\log(1/p)/(8\log R)\rfloor\) at sufficiently small \(p\) depending just on \(R\).
The right side of (2) is then at most \(\exp(-c_R\log^2(1/p))\) for some \(c_R>0\).

## Argument

### A graph for short relations

Put \(A=Y^*Y\).
Join different sites \(i,j\) if \(|A_{ij}|>\gamma^2/(2m)\).
The degree is at most \(\Delta=4m^2/\gamma^4\) by the squared column norm.
Call a minimal dependent set a finite support of a nonzero kernel vector containing no proper such support.
Every minimal dependent set of size at most \(m\) is connected.
Otherwise all its components are independent, with Gram matrices at least \(\gamma^2 I\).
The off-component part of the full Gram matrix has norm at most \(\gamma^2/2\) by its row and column sums, contradicting dependence.

Every finite relation is a sum of relations on minimal dependent subsets of its support.
To see this, if the support is not minimal, subtract a multiple of a relation on a proper subset to kill one coefficient and use induction.
Thus for \(|S|\le m\) the finite kernel splits as an orthogonal sum on the graph components of \(S\).
The same applies to subsets of \(S\), so the inner sum of (1) vanishes on a disconnected \(S\) by cancellation on the other components.
A connected set of size \(j\) containing a specified site can be encoded by a rooted ordered spanning tree and a choice of neighbor on each edge.
The depth-first traversal gives a string of \(2(j-1)\) upward and downward steps for the tree shape.
Choosing a fixed ordering of neighbors gives at most \((4\Delta)^{j-1}\) sets.
This proves the local finiteness and boundedness in (1), for example using the row and column sums of absolute values.

### The lower estimate from small components

First use only sites in a finite set \(I_0\), retaining the same target Hilbert space, and restrict the graph to \(I_0\).
The projection onto the orthogonal sum of the kernels on selected components of size at most \(m\) is bounded above by \(K_D\) in this finite experiment.
No orthogonality of the images of distinct components is needed.
Its expectation at \(p\) is the value of the polynomial
\[
          L(z)=\sum_{\substack{S\subseteq I_0\ {\rm connected}\\
                              1\le |S|\le m}}
                       z^{|S|}(1-z)^{|\partial S|} K_S,              \tag{4}
\]
where \(\partial S\) consists of all neighbors in \(I_0\setminus S\).
For a selected set of size at most \(m\) the component projection is exactly the kernel.
For any function \(B(D)\) of the finite sample its expectation polynomial has coefficient at \(z^j\)
\[
                 \sum_{|S|=j}\sum_{A'\subseteq S}
                         (-1)^{j-|A'|}B(A') .
\]
This follows by expanding the probabilities of individual configurations.
Thus the coefficients in (4) through order \(m\) are the finite versions of (1), with constant zero.

On \(|z|\le1/(32\Delta)\) the absolute weight of a set of size \(j\) is at most \((|z|\exp(1/32))^j\).
The bound on connected sets through each site yields a common norm bound for \(L(z)\).
Indeed for a unit vector \(v\), sum each absolute weight times \(\|E_S v\|^2\), using \(0\le K_S\le E_S\).
This bounds the numerical radius, or use Cauchy–Schwarz for the polarized matrix coefficients.
Cauchy's estimate and the geometric series now bound the remainder on \(0\le p\le1/(64\Delta)\) by a constant times \((32\Delta p)^{m+1}\).
This gives the lower operator inequality in (2) for the finite experiment.

### An upper estimate independent of the number of bits

Continue with finite \(I_0\).
Use an even continuous function \(f\) between zero and one, equal to one on \([-1/3,1/3]\) and supported on \([-2/3,2/3]\).
Take the convolution of the indicator of \([-1/2,1/2]\) with \(l=2m+4\) copies of the uniform density on \([-1/(6l),1/(6l)]\).
Writing \(f(x)=\int e^{iux}\widehat f(u)\,du\), the interval integral gives
\[
       |\widehat f(u)|\le C_0\min(1,(6l/|u|)^l),\qquad
       \int (1+|u|)^{2m+2}|\widehat f(u)|\,du\le(C_1 m)^{2m+2}.     \tag{5}
\]
For the last inequality split at \(6l\).
In the tail the remaining power of \(|u|\) is \(-2\), and the extra factor of order \(m\) fits in an absolute constant raised to \(2m+2\).

The expectation of \(f(|Y|_{\rm res,D}/\gamma)\), extended by zero as before, dominates the expectation at any cutoff \(0\le t\le\gamma/3\).
For samples of size at most \(m\) it is exactly \(K_D\) by the gap assumption.
Hence this expectation polynomial has the same coefficients through order \(m\) as (4).
We bound its remainder without any dependence on \(|I_0|\).

Use one copy of \(\mathbb C^2\) per site and their tensor product \(\mathcal K\) with distinguished vector \(\Omega\), the tensor of the first basis vectors.
For real \(w=\sqrt p\), let
\[
            d(w)=\begin{pmatrix}
              w^2&w\sqrt{1-w^2}\\
              w\sqrt{1-w^2}&1-w^2
             \end{pmatrix}.
\]
It is a projection with expectation \(p\) at the first basis vector.
The copies \(d_j(w)\) on different tensor factors commute and their joint law at \(\Omega\) is the independent bit law.
On \(\ell^2(I_0)\otimes\mathcal K\) let \(D(w)\) have diagonal entries \(d_j(w)\).
Write \(Y\) here for the finite column restriction and suppress the identity on \(\mathcal K\).
On the sum of input and output spaces put
\[
            H(w)=\begin{pmatrix}0&D(w)Y^*\\Y D(w)&0\end{pmatrix},
                \qquad B(w)=\operatorname{diag}(D(w),0).
\]
For real \(w\) the input block of \(B(w) f(H(w)/\gamma)B(w)\), compressed at \(\Omega\), gives exactly the desired expectation.
In fact the input square is \(D(w)Y^*Y D(w)\), \(f\) is even and the sandwich removes unselected sites.

For complex \(w\) on \(|w|\le3/4\) use the analytic square root taking value one at zero.
All matrices \(D,H,B\) and their first derivatives have absolute norm bounds, since \(D\) is block diagonal and \(\|Y\|\le1\).
The occurrences of \(D\) in the formula for \(H\) are the same analytic function.
At a real \(w_0\in[0,1/2]\), \(H(w_0)\) is selfadjoint.
Consequently
\[
          \|e^{iuH(w)/\gamma}\|
              \le \exp(C_2 |u|\,|w-w_0|/\gamma).
\]
For example, vary the time from zero to one in the exponential and differentiate the squared norm of its value on a vector.
The skew-adjoint part at \(w_0\) contributes zero to that derivative.
On the disk about \(w_0\) of radius \(\gamma/(8(1+|u|))\), the exponential and its sandwich by \(B(w)\) therefore have a common norm bound.

Cauchy's estimate on this disk bounds the real Taylor remainder at zero of the sandwiched exponential through degree \(2m+1\), evaluated at \(w\in[0,1/2]\), by
\[
                 C_3 \left(\frac{8(1+|u|)w}{\gamma}\right)^{2m+2}.
\]
Indeed use the derivative estimate at each real \(w_0\) between zero and \(w\) in the integral remainder.
Compress and integrate against \(\widehat f\), using (5) also to justify the derivatives.
The expectation is a polynomial in \(w^2\) on this interval, so this is a remainder estimate through degree \(m\) in \(p\).
It costs at most \((C_4 m^2 p/\gamma^2)^{m+1}\).
Together with (4) this proves the required finite two-sided estimate.

### Passing to all sites

Take finite sets increasing to \(I\) with the same bits at every stage.
The lower bound passes to the limit because all finite kernel projections extended by zero are dominated by the full random kernel projection.
The upper bound uses the continuous cutoff.
For each configuration the compressed positive matrices padded by zero converge strongly to \(E_D A E_D\) and are uniformly bounded.
Continuous functional calculus and the selecting projections in the sandwich give strong convergence for the cutoff on the selected subspace.
Take expectations on pairs of vectors by dominated convergence.
For (1) every fixed matrix entry stabilizes by local finiteness.
Passing first on finite vectors gives (2) with an absolute constant, by the two quadratic form inequalities.
This argument includes \(t=0\) without presuming continuity of the kernel projection.

### The gap and the coefficients under translation

Suppose now that \(A\) is invariant.
If the asserted gap fails, take column sets of a common size at most \(m\) with least positive singular values tending to zero.
Order each set and pass to a subsequence so that its types are fixed, and each relative group label for a pair of sites is either fixed or leaves every finite set.
This uses just finitely many pairs.
Pairs with fixed relative label define an equivalence relation on the indices.
The Gram matrices converge to a block diagonal matrix on those classes.
Each block is constant along the subsequence by translation, and cross entries tend to zero since each column of \(A\) is square summable.
Every vector of the kernel of an individual diagonal block, padded by zeros, already belongs to the kernel of every whole Gram matrix in the subsequence.
Indeed it is an exact dependence on that particular subset of columns.
On the orthogonal complement of the sum of these kernels the limit is positive definite, contradicting the choice of singular values.

The graph above is invariant, so for each fixed size its rooted connected patterns have finitely many translation classes.
This gives group-ring entries in (1).
The stabilizer of a finite nonempty set is finite since the action is free on sites.
In taking the summed root trace of all translates of one summand in (1), every site in the set translates to the root of its type exactly once before dividing by the stabilizer order.
The ordinary trace on this summand is the alternating sum of finite nullities, proving (3).
At minimal support size the dependence space on each dependent set is one dimensional, since two independent vectors would permit cancelling a coordinate.
All proper subsets contribute zero, proving the leading coefficient assertion.

Finally, on \(j\le m\) columns of an integral \(T\), the product of the nonzero Gram eigenvalues is at least one.
It is the absolute value of the lowest nonvanishing coefficient of an integral characteristic polynomial.
All eigenvalues are at most \(R^2\), so the least positive singular value after dividing by \(R\) is at least \(R^{-j}\).
The projection onto the kernel complement dominates \((T/R)^*(T/R)\) and has the same finite restriction kernels in this comparison.
This proves the claim on \(\gamma\).
With the indicated choice of \(m\), \(R^{4m}p\le\sqrt p\), giving the final estimate in (2).

The calculation concerns small retention.
At large retention even a projection with no finite column dependencies can have positive sampled nullity, as [C1668 (1)](Yin_C_A1668_v1.md#statement) illustrates on an infinite cyclic group with a nontrivial interval as the Fourier support of the projection.
Indeed a nonzero trigonometric polynomial cannot vanish on that interval.
No convergence of the series of all the \(B_j\) is asserted.

## Current assessment

[Selected decision](#decision-reviewed-small-retention)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-26T05:13 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The norm estimate through each fixed order, positive thresholds, integral parameters, trace coefficients and minimal supports. |
| argument | [Argument](#argument) | Short dependences, the cluster lower estimate, analytic rotation and cutoff, the infinite limit, finite gaps and trace identities. |
| dependency | [C1661](Yin_C_A1661_v1.md#decision-reviewed-cubic-nullity) | The previous quadratic calculation on a scalar invariant projection, used as comparison. |
| dependency | [C1901](Yin_C_A1901_v1.md#decision-reviewed-sparse-concentration) | Orthogonal bit coordinates and positive singular thresholds, used for comparison with the rotation. |
| dependency | [C1668](Yin_C_A1668_v1.md#decision-reviewed-abelian-sampling) | The example with positive nullity at high retention despite no finite dependencies. |

### Decision reviewed-small-retention

| Field | Value |
| --- | --- |
| date | 2026-12-26T05:16 |
| status | proved |
| reason | I accept the bounds and the finite coefficients after R1874 checked both estimates in operator norm including the constant control, the infinite compression and the translation argument. The expansion asserts a remainder separately at each fixed order. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The norm estimate through each fixed order, positive thresholds, integral parameters, trace coefficients and minimal supports. |
| argument | [Argument](#argument) | Short dependences, the cluster lower estimate, analytic rotation and cutoff, the infinite limit, finite gaps and trace identities. |
| dependency | [C1661](Yin_C_A1661_v1.md#decision-reviewed-cubic-nullity) | The previous quadratic calculation on a scalar invariant projection, used as comparison. |
| dependency | [C1901](Yin_C_A1901_v1.md#decision-reviewed-sparse-concentration) | Orthogonal bit coordinates and positive singular thresholds, used for comparison with the rotation. |
| dependency | [C1668](Yin_C_A1668_v1.md#decision-reviewed-abelian-sampling) | The example with positive nullity at high retention despite no finite dependencies. |
| review | [R1874](../audits/reviews/Yin_R_A1874_v1.md#finding) | Independent verification of (1)–(5) at all supported thresholds, including the uniform finite experiments and the invariant coefficients. |

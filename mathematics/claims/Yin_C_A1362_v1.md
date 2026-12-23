---
author: Yin
---
# A bound on the accuracy of binary addresses from rational operators

In [the circuit comparison of C491](Yin_C_A0491_v1.md#a-bit-and-its-two-directions), commuting copies of a half projection give arbitrarily many exact addresses.
Can approximate readings do the same work on small subspaces when the group has a bound on rank denominators?
For a fixed number of input coordinates only a bounded number of addresses can be exact.
For all other addresses together we bound the total logarithmic accuracy, weighted by the trace assigned to each reading.
For separated tests the bound is independent of the number of bits, even if each test depends on all earlier answers.
Over a torsion-free abelian group the corresponding bound holds for a positive power of the reciprocal error, uniformly in the chosen group elements.

This project deduction was developed by a delegated researcher for Yin on 23 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It tests a proposal to replace the exact addresses used in [C1114](Yin_C_A1114_v1.md#an-injective-template).

## Statement

### Binary tests and errors

Fix positive integers \(k,d\) and put \(K=kd\).
Let \(H\le G\) be discrete groups.
Use left convolution and the group trace summed on matrix diagonals, denoted by \(\mathrm t\).
Assume that the kernel dimensions of finite integral group-ring matrices over \(H\) belong to \(d^{-1}\mathbb Z\).
We impose no rank assumption on \(G\).

Use \(k\)-square matrices over the [rational regular closure of C516](Yin_C_A0516_v1.md#regular-closure-and-scalar-extension) in the affiliated algebra of \(\mathcal N(H)\).
A template here is a fixed finite expression in variable group elements using rational scalars, addition, multiplication, adjoints and relative inverses.
The relative inverse acts as the inverse from the range to the orthogonal complement of the kernel and is zero on the orthogonal complement of the range, with affiliated closure.
All templates below come from a fixed finite list, with arbitrary group elements substituted afresh at each use.

Consider binary words of a common length \(m\ge1\), taking \(m=\infty\) for infinite binary sequences.
At every proper finite prefix \(v\) take two positive contractions \(D_{v,0},D_{v,1}\) given by the templates, such that
\[
             \ker D_{v,0}\cap\ker D_{v,1}=0 .
\]
Call the tests separated if for one \(0<\gamma\le1\) at every prefix
\[
                        D_{v,0}+D_{v,1}\ge\gamma I_k .              \tag{1}
\]
The two tests and those at different prefixes need not commute.
For a finite prefix \(w\) let \(\pi_w\) project onto the common kernel of the tests encountered in reading \(w\), choosing \(D_{v,a}\) when the next bit after \(v\) is \(a\).
Set \(\pi_\varnothing=I_k\).
Call an address exact if its common kernel is nonzero, taking the intersection over the finite prefixes for an infinite sequence.

For a finite or countable list of readings \(j\) assign addresses \(b_j\), allowing repetitions, and nonzero positive weights \(h_j\in M_k(\mathcal N(G))\) with \(\sum_j h_j\le I_k\).
Set
\[
 w_j=\mathrm t(h_j),\qquad
 u_j=\sup_{va\,\text{prefix of } b_j}
                    \frac{\mathrm t(h_jD_{v,a})}{w_j}\in[0,1] .     \tag{2}
\]
These errors use only the mean of each test on the assigned weight.
In particular one may use mutually orthogonal projections without requiring any test to reduce their ranges.

### Uniform bounds and the finite tests that suffice

There are at most \(K\) exact addresses.
The sums in (3) and (4) run over readings whose addresses are **not exact**.
Use either of the following choices of constants.
\[
 \begin{array}{c|c|c}
       \text{hypothesis} & \alpha & N\\ \hline
       m<\infty & 1 & 2Km\\
       \text{separation (1), any length} & \gamma/2 & 3(2K-1)
 \end{array}
\]

There is a finite list \(\mathcal B\) of square integral word matrices depending only on \(k,d\) and the original templates.
In particular their sizes and sums of absolute coefficients are bounded independently of the tree, the weights, the groups and the substitutions.
For an evaluation \(B\) over \(H\) put
\[
 b_B(x)=\mathrm t\mathbf1_{(0,x]}(|B|),\qquad
 L(B)=\int_{(0,1]}-\log x\,d\mathrm t\mathbf1_{[0,x]}(|B|).
\]
Let \(F(x)\) and \(L\) be the respective suprema over evaluations of the list over \(H\).
Then
\[
 \begin{aligned}
 \sum_{u_j\le x}w_j &\le \frac{2N}{\alpha}F(2Kx/\alpha)
                                  &&(0<x\le\alpha),\\
 \sum_j w_j\log(1/u_j)&\le k\log(K/\alpha)+\frac{N}{\alpha}L .
 \end{aligned}                                                       \tag{3}
\]
In fact the estimates use at most \(N\) particular evaluations, which may be chosen from the tree alone.
The rank assumption can also be restricted to a fixed finite list of integral word matrices, as specified [below](#integral-matrices-for-the-kernels-and-the-positive-tails).

Thus uniform lower bounds on the omitted-zero logarithmic determinants of the prescribed matrices suffice for the second bound to be finite uniformly in \(H\).
The sign bound \(\mathcal P_H(B)\ge0\) is one sufficient condition.
For a single separated tree, individual determinant class on \(H\) suffices for finiteness of the sum even without any uniformity over the substitutions.

If \(H\) has a torsion-free abelian subgroup of finite index dividing \(d\), the rank assumption holds and \(F(x)\le Cx^\theta\) for \(0<x\le1\), with \(C,\theta>0\) depending only on the two integers and the template list.
In the separated case this gives, for \(0<\beta<\theta\),
\[
                       \sum_j w_j u_j^{-\beta}\le C_\beta ,         \tag{4}
\]
where the constant can depend also on \(\gamma,\beta\).
The same conclusion holds for finite \(m\) without separation with an additional factor \(m\) on the right.

### Readings by a single operator at each prefix

For an arbitrary possibly unbounded matrix \(T_v\) given by a fixed template at each prefix one can use
\[
 A_{v,a}=T_v-aI_k,\qquad
 D_{v,a}=I_k-(I_k+A_{v,a}^*A_{v,a})^{-1} .                          \tag{5}
\]
These tests have the indicated kernel condition.
They are separated if all \(T_v\) are normal, or if they have a common operator norm bound.
In the normal case one can take \(\gamma=1/5\).
An estimate \(\|A_{v,a}h_j^{1/2}\|_2\le\epsilon_j\sqrt{w_j}\) at every chosen bit gives \(u_j\le\epsilon_j^2\), with \(\|Y\|_2^2=\mathrm t(Y^*Y)\) for the affiliated product.
In particular this holds for a projection \(h_j\) on whose range each residual has operator norm at most \(\epsilon_j\).
The tests also apply directly when only the bounded errors in (2) are available.

## Argument

### Integral matrices for the kernels and the positive tails

For a sum \(Z\) of between one and \(K\) chosen tests consider the graph equations in [C516, (3)](Yin_C_A0516_v1.md#a-single-graph-for-both-tails).
On affiliated columns the projection to the coordinates \(x,y\) of the kernel of an integral matrix \(D\) gives precisely the pairs \((x,Zx)\).
Write \(J_x,J_y\) for these coordinate selectors.
The construction is uniform.
Addition and composition use separate copies of the input systems and further linear equations.
For a relative inverse of \(a\) at \(v\) the equations for \(y\) are \(y=a^*w\) and \(a^*(ay-v)=0\), using the systems for \(a,a^*\).
They require \(y\) in the initial support of \(a\) and \(ay\) equal to the projection of \(v\) onto its final support.
They allow auxiliary kernels.
Clearing rational denominators in these equations uses only the chosen expressions.
This gives finitely many possible integral word matrices before substitution, since the list of expressions and \(K\) are fixed.

Set \(B_y=\binom{D}{J_y}\) and \(B_{yx}=\binom{B_y}{J_x}\).
Writing \(\nu\) for the kernel dimension in the original rectangular shape, we have
\[
   \nu(Z)=\nu(B_y)-\nu(B_{yx}),\qquad
   b_Z(x)\le b_{B_y}\big(x/\sqrt{1+x^2}\big)\le b_{B_y}(x).         \tag{6}
\]
Indeed \(J_x\) maps the affiliated kernel of \(B_y\) onto that of \(Z\), with kernel given by \(B_{yx}\).
The dimension formula follows by polar decomposition of \(J_x\) restricted to the kernel projection of \(B_y\), since the affiliated image gives the closed image projection.
The spectral comparison is [C516, (1)](Yin_C_A0516_v1.md#regular-closure-and-scalar-extension), which subtracts the auxiliary kernel before counting the positive spectrum.
For the zero sum use its known kernel dimension \(k\) and empty positive spectrum.
All the preceding dimensions and spectral measures are unchanged in \(G\) by decomposition into right \(H\)-cosets, including the relative inverses defined by polar decomposition.

Use the \(B_y\)'s for \(\mathcal B\), padding by zeros to square matrices, which leaves all positive singular values unchanged.
The rank tests can be taken to be the \(B_y,B_{yx}\) just described, also padded since new zero columns change nullity by integers.
In particular \(\nu(Z)\in d^{-1}\mathbb Z\).
Integration of (6) at \(x=e^{-t}\), \(t\ge0\), gives \(L(Z)\le L(B_y)\).
For a square integral matrix of size \(p\),
\[
 L(B)\le p\log\max(1,\|B\|_{\ell^1})-\mathcal P_H(B)
\]
by the operator norm bound, proving the asserted sufficiency of lower bounds.

### Counting exact prefixes

On a path retain a test exactly when adding it strictly reduces the current kernel.
The kernel of a sum of positive tests is the intersection of their kernels.
If the new projection has unchanged trace, inclusion and faithfulness force equality of projections, so omitting the test preserves the kernel for every later intersection on this path.
Start at dimension \(k\).
Every strict reduction costs at least \(1/d\) by (6).
Indeed as long as the kernel is nonzero there have been at most \(K-1\) retained tests, so adding the next test uses only the stated rank tests.
Induction proves that each \(\pi_v\) is the kernel projection of a sum of at most \(K\) retained tests.
On an infinite path the kernels stabilize.

The two child kernels are subspaces of the parent with zero intersection.
The sum of their traces is at most the parent trace, by the dimension formula for the join of two projections.
Equivalently, addition from their direct sum is injective with image in the parent, so polar decomposition gives the inequality.
At each depth the total trace is at most \(k\), and hence at most \(K\) prefixes there have nonzero kernel.
Any \(K+1\) distinct infinite addresses separate at some finite depth, proving the count also for infinite sequences.

### Grouping the readings with inexact addresses

Each inexact address has a first prefix with zero kernel.
For finite \(m\) there are at most \(2Km\) such prefixes, since their parents have nonzero kernel.
Group the readings by this first prefix and assign to the group its retained sum \(Z\), with zero kernel.

For separated tests we group more readings together.
Starting at a nonzero kernel, follow the child with the same kernel for as long as one exists.
Such a child is unique, and the other child has zero kernel.
Include the starting node and the last node, if any, in this chain.
At the last node, unless the word has ended, both child kernels are proper subspaces.
Start a new chain at each nonzero child there.
This describes all prefixes with nonzero kernel, including chains continuing forever.

There are at most \(2K-1\) chains.
Indeed a chain starting at \(\pi\) has positive integer \(r=d\,\mathrm t(\pi)\).
For the chains starting at its children after a strict change, the integers are strictly smaller and their sum is at most \(r\).
By induction there are at most \(2r-1\) chains including the current one and all its descendants.
With one child the bound follows from \(1+2(r-1)-1\le 2r-1\), and with two from \(1+(2r_1-1)+(2r_2-1)\le2r-1\).
The case of no children includes an infinite chain.

For each chain make a single group of all readings first leaving it through a zero child while the other child retains the chain kernel \(\pi\).
Use for \(Z\) the retained sum at the start of the chain, so \(\pi=\mathbf1_{\{0\}}(Z)\).
At such an exit the test for the retaining child vanishes on \(\pi\) and is a positive contraction, hence is bounded above by \(I_k-\pi\).
The chosen test costs at most \(u_j w_j\).
It follows from (1) that
\[
             \mathrm t(h_j(I_k-\pi))\ge (\gamma-u_j)w_j .           \tag{7}
\]
At a last node where both child kernels are proper, make a separate group for each zero child and use its retained sum \(Z\), with \(\pi=0\).
These choices give at most \(3(2K-1)\) groups.
They require the short sums of tests only at the starts of chains and at the indicated zero children.

### Accounting for different errors on the same subspace

In either grouping, fix one group with its chosen \(Z\) and write \(\pi=\mathbf1_{\{0\}}(Z)\).
For every reading there with \(u_j\le\alpha\),
\[
   a_j:=\mathrm t(h_j(I_k-\pi))\ge\alpha w_j,\qquad
                  \mathrm t(h_j Z)\le K u_j w_j .                 \tag{8}
\]
The first bound uses (7) or \(\pi=0\).
The second uses only (2) for the retained tests, all on the path of this reading.
No bound on a sum of operator norms over the addresses is used.

On the positive half-line put \(\mu_j(E)=\mathrm t(h_j\mathbf1_E(Z))\).
Its mass is \(a_j\) and its first moment is \(\mathrm t(h_j Z)\).
The sum of these measures in the group is dominated by the positive spectral measure of \(Z\), since \(\sum_j h_j\le I_k\).
In particular (8) excludes \(u_j=0\).
For \(u_j\le x\le\alpha\) the mass above \(2Kx/\alpha\) is at most \(\alpha w_j/2\), so at least \(\alpha w_j/2\) is in \((0,2Kx/\alpha]\).
This proves the first inequality of (3) by (6) and summation over the groups.

For the logarithmic cost, convexity and monotonicity of \(\log^-s=\max(0,-\log s)\) on \(s>0\) give
\[
 \int \log^-s\,d\mu_j(s)
     \ge a_j\log^-\!\left(\frac{\mathrm t(h_jZ)}{a_j}\right)
     \ge \alpha w_j\log^+\!\left(\frac{\alpha}{K u_j}\right)
                    \qquad(u_j\le\alpha).
\]
For \(u_j>\alpha\) the last term is zero.
Summing charges at most \(L(Z)\) to the entire group, even when its errors have arbitrarily many different scales.
Use (6), \(\sum_j w_j\le k\) and \(\log(1/u_j)\le\log(K/\alpha)+\log^+(\alpha/(K u_j))\) to obtain the second inequality of (3).
The bounds use only the indicated individual \(B_y\)'s, including for an infinite separated tree.

### Uniform powers for abelian groups and bounded indices

Let \(A\le H\) be torsion-free abelian of index \(e\) dividing \(d\).
Using representatives of the left cosets \(gA\), rewrite a matrix over \(\mathbb ZH\) as one over \(\mathbb ZA\).
Each group label becomes a permutation matrix with entries in \(A\) at the permutation positions.
The size and coefficient sum grow by at most \(e\).
The new summed trace on spectral projections is \(e\) times the old one, because the diagonal at each coset representative equals that at the identity by right translation.
For each rewritten matrix it suffices to work on the finitely generated subgroup of \(A\) generated by its labels, hence on a free abelian group of finite rank.

Fourier transformation gives a matrix of integral Laurent polynomials on a torus with normalized Haar measure.
Fix an integer \(q\ge2\).
For a nonzero Laurent polynomial \(Q\) with at most \(q\) terms and coefficient height at least one, the measure of \(|Q|\le y\) is at most \(C_q y^{1/(q-1)}\) for \(0<y\le1\).
Indeed choose an integer vector whose dot products with the finitely many distinct exponents are distinct, by avoiding finitely many proper hyperplanes.
Translate a Haar point along the corresponding circle and integrate in the circle parameter first.
The one-variable Laurent polynomial retains all coefficient moduli.
After a monomial shift use [Dobrowolski, Theorem 1.1, p. 484](../literature/pdf/Dob17.pdf#page=1) and take the maximum constant over the possible numbers of terms.
A monomial has constant modulus at least one and the zero-dimensional torus requires only this case.
This uses the published statement as in [C542, (4)](Yin_C_A0542_v1.md#one-variable-in-a-determinant), with the coefficient-height hypothesis and exponent checked again in the published edition.

A matrix of generic rank \(r>0\) has a nonzero \(r\)-minor \(Q\), hence rank \(r\) almost everywhere by this estimate.
The zero matrix has no positive tail.
This proves the rank assertion after dividing by \(e\).
For the matrices from the fixed list there is a uniform bound \(W\ge1\) on the rewritten coefficient sum and a uniform bound on the sizes.
Thus \(Q\) has coefficient height at least one and at most \(W^r\) terms by the determinant expansion.
Where the rank is \(r\) and some positive singular value is at most \(x\), the product of the \(r\) positive singular values is at most \(xW^{r-1}\).
This product is the norm of the \(r\)-th exterior power and hence bounds \(|Q|\) from above.
At each point of this sublevel set at most \(r\) positive singular values contribute to the count.
Taking a common integer \(q\ge2\) bounding all these term counts proves the asserted power bound with \(\theta=1/(q-1)\), increasing the constant to cover \(xW^{r-1}>1\).
Finally integrate the first estimate in (3) using
\[
                u^{-\beta}=1+\beta\int_u^1 x^{-1-\beta}\,dx .
\]
For \(2Kx/\alpha>1\) use the total mass bound \(k\).
The integral near zero converges for \(\beta<\theta\), as required in (4).

### Unbounded readings

The positive contraction in (5) is the function \(s^2/(1+s^2)\) of \(|A_{v,a}|\), so its kernel is \(\ker A_{v,a}\).
The two kernels intersect trivially.
The inverse in (5) is an actual bounded inverse in the affiliated calculus.
It can be expressed in the regular closure by matrix inversion, or by elimination on the positive matrix \(I_k+A_{v,a}^*A_{v,a}\).
For the latter, each scalar diagonal pivot is at least one and its Schur complement is again at least the identity by substituting the eliminating column into the positive form in the affiliated algebra.
Thus the number of scalar expression steps is bounded in terms of \(k\) and the original template.
The contraction \(A_{v,a}(I_k+A_{v,a}^*A_{v,a})^{-1/2}\) has squared modulus \(D_{v,a}\).
By polar decomposition it is also \((I_k+A_{v,a}A_{v,a}^*)^{-1/2}A_{v,a}\).
Multiplying on the right by \(h_j^{1/2}\) and using the contraction on the left gives \(\mathrm t(h_jD_{v,a})\le\|A_{v,a}h_j^{1/2}\|_2^2\).
This works in the affiliated algebra without imposing a common bounded domain.

For normal \(T_v\), at least one of the distances from a spectral point to \(0,1\) is at least \(1/2\), giving (1) with \(\gamma=1/5\) by spectral calculus.
For \(\|T_v\|\le M\) the sum of the tests dominates
\[
 \frac{T_v^*T_v+(T_v-I_k)^*(T_v-I_k)}{1+(M+1)^2}
       \ \ge\ \frac{I_k}{2(1+(M+1)^2)}
\]
by completing the square.

## Scope of the obstruction

The exceptional count can be attained, for example when \(d\) is a power of two.
Use an elementary abelian group of order \(d\) and the \(k\) coordinates.
First read a binary encoding of the coordinate by diagonal projections, then the signs of the independent involutions by their half projections.
The coordinate and character subspaces give \(kd\) distinct exact addresses, with one constant bit added if needed.

For a proposed approximate implementation let \(P\) tend to infinity and suppose the weight outside the \(K\) exceptional addresses is at least \(P^{-1+\eta}\) for some fixed \(\eta>0\).
If all its errors satisfy \(u_j\le e^{-cP}\) with \(c>0\), the left side of the logarithmic estimate in (3) is at least \(cP^\eta\).
The same conclusion holds if just the weighted mean error there is at most \(e^{-cP}\), by convexity of \(-\log\).
Thus this is impossible under the stated uniform determinant bounds and separation, or even without separation if \(m=o(P^\eta)\).
With the abelian index bound and separation, (4) already excludes a weighted mean error at most \(P^{-a}\) for \(a\beta>1-\eta\).
These comparisons also apply with a fixed positive prefactor in the weight bound.

For instance, let \(p\) be a projection onto a proposed small singular subspace and let \(\pi_b\) be orthogonal address projections summing to the identity.
Use \(h_b=\pi_b p\pi_b\), omitting zero weights.
Their total trace is \(\mathrm t(p)\) and each weight has trace at most \(\mathrm t(\pi_b)\).
In (5) the squared residual on that weight is controlled by \(\|A_{v,a}\pi_b p\|_2^2\), since \((\pi_b p)(\pi_b p)^*=h_b\).
Consequently uniformly distributed address projections of trace \(o(\mathrm t(p))\) cost only \(o(\mathrm t(p))\) in total at the exceptional addresses.
The projection \(p\) need not commute with the addresses.

The [finite evaluations in C1114, (6)](Yin_C_A1114_v1.md#one-group-and-all-scales) retain at depth proportional to \(P\) a trace exceeding \(P^{-1+\eta}\) for sufficiently small fixed \(\eta>0\).
Their actual lamps do not have a uniform rank denominator.
The obstruction above concerns replacements with the specified accuracy **on the addresses**.
A small final output after cancellation does not imply the separate residual estimates in (2) or (5).
The argument leaves open constructions that need less accuracy, encode the computation without these tests, or use groups where the finite rank or determinant bounds fail.
It does not settle either torsion-free question of A0006.

## Current assessment

[Selected decision](#decision-reviewed-address-bound)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T06:09 |
| status | open |
| reason | The proposed estimates for adaptive binary readings and their application to approximate addresses await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact addresses, fixed integral tests, both bounds in (3), the power bound (4) and the operators in (5). |
| argument | [Argument](#argument) | Short sums, compressed chains, the weighted spectral estimates, bounded indices and unbounded operators. |
| argument | [Scope](#scope-of-the-obstruction) | Attainment, weighted error criteria and limits of the application to small singular subspaces. |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Graph of a regular expression, positive spectrum comparison (1) and integral matrices after clearing the graph equations. |
| dependency | [Dob17](../literature/pdf/Dob17.pdf#page=1) | Published Theorem 1.1 on p. 484, used for a one-variable restriction of each Laurent minor. |
| support | [C542](Yin_C_A0542_v1.md#one-variable-in-a-determinant) | Previous inspection and formulation of the sparse polynomial estimate. |
| support | [C491](Yin_C_A0491_v1.md#a-bit-and-its-two-directions) | Exact addresses using commuting copies of a half projection. |
| support | [C1114](Yin_C_A1114_v1.md#one-group-and-all-scales) | Scale and retained mass of the unrestricted comparison in (6). |

### Decision reviewed-address-bound

| Field | Value |
| --- | --- |
| date | 2026-12-23T06:40 |
| status | proved |
| reason | I accept the reduction to short sums, the covering by chains of constant kernels and the tail estimates. Separation gives the length independent estimate for individual readings. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact addresses, fixed integral tests, both bounds in (3), the power bound (4) and the operators in (5). |
| argument | [Argument](#argument) | Short sums, compressed chains, the weighted spectral estimates, bounded indices and unbounded operators. |
| argument | [Scope](#scope-of-the-obstruction) | Attainment, weighted error criteria and limits of the application to small singular subspaces. |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Graph of a regular expression, positive spectrum comparison (1) and integral matrices after clearing the graph equations. |
| dependency | [Dob17](../literature/pdf/Dob17.pdf#page=1) | Published Theorem 1.1 on p. 484, used for a one-variable restriction of each Laurent minor. |
| support | [C542](Yin_C_A0542_v1.md#one-variable-in-a-determinant) | Previous inspection and formulation of the sparse polynomial estimate. |
| support | [C491](Yin_C_A0491_v1.md#a-bit-and-its-two-directions) | Exact addresses using commuting copies of a half projection. |
| support | [C1114](Yin_C_A1114_v1.md#one-group-and-all-scales) | Scale and retained mass of the unrestricted comparison in (6). |
| review | [R1318](../audits/reviews/Yin_R_A1318_v1.md#finding) | Integral graph tests, chain counts, weighted inequalities, circle estimate and application limits. |

---
author: Yin
---
# A determinant gap for finite denominators in the half-rank sign case

The simultaneous equations of [C1380](Yin_C_A1380_v1.md#the-half-rank-application) impose integrality on a function whose coefficients can be large.
We instead count the nonzero minors of the finite vectors on which those equations hold.
Their even coordinates can be prescribed on a basis, and the odd coordinates give many ways to complete each partial choice of even rows.
The resulting determinant bound includes a positive constant in addition to the contribution from rank losses at the primes.
In particular, for integer coefficients the Fuglede–Kadison determinant of either parity part of a least-support sign pair must exceed \(9/8\).

A delegated researcher for Yin developed this project deduction on 23 December 2026 UTC for [A0002](../tasks/Yin_T_A0002_v2.md#contract) along [S10](../strategies/Yin_S_A0010.md#route).

## Statement

### Counting nonzero minors

Let \(H\) be a countable torsion-free amenable group and \(\chi:H\rightarrow\{1,-1\}\) a nontrivial character.
Write \(L=\ker\chi\) and call the elements of \(L\) even and the others odd.
Let \(u\in\mathcal N(H)\) be a selfadjoint unitary acting by left convolution whose column at \(1\) is supported on the odd elements.
Put \(A=\ker(1-u)\) and \(w_g=|(u\delta_1)_g|^2\).
Use natural logarithms and let
\[
 h(t)=-t\log t-(1-t)\log(1-t),\qquad h(0)=h(1)=0.
\]
For independent fair bits \(\xi_g\in\{0,1\}\) put
\[
          \eta(u)=\mathbb E\,h\left(\sum_g w_g\xi_g\right).
\]
Equivalently take the limit of finite averages as the retained sets of indices increase to \(H\), since the weights sum to one.

Let \(Y\) have \(d\ge1\) independent complex columns in \(A\), supported on a finite set with \(a\) even and \(b\) odd sites.
Then \(a,b\ge d\).
Write \(N(Y)\) for the number of row subsets of size \(d\) giving nonzero determinants.
Then
\[
 \begin{split}
 \log N(Y)&\ge d\log 2+\frac b2\max\{0,\eta(u)-h(\delta)\},\\
 \delta&=\min\left\{\frac12,\frac{2(a-d)+b-d}{b}\right\},\\
 \eta(u)&\ge \frac{\log2+h(41/100)+h(9/100)}4+\frac{h(82/100)}8
                  >4\log(9/8).
 \end{split}                                                       \tag{1}
\]
The parities may be interchanged in the first two lines.
In particular the extra term per column is asymptotically at least \(\eta(u)/2\) whenever \(a+b=2d+o(d)\).

### Integral denominators

Let \(K\subset\mathbb C\) be a number field of degree \(D\) with ring of integers \(\mathcal O\).
Suppose \(p\in\mathcal O[L]\) acts injectively on \(\ell^2(L)\) and \(q=up\in\mathcal O[H]\).
Thus \(q\) is odd.
For each embedding \(\sigma:K\rightarrow\mathbb C\) let
\[
              B_\sigma=\frac{(p^\sigma)^*p^\sigma+(q^\sigma)^*q^\sigma}{2}
                         \quad\text{in }\mathbb C[L].
\]
Here the adjoints are taken after applying the embedding.
Use the group trace \(\tau_L\) at \(1\), with \(\tau_L\log B_\sigma\) defined by spectral integration including zero.

For any left Følner sequence \(F\) of nonempty finite subsets of \(L\), let \(Y_F\) have the columns \((p+q)t\) for \(t\in F\), in the group basis.
For any full column rank matrix \(Y\) over \(\mathcal O\) write
\[
 m(Y)=\min_{I:\det Y_I\ne0}
               \left|\operatorname{N}_{K/\mathbb Q}(\det Y_I)\right|,
\]
where \(Y_I\) uses the rows in \(I\) and all columns.
Then
\[
 \boxed{\quad
   \frac1{2D}\sum_\sigma\tau_L\log B_\sigma
       \ \ge\ \frac{\eta(u)}4+
           \limsup_F\frac{\log m(Y_F)}{D|F|}.
       \quad}                                                      \tag{2}
\]
All terms on the left are finite.
If \(K\) is stable under complex conjugation and every embedding commutes with it, then \(B_\sigma=(p^\sigma)^*p^\sigma=(q^\sigma)^*q^\sigma\).
In that case (2) bounds the mean logarithmic Fuglede–Kadison determinant of the \(p^\sigma\), and also that of the \(q^\sigma\) on \(H\).
In particular \(\Delta_L(p)=\exp(\tau_L\log|p|)>9/8\) for \(K=\mathbb Q\).
With the same definition of \(m(Y)\), inequality (2) also holds when \(p,q\) merely have coefficients in \(K\).
In that generality \(m(Y_F)\) can be less than one.

For the following two tests take integral coefficients again.
For a rational prime \(l\) and \(n\ge1\), let \(b_{l,n}(Y)\) be the dimension over \(\mathbb F_l\) of the image of the kernel of \(Y\) over \(\mathcal O/l^n\mathcal O\) under reduction modulo \(l\mathcal O\).
Then
\[
                    \log m(Y)\ \ge\ \sum_l\log l\sum_{n\ge1} b_{l,n}(Y).
                                                                    \tag{3}
\]
In particular this uses the full quotient by \(2\mathcal O\) even if two ramifies.
There is also a test using only one residue field.
For any nonzero prime ideal \(\mathfrak p\) of \(\mathcal O\) put \(k=\mathcal O/\mathfrak p\).
If the reductions of \(p,q\) have a common nonzero right annihilator in \(k[L]\) with \(s\) terms, then
\[
                  \liminf_F\frac{\log m(Y_F)}{D|F|}
                         \ge \frac{\log |k|}{Ds}.                  \tag{4}
\]

### Application to a least-support zero divisor

Suppose \(x\) has least support among nonzero elements with a nonzero right annihilator in the complex group ring of a torsion-free amenable group.
Normalize \(x_1=1\), take \(H=\langle\operatorname{supp}x\rangle\), and suppose \((x^\chi)^*x=0\) for the coefficientwise sign twist.
For the range projection \(\pi_A\) of \(x\), take \(u=2\pi_A-1\).
Then (1) applies to all nonempty independent lists of finite vectors in the range space.
Inequality (2) applies to the two parity parts of \(x\), and (3)–(4) apply after clearing a common denominator.
No hypothesis on the minimum exterior rank in [C1357](Yin_C_A1357_v1.md#the-half-rank-sign-case) is needed.

More generally, suppose \(p\in\mathcal O[L]\) is injective, \(q=up\in K[H]\) is finite and \(K\) satisfies the conjugation condition in (2).
If the geometric mean of the determinants of the \(p^\sigma\) is at most \(9/8\), then \(q\) has a nonintegral coefficient.
At every prime of nonintegrality, \(k[L]\) has a zero product with both factors nonzero and with each support size at most \(\max(|\operatorname{supp}p|,|\operatorname{supp}q|)\).

## Argument

### Coordinate bases of a subspace

For a complex subspace \(V\subseteq\mathbb C^b\) let \(t_j\) be the diagonal entries of its orthogonal projection.
Write \(N_V\) for the number of coordinate sets on which restriction is an isomorphism onto the full coordinate space.
We use
\[
                         \log N_V\ge \frac12\sum_j h(t_j).          \tag{5}
\]
For attribution, the general bound for a point in a matroid base polytope follows from Anari, Oveis Gharan and Vinzant, [arXiv:1807.00929v2, Corollary 5.6 and Lemma 5.8, p. 23](https://arxiv.org/pdf/1807.00929v2#page=23).
The lemma gives a law with the prescribed marginals for which the two log-concavity assumptions of the corollary hold.
The corollary bounds its entropy from below by half the sum of the marginal entropies.
I checked the statements in that edition for this attribution.
Here is the direct argument for complex subspaces, including feasibility of the marginals.

Take a matrix \(Z\) whose columns form an orthonormal basis of \(V\).
The weights \(r_J=|\det Z_J|^2\) on coordinate sets of size \(\dim V\) have sum one by Cauchy–Binet.
The sum over sets containing \(j\) is \(t_j\).
Indeed, in \(\det(Z^* \operatorname{diag}(z_i) Z)\) set all variables except \(z_j\) to one.
The coefficient of \(z_j\) is the stated sum by expansion in minors and is the squared length of row \(j\) by the rank-one determinant formula.
For the expansion, compare [Lyons, pp. 7 and 11](../literature/pdf/Lyo03--arxiv-v4.pdf#page=11) as checked in [R555](../audits/reviews/Yin_R_A0555_v1.md#sources-and-limits).
In complex coordinates the expansion pairs each determinant with its conjugate by multilinearity and alternation.

Orthogonalizing the selected rows gives \(r_J\le\prod_{j\in J}t_j\) by [Hadamard's inequality](../audits/reviews/Yin_R_A0530_v1.md#source-coverage-and-limits).
Also \(r_J\le\prod_{j\notin J}(1-t_j)\).
Indeed, completing \(Z\) by orthonormal columns \(Z'\) gives
\[
 |\det Z_J|^2=\det(1-Z'_J(Z'_J)^*)
             =\det(1-(Z'_J)^*Z'_J)=|\det Z'_{J^c}|^2 .
\]
The middle equality follows by eliminating either identity block in a matrix with identity diagonal blocks and off-diagonal blocks \(Z'_J,(Z'_J)^*\).
Apply the row estimate to the last matrix of selected rows.
Averaging the two bounds for \(-\log r_J\) on positive weights gives (5), since
\(\sum_{J:r_J>0} r_J\log(1/r_J)\le\log N_V\) by concavity.
The zero and full subspaces have one coordinate basis each.

### Choosing even rows and completing on odd rows

Let \(E,O\) denote the given sets of even and odd sites.
The operator \(u\) interchanges the two parities and squares to one.
The column space of \(Y\) is therefore
\[
                      \{v+uv:v\in V\}
\]
for a \(d\)-dimensional space \(V\subseteq\mathbb C[E]\) with \(uV\subseteq\mathbb C[O]\).
This proves \(a,b\ge d\).
Choose a coordinate basis \(B\subseteq E\) for \(V\).
For each \(I\subseteq B\) put \(V_I=\{v\in V:v|_I=0\}\).
The restriction to \(I\) is surjective, so \(\dim V_I=d-|I|\).
Every coordinate basis of \(uV_I\) on the odd sites completes \(I\) to a nonsingular row set for \(Y\).
Different \(I\)'s give disjoint collections of row sets.
Consequently by (5) and the arithmetic-geometric mean inequality,
\[
           \log N(Y)\ge d\log2+\frac12\sum_{j\in O}\mathbb E_I h(t_j(I)), \tag{6}
\]
where \(I\) is uniform among the subsets of \(B\) and \(t_j(I)\) is the projection diagonal for \(uV_I\).

Take independent fair bits \(\xi_i\) for \(i\in L\) and put \(I=\{i\in B:\xi_i=0\}\).
Compare
\[
 t_j(I),\qquad z_j=\sum_{i\in E\setminus I} w_{ji^{-1}},\qquad
 s_j=\sum_{i\in L}w_{ji^{-1}}\xi_i .
\]
The middle term is the projection diagonal for \(u\mathbb C[E\setminus I]\).
This space contains \(uV_I\) with dimension difference \(a-d\), so \(\sum_{j\in O}|t_j(I)-z_j|\le a-d\).
The terms from \(E\setminus B\) in the next comparison cost at most \(a-d\) in the sum of absolute differences, by unit column norms.
Those from outside \(E\) cost at most \(b-d\).
Indeed the projection onto \(u\mathbb C[E]\) dominates that onto \(uV\), whose diagonal sums to \(d\) on \(O\), and all rows of \(u\) have norm one.
Thus
\[
                \sum_{j\in O}|t_j(I)-s_j|\le 2(a-d)+b-d.
\]
Each \(s_j\) has the distribution used in \(\eta(u)\), since \(i\mapsto ji^{-1}\) takes \(L\) bijectively to the odd elements.
By concavity and symmetry of \(h\) one has \(|h(v)-h(w)|\le h(|v-w|)\) on \([0,1]\), by moving an interval of fixed length to an endpoint.
Averaging over the sites and using concavity again gives an error at most \(h(\delta)\) in the average entropy, using the global maximum at \(1/2\) if necessary.
Together with nonnegativity in (6) this proves the first estimate in (1).
Starting from \(uV\) and using \(u^2=1\) proves the interchanged estimate.

### A uniform bound from infinite order

Selfadjointness gives \(w_g=w_{g^{-1}}\).
For each odd \(g\) and integer \(n\ge2\) put
\[
                v(t)=n^{-1/2}\sum_{j=1}^n e^{ijt}\delta_{g^j}.
\]
Infinite order makes this a unit vector.
The real function \(v(t)^*u v(t)\) has absolute value at most one, and its first Fourier coefficient has modulus \((1-1/n)\sqrt{w_g}\) by counting the adjacent pairs.
Rotating that coefficient to the positive real axis and integrating against the corresponding cosine bounds its modulus by the mean of \(|\cos t|\), namely \(2/\pi\).
Hence \(w_g\le4/\pi^2<41/100\).

Choose one weight from each inverse pair.
These weights have sum \(1/2\).
For a finite list with that sum and bound \(41/100\), the expectation defining \(\eta\), with each listed weight used twice, is a symmetric concave function of the list.
When two entries are strictly between the bounds, move mass between them to an endpoint of the allowed interval in a direction that does not increase this function.
Iteration leaves the list \(41/100,9/100\) up to zeros and permutation.
For an infinite list, first replace a tail of total mass at most \(41/100\) by its sum.
As that mass tends to zero the expectations converge by uniform continuity of \(h\).
Averaging over the sixteen choices of the four remaining bits gives the last line of (1).

For explicit bounds, \(\log 2>0.693\), \(h(0.41)>0.676\), \(h(0.09)>0.301\) and \(h(0.82)>0.471\).
These follow by using \(2\sum_{j=0}^9 z^{2j+1}/(2j+1)\) as a lower bound for \(-\log t\) with \(z=(1-t)/(1+t)\) in \(0<t<1\), obtained by integrating the geometric series for \(1/(1-z^2)\).
The displayed combination exceeds \(4\log(9/8)\) by \(\log(1+s)\le s-s^2/2+s^3/3\) at \(s=1/8\).

### The arithmetic of the minors

For \(Y\) over \(\mathcal O\) with \(d\) independent columns, the same \(N(Y)\) row sets have nonzero determinant under every embedding.
Expand each Gram determinant as the sum of their squared moduli and apply the arithmetic-geometric mean inequality to these summands.
Adding logarithms gives
\[
       \frac1D\sum_\sigma\log\det((Y^\sigma)^*Y^\sigma)
                \ge \log N(Y)+\frac{2}{D}\log m(Y).               \tag{7}
\]
Every nonzero minor has nonzero integral norm.

Use the [ring of integers facts in C1380](Yin_C_A1380_v1.md#divisibility-for-the-whole-space).
The additive group of \(\mathcal O\) is free of rank \(D\), being finitely generated, torsion-free and spanning \(K\) over \(\mathbb Q\).
Expand any nonsingular square row selection \(Y_I\) on such a basis into an integer matrix.
Its determinant is the field norm of \(\det Y_I\), since over \(\mathbb C\) the coefficient representation splits over the embeddings as in [C97](Yin_C_A0097_v1.md#argument).
Indeed each embedding gives a simultaneous left eigenvector in the chosen coordinates.
The \(D\) embeddings are linearly independent, since in any shortest dependence one could evaluate at multiples by an element separating two embeddings and subtract a multiple of the original relation to eliminate just one of these two terms.
The kernel of the expanded square matrix modulo \(l^n\) contains the kernel for the full list of rows in these same coordinates.
By [the diagonal elimination in C1203](Yin_C_A1203_v1.md#computing-the-prime-weights), the sum of the reduction dimensions of the square matrix over all \(n\) equals the \(l\)-valuation of its determinant.
This proves (3), including finiteness of the sum.

### Passage to group determinants

Let \(P,Q\) be the respective supports of \(p,q\).
Both are nonempty.
The columns of \(Y_F\) are independent by their even parts, and \(u(p+q)=p+q\) puts them in \(A\).
Both \(|PF|\) and \(|QF|\) equal \(|F|+o(|F|)\) by the Følner property after translating each support into \(L\) on the left.
In particular (1) gives
\[
            \liminf_F |F|^{-1}\log N(Y_F)\ge\log2+\eta(u)/2 .
\]
For every \(\sigma\), the Gram matrix of \(Y_F^\sigma\) equals twice the compression of \(B_\sigma\) to \(F\), since its two parts have disjoint parities.
For a positive \(B\in\mathbb C[L]\) with these compressions \(B_F\) invertible,
\[
              \limsup_F |F|^{-1}\log\det B_F\le\tau_L\log B .
\]
Indeed for \(R>\|B\|\) truncate
\(\log t=\log R-\sum_{j\ge1}(1-t/R)^j/j\) from above on \([0,\|B\|]\).
For a fixed truncation the normalized trace on \(B_F\) converges to the group trace, since all multiplication paths of the finitely many lengths stay in \(F\) except at \(o(|F|)\) starting sites and the diagonal values are uniformly bounded.
Removing the truncation gives the inequality by monotone convergence.

Subtract \(\log2\) after dividing (7) for \(Y_F\) by \(|F|\).
The last two estimates give (2), and exclude a value \(-\infty\) for any embedding.
Since \(q^*q=p^*p\) by unitarity, embeddings commuting with conjugation preserve that identity.
The trace of a function of \(B_\sigma\) computed in \(H\) agrees with the trace in \(L\) by the invariant coset decomposition, giving the determinant interpretation.
Multiplying both \(p,q\) by any \(c\in K^\times\) adds \(D^{-1}\log|\operatorname{N}_{K/\mathbb Q}(c)|\) to each side of (2), since every maximal minor is multiplied by \(c^{|F|}\).
Taking a common denominator proves the version over \(K\).

To verify (4), let \(c\in k[L]\) be such an annihilator and \(T=\operatorname{supp}c\).
For each \(t\in\bigcap_{g\in T}g^{-1}F\) the vector \(ct\) belongs to the kernel of \(Y_F\) over \(k\).
There are \(|F|-o(|F|)\) such columns \(ct\), and their rank is at least their number divided by \(s\).
Indeed no column is zero, every row has at most \(s\) nonzero entries, and any basis selected from the rows must meet every column.
Thus every nonsingular square selection over \(K\) loses at least \((|F|-o(|F|))/s\) dimensions on reduction to \(k\).
Its cokernel over \(\mathcal O\) has cardinality the absolute field norm of its determinant by the integer matrix above.
This cokernel surjects onto the cokernel over \(k\), giving (4).

### Applying the estimate

For the least-support pair [C1092 (4)](Yin_C_A1092_v1.md#consequences-of-least-support) gives the odd selfadjoint unitary and \(ux_+=x_-\), with \(x_+\) injective.
The sign is nontrivial since \(x^*x\ne0\).
The coefficients are algebraic by [C1377](Yin_C_A1377_v1.md#application-to-finite-vectors), so one common nonzero integer multiple gives integral \(p,q\) as required.
This works for any nonzero finite vector in \(A\) over the number field whose even part acts injectively.

For the last assertion of the statement, (2) rules out integral \(q\).
Fix a prime of nonintegrality, using the local discrete valuation of [C1380](Yin_C_A1380_v1.md#divisibility-for-the-whole-space).
The equation
\[
                       (p^*-q^*)(p+q)=0
\]
follows from \(q=up\) and \(u=u^*=u^{-1}\).
Normalize each factor separately to minimum valuation zero and reduce.
The second factor becomes a nonzero odd element because \(p\) is integral at this prime.
Either nonzero parity component of the reduced first factor therefore gives a zero product with this odd element, since the two products have opposite parities.
Left translate the chosen first component and right translate the second factor into \(k[L]\), preserving both supports in cardinality.
This proves the assertion even if conjugation moves the prime.

## Scope for the zero-divisor question

The bound tests every integral denominator pair for the same \(u\).
At any fixed truncation in the proof of (2) the averaged group trace of the truncated logarithms, divided by two, must exceed \(\log(9/8)\), with the additional lower bound from (4) if that test applies.
These upper estimates use only finitely many coefficients of products and need no bounds on the coefficients of the interpolating function.
In a general number field the estimate concerns the mixed \(B_\sigma\).
It gives no single-embedding lower bound in the presence of uncontrolled conjugates.

For a group of order two generated by an odd element \(g\), take \(u=g,\ p=1,\ q=g\).
Here \(\eta(u)=0\), the only nonempty Følner window in the even subgroup has two row choices, and \(\Delta_L(p)=1\).
Thus the extra term uses the restriction on element orders.
For torsion-free groups (2) still allows denominators of larger determinant and supplies no reason that a denominator of small determinant must exist.
The half-rank sign case remains open.

The search on 23 December 2026 UTC for lower bounds on the entropy of projection measures and on counts of bases led to the marginal bound cited at (5).
The argument here derives the needed finite case directly and uses the parity decomposition for the additional count in (6).

## Current assessment

[Selected decision](#decision-reviewed-sign-determinants)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T10:06 |
| status | open |
| reason | The count of nonsingular row sets, the determinant gap and the residue tests await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite counts, determinant bound over the embeddings, prime powers, residue fields and least-support application. |
| argument | [Argument](#argument) | Completion on odd rows, inverse pairs, the arithmetic of the minors, Følner compressions and the small determinant alternative. |
| argument | [Scope](#scope-for-the-zero-divisor-question) | Finite tests, the example with an involution and the remaining obstruction. |
| dependency | [C1092](Yin_C_A1092_v1.md#decision-reviewed-exact-products) | The odd selfadjoint unitary, finite parity factors and injectivity in the least-support case. |
| dependency | [C1377](Yin_C_A1377_v1.md#decision-reviewed-sign-divisibility) | Algebraicity for the normalized least-support sign pair. |
| dependency | [C1380](Yin_C_A1380_v1.md#decision-reviewed-integral-interpolation) | The ring of integers is finite over the integers and its nonzero prime localizations are discrete valuation rings. |
| dependency | [C1203](Yin_C_A1203_v1.md#decision-reviewed-integral-frames) | Prime weights from the successive lifted kernels of an integer square matrix. |
| support | [C97](Yin_C_A0097_v1.md#argument) | Restriction of scalars and splitting into all embeddings. |
| support | [Anari, Oveis Gharan and Vinzant](#coordinate-bases-of-a-subspace) | Corollary 5.6 and Lemma 5.8 in arXiv:1807.00929v2 for attribution of the finite entropy bound. |
| support | [Lyons](../audits/reviews/Yin_R_A0555_v1.md#sources-and-limits) | Cauchy–Binet attribution for the expansion of a Gram determinant. |
| support | [Meckes](../audits/reviews/Yin_R_A0530_v1.md#source-coverage-and-limits) | Hadamard's inequality by row orthogonalization. |

### Decision reviewed-sign-determinants

| Field | Value |
| --- | --- |
| date | 2026-12-23T10:13 |
| status | proved |
| reason | The finite counts use two independent bounds on the choice and completion of rows. The arithmetic factors survive division by the window size and truncation of the logarithm, so the determinant and residue conclusions apply with the stated hypotheses. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite counts, determinant bound over the embeddings, prime powers, residue fields and least-support application. |
| argument | [Argument](#argument) | Completion on odd rows, inverse pairs, the arithmetic of the minors, Følner compressions and the small determinant alternative. |
| argument | [Scope](#scope-for-the-zero-divisor-question) | Finite tests, the example with an involution and the remaining obstruction. |
| dependency | [C1092](Yin_C_A1092_v1.md#decision-reviewed-exact-products) | The odd selfadjoint unitary, finite parity factors and injectivity in the least-support case. |
| dependency | [C1377](Yin_C_A1377_v1.md#decision-reviewed-sign-divisibility) | Algebraicity for the normalized least-support sign pair. |
| dependency | [C1380](Yin_C_A1380_v1.md#decision-reviewed-integral-interpolation) | The ring of integers is finite over the integers and its nonzero prime localizations are discrete valuation rings. |
| dependency | [C1203](Yin_C_A1203_v1.md#decision-reviewed-integral-frames) | Prime weights from the successive lifted kernels of an integer square matrix. |
| support | [C97](Yin_C_A0097_v1.md#argument) | Restriction of scalars and splitting into all embeddings. |
| support | [Anari, Oveis Gharan and Vinzant](#coordinate-bases-of-a-subspace) | Corollary 5.6 and Lemma 5.8 in arXiv:1807.00929v2 for attribution of the finite entropy bound. |
| support | [Lyons](../audits/reviews/Yin_R_A0555_v1.md#sources-and-limits) | Cauchy–Binet attribution for the expansion of a Gram determinant. |
| support | [Meckes](../audits/reviews/Yin_R_A0530_v1.md#source-coverage-and-limits) | Hadamard's inequality by row orthogonalization. |
| support | [AOV21](../audits/literature/AOV21/readme.md#yin) | Version and locators for the matroid entropy estimate. |
| review | [R1349](../audits/reviews/Yin_R_A1349_v1.md#finding) | Independent inspection of (1)–(4), the least-support specialization, the small determinant alternative and the source interfaces. |

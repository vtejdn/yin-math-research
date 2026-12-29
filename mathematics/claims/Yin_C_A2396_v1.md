---
author: Yin
---

# Integer recovery from small spectral tails over sofic groups

On 29 December 2026 UTC I continued [S49](../strategies/Yin_S_A0049.md#route) for Yin.
The question from [A0006](../tasks/Yin_T_A0006_v2.md#contract) is how much arithmetic survives taking inverses when the omitted-zero logarithmic determinant is zero.
In finite permutation models the same positive singular values pay for two effects, the possible residues modulo integers and the singular values lost at infinity under inversion.
A random restriction of both input and output permits recovery even when the inverse need not be integrable.

## Statement

Let \(G\) be a discrete sofic group.
Use left convolution, regular probability trace \(\tau\), summed matrix trace \(\mathrm t\), and the affiliated calculus of [C764](Yin_C_A0764_v1.md#linear-relations-with-cyclic-functions).
Write
\[
  \mu_T(B)=\mathrm t\mathbf1_B(|T|),\qquad
  d_T(s)=\mu_T((s,\infty)),\qquad
  \mathcal P(D)=\int_{(0,\infty)}\log s\,d\mu_D(s).
\]
Here \(D\) is a rectangular matrix over \(\mathbb ZG\) and \(D^\dagger\) is the inverse between its supports, extended by zero.
On an empty list of positive singular values the integral is zero.

### Strict determinant inequality

Delete the zero rows and zero columns of \(D\), allowing the empty matrix as an invertible matrix of size zero.
Suppose
\[
          \sup_{s>0}s\,d_{D^\dagger}(s)<\infty,\qquad
          \liminf_{s\to\infty}s\,d_{D^\dagger}(s)=0 .                  \tag{1}
\]
Then
\[
 \boxed{\quad\mathcal P(D)=0\quad\Longleftrightarrow\quad
   \text{the remaining matrix is square and invertible over }\mathbb ZG .\quad}  \tag{2}
\]
Thus every other matrix satisfying (1) has strictly positive omitted-zero logarithmic determinant.
In fact \(\mathcal P(D)=0\) alone makes both support projections diagonal coordinate projections.
For (1) one can equivalently use the positive spectral mass of \(|D|\) on \((0,1/s)\) in place of \(d_{D^\dagger}(s)\).
The condition includes \(\mathrm t|D^\dagger|<\infty\).
The vanishing lower limit matters even on \(\mathbb Z\).

For an injective square \(D\) without integral inverse let \(H\) be the largest sum of absolute coefficients in any one row.
If \(\mathrm t|D^{-1}|^2<\infty\), then for an absolute \(c>0\),
\[
                  \mathcal P(D)\ge
                   \frac{c}{1+H^2\,\mathrm t|D^{-1}|^2}.              \tag{3}
\]

[Chung and Li, Corollary 7.9](../audits/literature/CL15/readme.md#yin), treat a scalar with absolutely summable convolution inverse on a countable amenable group.
[Hayes, Theorem 1.1 and Corollary 4.11](../audits/literature/Hay17/readme.md#yin), give the strict inequality for a square matrix with bounded convolution inverse over a countable sofic group.
For a different use of convolution modulo integers with square summable coefficients see [Hayes, Theorem 1.3 and the preceding discussion](../audits/literature/Hay21/readme.md#yin).
These are comparisons.
The proof below uses no positivity theorem for dynamical entropy.

### Sums and products of generalized inverses

Form a matrix \(T\) by addition, multiplication and adjoints from rectangular integral group-ring matrices and the \(D_\nu^\dagger\) of such matrices.
Count appearances of the latter with multiplicity in the expression and put
\[
                         E=\sum_\nu\mathcal P(D_\nu).
\]
All summands are finite and nonnegative.
One may select blocks by integral matrices.
If \(E=0\), then
\[
        \boxed{\quad\mathrm t|T|<\infty
                      \quad\Longrightarrow\quad T\text{ is over }\mathbb ZG .\quad}       \tag{4}
\]
In particular the ring obtained by adjoining the entries of all these zero-logarithm generalized inverses to \(\mathbb ZG\) meets the trace-class space \(L^1(\mathcal N(G),\tau)\) exactly in \(\mathbb ZG\).

There is also a conclusion for
\[
                         \lim_{s\to\infty}s\,d_T(s)=0 .                \tag{5}
\]
When \(E=0\), (5) suffices for (4)'s conclusion if there is a family of integral matrices \(W\) acting on the output space of \(T\) with common kernel zero such that \(WT\) is over \(\mathbb ZG\) for each \(W\).
One can instead use right multipliers by applying this to \(T^*\).
No uniform bound on the sizes or norms of the multipliers is required.

### A quantitative coefficient estimate

Let \(\varphi:[0,\infty)\to[0,1]\) equal one up to \(1\), vanish from \(2\) on and be linear in between.
For \(R>0\) put \(T_R=T\varphi(|T|/R)\).
For a bounded matrix \(B\) take the supremum of the distances from the integers over all Fourier coefficients of its entries,
\[
                 \Delta(B)=\sup_{i,j,g}
                  \operatorname{dist}(\tau(g^{-1}B_{ij}),\mathbb Z).
\]
For \(0<\eta\le1,\ 0<p\le1\) the following implication holds.
\[
 \begin{split}
 \Delta(T_R)\ge\eta,\qquad
           p\,\mathrm t|T_R|^2\le 10^{-12}\eta^2
       \quad\Longrightarrow\quad
 \frac p{16}
       &\le 2E+\int_{(R,\infty)}
                        \log(1+120p s/\eta)\,d\mu_T(s).              \tag{6}
 \end{split}
\]
If \(E=0\) and (1) holds with \(T\) in place of \(D^\dagger\), then \(\Delta(T_R)\to0\) along any \(R\to\infty\) with \(R d_T(R)\to0\).
This approximation of coefficients on the indicated scales uses no multiplier hypothesis.

## Argument

### Residues of finite rational matrices

For a finite rational matrix \(M\) with \(l\) columns, let \(q(M)\) be the number of images of \(\mathbb Z^l\) modulo the integral lattice in the target.
This is the index of the subgroup of integral inputs with integral output.
For compatible matrices,
\[
          q(M+N)\le q(M)q(N),\qquad q(MN)\le q(M)q(N).
\]
For sums intersect the two subgroups.
For products first require \(Nv\) integral and then require that integral vector to have integral output under \(M\).
Push adjoints to the leaves of an expression, using \((D^\dagger)^*=(D^*)^\dagger\).

Write \(\det_+ D\) in this finite argument for the product of positive singular values.
If \(D\) is integral and \(B=DD^*\), then
\[
                        q(D^\dagger)\le\det_+ B=(\det_+ D)^2.          \tag{7}
\]
Indeed \(D^\dagger B=D^*\) and \(D^\dagger\) kills \(\ker B\).
In \(\operatorname{im}B\) the orthogonal projection of the integer lattice is a lattice \(J\), since the projection is rational by choosing an independent set of columns and inverting its Gram matrix.
The quotient of the original lattice by the sum of its intersection with \(\ker B\) and its image under \(B\) identifies with \(J/BJ\).
Its order is the absolute determinant of \(B\) on the image, by comparing volumes of fundamental parallelepipeds.
This also covers \(B=0\).

### Recovering one separated coefficient

Take real \(N\)-by-\(N\) matrices \(M=L+Y\) with \(M\) rational.
Assume, as \(N\to\infty\), that all but \(o(N)\) diagonal entries of \(L\) have distance at least \(d=\eta/2\) from \(\mathbb Z\) and
\[
                p\,\|L\|_{\rm HS}^2\le 2\cdot10^{-12}\eta^2 N          \tag{8}
\]
in ordinary Hilbert–Schmidt norm, with \(p,\eta\) fixed.
We show that eventually
\[
         pN/16 \ \le\ \log q(M)+
                   \operatorname{Tr}\log(I+120p|Y|/\eta).            \tag{9}
\]

Choose \(S\) by including each good diagonal position independently with probability \(p\).
For \(m=|S|\) and principal submatrices indicated by \(S\), with probability at least \(4/5\) for large \(N\),
\[
             m\ge pN/2,\qquad
       \|L_S-\operatorname{diag} L_S\|_{\rm HS}^2\le d^2 m/10^6 .
\]
Indeed the count concentrates by its binomial variance and the expected off-diagonal sum is at most \(p^2\|L\|_{\rm HS}^2\).
Use (8) and Markov's inequality.

For any such \(S\), at least three quarters of the vectors \(v\in\{-1/2,1/2\}^m\) have
\[
           \|(L_S-\operatorname{diag} L_S)v\|\le d\sqrt m/100 ,
\]
by averaging squared norms over the cube.
Among them take a code with every pair differing in at least \(m/8\) coordinates and size at least \(\exp(m/5)\) for large \(m\).
Indeed the greedy selection removes at most \(\sum_{j\le m/8}\binom mj\) at a time, bounded by \(7^{m/8}(1+1/7)^m\) by the binomial theorem.
For two codewords the Euclidean distance of the difference of the \(L_S\)-outputs from \(\mathbb Z^m\) is at least
\[
                  d\sqrt{m/8}-2d\sqrt m/100>d\sqrt m/4.
\]
The \(M_S\)-outputs on the centered cube have at most \(q(M)\) residues, since differences of inputs are integral and extending by zero and restricting preserve this bound.

The \(Y_S\)-outputs lie in the image of the ball of radius \(\sqrt m\).
This ellipsoid is covered by at most
\[
                     \det(I+60|Y_S|/d)
\]
balls of radius \(d\sqrt m/10\).
To see this rescale to the unit input ball and discard the axes of length at most \(d/20\), incurring error at most \(d/20\).
In the retained ellipsoid take a maximal \(d/20\)-separated set.
Balls of radius \(d/40\) there have disjoint interiors and lie in the \(3/2\) dilation of that ellipsoid, so comparison of volumes gives the bound by multiplying \(60s/d\) over the retained singular values \(s\).
The zero-dimensional cover has one member.
Two codewords with equal \(M_S\)-residues cannot have their \(Y_S\)-outputs in the same ball, by the separation for \(L_S\).
Consequently
\[
                 m/5\le\log q(M)+\log\det(I+60|Y_S|/d).             \tag{10}
\]

For \(a>0\), factoring \(Y\) by its polar decomposition gives
\[
      \det(I+a|Y_S|)^2
               \le\det(I+a(|Y|)_S)\det(I+a(|Y^*|)_S).
\]
Indeed write \(aY_S=A^*B\) by restricting the columns of the two square-root factors, with Gram matrices \(a(|Y^*|)_S,a(|Y|)_S\), using a unitary extension of the polar part.
Right multiply \(A\) by a unitary making \(A^*B\) positive with eigenvalues the singular values of \(aY_S\).
Apply Cauchy–Schwarz to the exterior products of the columns of \(\binom IA,\binom IB\), which gives the inequality by the Gram formula.
For a positive \(J\), the principal minor expansion gives
\[
              \mathbb E\det(I+aJ_S)\le\det(I+ap J).
\]
Each degree \(k\) minor occurs with probability at most \(p^k\).
By concavity of the logarithm and equality of the singular lists for \(Y,Y^*\), the expected logarithm on the right of (10) apart from \(\log q(M)\) is at most \(\operatorname{Tr}\log(I+60p|Y|/d)\).
Use nonnegativity on the discarded samples and \((4/5)(pN/2)/5\ge pN/16\) to obtain (9).
The factor \(p\) inside the logarithm is important at the scale of (1).

### Finite models and truncations

Reduce to the finitely generated subgroup containing the input supports, using the decomposition over right cosets.
It is sofic and the trace distributions and affiliated operations are preserved.
Use finite permutation models with the [word ball convention of C974](Yin_C_A0974_v1.md#models-and-measurements).
One may send each generator to the permutation acting by its inverse on a right set, thus getting a left representation of the free group.
Choose words for all labels and use transposes for their inverses.
Take model sizes \(N\to\infty\), repeating copies if necessary.
In particular the argument also works for finite groups.
Use a subscript \(N\) for the finite evaluations and the normalization \(1/N\) on their ordinary traces, summing over matrix indices.

For fixed matrices of group polynomials, normalized traces converge by the word tests.
More precisely, each given diagonal block has diagonal entries equal to the corresponding group trace except at \(o(N)\) sites, since only finitely many words occur.
This extends in mean square on the diagonal to fixed continuous functions of bounded selfadjoint polynomial matrices by uniform polynomial approximation on a common compact interval.
Entries of a product of finitely many such functions and fixed polynomial blocks admit the same approximation by polynomial blocks.

For clarity we give the needed extension to our unbounded expressions.
For each integral leaf \(D\) to be inverted, singular measures converge weakly by moments and the common norm bound.
The kernels also converge in normalized dimension.
Indeed for a common bound \(K\ge2\) and a matrix with \(l\) columns before evaluation we have
\[
  0\le \frac1N\log\det_+ D_N,\qquad
  \frac1N\#\{0<s_i(D_N)\le\epsilon\}
                 \le\frac{l\log K}{|\log\epsilon|}\quad (0<\epsilon<1).
\]
The product of positive squared singular values is a positive integer by the characteristic polynomial, which gives both bounds.
Approximating the zero atom by continuous cutoffs now proves kernel convergence.
In particular after a subsequence common to the finitely many leaves we have
\[
       b_D=\lim_N N^{-1}\log\det_+D_N\in[0,\mathcal P(D)] .             \tag{11}
\]
To see the upper bound replace the logarithm by \(\log\max(s,\epsilon)\), subtract the exact zero contribution and let \(\epsilon\downarrow0\).
Thus the negative logarithm on the positive spectrum is integrable.
Compare the integral approximation estimate in [ES05](../audits/literature/ES05/Yin_U001.md#es05-u001), whose use of the positive determinant is related to the rectangular argument above.

Replace each \(D^\dagger\) by a bounded continuous regularization \(h_\epsilon(D^*D)D^*\), with \(h_\epsilon(s)=1/s\) for \(s\ge\epsilon^2\) and constant below that threshold.
It differs from \(D^\dagger\) only on the part with singular values in \((0,\epsilon)\).
For the whole expression the rank of the change is bounded by the sum of those ranks over all occurrences, by telescoping and the rank bounds for sums and products.
This tends to zero as \(\epsilon\downarrow0\) both in the limit algebra and uniformly for the models with normalized rank.

For any continuous function on \(\mathbb R\) with equal limits at both ends, its values on the selfadjoint dilation
\[
                    \mathcal H(T)=\begin{pmatrix}0&T\\T^*&0\end{pmatrix}
\]
can therefore be compared with the same function for the regularized expression in normalized Hilbert–Schmidt norm.
Indeed for a resolvent at \(i\) or \(-i\), the rank of the change is bounded by twice the rank change for \(T\), by the resolvent identity, with norm at most two.
The same small-error conclusion follows for polynomials in the two resolvents by telescoping, and these approximate the given function uniformly.
For the last assertion the Cayley transform identifies the one-point compactification with the circle, where trigonometric polynomials are dense.
For fixed \(\epsilon\) the regularized expressions are uniformly bounded and the preceding polynomial argument applies.

Taking even functions and restricting to the input block gives weak convergence of the singular measures of \(T_N\) to \(\mu_T\) on \([0,\infty]\), without loss of mass at infinity.
In particular the normalized squared Hilbert–Schmidt norms of \((T_N)_R\) converge to \(\mathrm t|T_R|^2\).
Using \(s\mapsto s\varphi(|s|/R)\) and the upper right block gives mean square convergence of diagonal entries of each selected block of \((T_N)_R\) to the corresponding coefficient at the identity of \(T_R\).
This holds also after left multiplication of that block by any fixed group word, since the rank estimate for resolvents gives the same Hilbert–Schmidt approximation after this multiplication.
Thus we obtain the same diagonal conclusion for any requested Fourier coefficient.

### The logarithm lost at infinity

For a sequence of finite matrices \(Z_N\) of fixed block sizes times \(N\) let
\[
        e(Z)=\lim_{K\to\infty}\limsup_N
                 \frac1N\sum_i\log_+(s_i(Z_N)/K),\qquad \log_+(0)=0 .
\]
This vanishes for uniformly bounded sequences and is subadditive under both sums and products.
For sums, the singular count above \(2t\) is at most the sum of the two counts above \(t\), by restriction to the intersection of subspaces where each norm is at most \(t\).
Integrate against \(dt/t\) from \(K\).
For products, if the first \(j\) singular values of the product exceed \(K^2\), their product is at most the product of the first \(j\) singular values of each factor by the norm on the \(j\)-th exterior power.
Take \(j\) to be the exact count above \(K^2\), divide by \(K^{2j}\), take logarithms and discard negative contributions for each factor.

For the sequence of generalized inverses of \(D_N\), on the subsequence of (11),
\[
                        e(D^\dagger)=\mathcal P(D)-b_D .
\]
Indeed the truncated logarithmic sum in this definition is the difference of the two finite logarithms in the proof of (11) at \(\epsilon=1/K\), with the zero contribution excluded in both.
It follows that
\[
                  e(T)\le\sum_\nu(\mathcal P(D_\nu)-b_{D_\nu}).
\]
The bounded approximation and truncation arguments above are used for distributions, independently of this possible loss in the logarithms.

Now take one coefficient in \(\Delta(T_R)\) of distance greater than \(3\eta/4\).
Let \(M\) be its block of \(T_N\) after the corresponding permutation on the left, \(L\) the same selection from \((T_N)_R\), and \(Y=M-L\).
Here \(M\) is rational by ordinary elimination for the inverse between rational support spaces, and all three are real.
The diagonal convergence and the bound on \(\mathrm t|T_R|^2\) verify the hypotheses for (9).
The residue count by (7) satisfies
\[
                   \limsup_N\frac1N\log q(M)
                               \le 2\sum_\nu b_{D_\nu}.
\]
Writing \(a=120p/\eta\) and \(\psi(s)=s(1-\varphi(s/R))\), the logarithm in (9) divided by \(N\) is bounded above by the normalized sum of \(\log(1+a\psi(s_i(T_N)))\), since a block selection is contractive on singular values.
For \(K>2R\), clipping this function at its value at \(K\) leaves a bounded continuous function with limit at infinity, and the error is at most \(\log_+(s/K)\).
Thus the upper limit is at most
\[
              \int_{(R,\infty)}\log(1+a s)\,d\mu_T(s)+e(T).
\]
Combining inequalities gives (6) since \(2b_D+\mathcal P(D)-b_D\le 2\mathcal P(D)\).
Unbounded logarithms of finite inverses need no convergence assumption in this argument.

### Integer recovery

Assume \(E=0\), \(K=\sup_s s d_T(s)<\infty\), and consider any sequence \(R\to\infty\) with \(R d_T(R)\to0\).
The estimate
\[
             \mathrm t|T_R|^2\le\int_0^{2R}2s d_T(s)\,ds\le4KR
\]
allows \(p=\alpha/R\) in (6) for sufficiently small fixed \(\alpha>0\) depending on \(K,\eta\).
For \(a=120\alpha/\eta\) the right integral in (6) multiplied by \(R\) is
\[
       R d_T(R)\log(1+a)
               +\int_1^\infty \frac{a}{1+au}R d_T(Ru)\,du .
\]
This tends to zero by dominated convergence since \(R d_T(Ru)\le\min(R d_T(R),K/u)\).
This contradicts (6) for any fixed \(0<\eta\le1\) if \(\Delta(T_R)\ge\eta\) infinitely often.
Thus \(\Delta(T_R)\to0\).

If \(\mathrm t|T|<\infty\), (5) holds and the coefficients of \(T_R\) converge uniformly to those of \(T\) since the error in trace norm tends to zero.
Every limiting coefficient is integral.
The Fourier coefficients vanish at infinity since they are uniform limits of those of bounded truncations, which are square summable.
Only finitely many can therefore be nonzero.
They determine \(T\), since a trace-integrable entry defines a normal functional and the group ring is weak-star dense.
This proves (4).

More generally under (5), take \(R=2^m\) and round the coefficients of \(T_R\) to their nearest integers for large \(m\), giving matrices \(J_m\) of finite support.
The rounding errors tend to zero uniformly.
Each coefficient changes before rounding by at most
\[
              \mathrm t|T_{2R}-T_R|\le 4R d_T(R)\to0 .
\]
Thus all the \(J_m\) eventually equal a single matrix \(J\).
For each given \(W\) in the statement, \(WT_R=(WT)\varphi(|T|/R)\) tends to \(WT\) in trace norm since \(WT\) is bounded.
On the other hand each coefficient of \(WT_R\) tends to the corresponding coefficient of \(WJ\), using finite support of \(W\).
So \(WJ=WT\).
The range support of \(J-T\) lies in every such kernel, hence vanishes.
This proves the assertion with multipliers.

### Passing from entries to an integral inverse

If \(\mathcal P(D)=0\), apply (4) to \(D D^\dagger,D^\dagger D\).
They are bounded, so both projections have entries in \(\mathbb ZG\).
In any integral orthogonal projection the trace of each diagonal entry is zero or one.
A zero makes the whole coordinate column vanish since that trace is the sum of squared coefficient norms in the column.
A one gives the same conclusion for the complementary projection.
Thus these are coordinate projections, with the missing coordinates precisely the zero rows and columns, respectively.
The remaining matrix is square by equality of the two support traces, and it has an actual affiliated inverse.

With (1), choose \(R\to\infty\) along the indicated sequence for \(T=D^\dagger\).
Deleting the zero coordinates does not change the positive spectrum, so work with the remaining square matrix.
Round \(T_R\) to an integral matrix \(J_R\) of finite support as before.
The uniform coefficient error tends to zero, and \(DT_R=\varphi(|T|/R)\to I\) in trace norm.
Thus \(DJ_R\) has all coefficients uniformly within \(o(1)\) of the corresponding integers of \(I\).
For large \(R\) this forces \(DJ_R=I\), hence \(J_R=D^{-1}\).
Conversely an integral inverse gives logarithm zero by nonnegativity in (11) for both matrices, since the singular values of the inverse have the reciprocal law by polar decomposition.
This proves (2).
For the infinite cyclic generator \(s\), \(1-s\) has logarithm zero, by the circle mean of \(\log|1-e^{i\theta}|\), but augmentation prevents an integral inverse.
Its inverse has \(t d(t)\to 1/\pi\) by the same circle law.
For the mean, the averages of \(\log|1-r e^{i\theta}|\) vanish for \(0<r<1\) by the power series, and convergence in the integral follows from \(|1-r e^{i\theta}|^2\ge r|1-e^{i\theta}|^2\) and integrability of \(\log|\theta|\) at zero.

Finally let \(D\) be as in (3) and \(T=D^{-1}\).
If every coefficient of \(T\) were within \(1/(2H)\) of an integer, rounding would give a finite integral \(J\) with every coefficient of \(DJ-I\) at most \(1/2\) in modulus.
That would be an integral inverse.
Thus for all large \(R\), \(\Delta(T_R)\ge1/(4H)\) by trace norm convergence.
Use \(\eta=1/(4H)\) and \(p=10^{-12}/(16(1+H^2\,\mathrm t|T|^2))\) in (6) and let \(R\to\infty\).
The integral tends to zero, proving (3).

## Current assessment

[Selected decision](#decision-reviewed-integer-recovery)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T17:42 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Rectangular strict determinant criterion, quantitative bound, expressions, integer recovery and (6). |
| argument | [Argument](#argument) | Finite residues, restriction and packing, permutation models, logarithmic losses and rounding. |
| dependency | [C764](Yin_C_A0764_v1.md#decision-reviewed-cyclic-functions) | Affiliated calculus, subgroup inclusions and rank conventions only. |
| dependency | [C974](Yin_C_A0974_v1.md#decision-reviewed-uniform-sofic) | Finite permutation approximation convention and word tests only. |

### Decision reviewed-integer-recovery

| Field | Value |
| --- | --- |
| date | 2026-12-29T17:50 |
| status | proved |
| reason | Random principal restrictions detect a nonintegral coefficient with exponentially many separated outputs. The denominator controls both the finite residue count and the logarithmic loss under inversion. R2368 confirms the estimate at the required scale and the recovery arguments. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Rectangular strict determinant criterion, quantitative bound, expressions, integer recovery and (6). |
| argument | [Argument](#argument) | Finite residues, restriction and packing, permutation models, logarithmic losses and rounding. |
| dependency | [C764](Yin_C_A0764_v1.md#decision-reviewed-cyclic-functions) | Affiliated calculus, subgroup inclusions and rank conventions only. |
| dependency | [C974](Yin_C_A0974_v1.md#decision-reviewed-uniform-sofic) | Finite permutation approximation convention and word tests only. |
| review | [R2368](../audits/reviews/Yin_R_A2368_v1.md#finding) | Independent inspection of the full statement and proof, including (1)–(6), the ring intersection, the cyclic example and the source interfaces. |

---
author: Yin
---

# Height approximation and rationality of a measurable line on one group

On 16 December 2026 UTC the delegated researcher for Yin applied the [height of C676](Yin_C_A0676_v1.md#statement) and the [weighted polynomial method of C710](Yin_C_A0710_v1.md#statement) to the rank closure in [A0003](../tasks/Yin_T_A0003_v3.md#contract), [A0007](../tasks/Yin_T_A0007_v4.md#contract) and [A0008](../tasks/Yin_T_A0008_v2.md#contract).
The main researcher asked whether the required invariance can be imposed without a loss of rank and whether one can allow a merely measurable target function.
We show that rank approximation of an invariant subspace can be made invariant at the cost of allowing a lower semicontinuous extension of the height.
This gives a rationality assertion even when only a nonzero part of a line is given over the rank closure.

## Statement

Let \(G\) be a discrete group satisfying \(D(G)\), meaning that the logarithmic Fuglede–Kadison determinant \(\mathcal P\) omitting zero is nonnegative on square matrices over \(\mathbb ZG\).
Use left convolution, \(M_G\) with canonical trace \(\tau\), the affiliated algebra \(U_G\) and the unnormalized matrix trace \(\operatorname{tr}\).
Let \(A\le G\) be torsion-free abelian, \(X=\widehat A\) with Haar probability \(\mu\), \(k=\overline{\mathbb Q}\) and \(K\subseteq k\) a subfield stable under complex conjugation.
Write \(R_K(G)\) and \(E_K(G)\) for the actual regular closure of \(KG\) in \(U_G\) and its rank closure.
Put \(F_K=\operatorname{Frac}(KA)\), viewed as measurable functions on \(X\) by [C552](Yin_C_A0552_v1.md#intersections-and-countable-groups).
Subspaces in a finite number of coordinates are given by matrix projections over \(M_G\).
They are called subspaces over a subring when their orthogonal projections have entries there.
Images and sums are closed.
We identify projections with their subspaces and use \(d(W)=\operatorname{tr}P_W\).

1. If \(V\) is a projection over \(M_A\) of pointwise rank at most one and there is a nonzero subspace over \(E_K(G)\) below \(V\), then \(V\) has pointwise rank one almost everywhere and its entries are in \(F_K\).
   In particular, if a nonzero subspace over \(E_K(G)\) is contained in the graph of any \(f\in U_A\), then \(f\in F_K\).
   There is no boundedness hypothesis on \(f\).
2. Consequently
   \[
                         E_K(G)\cap U_A=F_K .                        \tag{1}
   \]
   In particular, if \(p\ne0\) is a projection over \(E_K(G)\) commuting with \(A\), then \(pf\in E_K(G)\) for \(f\in U_A\) implies \(f\in F_K\).
3. For an arbitrary subspace \(W\) over \(E_K(G)\), if the support \(V=s(\mathbb E_A P_W)\) of the entrywise subgroup expectation has pointwise rank at most one, it is over \(F_K\).
   The [last section](#an-additional-condition-for-arbitrary-size) also treats arbitrary pointwise rank under a group condition.

Only the original \(G\) is subject to the determinant hypothesis.
Torsion outside \(A\) is allowed.
The only property of the trace on a nonzero scalar projection \(p\in E_k(G)\) commuting with \(A\) that we will require is
\[
              \tau(p e)>0\qquad(0\ne e=e^2=e^*\in M_A).             \tag{2}
\]
We deduce it below from the same argument as the one for lines.

## Approximating invariant subspaces

For projections of the same size put
\[
        \rho(Y,Z)=\operatorname{rk}(P_Y-P_Z)
                    =d(Y)+d(Z)-2d(Y\cap Z).
\]
The kernel of the difference is the sum of the common range and the common kernel, which proves the equality.
We use the [operations and limits of C417](Yin_C_A0417_v1.md#operations-and-limits) over any of the indicated conjugation-stable fields.
In particular finite joins, meets, relative inverses and supports are continuous in rank distance.
Arbitrary joins of subspaces over \(E_K(G)\) stay over it, by rank convergence of the increasing net of finite joins.

### A number field and its subspaces

Fix a height \(h\) as in [C676, condition 2](Yin_C_A0676_v1.md#statement).
Take a number field \(L\subseteq k\) containing \(i=\sqrt{-1}\), an order \(O\) from a power basis as in [C710](Yin_C_A0710_v1.md#a-lower-bound-independent-of-the-coefficient-frequencies), and a set \(\Sigma\) of representatives of conjugate pairs of embeddings, including the given embedding \(1\).
Write \(s=|\Sigma|\).
For fixed ambient size \(l\), use tuples \(Y=(Y_\sigma)_{\sigma\in\Sigma}\) obtained by taking the same finite system over \(LG\) at the indicated embeddings and projecting its kernel onto the same \(l\) coordinates.
We always use the equations at an embedding, without assuming preservation of orthogonality under it.
Each component is over \(R_k(G)\).
Every subspace over \(R_k(G)\) occurs as the given component of such a tuple for some \(L\), by [C516](Yin_C_A0516_v1.md#a-single-graph-for-both-tails).
These tuples are closed under componentwise sums and intersections, by adding the two systems with the appropriate linear equations on their selected variables.
These equations give the claimed closed subspaces by passage to affiliated modules as in [C516, (3)](Yin_C_A0516_v1.md#a-single-graph-for-both-tails).

Let \(\widetilde Y\) be the subspace given by replacing the coefficients of the system by their rational multiplication matrices on the power basis and selecting all corresponding coordinates.
It is over \(R_{\mathbb Q}(G)\).
The same fixed invertible evaluation matrix on the \(l\) output coordinates takes it to the direct sum of all the \(Y_\sigma\) and their complex conjugates in the group basis.
This is the simultaneous change of coordinates on the equations and the coordinate image in [C710, (3)](Yin_C_A0710_v1.md#a-lower-bound-independent-of-the-coefficient-frequencies).
In particular \(\widetilde Y\) is independent of the chosen presentation and respects both lattice operations.
Set \(H_L(Y)=h(\widetilde Y)\).
It is nonnegative, finite, submodular and invariant under simultaneous multiplication of the components by the same diagonal group element, by C676.

Take the closure of these tuples for the sum of the distances \(\rho\).
The resulting tuples have components over \(E_k(G)\), and they form a complete sublattice by finite continuity and normality of the trace.
For a tuple \(Y\) in the closure put
\[
   \bar H_L(Y)=\lim_{\epsilon\downarrow0}
       \inf\left\{H_L(Z): Z\text{ given by a finite system},
                    \ \sum_{\sigma\in\Sigma}\rho(Y_\sigma,Z_\sigma)
                          <\epsilon\right\}.
\]
This nonnegative extended real function is lower semicontinuous by the triangle inequality and invariant under the same translations.
Its value on zero is zero.
It remains submodular.
Indeed for two tuples with finite values take approximating sequences attaining the respective limits.
Apply submodularity to the approximants and lower semicontinuity to their joins and meets.
When one value is infinite the desired inequality is immediate.

### The determinant inequality on the closure

For a fixed \(Y\) with \(\bar H_L(Y)<\infty\), every matrix \(T\) over \(OG\) with \(ld\) columns and at most \(ld\) rows satisfies
\[
          \sum_{\sigma\in\Sigma}
                 \mathcal P(T^\sigma P_{Y_\sigma^{\oplus d}})
                              \ge -C_Y d,\qquad d\ge1,              \tag{3}
\]
with \(C_Y\) independent of all coefficients and supports in \(T\).
In fact on a tuple \(Z\) from a finite system the proof of C710, (3), gives a lower bound \(-d(H_L(Z)+C_{L,l})\).
The change of metric and its inverse use only the fixed evaluation matrix on domain and target, with rank at most \(2sld\), independently of the equations for \(Z\).
The integral inequality before that change uses additivity and nonnegativity in C676 on \(d\) copies of \(\widetilde Z\).

Take a sequence of such \(Z\) tending to \(Y\) with \(H_L(Z)\to\bar H_L(Y)\).
For fixed \(T,d\), the restricted matrices at each embedding converge in rank and are uniformly bounded in norm.
Consequently their logarithms \(\mathcal P\) are upper semicontinuous along this sequence.
Indeed rank convergence gives convergence of ranks, and the common norm bound gives convergence in trace \(2\)-norm by bounding the squared norm on the support of the difference.
Hence the traces of continuous functions of the squared absolute values converge by polynomial approximation on a compact interval.
Truncate the logarithm below at a finite level on the entire spectrum and subtract the value at zero times the kernel dimension.
This gives continuous upper bounds decreasing to the omitted-zero logarithm.
Applying this argument at the finitely many embeddings proves (3) with \(C_Y=\bar H_L(Y)+C_{L,l}\).

### Exact invariance of the approximants

Let \(W\) be a subspace over \(E_k(G)\) invariant under a subgroup \(J\le G\), acting diagonally on the left.
For every \(\epsilon>0\) there is a choice of \(L\) and a tuple \(Y\) in the closure above, with \(\bar H_L(Y)<\infty\), such that
\[
           \rho(Y_1,W)<\epsilon,\qquad
           gY_\sigma=Y_\sigma\quad(g\in J,\ \sigma\in\Sigma).          \tag{4}
\]
In fact first take a subspace over \(R_k(G)\) at distance less than \(\epsilon/2\) by C417.
Choose \(L\) and a tuple \(Z\) from equations for that subspace.
For a sufficiently large number \(M>0\) minimize
\[
                  \bar H_L(Y)+M\rho(Y_1,W)                          \tag{5}
\]
on the whole tuple closure.
This is lower semicontinuous and submodular, since dimension is modular and the dimension of intersection with \(W\) is supermodular.

For clarity, the [tail joins of C417](Yin_C_A0417_v1.md#maximization-on-a-complete-projection-lattice) work with lower semicontinuity.
Subtract the finite infimum to get a nonnegative function.
Its value at a finite join is at most the sum of the individual values.
For a sequence of values below \(2^{-j}\) the joins of the tails therefore have values at most the corresponding sums, by rank convergence and lower semicontinuity.
The decreasing limit of the tail joins is a minimizer.
The join of all minimizers is a minimizer by the same argument on finite joins.
This largest minimizer is invariant under every simultaneous translation by \(J\).
Comparison with \(Z\) gives \(\rho(Y_1,W)\le\rho(Z_1,W)+H_L(Z)/M\), proving (4).
We do not claim that the approximating invariant subspaces themselves come from finite systems.

## Polynomials with controlled coefficients

The order \(O\) and its embeddings will be chosen only after fixing an accuracy of approximation in (4).
We give a version of the [volume estimate of C710](Yin_C_A0710_v1.md#the-volume-estimate) in which the exponential rate at the given embedding is independent of \(s\).
For \(d\ge0\), \(f\in U_A\), and a polynomial \(P=\sum_{b=0}^d p_bY^b\) over \(kA\) write
\[
             \Phi_d(P)=\frac{P(f)}{(1+|f|^2)^{d/2}}.
\]
At \(d=0\) this just means \(p_0\).
Let \(\|P\|_1\) denote the sum of absolute values of its coefficients in the distinct monomials \(aY^b\), \(a\in A\).
Each monomial has normalized evaluation of modulus at most one, also when \(f\) is unbounded.

For positive integers \(t\to\infty\), take a list of \(N=N_t\) distinct such monomials with \(\log N=o(t)\), a measurable set \(S\subseteq X\), and a set \(E\subseteq S\).
For constants \(a>0,\ 0<\eta\le1\), let \(w=e^{-3at}\) on \(E\) and \(w=1\) elsewhere on \(S\).
Assume that on a complex linear subspace of dimension at least \(\eta N\) one has
\[
                   \|w\Phi_d(P)\|_{L^2(S,\mu)}
                                   \le e^{-at}\|P\|_2,              \tag{6}
\]
where the norm on the right is coefficient norm.
Put \(\lambda=\eta/2\).
For each fixed \(O,\Sigma\), for all sufficiently large \(t\) there is a nonzero polynomial \(P\) on the list with coefficients in \(O\) and
\[
 \begin{split}
            \|w\Phi_d(P)\|_{L^2(S,\mu)}&\le e^{-\lambda at},\\
            \|P\|_1&\le e^{at},\\
            \|P^\sigma\|_1&\le1\qquad(\sigma\ne1).
 \end{split}                                                       \tag{7}
\]
Indeed the proof of C710, (7), uses a product of complex disks in \(\mathbb C^{sN}\).
At the given embedding use radii \(e^{-\lambda at}/(8N)\), multiplied by \(e^{at}\) along the basis vectors of the subspace in (6) in an adapted orthonormal basis.
At all other embeddings take radius \(1/(8N)\) in the original coordinates.
The logarithm of the volume is at least
\[
              2N(\eta-\lambda)at-O(sN\log(2N)).
\]
It eventually exceeds the logarithm \(N\log c\) of the covolume of the lattice from \(O^N\), by [C352](Yin_C_A0352_v1.md#varying-the-archimedean-sizes).
Take the nonzero lattice difference of two points as in C710, using [Blichfeldt's principle in Vaughan, Theorem 3.8](../literature/pdf/VauND.pdf#page=4).
At the given embedding the orthogonal complement of the subspace in (6) costs at most \(\sqrt N\) in operator norm by the monomial bound.
The coefficient \(1\)-norm costs at most \(\sqrt N\) times coefficient \(2\)-norm.
These give (7).
Keeping the other radii independent of the desired accuracy is what permits the choice of \(\lambda\) independently of \([L:\mathbb Q]\).

For any measure \(0\le\nu\le\mu\) with \(m=\nu(S)>0\), (7) and concavity of the logarithm on the squared modulus give
\[
      \int_S\log|\Phi_d(P)|\,d\nu
              \le -m\lambda at-\tfrac12 m\log m+3at\,\mu(E).        \tag{8}
\]
Indeed use the probability \(\nu|_S/m\) and then remove the weight.
No lower bound on the density of \(\nu\) is used.

### The three choices of polynomials

In each case \(\mu(E)\) can be required to be arbitrarily small before \(t\) tends to infinity.
The supporting characters, the compact sets and all the constants in the construction are fixed before that limit.
We use the [localization on compact sets in C710](Yin_C_A0710_v1.md#localization-on-compact-sets), including its reduction to a countable subgroup when needed.
In particular the large box \(F_t\) of frequencies and the box \(F'_t\) with an \(O(t)\) margin removed satisfy \(|F'_t|/|F_t|\to1\), \(\log|F_t|=o(t)\).
The margin is chosen for all the fixed multipliers that occur in the corresponding test.

1. For a measurable \(S\) of intermediate measure choose a compact subset of its complement of positive measure \(b\).
   Take \(d=0,\ a=1,\ \eta=b/4\).
   The [scalar projection test of C710](Yin_C_A0710_v1.md#scalar-projections) gives (6) with the list \(F_t\), using its filter power \(3t\).
   The smaller weight \(e^{-3t}\) on the overlap \(E\) of the filter neighborhood with \(S\) preserves the estimate.
2. Suppose \(f\) is a root almost everywhere of a separable irreducible polynomial over \(F_k\).
   There is a compact set of measure \(b>0\) and there are Laurent polynomials \(B_t\) of degrees \(O(t)\) in finitely many fixed characters, with \(|f-B_t|\le e^{-3t}\) there and \(|B_t|\le e^{Ct}\) on \(X\), for fixed \(C\).
   This is exactly the local construction of [C710, (11)](Yin_C_A0710_v1.md#an-algebraic-function), using only simple roots on an open set and one measurable agreement of positive measure.
   Boundedness of \(f\) outside that set is immaterial.
   Take \(S=X,\ d=1,\ a=1,\ \eta=b/8\), on the list \(F_t\) times \(1,Y\).
   Use the same trial polynomials \((Y-B_t)w_0\) as in C710 with filter power \(\lceil(C+5)t\rceil\).
   On the compact set normalization only improves the bound.
   Off its open neighborhood use \(|f-B_t|/\sqrt{1+|f|^2}\le1+e^{Ct}\), and on the overlap \(E\) use the normalized monomial bound with the weight.
   This proves (6).
3. For arbitrary \(f\in U_A\) choose \(M_0\ge1\) with \(\mu\{|f|\le M_0\}>7/8\).
   Take \(S=X,\ d=t,\ \eta=1/16\) with any \(a\ge 2+2\log(1+M_0)\), and use \(F_t\) times \(1,Y,\ldots,Y^t\).
   We give the changes to the [rectangle argument of C710](Yin_C_A0710_v1.md#a-transcendental-function) to verify (6) for the normalized evaluation.

Partition the disk of radius \(M_0\) into sets of diameter at most \(e^{-20a}\).
As in C710 take disjoint compact sets \(K_j\) in the respective preimages with total measure at least \(3/4\), discarding those of measure zero.
Write \(b_j=\mu(K_j)\), and take centers \(c_j\) in the disk pieces.
Use disjoint open neighborhoods \(O_j\), \(E=\bigcup_j(O_j\setminus K_j)\), filter power \(p=\lceil10at\rceil\) and \(l_0=\lfloor t/2\rfloor\).
Use the polynomials \(w_j\) of [C710, (10)](Yin_C_A0710_v1.md#localization-on-compact-sets) with \(Y\)-degree at most \(t-l_0\), and set \(u_j=(Y-c_j)^{l_0}w_j\).
Reversing the \(Y\)-coefficients and inverting \((1-c_j Y)^{l_0}\) through degree \(t-l_0\) as there gives
\[
                    \|w_j\|_2\le 2^{2t} M_0^t\|u_j\|_2 .
\]
Indeed each inverse coefficient gains at most \(M_0^t\) compared with the bound for \(|c_j|\le1\).

For \(x\notin O_j\) the bound in (10) of C710 for \(w_j(x,y)\) holds also for \(w_j(x,y)/(1+|y|^2)^{(t-l_0)/2}\) with arbitrary \(y\in\mathbb C\), by the same coefficient sum before the filter is applied.
Thus both \(|u_j(x,y)|\) for \(|y|=1\) and \(|u_j(x,y)|/(1+|y|^2)^{t/2}\) for arbitrary \(y\) are bounded by
\[
       \sqrt{2N/b_j}\,3^{-p}(1+M_0)^{l_0}2^{2t}M_0^t \|u_j\|_2
                    \le e^{-3at}\|u_j\|_2 .
\]
Here \(N=(t+1)|F_t|\) and \(t\) is sufficiently large.
On \(K_j\), \(|\Phi_t(u_j)|\le \sqrt N e^{-20al_0}2^{2t} M_0^t\|u_j\|_2\le e^{-3at}\|u_j\|_2\).
The estimate on \(|y|=1\) gives the same orthogonality estimate on the disjoint neighborhoods as in C710,
\[
                 \Big\|\sum_j u_j\Big\|_2
                      \ge\tfrac12\Big(\sum_j\|u_j\|_2^2\Big)^{1/2}
\]
for large \(t\), since the list of sets is fixed.
Consequently the subspace of sums has dimension at least
\(\frac38 |F'_t|(t-l_0+1)\ge N/16\).
Outside \(E\) each summand has the small normalized bound at \(f\), and on \(E\) use the trivial normalized bound \(\sqrt N\) times coefficient norm of the sum before applying the weight.
These give (6).

## Faithfulness on a commuting projection

For any scalar projection \(u\) commuting with \(A\) write \(\nu_u(B)=\tau(u1_B)\) for Borel sets \(B\subset X\).
This measure is bounded by \(\mu\).
Suppose \(p\) as in (2) is nonzero and \(\nu_p(X\setminus S)=0\) for some \(S\) with \(\mu(S)<1\).
Then \(\mu(S)>0\).
Use test 1 above with its fixed \(\lambda>0\), putting \(\alpha=\tau(p)\).
Take \(0<\epsilon<\lambda\alpha/16\), and apply (4) to \(W=p,\ J=A,\ l=1\).
Write \(u=P_{Y_1}\) and \(m=\nu_u(S)\).
We have
\[
                  m\ge\alpha-\epsilon,\qquad
                  \nu_u(X\setminus S)\le\epsilon ,
\]
since the absolute trace pairing of \(u-p\) with any projection is bounded by \(\rho(u,p)\), using \(\|u-p\|\le1\).
Choose \(3\mu(E)<\lambda\alpha/16\) and the polynomials (7) for this number field.
Apply (3) with one copy and \(T=P\), here a scalar polynomial on \(A\).
All other embeddings have nonpositive logarithm by contractivity.
At the given embedding the logarithm equals \(\int_X\log|P|\,d\nu_u\) since \(u\) commutes with \(M_A\) and \(P\ne0\) almost everywhere by C552.
By (8) on \(S\) and the coefficient bound on its complement this is at most
\[
             -m\lambda t-\tfrac12m\log m+3t\,\mu(E)+\epsilon t .
\]
It tends to \(-\infty\), contrary to (3).
This proves (2).

## A measurable line

Let \(V\) and a nonzero subspace below it be as in part 1.
Take the join \(W\) of all subspaces over \(E_K(G)\) below \(V\).
Every \(a\in A\) preserves the collection under multiplication on the left, so \(P_W\) commutes with the diagonal \(A\).
All its entries thus commute with \(M_A\).
For a measurable unit column spanning \(V\), extended by zero on the rank zero set, compress \(P_W\) by this column to a scalar projection \(p\).
Such a column can be chosen by normalizing the first nonzero column at each point.
As \(P_W\le V\), we have
\[
                        P_W=pV,\qquad
                   p=\sum_i(P_W)_{ii}\in E_K(G).
\]
Here \(p\) commutes with \(M_A\), is zero on the rank zero set of \(V\), and is nonzero.
Thus (2) forces \(V\) to have rank one almost everywhere.
Choose a coordinate \(i\) with \(V_{ii}\ne0\) on a set of positive measure.
The support of \((P_W)_{ii}\) is \(p1_{\{V_{ii}\ne0\}}\) and belongs to \(E_K(G)\).
By (2) applied first to \(p\), then to this nonzero support, \(V_{ii}\ne0\) almost everywhere.

For every \(j\) set \(f=V_{ji}/V_{ii}\in U_A\).
Then
\[
                 pf=(P_W)_{ji}((P_W)_{ii})^\dagger\in E_K(G),
\]
where the dagger denotes relative inverse in the affiliated algebra.
For any \(f\in U_A\) with \(pf\in E_K(G)\) and \(p\) as above, the projection \(W_f=pP_f\) is over \(E_K(G)\), where \(P_f\) denotes the graph projection of \(f\).
Indeed \(W_f\) is the left support of the column \((p,pf)^{\mathsf T}\), and it commutes with \(A\).
We prove that \(f\in F_K\) in this generality.

### Polynomial zeros

For every polynomial \(P\in kA[Y]\) the element \(pP(f)\) is over \(E_k(G)\).
Its support is \(p1_{\{P(f)\ne0\}}\), a scalar projection commuting with \(A\).
By (2), either \(P(f)=0\) almost everywhere or \(P(f)\ne0\) almost everywhere.
This uses (2) for \(p\) if the support is zero and for the support itself otherwise.
In particular the ring generated by \(F_k\) and \(f\) embeds in the measurable functions with each nonzero member invertible there, by clearing denominators.
If \(f\) satisfies a nonzero polynomial relation over \(F_k\), a minimal equation is irreducible and separable.
This justifies the use of test 2 in that case, and the use of an ordinary determinant on the graph whenever the test polynomial is nonzero there.

### A large common part

Let \(\alpha=\tau(p)>0\).
Suppose \(f\notin F_k\).
If \(f\) is algebraic over \(F_k\), use test 2, and otherwise use test 3.
In either case \(\lambda>0\) is fixed independently of \(L\) and, for test 3, independently of \(a\).
Choose \(0<\epsilon<\lambda\alpha/100\).
Apply (4) to \(W_f,\ J=A,\ l=2\), writing \(U=P_{Y_1}\).
Let \(e\) be the join of the left and right supports of the four entries of \(U-W_f\).
These commute with \(A\), and \(\tau(e)\le8\epsilon\) since every entry has rank at most \(\rho(Y_1,W_f)\).
Put
\[
              q=p\wedge(1-e),\qquad r=(p\vee e)-q .
\]
Then \(q,r\) are orthogonal scalar projections commuting with \(M_A\), and
\[
                   m=\tau(q)\ge\alpha-8\epsilon,\qquad
                   \tau(r)\le16\epsilon .                           \tag{9}
\]
On both sides multiplication by \(q\) kills \(U-W_f\).
Since \(q\le p\) and \(q\) commutes with the entries of \(P_f\), it follows that \(qU=Uq=qP_f\), with scalar projections amplified diagonally.
The projection \(U\) is supported on \(p\vee e\) on both sides.
Thus it is the direct sum of \(qP_f\) and a projection supported on \(r\).
This separates the two parts before any polynomial is evaluated.
In particular the dimension estimate (9) is independent of the number of copies to be used in the test.

### Applying the determinant bound

For the order obtained in (4), use (7) for test 2 or 3 with \(3\mu(E)<\lambda\alpha/16\).
Write \(P=\sum_{b=0}^d p_bY^b\) for the resulting nonzero polynomial.
We have \(d=1\) or \(d=t\), respectively.
In the first case \(P(f)\) cannot vanish almost everywhere since \(f\notin F_k\).
In the second case use transcendence.
In both cases \(P(f)\ne0\) almost everywhere by the polynomial zero property.

On \(d\) pairs \(x_b,y_b\), \(0\le b<d\), use the matrix over \(OG\) in [C710, (5)](Yin_C_A0710_v1.md#a-lower-bound-independent-of-the-coefficient-frequencies),
\[
       T(x,y)=\left((y_b-x_{b+1})_{0\le b<d-1},\
                        \sum_{b=0}^{d-1}p_b x_b+p_d y_{d-1}\right).
\]
Each summand in (3) other than the given one is at most \(2d\log2\), by (7) and the norm bound on the first rows.
At the given embedding \(T\) commutes with \(q,r\) between the respective coordinate spaces because all its entries are in \(OA\).
On \(qP_f\) in each pair the isometric graph column is \((1,f)^{\mathsf T}/\sqrt{1+|f|^2}\) restricted to \(q\).
All entries of this column are bounded, also for unbounded \(f\).
The resulting square matrix on the \(q\) part is pointwise over \(M_A\) followed by compression by \(q\).
Its ordinary determinant before compression is \(\pm\Phi_d(P)\) by the elimination in C710.
It has full rank almost everywhere.
Thus the logarithm on this part is \(\int_X\log|\Phi_d(P)|\,d\nu_q\), bounded by (8).
Indeed the trace on \(qM_A\) integrates against \(\nu_q\) and the same is true on matrices with the sum convention.
One may first use bounded spectral functions and then truncate the logarithm as in (3).

On the part supported on \(r\), the first \(d-1\) rows have norm at most \(\sqrt2\), and the last row has norm at most \(e^{at}\).
The logarithm contributed by this part is at most
\[
                         2d\log2+\tau(r) at .                       \tag{10}
\]
To see this, the full restricted matrix has norm at most \(2e^{at}\).
The spectral space of its absolute value above \(2\) has dimension at most \(\tau(r)\), since otherwise it meets the kernel of the last row in positive dimension.
On all other positive singular values the logarithm is at most \(\log2\), and the total rank is at most \(2d\).
This proves (10) even if the remaining part has kernel.
The exact reducing projection in (9) ensures that such a kernel has no effect on the small values from the graph.

Combining (3), (8), (9) and (10) yields
\[
       -C_Y d\le 2sd\log2-\tfrac12 m\log m
                            -at\big(m\lambda-3\mu(E)-16\epsilon\big).
\]
The term in parentheses is at least \(\lambda\alpha/2\).
In test 2 the right side tends to \(-\infty\) with \(d=1\).
In test 3 take \(a\) so large that \(a\lambda\alpha/2>C_Y+2s\log2\) as well as meeting the lower bound imposed in that test.
This choice is made after fixing \(Y,L\) and before taking \(t\to\infty\).
Now \(d=t\) again gives a contradiction.
This proves \(f\in F_k\).

### Returning to \(K\)

Write \(f=P/Q\) with \(P,Q\in kA,\ Q\ne0\).
The identity
\[
                        Q(pf)-Pp=0
\]
is preserved upon applying every automorphism of \(k\) fixing \(K\) to the coefficients of \(P,Q\), with \(pf,p\) unchanged.
For clarity, approximate the column \((p,pf)^{\mathsf T}\) by columns over \(R_K(G)\) in rank distance.
For each approximant its image is given by equations over \(KG\) by C516.
The rank of a row \((-P,Q)\) on that image is a difference of kernel dimensions for the equations with and without the extra row.
This rank is unchanged by the automorphism by [C352](Yin_C_A0352_v1.md#statement) under \(D(G)\).
Pass to the limit by continuity of multiplication and rank in rank distance.
The transformed denominator still has full support, so \(p\) times the transformed quotient equals \(pf\).
By (2) the transformed quotient agrees with \(f\) almost everywhere.
Normalize numerator and denominator on a basis of a fixed finitely generated subgroup as in [C710, changing the coefficient field](Yin_C_A0710_v1.md#changing-the-coefficient-field).
Uniqueness of the normalized relatively prime pair and extension of embeddings there give \(f\in F_K\).

The ratios \(V_{ji}/V_{ii}\) now give a spanning column over \(F_K\).
Its orthogonal projection is over that field by conjugation stability and the formula for a line.
This proves part 1, including the graph assertion by using its first coordinate.
Taking \(p=1\) proves the forward inclusion of (1), and the inverse of each nonzero element of \(KA\) belongs to \(R_K(G)\) by full support.
This proves part 2.
For part 3 note that \(s(\mathbb E_A P_W)\) is the smallest projection over \(M_A\) containing \(W\), by faithfulness of the trace applied to the compression by its complement.
Apply part 1 if \(W\ne0\), the zero case being immediate.

## An additional condition for arbitrary size

Suppose there is a finite-index subgroup \(A_0\le A\) such that
\[
           \{g\in G:\text{the conjugacy orbit of }g
                         \text{ under } C_G(A_0)\text{ is finite}\}
                       \ \subseteq B                                \tag{11}
\]
for a torsion-free abelian subgroup \(B\le G\).
Then \(s(\mathbb E_A P_W)\) is over \(\operatorname{Frac}(KA)\) in every size for every subspace \(W\) over \(E_K(G)\).
The condition includes the case where the indicated set is \(A_0\).

First use \(A_0\) itself and put \(V_0=s(\mathbb E_{A_0}P_W)\).
Let \(Z\) be the largest subspace over \(E_K(G)\) below \(V_0\), which contains \(W\).
It is invariant under \(C_G(A_0)\), by the same maximality as for a line.
The Fourier coefficients of each entry of \(P_Z\) are square summable and constant on the indicated conjugacy orbits.
Thus the entries are in \(M_B\) by (11), and by (1) they are over \(\operatorname{Frac}(KB)\).
Take a common nonzero right denominator over \(KB\).
The resulting matrix over \(KB\) has closed image \(Z\), since the denominator has dense range.
Split its columns as finite sums of columns over \(KA_0\) times representatives on the right of the cosets \(A_0g\).
For a projection over \(M_{A_0}\) to contain \(Z\) is equivalent to containing all those coefficient columns, by disjoint Fourier supports after multiplication on the left by its complement.
Their closed span over the affiliated algebra therefore has projection \(V_0\), since \(W\le Z\le V_0\).
Gaussian elimination over \(\operatorname{Frac}(KA_0)\) or the formula for a projection onto independent columns gives \(V_0\) over that field.
Here every nonzero minor over the field is nonzero almost everywhere by C552.

Now use representatives \(a_1,\ldots,a_m\) of \(A/A_0\) and replace \(W\) by the image of \(W\) under the column \(J=(a_i I)_i\).
The new subspace is over \(E_K(G)\).
Write \(U\) for the support of the expectation of its projection onto \(M_{A_0}\).
By the first step \(U\) is over \(\operatorname{Frac}(KA_0)\).
We have
\[
                          J^* U J=m\,s(\mathbb E_A P_W).           \tag{12}
\]
Indeed put \(D=\mathbb E_A P_W\).
The projection of \(JW\) is \(JP_WJ^*/m\), since \(J^*J=m I\).
By the tower identity and bimodularity the expectation defining \(U\) is the entrywise expectation of \(JDJ^*/m\) from \(A\) to \(A_0\).
That expectation is averaging the coefficient twists by the characters \(\chi\) of \(A/A_0\), by the finite character sum.
The columns \(\chi(J)\) have mutually orthogonal ranges, since \(\chi(J)^*\psi(J)=m I\) for \(\chi=\psi\) and zero otherwise.
Thus the support of the average is the sum of the twisted support projections \(\chi(Js(D)J^*/m)\).
It follows that \(J^* U J=m\,s(D)\), proving (12) and the desired rationality.

Only the scalar result (1) was required in this last step.
Neither (11) in general nor a corresponding assertion for a field of arbitrary complex coefficients is deduced here.
The argument uses the uniform bound (3) on all last rows, which does not follow here from individual finiteness of logarithms.
The inputs for localization, the lattice, algebraic branches and coefficient descent are those in [C710](Yin_C_A0710_v1.md#scope), with the changed disk radii, normalized evaluations and trace estimates given above.

## Current assessment

[Selected decision](#decision-reviewed-measurable-lines)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-16T00:11 |
| status | open |
| reason | The height extension allows invariant projections, so all iterations of the polynomial use one common summand. Verify the approximation and lattice constants, including when a line is given only on a small subspace, and the final finite-index comparison. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A line detected on a nonzero subspace over the rank closure is rational. Equations (1)–(2) and the separate condition for higher rank. |
| argument | [Height](#approximating-invariant-subspaces) | Rationalized systems over one number field, closure of tuples, lower semicontinuity of the height, the determinant inequality and the strictly invariant approximants (3)–(5). |
| argument | [Polynomials](#polynomials-with-controlled-coefficients) | Equations (6)–(8), the uniform rate independent of the field degree and all three choices of polynomials. |
| argument | [Faithfulness](#faithfulness-on-a-commuting-projection) | The measure on every nonzero commuting projection sees every set of positive Haar measure. |
| argument | [Lines](#a-measurable-line) | The scalar ratios, polynomial zeros, one common summand in (9), all logarithmic losses in (10), and the return to the original coefficient field. |
| argument | [Higher dimension](#an-additional-condition-for-arbitrary-size) | Equations (11)–(12), including the use of distinct character ranges. |
| dependency | [C676](Yin_C_A0676_v1.md#statement) | Nonnegative submodular height, translations and direct sums. |
| dependency | [C710](Yin_C_A0710_v1.md#statement) | Restriction of scalars and the recurrence, the three localization estimates with [the indicated input attributions](Yin_C_A0710_v1.md#scope) and [coefficient descent](Yin_C_A0710_v1.md#changing-the-coefficient-field). |
| dependency | [C417](Yin_C_A0417_v1.md#operations-and-limits) | Rank closure, convergence of projections and joins, [extremizers](Yin_C_A0417_v1.md#maximization-on-a-complete-projection-lattice). |
| dependency | [C516](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | Finite equations for rational regular subspaces over a fixed field and operations on coordinate images. |
| dependency | [C552](Yin_C_A0552_v1.md#intersections-and-countable-groups) | Intrinsic fields for torsion-free abelian groups and zero sets of Laurent polynomials. |
| dependency | [C352](Yin_C_A0352_v1.md#statement) | Rank invariance under coefficient embeddings and [the lattice of the chosen order](Yin_C_A0352_v1.md#varying-the-archimedean-sizes). |
| support | [Vaughan](../literature/pdf/VauND.pdf#page=4) | Theorem 3.8 on lattice differences. |

### Decision reviewed-measurable-lines

| Field | Value |
| --- | --- |
| date | 2026-12-16T00:26 |
| status | proved |
| reason | The height extends as a lower semicontinuous submodular function and gives invariant approximants. One common compression controls all the polynomial powers with a cost proportional to the residual trace in the last row. This proves rationality even on a line detected on a nonzero part. The higher rank argument there uses (11). |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A line detected on a nonzero subspace over the rank closure is rational. Equations (1)–(2) and the separate condition for higher rank. |
| argument | [Height](#approximating-invariant-subspaces) | Rationalized systems over one number field, closure of tuples, lower semicontinuity of the height, the determinant inequality and the strictly invariant approximants (3)–(5). |
| argument | [Polynomials](#polynomials-with-controlled-coefficients) | Equations (6)–(8), the uniform rate independent of the field degree and all three choices of polynomials. |
| argument | [Faithfulness](#faithfulness-on-a-commuting-projection) | The measure on every nonzero commuting projection sees every set of positive Haar measure. |
| argument | [Lines](#a-measurable-line) | The scalar ratios, polynomial zeros, one common summand in (9), all logarithmic losses in (10), and the return to the original coefficient field. |
| argument | [Higher dimension](#an-additional-condition-for-arbitrary-size) | Equations (11)–(12), including the use of distinct character ranges. |
| dependency | [C676](Yin_C_A0676_v1.md#statement) | Nonnegative submodular height, translations and direct sums. |
| dependency | [C710](Yin_C_A0710_v1.md#statement) | Restriction of scalars and the recurrence, the three localization estimates with [the indicated input attributions](Yin_C_A0710_v1.md#scope) and [coefficient descent](Yin_C_A0710_v1.md#changing-the-coefficient-field). |
| dependency | [C417](Yin_C_A0417_v1.md#operations-and-limits) | Rank closure, convergence of projections and joins, [extremizers](Yin_C_A0417_v1.md#maximization-on-a-complete-projection-lattice). |
| dependency | [C516](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | Finite equations for rational regular subspaces over a fixed field and operations on coordinate images. |
| dependency | [C552](Yin_C_A0552_v1.md#intersections-and-countable-groups) | Intrinsic fields for torsion-free abelian groups and zero sets of Laurent polynomials. |
| dependency | [C352](Yin_C_A0352_v1.md#statement) | Rank invariance under coefficient embeddings and [the lattice of the chosen order](Yin_C_A0352_v1.md#varying-the-archimedean-sizes). |
| support | [Vaughan](../literature/pdf/VauND.pdf#page=4) | Theorem 3.8 on lattice differences. |
| support | [Anantharaman and Popa on expectations](../literature/pdf/AP18.pdf#page=146) | Theorem 9.1.2 and Remark 9.1.3, the tracial expectation as orthogonal projection. |
| support | [Affiliated operations](../literature/pdf/AP18.pdf#page=111) | Theorem 7.2.8 and Example 7.2.9 in the tracial setting. |
| review | [R663](../audits/reviews/Yin_R_A0663_v1.md#finding) | Independent review of every assertion, including the choices of field, approximation error and degree, unbounded functions, and the normalization in (12). |

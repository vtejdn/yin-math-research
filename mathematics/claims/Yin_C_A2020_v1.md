---
author: Yin
---
# What a single retained position detects at a shortest failure

A delegated researcher investigated the signed sum in [C2001 after (15)](../claims/Yin_C_A2001_v1.md#a-question-about-signed-cancellation) for Yin on 27 December 2026 UTC on [A0001](../tasks/Yin_T_A0001_v1.md#contract) along [S99](../strategies/Yin_S_A0099.md#next-discriminating-step-and-decision-conditions).
Different choices of the time of the single record cannot cancel one another.
At the actual size and term minima every time contributes at least the same strictly positive quantity, measured by the action of shorter rows on the kernel.
At bounded size and height with nullity bounded away from zero, a small limiting derivative forces a large negative logarithmic integral for the full rank replacements by either piece of a cut row.

The derivative can nevertheless approach zero through positive values at **both** minima if the least size is at least two.
The example uses only column rescaling and group translations, once the group is enlarged by a free letter.
The minimum by translation count in [C1920](../claims/Yin_C_A1920_v1.md#the-minimum) allows a different normalization which prevents small derivatives simultaneously over all proper subgroups.

## Statement

For the single record in C2001 the contributions at all times have the same weak sign.
Equations (1)–(2) below give the joint measure and the energy estimate also for finite sets in an arbitrary permutation action.
For the least sum of matrix sizes followed by the least term count over the chosen field, (3), (4) and (T) control each split by strictly shorter full rank matrices.
At size at least two the full interval of limiting derivatives below is possible in the closure with the original two minima, and the scalar case has the stated uniformity instead.

With the separate minimum by translation count, (6)–(8) give simultaneous bounds on the regular representation, on the finite times and on arbitrary unitary representations.
The expansion and spectral bound following (8) use the additional scalar injectivity hypothesis.
For integral matrices (10)–(12) give further bounds on finite unions of cosets under the stated determinant assumption and on the original group when a positive dimension of kernel is missed by finite support.
The exact hypotheses and normalizations are given separately for each test in the proof.

## Argument

### A positive formula at every individual time

Let \(B\) be square of size \(n\) over \(\mathbb C G\), with left convolution, regular trace \(\tau\) and its unnormalized matrix sum \(\mathrm t\).
Use the corresponding trace square norm \(\|\cdot\|_2\) and the ordinary Hilbert–Schmidt norm \(\|\cdot\|_{\rm HS}\) on coefficient matrices.
Let \(M>0\) bound the maximum absolute row sum and column sum, counting every group term, so it bounds the operator norm even after deletion of terms.
Set
\[
  A=B^*B,\qquad P=\pi_{\ker B},\qquad a=\mathrm t(P),\qquad
  R=(I-A/L)^d,\quad L>M^2,\quad d\ge1
\]
with \(d\) integral.
For \(H\le G\) write \(E_H\) for coefficient restriction to \(H\).
For \(p,q\ge1\) consider the single summand
\[
 D_{p,q}(H)=\mathrm t(R^{2(p+q)})-
               \mathrm t(E_H(R^{2p}) E_H(R^{2q})).
\]
In C2001 the negative derivative is the sum of these quantities at \(p+q=k\).
Below the limiting derivative means the limit of this negative derivative divided by \(k\).

We allow a left \(G\)-set \(\Omega\) and finite subsets \(F_j\subseteq\Omega\), possibly empty, at the input coordinates.
Define
\[
 D_{p,q}(F)=\tfrac12\sum_{j,l,g}|F_j\triangle gF_l|\,
       \overline{(R^{2p})_{jl,g}}(R^{2q})_{jl,g}.
\]
The case \(F_j=\{H\}\subseteq G/H\) gives exactly \(D_{p,q}(H)\).
Write \(r_i\) for row \(i\) of \(B\).
For \(x\in\Omega\) let \(r_{i,x}\) retain precisely the terms \(b_{ij,g}g\) for which \(x\in gF_j\).
Put
\[
  m_F=\sum_j |F_j|\tau(P_{jj}),\qquad
  U_F=\sum_{i,x}\|r_{i,x}P\|_2^2,\qquad
  \eta_F=\tfrac12\sum_{j,l,g}|F_j\triangle gF_l|\, |P_{jl,g}|^2 .
\]
Then \(\eta_F=\lim_{\min(p,q)\to\infty}D_{p,q}(F)\).
For \(m_F>0\) we have
\[
  \boxed{\quad 0\le U_F\le M^2\eta_F,\qquad
            D_{p,q}(F)\ge\frac{U_F^2}{L^2m_F}\quad(p,q\ge1).\quad}       \tag{1}
\]
At \(m_F=0\) both \(U_F,\eta_F\) vanish and each \(D_{p,q}(F)\) is nonnegative.

To prove this, use the Hilbert space of matrices with entries in
\(\ell^2(\Omega)\bar\otimes\ell^2(G)\), summing squares over all entries.
Let \(\sigma\) be the permutation representation.
Use left matrix multiplication \(B^\sigma\) with the action \(\sigma(g)\otimes\lambda_g\) and right matrix multiplication by \(B\) with the ordinary group product on the second factor.
These actions commute.
The left action is unitarily equivalent to a multiple of the regular action by applying \(\sigma(h^{-1})\) to the first factor at group coordinate \(h\).
In particular both actions respect spectral calculus on the positive matrix \(A\).

Let \(V\) have diagonal entries \(1_{F_j}\otimes\delta_e\) and zeros elsewhere.
Take the joint spectral measure \(\mu\) of left and right \(A\) at \(V\), on \([0,M^2]^2\) with variables \(s,t\).
It is symmetric.
Indeed the conjugate-linear isometry sending the coefficient \(\zeta\) at \((j,l,h)\) to \(\sigma(h^{-1})\bar\zeta\) at \((l,j,h^{-1})\) fixes \(V\) and takes left multiplication by each matrix monomial to right multiplication by its adjoint.
For \(f_p(s)=(1-s/L)^{2dp}\), the coefficients of \(f_p(A)^\sigma V-V f_p(A)\) are
\((R^{2p})_{jl,g}(1_{gF_l}-1_{F_j})\).
Pairing the two differences gives
\[
       D_{p,q}(F)=\tfrac12\int(f_p(s)-f_p(t))(f_q(s)-f_q(t))\,d\mu .
                                                                    \tag{2}
\]
The integrand is nonnegative since both functions decrease.
The restriction \(t=0\) uses the vector \(VP\) of squared norm \(m_F\).
The \(x\)-component of row \(i\) of \(B^\sigma VP\) is \(r_{i,x}P\), so
\[
        U_F=\int_{t=0}s\,d\mu,\qquad
        \eta_F=\mu\{s>0,\ t=0\}.
\]
The second equality follows by replacing \(f_p,f_q\) in (2) by the indicator of zero and using symmetry.
It also follows by bounded convergence since \(R^{2p}\to P\) in trace square norm and all the cardinalities in the coefficient formula are bounded.
On the two axes the nonzero factor \(1-f_p(s)\) for \(s>0\) is at least \(s/L\).
Keeping just these two axes and using Cauchy–Schwarz on \(t=0\) gives (1).

### Shorter full rank replacements

Use the minimum in [C2001 (7)](../claims/Yin_C_A2001_v1.md#the-least-rational-failure) over torsion-free groups, first the sum of the two sizes and then the number of terms over \(\mathbb Q\).
Clear a common denominator.
Alternatively use both minima over \(\mathbb C\).
In either case \(0<a<1\).
Call a choice \((i,x)\) split if \(r_{i,x}\) is nonempty and proper.
For each split choice let \(C_+\) and \(C_-\) replace just row \(i\) by \(r_{i,x}\) and \(r_i-r_{i,x}\), respectively.

Both matrices have full rank.
Indeed the unchanged rows have rank \(n-1\) by size minimality, and the original row acts nontrivially on their common kernel.
Each replacement has integer rank by the second minimum.
If one has rank \(n-1\), its new row kills the common kernel, so the other replacement still has the original noninteger rank.
This is the two-piece case of [C1971](../claims/Yin_C_A1971_v1.md#the-row-and-its-replacements) and uses no scalar extension.

For either \(C=C_+,C_-\) put \(\mathcal P(C)=\mathrm t\log |C|\), allowing \(-\infty\).
The two restrictions to \(P\) agree up to sign and are injective there.
We obtain
\[
   \|r_{i,x}P\|_2^2=\mathrm t(P C^*C)>0,\qquad
   \mathcal P(C)\le n\log M+
         \frac a2\log\frac{\|r_{i,x}P\|_2^2}{aM^2}.                   \tag{3}
\]
Indeed weight the spectral measure of \(C^*C\) by \(P\) under the trace.
This positive measure has mass \(a\), so scalar Jensen bounds its logarithmic integral by \(a\log(\mathrm t(P C^*C)/a)\).
The remaining mass \(n-a\) contributes at most \(2(n-a)\log M\).
The same reasoning bounds the spectral mass of \(|C|\) on \((0,t]\) below by \(a-t^{-2}\|r_{i,x}P\|_2^2\) for every \(t>0\).

In the subgroup test normalize each row to contain the identity label and use the group generated by the resulting labels.
For every proper \(H\) there is a split, \(m_F=a\), and \(\eta_F=a-\|E_HP\|_2^2\).
Consequently **every** term of the negative derivative is positive by (1).
If \(\eta_F\to0\) along such tests with \(a\) bounded away from zero and \(M,n\) bounded, (1) and (3) force \(\mathcal P(C)\to-\infty\) for both replacements at every split.
In the integral case these are strictly shorter at the same size, with bounded total coefficient sum.
On any given family with \(\mathcal P(C)\ge-K\) for at least one of the two choices at each split, the more general result is
\[
            \eta_F\ge a\exp(-2(K+n\log M)/a)\,
                              \#\{(i,x)\text{ split}\}.              \tag{4}
\]
Here (4) follows by summing (3) after exponentiation and applying (1).
No lower bound for those determinants is assumed in (1)–(3).

#### A single entry at a fixed displacement

The obstruction to cancellation can be located on finitely many displacements from the original rows.
This refines the subgroup generation in [C1899 (2)](../claims/Yin_C_A1899_v1.md#finite-equations-for-the-full-kernel) by retaining the coefficient signs and the two coordinate indices.

Fix a row \(i\), indexing its terms by \(e\) and writing them as \(b_e g_e e_{j(e)}^*\).
For a subset \(S\) of the terms use \(r_{i,S}\) for its subrow.
Put \(u_i=\min_S\|r_{i,S}P\|_2^2\), taking the minimum over nonempty proper subsets.
Every row has at least two terms because each coordinate is injective on the kernel by column deletion and size minimality.
The proof of (3) works for every such subset, giving \(u_i>0\).
There is a spanning tree on these terms, independent of \(H\), on each edge of which
\[
  -\operatorname{Re}\left(
   \frac{b_e\overline{b_f}}{|b_e b_f|}
         P_{j(e)j(f),\,g_e^{-1}g_f}\right)\ge 4u_i/M^2 .              \tag{T}
\]
Indeed \(r_{i,S}P=-r_{i,S^c}P\).
Pairing the two sides with \(r_{i,S}P\) and using \(P^2=P\) gives
\[
 \|r_{i,S}P\|_2^2
  =-\sum_{e\in S,\ f\notin S}
       \operatorname{Re}\big(b_e\overline{b_f}
              P_{j(e)j(f),\,g_e^{-1}g_f}\big).
\]
Here the coefficient is selected by the trace of \(g_e P_{j(e)j(f)}g_f^{-1}\).
The sum of \(|b_e b_f|\) across the cut is at most \(M^2/4\).
Thus the edges satisfying (T) meet every cut, giving a connected graph and the claimed tree.

In the normalized subgroup test any row split between different cosets has a tree edge with \(g=g_e^{-1}g_f\notin H\).
For this **single** displacement and the two indicated coordinates \(j,l\),
\[
 \lim_{k\to\infty}\frac1k\sum_{p=1}^{k-1}
         \overline{(R^{2p})_{jl,g}}(R^{2(k-p)})_{jl,g}
           =|P_{jl,g}|^2\ge16u_i^2/M^4 .
\]
Indeed the coefficients converge by trace square convergence and are bounded, while positions within a fixed distance of either end have vanishing proportion.
Every other fixed coordinate and displacement has a nonnegative limit by the same argument.
The full limit is the sum of those limits since both equal \(\eta_F\) by (1)–(2) and the boundedness of the factors in the mixed integrals.
This concerns a prefix displacement in the derivative, as distinct from the full word in the free normal subgroup in C2001 (12), whose individual coefficients tend to zero.

### An interval of derivatives with the minimum number of terms

Suppose the minimum size \(n\) above is at least two.
At this size and the same minimum number of terms one can keep \(a\) fixed and make
\[
           0<a-\|E_H P\|_2^2<\epsilon,\qquad
                   G=\langle H,z\rangle,\quad H<G                  \tag{5}
\]
for every \(\epsilon>0\).
The change of group and coordinates can be chosen once, leaving only rational scalar rescalings as the parameter varies.
In fact, for fixed labels and just two conjugate choices of proper subgroup the closure of the attainable values is exactly
\[
                    [0,\ a-a^2/n] .
\]
This is the entire interval permitted by positivity and the trace.
Over the complex field every interior value away from the possible junction \(a-a^2\) is attained.
Thus the small derivative in [C2012](../claims/Yin_C_A2012_v1.md#scope-for-the-original-question) by itself does not require the increase in term count used there for exact division.

Use the bipartite graph on rows and columns with one edge for each term.
It is connected since otherwise one of the separate blocks would have noninteger rank at smaller sum of sizes.
Normalize one spanning tree to identity labels by group translations of the rows and columns, assigning translations successively from a root.
One can first order the columns so columns one and two share a row and take both incident edges in the tree, since the graph is connected.
This preserves both minima and \(a\).
Use \(H\) for the group generated by the new labels and \(P_0\) for the resulting kernel projection.
Restriction preserves dimensions by the right coset decomposition.
Form \(G=H*\langle z\rangle\) with an infinite cyclic factor, which is torsion-free by cyclic reduction of free product words.

Multiply on the right by
\[
                \operatorname{diag}(b^{-1},t_2^{-1}z,\ldots,
                                           t_n^{-1}z^{n-1}),
\]
where \(b,t_2,\ldots,t_n\) are positive scalars over the test field.
In each row choose an incident tree edge and multiply that row on the left by the inverse of its new label.
This again puts the identity in every row.
The labels on the tree in row \(i\) now have form \(u_i^{-1}v_j\), with \(v_j=z^{j-1}\) and \(u_i\) one of these elements.
The path from column one to column two gives \(z\) by multiplying successive quotients of labels in the same row.
Choosing the edge from column one in the common row even makes \(z\) an actual label.
Removing the known factors \(u_i^{-1},v_j\) from all new labels recovers all old labels, proving generation of \(G\).
The term count is unchanged even on clearing denominators.

Let \(P_*\) project onto the range of \(\operatorname{diag}(1,t_2,\ldots,t_n)P_0\) over \(H\).
The new kernel is obtained from the range of \(P_*\) by applying the diagonal \(\operatorname{diag}(b,z^{-1},\ldots,z^{-(n-1)})\).
Let \(P_b\) be its projection and let \(E_1\) be the constant first-coordinate projection.
Each coordinate is injective on the original kernel by deletion of that column and size minimality.
Hence \(T=P_* E_1P_*\) has zero kernel in the \(P_*\) corner.
The projection \(Q\) onto the closure of \(E_1\operatorname{ran}P_0\) is over \(H\) and has trace \(a\).
The range projection formula for the diagonal times \(P_*\) gives, as \(b\to\infty\),
\[
 \mathrm t(P_b Q)=\mathrm t(P_b E_1)
       =\mathrm t\!\left(b^2T(P_*+(b^2-1)T)^{-1}\right)
                      \longrightarrow a
\]
by bounded convergence in that corner.
The first equality uses \(E_1\operatorname{ran}P_b\subseteq\operatorname{ran}Q\).
Thus \(\|P_b-Q\|_2\to0\), proving (5) since \(E_H\) is the orthogonal projection in trace square norm and every proper subgroup gives a split.

For the other end first take the closure \(L_0\) of the last \(n-1\) coordinates of the original kernel over \(H\).
This space has dimension \(a\), and every one of its coordinates is still injective there.
Indeed the image of each coordinate has closure of dimension \(a\) already on the original kernel, and passing to \(L_0\) does not change this closure.
By the diagonal minimization proving [(6) below](#a-finite-test-using-the-least-number-of-translations), choose \(t_2,\ldots,t_n\) so the projection onto \(\operatorname{diag}(t_2,\ldots,t_n)L_0\) has all coordinate traces equal to \(a/(n-1)\) over the reals, or arbitrarily close over the rationals.
For \(n=2\) no minimization is needed.
As \(b\downarrow0\) the projection \(P_b\) converges in trace square norm to the projection onto that space translated in its successive coordinates by \(z^{-1},\ldots,z^{-(n-1)}\), with zero first coordinate.
Indeed after multiplying the defining diagonal by \(b^{-1}\), the preceding range projection argument applies with \(I-E_1\) in place of \(E_1\) and \(b^{-1}\) in place of \(b\), followed by the fixed unitary translations.
By free product normal form, for \(h\in H\) and \(j,l>1\),
\[
          z^{-(j-1)}h z^{l-1}\in H
                   \quad\Longleftrightarrow\quad h=e,\ j=l .
\]
Consequently \(E_H\) of the limiting projection retains exactly the coordinate traces on the last \(n-1\) diagonal positions.
Its squared norm equals or approximates \(a^2/(n-1)\).
The range projection depends continuously in norm on \(b>0\) since the defining diagonal is invertible.
The intermediate value theorem and density of positive rationals thus give \([0,a-a^2/(n-1)]\) in the closure for \(H\).

For the second subgroup use \(H'=zHz^{-1}\), which also generates \(G\) together with \(z\).
In this case \(z^{-(j-1)}h z^{l-1}\in H'\) for \(h\in H\) and \(j,l\ge1\) only when \(h=e\) and \(j=l\), by conjugating by \(z^{-1}\) and applying the same normal form.
Before the unitary translations, the projection onto the rescaled original kernel is over \(H\).
Consequently
\[
              \|E_{H'}P_b\|_2^2=\sum_{j=1}^n\tau((P_b)_{jj})^2 .
\]
Balance all \(n\) coordinates as in (6) to obtain the value \(a^2/n\) or rational approximations to it.
Letting \(b\to\infty\) with the other scales fixed gives the value \(a^2\) in the limit.
Continuity now gives \([a-a^2,a-a^2/n]\) in the closure of the derivatives for \(H'\).
The two intervals overlap, and for every subgroup \(K\) one has \(\|E_K P_b\|_2^2\ge\sum_j\tau((P_b)_{jj})^2\ge a^2/n\).
This proves the assertion, including attainment over the complex field off the possible junction when \(n=2\).

The growing coefficient ratios matter in this example.
The new letter can be removed by undoing the column translations, so (5) leaves open estimates after a joint choice of representatives and scales.
Both subgroup tests impose only one further commutator, but the subgroups themselves need not be generated by subsets of the final labels.

#### The scalar case

Suppose instead that the minimum is scalar, with \(k\) terms, and \(a\ge a_0>0\).
For the complex minimum there is a uniform positive lower bound on \(\eta_F\) for the normalized proper subgroup test, independent of all coefficients and labels.
For the rational minimum the following argument gives uniformity for a fixed coefficient list up to overall scaling.

Normalize the scalar coefficient vector to Euclidean norm one, so \(M=\sqrt k\) suffices.
If \(\eta_F\to0\), partition the terms into their left \(H\)-cosets.
Choose a part with squared coefficient sum at least \(1/k\).
After passage to a subsequence it uses a fixed proper set of indices, and all coefficients converge.
The corresponding \(C_+\) therefore has a nonzero limiting coefficient vector.
Pass also to a subsequence on which each word in the \(k\) labels is eventually either always or never the identity, by a diagonal selection.
The quotient of the free group by the eventually trivial words is torsion-free since each approximating group is torsion-free.
The marked labels remain distinct there.
The limiting scalar \(C_\infty\) has fewer than \(k\) terms over the test field and is nonzero.
For the rational version take the original fixed rational coefficients before normalization, as multiplication by a fixed scalar preserves the kernel.

By (1), \(\|C_+P\|_2\to0\).
For every fixed \(t>0\) the spectral mass of \(|C_+|\) up to \(t\) has lower limit at least \(a_0\) by (3) and its spectral estimate.
The measures converge weakly to the law of \(|C_\infty|\) since moments of the Gram matrices converge by the word test and all norms are bounded.
Testing continuous cutoffs equal to one up to \(t\) and zero above \(2t\), and then taking \(t\downarrow0\), gives nullity at least \(a_0\) in the limit.
A nonzero scalar has strictly positive rank, so this contradicts the minimum.
The same reasoning does not apply to a matrix of larger size whose limit may acquire a positive **integer** nullity.

### A finite test using the least number of translations

Now use the rank minimum over \(\mathbb Q\) or \(\mathbb C\) in [C1920](../claims/Yin_C_A1920_v1.md#two-constant-spaces).
This is a new choice of minimum.
Let \(d\) be the number of translations, \(D=\operatorname{diag}(g_1,\ldots,g_d)\), \(V=\binom I D\), and \(X=M_0 V\), with \(M_0\) a constant \(d\)-by-\(2d\) matrix.
Use the subgroup generated by the \(g_i\).
Put \(P_0=\pi_{\ker X}\), \(a=\mathrm t(P_0)\in(0,1)\).

For any \(0<\varepsilon<1\) one may choose a positive diagonal \(T\) over the test field so that the projection \(P\) onto \(T\operatorname{ran}P_0\) has weights
\[
                   w_i=\tau(P_{ii})\ge(1-\varepsilon)a/d.           \tag{6}
\]
To see this use the minimization in [C1921](../claims/Yin_C_A1921_v1.md#balance-after-changing-coordinates) restricted to diagonal matrices.
For completeness, minimize the trace of the logarithm of \(P_0 C P_0\) on the \(P_0\) corner over real positive diagonal \(C\) of determinant one.
Write \(E_i=e_ie_i^*\).
Each \(P_0 E_iP_0\) is injective in the corner by the full rank of the other \(d-1\) columns.
Thus for some \(\delta>0\) each has trace less than \(a/(2d)\) on the spectrum up to \(\delta\).
For \(b=\max_i C_{ii}\) the compressed matrix dominates \(bP_0 E_iP_0\) at a maximizing \(i\) and \(b^{1-d}P_0\) everywhere.
Consequently the trace below \(b\delta\) is at most \(a/(2d)\), by intersection with the large spectral subspace of \(P_0E_iP_0\).
The objective is at least \((a/2)\log b+a\log\delta\) for large \(b\), so a minimum exists.
At the minimum write \(C=T^2\).
Differentiating along \(T\exp(tH)T\) for each traceless real diagonal \(H\), using the trace derivative from C1921, gives
\[
  0=\mathrm t\!\left(H T P_0(P_0T^2P_0)^{-1}P_0T\right)
     =\sum_i H_{ii} w_i .
\]
This gives exact equality over the reals.
The range projection in this formula is norm continuous in positive \(T\), which gives (6) by rational approximation when needed.

Put \(M=M_0\operatorname{diag}(T^{-1},T^{-1})\) and define
\[
 C=\binom{M}{(-D\ \ I)},\qquad
 W=VV^*/2,\qquad E=I-M^*(MM^*)^{-1}M,\qquad
 Q=VPV^*/2 .
\]
Here \(Q\) is the projection onto \(\ker C=\operatorname{ran}W\cap\operatorname{ran}E\).
Thus the finite matrix \(C\) still uses precisely the minimum number \(d\) of translations, one per lower row, with the same fractional nullity.
Its size need not be the minimum size of C2001.

Use as a positive contraction \(R=(WEW)^m\) for \(m\ge1\) sufficiently large that \(\mathrm t(R^2)<1\).
Indeed the eigenspace at one of \(WEW\) is the intersection above, by equality in the two projection inequalities.
The trace tends to \(a\) by spectral calculus.
This choice gives a finite group-ring input over the test field.
It can use more terms than \(C\).
The argument of [C2001 (9)–(12)](../claims/Yin_C_A2001_v1.md#the-same-jump-on-finite-input-matrices) for positive contractions applies.
For every proper \(H\) there is no nonzero vector in \(\operatorname{ran}Q\) supported on \(H\), because a pair \((v_i,g_iv_i)\) with \(g_i\notin H\) would vanish there, and coordinate \(i\) is injective on the original kernel.
This gives injectivity of \(I-E_H R\) by restricting its positive form to \(H\).
In particular the jump to \(a\) on imposing one commutator is retained when \(G=\langle H,s\rangle\).

In fact **at every finite pair of times** and simultaneously for all \(H\le G\) we have
\[
 \boxed{\quad D_{p,q}(H)\ \ge\
        \tfrac12\sum_{g_i\notin H}w_i
     \ \ge\ \frac{(1-\varepsilon)a}{2d}\#\{i:g_i\notin H\}.\quad}     \tag{7}
\]
Here \(D_{p,q}\) uses this new \(R\).
To prove it, take the joint measure in (2) for the left and right copies of \(R\), with \(f_p(s)=s^{2p}\) now increasing.
For \(\Omega=G/H\) use the vector \(V_H\) given by the diagonal entries \(1_{\{H\}}\otimes\delta_e\) at all \(2d\) coordinates.
On the two sets \((s,t)=(0,1),(1,0)\) the product of differences is exactly one.
By symmetry their combined contribution is
\[
    \mu\{(0,1)\}
        =\|\pi_{\ker R^\sigma}V_H Q\|^2
        \ \ge\ \|(I-W^\sigma)V_H Q\|^2 .
\]
The inequality follows from \(R^\sigma=W^\sigma R^\sigma W^\sigma\).
For pair \(i\), let \(q_i\) denote row \(i\) of \(Q\).
Row \(d+i\) is \(g_i q_i\), and \(\|q_i\|_2^2=\tau(Q_{ii})=w_i/2\).
The squared distance to the graph of \(\sigma(g_i)\otimes\lambda_{g_i}\) on this pair is
\[
       \tfrac12\|1_{\{H\}}-1_{\{g_iH\}}\|^2\,\|q_i\|_2^2 .
\]
Summing proves (7).

There is a fixed positive summand even before taking the limit in the entrywise version of the derivative.
Write \(S=V^*EV/2\), so \(R^{2p}=V S^{2mp} V^*/2\).
The eigenspace of \(S\) at one has projection \(P\), hence \(S^{2mp}\ge P\).
For every omitted \(g_i\) the entry
\[
        (R^{2p})_{d+i,i,g_i}=\tfrac12\tau((S^{2mp})_{ii})\ge w_i/2
\]
is real and positive at every \(p\).
The same coordinate at \(q\) therefore gives a summand at least \(w_i^2/4\) in \(D_{p,q}(H)\).
The lower bound on the whole sum in (7) uses the spectral measure, since other individual entries can have signs.

For the original shortest matrix \(C\) one can also use precisely the residual form \((I-C^*C/L)^m\) of C2001.
Row scaling of \(M\) first makes the maximum absolute row sum and column sum of \(C\) at most two.
With \(L=5\), each missing pair gives two singleton parts of its lower row with combined squared norm \(w_i\) on \(Q\).
Thus (1) gives \(D_{p,q}(H)\ge(\sum_{g_i\notin H}w_i)^2/(25a)\) for that residual.

#### A consequence for the diagonal product

For every unitary representation \(\sigma\) of \(G\),
\[
 \sum_g\|Q_g\|_{\rm HS}^2(I-\operatorname{Re}\sigma(g))
         \ \ge\ \tfrac12\sum_i w_i(I-\operatorname{Re}\sigma(g_i)).    \tag{8}
\]
This includes the Laplacian in [C1893 (1)](../claims/Yin_C_A1893_v1.md#statement) for the regular representation.
Indeed for any vector \(u\) put \(Z\) equal to the diagonal with entries \(u\otimes\delta_e\) in the space used for (2).
The left quadratic form is \(\|(I-Q^\sigma)ZQ\|^2\).
To check this, expand the squared norm as \(\|ZQ\|^2-\operatorname{Re}\langle Q^\sigma Z,ZQ\rangle\), using the commuting left and right projections.
These terms are \(a\|u\|^2\) and \(\sum_g\|Q_g\|_{\rm HS}^2\operatorname{Re}\langle \sigma(g)u,u\rangle\).
Since \(Q^\sigma\le W^\sigma\), the same graph distance as in (7) gives (8).

If every nonzero scalar over the test field on this group is injective, the left side in (8) for the regular representation is at least \((1-\varepsilon)a/(4d(d-1))\) times the identity.
This conclusion uses only the deletion of one position.
For every fixed \(j\) and finite \(F\subset G\),
\[
                      \sum_{i\ne j}|g_i^{-1}F\setminus F|\ge |F| .     \tag{9}
\]
Otherwise testing the adjoint of the list obtained by omitting column \(j\) of \(X\) on columns supported in \(F\) gives a nonzero solution \(v\) over the test field.
Indeed the domain has ordinary dimension \(d|F|\) and the image uses at most \(\sum_{i\ne j}|F\cup g_i^{-1}F|\) positions.
Now \(v^*X\) is supported on column \(j\) and annihilates the kernel of \(X\).
That coordinate is nonzero on the kernel, so scalar injectivity forces \(v^*X=0\).
But a nonzero entry of \(v\) then gives the column operator \(v\) rank one by scalar injectivity, contrary to the left nullity \(a<1\).

For finitely supported \(f\) apply (9) to the level sets of \(|f|^2\).
The two sides of each symmetric difference have equal size.
Integration and Cauchy–Schwarz therefore give
\[
  2\|f\|_2^2
       \le \sum_{i\ne j}\big\||g_i f|^2-|f|^2\big\|_1
       \le 2\sqrt{d-1}\,\|f\|_2
                        \left(\sum_{i\ne j}\|g_i f-f\|_2^2\right)^{1/2}.
\]
Using (6) in (8) proves the stated bound by density.
The extra scalar premise follows if the least matrix size over the field is greater than one.

### Integral bounds on finite unions of cosets

There is a second way to control the quantity \(\eta_F\) of (1), which uses integrality on the sets being cut.
This time let \(B\) be any integral square matrix as above and choose \(M\ge1\).
Take \(\Omega=G/H\), assuming the omitted-zero logarithmic determinant is nonnegative for integral matrices over \(H\).
This assumption holds for \(H=\{e\}\) since the product of the nonzero eigenvalues of an integral Gram matrix is a positive integer.
Use the finite coset sections of [C1381](../claims/Yin_C_A1381_v1.md#a-uniform-bound-with-different-windows-for-different-weights), now on the kernel itself.

Let \(N=\sum_j|F_j|\).
In each input coordinate include the copies of \(\ell^2(H)\) on the indicated left cosets, giving an isometry \(J_F\) with \(N\) input coordinates over \(H\).
Write
\[
  P_F=J_F^*P J_F,\qquad A_F=J_F^* A J_F,\quad
  k_F=\dim_H\ker A_F,\qquad b_F=m_F-k_F .
\]
Then whenever \(b_F>0\),
\[
             \eta_F\ \ge\ b_F M^{-2(N-k_F)/b_F}.                     \tag{10}
\]
Indeed \(\mathrm t_H(P_F)=m_F\) by evaluation at the coset representatives, and
\[
   \mathrm t_H(P_F^2)=
       \sum_{j,l,g}|F_j\cap gF_l|\, |P_{jl,g}|^2 .
\]
For a pair of representatives \(u,v\) in these two coordinates the squared coefficient sum uses exactly \(g\) with \(u^{-1}gv\in H\).
Thus the difference of the two traces is \(\eta_F\), using \(P^2=P\) to sum the squared entries in each full row and column.
Also \(A_F\le M^2(I-P_F)\) by compression, so
\(\mathrm t_H(P_F A_F)\le M^2\eta_F\).
The positive integral matrix \(A_F\) is the Gram matrix of the restricted columns of \(B\) with all their incident output cosets.
On its kernel \(P_F\) is the identity since \(BJ_F\) vanishes there.
Thus the measure of the positive spectrum weighted by \(P_F\) has mass \(b_F\), and its complement on that spectrum has mass \(N-k_F-b_F\).
As in (3), the logarithmic integral off zero for \(A_F\) is at most
\[
       b_F\log(M^2\eta_F/b_F)+2(N-k_F-b_F)\log M .
\]
Its nonnegativity proves (10).
For the proper subgroup test on a size and term minimum, (7) of C2001 gives \(k_F=0\) on the single coset \(H\) in all coordinates.
Hence \(\eta_F\ge a M^{-2n/a}\) under the determinant hypothesis on that subgroup.

#### An explicit gap on the original group

Let \(P_{\rm fin}\) project onto the closure of the finite support solutions of \(B\).
Suppose \(b=\mathrm t(P-P_{\rm fin})>0\).
For \(H=\{e\}\) use the same nonempty finite set \(F\subset G\) at all coordinates.
Then \(k_F\le(a-b)|F|\) by compressing \(P_{\rm fin}\) to these coordinates, where it is the identity on the finite kernel.
We have \(b_F\ge b|F|\) and \(N-k_F=(n-a)|F|+b_F\).
Consequently (10) gives
\[
 \sum_g c_g|gF\setminus F|\ge h|F|,\qquad
       c_g=\|P_g\|_{\rm HS}^2,\qquad
       h=b M^{-2(n-a+b)/b}.                                        \tag{11}
\]

In the notation of [C1893](../claims/Yin_C_A1893_v1.md#statement), for every positive contraction \(Y\) with \(\mathrm t(Y)\ge n-a\),
\[
             K(P,I-P)\ge\frac{h^2}{2a}I,\qquad
             K(P,Y)\ge\frac{h^2}{4a}I .                             \tag{12}
\]
For the first bound, integrate (11) on the level sets of \(|f|^2\) for finitely supported \(f\).
Using \(\sum c_g=a\) gives
\[
  2h\|f\|_2^2
      \le\sum_g c_g\big\||g f|^2-|f|^2\big\|_1
      \le 2\sqrt a\,\|f\|_2
                    \left(\sum_g c_g\|g f-f\|_2^2\right)^{1/2}.
\]
The sum in parentheses is twice the quadratic form of \(K(P,I-P)\).
For a unit vector \(u\) in the regular representation, the same coefficient Cauchy–Schwarz as in [C1893 (6)](../claims/Yin_C_A1893_v1.md#a-displacement-measured-by-one-projection) gives
\[
           2\langle K(P,Y)u,u\rangle
                \ge\sum_g c_g(1-|\langle gu,u\rangle|^2).
\]
Indeed the squared coefficient sum of \(I-Y\) is at most \(a\).
The right side is the form of the first Laplacian in the tensor product of the regular representation and its conjugate at \(u\otimes\bar u\).
The diagonal group action on \(G\times G\) splits into free orbits, so the first bound gives the second one.

At the rational size minimum with \(n\ge2\) one has \(b=a\).
Otherwise a nonzero finitely supported kernel vector would give a rational one by finite linear algebra.
Its column as a group-ring operator has positive integer rank by size minimality, impossible inside a kernel of dimension less than one.
For \(n=1\) the same conclusion \(b=a\) holds unless the scalar already has a nonzero algebraic right annihilator.
The argument gives control on the original group in this scalar case too, with explicit dependence on the coefficient bound.
It does not rule out the projection division in [C2012](../claims/Yin_C_A2012_v1.md#the-diagonal-products).

### Scope of the obstruction

For a boundary check outside the torsion-free setting take \(G=\{e,g\}\) of order two, \(B=1-g\) and \(H=\{e\}\).
Here \(P=(1+g)/2\), and \(a=1/2,\ U_F=1,\ \eta_F=1/4\) give equality in \(U_F\le M^2\eta_F\) at \(M=2\).
The only edge in (T) attains equality as well.
In the graph calculation with \(d=1\) and \(M_0=(1,-1)\), the two projections \(W,E\) commute and \(WEW=Q\).
All four entries of \(Q\) are \((1+g)/4\), giving equality in the first bound of (7) for every \(p,q\).

Equation (2) rules out any cancellation **between different times** in the proposed sublinear bound on the derivative.
Under the first two minima (1)–(3) charge each individual time to the shorter replacements.
Under the translation minimum the separate normalization gives (7) uniformly even at finite times.
All these positive lower bounds are conditional on a kernel of positive dimension.
They do not give an upper bound tending to zero for the weighted path pairs at one time, nor do they force exact division on a shortest input as in [C2012 (3)](../claims/Yin_C_A2012_v1.md#the-assertion-for-a-given-input).
Thus a proof via the signed sum still needs a mechanism within one time, or a contradiction to the mass of the spectral measure on the two axes.

## Current assessment

[Selected decision](#decision-reviewed-single-record)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T04:31 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equations (1)–(12) and (T) under their respective hypotheses, all minima, signs and attainable values, the scalar distinction, and the coset and spectral bounds. |
| argument | [Argument](#argument) | Joint measure and cut rows, the tree and interval of derivatives, least translation count, projection estimate, expansion and Jensen on finite sections, including the boundary check. |
| dependency | [C2001](Yin_C_A2001_v1.md#decision-reviewed-commuting-shift) | Least rational failure (7), contraction, one recorder derivative after (15), its limiting normalization, and jump test (9)–(12). |
| dependency | [C1971](Yin_C_A1971_v1.md#decision-reviewed-row-directions) | Minimal row replacement argument by size and term count. |
| dependency | [C1920](Yin_C_A1920_v1.md#decision-reviewed-completions) | Separate minimum by translation count, independent columns and coordinate injectivity. |
| dependency | [C1921](Yin_C_A1921_v1.md#decision-reviewed-matrix-fields) | Diagonal balancing by a trace logarithm and the derivative at the minimum. |
| dependency | [C1893](Yin_C_A1893_v1.md#decision-reviewed-diagonal-products) | Diagonal product formula (1) and displacement bound (6) there for comparison against a general positive contraction. |
| support | [C1899](Yin_C_A1899_v1.md#finite-equations-for-the-full-kernel) | Earlier subgroup generation estimate. |
| support | [C2012](Yin_C_A2012_v1.md#scope-for-the-original-question) | Comparison with changing the term count to obtain exact division. |
| support | [C1381](Yin_C_A1381_v1.md#a-uniform-bound-with-different-windows-for-different-weights) | Earlier choice of finite coset sections. |

### Decision reviewed-single-record

| Field | Value |
| --- | --- |
| date | 2026-12-27T04:36 |
| status | proved |
| reason | I accept (1)–(12) and (T). The positive measure gives a separate estimate before summing in time. The two size and support minima still allow the interval of limits at size at least two. The uniform lower bound (7) uses the different translation minimum. No decay within a single time follows. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equations (1)–(12) and (T) under their respective hypotheses, all minima, signs and attainable values, the scalar distinction, and the coset and spectral bounds. |
| argument | [Argument](#argument) | Joint measure and cut rows, the tree and interval of derivatives, least translation count, projection estimate, expansion and Jensen on finite sections, including the boundary check. |
| dependency | [C2001](Yin_C_A2001_v1.md#decision-reviewed-commuting-shift) | Least rational failure (7), contraction, one recorder derivative after (15), its limiting normalization, and jump test (9)–(12). |
| dependency | [C1971](Yin_C_A1971_v1.md#decision-reviewed-row-directions) | Minimal row replacement argument by size and term count. |
| dependency | [C1920](Yin_C_A1920_v1.md#decision-reviewed-completions) | Separate minimum by translation count, independent columns and coordinate injectivity. |
| dependency | [C1921](Yin_C_A1921_v1.md#decision-reviewed-matrix-fields) | Diagonal balancing by a trace logarithm and the derivative at the minimum. |
| dependency | [C1893](Yin_C_A1893_v1.md#decision-reviewed-diagonal-products) | Diagonal product formula (1) and displacement bound (6) there for comparison against a general positive contraction. |
| support | [C1899](Yin_C_A1899_v1.md#finite-equations-for-the-full-kernel) | Earlier subgroup generation estimate. |
| support | [C2012](Yin_C_A2012_v1.md#scope-for-the-original-question) | Comparison with changing the term count to obtain exact division. |
| support | [C1381](Yin_C_A1381_v1.md#a-uniform-bound-with-different-windows-for-different-weights) | Earlier choice of finite coset sections. |
| review | [R1987](../audits/reviews/Yin_R_A1987_v1.md#finding) | Isolated verification of both minimum conventions, signed tests, tree bounds, sharp interval, balanced graph, coset sections, gaps, endpoint example and all five dependencies. |

---
author: Yin
---

# Linear rank losses modulo two and dispersion of maximal minors of a scalar convolution

I obtained this deduction for Yin on 29 December 2026 UTC on [S10](../strategies/Yin_S_A0010.md#route) for [A0002](../tasks/Yin_T_A0002_v2.md#contract) and the amenable determinant estimates for [A0006](../tasks/Yin_T_A0006_v2.md#contract).
The four-point line of [C2223](Yin_C_A2223_v1.md#decision-reviewed-prescribed-products) has two different consequences.
Over the reals it forces unequal sizes of nonzero maximal minors.
Over a residue field of order two it forces a missing independent set.
Both phenomena persist with positive density even after conditioning on basis choices in other regions.

## Statement

Let \(x\ne0\) have finite support \(S\) in a countable torsion-free amenable group \(G\).
Assume \(x\) has a nonzero right annihilator in \(\mathbb C[G]\).
Use any left Følner sequence \(F\) and put \(n=|F|\).
Write \(T_F:\mathbb C[F]\to\mathbb C[SF]\) for multiplication on the left by \(x\), and \(d=\operatorname{rank}T_F\).
The sample space consists of the row and column selections \((I,J)\) of size \(d\) with
\[
             \Delta_{IJ}=\det(T_F)_{I,J}\ne0.
\]
Use any fixed row and column orderings.
Let \(N_F\) count the selections, \(m_F=\min|\Delta_{IJ}|\) over them, and
\[
     Z_F(t)=\sum_{I,J}|\Delta_{IJ}|^t,\qquad
     p_t(I,J)=|\Delta_{IJ}|^t/Z_F(t)\qquad(0\le t\le 2)
\]
with sums over the sample space.
Thus \(p_0\) is uniform and \(p_2\) uses squared volume.
Denote by \(H(p)\) the Shannon entropy with natural logarithms.

### Dispersion

Suppose the coefficients belong to a subfield \(k\subseteq\mathbb C\) containing no square root of \(-3\), in particular if all are real.
There is \(c>0\) depending on the marked convolution but independent of the Følner sequence such that for every sufficiently late \(F\), uniformly on \([0,2]\),
\[
 \begin{split}
 (\log Z_F)''(t)&=\operatorname{Var}_{p_t}\log|\Delta_{IJ}|\ \ge c n,\\
 p_t\{|\Delta_{IJ}|<m_F e^{cn}\}&\le e^{-cn},\\
 \sum_{I,J}\sqrt{p_s(I,J)p_t(I,J)}&\le \exp(-c n(s-t)^2/8)
                     \qquad(0\le s,t\le2).                          \tag{1}
 \end{split}
\]
In particular
\[
 \begin{split}
          \log N_F &\ge H(p_2)+2cn,\\
          \log\det\nolimits_+(T_F^*T_F)&\ge
                          2\log m_F+\log N_F+2cn.                    \tag{2}
 \end{split}
\]
Here \(\det_+\) multiplies the strictly positive eigenvalues.
For a number field \(k\) as above of degree \(D\) and algebraic integer coefficients let \(m_F^{\mathrm{norm}}\) be the minimum absolute field norm of a nonzero maximal minor.
For \(r\) the regular rank of \(x\), \(a=\min(r,1-r)\) and \(\mathcal P\) the group logarithm of the singular values omitting zero,
\[
  \frac1D\sum_{\sigma:k\hookrightarrow\mathbb C}\mathcal P_G(x^\sigma)
  \ \ge\ -a\log a+\frac{a}{172800}
           +\limsup_F\frac{\log m_F^{\mathrm{norm}}}{Dn} +2c .       \tag{3}
\]
Use a common smaller \(c\) for the embeddings.
For rational integers \(m_F^{\mathrm{norm}}=m_F\).

### Modular loss

For \(x\in\mathbb Z[G]\) put \(g_F=\gcd_{I,J}|\Delta_{IJ}|\).
There is \(b>0\) such that, for every sufficiently late \(F\) and all \(0\le t\le2\), with probability at least \(1-e^{-bn}\) under \(p_t\),
\[
 \begin{split}
         d-\operatorname{rank}_{\mathbb F_2}((T_F)_{I,J}\bmod 2)&\ge bn,\\
         v_2(\Delta_{IJ})&\ge v_2(g_F)+2bn.                           \tag{4}
 \end{split}
\]
In fact the two primitive lattices of the column and row spaces each lose at least \(bn\) dimensions on the sampled coordinates after reduction.
The rank and valuation conclusions (4) hold also over the integers of **any** number field at a prime ideal of residue field \(\mathbb F_2\), using its normalized valuation, the minimum valuation over the nonzero minors in place of \(v_2(g_F)\), and a fixed complex embedding for the sample law.
There is no exclusion on \(\sqrt{-3}\) needed in the proof of (4).

The constants in the sampling bounds can be obtained from finite column calculations when equality in the group and the required coefficient and valuation calculations are available.
In particular for \(x\in\mathbb Z[G]\) they are effective relative to the word problem under the stated promise.
The results give no lower bound for the rank loss of the **whole** rectangular matrix modulo two.
The constants are not asserted uniform in \(x\) or \(G\).

## Argument

### Two basis choices and a fixed set of columns

A rank factorization \(T_F=L R\) through \(d\) coordinates gives
\[
                            \Delta_{IJ}=\det L_I\,\det R_J .
\]
Thus \(I,J\) are independent under \(p_t\).
We use the following reasoning separately for the list of columns of \(T_F\) and for the list of columns of its transpose.
In either case let \(Y\) denote the list viewed as a matrix with the sites indexing its columns.
The basis weight is proportional to the \(t\)-th power of the absolute basis determinant in any coordinates on the column span.

The two infinite lists are translates of \(x\) and of \(x^\vee=\sum_{s\in S}x_s s^{-1}\), respectively.
Each is a nonzero scalar of regular rank strictly between zero and one, since transpose preserves this rank by conjugation and passage to the adjoint.
Such a scalar and its adjoint have nonzero finite annihilators by [C1092](Yin_C_A1092_v1.md#densities-of-finite-solutions-and-outputs).
Apply [C2223, part 3](Yin_C_A2223_v1.md#decision-reviewed-prescribed-products) to the adjoint of the relevant scalar.
We obtain a fixed finite set \(A=K\sqcup W\) with \(K\) independent and the four columns in \(W\) giving a four-point line modulo the span of \(K\).
One can always replace the contracted set by a basis for its span.
Write \(l=|K|+2\).
In coordinates on the span of \(A\), the absolute determinants
\[
                      h_D=|\det Y_{K\cup D}|\quad
                       (D\subset W,\ |D|=2)
\]
are all positive, with their ratios independent of coordinates.
These are determinants in the fixed \(l\)-space, before choosing a whole basis for \(Y\).

In the field case of (1) these six numbers are not all equal.
Take coordinates using \(K\) first, so up to one common factor these are absolute values of the six two-by-two minors \(q_{ij}\) of four vectors over \(k\) in the quotient.
By direct expansion
\[
                q_{12}q_{34}+q_{14}q_{23}=q_{13}q_{24}.
\]
If all absolute values agreed, dividing by the right side would give \(\alpha\in k\) with \(|\alpha|=|1-\alpha|=1\).
Thus \(2\alpha-1\) is a square root of \(-3\), impossible.

For clarity, we describe the finite neighborhoods needed for each use of the list.
The infinite matrix has finite propagation in the sense that all column supports at \(g\) are contained in \(S_0g\), for a fixed finite \(S_0\), and the row supports at \(g\) are contained in \(S_0^{-1}g\).
For \(Y=T_F\) these two coordinate domains are \(F,SF\), and for its transpose they are \(SF,F\), in column then row order.
Choose a finite \(B\supseteq A\) containing \(S_0^{-1}S_0 A\).
Fix a finite \(E\) so \(Eg\subseteq F\) guarantees that \(Bg\) lies in the column domain and \((S_0A)g\) in the row domain.
For the domain \(SF\) one can require membership after multiplying on the left by \(s_0^{-1}\) for one fixed \(s_0\in S\).
For such \(g\) the columns on \(Ag\) are present in full, and the rows meeting them are present with all their entries, supported on \(Bg\).

There are at least \(\eta n\) such translates with pairwise disjoint \(Bg\), for some fixed \(\eta>0\) and every sufficiently late \(F\).
Take \(1\in E\) as well.
There are \(n-o(n)\) choices before packing by the Følner condition.
Each greedy choice excludes at most \(|B^{-1}B|\) candidates including itself.
The two lists may use different packings.

### A uniform conditional probability

For any one of these translates take any prescribed independent subset \(J_0\subseteq A\), identified with its translate.
Given the chosen basis outside \(B\), the probability it contains \(J_0\) is at least a constant \(p>0\) independent of the outside choice of positive probability, \(F\) and \(0\le t\le2\).
Here and below we suppress the translate in local calculations.

To prove this choose a matrix \(Z\) of row combinations supported on \(B\) whose columns on \(J_0\) form an identity.
Such combinations exist using the rows meeting \(A\), by independence, and are fixed for every copy.
For a basis \(I_0\) let \(V\) be the matrix of all columns in that basis.
Then
\[
                    I= Z_{:,I_0\cap B} V_{I_0\cap B,J_0}.
\]
Cauchy–Binet gives a subset \(D_0\subseteq I_0\cap B\) of size \(|J_0|\) with
\[
            |\det V_{D_0,J_0}|\ge
             \left(\sum_{D'\subseteq B,\ |D'|=|J_0|}
                                |\det Z_{:,D'}|\right)^{-1}=:\gamma>0 .
\]
In particular \(I_0\cap J_0\subseteq D_0\).
Replacing \(D_0\) by \(J_0\) in \(I_0\) gives a basis with absolute determinant at least \(\gamma\) times the previous one.
Apply this to a basis of maximum conditional weight.
Since there are at most \(2^{|B|}\) choices we may take \(p=2^{-|B|}\min(1,\gamma^2)\).

Consequently, except on an event of probability at most \(e^{-c_0 n}\), at least \(c_0 n\) of the disjoint copies contain their specified subset in the random basis, for some \(c_0>0\).
Indeed reveal membership of the basis on one block at a time.
The conditional success probability at each step is at least \(p\) by averaging the stronger conditional estimate.
For \(m\ge\eta n\) blocks and the number \(L_0\) of successes,
\[
                 \mathbb E e^{-L_0}\le(1-p+p/e)^m
\]
by iteration.
Markov's inequality gives the assertion after decreasing \(c_0\).
The subsets needed can differ among finitely many local choices by taking the smallest of the bounds.

### Dispersion under changes of weight

Work first with the column list, keeping the other basis fixed.
Call a copy of \(A\) active when the basis contains all of \(K\) and exactly two of \(W\) in that copy.
Activation has probability at least \(p\) by using \(K\cup D\) in the preceding estimate, since three points of \(W\) are impossible with \(K\).
Reveal which copies are active and all basis choices except the two sites on \(W\) in each active copy.
Every choice of pairs there is possible.
Indeed, replacing the pair preserves the span of the \(l\) local columns of the basis.
It multiplies the absolute determinant by the ratio of the two \(h_D\)'s.
This remains true after changing choices in any other active copies.
The conditional distribution of the unrevealed pairs is therefore a product with each law proportional to \(h_D^t\).

The variance of \(\log h_D\) in that law has a positive minimum on \([0,2]\) by the strict inequality between two of the six values.
The conditional variance of \(\log|\Delta_{IJ}|\) is the sum of these variances over active copies.
Their expected number is at least \(p\eta n\), so total variance gives the first inequality of (1).
The derivative identity follows by differentiating the finite sum.
To obtain the second bound use \(J_0=K\cup D_{\max}\) with a largest \(h_D\).
On all successful copies replace this pair by a smallest one.
The resulting nonzero minor has size at least \(m_F\), and the ratio of original to final absolute value is at least \((\max h_D/\min h_D)^{c_0 n}\) outside the exceptional event above.

Write \(f=\log Z_F\).
The affinity in (1) is \(\exp(f((s+t)/2)-(f(s)+f(t))/2)\), so the assertion follows by convexity of \(f(t)-cnt^2/2\).
Use the tangent inequalities at two and zero for this same function.
They give
\[
           f(0)\ge f(2)-2 f'(2)+2cn,\qquad
           f(2)\ge f(0)+2 f'(0)+2cn.
\]
Here \(H(p_2)=f(2)-2 f'(2)\), \(f(0)=\log N_F\), and \(f'(0)\ge\log m_F\).
Cauchy–Binet gives \(Z_F(2)=\det_+(T_F^*T_F)\) by summing the principal minors of order \(d\).
This proves (2).

### Passage to the regular determinant

In the number field case the ranks of the finite lists and all zero patterns of minors are unchanged by embeddings.
The regular ranks therefore agree by [C1092 (7)](Yin_C_A1092_v1.md#densities-of-finite-solutions-and-outputs), or directly by finite kernel dimensions there.
For the second tangent bound retain \(f'(0)\) before averaging.
The uniform law is common to all embeddings, giving
\[
             \frac1D\sum_\sigma f_\sigma'(0)
                =\frac{1}{D N_F}\sum_{I,J}
                       \log|\operatorname N_{k/\mathbb Q}(\Delta_{IJ})|
                \ge \frac{\log m_F^{\mathrm{norm}}}{D}.
\]
Each embedding admits the same estimates with a common smaller positive \(c\), since absence of a square root of \(-3\) is preserved.

The two basis laws for \(p_2\) are the projection determinantal processes on the image and the orthogonal complement of the kernel.
This follows by taking orthonormal bases for these two subspaces in a rank factorization, with a fixed invertible middle matrix.
Complementation preserves the entropy, so the two entropies add to the sum in [C2168 v2 (6)](Yin_C_A2168_v2.md#complementary-projections-and-the-torsion-free-third-moment-dpp-bound).
There, (7)–(10) and the concluding variance estimate give for each embedding
\[
          \liminf_F \frac{H(p_2)}{2n}\ge -a\log a+\frac{a}{172800}.
\]
The two uses have ambient sizes \(n\) and \(|SF|=n+o(n)\).
By [C2165 v2 (7)](Yin_C_A2165_v2.md#minkowski-covolumes-zero-atom-cancellation-and-l1-diagonal-convergence), \(\limsup_F f_\sigma(2)/(2n)\le\mathcal P_G(x^\sigma)\).
Combining both tangents with these two estimates gives (3).

### Primitive lattices and lost dimensions

Work over the discrete valuation ring \(\mathcal O\) at the given prime, including \(\mathbb Z_{(2)}\) in the rational case, with uniformizer \(\pi\).
For a subspace write its primitive lattice for its intersection with the coordinate lattice.
In the fixed \(l\)-dimensional row space of the columns on \(A\), take a basis matrix for the primitive lattice.
Its row rank stays \(l\) modulo \(\pi\) by saturation.
Its column configuration after reduction is binary.
No set dependent before reduction becomes independent, by the minors test.
But not every independent set can stay independent, since otherwise contraction of \(K\) would give a binary four-point line.
Fix a set \(J_0\subseteq A\) independent before reduction and dependent afterwards.
We may extend it to an original basis of these columns.

For every packed copy the restriction of any integral vector in the full row space of \(Y\) to \(A\) belongs to this local primitive lattice.
Here the word integral means belonging to the coordinate lattice over \(\mathcal O\).
Thus the reduction of that restriction satisfies a fixed nontrivial linear relation on \(J_0\).
On a sampled basis containing \(J_0\), this is a rank loss even for the full primitive lattice restricted to those sampled coordinates.
Successful copies yield independent relations by disjoint supports.
Apply the conditional estimate to both lists.
With probability at least \(1-e^{-bn}\) each of the primitive lattices of the column and row spaces of \(T_F\) loses at least \(bn\) dimensions on its respective selected coordinates, after decreasing \(b>0\) to absorb both error bounds.

By Smith reduction write \(T_F=L D_0 R\), with columns of \(L\) and rows of \(R\) bases of the two primitive lattices and \(D_0\) square diagonal of size \(d\).
The minimum valuation of a nonzero maximal minor is \(v_\pi(\det D_0)\), since \(L\) and \(R\) each admit a unit maximal minor.
After reduction the rank of the product is at most the rank of either selected square \(L_I,R_J\).
Each loss contributes at least that many units of valuation to its own determinant by Smith reduction.
The selected minor has valuation \(v_\pi(\det D_0)+v_\pi(\det L_I)+v_\pi(\det R_J)\), proving (4).

Finally, search finite lists of translates and contracted sets for the four-point configurations using exact finite matrix ranks.
Their existence proves termination.
All restrictions, basis changes and neighborhoods used above are finite.
The lower bound for the variance may for instance use the product of lower bounds for the probabilities of two distinct size classes and the square of the difference of their logarithms.
Thus one can take certified positive lower estimates using finite data, in particular in the integer case.
This does not require knowing when a given Følner sequence first meets the packing condition.

## Current assessment

[Selected decision](#decision-reviewed-minor-dispersion)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T02:23 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Variance, size and affinity bounds, entropy and determinant gains, rank and valuation losses and the scope of effectiveness. |
| argument | [Argument](#argument) | Column configurations, local replacements, conditioning, two tangent inequalities, passage to the regular determinant and reduction of primitive lattices. |
| dependency | [C2223](Yin_C_A2223_v1.md#decision-reviewed-prescribed-products) | Four-point line minors in scalar convolution columns with a nonzero annihilator. |
| dependency | [C1092](Yin_C_A1092_v1.md#decision-reviewed-exact-products) | Finite annihilators and equality of regular ranks via finite kernels. |
| dependency | [C2168 v2](Yin_C_A2168_v2.md#decision-reviewed-dpp-covolume) | Shannon entropy lower bound for each of the two projection laws in the torsion-free case. |
| dependency | [C2165 v2](Yin_C_A2165_v2.md#decision-reviewed-covolume-entropy) | Upper limit on the normalized finite logarithms in (7). |

### Decision reviewed-minor-dispersion

| Field | Value |
| --- | --- |
| date | 2026-12-29T02:28 |
| status | proved |
| reason | The finite replacement estimate survives conditioning on all exterior choices. The two tangent gains and the independent modular relations give (1)–(4) as checked by R2190. In the rational integer specialization the field is Q. In an extension of degree D the norm minimum is the Dth power and the normalized bound is unchanged. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Variance, size and affinity bounds, entropy and determinant gains, rank and valuation losses and the scope of effectiveness. |
| argument | [Argument](#argument) | Column configurations, local replacements, conditioning, two tangent inequalities, passage to the regular determinant and reduction of primitive lattices. |
| dependency | [C2223](Yin_C_A2223_v1.md#decision-reviewed-prescribed-products) | Four-point line minors in scalar convolution columns with a nonzero annihilator. |
| dependency | [C1092](Yin_C_A1092_v1.md#decision-reviewed-exact-products) | Finite annihilators and equality of regular ranks via finite kernels. |
| dependency | [C2168 v2](Yin_C_A2168_v2.md#decision-reviewed-dpp-covolume) | Shannon entropy lower bound for each of the two projection laws in the torsion-free case. |
| dependency | [C2165 v2](Yin_C_A2165_v2.md#decision-reviewed-covolume-entropy) | Upper limit on the normalized finite logarithms in (7). |
| review | [R2190](../audits/reviews/Yin_R_A2190_v1.md#finding) | Independent inspection of both basis laws, uniform estimates, rank and valuation losses, determinant limit and effectiveness. |

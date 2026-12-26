---
author: Yin
---

# Fixed nullity and moving kernels in a star experiment

This exploratory test was developed for Yin on 2026-12-26 and has no independent assessment.

For the [rational Brown measure question](../tasks/Yin_T_F0012_v4.md#axis-b-operators), consider the proposal to use the [ordinary star experiment](../claims/Yin_C_F0579_v1.md#trial) on a stratum of fixed denominator rank.
One can keep the nullity fixed on the Boolean cube, and coefficient extraction preserves a bounded degree.
An odd alternating denominator shows that the kernel can nonetheless move on every axis and escape every subspace of dimension \(o(n)\) fixed before the exterior product, even on events of inverse polynomial probability.
The same example distinguishes the extracted coefficients from the ordinary complementary minors used in the proof.

<a id="coefficient"></a>
## What survives restriction to a stratum

Let \(D,C,B,Q\) be fixed compatible affine pencils in the [Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) under (L-off) and (D-trunc), with any coupling of sizes.
Write \(m,q\) for the channel orders of \(D,Q\), and assume \(Q(s)\) injective at the free standard semicircular tuple.
At size \(n\) put \(k=\dim\ker Q\) and \(R=D-CQ^\dagger B\).
The [rank convergence for nested expressions](../claims/Yin_C_F0477_v1.md#arrays) gives \(k=o(n)\) almost surely.
Put
\[
 G(t,z)=\begin{pmatrix}D-z&C\\ Q^*B&Q^*Q+tI\end{pmatrix},
 \qquad p(Q)=\prod_{\sigma_j(Q)>0}\sigma_j(Q)^2 .
\]
Then
\[
                     [t^k]\det G(t,z)=p(Q)\det(R-z).                    \tag{1}
\]
Indeed for \(t>0\) eliminate the bottom right block.
Its determinant divided by \(t^k\) tends to \(p(Q)\), and a singular value decomposition gives \((Q^*Q+tI)^{-1}Q^*\rightarrow Q^\dagger\).
Taking the limit proves (1), including vanishing of the lower coefficients.
The same formula holds for square minors obtained by deleting only output rows and columns, using the corresponding minor of \(R-z\).

On an event with probability at least \(n^{-a}\), at least one of the \(qn+1\) possible nullities retains probability at least \(n^{-a}/(qn+1)\).
A nonsummable sequence of event probabilities exceeds \(n^{-2}\) infinitely often.
Where the cut, exposure and designation hypotheses of the [successful cube argument](../claims/Yin_C_F0572_v1.md#cube) hold, include the chosen stratum in the event.
This only increases the fixed probability exponent, allowing the packet length to be chosen accordingly.
For every fixed number of axes the common exterior event then has inverse polynomial probability and every corner has that nullity.
This procedure alone gives no constancy between corners.

Even when \(k\) grows, the coefficient of \(t^k\) of each square minor of \(G\) has degree at most \(2d(m+2q)\) in real affine parameters varying stars at \(d\) fixed sites.
Indeed include the entire last block when taking the corresponding minor of
\[
                     \begin{pmatrix}
                      D-z&C&0\\ 0&tI&Q^*\\ B&Q&-I
                     \end{pmatrix}.
\]
Elimination of \(-I\) gives the desired minor up to sign, and each determinant term uses changing entries only in the rows or columns of the \(d\) sites.
Thus scalar polynomial operations such as [grouping by the maximum on a cube](../claims/Yin_C_F0571_v1.md#primary) remain available for the raw coefficients.
The issue is whether the same operations give the affine border and cofactor relations of a single invertible matrix.

<a id="example"></a>
## A defect on every odd size

Take two independent colors \(W_1,W_2\) with zero diagonals and independent strict uppers uniform on \(\mathrm i[-\sqrt{3/n},\sqrt{3/n}]\).
These centered entries have second moment \(1/n\) in modulus and satisfy both array conditions.
Use
\[
 Q=W_1+W_2,\qquad D=W_1+\mathrm i W_2,\qquad B=C=I,\qquad
 M(z)=\begin{pmatrix}D-z&I\\ I&Q\end{pmatrix}.
\]
The free denominator is semicircular of variance two, hence injective with unbounded affiliated inverse.
The ordinary numerator \(M\) is [strictly expanding](../claims/Yin_C_F0424_v1.md#statement).
Its noise coefficients are \(I_2,\operatorname{diag}(\mathrm i,1)\), and neither common invariant line of the noises is preserved by the constant coefficient.

In the rest of the example take odd \(n\ge3\).
Then \(Q\) is alternating and almost surely all its principal minors of order \(n-1\) are nonzero.
Each minor is a nonzero polynomial in continuous independent upper coordinates, as seen by pairing the remaining sites into invertible alternating blocks.
Thus \(k=1\) and every nonzero vector in the kernel has every coordinate nonzero, since a zero coordinate would give a kernel vector of the corresponding principal submatrix.
Also \(Q_{A^c,A}\) has full column rank whenever \(|A|\le n/2\), by the same polynomial test on a square submatrix of the rectangle.

These properties hold almost surely simultaneously for every assignment of the [candidate marks](../claims/Yin_C_F0441_v1.md#sampling) of either one marked color.
For each fixed size there are only finitely many assignments, and the unmarked color has a joint density in the real upper coordinates after removing \(\mathrm i\).
For polynomial tests involving both alternatives of a marked entry, the candidate pair also has a joint density in its two real coordinates.
Indeed one candidate is drawn independently from a law dominated by a multiple of the original law, and the other is selected from a reweighted pair of copies.
The density statement suffices before any eligibility or success restrictions.

For a single changing center written first, put
\[
 Q=\mathrm i\begin{pmatrix}0&-a^{\mathsf T}\\ a&H\end{pmatrix},\qquad
 v=\binom{1}{-H^{-1}a},\qquad h=v^{\mathsf T}v .
\]
The real alternating matrix \(H\) is invertible.
For every real \(a\), including all real affine interpolations of this star, the kernel is exactly \(\mathbb C v\), since \(a^{\mathsf T}H^{-1}a=0\).
Distinct stars give distinct kernel lines.
For a cube of \(l\) disjoint nonempty changes the span of the lines has dimension \(l+1\), by independence of the changes in \(a\) and invertibility of \(H\).
In particular there is a small common space **after** the exterior matrix is given.
With several changing centers and disjoint leaves, a changed leaf equation would force a common kernel vector to vanish at the corresponding center, which is impossible.

<a id="exterior"></a>
## No small exceptional space fixed before the exterior marks

The [ordinary trial](../claims/Yin_C_F0572_v1.md#primary) fixes whole stars and then needs success on a set of inverse polynomial probability in the remaining product.
Consider even one fixed corner, after fixing the candidate data and the stars, with an available exterior set \(V\) of size at least \(0.9n\) and the [eligible cuts](../claims/Yin_C_F0441_v1.md#statement) at fraction \(1/1000\).
Let \(E_0,E_1,E_2\subseteq\mathbb C^n\) be fixed before the independent exterior marks, with total dimension \(d_n=o(n)\).
Then, under the exterior product, for an absolute \(c>0\) and all sufficiently large odd \(n\),
\[
 \mathbb P\big\{\ker Q\subseteq E_0+W_1 E_1+W_2 E_2\big\}
                       \le 2^{d_n}e^{-cn}.                             \tag{2}
\]
The estimate holds for every choice of such spaces from the frozen data, on the simultaneous probability-one set above.

Choose disjoint \(I,J\subseteq V\) of size \(\lfloor n/8\rfloor\) each and put \(A=I\cup J\).
At least \(|I|/4\) rows in \(I\) have at least \(|J|/5\) eligible entries to \(J\), by the cut lower bound \(0.4|I||J|\).
Keep just these rows and expose all marks except the corresponding eligible entries to \(J\).
Writing \(\pi\) for restriction to \(A^c\), both \(\pi Q\) and
\[
                    U=\pi(E_0+W_1 E_1+W_2 E_2)
\]
are now fixed.
The required kernel vector must belong to
\[
             F=\{u:\pi Q u=0,\ \pi u\in U\}.
\]
Restriction \(\pi\) is injective on \(F\) by full column rank of \(Q_{A^c,A}\), hence \(\dim F\le d_n\).
This argument also permits the \(E_j\) to depend on the additional exposure outside the retained cut.

Intersect \(F\) successively with the null spaces of the retained rows, revealing one row at a time.
The unexposed entries for distinct rows are independent, since \(I,J\) are disjoint.
Whenever the surviving space contains a vector with every coordinate nonzero, fix one such vector from the current data.
On the next row each fresh mark changes its tested scalar by a nonzero amount.
Represent each Bernoulli mark of probability \(p_n=b_n/n\) by an independent selector of probability \(2p_n\) times a fair bit.
If any selector fires, one fair bit suffices to bound the probability of zero by \(1/2\) after fixing the others.
The probability of no selector is at most \((1-2p_n)^{|J|/5}=o(1)\).
Consequently the dimension drops with conditional probability at least \(1/3\).
Give the surviving space \(F_j\) after \(j\) rows weight \(2^{\dim F_j}\) if it contains a vector with all coordinates nonzero and weight zero otherwise.
Its conditional expected weight contracts by a factor at most \(5/6\) per retained row.
The final weight is at least one on the event in (2), proving (2).

Taking \(E_1=E_2=0\) rules out a fixed exceptional space even for one corner on the required exterior event.
Taking all three spaces equal to \(E\) rules out even \(\ker Q\subseteq E+QE\).
An arbitrary choice among \(\exp(o(n))\) prescribed spaces still costs exponentially small probability by a union bound, including choices among coordinate sets of size \(o(n)\).
The latter count follows from \(\binom nj\le(en/j)^j\).
The estimate concerns the original product before restricting to success.

In fact no modification of the four blocks of \(M\) by matrices with ranges in such a fixed \(E\) can realize \(R\) by an ordinary inverse on an exterior event of inverse polynomial probability.
Suppose the modified blocks \(D',C',B',Q'\) do so with \(Q'\) invertible.
For every \(x\) put \(y=(Q')^{-1}B'x\).
The two equations \(D'x-C'y=Dx-Q^\dagger x\) and \(Q'y=B'x\) give \(y-Q^\dagger x\in E\) and \(Qy-x\in E\).
Thus
\[
             (I-QQ^\dagger)x=(x-Qy)+Q(y-Q^\dagger x)\in E+QE .
\]
Since \(Q\) is Hermitian, the range on the left is \(\ker Q\), contradicting the probability requirement by (2).
The block changes here may depend on the marks as long as their ranges have the stated containment.
This includes the [ordinary frozen ranges](../claims/Yin_C_F0502_v1.md#statement) with the omitted site coordinates added to \(E\).

<a id="minors"></a>
## Extracting the same coefficient from every minor

The [complementary minor calculation](../claims/Yin_C_F0579_v1.md#designation) also fails as an identity for the extracted coefficients, independently of any choice of exceptional space.
On the odd sizes put \(P=[t]\det G,\ L=[t]\operatorname{adj}G\), and \(P_{ij}=[t]\det G_{\widehat{\{i,j\}},\widehat{\{i,j\}}}\) for two distinct denominator coordinates \(i,j\).
The identity
\[
                       \det L_{\{i,j\},\{i,j\}}=P P_{ij}               \tag{3}
\]
would hold for ordinary cofactors and complementary minors of one matrix, even with a common scalar multiplying all the minors.
Here it fails almost surely as a polynomial identity in \(z\), for every such pair.
Indeed the coefficients of \(z^{2n}\) reduce (3) to the same test for \(Q^*Q+tI\), by retaining all \(n\) factors of \(-z\) in each determinant.
To see this polynomial test is nontrivial, pair all sites except \(i\) in \(Q\) into alternating blocks with entries \(\pm\mathrm i\), so \(Q^*Q\) is diagonal with a single zero at \(i\) and ones elsewhere.
The two indicated diagonal entries of the extracted adjugate are then \(n-1,1\), with zero off-diagonal entries, whereas the two extracted determinants are \(1,n-2\).
This proves failure by the joint density, also simultaneously over candidate choices.
The same test applies to the affine lift above by eliminating its entire last block.
It concerns denominator deletions, consistent with the output-only assertion following (1).

<a id="differences"></a>
## Degrees on a single changing star

There is a separate obstruction to keeping the ordinary two-channel differences.
For odd \(n\ge11\), almost surely on every one-center cube of \(l\ge5\) disjoint nonempty changes of the candidate marks of one color, the coefficient of \(z^{n-2}\) in (1) has Boolean degree at least five.
After dividing by \(p(Q)\) it has degree \(l\).
Here degree refers to the unique multilinear interpolant on \(\{0,1\}^l\).
Every minor of \(M\) with any additive correction constant across that cube has degree at most four, since the variations occupy two rows and two columns.

To check the assertions set \(S=\operatorname{diag}(0,(\mathrm iH)^{-1})\) and \(\pi_v=vv^{\mathsf T}/h\).
Since \(QSQ=Q\), compression to \(v^\perp\) gives
\[
          Q^\dagger=(I-\pi_v)S(I-\pi_v)=S-S\pi_v-\pi_v S,\qquad
          p(Q)=|\det(\mathrm iH)|^2h^2 .
\]
The last equality follows from the first diagonal entry of \(\operatorname{adj}Q\), which is the product of the nonzero eigenvalues times \(1/h\).
Write \(D=\gamma Q+F\) with \(\gamma=1\) or \(\mathrm i\) according to the changing color, so \(F\) is fixed on the cube.
Expanding the trace using \(v^{\mathsf T}Q=0\) and \(v^{\mathsf T}Sv=0\) gives
\[
 \operatorname{Tr} R^2
 =\operatorname{Tr}(D-S)^2+
       \frac{4v^{\mathsf T}FSv-2v^{\mathsf T}S^2v}{h}.                \tag{4}
\]
As \(R\) is alternating, the coefficient of \(z^{n-2}\) in \(\det(R-z)\) is \((-1)^{n-1}\operatorname{Tr}R^2/2\).

For each combinatorial choice of changes it suffices to exhibit nonzero mixed differences at one specialization of the real coordinates, clearing denominators before applying the density test.
There are finitely many such choices at each size.
Set the other color to zero and take \(a=\sum_j x_j e_j\) using one changed leaf per axis, relabeling these leaves first within the complement and setting unused differences to zero for the polynomial test.
For the normalized coefficient choose \(H^2=-I\) with \(H\) alternating and orthogonal.
Then \(h=1+\sum_j x_j\) on the cube and (4) is affine in the bits plus \(2/h\).
The full mixed difference of \(1/h\) is
\[
                  \int_0^1 (u-1)^l\,du\ne0
\]
by integrating \(u^{\sum_j x_j}\).

For the raw coefficient use just the first five axes with the others at zero.
Choose \(H^{-1}=\left(\begin{smallmatrix}0&U\\-U^{\mathsf T}&0\end{smallmatrix}\right)\), where \(U\) has order \((n-1)/2\) with two diagonal blocks \(\left(\begin{smallmatrix}1&0\\1&1\end{smallmatrix}\right)\) followed by an identity.
Then \(h=1+a^{\mathsf T}(H^{-1})^{\mathsf T}H^{-1}a\) has just the quadratic cross terms \(2x_1x_2+2x_3x_4\).
The unique degree-four term of \(h^2\) is \(8x_1x_2x_3x_4\).
In (4) the first trace is constant plus \(2\gamma^2\sum_{j=1}^5 x_j\), since \(S\) has zero central row and column.
The fractional term multiplied by \(h^2\) has degree at most four.
Hence \(h^2\operatorname{Tr} R^2\) has nonzero fifth mixed difference \(16\gamma^2\).
This leaves intact the larger degree bound for the affine lift in (1).

<a id="scope"></a>
## Consequence for the strict comparison

Let \(K=\ker Q\) and use subscripts \(\perp\) for compression to \(K^\perp\).
Here \(\det M(z)=\det(Q(D-z)-I)=-\det Q_\perp\det(D_\perp-z-Q_\perp^{-1})\), by a block column exchange and then the splitting \(K\oplus K^\perp\).
This polynomial has degree \(n-1\).
The [unrestricted centered comparison and projective assembly](../claims/Yin_C_F0592_v1.md#statement) therefore give the compressed characteristic limit.
The full Moore–Penrose characteristic polynomial still contains the changing row and column coupling \(K\) to \(K^\perp\).
In a real orthonormal basis starting with the unit kernel vector \(u\), put \(w=Du=(1-\mathrm i)W_1u\) in the remaining coordinates and \(T=D_\perp-Q_\perp^{-1}\).
The polynomial is
\[
                -z\det(T-z)+w^{\mathsf T}\operatorname{adj}(T-z)w .
\]
The second term has nonzero leading coefficient almost surely, since \(w\) is \(1+\mathrm i\) times a nonzero real vector.
Indeed \(W_1u=0\) would give a common kernel vector of \(W_1,W_2\), excluded by conditioning on the kernel line of \(W_1\) and testing one row of \(W_2\).
The [independent additive color result](../claims/Yin_C_F0478_v1.md#statement) requires independence from the additive upper entries.
Here \(Q\) is recoverable from \(Q^\dagger\) by another Moore–Penrose inverse and \(\mathbb E[Q_{ab}\overline{(W_j)_{ab}}]=1/n\) for \(a<b,\ j=1,2\).

The unsupported step is the passage from constant nullity and bounded degree to an ordinary invertible affine border with the same cofactor relations and a correction confined before the exterior product.
The example excludes this passage, including on trials with a constant rank throughout the real star interpolation.
It leaves open estimates designed for the extracted coefficients themselves and gives no failure of weak Brown convergence.

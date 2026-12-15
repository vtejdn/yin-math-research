---
author: Yin
---

# Restoring one site of a monic pencil by distinct row and column choices

<a id="statement"></a>
## Assumptions on the old system and the new edges

Let \(M=M_n\) be a deterministic square matrix on \(n\) sites with \(q\) channels per site, where \(q\ge1\) is fixed.
Sizes may run over any subsequence tending to infinity.
Use Euclidean norms, increasing singular order, and assume \(\|M\|\le e^{o(n)}\).
Fix \(k\ge0\).
Suppose for a constant \(a_0>0\) that
\[
                    s_k(M)\le e^{-a_0 n},\qquad
                    1/s_{k+1}(M)\le e^{o(n)},                           \tag{1}
\]
omitting the first inequality for \(k=0\).

Assume the following consequence of [joint spread](Yin_C_F0404_v1.md#statement) for \(M\) and \(M^*\).
For every fixed \(d\ge1,r\ge0,\ 0<a<a_0/3\) and \(\tau>0\), there is a fixed \(\beta>0\) such that for all sufficiently large sizes at most \(\tau n^r\) ordered lists of \(r\) distinct sites fail this test.
Writing \(J\) for their underlying set, every isometry \(Z:\mathbb C^d\to\mathbb C^{qn}\) with \(\|\pi_{J^c} M Z\|\le e^{-2an}\) satisfies
\[
          \#\{i\notin J:|\operatorname{Tr}(C^*Z_i)|
                         \ge e^{-an}\}\ge\beta n
                  \quad(\|C\|_{\rm HS}=1,\ C\in M_{q,d}(\mathbb C)).       \tag{2}
\]
Here \(\pi\) selects sites keeping all channels, \(Z_i\) is the site block, and for the adjoint the hypothesis uses \(M^*\).
It suffices to require this for all sufficiently small positive \(a,\tau\).

Take a fixed number of uniformly bounded \(q\)-square coefficients \(B_j\), allowed to vary with \(n\), with
\[
              \sum_j B_j^*B_j\succeq c I_q,\qquad
              \sum_j B_j B_j^*\succeq c I_q .                           \tag{3}
\]
Use independent centered normalized entries \(w_{ji}\) with \(\mathbb E|w_{ji}|^2=1/n\) over colors \(j\) and old sites \(i\).
In each color, apart from \(o(n)\) sites, assume
\[
             n\mathbb E |w_{ji}|^2\mathbf1_{\{|w_{ji}|>\eta_n\}}=o(1)    \tag{4}
\]
uniformly with a common \(\eta_n\downarrow0,\ \eta_n\ge n^{-1/4}\).
Define
\[
    R_i=\sum_j w_{ji}B_j,\qquad C_i=\sum_j\bar w_{ji}B_j,\qquad
    \widehat M=\begin{pmatrix}M&C\\ R&D\end{pmatrix},
\]
with \(R\) the horizontal and \(C\) the vertical concatenation.
The new diagonal block \(D\) is deterministic with \(\|D\|\le e^{o(n)}\).

When \(k<q\), assume also that (3) holds on a subset \(\mathcal J\) of colors for which
\[
                |n\mathbb E w_{ji}^2|\le1-c                             \tag{5}
\]
on all but \(o(n)\) sites.
The constant in all lower bounds may be reduced to a common \(c>0\).
In particular every color can satisfy (5) with a discrete law.
For \(k\ge q\) no condition (5) is used.

Then for every \(a'>0\),
\[
      \mathbb P\{s_{1+(k-q)^+}(\widehat M)\le e^{-a'n}\}
                                                \longrightarrow0 .      \tag{6}
\]
This removes at least \(q\) old exceptional directions when there are that many.
It pays for the remaining directions by a degree \(2q\) determinant when \(k<q\).
The row and column of the new site always come from the same entries.

<a id="signs"></a>
## A highest degree with distinct sites

We record the precise scalar probability test used below.
Let a complex polynomial in the \(w_{ji}\) and their conjugates have total degree at most a fixed \(h\ge1\).
Suppose at least \(\lambda n^h\) ordered lists of \(h\) distinct sites admit color choices so that the coefficient of the monomial with one variable per site, choosing either the variable or its conjugate at each site, has modulus at least \(v_n>0\).
Treat variables and conjugates as separate formal variables for this coefficient.
Assume (5) for the chosen colors at these positions.
Then the probability of modulus at most \(v_n n^{-2h}\) tends to zero.
The same conclusion holds using only (4) if the whole degree \(h\) part uses no conjugates, or uses only conjugates.

Here is the proof.
Fix one choice per list, losing only bounded multiplicity by retaining unordered site sets.
Delete sites exceptional for (4).
At each remaining position independently take two copies and thin as in [the quadratic row argument](Yin_C_F0402_v1.md#copies).
Accept the position with probability
\[
    \frac{p\,|\Delta|^2\mathbf1_{\{1/n\le|\Delta|\le2\eta_n\}}}
         {\mathbb E|\Delta|^2\mathbf1_{\{1/n\le|\Delta|\le2\eta_n\}}},
             \qquad \Delta=w'_{ji}-w_{ji},\qquad p=1/(8n\eta_n^2).
\]
The unconditional probability is \(p\) and \(np\to\infty\).
In a chosen pair of copies select one member by an independent fair sign at every position, also at the unaccepted positions.
The signs remain independent given the original pairs and the thinning.
The accepted unit directions \(\theta=\Delta/|\Delta|\) have the [weighted law](Yin_C_F0402_v1.md#statement).
Under (5), the complex second moment matrix of the vector \((\theta,\bar\theta)\), using its conjugate transpose, has smallest eigenvalue at least \(c/2\) for large sizes.
Indeed its off-diagonal moment is \(n\mathbb E w_{ji}^2+o(1)\) by (4), centering and the two cutoffs, and its diagonal entries are one.

For each chosen list, the coefficient of the corresponding product of signs after reducing squares to one is, up to sign,
\[
                 2^{-h}\prod_{l=1}^h|\Delta_l|\,
                       \sum_{\sigma\in\{+,-\}^h}
                         a_\sigma\prod_{l=1}^h \theta_l^{\sigma_l},
\]
on acceptance, where \(a_\sigma\) are its degree \(h\) coefficients and \(\theta^+=\theta,\ \theta^-=\bar\theta\).
No repeated site or lower term can contribute to this product of \(h\) distinct signs.
The expected squared modulus of the sum on the right given acceptance is at least \((c/2)^h\sum|a_\sigma|^2\) by tensoring, and it is pointwise at most \(2^h\sum|a_\sigma|^2\).
Thus with a fixed positive conditional probability the coefficient has modulus at least \(c_h v_n n^{-h}\).
For a single orientation this follows immediately with \(c_h=2^{-h}\) even without (5).

Count lists meeting acceptance and this coefficient lower bound.
The expectation is at least \(c'\lambda (np)^h\).
Disjoint lists use independent data.
Two lists with \(l\) shared sites require at least \(2h-l\) distinct acceptances, so the variance is \(O(\sum_{l=1}^h (np)^{2h-l})\).
Thus at least \(c''(np)^h\) lists meet the bound with probability tending to one.
Only \(O(np)\) positions are accepted with probability tending to one by the independent indicator estimate.
Each position meets at most \(O((np)^{h-1})\) of the successful lists.
Greedy selection gives a matching of at least \(c''' np\) lists.
The count and the choice of lists are independent of the final signs.
On either the real or the imaginary projection at least half the selected coefficients are still above \(c_h v_n n^{-h}/\sqrt2\) in modulus.
Apply [Meka, Nguyen and Vu, Theorem 1.6](../audits/literature/MNV16/Yin_U001.md#matching-rank), journal PDF p. 3, at degree \(h\), dividing by this last lower bound and using a unit interval containing the projected test disk.
The matching size tends to infinity and the rescaled diameter tends to zero, proving the scalar test.
We use the recorded theorem at its statement, without a new audit of its proof.

<a id="linear"></a>
## Choosing a bounded number of sites

We work toward (6) at a fixed arbitrarily small \(a'>0\).
Use (2) with a smaller positive \(a<a_0/3\), to be fixed below.
For any frame \(Z\) in (2), the matrices
\[
                        B_j Z_i\quad(i\notin J)
\]
span \(M_{q,d}\) robustly in the following explicit sense.
For every unit matrix \(A\) in that space some \(j\) has \(\|B_j^* A\|_{\rm HS}\ge c_1\) by (3).
Thus at least \(\beta n\) sites have an available matrix with inner product against \(A\) of modulus at least \(c_1 e^{-an}\).
In particular, writing \(m=qd\), among at least \(\lambda n^m\) ordered lists of \(m\) distinct sites one can choose a color per site so the resulting \(m\) matrices form a basis with inverse coordinate map of norm at most \(e^{(m+1)an}\).
Indeed at each step test against a unit vector perpendicular to the previous span and discard the bounded number of sites already used.
All matrices have uniformly bounded norm.
The absolute determinant of the coordinate matrix is at least \((c_1 e^{-an})^m\) by the successive distances, giving the bound by the product of the singular values.
Exactly the same argument works for \(Z_i^* B_j\) in \(M_{d,q}\), using the other inequality of (3).
In either construction one can impose a fixed admissible subset \(\mathcal J\) satisfying both inequalities.
With any fixed number of successive bases taken from the same frame, choose them on pairwise disjoint lists.
The lower fraction remains positive.
One can also omit \(o(n)\) sites, and any bounded number of prescribed sites.

In these uses \(\lambda>0\) can depend on the current visibility fraction, \(q,d\) and the number of bases, uniformly over all qualifying frames.
For example each step retains at least \(\beta n/2\) choices.
Thus a later test that rules out at most \(\tau' n^m\) lists can be imposed with \(\tau'<\lambda/2\).
We use this order of choices to impose new forcing tests without requiring any comparison between \(\tau\) and \(\beta\) in a single use of (2).

<a id="reduction"></a>
## Reduction to the old singular spaces

In the first \(k\) left and right singular directions let \(W,Y\) be the respective isometries, so \(M Y=W S\), \(M^* W=Y S\) with the small singular diagonal \(S\).
Use \(G\) for the inverse on the remaining directions, extended by zero.
Then
\[
                MG=I-WW^*,\qquad GM=I-YY^*,\qquad \|G\|\le e^{o(n)}.
\]
After the two singular basis changes and elimination of the old large diagonal block, the remaining matrix is
\[
               T=\begin{pmatrix} S&W^* C\\ RY & D-RG C\end{pmatrix}.    \tag{7}
\]
The eliminated diagonal block has inverse norm at most \(e^{o(n)}\).
Except for probability tending to zero, \(\|R\|+\|C\|\le n\), by the bounded expected squared Hilbert--Schmidt norms.
Then the eliminating shears and inverses, and \(T\) itself, have norm at most \(e^{o(n)}\).
A lower bound on singular values of the block diagonal result transfers through the shears up to \(e^{o(n)}\), by the singular variational inequality.

Suppose first \(k\ge q\).
Use the first \(q\) columns of \(Y\), denoted \(Y_0\), with \(J=\varnothing\).
They qualify for (2) by (1).
For each of \(q\) disjoint bases in the preceding construction choose coefficients of norm at most \(\sqrt q e^{(q^2+1)an}\) so that the resulting formal row \(R_b\) satisfies \(R_bY_0=I_q\).
The coefficient of \(t_1\cdots t_q\) in \(\det((\sum t_b R_b)Y_0)\) equals \(q!\).
Consequently at least one monomial of \(\det(RY_0)\) with one variable from each list has coefficient of modulus at least \(e^{-C_q an}\) for some fixed \(C_q\).
Only boundedly many terms enter and the supports are disjoint.
There are at least a positive fraction of all ordered \(q\)-tuples giving such coefficients, because each tuple can be extended to at most \(C_q' n^{q^3-q}\) successful lists of length \(q^3\).
The degree \(q\) scalar test in the single orientation shows \(|\det(RY_0)|\ge e^{-(C_q+1)an}\) with probability tending to one.
Apply the same argument to \(W_0^* C\) with the first \(q\) columns of \(W\), using the adjoint in (2).
These are simultaneous conclusions by a union bound, regardless of the dependence between the two tests.

In the corresponding \(2q\)-square minor of (7), putting \(S=0\) gives determinant equal up to sign to the product just tested.
Restoring \(S\) changes this by at most \(e^{-a_0 n+o(n)}\) on the norm event.
With \(a\) sufficiently small in terms of \(a_0,a'\) this minor has least singular value at least \(e^{-a'n/2}\) with probability tending to one.
Thus \(T\) has at least \(2q\) singular values above this bound and (6) follows by the shear comparison.

<a id="top"></a>
## When fewer than \(q\) old directions remain

Suppose \(0\le k<q\).
Consider as a polynomial in separate formal row and column variables the expression
\[
            P(R,C)=\det\begin{pmatrix}
                         0&W^* C\\ RY & -RG C
                         \end{pmatrix}.                                 \tag{8}
\]
It has degree \(q\) in the row variables and degree \(q\) in the column variables by the determinant expansion.
It is zero identically if these degrees cannot be attained.
For real sampling the formal variables are paired as \(w_{ji},\bar w_{ji}\).
We will find many degree \(2q\) monomials of (8) using distinct sites and colors satisfying (5).
In this argument the formal choices of coefficients in \(R\) and \(C\) need not satisfy conjugacy or be in the entry supports.

Take \(a>0\) sufficiently small, depending on \(a',a_0\) and the fixed dimensions.
In all subsequent constructions a bound \(e^{O(a n)}\) means \(e^{K a n}\) for sufficiently large \(n\), for a constant \(K\) depending only on these dimensions and the number of colors.
Indeed all inverse coordinate maps use the fixed-dimensional estimate above, only boundedly many sums and products occur, and constants independent of \(n\) and factors \(e^{o(n)}\) may be bounded by \(e^{an}\) after fixing \(a\).
Fractions of available lists can depend on \(a\) but do not enter the exponents.

Use only the colors in \(\mathcal J\), omitting old sites exceptional for (4) or (5) in any of them.
Passing to subsequences permits fixing this color set if necessary.

**First column choice.**
Choose a formal column \(C_0\) on \(r_0=|\mathcal J|+qk\) distinct sites, denoted by \(J_0\), so that
\[
                    W^* C_0=(I_k,0),\qquad
                 s_{\min}(C_0)\ge\sqrt c,\qquad \|C_0\|\le e^{O(an)}.   \tag{9}
\]
Put one block \(B_j\) for each \(j\in\mathcal J\) on its own site, ensuring the lower singular bound by (3).
On the other \(qk\) sites use the basis construction for \(W_i^* B_j\) to adjust the first equality, with coefficient sizes \(e^{O(an)}\).
For \(k=0\) no adjustment is needed.
This works on a fixed positive fraction of such lists by (2) with empty forcing.
Therefore we may also require the forcing conclusion (2) on \(J_0\) for \(M\) and \(d=q\), choosing its allowed exceptional fraction smaller than half the preceding fraction.

Let \(N:\mathbb C^{q-k}\to\mathbb C^q\) insert into the last \(q-k\) coordinates.
Write
\[
                       Z'=[\,Y,\ G C_0 N\,] .
\]
Its two column groups are orthogonal to each other, and \(M G C_0 N=C_0 N\) by (9).
Thus \(s_{\min}(Z')\ge e^{-o(n)}\) by (9) and the norm of \(M\).
Moreover its polar isometry \(Z=Z'(Z'^*Z')^{-1/2}\) qualifies for (2) on \(J_0\).
Indeed the first group stays unchanged and has residual at most \(e^{-a_0 n}\), and the second has output supported on \(J_0\).

**Row choices.**
Use \(q\) disjoint bases for \(B_j Z_i\) outside \(J_0\).
This gives formal rows \(R_1,\ldots,R_q\) of coefficient sizes \(e^{O(an)}\), on lists of \(q^2\) sites each, satisfying
\[
                           R_j Z'=I_q .
\]
In fact the desired value on \(Z\) is \((Z'^*Z')^{-1/2}\) of norm at most \(e^{o(n)}\).
The combined list of \(q^3\) sites, denoted by \(J_1\), still has a fixed positive fraction of choices.
We may therefore impose (2) for the adjoint on \(J_1\) at every \(1\le d\le k+q^4\), dividing a sufficiently small new exceptional fraction among these dimensions.

For \(R(t)=\sum_{j=1}^q t_j R_j\) one has
\[
                    P(R(t),C_0)=\pm\left(\sum_j t_j\right)^q.          \tag{10}
\]
Indeed expand the first \(k\) rows using (9).
The remaining determinant is that of \([R(t)Y,-R(t)G C_0 N]\) up to sign.

**Column choices with disjoint supports.**
Let \(\mathcal A=\operatorname{ran}\pi_{J_1}\), and take an orthonormal frame \(V\) of
\[
             \mathcal L=\operatorname{ran}W\ \oplus\
                     G^*(\mathcal A\cap(\operatorname{ran}Y)^\perp).
\]
The sum is orthogonal.
The dimension is between one and \(k+q^4\), since \(G^*\) is injective on \((\operatorname{ran}Y)^\perp\).
Choose the first group of frame vectors to be \(W\).
Every vector of the second summand is sent by \(M^*\) into \(\mathcal A\), since \(M^*G^*=I-YY^*\).
The first summand has residual at most \(e^{-a_0 n}\).
Thus \(V\) qualifies for the adjoint assertion (2) at \(J_1\).

Choose \(q\) further disjoint bases for \(V_i^* B_j\) off \(J_1\) to give columns \(C_1,\ldots,C_q\) with
\[
                            V^* C_j=V^* C_0
\]
and coefficient sizes \(e^{O(an)}\).
For \(C(s)=\sum s_j C_j\), write \(\Delta=C(s)-(\sum s_j) C_0\).
Then \(W^*\Delta=0\) and for every \(t\)
\[
                         \operatorname{ran}(R(t)G\Delta)
                                      \subseteq\operatorname{ran}(R(t)Y).
\]
To verify the inclusion, if \(v^*R(t)Y=0\), then \(R(t)^*v\in\mathcal A\cap(\operatorname{ran}Y)^\perp\), so \(G^*R(t)^*v\) is perpendicular to the columns of \(\Delta\).
This proves the inclusion.
It permits adding the change in the bottom right of (8) by operations from the first \(k\) columns, even if those columns are dependent.
Therefore by (10),
\[
            P(R(t),C(s))=\pm\left(\sum t_j\right)^q
                                  \left(\sum s_j\right)^q .             \tag{11}
\]
This construction removes the projection onto the old bottom directions from the equations for the inverse columns.

<a id="conclusion"></a>
## A positive fraction of coefficients

The coefficient of \(t_1\cdots t_q s_1\cdots s_q\) in (11) has modulus \((q!)^2\).
Thus some monomial of (8) with one variable in each of the final \(2q\) lists has coefficient of modulus at least \(e^{-K a n}\) for a fixed \(K\).
All those sites are distinct.
We count with the initial \(C_0\) fixed.
The fraction of possible \(J_1\)'s is positive, and the fraction of subsequent lists conditional on each such \(J_1\) is bounded below uniformly by the finite set of dimension bounds in (2).
If necessary retain just one common dimension of \(\mathcal L\) on a positive fraction of the \(J_1\)'s.
If the final \(2q\) lists have total length \(m_0\), there are at least \(\lambda_0 n^{m_0}\) combined choices, and a fixed tuple of \(2q\) selected sites comes from at most \(C' n^{m_0-2q}\) such choices, accounting also for the boundedly many placements inside the lists.
This gives the required positive fraction of tuples.

Return to \(\det T\).
Its total degree is at most \(2q\), since each bottom row contributes at most one row variable and each last column at most one column variable.
No term using \(D\) reaches that degree.
Terms of this degree containing an entry of \(S\) contribute at most \(e^{-a_0 n+o(n)}\) to any coefficient, since \(k,q\) are fixed and \(\|G\|\le e^{o(n)}\).
All other top-degree coefficients are those of (8).
Choose \(a\) with \(K a<\min(a_0/2,a'/4)\).
The distinct-site test at degree \(2q\) and \(v_n=e^{-K an}/2\) now gives
\[
                     |\det T|\ge e^{-a'n/2}
\]
with probability tending to one.
It applies to the true reflected variables after all formal choices have been eliminated by coefficient extraction.
Since the dimension of \(T\) is fixed and its norm and the shear norms are at most \(e^{o(n)}\) outside a vanishing probability, the least singular value of \(\widehat M\) exceeds \(e^{-a'n}\) with probability tending to one.
This proves (6) in the remaining case.

## Current assessment

[Selected decision](#decision-restore-reviewed)

## Assessment history

### Decision restore-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T14:50 |
| status | open |
| reason | The candidate uses the span of inverse columns with output restricted to selected sites, and separate formal row and column variables only in coefficient extraction. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Restoration](#statement) | Conditional old-system hypotheses and probability conclusion in both rank regimes. |
| argument | [Signs](#signs) | Entire proof including the probability test for the original paired sampling. |
| support | [Sites](#linear) | Distinct bases and the order of the exceptional fractions. |
| support | [Old system](#reduction) | Schur reduction and the case of at least as many exceptional directions as channels. |
| support | [Top coefficient](#top) | Choice of three families of lists and preservation of the compressed determinant. |
| support | [Transfer](#conclusion) | Positive fraction of coefficients and return to actual row and column data. |
| dependency | [Joint spread](Yin_C_F0404_v1.md#statement) | The visibility property used here as an explicit deterministic hypothesis. |
| dependency | [Weighted laws](Yin_C_F0402_v1.md#statement) | Normalization and cutoff of entry differences. |
| dependency | [Two copies](Yin_C_F0402_v1.md#copies) | Independent thinning adapted here to a fixed higher degree. |
| dependency | [Meka, Nguyen and Vu](../audits/literature/MNV16/Yin_U001.md#matching-rank) | Theorem 1.6, journal PDF p. 3, at degrees \(q\) and \(2q\) after projection of the sign coefficients. |

### Decision restore-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T14:55 |
| status | proved |
| reason | The top coefficients can be tested on the reflected pairs themselves. The chosen adjoint frame makes the replacement of the columns leave the determinant unchanged. Independent inspection verifies both dimension ranges. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Restoration](#statement) | Conditional old-system hypotheses and probability conclusion in both rank regimes. |
| argument | [Signs](#signs) | Entire proof including the probability test for the original paired sampling. |
| support | [Sites](#linear) | Distinct bases and the order of the exceptional fractions. |
| support | [Old system](#reduction) | Schur reduction and the case of at least as many exceptional directions as channels. |
| support | [Top coefficient](#top) | Choice of three families of lists and preservation of the compressed determinant. |
| support | [Transfer](#conclusion) | Positive fraction of coefficients and return to actual row and column data. |
| dependency | [Joint spread](Yin_C_F0404_v1.md#statement) | The visibility property used here as an explicit deterministic hypothesis. |
| dependency | [Weighted laws](Yin_C_F0402_v1.md#statement) | Normalization and cutoff of entry differences. |
| dependency | [Two copies](Yin_C_F0402_v1.md#copies) | Independent thinning adapted here to a fixed higher degree. |
| dependency | [Meka, Nguyen and Vu](../audits/literature/MNV16/Yin_U001.md#matching-rank) | Theorem 1.6, journal PDF p. 3, at degrees \(q\) and \(2q\) after projection of the sign coefficients. |
| review | [Independent review](../audits/reviews/Yin_R_F0409_v1.md#finding) | The conditional result, including the sign test and the cases of zero or exactly q old directions. |

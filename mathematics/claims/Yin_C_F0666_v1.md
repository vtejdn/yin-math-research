---
author: Yin
---

# A joint determinant when the transpose relations hold up to different errors

<a id="statement"></a>
## Directions weighted by the transpose defects of the ordinary squares

For [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) use [the joint comparison](Yin_C_F0628_v1.md#statement) with (L-off), (D-trunc), arbitrary couplings, an injective \(Q(s)\), the affine numerator with its strict flag, output order \(m\), finite evaluation \(R=D_{\rm out}-C Q^\dagger B\) and Brown probability \(\mu\) with the normalized free channel trace and affiliated inverse.
Use the level, chart, sheet and compression conventions of [the transposed comparison](Yin_C_F0651_v1.md#statement).
Let \(D_a^0\) be the remaining square in the single diagonal type \(a\), of order \(N_a\), repeated \(m_a\) times, and \(Z\) the corresponding compression of the inverse of the changed completed matrix \(A_0\).
Assume the same ordinary singular estimates and the [logarithmic](Yin_C_F0632_v1.md#statement) and [fixed index](Yin_C_F0639_v1.md#statement) estimates on \(Z\), in the chosen bases.
Only these estimates, the [polynomial expansion](Yin_C_F0628_v1.md#polynomial) with its coefficient degree bounds, and the original determinant normalization are used below.

Partition the nonconstant types into orbits, each a singleton or a pair.
Use the linear involution \(\mathfrak t\) acting independently on each orbit, with the following possibilities on a tuple \(Y\).

* On an unconstrained singleton take the identity.
* On a self-paired singleton take \(Y_a\mapsto\tau_a Y_a^{\mathsf T}\), \(\tau_a\in\{1,-1\}\).
  Require even order for \(\tau_a=-1\).
* On a pair take \((Y_a,Y_c)\mapsto(Y_c^{\mathsf T},Y_a^{\mathsf T})\), requiring only equal orders of the two single squares.
  The multiplicities can differ.

Use \(Y^\pm=(Y\pm\mathfrak tY)/2\), with superscripts on tuples, and \(\|Y\|_o=\max_{a\in o}\|Y_a\|\) on orbit \(o\).
For each orbit take a measurable \(0\le\varepsilon_o\le1\), allowed to vary with size and sample but independent of the level.
For each constrained orbit assume
\[
             \|(D^0)^-\|_o\le L_n\varepsilon_o,\qquad
                    L_n\ge1,\qquad \log L_n=o(n).                    \tag{1}
\]
Use one \(L_n\) over levels, on the given paths almost surely off area tending to zero on every regular compact set, uniformly on the sheets.
The inequality at weight zero requires equality to the prescribed transpose.
The assumptions concern just the remaining diagonal squares.
No bound on the transpose defects of the extensions or of \(Z\) is needed.

Set \(\mathcal D(F)=\bigoplus_a I_{m_a}\otimes F_a\) and
\[
 K_j^\varepsilon(Z)=\max_F|\det(I+\mathcal D(F)Z)|,\quad
      \operatorname{rank}F_a\le j,\quad
       \|F^+\|_o\le1,\quad\|F^-\|_o\le\varepsilon_o .                  \tag{2}
\]
Ranks here are those of the full \(F_a\).
With \(M=\sum_a m_a>0\) and the fixed index \(d_0\) one may take \(b=2M(d_0-1)\).
Then there are real \(c_n\) common to all disks and sheets such that almost surely
\[
          \frac{\log|\det(R-z)|+\log K_b^\varepsilon(Z)}n-c_n
                               \longrightarrow m U_\mu(z) .          \tag{3}
\]
Use all finite local \(L^v\), \(v\ge1\), with maximum absolute error over sheets.
In particular \(\log K_b^\varepsilon=o(n)\) in area on bounded disks suffices for weak convergence, with the same almost sure or subsequence convention.
With no types use \(K=1\).
This gives a sufficient determinant test for approximate transpose relations.
It does not assert the smallness of this maximum.

The same conclusion holds if (2) is defined by a sum of an exactly constrained perturbation and an arbitrary perturbation of norm at most \(\varepsilon_o\) in each orbit, with the former of norm at most one.
In that formulation one may take rank at most \(2b\) for each of the two summands in each type.
We verify this variant at the end.

<a id="argument"></a>
<a id="reduction"></a>
## Reducing the rank with the weights in place

First we give the change to [rank reduction with transposed pairs](Yin_C_F0651_v1.md#cutoff).
With \(b_h(Z)=\inf_P s_h^\downarrow(P Z P^{-1})<H\), \(H\ge1\), and the same multiplicity similarities \(P\), one has
\[
              K_j^\varepsilon\le (12H)^{Mj}
                       K_{\min(j,\,2M(h-1))}^\varepsilon .             \tag{4}
\]
In fact write \(P Z P^{-1}=A+U V^*\), with \(\|A\|\le H\) and at most \(h-1\) columns in \(U,V\).
For \(|t|=1/(4H)\), use \(D=\mathcal D(tF)\), \(X=(I+D A)^{-1} D U\).
All \(\|F_a\|\le2\), so \(\|D A\|\le1/2\).
Use the spaces \(L_a\) spanned by the columns in the copies of type \(a\) of \(U-A X\).
For an unconstrained type project \(F_a\) on the right to \(L_a\).
On every other orbit write \(c\) for the partner of \(a\), allowing \(c=a\), and put
\[
      P_a=\pi_{L_a+\overline{F_c L_c}},\qquad
                          F'_a=P_c^{\mathsf T}F_aP_a .
\]
This construction uses the actual partner \(F_c\), without imposing equality on the two perturbations.
The new \(F'_a\) agrees on \(L_a\) since \(P_c^{\mathsf T}\) fixes \(F_a L_a\).
The construction commutes with the two projections to plus and minus **with the \(P_a\) held fixed**.
Consequently both bounds in (2) survive, and the ranks are at most \(\min(j,2M(h-1))\).
The same \(X\) solves \(X=\mathcal D(tF')(U-A X)\).
In the determinant factorization the factor \(\det(I+V^*X)\) is unchanged and the two other factors each have modulus in \([2^{-Mj},(3/2)^{Mj}]\).
This follows from the rank and norm bounds on \(DA\) and its replacement.
The polynomial on the original line has degree at most \(Mj\), so the reversed polynomial on the circle gives (4).

By [the dyadic sum of the logarithmic cutoff](Yin_C_F0632_v1.md#assembly) and the last use of \(h=d_0\) in the paired rank reduction, for any common \(r=o(n)\), \(r\ge b\),
\[
                 0\le\log K_r^\varepsilon-\log K_b^\varepsilon=o(n)    \tag{5}
\]
off vanishing area, uniformly in the weights.
Indeed the additional constant in (4) costs \(O(r+\log n)\) after halving, and the final reduction from order \(O(\log n)\) costs \(O((1+n/(\log n)^6)\log n)\).
We can take all the estimates with \(r\) a sublinear upper bound for the widths used on the retained sets of one fixed compact region.

At fixed rank, enlarging the positive weights by factors at most \(e^{o(n)}\) changes the log maximum by \(o(n)\).
For a common upper bound \(B\ge1\) for the factors, scale the entire tuple by \(B^{-1}\) and use again the reversed polynomial, of degree at most \(Mb\).
Zero weights can be kept zero throughout.
An orbit of weight one is equivalent up to a bounded factor at this rank to separate unconstrained types, since the total norms in (2) are at most two and any contraction meets both bounds.
In particular take weights \(L_n\varepsilon_o\) when they are at most \(1/n\) and discard the constraint entirely otherwise.
For discarded constraints the original weights were larger than \(1/(nL_n)\).
One global scale factor \(2nL_n\) suffices for both comparisons with the original ball, preserving the rank bound.
There are only finitely many resulting patterns.
It therefore suffices by (5) to work with this modified ball, denoting its retained weights by \(\delta_o\).
On constrained orbits
\[
                  \|(D^0)^-\|_o\le\delta_o\le 1/n .                   \tag{6}
\]
An unconstrained type always has zero minus component.

<a id="clip"></a>
## A comparison norm and the ordinary products

Use the [complementary minor identity](Yin_C_F0628_v1.md#polynomial)
\[
      P(Y)=\det(B_0+\kappa\mathcal D(Y)\iota^*)
            =\prod_a(\det Y_a)^{m_a}G(Y^{-1}),\qquad
                  P(D^0)=\det A_0,\qquad \deg G\le d=o(n).             \tag{7}
\]
The right expression holds on invertible tuples, with inversion componentwise.
The coefficients of \(G\) have level expression degree \(O(d)\).
Along increments of ranks \(r_a\) in each type both polynomials have degree at most \(\sum_a m_a r_a\).
Here \(B_0=A_0-\kappa\mathcal D(D^0)\iota^*\), and \(\iota,\kappa\) are the complementary input and output inclusions.
Let
\[
             B_\delta=\max\{|G(W)|:\ \|W^+\|_o\le1,\quad
                                         \|W^-\|_o\le\delta_o\}
\]
with only the first test on unconstrained types.
The variables \(W\) in this norm are arbitrary matrices independent of the array inputs, and there is no rank restriction.
The ball is fixed over levels even if the weights vary with the sample.
The exact constraints on the zero weights define a linear space with dense invertible locus, by the admissible orders, and that locus is preserved by inversion.
All other weights give interior in their variables.
Thus if \(B_\delta=0\), polynomial continuation and (7) would give \(P(D^0)=0\), since the zero-weight identities hold on those squares.
In particular the restricted coefficient vector is nonzero over the field at all sufficiently large sizes.
For this last assertion it suffices to take one regular chart with points satisfying (6) and \(\det A_0\ne0\).
The [algebraic norm estimate](Yin_C_F0506_v1.md#statement) yields
\[
                     n^{-1}\log B_\delta=b_n+o(1)                      \tag{8}
\]
for real scalars \(b_n\) common to the disks and sheets, in all the stated local powers.
Restriction here uses the space of polynomials modulo the kernel of this supremum seminorm.

Let \(\sigma_{aj}\) be the decreasing singular values of \(D_a^0\).
Write \(\Sigma\) for the product of \(\sigma_{aj}^{m_a}\) outside the last \(l_a\) indices of each type, with the [ordinary set-aside counts and tail estimates](Yin_C_F0627_v1.md#ordinary).
Thus \(l=\sum_a l_a=o(n)\).
Work on the retained sets of a fixed regular compact region where (6) holds and the ordinary logarithmic tails are uniform.
In particular the sum of any \(o(n)\) positive logarithms, and of any \(o(n)\) negative logarithms outside the last \(l_a\), is \(o(n)\).
All off-exception assertions below are almost sure there.

Choose \(T=T_n\to\infty\) sufficiently slowly so that
\[
                    T^4/n\to0,\qquad (d+l+1)\log T=o(n).
\]
Put \(S=(D^0)^+\) and \(E=(D^0)^-\).
Use the [singular bases respecting transposition](Yin_C_F0651_v1.md#coordinates) for the exact tuple \(S\).
One index may cover two alternating coordinates, or the two corresponding coordinates on a pair.
In those bases clip its singular values into \([T^{-1},T]\) by changing the nonnegative parameters and retaining the unit blocks.
Denote the new tuple by \(S_0\), and set \(Y_0=S_0+E\).
Then \(F_0=S_0-S\) has zero minus component and rank \(o(n)\) per type.
Uniformly on the retained sets,
\[
 \begin{split}
     &\|Y_0\|,\ \|Y_0^{-1}\|\le 2T,\qquad
       \sum_j\log^+s_j^\downarrow((F_0)_a)=o(n),\\
     &\sum_a m_a\log|\det (Y_0)_a|=\log\Sigma+o(n).                   \tag{9}
 \end{split}
\]
Here and below the tuple norm outside an orbit is the maximum over types.
The symbol \(F_0\) in (9) is local to this clipping argument and denotes no part of the original completion.

We give the tail details.
Each singular value changes by at most \(1/n\) between \(S\) and \(D^0\), by the singular value variational principle and (6).
The ordinary tail conditions imply uniform \(O(n)\) sums of positive logarithms and of negative logarithms on the retained indices.
Indeed, along any violation of such a bound a vanishing fraction of largest summands could be chosen with sum at least \(n\), contradicting the tail property.
Thus only \(o(n)\) singular values of \(S\) are below \(C/T\) or above \(T/C\) for any fixed \(C>1\), including the at most \(l\) set-aside indices.
The large clipped components of \(F_0\) have logarithmic cost \(o(n)\) by the positive tail, since each corresponding parameter is at most \(\sigma_{aj}+1/n\).
Outside the set-aside list, resetting the two tails costs \(o(n)\) in logarithms by both ordinary bounds.
For instance on the lower tail \(\sigma_{aj}\le 1/T+1/n\) the contribution of the replacement logarithm \(\log T\) is at most the original negative logarithm plus \(O(T/n)\).
On the upper tail use the positive logarithms in the same way.
On the unchanged range the error in a logarithm is \(O(T/n)\).
On the set-aside list the new logarithms cost at most \(O(l\log T)\).
Adding \(E\) back to \(S_0\) costs \(O(T/n)\) per logarithm and keeps the lower bound \(1/(2T)\) on singular values.
This proves (9).

We show, for a sufficiently large common \(r=o(n)\), \(r\ge b\), that
\[
      \log\max_{\substack{\operatorname{rank}F_a\le r\\
                    \|F^+\|_o\le1,\ \|F^-\|_o\le\delta_o}}
                |P(D^0+F)|=\log\Sigma+\log B_\delta+o(n).              \tag{10}
\]
The lower bound below needs rank at most the maximum rank in \(F_0\) plus \(O(d+1)\).
Take a uniform sublinear majorant of these quantities on the retained sets and also at least \(l+b+1\).
The reduction (5) permits this choice separately on each region.
The algebraic norm of the determinant in the last step uses only the fixed rank after (5).

<a id="upper"></a>
### Upper bound by moving the small singular values

Take any allowed \(F\).
Work now in compatible singular bases for \(S+F^+\).
For every parameter below \(2/T\), add \(4w/T\) times the unit block there with the same scalar \(w\) on the unit circle.
On all other indices add zero.
Call this perturbation \(wL\).
It has zero minus component, norm at most \(4/T\) and rank \(o(n)\), since \(\operatorname{rank} F_a^+\le2r\) and \(S\) has only \(o(n)\) singular values below \(2/T\).
The tuple
\[
                        Y=D^0+F+wL
\]
is invertible with \(\|Y^{-1}\|\le T\) for large \(n\), since the least singular value of the plus part is at least \(2/T\) and the remaining part has norm at most \(2/n\).

For every invertible tuple, \(\mathfrak t(Y^{-1})=(\mathfrak tY)^{-1}\).
The two-inverse difference identity therefore gives
\[
                   \|(Y^{-1})^-\|_o\le 2 T^2\delta_o .
\]
Thus \(Y^{-1}/(2T^2)\) belongs to the ball of (8).
Applying the reversed polynomial on this line yields \(|G(Y^{-1})|\le(2T^2)^d B_\delta\).
The factor has logarithm \(o(n)\), independently of how small the positive weights are.

Also \(Y-D^0\) has norm at most three and rank at most \(r'=o(n)\) per type, with \(r'\ge l\) after enlargement.
Use \(s_j^\downarrow(Y_a)\le 3+\sigma_{aj}\) on the first \(r'\) indices and \(s_j^\downarrow(Y_a)\le\sigma_{a,j-r'}\) thereafter by restriction to the kernel of the difference.
This gives \(\sum_a m_a\log|\det Y_a|\le\log\Sigma+o(n)\), since the initial positive logarithms cost \(o(n)\) and the later list misses only \(o(n)\) of the factors in \(\Sigma\).
Using (7) proves the upper bound uniformly on the circle.
The same bound at \(w=0\) follows by integrating the polynomial \(P(D^0+F+wL)\).
The extra change \(wL\) was only used for this upper estimate.

<a id="lower"></a>
### Lower bound by changing the inverse on a subspace

Let \(W_0=Y_0^{-1}\), take a maximizer \(W_*\) for \(B_\delta\) and write \(U=W_*-W_0\).
The inverse difference identity and (9) give
\[
                   \|U\|\le4T,\qquad
                   \|U^-\|_o\le (1+4T^2)\delta_o .
\]
Use diagonal masks with the same variables on both sides of each \(U_a\), one scalar per coordinate, repeated in the partner if present.
There are \(O(n)\) variables.
Writing \(U(x)\) for these masked matrices, \(G(W_0+U(x))\) has degree at most \(2d\) and value of modulus \(B_\delta\) at all ones.
Apply [the Boolean support inequality (6)](Yin_C_F0628_v1.md#lower) to obtain a mask on at most \(2d\) coordinates, giving a tuple \(U'\) with
\[
                   |G(W_0+U')|\ge e^{-o(n)} B_\delta .
\]
Both bounds for \(U\) are preserved, by the common real coordinate masks and their compatibility with transpose.
The rank of \(U'_a\) is at most \(2d\).

Choose \(\lambda\) on the circle of radius \(T^{-6}/1000\) so that
\[
                |G(W_0+\lambda U')|
                    \ge (T^{-6}/1000)^d e^{-o(n)}B_\delta .
\]
This follows from the same degree bound in the single variable \(\lambda\) by reversing that polynomial.
Put \(W=W_0+\lambda U'\), \(Y=W^{-1}\).
We have
\[
 \|\lambda Y_0 U'\|\le 8|\lambda|T^2<1/2,\qquad
          \|Y\|\le4T,\qquad F_1=Y-Y_0=-\lambda Y_0 U'Y .
\]
Here and below the tuple products are taken within each type.
Thus \(\operatorname{rank}(F_1)_a\le2d\) and \(\|F_1\|\le32|\lambda|T^3\).
Moreover
\[
                       \|F_1^-\|_o\le\delta_o .                       \tag{11}
\]
To see this on a constrained orbit, \(\|W^-\|_o\le5T^2\delta_o\) and hence \(\|Y^-\|_o\le80T^4\delta_o\).
Applying \(\mathfrak t\) to \(F_1\) reverses the order in the displayed product.
Use also the other identity \(F_1=-\lambda Y U'Y_0\) to compare in the same order.
For a negative singleton the three signs multiply to the original sign, so no additional scalar occurs.
Telescoping, and using \(\|Y_0^-\|_o\le\delta_o\), gives
\[
 \begin{split}
 \|F_1^-\|_o
 &\le|\lambda|\big(16T^2+8T^2(1+4T^2)+640T^6\big)\delta_o
 \le\delta_o .
 \end{split}
\]
This proves (11), including the exact case.

The determinant of \(I+\lambda Y_0 U'\) in any type has log modulus \(O(d)\) by the norm and rank bounds.
Thus (9) gives the same product estimate for \(Y\), and (7) yields
\[
                       |P(Y)|\ge\Sigma B_\delta e^{-o(n)} .           \tag{12}
\]
It remains to put \(F=Y-D^0=F_0+F_1\) in the prescribed ball.
The minus part already meets its bounds and has rank at most \(4d\) per type.
The plus part has rank at most \(\operatorname{rank}(F_0)_a+4d\) per type, and its positive singular logarithms sum to \(o(n)\).
Indeed its singular values are at most those of \((F_0)_a\) plus one, and (9) applies.
Use compatible singular coordinates for \(F^+\) with its unit blocks while keeping the rest of the matrix fixed.
Vary each nonzero parameter exceeding one on the unit circle, leaving the other parameters fixed.
The resulting increments, including the unchanged minus part, have ranks at most \(\operatorname{rank}(F_0)_a+8d\) per type and meet both norm tests.
By (7) the degree in any one of these scalar parameters is at most \(2M\), since its change has rank at most two on each type.
Applying the reversed polynomial successively bounds the value in (12) by the maximum on this product of circles times \(\prod_{s_i>1}s_i^{2M}\), where \(s_i\) are those singular parameters.
This factor is \(e^{o(n)}\), proving the lower bound in (10).

<a id="conclusion"></a>
## Passing to potentials

The maximum in (10) is \(|\det A_0|K_r^\delta(Z)\) by the determinant identity for rectangular factors.
By (5) and the fixed-rank weight comparison, (10) therefore holds with this expression using \(K_b^\varepsilon\) instead.
Now apply [the joint potential calculation](Yin_C_F0628_v1.md#joint) with (8) and the same ordinary products.
The polynomial degree bound \(O(n)\) in the level for the determinant norm there still applies on the ball (2), since it is a fixed compact set over the levels.
Its norm on the restrictions is nonzero over the field by the zero increment.
Thus the common additive constants use (8), and the [centered norm criterion](Yin_C_F0506_v1.md#limit) gives (3) and the asserted weak consequence.
All arguments allow the finitely many modified patterns to vary with the size, since both norms use the same fixed field and the estimates apply to the sequence of norms on the path.

Finally in (2) with rank \(b\), each of the two projections to plus and minus has rank at most \(2b\) per type.
This gives one inclusion into the variant in the statement.
Conversely a sum of the two indicated perturbations of ranks at most \(2b\) per type has total rank at most \(4b\) per type, plus norm at most two and minus norm at most \(\varepsilon_o\).
Scaling by one half and reversing the degree-\(4Mb\) polynomial costs \(2^{4Mb}\).
Use (5) to compare \(4b\) to \(b\), which proves the other bound in area on the logarithmic scale of (3).
The variant still uses a fixed compact set of perturbations over the levels, so the same centered norm argument gives (3) in the stated powers.

## Current assessment

[Selected decision](#decision-weighted-reviewed)

## Assessment history

### Decision weighted-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T20:41 |
| status | open |
| reason | Clipping the ordinary squares and changing their inverses on small spaces appears to retain the separate scales of transpose defects. Independent inspection of both norm comparisons and the rank reduction is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Weighted comparison](#statement) | Common test at fixed rank with an orbit-dependent error, including the variant with a sum of two perturbations. |
| argument | [Rank reduction](#argument) | Whole proof for arbitrary multiplicities, including the weight enlargement and passage to the local norms. |
| support | [Clipping the ordinary products](#clip) | Level-independent norm, regularization of both tails and (9). |
| support | [Upper bound](#upper) | Moving just the small singular values by a circle of constrained perturbations. |
| support | [Lower bound](#lower) | Sparse translated inverse test, inversion defect estimate (11) and restriction to contractions. |
| support | [Potential comparison](#conclusion) | Original determinant normalization and both choices of the perturbation ball. |
| support | [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Moore–Penrose convergence in the presence of singular samples. |
| dependency | [the joint comparison](Yin_C_F0628_v1.md#statement) | Normalization, flag, completed inverse and ordinary coordinates. |
| dependency | [the transposed comparison](Yin_C_F0651_v1.md#statement) | Orbit and compression conventions, including even order on alternating blocks. |
| dependency | [logarithmic](Yin_C_F0632_v1.md#statement) | Singular index estimates down to logarithmic rank. |
| dependency | [fixed index](Yin_C_F0639_v1.md#statement) | Fixed index and persistence under further compressions. |
| dependency | [complementary minor identity](Yin_C_F0628_v1.md#polynomial) | Degree estimates including the total number of complementary entries and ranks of changes. |
| dependency | [rank reduction with transposed pairs](Yin_C_F0651_v1.md#cutoff) | Rank reduction by interpolation of the small factor. |
| dependency | [the dyadic sum of the logarithmic cutoff](Yin_C_F0632_v1.md#assembly) | Summing the logarithmic errors above the fixed rank. |
| dependency | [algebraic norm estimate](Yin_C_F0506_v1.md#statement) | Norm on the weighted restrictions over all disks and sheets. |
| dependency | [ordinary set-aside counts and tail estimates](Yin_C_F0627_v1.md#ordinary) | Ordinary products and uniform tails outside the omitted singular axes. |
| dependency | [singular bases respecting transposition](Yin_C_F0651_v1.md#coordinates) | Compatible coordinates on pairs and the symmetric and alternating parts. |
| dependency | [the Boolean support inequality (6)](Yin_C_F0628_v1.md#lower) | Support reduction on the difference of two tuples of inverses. |
| dependency | [the joint potential calculation](Yin_C_F0628_v1.md#joint) | Additive constant and free diagonal contributions. |
| dependency | [centered norm criterion](Yin_C_F0506_v1.md#limit) | Passing from area to all the local powers and weak convergence. |

### Decision weighted-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T20:51 |
| status | proved |
| reason | The independent review verifies the projection at different weights, the shift of the small singular values, the translated inverse interpolation and the two formulations of the compact ball, including zero weights. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Weighted comparison](#statement) | Common test at fixed rank with an orbit-dependent error, including the variant with a sum of two perturbations. |
| argument | [Rank reduction](#argument) | Whole proof for arbitrary multiplicities, including the weight enlargement and passage to the local norms. |
| support | [Clipping the ordinary products](#clip) | Level-independent norm, regularization of both tails and (9). |
| support | [Upper bound](#upper) | Moving just the small singular values by a circle of constrained perturbations. |
| support | [Lower bound](#lower) | Sparse translated inverse test, inversion defect estimate (11) and restriction to contractions. |
| support | [Potential comparison](#conclusion) | Original determinant normalization and both choices of the perturbation ball. |
| support | [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Moore–Penrose convergence in the presence of singular samples. |
| dependency | [the joint comparison](Yin_C_F0628_v1.md#statement) | Normalization, flag, completed inverse and ordinary coordinates. |
| dependency | [the transposed comparison](Yin_C_F0651_v1.md#statement) | Orbit and compression conventions, including even order on alternating blocks. |
| dependency | [logarithmic](Yin_C_F0632_v1.md#statement) | Singular index estimates down to logarithmic rank. |
| dependency | [fixed index](Yin_C_F0639_v1.md#statement) | Fixed index and persistence under further compressions. |
| dependency | [complementary minor identity](Yin_C_F0628_v1.md#polynomial) | Degree estimates including the total number of complementary entries and ranks of changes. |
| dependency | [rank reduction with transposed pairs](Yin_C_F0651_v1.md#cutoff) | Rank reduction by interpolation of the small factor. |
| dependency | [the dyadic sum of the logarithmic cutoff](Yin_C_F0632_v1.md#assembly) | Summing the logarithmic errors above the fixed rank. |
| dependency | [algebraic norm estimate](Yin_C_F0506_v1.md#statement) | Norm on the weighted restrictions over all disks and sheets. |
| dependency | [ordinary set-aside counts and tail estimates](Yin_C_F0627_v1.md#ordinary) | Ordinary products and uniform tails outside the omitted singular axes. |
| dependency | [singular bases respecting transposition](Yin_C_F0651_v1.md#coordinates) | Compatible coordinates on pairs and the symmetric and alternating parts. |
| dependency | [the Boolean support inequality (6)](Yin_C_F0628_v1.md#lower) | Support reduction on the difference of two tuples of inverses. |
| dependency | [the joint potential calculation](Yin_C_F0628_v1.md#joint) | Additive constant and free diagonal contributions. |
| dependency | [centered norm criterion](Yin_C_F0506_v1.md#limit) | Passing from area to all the local powers and weak convergence. |
| review | [Independent review](../audits/reviews/Yin_R_F0670_v1.md#finding) | Independent review of the joint potential comparison with orbit-dependent transpose defects. |

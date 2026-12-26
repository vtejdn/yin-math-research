---
author: Yin
---

# Sparse tests in two real directions on one active color

<a id="statement"></a>
## A full sequence with a singular denominator

Use the [Hermitian arrays](Yin_C_F0592_v1.md#statement) with (L-off), (D-trunc) and arbitrary coupling across sizes.
For the [Moore–Penrose convention](../tasks/Yin_T_F0012_v4.md#axis-b-operators) take fixed compatible affine pencils of orders \(m,q\) in the two diagonal blocks, \(p=m+q\), and set
\[
           M_z=\begin{pmatrix}D-z&C\\ B&Q\end{pmatrix},
      \qquad R_n=D(W)-C(W)Q(W)^\dagger B(W).
\]
Assume that \(Q(s)\) is injective at the free standard semicirculars \(s\) and that \(M_z\) is [strictly expanding](Yin_C_F0424_v1.md#statement) at generic levels, with active noise and inequivalent to a constant tuple under separate input and output basis changes over \(\mathbb C(z)\).
These are the [single-block hypotheses](Yin_C_F0623_v1.md#statement).
Let \(\mu\) be the Brown probability of \(D(s)-C(s)Q(s)^{-1}B(s)\), with the affiliated inverse and normalized channel trace.

Fix any color with nonzero coefficient in \(M_z\).
Let \(\delta>0\).
There is a finite \(a_*>0\), depending only on \(m,q,\delta\), for which the following condition suffices.
At each large size use a deterministic set \(\mathcal E_n\) of at least \(\delta n^2\) strict upper positions of this color.
At each \(e=(i,j)\in\mathcal E_n\), \(i<j\), the law of the **normalized** entry admits two mixture components of mass at least \(a_*/n\) each.
That is, it dominates their sum with these weights.
In component \(r=1,2\), the entry has the form
\[
                         c+\omega_{er} T,\qquad T\in\mathbb R,
                     \qquad |\omega_{er}|=1 .
\]
The two directions are deterministic and may vary with the position and size.
The complex offset \(c\) can be random.
For some deterministic \(b_n\to\infty\), \(b_n=o(n)\), and \(q_n\ge0\), require
\[
 \left|\operatorname{Im}(\omega_{e1}\overline{\omega_{e2}})\right|
                       \ge e^{-b_n},\qquad
       \sup_{u\in\mathbb R}\Pr(|T-u|\le e^{-b_n}\mid c,r,e)\le q_n        \tag{1}
\]
almost surely within each component.
The two components may come from the same planar distribution by using different conditional coordinates.
The remaining mass is unrestricted within the array assumptions.
In particular no uniform density, moment above two, or lower bound on the share of the variance supplied by the two components is needed.

If \(\sum_n q_n<\infty\), almost surely on the full sequence
\[
                  \mu_{R_n}\ \Longrightarrow\ \mu                      \tag{2}
\]
with weights \(1/(mn)\) per eigenvalue counted with algebraic multiplicity.
If \(q_n\to0\), (2) holds in probability.
In both cases the mean probabilities converge weakly and the [centered potentials](Yin_C_F0592_v1.md#statement) converge in the indicated mode in every finite local \(L^v\), \(v\ge1\), and in every positive finite moment of each such disk norm.
No rate on the denominator nullity divided by \(n\) is needed.
There is an [example below](#example) with prescribed growing sublinear nullity.
The theorem gives no necessity of (1).

The [test using visibility](#visibility) and [sampling argument](#sample) isolate the probabilistic use of (1).
The test concerns formal derivatives of an inverse, with all dimensions frozen at their realized values.
It also gives a sufficient condition for other laws whenever the derivative bounds on the sampled positions can be justified.

<a id="argument"></a>
<a id="visibility"></a>
## Many large contractions for one large inverse entry

Use the [ordinary sites](Yin_C_F0502_v1.md#ordinary), with reserved interval \(A_{\rm res}\) and omission \(T_0\) in place of \(A,T\) there.
Write \(O_1=[n]\setminus(T_0\cup A_{\rm res})\).
Use the [square system (1)](Yin_C_F0624_v1.md#pencil) with independent Gaussian columns on every required coordinate range.
Write
\[
        L=\mathscr L_z,\qquad Z=L^{-1},\qquad
        \mathcal B=J_g^* Z J_f=P_X^* I^*G_z I P_Y,\qquad
        D_0=p+2q+2p q^2 .
\]
Here \(P,J\) are the denominator extraction and injection in \(M_z\), \(I\) inserts the \(p\) coordinates on \(O_1\) and \(G_z\) is the [middle inverse](Yin_C_F0621_v1.md#border).
Use common Gaussian lists independent of the original arrays, taking prefixes of appropriate widths for the three labels in that system.
At the actual labels, almost surely eventually both oblique projections have polynomial norm by the square-system estimate and summability.
Put \(A=\mathcal H_{j_*}\), the matrix of the chosen color \(j_*\) on the \(D_0\) physical channels.
Take the [two lifts in (12)](Yin_C_F0623_v1.md#active) so that
\[
                       w_*^{\mathsf T} A v\ne0 .
\]
The pairing can be taken to be a fixed nonzero constant.
In what follows take compact sets off finitely many levels as needed for the fixed observations and their estimates.

On the eventual tail where the coordinate spaces are nonempty, at each level of invertibility choose a row \(g\) of \(J_g^*\) and a column \(f\) of \(J_f\) attaining
\[
               H=|g Z f|=\max_{a,b}|\mathcal B_{ab}| .
\]
The physical parts of \(Z f\) and \(Z^{\mathsf T}g^{\mathsf T}\) at site \(i\) are \(x_i,y_i\), respectively.
They satisfy the two systems given after (2) of the square-system calculation, using transposes on the left.
In particular the middle components solve the equations with projected coordinate sources.
For every fixed sufficiently small \(\eta>0\), almost surely eventually at every retained level, for all rows \(\rho\),
\[
 \begin{split}
       |\rho x_j| &\ge H e^{-(\log n)^3}|\rho v|,\qquad
       |\rho y_i| \ge H e^{-(\log n)^3}|\rho w_*|                       \tag{3}
 \end{split}
\]
each outside at most \(\eta n\) sites, which may depend on the row, column and level.
In (3) the sites are taken in \(O_1\), charging those outside to the exception count.
Only \(H>0\) needs proof.

Here are the details of this use of [visibility (13)–(18)](Yin_C_F0623_v1.md#spread) and [its coordinate version](Yin_C_F0625_v1.md#oblique).
They avoid any assumption on the actual norms of the other components.
The physical channel images of the two kernels and the omitted axes give the spaces \(X,Y\) of that coordinate version.
The right middle vector \(c_0\) satisfies \(\|\pi_{X^\perp} c_0\|\ge H/n^{C}\), since \(P_X^* I^*\) kills \(X\) and has norm at most \(n^C\).
The transpose middle vector satisfies the conjugate bound on the other side.
Use [the trace construction (10)](Yin_C_F0623_v1.md#active) with the copies weighted by \(\rho\).
It gives \(f(0)\ge c' H^2 n^{-2C}|\rho v|^2\) for the squared tail of the final quotient in the notation of (15) there.
The term involving the first auxiliary component belongs to \(X\) and is killed by that projection.
The transpose uses the other kernel and the lift \(w_*\).

For clarity, the right sides here involve a coordinate on \(O_1\) and the masked Gaussian columns only.
Take a deterministic sublinear interval of width \(s_n\) dominating \(pq\dim\ker Q\) eventually almost surely, as in the [Gaussian source construction](Yin_C_F0623_v1.md#certificates), and include it initially in \(T_0\).
In the ordinary recurrence one can use the entire lists of \(s_n\) masked columns on each side.
The first range tests rows in \(A_{\rm res}\) on which all these sources vanish.
In the second range include the one coordinate site among the at most \(4l\) exceptions and use the simultaneous Gaussian estimate on the rows remaining after masking.
These are exactly the two modifications for the coordinate version.
Its argument uses only the column spans in the recurrence, so the use of shorter prefixes for the projections has no cost.
Consequently iteration from zero to the fixed upper endpoint of (15) loses at most \(e^{C'(\log n)^2}\).
If the first inequality of (3) fails on the indicated fraction with \(\rho v\ne0\), take a subset of size \(\lfloor\eta n/2\rfloor\) there after the omissions.
The vector estimate (18) on this fixed fraction gives an upper bound \(C'' n H^2 e^{-2(\log n)^3}|\rho v|^2\) for the squared tail at that endpoint.
Indeed the Gaussian columns on \(O_1\) come from independent additional colors on the initial omitted interval and the one source site is omitted too.
The vector test is uniform in the coefficients of the copies, the coordinate choice and the sites.
This contradicts the preceding lower bound.
The proof for the other side uses the conjugate columns and the same two ranges.
This proves (3).

Set \(Y_{ij}=y_i^{\mathsf T}A x_j\).
Taking \(\rho=(A v)^{\mathsf T}\) on the left solution and then \(\rho=y_i^{\mathsf T} A\) on the right, one obtains
\[
                 |Y_{ij}|\ge c_0 H^2 e^{-2(\log n)^3}                 \tag{4}
\]
off at most \(2\eta n^2\) ordered pairs.
The second row can vary with \(i\), since the second application allows a new set of exceptions for each row.
Take \(\eta<\delta/16\).

On a position within \(O_1\), in direction \(\omega_{er}\), the derivative of \(g Z f\) with all three labels fixed is the negative of
\[
                  D_{er}=\omega_{er}Y_{ij}
                              +\overline{\omega_{er}}Y_{ji}.            \tag{5}
\]
This follows from \(dZ=-Z(dL)Z\) and the physical change rule for the square system.
On every pair in (4), at least one of these two moduli is at least \(c_0 H^2 e^{-2(\log n)^3-b_n}\), by the determinant of their two coefficient rows.
Consequently a fixed positive fraction, at least \(1/4\), of the \(2|\mathcal E_n|\) possible tests satisfies this lower bound, even though no uniform bound on the auxiliary components has been used.

<a id="sample"></a>
## Sampling only a constant times the size

Use exactly \(a_*/n\) of each component on each position in \(\mathcal E_n\), leaving all the remaining probability in the residual law.
Take these labels independently from position to position.
This is a representation of the original product law at a size.
It can also be added to any coupling by sampling the extra data from the conditional laws given the respective entries.

For large enough \(a_*\), outside summable failures at least \(c_1 n\) of the actually selected tests have
\[
                        |D_{er}|>e^{-s_n'} H^2,\qquad
             s_n'=3(\log n)^3+2b_n,                                  \tag{6}
\]
whenever the population bound following (5) holds and \(H>0\).
The sampled assertion is simultaneous in all \(x_i,y_i,H\) with that population bound.
In particular it allows the correlations between the sample of labels and the inverse.

To get a fixed \(a_*\) use [the separated products on words](Yin_C_F0498_v1.md#words).
Start with independent draws with replacement from the uniform population of \(2|\mathcal E_n|\) tests including the two possible directions.
In blocks of length \(L_0\) use the two real polynomials
\[
           P=\sum_{\rm block}|D_{er}|^2,\qquad
           Q_0=e^{100} L_0 e^{-2s_n'}H^4 .
\]
They have degree at most four in \(h\le 4D_0 n+1\) real variables, counting complex coordinates by real and imaginary parts.
Each block entirely failing (6) is strong, meaning \(P\le e^{-100}Q_0,\ Q_0>0\).
A weak block fails the test \(Q_0\le e^{-100}P,\ P>0\).
At every parameter point as in the claim, a weak block must miss the whole stated population of large tests, since
\[
       c_0^2 e^{-4(\log n)^3-2b_n}
                >e^{200} L_0 e^{-2s_n'}
\]
eventually.
Thus its probability is at most \((3/4)^{L_0}\).

Take \(A_*=10\), a fixed integer \(M\) with \(\log M\ge4A_*+20\), and then \(L_0\) such that \((3/4)^{L_0}\le1/(2M)\).
For \(k=\lceil K n\rceil\) independent blocks the probability that some point with that weak bound makes all \(k\) strong is below \(e^{-A_* k}\), if \(K\) is a sufficiently large fixed constant.
Indeed the cited proof applies to this finite uniform population of blocks.
If the probability were at least \(e^{-A_* k}\), take \(M\) copies per block.
For each index word use a witnessing point on its chosen copies and require all unused copies to fail weak membership there.
The expected count of such words is at least \(M^k e^{-A_* k}(1-1/(2M))^{k(M-1)}\).
Witnesses can be chosen in advance for every possible word of blocks since that population is finite.
Some table therefore permits \(\lceil e^k\rceil\) words separated by distance \(k/4\) by excluding at most \(2^k M^{k/4}\) words at each step.
For each word multiply \(Q_0\) at chosen copies and \(P\) at the others.
In the matrix of evaluations on those witnesses the diagonal entries are nonzero and the off-diagonal entries in each row are at most \(e^{-25k}\) times its diagonal modulus.
This follows by interchanging a strong and a nonweak test at each differing letter.
The matrix has full rank by the largest coordinate argument.
Its log rank, however, is at most
\[
                h\big(1+\log(1+4kM/h)\big)<k/2
\]
by counting monomials, for \(K\) sufficiently large depending only on \(D_0,M\).
This gives the assertion.

On \(2k\) blocks use a union bound over the at most \(2^{2k}\) choices of \(k\) blocks.
Except with exponentially small failure, every allowed point has at least \(k\) individual successes among the \(2kL_0\) draws.
Condition these draws on distinct **positions**, ignoring their direction labels for this conditioning.
The conditioning event has probability bounded below by a positive constant depending on \(K,L_0,\delta\), by multiplying the successive available fractions since there are at least \(\delta n^2\) positions.
Thus the conclusion holds for this sample without replacement, with independent uniform directions in the two-element lists.

Take \(a_*\) large enough that the expected number of actual selected positions is at least \(4kL_0\) for large \(n\), using \(2a_*|\mathcal E_n|/n\).
The lower tail below \(2kL_0\) is exponentially small by the binomial bound.
Given the count, the selected positions are uniform without replacement with uniform independent directions.
Use the first \(2kL_0\) in random order.
Having the successes there is sufficient for the whole sample, proving (6) with a fixed positive \(c_1\).
We can choose \(a_*\) using only \(m,q,\delta\).

<a id="derivative"></a>
## Conditional derivatives with all dimensions frozen

For a polynomial \(p(t)\) of bounded degree \(d\) with values in any finite-dimensional complex normed space, outside at most \(d(d+1)\) intervals of radius \(e^{-b_n}\) on the real axis,
\[
                 \|p'(t)\|\le d(d+1)e^{b_n}\|p(t)\| .                 \tag{7}
\]
For a scalar polynomial use the real parts of its complex roots as interval centers and the logarithmic derivative formula.
A constant, including zero, needs no intervals.
For the general case work on the span of the \(d+1\) coefficients.
Use a basis in its closed unit ball of greatest absolute volume, so each coordinate functional has norm at most one by replacement.
This is the [Auerbach basis construction recalled by Weber and Wojciechowski](../audits/literature/WW17/Yin_U001.md#ww17-u001), cited here for attribution.
Apply the scalar estimate in those coordinates and sum.
The excluded probability bound from (1) holds for every fixed polynomial.
Test the Borel inequality (7) itself when integrating conditional probabilities.

For one selected position with direction \(\omega_{er}\), condition on its offset, label, all the other entries and all the independent Gaussian lists, leaving only \(T\) in (1).
Test only positions with both sites in \(O_1\).
Membership in this set and the entire set \(O_1\) for such positions are determined before that entry, since the initial interval is deterministic and the omissions use only diagonals and edges touching it.
Consider the three dimension labels of the square system as functions of this one real variable.
They are constant except on a set of bounded cardinality.
Indeed \(\dim\ker Q\) is given by the rank of \(Q\), and the other two dimensions are rank differences
\[
             \operatorname{rank}\binom{U}{I^*\mathcal D}
                                   -\operatorname{rank} U ,
               \qquad U=Q_b,\ Q_b^*
\]
for the copies and channel map of that system.
Each matrix is affine in the variable, with a derivative of bounded rank.
A minor of largest attainable rank which is nonzero somewhere is a nonzero polynomial of bounded degree by expansion in those changing columns, since terms using more columns than the derivative rank vanish.
Outside its zero set the rank is constant.
Use the empty minor for rank zero.
Thus the conditional probability of an exceptional value is at most \(C q_n\) by (1).

At the generic labels the entire square system uses fixed additional slots.
At a fixed level \(z\), test (7) on
\[
                   p_0=\det L,\qquad
                   p_1=J_g^*\operatorname{adj} L\,J_f ,
\]
using maximum entry norm for \(p_1\).
Their degrees are at most \(2D_0\), since the letter change has rank at most \(2D_0\).
The matrices can be formed with the indicated labels even at variable values where the corresponding projections lose rank.
No conditioning on those ranks enters (7).
Use full Gaussian lists up to the largest possible dimensions, before restricting to the initial \(s_n\) projection columns for the visibility proof when those suffice.
At a point where the labels are generic and \(p_0\ne0\), differentiating the quotient \(p_1/p_0\) therefore gives, off conditional failure at most \(C q_n\),
\[
                         |D_{er}|\le C e^{b_n} H .                     \tag{8}
\]
This covers every maximizing entry because \(\|p_1\|_{\max}=|p_0|H\).
In integrating these estimates ignore singular levels of the actual square system, which form a finite set for each sample almost surely.
Equivalently record a failure only where the actual matrix is invertible.
This avoids any premise about conditional probabilities at a fixed spectral atom.
The derivative formula is the formal one with the three integers fixed.
The calculation takes no derivative of a variable-rank Moore–Penrose map.

<a id="assembly"></a>
## Consequences on disks

Positions outside \(O_1\) need some care when the tests are sparse.
Extend the physical vectors \(x_i,y_i\) by **zero** off \(O_1\) before the application of (4)–(6), as allowed by (3).
Thus (6) uses only tested positions with both sites in \(O_1\), without a bound on the number of selected positions touching the omissions.

The expected number of exceptions to the derivative test at any fixed level, including the dimension exceptions, is at most \(C n q_n\).
Indeed each potential test is sampled with probability \(a_*/n\), and we use the conditional bound for the failures on the indicated positions.
Integrating on any bounded disk and dividing by \(n\) gives a nonnegative random variable of mean at most \(C' q_n\).
It tends to zero almost surely under summability and in probability under \(q_n\to0\).
This also bounds, up to \(1/c_1\), the area where at least \(c_1 n\) actual tests fail.
Thus (6) and (8) hold together at some test at each retained level with \(H>0\), outside vanishing area in the stated modes.
It follows that
\[
                \log^+ H\le s_n'+b_n+O(1)=o(n) .
\]

By compression, \(\pi_{X^\perp}G_z|_{Y^\perp}\) has norm at most \(pnH\).
Use the [fixed cutoff (23)](Yin_C_F0625_v1.md#statement) with the final enlargements there, including \(P^*\ker Q\) and \(J\ker Q^*\) on the indicated sides.
The final spaces can include the present \(X,Y\), since these are the coordinate spaces used in that cutoff and further enlargement only decreases singular values.
The first \(2D_0\) positive singular logarithms after division by \(n\) therefore vanish in area measure.
The [full comparison (3)](Yin_C_F0621_v1.md#statement) and [the cutoff argument](Yin_C_F0625_v1.md#last) yield (2).
For clarity, convergence in area to zero for the first terms suffices for their local \(L^1\) convergence by the [centered bounds and fixed exponent argument](Yin_C_F0506_v1.md#limit) applied to their compressed inverse minors.
The remaining terms are handled by (23) and the logarithmic cutoff.
The [centered kernel and Laplacian argument](Yin_C_F0510_v1.md#centering) gives the claimed weak convergence.
Use countably many compact sets exhausting the plane away from the finite exclusions.
In the probability case take any subsequence and choose a further subsequence on which the integrated failures tend to zero almost surely on integer disks.
Such a further subsequence exists by the mean estimates.
The limiting spectral probability concerns only the original arrays.
Finally, the bounded continuous tests give the mean limits, and the centered kernel argument gives the potential convergence and the deterministic disk norm bounds for all positive moments.

<a id="example"></a>
## A product with a prescribed missing block

Take \(D=0,\ C=W_2,\ B=W_3,\ Q=c+W_1\) for \(c=0\) or \(3\).
The numerator has noise coefficients \(E_{12},E_{21},E_{22}\).
At a nonzero level the drift adds the first direction on the first input line, and the two outputs already span on every vector with second coordinate nonzero.
Thus the numerator is strictly expanding.
A two-sided equivalence fixing the three noise matrices is a reciprocal scalar change by testing the two columns and the two rows.
It cannot remove the varying drift.
The free denominator has an unbounded affiliated inverse for \(c=0\) and a bounded inverse for \(c=3\) by the semicircle law.

For any integers \(0\le k_n\le n\) with \(k_n=o(n)\) take the first \(k_n\) normalized diagonal entries of \(W_1\) equal to \(-c\), the others zero.
At pairs meeting those sites use \(\pm n^2\) with probability \(1/(2n^5)\) each and zero otherwise, independently.
Each second absolute moment is \(1/n\), the total contribution to (L-off) is \(O(k_n/n)\), and a union bound gives summable probability of any nonzero exceptional edge.
In the remaining block take independent centered real uniforms of variance \(1/n\) on the strict upper positions.
It is almost surely invertible after adding \(c\) for all sufficiently large sizes.
Indeed for \(c=3\) use the zero specialization and for \(c=0\) the matrix with all off-diagonal entries equal to one, invertible in every order at least two.
The determinant polynomial therefore has a null set of zeros under the continuous law.
Thus \(\dim\ker Q=k_n\) eventually almost surely even for a prescribed unbounded sequence.

Use independent fair signs divided by \(\sqrt n\) in \(W_3\) and as the residual law for \(W_2\), with zero diagonals.
In \(W_2\) give each of the real and imaginary directions mass \(a_*/n\) for large sizes, with zero offset and uniform real coordinate on \(n^3\) equally spaced centered points rescaled to variance \(1/n\).
Use \(\delta=1/4\) and all strict upper positions.
The spacings are of order \(n^{-7/2}\), so (1) holds with \(b_n=5\log n,\ q_n=n^{-3}\) for large \(n\).
Use independence throughout and any admissible inputs at the finitely many remaining sizes.
The strict upper bounds of order \(1/\sqrt n\) on these two colors give (L-off), and all three colors satisfy (D-trunc).
Thus (2) applies to \(-W_2(c+W_1)^\dagger W_3\) on the actual singular samples.
Neither of the two testing components needs to be atomless.

## Current assessment

[Selected decision](#decision-sparse-reviewed)

## Assessment history

### Decision sparse-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T15:59 |
| status | open |
| reason | The two-direction comparison and its application to singular products await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Full sequence](#statement) | Almost sure convergence under summability, convergence in probability under decay, mean probabilities and centered potentials. |
| argument | [Large contractions](#argument) | Uniform observation, a linear number of sparse tests and conditional derivatives at generic dimension labels. |
| support | [Sampling](#sample) | Simultaneity for all contractions with the stated population bound at a fixed sampling constant. |
| support | [Product example](#example) | Prescribed sublinear nullities in the bounded and unbounded free inverse tiers with discrete two-direction tests. |
| dependency | [centered potentials](Yin_C_F0592_v1.md#statement) | Input array hypotheses and centering convention. |
| support | [Moore–Penrose convention](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Nonnormal rational expressions on singular samples. |
| dependency | [strictly expanding](Yin_C_F0424_v1.md#statement) | Strict expansion of the numerator at regular levels. |
| dependency | [single-block hypotheses](Yin_C_F0623_v1.md#statement) | Denominator, nonconstant block and logarithmic cutoff hypotheses. |
| dependency | [ordinary sites](Yin_C_F0502_v1.md#ordinary) | Choice of sites and two ordinary ranges before the tested edges. |
| dependency | [square system (1)](Yin_C_F0624_v1.md#pencil) | The three labels, fixed additional slots, derivative directions, projection bound and lifted sources. |
| dependency | [middle inverse](Yin_C_F0621_v1.md#border) | Middle inverse, extraction and injection. |
| dependency | [the trace construction (10)](Yin_C_F0623_v1.md#active) | Detectable middle coordinates on both sides and pairing (12). |
| dependency | [visibility (13)–(18)](Yin_C_F0623_v1.md#spread) | Uniform lower and upper visibility tests for the final quotient with free auxiliary columns. |
| dependency | [its coordinate version](Yin_C_F0625_v1.md#oblique) | Coordinate sources and masked Gaussian columns on one site complement. |
| dependency | [Gaussian source construction](Yin_C_F0623_v1.md#certificates) | Schedule dominating the two kernel image dimensions. |
| dependency | [the separated products on words](Yin_C_F0498_v1.md#words) | Sampling word argument and separated products, with the fixed sampling ratio checked here. |
| dependency | [fixed cutoff (23)](Yin_C_F0625_v1.md#statement) | Only a fixed number of leading terms after enlargement. |
| dependency | [full comparison (3)](Yin_C_F0621_v1.md#statement) | Use of the projected singular logarithms in the full determinant. |
| dependency | [the cutoff argument](Yin_C_F0625_v1.md#last) | Tail, final projections and centered comparison. |
| dependency | [centered bounds and fixed exponent argument](Yin_C_F0506_v1.md#limit) | From convergence in area to convergence of the local norm for normalized inverse logarithms. |
| dependency | [centered kernel and Laplacian argument](Yin_C_F0510_v1.md#centering) | Weak convergence and bounded centered kernels in every finite local power. |

### Decision sparse-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T16:22 |
| status | proved |
| reason | The frozen-label derivative bound intersects the sampled tests uniformly in the inverse, and the isolated review verified both probability regimes and the example with prescribed nullity. The attribution raised in the review is supplied by the opening paragraph of WW17, arXiv v2. The elementary replacement argument is unchanged. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Full sequence](#statement) | Almost sure convergence under summability, convergence in probability under decay, mean probabilities and centered potentials. |
| argument | [Large contractions](#argument) | Uniform observation, a linear number of sparse tests and conditional derivatives at generic dimension labels. |
| support | [Sampling](#sample) | Simultaneity for all contractions with the stated population bound at a fixed sampling constant. |
| support | [Product example](#example) | Prescribed sublinear nullities in the bounded and unbounded free inverse tiers with discrete two-direction tests. |
| dependency | [centered potentials](Yin_C_F0592_v1.md#statement) | Input array hypotheses and centering convention. |
| support | [Moore–Penrose convention](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Nonnormal rational expressions on singular samples. |
| dependency | [strictly expanding](Yin_C_F0424_v1.md#statement) | Strict expansion of the numerator at regular levels. |
| dependency | [single-block hypotheses](Yin_C_F0623_v1.md#statement) | Denominator, nonconstant block and logarithmic cutoff hypotheses. |
| dependency | [ordinary sites](Yin_C_F0502_v1.md#ordinary) | Choice of sites and two ordinary ranges before the tested edges. |
| dependency | [square system (1)](Yin_C_F0624_v1.md#pencil) | The three labels, fixed additional slots, derivative directions, projection bound and lifted sources. |
| dependency | [middle inverse](Yin_C_F0621_v1.md#border) | Middle inverse, extraction and injection. |
| dependency | [the trace construction (10)](Yin_C_F0623_v1.md#active) | Detectable middle coordinates on both sides and pairing (12). |
| dependency | [visibility (13)–(18)](Yin_C_F0623_v1.md#spread) | Uniform lower and upper visibility tests for the final quotient with free auxiliary columns. |
| dependency | [its coordinate version](Yin_C_F0625_v1.md#oblique) | Coordinate sources and masked Gaussian columns on one site complement. |
| dependency | [Gaussian source construction](Yin_C_F0623_v1.md#certificates) | Schedule dominating the two kernel image dimensions. |
| dependency | [the separated products on words](Yin_C_F0498_v1.md#words) | Sampling word argument and separated products, with the fixed sampling ratio checked here. |
| dependency | [fixed cutoff (23)](Yin_C_F0625_v1.md#statement) | Only a fixed number of leading terms after enlargement. |
| dependency | [full comparison (3)](Yin_C_F0621_v1.md#statement) | Use of the projected singular logarithms in the full determinant. |
| dependency | [the cutoff argument](Yin_C_F0625_v1.md#last) | Tail, final projections and centered comparison. |
| dependency | [centered bounds and fixed exponent argument](Yin_C_F0506_v1.md#limit) | From convergence in area to convergence of the local norm for normalized inverse logarithms. |
| support | [WW17, arXiv v2, Section 1](../audits/literature/WW17/Yin_U001.md#ww17-u001) | Attribution only for the maximum-volume Auerbach basis construction proved locally in (7). |
| dependency | [centered kernel and Laplacian argument](Yin_C_F0510_v1.md#centering) | Weak convergence and bounded centered kernels in every finite local power. |
| review | [Independent review](../audits/reviews/Yin_R_F0633_v1.md#finding) | Independent review of the sparse two-direction comparison in probability and almost surely, including its singular products. |

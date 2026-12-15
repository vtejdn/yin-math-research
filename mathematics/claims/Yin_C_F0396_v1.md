---
author: Yin
---

# Small intervals for linear combinations of inverse Wigner blocks

<a id="statement"></a>
## A single draw on a periodic set of sites

Use the [fixed independent Hermitian Wigner laws](Yin_C_F0385_v16.md#statement).
Take \(m\) ordered sites, \(m/N\longrightarrow1\), on which the colors \(W_j\) have the original normalization \(N^{-1/2}\).
Let
\[
              L=D\otimes I_m+\sum_j A_j\otimes W_j
\]
have fixed \(q\)-square complex coefficients.
Assume \(D,A_j\) together have full image and strictly expand every proper nonzero complex subspace, and that some \(A_j\ne0\).
This includes nonconstant scalar pencils.
On invertible samples write \(G_L=L^{-1}\).
Here and below the transpose and adjoint of a system act on the entire matrix.

Fix a constant \(C_*>0\).
There is a sufficiently small \(\alpha>0\) depending only on the pencil, laws and \(C_*\).
Use a subspace \(\mathcal U\subset\mathbb C^m\) of bounded dimension, independent of the old matrices, supported on at most \(\alpha m\) sites in total.
The vectors in it need not be bounded.
Let \(I\) be one residue class modulo a fixed positive integer, with any deterministic change on \(o(m)\) sites allowed.
On invertible samples define
\[
 \mathcal V=\operatorname{span}_{\mathbb C}\{
         \pi_I G^\sigma_{ab} u:\ u\in\mathcal U,\ 1\le a,b\le q,\quad
      G^\sigma\in\{G_L,G_L^*,\overline{G_L},G_L^{\mathsf T}\}\},
\]
using the \(m\)-square channel blocks and restriction \(\pi_I\) to the chosen sites.

Let \(x_i,\ i\in I\), be independent copies of any fixed real vector in \(\mathbb R^l\) with finite second moment and positive definite covariance, independent of the old data and \(\mathcal U\).
For \(P,D_0>0\) there are \(\rho,\eta>0\) such that the following implication holds outside probability \(O(m^{-D_0})\) over the old data and \(\mathcal U\).
Use these three hypotheses on the old data.

* \(L\) is invertible.
* After removal of at most \(\alpha m\) output sites, the row restrictions of all \(W_j\) and all raw diagonal matrices \(\sqrt N\operatorname{diag}(W_j)\) have norm at most \(C_*/\alpha\).
* At most \(\eta m/\log m\) singular values of \(L\) lie below \(m^{-\rho}\).

Then every nonzero real matrix \(Z=(Z_{i\nu})_{i\in I,\,1\le\nu\le l}\) with each column in \(\mathcal V\) satisfies
\[
    \sup_{u\in\mathbb R}\mathbb P_x
         \left\{\left|\sum_{i\in I}\langle Z_i,x_i\rangle-u\right|
                    \le m^{-P-2}\|Z\|_{\rm HS}\right\}
          \le m^{-P}.                                                     \tag{1}
\]
Here \(\mathbb P_x\) means probability only in the fresh draw, with the coefficients fixed.
The implication is simultaneous over all choices of the coefficients on that old sample and source space.
There is no assertion of uniformity over source spaces selected using the old edges.
The same result holds for a difference of two independent fresh draws by taking its law for the given vector law.

<a id="proof"></a>
## Representing a scalar output

We use the [polynomial frequency estimate](Yin_C_F0395_v1.md#statement) on a single enlarged system \(M\).
We first construct a fixed row \(c\) and a subspace \(\mathcal H=\mathbb C^a\otimes\mathcal U\), where \(a\) is the enlarged channel count.
Each \(Z_{\cdot\nu}\) will have the form
\[
        \pi_I(c\otimes I_m)y_\nu,\qquad M y_\nu\in\mathcal H .             \tag{2}
\]
The shift of the enlarged system depends only on the diagonals.
Each strict-upper edge is expressed in real coordinates of its actual supporting line or plane, in a fixed orthonormal basis of that support.
All active colors have positive covariance there.
Ignore the inactive colors.

Use the following equivalence of symbols in the same formal variables.
The maps \(D',A_j'\) of one symbol have the form \(T D S^{-1},T A_j S^{-1}\) for fixed invertible \(T,S\) in terms of the other.
Equivalent symbols contribute the same channel span of inverse blocks applied to \(\mathcal U\).
For a representative \(F\), take \(q\) copies of its equation and observe the sum of coordinate \(b\) from copy \(b\), for \(1\le b\le q\).
With arbitrary input columns in \(\mathcal U\) this realizes every scalar combination of its inverse blocks.
The row \(c\) sums the observations from all the representatives.

If a color is planar or supported on a line other than the real and imaginary axes, keep two separate families.
The first consists of \(L,L^*\) expressed in \(W\), the second of \(\bar L,L^{\mathsf T}\) expressed in \(\bar W\).
Use one representative per equivalence class **within** each family.

If every active color is axial, set \(\epsilon_j=1\) on the real and \(-1\) on the imaginary axis.
Write \(W_j=X_j+\delta H_j\) with \(\delta=N^{-1/2}\) and \(H_j\) the independent raw diagonal for an imaginary-axis color and zero otherwise.
Then \(\bar W_j=\epsilon_j(X_j-\delta H_j)\) exactly, retaining each real-axis diagonal in \(X_j\).
Use \(L,L^*\) as symbols at \(X+\delta H\), and the two reflected symbols with \(\epsilon_j\) absorbed in their coefficients at \(X-\delta H\).
Now group classes across both signs.
If all the \(H_j\) vanish, use just one equation per copy of each representative.
Otherwise a class occurring only at one sign keeps that sign.
For a class occurring at both signs write its representative \(F=D_F+\sum_j B_{Fj}x_j\), \(F_\pm=F(X\pm\delta H)\), and \(K_F=\sum_j B_{Fj}\otimes H_j\).
Use for each copy the equation with matrix
\[
                  \begin{pmatrix}F_+&-2K_F\\0&F_-\end{pmatrix}.           \tag{3}
\]
Observe only the first state in this pair.
Indeed if \(F_\pm y_\pm=u_\pm\), (3) takes
\((y_++y_-,\delta y_-)\) to \((u_++u_-,\delta u_-)\).
This proves (2) with fixed observation and a system affine in the true strict uppers.
The off-diagonal channel of (3) contains the **raw** diagonal, so its effect survives the limit.

All individual symbols used here strictly expand and have trivial joint noise kernel.
The same is true of their adjoints, by the [dual dimension argument](Yin_C_F0385_v12.md#low), with the scalar case immediate.
Consequently the coefficient families of the upper and lower orientations of \(M\) each separately have trivial joint kernel.
The matrices in those orientations are block diagonal even in (3).

<a id="spread"></a>
## Spread of the states and low singular counts

We verify (2) of the [frequency estimate](Yin_C_F0395_v1.md#statement) for every unit state with \(My\in\mathcal H\), using the row hypothesis.
For a fixed unit input supported on at most \(\alpha m\) sites \(T\), on each row outside \(T\) the cross sum uses independent true edge vectors, disjoint for different rows.
The shift is sitewise and contributes zero there.
The expected squared norm on each such row is between \(c_0/m\) and \(C_0/m\) by the two separate noise kernel bounds.
Uniformly over these inputs the row has norm at least \(c_1/\sqrt m\) with probability at least \(c_1>0\).
Here is a direct justification at only two moments.
For the difference of two independent rows and after multiplication by \(\sqrt m\), replace each difference vector by zero outside a large fixed ball.
The conditional signs are symmetric, and the truncated independent sum has second moment bounded below and fourth moment bounded above uniformly by independence and the unit squared coefficient sum up to fixed factors.
The second-moment lower bound on the retained covariance holds for all sufficiently large cuts.
To avoid any dependence on the fourth moment as the cut changes, first expose which differences are retained and all discarded values.
With fixed positive probability the retained coefficient weight has a fixed positive floor, by expectation and bounded total weight.
On these indicators the conditional truncated sum is symmetric with those same moment bounds for that fixed cut.
The second and fourth moments give a positive probability of fixed norm, and symmetry preserves at least half that probability after adding the specified discarded values.
This gives the assertion about a single row by the triangle inequality.

Thus for each such fixed vector the full output has a fixed positive norm outside any additional \(3\alpha m\) sites except with probability \(O(e^{-c_2 m})\), using the binomial lower tail and small enough \(\alpha\).
The row hypothesis gives norm \(O(C_*/\alpha+1)\) for the retained rows of \(M\).
A mesh of sufficiently small constant times \(\alpha\) for the sparse unit vectors, including all their supports, costs \(\exp(O(\alpha\log(1/\alpha))m)\).
Take \(\alpha\) small enough to pay for it.
On the row hypothesis this excludes a unit solution of (2) within a sufficiently small fixed distance of such sparse vectors.
Indeed delete both the high rows and the support of \(\mathcal U\) when comparing to the mesh.
Normalizing a restriction of a unit vector to the sites carrying nearly all its mass changes it by at most twice the norm of the omitted part.
This proves the spread condition with some fixed \(\gamma>0\), independently of the period, \(P,D_0\) and the dimension bound on \(\mathcal U\).

Apply the frequency estimate with \(B=P+4\), with a sufficiently large probability exponent and with positive fractions \(b(t)\) as verified below.
For its cutoff \(\lambda=m^{-\epsilon}\) take \(\rho=\epsilon/5\).
The diagonal blocks of \(M\) have inverses of norm \(O(m^\rho)\) up to \(O(\eta m/\log m)\) ranks by the third hypothesis and equivalence to one of the four actual matrices.
At most \(\eta m/\log m\) entries of each raw \(H_j\) exceed \(m^\rho\) in absolute value outside failure \(O(m^{-D_0})\), by the finite variance and the binomial bound.
The inverse of (3) has upper right entry \(2F_+^{-1}K_F F_-^{-1}\).
Expanding differences one factor at a time therefore gives \(M^{-1}\) norm \(O(m^{3\rho})\) up to \(O(\eta m/\log m)\) ranks.
Since \(3\rho<\epsilon\), choosing the original \(\eta\) sufficiently small gives the first test of the frequency estimate.

<a id="visibility"></a>
## The input directions of the truncated inverse

Use the [ordered tracial model](Yin_C_F0385_v5.md#argument) for \(W,\bar W\) with independent uniform slow time and periodic labels at each vertex.
Write \(s,\tilde s\) for the two semicircular tuples, \(p\) for slow time in \([0,t]\) and \(e\) for the selected periodic label.
The parameter \(t\in(0,1)\) is a reciprocal integer.
In the axial case use just \(s\), free from the joint commutative algebra of the two labels and the raw \(H_j\), with the labels and raw diagonal laws mutually independent.
The free systems are obtained by the substitutions just described, using \(\delta=0\) in (3) but retaining \(K_F\).
Each individual denominator has an affiliated inverse by [strict expansion and the free-field theorem](Yin_C_F0385_v15.md#argument).
This also gives the inverse of the triangular free system.
Denote the inverse of the entire limiting system by \(\mathcal G\), and the upper orientation matrices of \(M\) in real entry coordinates by \(A^+_{j\nu}\).

We claim that for every nonzero complex channel vector \(z\), at least one of
\[
                  e\, c\mathcal G A^+_{j\nu}z\,p                          \tag{4}
\]
is nonzero in the affiliated algebra.
The label \(e\) can be omitted when testing vanishing, by permutations of the periodic labels fixing all the other data.
In the axial case one can also omit \(p\) by permuting the equal slow intervals while fixing the independent diagonal algebra and preserving the joint distribution with \(s\).
These symmetries work for affiliated identities by applying them first to bounded transforms.

We recall the coefficient test used in both cases.
Write the components of \(z\) in the \(q\) copies of a representative as the columns of \(Z_F\).
Without the input phase, one representative contributes the scalar expression
\[
               f_{F,j}(x)=\operatorname{Tr}_q\big(F(x)^{-1}B_{Fj} Z_F\big).
                                                                            \tag{5}
\]
The phases are fixed nonzero scalars for each supported direction within a family.
In the conjugate family they are the conjugates of the original phases.
At all representatives in a given family take a simultaneous Hermitian substitution of size \(b\) where every denominator is invertible.
This exists by the [matrix substitution argument](Yin_C_F0385_v12.md#blowup), taking a common multiple of witness sizes and the intersection of the finitely many nonvanishing sets.
The tuples of derivatives \(F(T)^{-1}(B_{Fj}\otimes E_{uv})\) generate full matrix algebras.
Similarity of two such tuples implies equivalence of the symbols by the [matrix-unit intertwining argument](Yin_C_F0385_v14.md#forms).
In fact writing \(K=F'(T)S F(T)^{-1}\) for a similarity \(S\), the equations \(K(B_{Fj}\otimes E_{uv})=(B_{F'j}\otimes E_{uv})S\) and the joint noise ranges and kernels force \(K,S\) to be channel maps tensored with identity.
Subtracting the noise gives the drift equation as well.

The [nonempty words](Yin_C_F0385_v14.md#matrix-base) therefore span the full direct sum over the inequivalent representatives.
The same holds for the words containing a specified color active in every representative, since their span is a two-sided ideal with nonzero projection on each simple summand.
If all the corresponding series coefficients of the sum of (5) vanish, trace also in the \(b\)-coordinate.
After isolating \(F\), this gives
\[
   \operatorname{Tr}_{qb}\big(Y F(T)^{-1}(B_{Fj} Z_F\otimes I_b)\big)=0
                              \quad(Y\in M_{qb}(\mathbb C)).
\]
Hence \(B_{Fj} Z_F=0\), and using all \(j\) gives \(Z_F=0\).
Only real physical directions were used to obtain the identities.
Their expansion in independent noncommuting matrix increments is over the complex free field.

Here the free-field inputs are the [full linear matrix criterion](../audits/literature/MSY23/Yin_U002.md#msy23-u002) and [affiliated free-field realization](../audits/literature/MSY23/Yin_U004.md#msy23-u004) for free semicircular generators.
In any finite number of letters the maximality hypothesis of the first criterion follows directly in the full Fock representation.
With left semicirculars \(s_j\), right creations \(r_k\) and vacuum projection \(p_\Omega\), one has \([s_j,r_k]=\delta_{jk}p_\Omega\) by testing the word basis.
For a finite-rank cycle \(\sum_j[T_j,s_j]=0\), multiply the \(T_j\)'s on both sides by arbitrary fixed operators in the commutant, the same two for all \(j\).
This preserves the cycle.
Taking the trace against \(r_k\) now annihilates every matrix coefficient of \(T_k\) between commutant translates of the vacuum, by finite-rank cyclicity.
Those translates are dense by the right semicircular word basis, so all \(T_k=0\).
Conjugation by tracial conjugation gives the same conclusion for the right-action cycle convention.
This verifies the hypothesis also for the larger family of real-coordinate letters used below.
To spell out the passage to series, a zero scalar combination of entries of inverses of linear matrices is the Schur complement of their repeated direct sum in a linear matrix of size one larger.
That larger matrix is singular over the free field and factors through the smaller size over the free algebra by [inner rank](../audits/literature/GGOW20/Yin_U001.md#ggow20-u001).
At any finite matrix substitution with regular denominators this forces the evaluated Schur complement to have rank zero.
Testing on finite upper triangular word shifts at a regular base gives all coefficients, since the increments are nilpotent and one can read each word between its two endpoints.

<a id="axes"></a>
### Axial inputs including a random real diagonal

Suppose all (4) vanish.
After removing the labels, the unpaired copies and the first states of (3) give a sum of (5) at \(s\).
The second states contribute terms of the form
\[
       2\operatorname{Tr}_q\big(F(s)^{-1}K_F F(s)^{-1} B_{Fj}Z_F^{(2)}\big).
\]
Remove the common upper phase.
Omit the identically zero \(H_i\)'s.
The pure sum and the coefficients of each remaining centered \(H_i\) as algebraic tensors must vanish separately.
Indeed multiply by common bounded injective factors on the left and right in the semicircular algebra, making the pure sum and every outside coefficient bounded as in the [two-leg calculation](Yin_C_F0362_v22.md#tensor).
For example on the left use \((1+\sum aa^*)^{-1/2}\) with the finitely many left coefficients and the pure sum.
Conditional expectation gives the pure sum zero and the squared norm of the other terms is the sum of squared tensor norms weighted by \(\mathbb E H_i^2\), by freeness and centering.
Undo the injective factors in the affiliated algebra, using the injectivity also of the resulting maps on finite algebraic tensors.
The pure sum therefore kills all the first and unpaired \(Z_F\) by the coefficient test.

When pairs occur, choose an active imaginary-axis color \(h\) with nonzero raw diagonal variance.
The vanishing tensor for \(H_h\) is exactly \(-2\) times the free difference quotient in \(h\) of the sum of (5) using the second states.
It forces every coefficient containing an \(h\)-increment at the matrix base to vanish.
Indeed the tensor identity gives the directional derivative with an arbitrary new matrix variable inserted between its legs.
In the series it marks each occurrence of that letter, and the marked word and position recover the original word uniquely, as in the [diagonal derivative argument](Yin_C_F0385_v13.md#ideal).
Equivalently the derivative is a block of the inverse of a triangular linear matrix, so the same Schur and word-shift test applies.
Every representative here has that color active.
The ideal test now kills all the second \(Z_F\)'s, proving (4) in this case.

<a id="ordered"></a>
### A restriction to the first physical sites for nonaxial colors

For the other case we need to separate two fields even after restricting on the right.
Suppose
\[
                 (f(s)+g(\tilde s))p=0,                                  \tag{6}
\]
where \(f,g\) are the two sums of (5) with their respective phases.
Choose a planar or oblique active color \(h\).
We show that the series of each of the two sums has zero coefficients on all words containing \(h\), with the representatives still summed within its family.

Put \(T=f(s)p=-g(\tilde s)p\).
The bounded transform \(T(1+T^*T)^{-1/2}\) belongs to both \(W^*(s,p)\) and \(W^*(\tilde s,p)\).
In the ordered path representation its vector for a specified color word is the tensor of the corresponding creation vectors times a scalar function of the membership bits in \(p\) of all the vertices.
This follows first for polynomials in \(s,p\) by creation, annihilation and multiplication.
Annihilation of a matching first letter contracts a unit vector against itself and integrates out the old first vertex.
The statement extends by closure since each word has only finitely many bits.
The same holds for the other tuple with conjugated creation vectors.

In the intersection such a vector vanishes on every bit pattern having an edge of color \(h\) with **both** endpoints in \(p\).
For a planar color the two unit vectors there have inner product of modulus strictly less than one.
For an oblique line the ratio of the two tensor phases changes by \(\exp(\pm4i\theta_h)\ne1\) when only that edge comparison is reversed.
Both patterns of comparisons have positive measure with the prescribed bits, since adjacent constraints within each interval form oriented subpaths and the cross-interval comparisons are fixed.
Thus a single constant ratio for that bit pattern is impossible.

Enlarge the letter space by a fresh unit direction orthogonal to the original letters, giving a new semicircular \(u\).
On edges with both endpoints in \(p\) exchange the original \(h\)-creation direction with this fresh one by a unitary, using conjugate unitaries for the two orientations and leaving the other colors fixed.
Taking the tensor product along a path gives a unitary fixing the vacuum and the diagonal algebra.
It conjugates the original \(s_h\) to \(s_h+p(u-s_h)p\), as is seen on creation and its adjoint, and fixes all \(s_j\) for \(j\ne h\).
The vector of the bounded transform is unchanged by the preceding vanishing.
Both bounded operators belong to the tracial algebra of \(s,u,p\), where equality on the vacuum gives equality.
Inverting the bounded transform in the affiliated sense proves
\[
             f(s)p=f(s_1,\ldots,s_h+p(u-s_h)p,\ldots)p .                  \tag{7}
\]
Repeating the construction from the conjugate tuple gives the corresponding identity for \(g\).
No integrability of \(f\) or \(g\) was needed.

For clarity, (7) detects all the required formal words.
The tuple \(s,u\) is free semicircular and free from \(p\), by the same scalar covariance integration.
With \(t=1/b_0\), realize \(p=E_{11}\) in size \(b_0\) and take independent free semicircular matrix models for these letters.
For each matrix use diagonal entries \(x_{rr}/\sqrt{b_0}\) and entries \((x_{rl}+i y_{rl})/\sqrt{2b_0}\) for \(r<l\), with the adjoints below and all underlying variables freely independent standard semicirculars.
The noncrossing Wick expansion gives covariance \(B\mapsto\operatorname{tr}_{b_0}(B)I\) on scalar matrices and zero cross-color covariance.
Pairing recursively gives exactly the joint moments of a free semicircular family free from the matrix algebra.
Thus (7) holds in this model, including the affiliated inverses.

Over the free field the independent real-coordinate letters can be changed by an invertible complex linear transformation to all the matrix entries with no symmetry restriction.
Each scalar entry of (7) is then an identity of combinations of inverse linear matrices and admits the finite substitutions above.
Set the letters block diagonal, with the regular base on every diagonal block and independent word increments in the first block only.
Keep the fresh variable at the base value of color \(h\).
On that block the right side has no \(h\)-increment.
Consequently every coefficient of \(f\) containing one vanishes.
The conjugate-family proof works with its own simultaneous base.
The two ideal tests prove \(z=0\) if all (4) vanish.
This finishes the visibility assertion.

<a id="finite"></a>
## From the free test to singular values on the same sample

For fixed \(t\) the nonvanishing (4) is uniform in the following sense.
On the compact unit sphere of \(z\)'s there is a fixed positive fraction of singular values above a fixed positive threshold for the horizontal list of tests.
Use the trace of spectral projections of the modulus, in the finite matrix amplification with the unused sites padded by zero.
The list depends continuously in measure on \(z\) since it is a finite linear combination of fixed affiliated elements.
For a nonzero value a positive singular threshold with positive mass persists at a smaller threshold in a neighborhood by the singular-value inequality for sums.
A finite cover gives the assertion.

Here are details of the approximation giving (1) of the frequency estimate.
For bounded centered raw uppers and bounded raw diagonals, joint normalized traces of polynomials in the system, its adjoint and the deterministic labels converge in expectation by the [ordered tree calculation](Yin_C_F0385_v5.md#argument) and [diagonal comparison](Yin_C_F0385_v13.md#finite).
Indeed the entries of (3) use either a Wigner edge, a diagonal multiplier or a scalar.
In a trace expansion each independent centered strict-upper edge must occur at least twice, and at leading order the graph is a tree with exactly one opposite traversal pair per edge.
The product of the raw diagonal moments at distinct vertices uses their joint law at each vertex.
The first interval and the residue classes have the limiting independent labels by Riemann sums.
Extra normalized diagonal terms vanish.
The factor \(m/N\) tends to one.
In the bounded model the limiting operators are bounded, so these moment comparisons give weak singular laws also for the fixed-height inverse
\[
                   G_u(M)=M^*(MM^*+u^2 I)^{-1},\quad u>0,
\]
and for its fixed channel contractions with the projections.
For example write its scalar function on the selfadjoint dilation as \(x/(x^2+u^2)\).
Approximate on a compact interval containing the limit support by polynomials.
For each fixed approximant the normalized squared error outside a strictly larger support interval tends to zero by moment convergence of sufficiently high powers and the limiting support.
One may approximate on the larger interval from the outset.
This justifies weak comparison by normalized Hilbert--Schmidt error, also for the horizontal lists.

For the original laws truncate and center the uppers with a second-moment error tending to zero.
One may keep their exact real covariance by a linear correction tending to identity on the supporting space.
Truncate the raw diagonals in \(L^2\) as well.
The normalized expected squared Hilbert--Schmidt errors tend to zero uniformly in size, and the same \(L^2\) approximation holds in the limiting representation.
At fixed \(u\) the resolvent identity on the dilation bounds the Hilbert--Schmidt or tracial \(L^2\) error of the indicated inverse by a constant depending on \(u\) times that of the system.
For the affiliated limit the same identity holds with bounded resolvents.
These arguments give convergence in expectation of bounded Lipschitz singular tests for the systems and the fixed-height lists.

At fixed accuracy the needed scalar tests can be taken continuous, piecewise linear and of bounded variation.
Changing one independent group consisting of the upper edges beginning at a site and its diagonals changes the system by bounded rank.
The dilation resolvents, projections and fixed horizontal lists preserve bounded rank of differences up to fixed factors.
The singular interlacing bound and the independent bounded-difference estimate of the [row comparison](Yin_C_F0186_v4.md#row-concentration) therefore give failure \(O(e^{-c m})\) at each fixed accuracy.
In the limit the free system has no kernel, so at a small fixed \(\lambda_0>0\) the fraction of singular values below \(\lambda_0\) is as small as desired on that event.
Also \(G_u\) of the free system tends in measure to \(\mathcal G\) as \(u\downarrow0\), by polar decomposition.
On the sample, above \(\lambda_0\) the norm difference between \(G_u(M)\) and the inverse retained at \(m^{-\epsilon}\) is at most \(u^2/\lambda_0^3\) for large \(m\).
All lower directions cost only the preceding small rank, also after summing over the fixed columns.
First take \(\lambda_0\) small and then \(u\) small.
Uniformity of the free comparison follows by applying measure convergence to each of the finitely many coefficient matrices of \(z\).
At fixed \(u\) a fixed mesh on the sphere suffices on the sample by the norm bound.
Changing the periodic output restriction on \(o(m)\) sites changes the padded list by \(o(m)\) ranks.
This proves (1) of the frequency estimate with some positive \(b(t)\), with exponential failure for each fixed \(t\).
Only the finite list selected by the frequency proof is needed.
In particular one never compares an unbounded inverse by a norm approximation on its whole space.

<a id="fourier"></a>
## A small interval from the frequency bound

The three hypotheses, with the preceding exceptions and the failure event of the frequency estimate, now give (3) of that estimate for every admissible unit state.
For a given \(Z\) choose any representations (2) and divide those states by
\(R=(\sum_\nu\|y_\nu\|^2)^{1/2}>0\).
Write \(\widehat Z=Z/R\) and use the corresponding unit total norm for the states.
In particular \(\|\widehat Z\|_{\rm HS}\le\|c\|\).
For a difference \(d=x-x'\) of independent copies of the raw law, \(l\) independent samples \(d_1,\ldots,d_l\) have fixed positive probability of being bounded and forming a real basis with smallest singular value at least a fixed positive constant.
This follows from the covariance by choosing neighborhoods of independent support points of the difference.
On that event some \(d_b\) gives a combination of the normalized states of norm between two fixed positive bounds, by the lower singular value.
Its observation is \(\widehat Z d_b\).
For \(m^{1/2}\le |t|\le m^{P+3}\) the factor \(|t|/(2\pi)\) times this norm lies in the frequency interval for all large \(m\).
The lattice bound therefore implies
\[
          \sum_{i\in I}\sin^2(t\langle\widehat Z_i,d_b\rangle/2)
                         \ge c_3(\log m)^2 .
\]
Use the uniform assertion over the states before choosing the basis or \(b\).
Averaging the **sum** over the independent differences gives the same estimate with a smaller constant in expectation for one \(d\).
By \(1-|\phi(v)|^2=2\mathbb E\sin^2(\langle v,d\rangle/2)\) for the raw characteristic function, the absolute characteristic function of \(\sum_i\langle\widehat Z_i,x_i\rangle\) is at most \(\exp(-c_4\log^2 m)\) throughout that range.
This uses the [whole-vector Fourier argument](Yin_C_F0363_v5.md#fourier) with a single test.

For \(a_0=(1+\|c\|)m^{-P-2}\), a translated interval of radius \(a_0\) has probability bounded by a constant times \(a_0\) times the integral of the absolute characteristic function over \([-2/a_0,2/a_0]\).
Indeed majorize its indicator by a constant times the translated squared sinc function at scale \(a_0\), whose Fourier transform is triangular.
The central frequencies cost \(O(a_0 m^{1/2})\), and all others cost \(O(\exp(-c_4\log^2 m))\).
This proves (1) after undoing the normalization.

## Current assessment

[Selected decision](#decision-inverse-columns-reviewed)

## Assessment history

### Decision inverse-columns-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T12:18 |
| status | open |
| reason | The candidate proof uses a single observation for the four inverse operations, a restricted-column free test and the sparse frequency estimate. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Small intervals](#statement) | Fixed laws and a bounded-dimensional independent sparse source, under three old-sample hypotheses. |
| argument | [Observation](#proof) | Complete argument from grouping through Fourier inversion. |
| support | [Spread and counts](#spread) | Row restrictions, sparse states and triangular inverse count. |
| support | [Visibility](#visibility) | Matrix substitution and simultaneous word separation. |
| support | [Axial case](#axes) | Diagonal-linear separation with a paired state. |
| support | [Ordered case](#ordered) | Local letter replacement, amplification and free-field substitution. |
| support | [Finite sample](#finite) | Original finite variance and fixed-accuracy exponential comparison. |
| support | [Fourier step](#fourier) | Arbitrary spanning differences and simultaneous coefficients. |
| dependency | [Frequency estimate](Yin_C_F0395_v1.md#statement) | Uniform disallowance of the lattice event for exact solutions. |
| dependency | [Free logarithms](Yin_C_F0385_v15.md#argument) | Strict blocks have no free kernel at the stated substitutions. |
| dependency | [Strict blocks](Yin_C_F0385_v12.md#blowup) | Fullness, joint kernels and the entire derivative algebra. |
| dependency | [Equivalence](Yin_C_F0385_v14.md#matrix-base) | Intertwiners, word spans and the joint simple algebra. |
| dependency | [Ordered model](Yin_C_F0385_v5.md#argument) | Original and reflected colors, ordered moments, fast labels and path phases. |
| dependency | [Raw diagonal](Yin_C_F0385_v13.md#tensor) | Centered tensor test, marked words and finite singular comparison. |
| dependency | [Two-leg calculation](Yin_C_F0362_v22.md#tensor) | Clearing and recovering the algebraic tensors. |
| dependency | [Row estimates](Yin_C_F0186_v4.md#row-concentration) | Fixed-accuracy comparison for bounded rank changes. |
| dependency | [Whole-vector Fourier calculation](Yin_C_F0363_v5.md#fourier) | Characteristic functions of actual supported coordinates. |
| dependency | [Full linear matrices](../audits/literature/MSY23/Yin_U002.md#msy23-u002) | Faithful semicircular evaluation of full linear matrices. |
| dependency | [Free field](../audits/literature/MSY23/Yin_U004.md#msy23-u004) | Affiliated rational identities at semicircular systems. |
| dependency | [Inner rank](../audits/literature/GGOW20/Yin_U001.md#ggow20-u001) | Matrix substitutions and the rank loss for a zero Schur complement. |

### Decision inverse-columns-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T12:25 |
| status | proved |
| reason | The enlarged system handles the actual diagonal and both orientations. The localized free-operator test verifies the frequency hypotheses under the stated restrictions, and independent review confirms the Fourier conclusion. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Small intervals](#statement) | Fixed laws and a bounded-dimensional independent sparse source, under three old-sample hypotheses. |
| argument | [Observation](#proof) | Complete argument from grouping through Fourier inversion. |
| support | [Spread and counts](#spread) | Row restrictions, sparse states and triangular inverse count. |
| support | [Visibility](#visibility) | Matrix substitution and simultaneous word separation. |
| support | [Axial case](#axes) | Diagonal-linear separation with a paired state. |
| support | [Ordered case](#ordered) | Local letter replacement, amplification and free-field substitution. |
| support | [Finite sample](#finite) | Original finite variance and fixed-accuracy exponential comparison. |
| support | [Fourier step](#fourier) | Arbitrary spanning differences and simultaneous coefficients. |
| dependency | [Frequency estimate](Yin_C_F0395_v1.md#statement) | Uniform disallowance of the lattice event for exact solutions. |
| dependency | [Free logarithms](Yin_C_F0385_v15.md#argument) | Strict blocks have no free kernel at the stated substitutions. |
| dependency | [Strict blocks](Yin_C_F0385_v12.md#blowup) | Fullness, joint kernels and the entire derivative algebra. |
| dependency | [Equivalence](Yin_C_F0385_v14.md#matrix-base) | Intertwiners, word spans and the joint simple algebra. |
| dependency | [Ordered model](Yin_C_F0385_v5.md#argument) | Original and reflected colors, ordered moments, fast labels and path phases. |
| dependency | [Raw diagonal](Yin_C_F0385_v13.md#tensor) | Centered tensor test, marked words and finite singular comparison. |
| dependency | [Two-leg calculation](Yin_C_F0362_v22.md#tensor) | Clearing and recovering the algebraic tensors. |
| dependency | [Row estimates](Yin_C_F0186_v4.md#row-concentration) | Fixed-accuracy comparison for bounded rank changes. |
| dependency | [Whole-vector Fourier calculation](Yin_C_F0363_v5.md#fourier) | Characteristic functions of actual supported coordinates. |
| dependency | [Full linear matrices](../audits/literature/MSY23/Yin_U002.md#msy23-u002) | Faithful semicircular evaluation of full linear matrices. |
| dependency | [Free field](../audits/literature/MSY23/Yin_U004.md#msy23-u004) | Affiliated rational identities at semicircular systems. |
| dependency | [Inner rank](../audits/literature/GGOW20/Yin_U001.md#ggow20-u001) | Matrix substitutions and the rank loss for a zero Schur complement. |
| review | [Independent review](../audits/reviews/Yin_R_F0400_v1.md#finding) | Complete proof, including the finite-rank cycle, zero-diagonal qualification, deterministic output changes and exact hypotheses on the old data. |

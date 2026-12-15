---
author: Yin
---

# Almost-sure Brown convergence for matrix polynomials and rational realizations regular at zero

<a id="statement"></a>
## Exact evaluations and ordinary potentials

Fix the centered, finite-second-moment Hermitian Wigner laws of [F0012 v3](../tasks/Yin_T_F0012_v3.md#contract), including arbitrary atoms, support directions and dependence of real and imaginary coordinates in an entry.
Use the stipulated within-size independence, variance-one raw strict uppers and arbitrary coupling across sizes.
Let \(s\) be the free standard semicircular family in a finite von Neumann algebra with faithful normal tracial state \(\tau\).
Use the normalized trace \(\tau_m=\operatorname{tr}_m\otimes\tau\) in a matrix corner.
Fix complex affine blocks in the selfadjoint letters, of compatible sizes, and put
\[
 R=D-CQ^{-1}B,\quad
 L_w=\begin{pmatrix}D-wI_m&C\\B&Q\end{pmatrix},
 \qquad \dim D=m,\quad\dim Q=h,\quad b=m+h .
\]
Assume \(Q(0)\) invertible.
The inverse at the free tuple exists in the affiliated algebra and \(R(s)\) has a Brown probability measure \(\mu\) with finite positive logarithmic moment.
At exactly the sizes
\(\mathcal I=\{N:Q(W^{(N)})\text{ is invertible}\}\)
use this realization, and denote the probability eigenvalue measure of its value by \(\mu_N\), counting algebraic multiplicity with weight \(1/(mN)\).
Write \(U_\nu(w)=\int\log|y-w|\,d\nu(y)\) and \(\ell(\nu)=\int\log^+|y|\,d\nu(y)\).

Almost surely under each coupling, \(\mathcal I\) is infinite and
\[
                \mu_N\ \Longrightarrow\ \mu\qquad (N\in\mathcal I,\ N\rightarrow\infty).
\]
This pathwise statement includes every further subsequence of exact evaluations.
There is a real number \(c_N\) given by fixed affine determinants in (4) below at every such size, with
\[
 \|U_{\mu_N}-U_\mu-c_N\|_{L^q(D_\rho)}\longrightarrow0,\qquad
 \ell(\mu_N)-\ell(\mu)-c_N\longrightarrow0                       \tag{1}
\]
on the same event, for \(1\le q<\infty\) and every disk \(D_\rho=\{|w|<\rho\}\) of finite positive radius.
In particular the ordinary potential converges locally in any such norm exactly when \(c_N\rightarrow0\).
This first part does not assume a bounded free inverse or eventual invertibility.

<a id="universal"></a>
### Universal Hermitian invertibility and matrix polynomials

If \(Q(X)\) is invertible on every finite Hermitian tuple of every size (R1), then the inverse at \(s\) is bounded and \(\mathcal I=\mathbb N\).
Almost surely through all sizes,
\[
 U_{\mu_N}(w)=\frac1{mN}\log|\det(R(W^{(N)})-wI_{mN})|
 \ \longrightarrow\ U_\mu(w)=\tau_m\log|R(s)-wI_m|
 \quad\text{in every finite local }L^q,\quad q\ge1 .
\]
For each \(p>0\) and each such \(q,\rho\), the expectation of the \(p\)-th power of the error norm on \(D_\rho\) tends to zero.
The weak limit holds on one event for all bounded continuous tests, and the mean measures converge weakly.

More precisely suppose the realization satisfies, with constants independent of size,
\[
 \|R(X)\|\le A(1+\max_i\|X_i\|)^k\quad\text{on all finite Hermitian tuples},\quad k>0. \tag{2}
\]
Some such \(k\) always exists in R1.
The weak limit holds simultaneously almost surely for all continuous tests of growth \(O(1+|y|^r)\) with \(0<kr\le1\), and in mean absolute error for every such test with \(0<kr\le2\).
This includes every finite power of logarithmic growth.
No optimality for a particular realization or growth majorant is asserted.

All full-sequence conclusions apply to **every fixed matrix polynomial** of degree \(k\ge1\) with that value of \(k\), including reducible and nilpotent outputs.
The power endpoints are sharp over the degree-\(k\) class even in scalar size.
Constant matrices have exact empirical and free measures and potentials at every size.
This is a project deduction for [F0012, Axes B and C](../tasks/Yin_T_F0012_v4.md#axis-b-operators).
It extends the [probability limits](Yin_C_F0394_v1.md#statement) on the indicated class and keeps their broader denominator scope distinct.

<a id="proof"></a>
## Spectral levels and the exceptional constant

The coefficient space of \(Q\) contains the invertible \(Q(0)\), so has no shrunk subspace.
The [affine dichotomy](Yin_C_F0385_v15.md#statement) gives finite free log, hence affiliated invertibility.
The [affiliated Schur argument](Yin_C_F0394_v1.md#proof) gives the Brown assertions and, writing \(l(A)\) for the log determinant normalized in its own size,
\[
 m U(w)=b\,l(L_w)-h\,l(Q)                                          \tag{3}
\]
at both the free and every exact finite evaluation, with the corresponding potential.
In particular \(l(Q(W^{(N)}))\) converges in probability to a finite value by the [fixed-law criterion](Yin_C_F0385_v16.md#statement), since the invertible drift rules out every odd alternating block.
Indeed the two-sided triangularization preserves invertibility of all diagonal drift blocks.
Thus \(\mathbb P(N\in\mathcal I)\rightarrow1\), implying \(\mathcal I\) infinite almost surely without a coupling assumption.

Write \(L_w=M(w)+\sum_i A_i x_i\) with \(M(w)=L_w(0)\).
Except at the finite spectrum of \(R(0)\) we can normalize to the tuple \(T_i(w)=M(w)^{-1}A_i\) with identity drift.
Its entries are rational functions of \(w\).
Use the [Borel composition flags](Yin_C_F0186_v46.md#blocks) of this tuple.
Call an irreducible tuple a constituent at \(w\) if it occurs up to similarity on one of the diagonal blocks.
For such a tuple \(H=(H_i)\) of dimension \(j\), put \(P_H=I_j+\sum_i H_i x_i\).
The scalar zero tuple gives the identity pencil.
Ignore this tuple in determinant sums.

A class occurring for cofinitely many complex levels will be called constant in the level.
We show next that only finitely many classes are constant, each with a fixed multiplicity \(n_H\) outside a finite set.
All other classes at a generic level are called moving.
Fix one representative per constant class.
Each \(P_H(W^{(N)})\) for a constant class is invertible on \(\mathcal I\).
Indeed otherwise \(\det L_w(W^{(N)})\) vanishes for cofinitely many levels, whereas its leading coefficient is \((-1)^{mN}\det Q(W^{(N)})\).
This reasoning also applies to every deterministic tuple in the domain of the realization.
The constant in (1) is
\[
 c_N=\frac1m\left[
    \sum_{H\ {\rm constant}} n_H\,\dim(H)
      \big(l(P_H(W^{(N)}))-l(P_H(s))\big)
    -h\big(l(Q(W^{(N)}))-l(Q(s))\big)
             \right] .                                             \tag{4}
\]
All free terms are finite by the identity or invertible drift.

<a id="rank"></a>
## Trace matrices detect constant classes and separate the remaining levels

We give the argument for any fixed-size tuple \(T(z)\) rational in one complex variable.
It will also apply after any of the finitely many signed, rephased, transposed and coefficient-conjugated transformations in the [actual support argument](Yin_C_F0186_v47.md#nodes).
In a conjugate transformation take the formal variable to be \(z=\bar w\), conjugating the coefficients of the rational functions.
Every transformation takes irreducible classes bijectively to irreducible classes and preserves their multiplicities, reversing a flag for transpose as needed.

For a numerical tuple \(V\) of size \(a\) use all words, including the empty word, of length at most \(a^2\).
Their evaluations span the generated algebra by stabilization.
Form the complex bilinear trace matrix
\[
              G(V)_{u,v}=\operatorname{Tr}(V_u V_v).
\]
Its rank is the sum of \((\dim H)^2\) over the **distinct** simple classes of \(V\).
Indeed the simultaneous projection of word evaluations onto one block per distinct class is onto the direct sum of full matrix algebras by the [simple-algebra argument](Yin_C_F0186_v46.md#joint), using the empty word to include a possible zero tuple.
Trace of a product only uses the diagonal blocks.
On their direct sum the pairing is the sum of the nondegenerate matrix trace pairings weighted by the respective positive multiplicities.
This proves the rank assertion also for nonsplit extensions.

To see multiplicities, append a fixed irreducible \(H\) to \(T(z)\) and use \(V=T(z)\oplus H\).
Solve for coefficients of a word combination \(p\) in the above span with
\[
              \operatorname{Tr}(p(V)V_v)=\operatorname{Tr}(H_v)
                     \quad\text{for every test word }v.
\]
The direct-sum description gives consistency and forces
\(p(H)=(1+n_H(z))^{-1}I\), where \(n_H(z)\) is the multiplicity in \(T(z)\), possibly zero.
Gaussian elimination supplies a solution rational in \(z\) away from finitely many levels, by fixing pivots at generic rank.
The scalar value has finite range and is therefore constant there.
In particular every fixed class occurs either finitely or cofinitely.
There are at most \(\dim T\) cofinite classes because any finite list of them occurs simultaneously.
Discard the finite exceptional levels for this list.

For two of the transformed families \(V(z),W(z')\), consider
\[
 \operatorname{rank}G(V)+\operatorname{rank}G(W)-\operatorname{rank}G(V\oplus W).
\]
It counts the common simple classes with weights \((\dim H)^2\).
Subtract the known contribution of their common constant classes.
The remaining integer vanishes off a proper algebraic set of the independent formal levels.
In fact the three ranks are constant there by minors.
For any fixed first level outside the exceptions for the constant classes, only finitely many second levels can share one of its finitely many classes that is not constant in the second family.
A class constant in the second family but not the first can be excluded at the first level by finitely many further exceptions.
Hence the generic remaining integer is zero.

In particular for almost every tuple of distinct planar nodes all moving classes at different nodes are disjoint even after the indicated transformations.
At one node every moving class at nominal level \(w\) is separated from every transformed class at nominal level \(\bar w\), almost everywhere.
Indeed the substitution \(z=x+iy,\ z'=x-iy\) is an invertible complex linear change, so the exceptional polynomial is nonzero and its real zero set has area zero.
No inequivalence of two blocks at the same nominal level is required.
The moving blocks can be selected measurably by testing equivalence to the fixed finite list, for example by the trace rank formula on direct sums.

<a id="moving"></a>
## Ordinary logs of the moving blocks in planar measure

Here we use the block estimates in the proof of the [fixed-law scalar Brown theorem](Yin_C_F0186_v47.md#decision-all-supports-brown-reviewed).
The needed input is the separation just proved, with the same identity drift and genuine Wigner variables.
We detail the transfer because exact invertibility on smaller principal submatrices is not a hypothesis we can impose.

Let \(E_N(w)\) be the sum, over all moving diagonal blocks at \(w\) with multiplicity, of
\[
             j\big(l(P_H(W^{(N)}))-l(P_H(s))\big).
\]
This extended real function makes sense even at sizes outside \(\mathcal I\).
The flags and the normalized free logs are measurable, the latter by bounded regularizations followed by a limit.
We claim that almost surely \(E_N\rightarrow0\) in planar measure on each fixed disk through all sizes.
There is nothing to estimate when the list is empty.

First, the [native principal trims](Yin_C_F0186_v46.md#trims) and [their all-support use](Yin_C_F0186_v47.md#nodes) apply to each fixed nonzero simple tuple.
For \(j>1\), equality in the combined dimension inequality for a proper nonzero subspace would make it invariant under all the generators because the drift is identity.
The same holds for the adjoint.
In size one a nonzero coefficient suffices for the sparse puncture estimate.
Every native dilation retains an invertible zero evaluation.
These are exactly the hypotheses there for the low-space estimates, small free mass bound and the two almost-sure trimmed logs.
With \(H_N=\lceil\log^2(N+3)\rceil\), omit \(k_N=40(4H_N+4)\) physical sites.
The size changes used in the trim proof still have bounded multiplicity since \(k_N\) has the same rounded logarithmic order and increment bound used there.
The two trims at \(H_N,2H_N\) and the adjacent loss \(H_N\log^-s_{2H_N+1}/N\) (singular values here in increasing order) hold for almost every level on one event by Fubini.
The ordinary upper comparison follows at each fixed block by [fixed clipping and positive log control](Yin_C_F0186_v4.md#log-statistics), then almost everywhere by Fubini.

For the lower comparison, test one moving block at each of finitely many nodes.
The [nonaxial and noisy axial tests](Yin_C_F0186_v47.md#types) require inequivalence of the originals and adjoints, separation between the reflected groups of different nodes, and a common active color of the tested type within a class of nodes.
The first two hold by the trace calculation, and the third is obtained by a finite partition.
The nonempty words containing that color span the direct sum on the distinct original and adjoint classes because their ideal is nonzero in each simple factor.
Thus the same isolation of real dual tests applies, including the marked words of length at least three in the noisy-diagonal test.
The exact inverse difference there divides by \(N^{-1/2}\) on the invisible subspace with the actual common diagonals.
None of these tests uses the root corner of the full pencil.

For the [remaining exact axes](Yin_C_F0186_v47.md#exact) the only possible within-node identification relevant to one chosen block is the signed transpose.
The unrestricted and symmetric constructions apply as there.
In the skew case the intertwiner is invertible skew because the normalized drift is identity.
Consequently \(j\) is even and the [two-site construction](Yin_C_F0186_v47.md#packets) applies also at odd physical sizes.
Left normalization by an invertible intertwiner affects the ordinary finite and free logs by the same additive constant.
For the trimmed comparisons the change of fixed basis costs at most a constant per discarded singular value beyond that same normalization, by the singular value inequalities for invertible multipliers.

We recall how the estimates combine, using the [initial groups](Yin_C_F0186_v46.md#initial), [regular ratios](Yin_C_F0186_v46.md#regular) and [common filtration](Yin_C_F0186_v47.md#area).
The old inverse at a singular initial prefix uses the strict gap and the inverse above it, or fixed regularization in the comparison of panel margins.
The always available signed or singular regularization in the [joint comparison](Yin_C_F0186_v46.md#joint) avoids any need to discard levels where a prefix denominator is singular.
If the old matrix has a kernel, on the eventual two-trim event the kernel dimension is at most \(2H_N\), and a strict relative gap occurs at the end of the kernel.
One uses the last qualifying gap, not necessarily this first one.
When applying the initial failure estimate one can restrict to old histories with \(s_{2H_N+1}>0\), which is known before the fresh draws.
The exceptional area from the other histories tends to zero almost surely by the two-trim conclusion and bounded convergence.
Only the chosen block on a successful initial history needs an ordinary inverse for the regular steps.
The first outgoing zero is charged as failure, and the other blocks on the same sample need no inverse for that test.

With the same forty groups the all-starts-fail bound is \(n^{-5/2+o(1)}\), \(n=N-k_N\), besides the common summable guards.
For a group of \(a\) nodes at one step of an order, of the same type and dimension \(j\), the joint bound is \(O(n^{-a/2^{4b+1}})\) plus exponentially small errors, since \(j\le b\).
These are the original marginal estimates on the real supports after the preceding isolation, with no conditioning on invertibility of \(Q(W^{(N)})\).
Use \(2^{4b+2}\) nodes and assign them to first failures in the same order.
Iteration costs \(O(n^{-2})\) per assignment besides the old exceptions, and only a fixed power of \(bk_N\) assignments is required.
For each fixed tuple the required normalized losses \(O_b((H_N^3+k_N)\log N/N)\) tend to zero.
All choices of positions, order, type and active color are finite at a node.
The [measurable exhaustion and area argument](Yin_C_F0186_v46.md#area) therefore applies with exactly these margins, using the same law for all blocks, one class and order at a time.
In particular, a set of failures of fixed positive area provides tuples of positive product measure after removing a sufficiently small amount of ambient tuple measure.
The estimates are uniform on the exhausted good sets, so summing these bounds and applying Borel--Cantelli proves vanishing bad area.
Together with the two old trims and the upper comparison this proves the claim about \(E_N\).
The proof uses no smallness assumption on any log of a constant class.

<a id="return"></a>
## Removing the additive constants

Finite triangularization and the [free block identity](Yin_C_F0385_v12.md#factors) give, outside the finite exceptional levels, the same expression for \(b\,l(L_w)\) in the two models.
It is \(\log|\det M(w)|\) plus the sum of block log determinants weighted by their channel dimensions.
Thus (3) gives exactly
\[
         U_{\mu_N}-U_\mu-c_N=E_N/m
\]
at exact sizes, as an equality almost everywhere on the plane.
The measure convergence on disks holds on a single event by taking integer radii.

The [centered kernel bound](Yin_C_F0393_v1.md#kernel) gives deterministic uniform local \(L^p\) bounds, \(1\le p<\infty\), on \(U_{\mu_N}-\ell(\mu_N)\) and the same bounds on \(U_\mu-\ell(\mu)\).
The numbers \(\ell(\mu_N)-\ell(\mu)-c_N\) must therefore be bounded along the exact sizes of each such path.
Otherwise a subsequence with diverging absolute value would force the absolute left side of the last display to diverge in measure on the unit disk by the centered \(L^1\) bound.
Taking \(p>q\), uniform \(L^p\) control now upgrades convergence in measure to convergence in \(L^q\).
Taking distributional Laplacians eliminates \(c_N\) and yields vague convergence to the Brown measure by (3) and the Brown potential characterization in the [affiliated argument](Yin_C_F0394_v1.md#proof).
Smooth compact tests suffice by uniform approximation, and total mass one upgrades the convergence to weak convergence.
The centered kernel then converges in norm by weak convergence.
Subtracting this from the first conclusion of (1) proves the second conclusion.
Integer radii and exponents suffice for all the conclusions on one event.

<a id="growth"></a>
## The R1 and polynomial conclusions

In R1 every constant \(P_H\) has universal Hermitian full rank by the leading-coefficient argument for (4).
The [universal log theorem](Yin_C_F0186_v37.md#statement) on these finitely many blocks and on \(Q\) shows \(c_N\rightarrow0\) almost surely and in every finite positive moment.
This proves the full-sequence pathwise statements.

To verify (2) for some exponent, take \(l=1\) in the [dimension-independent inverse bound](Yin_C_F0186_v37.md#argument), equation (3) there.
Exponentiating gives a polynomial upper bound in \(1+\max_i\|X_i\|\) for \(\|Q(X)^{-1}\|\).
It also implies bounded free invertibility.
Represent the free tuple faithfully on a Hilbert space and for any input vector of \(h\) components compress all the free inputs to the span of the components and their images under the finitely many letters.
The affine pencil on that vector is unchanged and the compressed tuple has norm at most \(\max_i\|s_i\|\).
Thus the free pencil is bounded below, and finiteness gives invertibility.
This also shows compact support of the Brown measure of the bounded output.
The affine ports supply at most two further powers for (2).

Fix any exponent satisfying (2).
For \(t_i=\max(1,\max_j s_i(W_j^{(N)}))\) in decreasing singular order, erase the \(i-1\) largest absolute eigenvalues of each Hermitian input.
The resulting tuple \(Y\) is Hermitian and has norm at most \(t_i\).
Each affine block changes by rank at most a constant times \(i-1\), and the same is true of the inverse by
\[
    Q(X)^{-1}-Q(Y)^{-1}=Q(X)^{-1}(Q(Y)-Q(X))Q(Y)^{-1}.
\]
Telescoping the port products gives \(\operatorname{rank}(R(X)-R(Y))\le B_0(i-1)\) for a fixed integer \(B_0\ge m\), so
\(s_{1+B_0(i-1)}(R(X))\le A(1+t_i)^k\)
at \(X=W^{(N)}\) whenever the index exists.
Apply the [grouping and exterior-power argument](Yin_C_F0393_v1.md#proof) to this bound.
The [pathwise first-power tails](Yin_C_F0393_v1.md#paths) and [mean second-power tails](Yin_C_F0393_v1.md#mean) of the inputs give the asserted test ranges for the eigenvalues by cutoffs and weak convergence.
In particular the expected \(2/k\)-power integral stays bounded.
Jensen's inequality controls every finite moment of \(\ell(\mu_N)\) by that bound, as in the [kernel proof](Yin_C_F0393_v1.md#kernel).
This gives uniform integrability of every fixed power of the error norm, hence the claimed expectations.

The [matrix word chains](Yin_C_F0394_v1.md#planar) realize each matrix polynomial with unit triangular auxiliary block, and the elementary word norm estimate gives (2) for its degree.
The [scalar power examples](Yin_C_F0393_v1.md#sharp) prove uniform sharpness.
For constants the triangularization of a single numerical matrix gives the assertion directly.

## Current assessment

[Selected decision](#decision-regular-zero-reviewed)

## Assessment history

### Decision regular-zero-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T11:55 |
| status | open |
| reason | The candidate proof uses traces to remove the constant classes before the moving-level comparison. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Regular at zero](#statement) | Almost-sure weak convergence along every exact size, and the potential constant. |
| support | [R1 and matrix polynomials](#universal) | All dimensions, all finite local norms and moments, and growth tests. |
| argument | [Schur identity through power tests](#proof) | Complete argument, including the displayed formula for the residual constant. |
| support | [Separation](#rank) | Multiplicity and rank tests with arbitrary transformations and simultaneous nodes. |
| support | [Moving blocks](#moving) | Application of the all-support proof in planar measure. |
| support | [Potentials](#return) | Centered kernel bounds, distributional Laplacian and identification of the constant. |
| support | [Growth](#growth) | Bounded free inversion, fixed powers, R1 and matrix word chains. |
| dependency | [Determinant classification](Yin_C_F0385_v16.md#statement) | Fixed laws with an invertible constant term, all dimensions in probability. |
| dependency | [Free and finite affine factors](Yin_C_F0385_v12.md#factors) | Weighted free logarithms of simultaneous triangular systems. |
| dependency | [Affine dichotomy](Yin_C_F0385_v15.md#statement) | Finite free log from the absence of a shrunk subspace. |
| dependency | [Affiliated realizations](Yin_C_F0394_v1.md#proof) | Schur identity, Brown characterization and matrix word chains. |
| dependency | [Monic block tests](Yin_C_F0186_v46.md#joint) | Simple algebras, trims, regularized old comparisons, original panel estimates and bad-area integration. |
| dependency | [All support geometries](Yin_C_F0186_v47.md#types) | Joint tests after separation, true diagonals, paired sites and order estimates. |
| dependency | [Fixed-clipping comparison](Yin_C_F0186_v4.md#log-statistics) | Individual moving-block upper bounds. |
| dependency | [Universal full rank](Yin_C_F0186_v37.md#statement) | Affine log comparison and inverse bound in R1. |
| dependency | [Power tails and kernels](Yin_C_F0393_v1.md#proof) | Centered potentials, input tails, eigenvalue transfer and sharpness examples. |

### Decision regular-zero-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T12:01 |
| status | proved |
| reason | The trace ranks separate all moving classes off a null set. The all-support estimates then apply on the original samples, and the independent check confirms both the normalized constant and the stronger R1 conclusions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Regular at zero](#statement) | Almost-sure weak convergence along every exact size, and the potential constant. |
| support | [R1 and matrix polynomials](#universal) | All dimensions, all finite local norms and moments, and growth tests. |
| argument | [Schur identity through power tests](#proof) | Complete argument, including the displayed formula for the residual constant. |
| support | [Separation](#rank) | Multiplicity and rank tests with arbitrary transformations and simultaneous nodes. |
| support | [Moving blocks](#moving) | Application of the all-support proof in planar measure. |
| support | [Potentials](#return) | Centered kernel bounds, distributional Laplacian and identification of the constant. |
| support | [Growth](#growth) | Bounded free inversion, fixed powers, R1 and matrix word chains. |
| dependency | [Determinant classification](Yin_C_F0385_v16.md#statement) | Fixed laws with an invertible constant term, all dimensions in probability. |
| dependency | [Free and finite affine factors](Yin_C_F0385_v12.md#factors) | Weighted free logarithms of simultaneous triangular systems. |
| dependency | [Affine dichotomy](Yin_C_F0385_v15.md#statement) | Finite free log from the absence of a shrunk subspace. |
| dependency | [Affiliated realizations](Yin_C_F0394_v1.md#proof) | Schur identity, Brown characterization and matrix word chains. |
| dependency | [Monic block tests](Yin_C_F0186_v46.md#joint) | Simple algebras, trims, regularized old comparisons, original panel estimates and bad-area integration. |
| dependency | [All support geometries](Yin_C_F0186_v47.md#types) | Joint tests after separation, true diagonals, paired sites and order estimates. |
| dependency | [Fixed-clipping comparison](Yin_C_F0186_v4.md#log-statistics) | Individual moving-block upper bounds. |
| dependency | [Universal full rank](Yin_C_F0186_v37.md#statement) | Affine log comparison and inverse bound in R1. |
| dependency | [Power tails and kernels](Yin_C_F0393_v1.md#proof) | Centered potentials, input tails, eigenvalue transfer and sharpness examples. |
| review | [Independent review](../audits/reviews/Yin_R_F0398_v2.md#regular-at-zero) | Full argument with the almost-every-tuple qualification, including the exact-size restriction and the R1 growth estimates. |

---
author: Yin
---

# Central projections of the kernel of a free quotient and exact comparison

A delegated researcher obtained this argument for Yin on 27 December 2026 UTC for [A0003 v3](../tasks/Yin_T_A0003_v3.md#contract) along [S13](../strategies/Yin_S_A0013.md#next-discriminating-step-and-decision-conditions).
It combines the [paired projections and finite orbit estimate of C2084](Yin_C_A2084_v1.md#decision-reviewed-comparison-on-cuts) with the single vertex formula of [C1003](Yin_C_A1003_v1.md#several-transport-relations).
The original matrix and the added rows can use all the same free letters.
The extra hypothesis below controls the distance to the center of the kernel algebra.
It holds for every abelian kernel, with no restriction on the action.

Under this hypothesis one only needs the test of [C2071 (1)](Yin_C_A2071_v1.md#one-bound-at-all-projections) on central projections of the kernel algebra.
In particular the test is sufficient even with no gap on its center.
The [character calculation](#when-the-numerical-rank-suffices-despite-almost-invariant-central-projections) gives a numerical criterion for an example where the full conjugation gap fails.
The argument leaves open the case of arbitrary noncommutative kernels without the approximation in (1).

## Statement

Let \(G\) be a finitely generated group mapping onto the free group on two generators with chosen lifts \(u,v\) and kernel \(N\).
Fix a finite generating set \(S\) of \(G\) consisting of these lifts and elements \(w_1,\ldots,w_b\in N\).
Such a set exists by correcting each original generator by a word in the lifts.
For any group \(H\) use the left group von Neumann algebra \(M_H\) with canonical trace \(\tau\), the affiliated ring \(U_H=L^0(M_H)\), and the actual division closure \(D_H\) of \(\mathbb CH\) in \(U_H\).
Use the sum \(\mathrm t\) of the diagonal traces, including for dimensions, ranks and nullities \(\nu\).
Write \(f_C(e)=\operatorname{rk}(C e^{\oplus n})\) for a matrix of width \(n\), and \(\beta_S(e)=\max_{s\in S}\operatorname{rk}[s,e]\).
This boundary is comparable to that of C2071 for a fixed marking by its individual commutator calculation.

Use the cyclic cover \(J=J_d\) given by the exponent of \(v\) modulo \(d\).
Set
\[
  \mathcal G_d=\{v^d\}\cup\{v^i u v^{-i}:0\le i<d\},
  \qquad
  S_d=\mathcal G_d\cup\{v^i w_j v^{-i}:0\le i<d,\ 1\le j\le b\}.
\]
These are respectively lifts of a free basis of \(J/N\) and generators of \(J\), by rewriting words along the \(d\)-cycle with the \(u\)-loop at each vertex.
Use representatives \(v^{-i}\) for \(0\le i<d\), so the left action of \(u\) or \(w_j\) at position \(i\) gives precisely the conjugate by \(v^i\), and the wrap for \(v\) gives \(v^d\).
Put \(\beta_d=\beta_{S_d}\).

Suppose that along an unbounded sequence of \(d\) there is a fixed polynomial bound \(P(d)\) such that
\[
 \forall p\in\operatorname{Proj}(M_N)\quad
 \exists f\in\operatorname{Proj}(Z(M_N)),\qquad
           \operatorname{rk}(p-f)\le P(d)\beta_d(p).                 \tag{1}
\]
For a matrix \(A\) over \(\mathbb CG\) the following are equivalent.

* The projection onto \(\ker A\) has entries in \(D_G\).
* There is a group-ring matrix \(B\) over \(G\), possibly empty, such that \(C=A\oplus B\) has integer rank \(r\) and for some finite \(c\)
  \[
               f_C(f)\ge r\tau(f)-c\beta_S(f)
                  \qquad(f\in\operatorname{Proj}(Z(M_N))).           \tag{2}
  \]

In fact for each such \(C\) and all sufficiently large \(d\) in (1), a matrix over \(D_J\) gives an isomorphism of \(\ker C^{[J]}\) onto \(U_J^{d\nu C}\), where the superscript denotes the coset matrix.
The same equivalence for a rational input \(A\) follows by a group-ring Schur presentation as in [C1985](Yin_C_A1985_v1.md#linear-operations-and-rank-arithmetic).
The invertible rational changes identify the kernels and recover their orthogonal projections by Gram inversion on the original projection corner.
They preserve the compressed ranks up to \(O(\beta_S(f))\) by [C2071](Yin_C_A2071_v1.md#necessity), while adjoining identity summands adds the same multiple of \(\tau(f)\) on both sides of (2).
For a group \(\Gamma\) containing \(G\) with finite index, the criterion for a group-ring matrix over \(\Gamma\) uses its coset matrix over \(G\) as \(A\), allowing \(B\) over \(G\).
Rationality passes both ways for the corresponding projections by [C2079](Yin_C_A2079_v1.md#recovering-the-projection).
For torsion-free groups in this class the existence of these complements for all group-ring inputs is equivalent to complete deletion by [the Schur reduction of C1985](Yin_C_A1985_v1.md#linear-operations-and-rank-arithmetic) and [C131 v1](Yin_C_A0131_v1.md#statement).

Below we give sufficient action hypotheses for (1), an example where it fails even without torsion, and a [numerical criterion (13)](#when-the-numerical-rank-suffices-despite-almost-invariant-central-projections) when equivariant homomorphisms detect the nonidentity elements with finite conjugacy class in the kernel.
In the last criterion the scalar rank gives the same comparisons as the central cuts.

## Argument

### A sufficient action hypothesis

A conjugation gap for \(G\) on \(\ell^2(N\setminus Z(N))\) implies (1), even with \(P\) constant.
Alternatively write \(N_{\rm fc}\) for the subset of \(N\) consisting of elements with finite \(N\)-conjugacy class.
It is enough to have both of the following gaps, with the condition vacuous on a zero space.

* Conjugation by \(G\) on \(\ell^2(N\setminus N_{\rm fc})\) has a gap.
* Conjugation by \(N\) on \(\ell^2(N_{\rm fc})\ominus L^2(Z(M_N))\) has a gap.

Here a gap means a uniform lower bound by a positive multiple of vector norm for the maximum displacement over a fixed finite set.
For the second gap it suffices that the action of \(N\) on \(N_{\rm fc}\) have finite image, by averaging over representatives.
Indeed \(L^2(Z(M_N))\) consists of the \(N\)-invariant vectors, the square summable functions constant on each \(N\)-conjugacy class.
This follows also by taking finite sums of indicators of finite conjugacy classes, each represented by a central group-ring element.

For either permutation gap above, on \(N\setminus Z(N)\) or \(N\setminus N_{\rm fc}\), one may take \(S\) as the test set for \(G\) by the triangle inequality.
Write \(\rho\) for conjugation on this permutation space.
For any vector \(\xi\), apply the gap to the pointwise square root of
\[
                    d^{-1}\sum_{i=0}^{d-1} |\rho(v^{-i})\xi|^2 .
\]
This vector has norm \(\|\xi\|_2\).
Each \(s\in S\) permutes the cosets \(v^{-i} J\) with corrections in \(S_d\cup\{1\}\).
The reverse triangle inequality on the list of \(d\) entries at each point, followed by summation, bounds each displacement of the new vector by \(\max_{g\in S_d}\|\rho(g)\xi-\xi\|_2\), as in [C2080](Yin_C_A2080_v1.md#passing-to-subgroups-and-arranging-the-letters).
For the second gap every fixed test element of \(N\) has length in \(S_d^{\pm1}\) bounded by its original word length, by the same coset rewriting.

In the first case let \(E\) be the trace-preserving expectation onto \(M_{Z(N)}\), and in the two-gap case onto \(Z(M_N)\).
The estimates on the indicated orthogonal invariant subspaces give
\[
           \|p-Ep\|_2^2\le C_0\beta_d(p),
\]
since a difference of projections lies between \(-I\) and \(I\) and its squared \(L^2\) norm is at most its rank.
The central projection \(f=\mathbf1_{[1/2,1]}(Ep)\) satisfies
\[
  \operatorname{rk}(p-f)=\|p-f\|_2^2
       =\tau(\min(Ep,1-Ep))\le 2\tau(Ep-(Ep)^2)=2\|p-Ep\|_2^2 .
\]
Here \(p,f\) commute and the first equality uses the values \(0,\pm1\) of their difference.
This proves (1).

For example let \(N=H^{(F_2)}\times\mathbb Z^{(\mathbb Z)}\), where \(H\ne\{1\}\) is finitely generated and centerless.
Let \(F_2\) shift the first set of positions regularly and the second by the exponent of \(v\), and take \(G=N\rtimes F_2\).
The action of the lifts on \(N\setminus Z(N)\) is free since each first support is finite and nonempty.
Thus the [tree estimate of C2079](Yin_C_A2079_v1.md#application-to-wreath-products) applies.
The normalized indicators of long intervals in the orbit of a unit lamp in the second factor are almost invariant under \(G\).
Consequently the gap of [C2080 (1)](Yin_C_A2080_v1.md#statement) for this quotient fails.
The group is torsion-free if \(H\) is, by projecting to \(F_2\) first.

### Transfer of the central test

Necessity of (2) follows from [C2071](Yin_C_A2071_v1.md#necessity).
For sufficiency let \(R\) denote the initial support of \(C\).
The same compression calculation gives \(f_C(f)=\mathrm t(R f^{\oplus n_0})+O(\beta_S(f))\) for the original width \(n_0\).
For a central projection \(f\) of \(M_N\), put \(a=\sum_{i=0}^{d-1}v^{-i} f v^i\) and \(p_j=\mathbf1_{[j,d]}(a)\) for \(1\le j\le d\).
All summands commute in \(Z(M_N)\), so \(a=\sum_j p_j\).
The translates of \(a\) also lie in this center.
For each \(s\in S\), counting the levels between the two integer values and using the coset corrections gives
\[
   \sum_j\operatorname{rk}[s,p_j]=\tau|s a s^{-1}-a|
                    \le d\beta_d(f).
\]
Thus (2) and the compression estimate at every \(p_j\) give
\[
 \begin{split}
 f_{C^{[J]}}(f)&\ge \mathrm t(R^{[J]} f^{\oplus d n_0})
       =\mathrm t(R a^{\oplus n_0})\\
       &\ge d r\,\tau(f)-O(d)\beta_d(f).
 \end{split}                                                        \tag{3}
\]
The first inequality bounds the trace of the compression of \(R^{[J]}\) to the indicated copies of \(f\) by its support rank, using \(\ker C^{[J]}=\ker R^{[J]}\).
The equality follows from the diagonal coset entries \(E_J(v^i R v^{-i})\), with \(E_J\) the entrywise trace-preserving expectation onto \(M_J\).

As in [C2079](Yin_C_A2079_v1.md#pencils-over-the-finite-index-subgroup), linearize \(C^{[J]}\) with identity summands and invertible group-ring operations to
\[
                  L=L_0+\sum_{g\in\mathcal G_d} L_g g
       \qquad (L_g,L_0\text{ over }\mathbb CN).
\]
Write \(n\) for its width and \(k=d\nu C=\nu L\).
The matrix sizes and the number of elementary operations are polynomially bounded in \(d\).
Indeed each original word gives at most \(d\) coset terms of bounded length in \(S_d^{\pm1}\).
Moving the kernel elements left gives kernel coefficients of bounded length in that same marking.
Each successive quotient letter introduces a triangular equation as in C2079.
The elimination uses a bounded number of elementary operations per fixed-length term, including unit pivots.
Commutator ranks with diagonal copies of \(f\) for these operations and \(L\) itself are bounded by a fixed polynomial in \(d\) times \(\beta_d(f)\), by the product rule.
For a column transformation \(T\), replacing \(Tf^{\oplus n}\) by \(f^{\oplus n}T\) costs at most this commutator rank.
Row operations preserve rank, and identity summands add their width times \(\tau(f)\).
In particular, for a fixed polynomial \(Q\),
\[
     f_L(f)\ge (n-k)\tau(f)-Q(d)\beta_d(f),
      \qquad \operatorname{rk}(L f^{\oplus n}-f^{\oplus\mathrm{rows}(L)} L)
                         \le Q(d)\beta_d(f).                        \tag{4}
\]
We may assume \(k>0\), since a zero kernel gives the conclusion at once.

### A pencil with the same free letters

Set \(M=\lfloor d/4\rfloor\) and let \(l=2^m\) be the least power of two at least \(d^{a_0}\), with a fixed sufficiently large integer \(a_0\).
We only need \(Mn,Mk\le l/2\) and that finitely many fixed polynomials in \(d\) times \(m/l\) tend to zero.
The precise use of this choice is given below.
In particular \(m=O(\log d)\) and \(4m+2M+1\le d+1\) eventually.

Use input coordinates \((x,z)\) of sizes \(n,l\) and output coordinates \((c,z',y)\) of sizes \(\mathrm{rows}(L),l,k\).
The \(c\) output is \(Lx\).
The constant coefficient for \((z',y)\) is \((z,0)\).
Assign the following other coefficients for \((z',y)\) to distinct letters \(g\in\mathcal G_d\), meaning that the indicated maps are applied after transport by \(g\).
Multiply these nonconstant lower coefficients by a common nonzero scalar sufficiently small that the block from \(z\) to \(z'\) is invertible in \(M_l(M_J)\), by the norm series about the identity.
Call the resulting whole pencil \(Y\).

1. Index the \(l\) coordinates by \(m\) bits.
   Use the \(2m\) selfadjoint involutions \(X\) given by flipping one bit or multiplying by its sign.
   For each \(X\) use two coefficients \(((I_l+X)z/2,0)\) and \(((I_l-X)z/2,0)\).
2. Let \(I\) denote a fixed set of \(l/2\) coordinates, with coordinate projection \(\pi_I\) extended by zero on the others.
   On \(M\) letters use \((\pi_I z+\iota_i x,0)\), with \(\iota_i\) the coordinate embeddings onto disjoint \(n\)-blocks \(B_i\) in \(I^c\).
   Write \(B_*=\bigcup_i B_i\).
3. On \(M\) further letters use \((\pi_I z,\pi_{K_i} z)\), with \(\pi_{K_i}\) extracting disjoint \(k\)-blocks \(K_i\) in \(I^c\).
   They may overlap the \(B_i\).
4. On one more letter use \((Dz,0)\), with a diagonal matrix \(D\) having \(l/2\) identity entries.
   If \(b>0\), distribute the remaining entries among all the \(bd\) indicated kernel generators in \(S_d\), each occurring at least \(\lfloor l/(2bd)\rfloor\) times.
   If \(b=0\) use the identity throughout.
   On every other letter use \((z,0)\).

We prove injectivity over \(U_J\).
Work first on finitely generated projection modules of right affiliated columns over \(U_N\).
For \(F\) in the input let \(W\) be the sum of the images of \(F\) under the constant coefficient and of \(\alpha_g F\) under each coefficient of \(g\), where \(\alpha_g\) is entrywise conjugation by \(g\).
All dimensions here are unchanged on extending a projection to \(U_J\).
By [C1003 (1)](Yin_C_A1003_v1.md#several-transport-relations) in the [setting of C2079 (8)](Yin_C_A2079_v1.md#pencils-over-the-finite-index-subgroup), it suffices to show
\[
                                \dim W\ge\dim F.                    \tag{5}
\]
The graph algebra has one vertex \(M_N\) and each lift transports this entire vertex.
A nonempty reduced word in the chosen free basis has zero expectation onto \(M_N\), giving the regular trace required by that formula.

### Paired projections and the boundary

Put \(X_0=\operatorname{pr}_x F\), \(x_0=\dim X_0\), \(H=\{z:(0,z)\in F\}\) and \(h=\dim H\), so \(\dim F=x_0+h\).
Let \(T\) be the sum of the images used for \(W\) with \(F\) replaced by \(0\oplus H\), projected onto \(z'\).
Thus \(H\subseteq T\) by the constant term, and \(\gamma=\dim T-h\ge0\).
Every vector before this last projection has \(c=0\).
For submodules write
\[
              \Delta(R,S)=\dim R+\dim S-2\dim(R\cap S).
\]
This is the rank of the difference of their orthogonal projections.

For a paired involution \(X\), transport by either lift preserves the dimension of the image of its corresponding constant projection applied to \(H\).
The two transported images in \(T\) are in the disjoint positive and negative eigenspaces.
The sum of their dimensions equals \(\dim(H+XH)\), since before transport the two projected images together span \(H+XH\).
It follows that \(\Delta(H,XH)\le2\gamma\).
Every product \(w\) of these involutions up to sign uses at most \(2m\) factors after reordering.
Thus \(\Delta(H,wH)\le4m\gamma\).

There is a projection \(p\in M_N\) with
\[
                       \Delta(H,p^{\oplus l})\le 4m\gamma.           \tag{6}
\]
Here and below an amplified projection also denotes its image.
Indeed minimize the average of \(\Delta(R,wH)\) over the finite group of products, as a function of \(R\).
This function is submodular since \(\dim(R\cap wH)\) is supermodular by the dimension formula.
It is continuous along monotone sequences by normality and the bound on changes by \(\Delta\).
A sequence with summable errors above the infimum gives a minimizer by taking the decreasing limit of the joins of its tails.
Submodularity bounds the error of each finite tail join by the sum of its errors, and monotone continuity gives the same bound for the infinite join.
Joins of two minimizers are minimizers, so taking successive joins of a sequence of minimizers approaching the supremal dimension yields the greatest minimizer.
It is invariant under the group.
The sign operators make its orthogonal projection diagonal and the flips make all diagonal entries equal.
Its average distance therefore equals its distance to \(H\), at most the value at \(R=H\), proving (6).

Put \(\delta=4m\gamma\).
For each \(g\), let \(D_g\) denote its coefficient from \(z\) to \(z'\) before the common scaling.
The image \(D_g\alpha_g H\) lies in \(T\).
Replacing \(H\) by \(p^{\oplus l}\) adds dimension at most \(\delta\) to this image after taking their sum.
As \(T\) adds at most \(\gamma+\delta\) over \(p^{\oplus l}\), the image \(D_g\alpha_g(p^{\oplus l})\) adds at most \(\gamma+2\delta\) over \(p^{\oplus l}\).
On a constant projection of rank \(a\) this increase is
\[
                 a\big(\tau(p\vee\alpha_g p)-\tau(p)\big)
                        =\tfrac a2\operatorname{rk}[g,p].
\]
The same lower bound holds from \(a\) identity coordinates of the diagonal coefficient, and \(a\) coordinates carrying \(w\in N\) give the bound with \(wg\) in place of \(g\).
Every ordinary constant projection has rank at least \(l/2\).
Using \(\operatorname{rk}[w,p]\le\operatorname{rk}[wg,p]+\operatorname{rk}[g,p]\) for the diagonal coefficient yields
\[
              \beta_d(p)\le R_0(d)m\gamma/l                           \tag{7}
\]
for a fixed polynomial \(R_0\), independent of the chosen exponent in \(l\).
Choose \(f\) from (1).
The triangle inequality gives
\[
             \operatorname{rk}(p-f)+\beta_d(f)
                        \le R_1(d)m\gamma/l                          \tag{8}
\]
for a fixed polynomial \(R_1\).
We use (6) at \(p\), since replacing \(p\) by \(f\) on all \(l\) coordinates could lose a polynomial multiple of \(\gamma\).

### Counting independent output dimensions

Write \(x_1=\dim((1-f)^{\oplus n}X_0)\), so the central cut \(fX_0\) has dimension \(x_0-x_1\).
Hereafter the amplifications of \(f\) are implicit.
The projection of \(W\) onto \(c\), extended to \(U_J\), contains \(LX_0\) because it contains the individual coefficient images.
The projection of \(fW\) onto \(c\) therefore contains \(fL(fX_0)\).
By (4) the kernel of \(L\) on \(f^{\oplus n}\) has dimension at most \(k\tau(f)+Q(d)\beta_d(f)\), and discarding the output outside \(f\) loses at most another \(Q(d)\beta_d(f)\).
Consequently
\[
             \dim\operatorname{pr}_c(fW)
                  \ge x_0-x_1-k\tau(f)-2Q(d)\beta_d(f).              \tag{9}
\]
The centrality of \(f\) in \(M_N\) gives \(fW\subseteq W\), even though \(W\) may couple \(c\) to the lower outputs.
We do not require \(f\) to be central in \(M_J\).

There is a subspace of \(W\) supported on \(y\) alone of dimension at least
\[
                              k\tau(p)-\delta/M.                     \tag{10}
\]
Indeed \(H\cap p^{\oplus l}\) restricted to vectors supported in \(I^c\) has codimension at most \(\delta\) in the copies of \(p\) on \(I^c\).
The sum of the codimensions of its projections to the disjoint \(K_i\) in the corresponding copies of \(p\) is at most \(\delta\), by containment in the product of those projections and the remaining coordinates.
Use a block of codimension at most \(\delta/M\).
The corresponding transported vectors give this dimension on \(y\), as both \(x\) and the \(I\)-coordinates vanish.

First use (9), all of \(T\) in the projection of \(W\cap\{c=0\}\) to \(z'\), and (10) in the kernel of that projection.
This gives
\[
          \dim W-\dim F\ge \gamma-x_1-\delta/M-E_1,\qquad
          E_1=2Q(d)\beta_d(f)+k\operatorname{rk}(p-f).               \tag{11}
\]

For a second count take the map
\[
                 \Lambda(c,z',y)=(1-f)\pi_{B_*}z'.
\]
For each of the \(M\) letters in part 2 the \(\pi_I z\) term vanishes under this restriction.
Thus \(\Lambda W\) contains \((1-f)\alpha_g X_0\) on the corresponding block, regardless of the accompanying \(c\) output.
Its dimension there is at least \(x_1-n\beta_d(f)\), by replacing \(f\) by \(\alpha_g f\).
The disjoint blocks give
\[
                      \dim\Lambda W\ge M(x_1-n\beta_d(f)).
\]
In the kernel of \(\Lambda\) on \(W\) use (9), since \(fW\) is in this kernel.
There is also the pure \(z'\) copy of \(H\) from the constant term, losing on restriction to this kernel at most
\[
                 \operatorname{rk}(\Lambda|_H)
                        \le\delta+Mn\operatorname{rk}(p-f)
\]
by (6) and the size of \(B_*\).
Finally (10) still contributes in the kernel with both \(c,z'\) zero.
The resulting estimate is
\[
 \begin{split}
 \dim W-\dim F&\ge (M-1)x_1-\delta-\delta/M-E_2,\\
 E_2&= E_1+Mn(\beta_d(f)+\operatorname{rk}(p-f)).
 \end{split}                                                        \tag{12}
\]
In particular no step counts the \(c\) part and the \(B_*\) part of one coefficient image as separate vectors of \(W\).

Choose the exponent in \(l\) large enough for \(Mn,Mk\le l/2\) and
\[
                  (2Q(d)+k+Mn)R_1(d)m/l\longrightarrow 0.
\]
Then \(E_1,E_2\le\gamma/8\) eventually, including at \(\gamma=0\).
Also \(\delta/M\le\gamma/8\) and \((M-1)/2\ge 4m+1\) eventually.
Use (11) if \(x_1\le\gamma/2\) and (12) otherwise.
This proves (5).

### Elimination and scope

Eliminate the invertible block from \(z\) to \(z'\) by a Schur complement.
Its inverse is rational by [Gram elimination in C1985](Yin_C_A1985_v1.md#linear-operations-and-rank-arithmetic).
This leaves an injective stack of \(L\) and \(k\) rational rows.
The rows give an isomorphism on \(\ker L\) by equality of the two dimensions and faithfulness of the trace.
Undo the invertible operations and identity summands as in [C2079](Yin_C_A2079_v1.md#removal-of-the-added-coordinates).
The [Gram projection and coset expansion there](Yin_C_A2079_v1.md#recovering-the-projection) recover the rational projection onto \(\ker C\), hence its diagonal block for \(A\).

The unresolved use of (1) is the passage from (9) to (12).
Without centrality the projection of \(W\) onto \(c\) can be large on the cut while the corresponding vectors of \(W\) have a nonzero component under \(\Lambda\).
Controlling the ranks of the commutators with the given coefficients alone gives no estimate here for that dependence in an arbitrary trial module.

The approximation is a genuine extra hypothesis even for torsion-free examples.
Take \(G=F_2\times N\) with \(N=\mathbb Z\wr\mathbb Z\), using the shift and a unit lamp as the two kernel generators.
Every nonidentity element of \(N\) has infinite conjugacy class.
A nontrivial pure lamp has infinitely many shifts, and conjugating a nonzero shift component by lamps at distinct sites changes the configuration by the corresponding translates of a nonzero difference of two lamps.
Thus \(Z(M_N)\) is scalar.
Use the Fourier representation of the lamps and take the projection onto the event that a strict majority of \(2j+1\) successive independent Haar circle coordinates are in a fixed semicircle.
Its trace is \(1/2\), and its distance in rank from either scalar projection is \(1/2\).
Only the shift in the kernel marking can move this projection.
The two majorities can differ only if the \(2j\) common bits tie, an event of probability \(\binom{2j}{j}4^{-j}\) tending to zero, for instance by the product of the factors \(1-1/(2i)\) for \(1\le i\le j\).
This violates (1) at every \(d\).
The separate direct-product theorem [C2072](Yin_C_A2072_v1.md#statement) still applies to the test on all projections of \(M_N\).

### When the numerical rank suffices despite almost invariant central projections

The central test in (2) is automatic at integer rank under the following additional hypothesis.
Assume there is a sequence of homomorphisms \(\phi_i:N\to\mathbb Z^{b_i}\), equivariant for the action of the two free lifts, where the corresponding action on each \(\mathbb Z^{b_i}\) has finite image.
Assume also that for every nonidentity element \(a\in N_{\rm fc}\), the image \(\phi_i(a)\) is nonzero for all sufficiently large \(i\).
Then for every group-ring matrix \(C\) of any rank,
\[
   \left|f_C(f)-\operatorname{rk}(C)\tau(f)\right|\le c_C\beta_S(f)
                      \qquad(f\in\operatorname{Proj}(Z(M_N))).        \tag{13}
\]
The proof of (13) does not require (1).

Fix one \(\phi_i\) and denote the finite image of the action by \(Q_i\), of order \(q\).
The chosen lifts split the free quotient.
For a character \(\chi\) of \(\mathbb Z^{b_i}\) use the unitary representation \(\rho_\chi\) on the basis \((e_t)_{t\in Q_i}\) given by
\[
  \rho_\chi(a)e_t=\chi(t^{-1}\phi_i(a))e_t\quad(a\in N),\qquad
  \rho_\chi(g)e_t=e_{\bar g t}\quad(g\text{ in the free section}).
\]
Here \(\bar g\) is the action of \(g\) on \(\mathbb Z^{b_i}\).
The semidirect product relation follows from equivariance.
Use normalized trace on this new matrix factor and the original summed trace on the sizes of \(C\).
Write \(\Theta_\chi\) for the trace-preserving embedding \(h\mapsto h\otimes\rho_\chi(h)\) of \(M_G\).
It is implemented from the constant amplification by the unitary sending \(\delta_h\otimes\xi\) to \(\delta_h\otimes\rho_\chi(h)\xi\).
In particular \(C_\chi=\Theta_\chi(C)\) has initial support \(R_\chi=\Theta_\chi(R)\), where \(R\) is the initial support of \(C\).

Keep \(E=f\otimes I_q\) fixed, with diagonal repetitions as required.
At the trivial character, \(\Theta_1(f)=E\) since the representation is trivial on \(N\).
Thus the rank of \(C_1 E\) is \(f_C(f)\).
For almost every \(\chi\) in Haar measure,
\[
                         f_C(f)\le\operatorname{rk}(C_\chi E).        \tag{14}
\]
Indeed the entries are Laurent polynomials in the torus coordinates with bounded operator coefficients.
Starting at the trivial character, vary one coordinate at a time and apply [C22](Yin_C_A0022_v1.md#simultaneous-generic-rank-and-degeneration) and Fubini.
Rank is measurable by approximating the support trace of the positive Gram matrix by traces of continuous functions.

Uniformly in \(\chi,i\),
\[
            \operatorname{rk}(C_\chi E)
                    \le \mathrm t(R_\chi E)+c_C\beta_S(f).           \tag{15}
\]
In fact the left side is the support rank of \(ER_\chi E\).
Its excess over the trace is at most the rank of \(ER_\chi E-(ER_\chi E)^2\), hence at most the rank of \([R_\chi,E]\).
This commutator has rank at most twice that of \(R_\chi E(I-R_\chi)\) by the two adjoint blocks.
Left multiplication by \(C_\chi\) preserves this last rank and gives
\[
             (C_\chi E-E C_\chi)(I-R_\chi)
\]
with the appropriate output repetition of \(E\).
The rank of \(C_\chi E-E C_\chi\) is bounded by a constant times \(\beta_S(f)\) by the fixed words of \(C\) and the product rule.
Tensoring each word commutator by a unitary of size \(q\) does not increase its rank with the normalized trace.

Finally, on the Fourier coefficient at \(a\in N_{\rm fc}\) the normalized matrix trace of \(\Theta_\chi\) multiplies that coefficient by \(q^{-1}\sum_{t\in Q_i}\chi(t^{-1}\phi_i(a))\).
Its character average is \(\mathbf1_{\{\phi_i(a)=0\}}\).
Thus averaging \(\mathrm t(R_\chi E)\) over \(\chi\) and letting \(i\) tend to infinity gives \(\operatorname{rk}(C)\tau(f)\).
Indeed the Fourier coefficients of \(f\) vanish off \(N_{\rm fc}\), and on each diagonal entry the products of the Fourier coefficients of \(R\) and the conjugated coefficients of \(f\) are absolutely summable by Cauchy–Schwarz.
Integrating (14)–(15) yields the upper bound in (13).
Apply it to \(1-f\) and use \(\operatorname{rk}(C)\le f_C(f)+f_C(1-f)\) for the lower bound.

Consequently under (1) and this separation hypothesis, a projection onto a group-ring kernel is rational exactly when the negative rank modulo \(\mathbb Z\) occurs among group-ring matrix ranks on \(G\).
In particular every rational numerical rank suffices, by taking a suitable number of copies.
For the example above choose \(H\) with every nonidentity conjugacy class infinite.
Then \(N_{\rm fc}=\mathbb Z^{(\mathbb Z)}\), since a nontrivial first lamp has infinitely many conjugates at its position.
Use \(\phi_i\) given by ignoring the first factor and summing the integer lamps by residue class modulo \(i\).
The action is cyclic on these \(i\) coordinates and the support of any fixed nonzero lamp configuration has distinct residues for large \(i\).
This gives the numerical criterion for all matrices on that group, including those using both lifts, with no conjugation gap on the full kernel.
The existence of all negative rank residues remains open in this argument.

## Current assessment

[Selected decision](#decision-reviewed-central-comparison)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T13:27 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact central test for the existence of a complementary matrix and recovery under (1), finite-index and rational inputs, sufficient gaps, examples and the additional numerical criterion (13). |
| argument | [Argument](#argument) | The two gap arguments, transfer (3)–(4), estimates at the vertex including both independent counts (9)–(12), elimination, failure of (1) and the finite-dimensional twists in (13)–(15). |
| dependency | [C2071](Yin_C_A2071_v1.md#decision-reviewed-complementary-ranks) | Boundary comparison, compressed initial supports, opposite class of a rational kernel projection and invariance under rational operations. |
| dependency | [C1985](Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Schur presentation, Gram elimination and passage to the regular closure. |
| dependency | [C2079](Yin_C_A2079_v1.md#decision-reviewed-free-quotients) | Coset representations, linearization, removal and descent by the identity column, and the conjugation estimate on free orbits. |
| dependency | [C131](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Equivalence with deletion for finitely generated torsion-free groups. |
| dependency | [C1003](Yin_C_A1003_v1.md#decision-reviewed-transports) | Single vertex formula (1) for the pencil including all free letters. |
| dependency | [C22](Yin_C_A0022_v1.md#decision-exposed-coefficients) | Generic rank in each twist coordinate. |
| support | [C2084](Yin_C_A2084_v1.md#decision-reviewed-comparison-on-cuts) | Paired projections and submodular estimate (3), repeated independently here. |
| support | [C2080](Yin_C_A2080_v1.md#passing-to-subgroups-and-arranging-the-letters) | Gap comparison with the earlier criterion and the permutation averaging argument, repeated here. |
| support | [C2072](Yin_C_A2072_v1.md#statement) | Separate direct product test for the example where (1) fails. |

### Decision reviewed-central-comparison

| Field | Value |
| --- | --- |
| date | 2026-12-27T13:35 |
| status | proved |
| reason | I accept the equivalence with the central test under (1), the gap criteria, the examples and the conditional numerical comparison. The second count uses centrality in the vertex to control the shared output. The twisting estimate itself is independent of (1). |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact central test for the existence of a complementary matrix and recovery under (1), finite-index and rational inputs, sufficient gaps, examples and the additional numerical criterion (13). |
| argument | [Argument](#argument) | The two gap arguments, transfer (3)–(4), estimates at the vertex including both independent counts (9)–(12), elimination, failure of (1) and the finite-dimensional twists in (13)–(15). |
| dependency | [C2071](Yin_C_A2071_v1.md#decision-reviewed-complementary-ranks) | Boundary comparison, compressed initial supports, opposite class of a rational kernel projection and invariance under rational operations. |
| dependency | [C1985](Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Schur presentation, Gram elimination and passage to the regular closure. |
| dependency | [C2079](Yin_C_A2079_v1.md#decision-reviewed-free-quotients) | Coset representations, linearization, removal and descent by the identity column, and the conjugation estimate on free orbits. |
| dependency | [C131](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Equivalence with deletion for finitely generated torsion-free groups. |
| dependency | [C1003](Yin_C_A1003_v1.md#decision-reviewed-transports) | Single vertex formula (1) for the pencil including all free letters. |
| dependency | [C22](Yin_C_A0022_v1.md#decision-exposed-coefficients) | Generic rank in each twist coordinate. |
| support | [C2084](Yin_C_A2084_v1.md#decision-reviewed-comparison-on-cuts) | Paired projections and submodular estimate (3), repeated independently here. |
| support | [C2080](Yin_C_A2080_v1.md#passing-to-subgroups-and-arranging-the-letters) | Gap comparison with the earlier criterion and the permutation averaging argument, repeated here. |
| support | [C2072](Yin_C_A2072_v1.md#statement) | Separate direct product test for the example where (1) fails. |
| review | [R2052](../audits/reviews/Yin_R_A2052_v1.md#finding) | Independent review of both dimension counts, the character argument, examples and the stated dependencies. |

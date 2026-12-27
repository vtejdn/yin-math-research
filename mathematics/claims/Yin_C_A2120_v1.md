---
author: Yin
---

# Sublinear support of selfadjoint powers, height gaps and finite spectrum

I obtained this argument as a delegated researcher for Yin on 27 December 2026 UTC for the torsion-free questions of [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions).
The starting point is a restriction on the gaps between occupied heights in a **single** selfadjoint power.
This uses a trace pairing with the part above a gap.
The coefficients at any one height can lie in an arbitrary finite von Neumann algebra.

The resulting growth alternative applies, for example, on extensions of groups admitting the subgroup chains below by finitely generated free abelian groups.
The groups in the kernel can be nonabelian.
The argument needs no preliminary sparsity test on polynomials as in [C2037](Yin_C_A2037_v1.md#statement) or abelian coset cover as in [C2042](Yin_C_A2042_v1.md#statement).
It does reuse the [Laurent recurrence argument of C2042](Yin_C_A2042_v1.md#a-linear-gap-for-laurent-recurrences) on individual columns after passage to subgroup characters.
The unrestricted torsion-free questions remain open.

## Statement

Use left convolution, the group trace summed on matrix diagonals, augmentation \(\varepsilon\) and the omitted-zero logarithm of the Task.
Let \(X=X^*\in M_k(\mathbb CG)\), \(S_n=\operatorname{supp}X^n\) after collecting the matrix coefficients, and \(b_n=|S_n|\).
Include \(S_0=\{e\}\).
The hypothesis to test is
\[
             b_{n_j}=o(n_j),\qquad 1\le n_1<n_2<\cdots .             \tag{1}
\]
We obtain the following restrictions.

* For any homomorphism \(\chi:G\rightarrow\mathbb Z\), let \(d=\max_{g\in S_1}|\chi(g)|\), using zero for empty supports.
  At every \(n\ge1\) consecutive values in \(\chi(S_n)\) have gaps at most \(2d\).
  In particular, if \(X\ne0\),
  \[
                 \max_{g\in S_n}|\chi(g)|
                 \le d\bigl(|\chi(S_n)|-1\bigr)\le d(b_n-1).         \tag{2}
  \]
  If \(\chi\) is onto and the division closure of \(\mathbb C[\ker\chi]\) in its affiliated algebra is a division ring, (1) gives the bound \((k-1)d\) for the left side at **every** \(n\).
  There is also a [finite compression for the logarithm](#a-compression-to-the-kernel).
* Let \(J\le G\) admit a chain
  \[
     J=J_0\ge J_1\ge\cdots,\qquad
     [J_i:J_{i+1}]<\infty,\quad \bigcap_i J_i=\{e\},                 \tag{3}
  \]
  where \(J_{i+1}\) is normal in \(J_i\) and \(J_i\rightarrow J_i/J_{i+1}\) factors through a torsion-free abelian quotient of \(J_i\).
  Suppose
  \[
            \sup_{p\in G/J}\left|\bigcup_{n\ge0}S_n p\right|<\infty. \tag{4}
  \]
  Then (1) forces finite spectrum, hence even \(\bigcup_n S_n\) is finite.
  Condition (4) includes \(J\) of finite index and \(J\) normal with all powers in finitely many \(J\)-cosets.
* In particular, if \(J\) as in (3) is normal with \(G/J\cong\mathbb Z^r\) for some finite \(r\ge0\), the conclusion holds **without assuming (4)**.
  Indeed, \(J\) is locally indicable.
  For any nontrivial finitely generated subgroup of \(J\), the last \(J_i\) containing it gives a nontrivial image in the torsion-free abelian quotient in (3).
  That image is finitely generated and therefore maps onto \(\mathbb Z\).
  The kernels of the coordinate homomorphisms from \(G\) are locally indicable too, by projecting a finitely generated subgroup first to \(\mathbb Z^r\).
  The division hypothesis for each coordinate follows from [C513, part 1](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms).
  Thus the height bounds in the first assertion give (4) in the box of radii \((k-1)d\) for the respective coordinates.

For any torsion-free \(G\) where the argument gives finite spectrum, the following consequences hold.
Write \(p_X(t)=\det(tI_k-\varepsilon X)\).
Then
\[
      p_X(X)=0,\qquad \bigcup_{n\ge0}S_n=\bigcup_{j=0}^{k-1}S_j.
                                                                       \tag{5}
\]
Indeed the spectral projections are polynomials in \(X\) by interpolation.
By [C400 (1)](Yin_C_A0400_v1.md#noncommutative-coefficients) their regular traces equal the matrix traces of their augmentations.
Each nonzero projection thus has nonzero augmentation by faithfulness, and applying augmentation to the spectral decomposition gives identical spectral laws with the summed traces.
This proves (5) by polynomial division.
In particular, for a rectangular integral matrix \(A\) and \(X=A^*A\) under this test, including arbitrary kernels,
\[
                 \boxed{\mathcal P_G(A)=\mathcal P(\varepsilon A)
                                      \ \ge\ 0.}                     \tag{6}
\]
The right side sums the logarithms of the positive singular values in finite dimensions.
Twice this logarithm is the logarithm of the absolute value of the lowest nonzero coefficient of \(p_X\), a nonzero integer.
This includes the zero matrix.

Thus, in these classes, failure of (5) forces \(\liminf b_n/n>0\).
The sign in (6) is uniform independently of the size, coefficient sum, index and widths.
It concerns the inputs satisfying (1).
The locally indicable case already has [C1271 (3)](Yin_C_A1271_v1.md#statement) without (1), which does not by itself give (5) or (6).

## Argument

### A gap in one power

Work more generally with a Laurent polynomial \(T(z)=\sum_{|a|\le d}T_a z^a\) over a finite von Neumann algebra with a faithful finite trace \(\tau\).
Use the central variable \(z\) with \(z^*=z^{-1}\), assume \(T=T^*\) and let \(\mathrm t\) be the trace of the constant coefficient.
Define the derivation by \(\partial z^a=a z^a\) and by setting it to zero on the coefficient algebra.
Then \(\partial T\) is skew-adjoint.
The pairing \(\mathrm t(U^*V)\) is the sum of the coefficient pairings at equal exponents.

Suppose a gap larger than \(2d\) separates \(T^n=Y+Z\) into an upper and a lower part, with all heights of \(Y\) strictly above \(d\).
It suffices to exclude this case.
The support is symmetric, so any excessive gap on the negative side has a reflected one on the positive side, and a gap across zero has opposite endpoints.
The commutators with \(T\) of the two parts have disjoint possible supports.
Their sum is zero, so \(Y\) and \(Y^*\) commute with \(T\).
Moreover \(TY\ne0\), since \(Y^*T^n\) has strictly positive trace \(\mathrm t(Y^*Y)\).
Consequently
\[
 \begin{aligned}
 0&<\sum_a a\,\tau\big((TY)_a^*(TY)_a\big)\\
  &=\mathrm t\big((TY)^*\,\partial(T^{n+1})\big)\\
  &=(n+1)\mathrm t\big(Y^* T^{n+1}\partial T\big)\\
  &=(n+1)\mathrm t\big(Y^* T Y\,\partial T\big).
 \end{aligned}                                                       \tag{7}
\]
The first equality uses disjointness of \(TY,TZ\) and positivity of all heights of \(TY\).
The second uses the product rule and cyclically moves each power of \(T\) across \((TY)^*\).
In the last line the term \(Y^*TZ\partial T\) has zero constant coefficient by the gap.
The last trace is purely imaginary, since \(Y^*TY\) is selfadjoint and \(\partial T\) is skew-adjoint.
This contradiction proves the gap bound.
By symmetry the total width is twice the maximal absolute height.
Substitute \(T(z)=\sum_g z^{\chi(g)}X_g g\) in the regular matrix algebra to get (2), since distinct labels there are linearly independent.
The factor \(2d\) for a gap is attained by \(T=z^d+z^{-d}\) for \(d>0\).

#### A further test using tracial representations

Write \(D_n\) for the largest absolute height in \(T^n\), \(h_n\) for the number of heights and \(R=\sup_{|z|=1}\|T(z)\|\).
If \(T\ne0\), for each \(m,n\ge1\) every exponent \(a\) occurring in \(\tau(T(z)^m)\) satisfies
\[
                  |a|\le mD_n/n\le md(h_n-1)/n.                    \tag{8}
\]
Indeed every Laurent coefficient of \(T^n\) has norm at most \(R^n\) by circle integration.
For \(z\ne0\) put \(V=T(z)\), so
\[
      \|V^n\|\le h_n R^n \max(|z|,|z|^{-1})^{D_n}.
\]
For \(u>\|V^n\|^{1/n}\) the series \(B=\sum_{l\ge0}u^{-2l}(V^*)^l V^l\) converges in norm by grouping in blocks of \(n\).
It satisfies \(B\ge I\) and \(V^*BV=u^2(B-I)\).
Hence \(B^{1/2}VB^{-1/2}\) has norm at most \(u\), giving \(|\tau(V^m)|\le \tau(I)u^m\) by similarity.
Take the infimum in \(u\) and compare the growth at infinity and at zero to obtain (8).

For any unitary representation of \(G\) in a finite tracial von Neumann algebra one may replace \(g\) in the substitution for (2) by its image.
The powers then use at most \(b_n\) heights.
Thus (1) makes **all** the tracial moments constant under the character twist.
A nonzero exponent in even one such moment gives the linear lower bound (8) at every time.
This conclusion needs no division hypothesis.

#### A commuting observation

A similar gap estimate holds for \(P T^n\) with \(n\ge1\) if \(P=P^*\) is a fixed Laurent matrix commuting with \(T\), now with \(d\) replaced by \(d+p\), where \(p\) bounds the absolute heights of \(P\).
Indeed a larger gap splits \(V=P T^n=Y+Z\) as above, and \(Y,Y^*\) commute with both \(T\) and \(P\).
One has \(PTY\ne0\), since otherwise \(Y^*TP=0\) would give \(Y^*V=0\).
The strictly positive first moment of the squared coefficient norms of \(PTY\) equals
\[
 \begin{aligned}
 \mathrm t\big((PTY)^*\,\partial(P^2T^{n+1})\big)
  &=2\,\mathrm t\big(Y^*T^2P V\,\partial P\big)
      +(n+1)\mathrm t\big(Y^*T P^2 V\,\partial T\big).
 \end{aligned}
\]
This follows by cyclically grouping the two derivatives of \(P\) and the \(n+1\) derivatives of \(T\).
In both terms \(V\) can be replaced by \(Y\) since all intervening and final shifts total at most \(2(d+p)\) in absolute value.
Both resulting traces are purely imaginary, giving the contradiction.
This covers singular \(P\) as well.

### From sublinear heights to bounded heights

Let \(H=\ker\chi\) for the epimorphism in (2), and write \(D\) for the division closure there, assumed to be a division ring.
Take a lift \(s\) of one in \(G\).
Its conjugation acts on \(D\), since it preserves the group algebra and extends via the unitary permutation of the group basis to the affiliated algebra.
Embed \(\mathbb CG\) by its distinct cosets in the skew Laurent series division ring over \(D\) in \(s\), allowing series bounded above in degree.
Here \(s a=(s a s^{-1})s\).
Multiplication adds top degrees of nonzero elements, and a nonzero series is inverted by removing its leading monomial and using the geometric series in strictly negative degrees.
This is the formal construction of the [cyclic coordinates in C513](Yin_C_A0513_v1.md#division-by-the-height-variable-after-cancelling-the-constant) with the orientation reversed.
No evaluation of an infinite series as an operator is used.

Assign degree \(-\infty\) to zero and take the maximum degree of the coordinates for a column.
Fix a standard column \(v\).
Over this division ring take the first right linear dependence
\[
             X^l v=\sum_{i=0}^{l-1} X^i v\,a_i,\qquad 1\le l\le k .
\]
I claim all \(a_i\) have degree at most zero.
Otherwise put \(r=\max_{i<l}\deg(a_i)/(l-i)>0\) and let \(i_0\) be the smallest maximizing index.
On the cyclic span put
\[
                  w\left(\sum_{i<l}X^i v\,c_i\right)
                                =\max_{i<l}(ir+\deg c_i).
\]
For \(n\ge i_0\) one has \(w(X^n v)=nr\) and all maximizing positions are at least \(i_0\).
At \(n=i_0\) this holds directly.
Multiplication by \(X\) shifts all positions except the last one up by one and sends the last coefficient \(c_{l-1}\) to the list \((a_i c_{l-1})_i\).
The weight increases by at most \(r\).
If the last position maximizes, its contribution at \(i_0\) has the new maximal weight and cannot be cancelled by a shift from below \(i_0\).
If it does not maximize, a shifted maximal contribution survives.
In either case no maximal term occurs below \(i_0\).
This proves the assertion by induction.

Extend the cyclic basis to a basis of the full column space.
The fixed inverse basis matrix then bounds \(w(X^n v)\) from above by the degree of \(X^n v\) plus a constant independent of \(n\).
This contradicts (1) and (2) along \(n_j\).
Hence all \(\deg a_i\le0\), so the dependence and its left multiples by powers of \(X\) bound every column degree by the maximum in its first \(l\) iterates.
That maximum is at most \((k-1)d\).
Selfadjointness supplies the same bound at the opposite end.
For \(P=P^*\in M_k(\mathbb CG)\) commuting with \(X\), suppose instead that \(|\operatorname{supp}P X^{n_j}|=o(n_j)\).
The commuting observation applied with both matrices twisted by \(\chi\) gives sublinear heights along these times.
Start the cyclic argument at each nonzero column \(v\) of \(P\), using \(X^nP=PX^n\).
The resulting absolute heights of all \(P X^n\) are bounded by \(p+(k-1)d\).

#### A version for discrete ranks

For (4) in one cyclic direction one can replace the division hypothesis by discreteness of the regular ranks of matrices over \(\mathbb CH\), all in \(q^{-1}\mathbb Z\) for one positive integer \(q\).
This argument gives no prescribed width.
Let \(D_n=\max_{g\in S_n}|\chi(g)|\) as in (2), and exclude \(X=0\).
Since \(D_{i+j}\le D_i+D_j\), (1) and (2) give \(D_n=o(n)\) at all times by division with remainder by a fixed \(n_j\) and then taking \(j\) large.
In particular \(E_n=\max_{0\le i\le n}D_i=o(n)\).
The closed span of \(X^i\ell^2(H)^k\) for \(0\le i\le n\) lies in the heights between \(-E_n\) and \(E_n\).
Its dimension over the group von Neumann algebra of \(H\) is the regular rank of the concatenation of the corresponding block columns over \(\mathbb CH\), at most \(k(2E_n+1)\).
Every strict increase of these nested spans costs at least \(1/q\), by faithfulness of the trace on a common finite list of heights and the discrete ranks.
Hence a pair of successive spans coincide.
The first of that pair is invariant under \(X\) by boundedness, so every later power on the initial block stays in the same finite list of heights.

#### A compression to the kernel

When the heights stay in \([-D_*,D_*]\), let \(F=\{-D_*,\ldots,D_*\}\) with \(D_*\) a nonnegative integer.
Use the unitary identifications \(\delta_h\mapsto\delta_{s^i h}\) from \(\ell^2(H)\) to the cosets \(s^iH\).
Compress \(X\) to their sum over \(i\in F\), obtaining \(W\in M_{k|F|}(\mathbb CH)\).
Its \(i,j\) block uses \(X_g\) at \(s^{-i}g s^j\) exactly when \(\chi(g)=i-j\).
In particular, integral coefficients are preserved and \(\|W\|_{\ell^1}\le |F|\|X\|_{\ell^1}\).

Every power applied to a column at height zero is unchanged by the compression, by induction using the height bound at every time.
For \(X\ge0\), the spectral measure summed at that height for \(W\) thus equals the regular spectral measure of \(X\), by polynomial approximation on a common compact interval.
It is dominated by the full summed measure of \(W\), of which the other heights give the remaining positive measures.
Using zero for the logarithm at zero yields
\[
            \mathcal P_G(X)\ \ge\
            \mathcal P_H(W)-k(|F|-1)\log\max(1,\|X\|).                \tag{9}
\]
Indeed the other measures have mass \(k(|F|-1)\) and support in \([0,\|X\|]\).
One can first truncate the logarithm from below on the positive half-line and then use monotone convergence on its negative part.
For \(X=A^*A\) divide by two to bound \(\mathcal P_G(A)\).
This transfers an individual bound on the kernel group even outside (3).
The displayed bound alone is uniform in the original complexity only with additional control of the width and uniform bounds on the kernel inputs.

### Lifting a polynomial identity by a subgroup character

Assume (3) and (4).
For \(K\le G\) use the permutation representation \(\pi_K\) on the left cosets \(G/K\), acting on \(k\) copies for matrices.
At \(J\), the orbit of each coordinate column under \(\pi_J(X)\) stays on a set of cosets of uniformly bounded size by (4).
Compress to that set.
These compressions, up to ordering of the cosets, run through only finitely many matrices, since each numerical block is a sum of a subset of the fixed \(X_g\).
Their characteristic polynomials have a common nonzero multiple \(q\).
All powers on the starting column are exact in the compression, so
\[
                            q(\pi_J(X))=0.                            \tag{10}
\]
For each \(J_i\), the same orbit bound is finite after multiplication by \([J:J_i]\), by projection of cosets.
Only the initial identity needs a uniform bound in (4).

Suppose (10) holds with \(K=J_i\) in place of \(J\).
Write \(K'=J_{i+1}\) and choose an epimorphism \(\eta:K\rightarrow C\) to a torsion-free abelian group through which \(K\rightarrow K/K'\) factors.
For coset representatives \(r_p\) of \(p\in G/K\) put
\[
              h(g,p)=r_{gp}^{-1}g r_p\in K.
\]
Use the matrices over \(\mathbb C[C]\) given on coset columns by
\[
              g:e_p\longmapsto e_{gp}\,\eta(h(g,p)).
\]
These multiply correctly since \(h(ag,p)=h(a,gp)h(g,p)\), and taking inverses gives adjoints.
They have finite support in each row and column.
Denote by \(U\) the resulting matrix for \(X\).
The support assertion for the column starting at any \(p\) holds already over this group algebra,
\[
      U^n e_{p,j}\text{ is supported on }
                 F_p=\bigcup_{l\ge0} S_l p\text{ in its coset coordinate}.
\]
Here \(e_{p,j}\) denotes one coordinate column at \(p\).
Also the number of group labels in \(C\) occurring in this column is at most \(b_n\), since each \(g\in S_n\) contributes only one such label.

Fix a character \(\psi\) of \(K/K'\), viewed on \(C\).
I show that \(q\) also kills the matrix specialized at \(\psi\) on every starting column.
Fix \(v=e_{p,j}\) and write \(F=F_p\).
For this column use the finite compression \(U_F\), which computes \(U^n v\) exactly at all times.
Let \(C_0\le C\) be generated by all labels occurring in the columns of \(U\) over \(F\), including the entries going outside \(F\).
This is a finitely generated free abelian group.
On a basis write the values of \(\psi\) as powers of one root of unity \(\zeta\).
The exponents define a homomorphism \(a:C_0\rightarrow\mathbb Z\) with \(\psi(c)=\zeta^{a(c)}\).
Substitute \(c\mapsto z^{a(c)}\) in \(U_F\), obtaining a Laurent matrix \(B(z)\), selfadjoint on the circle.
Use the same substitution in the full columns over \(F\), obtaining \(L(z)\) with finite row support.
Then
\[
                 L(z) B(z)^n v=B(z)^{n+1}v                           \tag{11}
\]
with zero extension on the right, and \(B(z)^n v\) uses at most \(b_n\) monomials.
These facts follow from the identities over \(\mathbb C[C]\) before the substitution, since the finite-column recursions use only \(C_0\).

#### The eigenvalues seen by the column

Over \(\mathbb C(z)\) consider the cyclic span of \(v\) under \(B(z)\).
Each nonzero root \(\beta\) of the cyclic minimal polynomial satisfies
\[
                     \beta^u=c z^a\qquad
                  (u\ge1,\ c\in\mathbb C^\times,\ a\in\mathbb Z)     \tag{12}
\]
by the [one-root calculation of C2042](Yin_C_A2042_v1.md#the-width-of-a-power-of-one-root), checked in [R2009](../audits/reviews/Yin_R_A2009_v1.md#the-recurrence-and-passage-to-lower-rank).
Indeed the generating series is \((I-tB(z))^{-1}v\), and \(b_{n_j+c'}\le b_{n_j}b_{c'}=o(n_j)\) for every fixed \(c'\ge0\).
Removing the nilpotent part by an initial shift leaves all nonzero roots of the cyclic system.
These are precisely the rational recurrence and sparsity hypotheses used in that calculation.

The irreducible polynomial of \(\beta\) divides both the characteristic polynomial of \(B(z)\) and \(t^u-cz^a\).
Away from finitely many exceptional circle points these divisibilities specialize with unchanged degree of the monic factor.
Its roots there are real by selfadjointness, forcing \(cz^a\) to be real on this set.
Hence \(a=0\) and \(\beta\) is constant.
All roots of the cyclic minimal polynomial, including a possible zero, are therefore constants.

Let \(\Lambda\) be their finite set.
This minimal polynomial kills \(v\) identically as a Laurent vector.
On the circle its square-free part also kills \(v\), by the spectral theorem for the numerical selfadjoint matrix.
For each \(\lambda\in\Lambda\) the interpolation vector
\[
          v_\lambda(z)=
             \prod_{\mu\in\Lambda\setminus\{\lambda\}}
                        \frac{B(z)-\mu}{\lambda-\mu}\,v
\]
is Laurent and on the circle satisfies \(L(z)v_\lambda(z)=\lambda v_\lambda(z)\) by (11), with the same zero extension.
If it is nonzero at \(\zeta\), it is nonzero on a sequence of circle points approaching one.
Normalize on this sequence and take a convergent subsequence in the finite-dimensional space over \(F\).
Its unit limit is a \(\lambda\)-eigenvector of the full \(\pi_K(X)\), since \(L(1)\) gives the full columns there.
This argument allows \(v_\lambda(1)=0\).
Thus \(q(\lambda)=0\) by the induction hypothesis.
Summing the interpolation vectors at \(\zeta\) proves the asserted identity on \(v\).

#### Passage to the regular representation

Identify a coset over \(p\) in \(G/K'\) with its coordinate in \(K/K'\) using \(r_p\).
Then \(g\) acts by the shift to \(gp\) and left multiplication by the class of \(h(g,p)\) in the finite abelian fibre.
Finite Fourier decomposition splits \(\pi_{K'}(X)\) as the sum of the specializations just treated, so \(q(\pi_{K'}(X))=0\).
Induction proves this for every \(J_i\).
For the finite set of labels of \(q(X)\), all cosets \(gJ_i\) of distinct labels are distinct at some common stage by the trivial intersection and nesting.
Applying \(q(\pi_{J_i}(X))\) at the identity coset gives \(q(X)=0\).
This proves finite spectrum and hence bounded union of supports by polynomial division.

### Other consequences and the remaining obstruction

For a scalar \(X\) with \(d>0\), let \(a\) be its part of height \(d\).
Whenever \(a^n\ne0\), the height \(nd\) occurs, so (2) forces \(b_n\ge n+1\).
Consequently (1) forces a nonzero nilpotent \(a\).
If \(n\) is its nilpotence order, the two nonzero elements \(a s^{-d}\) and \(s^d a^{n-1}s^{-nd}\) of \(\mathbb CH\) have product zero.
For an integral input these are integral zero divisors.
This conclusion uses an epimorphism and no rank hypothesis.

There is also a finite test on an arbitrary group.
If a homomorphism to a torsion-free group satisfying the third assertion sends \(p_X(X)\) to a nonzero matrix, then \(\liminf b_n/n>0\).
Indeed the homomorphism preserves augmentation and cannot increase the support counts, so the contrary would give (5) in the image.
One only needs a target on which that single polynomial survives.

For an example of a nonabelian \(J\) in (3), take
\[
        J=\mathbb Z\wr\mathbb Z
          =\mathbb Z[t,t^{-1}]\rtimes\mathbb Z
\]
with the shift acting by multiplication by \(t\) on the additive lamp group.
At stage \(i\) use the subgroup of pairs \((f,m)\) with \(m\) divisible by \(2^i\), and for \(i\ge1\) require all sums of coefficients of \(f\) on residue classes modulo \(2^{i-1}\) to be divisible by \(2^i\).
These are finite-index conditions and the shift by \(m\) preserves the indicated classes.
They are nested by summing adjacent levels of the residue partition.
On the \(i\)-th group the height and all coefficient sums modulo \(2^i\) in the **exponents** give a homomorphism to a free abelian group, since the shifts are multiples of \(2^i\).
Reducing all its integer values modulo \(2^{i+1}\) cuts out the next subgroup.
The intersection is trivial since finitely many exponents eventually occupy distinct classes.
No finite-index subgroup of \(J\) is abelian, since it contains nonzero powers of the shift and of the lamp at the origin.
Thus the third assertion applies to every semidirect product of this \(J\) by \(\mathbb Z\), with no condition on the action.

The first obstruction to iterating the height proof occurs on groups with no characters on the relevant subgroups.
Even when a first height is available, (9) gives equality of the observed spectral law on one starting block, whereas powers of the compression can behave differently at the boundary.
The gap argument (7) uses the entire power in the commutation step.
For a further descent the discriminating question is whether it has an analogue for the heights of a **single observed column** \(T^n v\) of a selfadjoint group-ring matrix \(T\), under sublinear support of that column and a division ring on the height kernel.
The character lifting above treats such a column for numerical Laurent matrices.
The extension to a noncommutative kernel, or an example where the column has unbounded heights under these hypotheses, would decide whether the same argument can continue down successive infinite cyclic quotients.

## Current assessment

[Selected decision](#decision-reviewed-height-gaps)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T19:09 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The single-power gap, height bounds, finite spectrum criterion (1)–(5), sign (6), and all extensions in the proof for traces, observations, discrete ranks, scalar inputs and the given examples. |
| argument | [Argument](#argument) | Trace derivative (7), character moments, cyclic columns in the skew series ring, compression (9), induction over finite-index subgroups and specialization of the cyclic system (10)–(12). |
| dependency | [C2042](Yin_C_A2042_v1.md#decision-reviewed-finite-coset-test) | Laurent cyclic recurrence: a nonzero root under sublinear sparsity on a subsequence and its fixed shifts has a monomial power. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Division for locally indicable groups and the multiplication convention in skew Laurent coordinates. |
| dependency | [C400](Yin_C_A0400_v1.md#decision-reviewed-controlled-trace) | Equality of regular and augmented traces of group-ring idempotents on torsion-free groups. |
| support | [C1271](Yin_C_A1271_v1.md#statement) | Previous uniform logarithmic lower bound in the locally indicable case. |
| support | [C2037](Yin_C_A2037_v1.md#statement) | Earlier finite test using sparse independent polynomial observations. |

### Decision reviewed-height-gaps

| Field | Value |
| --- | --- |
| date | 2026-12-27T19:15 |
| status | proved |
| reason | I accept the height estimate, both versions of boundedness, the finite spectrum test and its torsion-free integral consequences. The argument does not require the discrete-rank assumption for (2) or the finite-index induction. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The single-power gap, height bounds, finite spectrum criterion (1)–(5), sign (6), and all extensions in the proof for traces, observations, discrete ranks, scalar inputs and the given examples. |
| argument | [Argument](#argument) | Trace derivative (7), character moments, cyclic columns in the skew series ring, compression (9), induction over finite-index subgroups and specialization of the cyclic system (10)–(12). |
| dependency | [C2042](Yin_C_A2042_v1.md#decision-reviewed-finite-coset-test) | Laurent cyclic recurrence: a nonzero root under sublinear sparsity on a subsequence and its fixed shifts has a monomial power. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Division for locally indicable groups and the multiplication convention in skew Laurent coordinates. |
| dependency | [C400](Yin_C_A0400_v1.md#decision-reviewed-controlled-trace) | Equality of regular and augmented traces of group-ring idempotents on torsion-free groups. |
| support | [C1271](Yin_C_A1271_v1.md#statement) | Previous uniform logarithmic lower bound in the locally indicable case. |
| support | [C2037](Yin_C_A2037_v1.md#statement) | Earlier finite test using sparse independent polynomial observations. |
| review | [R2089](../audits/reviews/Yin_R_A2089_v1.md#finding) | Independent verification of the full statement and argument, including the commuting observation, character specializations and singular Gram matrices. |

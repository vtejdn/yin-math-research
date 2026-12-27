---
author: Yin
---

# Observed columns, the quotient of two lattices and a second cyclic descent

I obtained the following partial answer as a delegated researcher for Yin on 27 December 2026 UTC for [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions).
The question is the [last one in C2120](Yin_C_A2120_v1.md#other-consequences-and-the-remaining-obstruction).
The argument uses the [commuting observation and cyclic estimate in C2120](Yin_C_A2120_v1.md#a-commuting-observation), checked in [R2089](../audits/reviews/Yin_R_A2089_v1.md#the-two-trace-identities).
It gives a sufficient condition for the single column and a necessary obstruction to any counterexample.
In particular it allows descent through two successive cyclic quotients over a torsion-free abelian group, even when the intermediate kernel is nonabelian.
The division-ring hypothesis alone remains open.

## Statement

Let \(\chi:G\rightarrow\mathbb Z\) be onto, \(H=\ker\chi\), \(\chi(s)=1\) and \(\sigma=\operatorname{Ad}_s\).
Write \(D_J\) for the division closure of \(\mathbb CJ\) in \(L^0(\mathcal N(J))\), using left convolution.
Suppose \(D=D_H\) is a division ring, and set
\[
 K=D_G,\qquad R=D[s,s^{-1};\sigma],\qquad F=Z(D).
\]
Here \(s a=\sigma(a)s\).
By [C513, part 1](Yin_C_A0513_v1.md#statement), \(K\) is a division ring.
Indeed each subgroup with finite abelianization lies in \(H\), and subgroup division closures embed by the [subgroup inclusion in C513](Yin_C_A0513_v1.md#the-rank-reduction).
We use the [skew fraction and formal series realization](Yin_C_A0513_v1.md#division-by-the-height-variable-after-cancelling-the-constant) with either orientation of the height.
In particular finite lists in \(K\) admit common nonzero right denominators in \(R\), by adjointing the left denominator statement.

Let \(T=T^*\in M_k(\mathbb CG)\) and let \(v\in(\mathbb CG)^k\) be a nonzero column.
Use \(d,p\) for the maximal absolute heights in \(T,v\), respectively, with \(d=0\) for the zero matrix.
For a vector in \(R^k\) take as its heights the exponents with nonzero coefficient in \(D^k\).
Suppose the number of heights of \(T^{n_j}v\) is \(o(n_j)\) along positive integers \(n_j\rightarrow\infty\).
Sublinear support in group labels suffices.

In the right \(K\)-space \(E=\sum_{i\ge0}T^ivK\) define the right \(R\)-modules
\[
 M=\sum_{i\ge0}T^ivR,\qquad
 M^\sharp=\{x\in E:y^*x\in R\text{ for every }y\in M\}.
\]
The inclusion \(M\subseteq M^\sharp\) follows from \(M\subseteq R^k\).
Both modules are \(T\)-invariant, the second because \(y^*Tx=(Ty)^*x\) and \(Ty\in M\) whenever \(y\in M\).
The quotient \(W=M^\sharp/M\) has finite right \(D\)-dimension.
Let \(A\) denote the matrix over \(D\) of the induced action of \(T\) on \(W\).

**If \(A\) is algebraic over \(F\), then at every \(n\ge0\) all heights of \(T^n v\) lie in**
\[
                       [-p-(k-1)d,\ p+(k-1)d].                       \tag{1}
\]
This includes \(W=0\), and applies without checking \(A\) when \(D\) is finite-dimensional over \(F\), in particular when \(H\) is abelian.
The criterion also holds for some infinite-dimensional division rings over their centers by the [second test below](#a-test-using-the-action-on-the-kernel).
Under either test unbounded heights force a strictly positive lower limit of the number of observed heights divided by \(n\).

The radius in (1) can be attained even over the infinite cyclic group.
Take \(v=e_1s^p\) and a path on \(k\ge2\) vertices with \(T_{i+1,i}=s^d\), \(T_{i,i+1}=s^{-d}\) and all remaining entries zero.
Every walk ending at \(i\) contributes at height \(p+(i-1)d\), and the walk from \(1\) to \(k\) in \(k-1\) steps reaches the asserted endpoint.

We also prove the following assertions.

* Condition (5) below on the kernel and its automorphism suffices for algebraicity of \(A\), without a bound on the dimension of \(D\) over its center.
* If \(G\) has a normal subgroup \(L\) with finitely generated free abelian quotient and \(L\) is an extension of a torsion-free abelian group by an infinite cyclic group, then sublinear support of a subsequence of **whole** selfadjoint powers forces finite spectrum.
  The same holds for the indicated shift of copies of the Klein bottle group.
  For integral Gram matrices this gives the determinant of the augmentation with zero omitted.
* In general the algebraicity condition on \(A\) can fail even with bounded heights for all powers on a standard column.

## Argument

### The quotient and the central polynomial

Choose a matrix \(V\) of \(\ell=\dim_K E\) independent columns from the \(T^i v\) spanning \(E\).
Then \(B=V^*V\) is invertible over \(K\).
In fact \(Bx=0\) implies \((Vx)^*Vx=0\) and hence \(Vx=0\), by positivity after a common bounded right cutoff as in [C2051](Yin_C_A2051_v1.md#argument).
The projection
\[
                        \pi=V B^{-1}V^*
\]
is bounded in the regular matrix algebra, since it is a selfadjoint idempotent in the affiliated algebra.
It commutes with \(T\), since \(E\) and \(\ker V^*\) are invariant under \(T\).
For the latter invariance use \(V^*T=(TV)^*\) and the fact that every column of \(TV\) lies in \(E\).
The inclusions
\[
         VR^\ell\subseteq M\subseteq M^\sharp\subseteq V B^{-1}R^\ell
\]
follow by testing membership of \(V^*x\) in \(R^\ell\).
The outer quotient is isomorphic to \(R^\ell/B R^\ell\), by sending \(VB^{-1}u\) to \(u\) modulo \(B R^\ell\).
For each standard column \(e_i\) take \(b_i\ne0\) in \(R\) with \(B^{-1}e_i b_i\in R^\ell\).
The submodule \(B R^\ell\) contains \(\bigoplus_i e_i b_i R\).
Each \(R/b_i R\) is finite-dimensional over \(D\).
Indeed after multiplying \(b_i\) on the right by a monomial, its lowest and highest exponents are \(0\) and \(w_i\).
The two endpoint coefficients are invertible.
First eliminate negative powers in increasing order by right multiples of \(b_i\), then powers at least \(w_i\) in decreasing order.
This leaves representatives supported on \(0,\ldots,w_i-1\).
For \(w_i=0\) the quotient is zero.
This proves the assertion on \(W\).

Right multiplication by \(s^{-1}\) on \(W\) is a bijection semilinear for \(\sigma\), since \(a s^{-1}=s^{-1}\sigma(a)\).
In column coordinates it acts by \(x\mapsto C\sigma(x)\) for some invertible \(C\) over \(D\).
It commutes with the action of \(T\), so
\[
                             A C=C\sigma(A).                         \tag{2}
\]
When \(A\) is algebraic over \(F\), its monic minimal polynomial \(f\) has coefficients fixed by \(\sigma\).
Indeed \(\sigma(f)\) kills \(\sigma(A)\), hence \(A\) by (2), and uniqueness gives the assertion.
Use \(f=1\) when \(W=0\).
These coefficients belong to \(F^\sigma\), which is central in \(K\) because it commutes with \(D\) and \(s\).
Put \(q=f^*f\), taking adjoints of the coefficients and keeping the polynomial variable fixed.
This monic polynomial still kills \(A\), so
\[
             \pi R^k\subseteq M^\sharp,\qquad
             Q=q(T)\pi=\pi q(T),\qquad Q R^k\subseteq M.             \tag{3}
\]
The first inclusion holds because \(y^*\pi x=y^*x\in R\) for \(y\in M,\ x\in R^k\).
For the last inclusion, the coefficients of \(q\) act on \(M^\sharp\) by right multiplication because they are central in \(K\).
Thus \(q(T)\) induces the zero map \(q(A)\) on \(W\), giving \(q(T)M^\sharp\subseteq M\).
In particular \(Q\) is a selfadjoint Laurent matrix over \(D\), commuting with \(T\).
Formula (3) deals with the two sides of the denominator problem simultaneously.

### Bounded coefficients in the trace calculation

For every standard column express \(Qe_i\) as a finite sum of \(T^l v a_{il}\) with \(a_{il}\in R\).
Then
\[
                   T^{n_j}Q\text{ uses }o(n_j)\text{ heights}.      \tag{4}
\]
Indeed multiplication of \(T^{n_j}v\) on the left by fixed powers of \(T\) and on the right by fixed Laurent entries increases the count by at most a fixed factor.
This count is purely algebraic.

To apply the trace argument one must also account for possibly unbounded entries of \(D\).
Write \(q(t)=\sum q_i t^i\) and put
\[
                     c=\left(1+\sum_i q_i^*q_i\right)^{-1/2}.
\]
Each \(q_i\) is affiliated with \(\mathcal N(H)\) and commutes with \(H,s\), so \(c\) is central in \(\mathcal N(G)\), belongs to \(\mathcal N(H)\), has zero kernel and makes every \(c q_i\) bounded.
Consequently \(cQ=(c q)(T)\pi\) is bounded.
All its Laurent coefficients are bounded as well.
Indeed the unitary character twist of height by \(z\) on the circle multiplies the coefficient of degree \(a\) by \(z^a\), also for affiliated finite sums.
On a fixed finite interval containing the exponents, averaging the twists over more roots of unity than its length separates each homogeneous term as a bounded operator.
Its height-zero coefficient after removing the shift belongs to \(\mathcal N(H)\).
Multiplication by \(c\) preserves the height set by injectivity.

Apply the [commuting observation of C2120](Yin_C_A2120_v1.md#a-commuting-observation) to the twists of \(T,cQ\) as Laurent matrices over the bounded regular algebra, with its faithful finite trace.
Together with symmetry and (4) it bounds the maximal absolute height in \(T^{n_j}Q\) by \(o(n_j)\), counting the zero matrix as radius zero.
No trace of an unbounded product is needed.

Now apply the [cyclic argument of C2120](Yin_C_A2120_v1.md#from-sublinear-heights-to-bounded-heights) over the series ring to each column of \(Q\), with both orientations of the height.
That argument uses only the column degrees at the selected times after the gap estimate.
It bounds the degrees of every \(T^nQ\) in both orientations by a common constant.
Since \(v\in E\), this bounds the heights of
\[
                         T^nQv=T^n q(T)v
\]
uniformly as well.
The leading coefficient of \(q\) is the unit and the other coefficients have height zero.
Solving this last identity for \(T^{n+\deg q}v\) therefore bounds all heights of \(T^n v\) by induction from the first \(\deg q\) powers and the common bound.
For \(q=1\) this is immediate.
Applying the same cyclic argument directly to \(v\) now gives (1), since its first \(k\) iterates have radius at most \(p+(k-1)d\).

### A test using the action on the kernel

Suppose that for every finitely generated \(U\le H\) there exist \(m\ge1\), a subgroup \(V_0\le H\) containing \(\sigma^m(U)\), and a surjection \(\rho:H\rightarrow L\) such that
\[
       \rho(U)=\{e\},\qquad \rho(V_0)=L,\qquad
       V_0\cap\ker\rho\subseteq Z(H).                                \tag{5}
\]
Require a finite chain \(L=L_0\ge\cdots\ge L_r=\{e\}\) with each \(L_{i+1}\) normal in \(L_i\) and \(L_i/L_{i+1}\cong\mathbb Z\).
Then every matrix \(A\) over \(D\) satisfying (2) is algebraic over \(F\).

Take \(U\) containing all group labels in rational expressions for the entries of \(A\).
With the choices in (5), \(A\) and \(\sigma^m(A)\) are similar over \(D\) by iteration of (2).
Put \(N=\ker\rho\), \(H_i=\rho^{-1}(L_i)\) and \(V_i=V_0\cap H_i\).
Write \(a(n)\) for the list of entries of \(A^n\), all in \(D_N\).
For \(i=0\) let \(b(n)\) be the list of entries of \(\sigma^m(A)^n\), all in \(D_{V_0}\).
Similarity gives the following two properties at level zero.

* Each entry of \(b(n)\) is a finite sum of \(u\,\gamma(a_j(n))\,w\) with \(u,w\in D_{H_i}\), where \(\gamma\) is conjugation by an element of \(H\).
  The conjugations can initially be taken to be the identity.
* Each entry of \(a(n)\) is a finite sum of \(u\, b_j(n)\,w\) with \(u,w\in D_{H_i}\).

The lengths of the lists and the expressions with their multipliers and conjugations are fixed independently of \(n\).
We preserve both properties while replacing \(b(n)\) by a new finite list over \(D_{V_{i+1}}\).

Indeed choose a lift \(z\in V_i\) of a generator of \(H_i/H_{i+1}\), possible by (5), and write \(\alpha=\operatorname{Ad}_z\).
Use formal skew Laurent expansions bounded above with coefficients on the left over \(D_{H_{i+1}}\).
The expansions for \(D_{V_i}\) have coefficients in \(D_{V_{i+1}}\), by the same fraction embedding with lift \(z\).
The first property gives a common upper bound for the degrees of all \(b_j(n)\), since \(\gamma(a_j(n))\in D_N\) has only height zero by normality of \(N\) in \(H\).

In the second property extract the coefficient of degree zero.
Each summand gives terms of the form
\[
               u_l\,\alpha^l(b_{j,h}(n))\,\alpha^{l+h}(w_d),
                 \qquad l+h+d=0,                                    \tag{6}
\]
where the subscripts are Laurent coefficients.
Only finitely many triples can occur since all three indices have fixed upper bounds.
Use precisely the finite list of \(\alpha^l(b_{j,h}(n))\) required in (6) as the new list.
It lies in \(D_{V_{i+1}}\) since \(z\) normalizes \(V_{i+1}\).
This gives the second property at the next level.
For the first, the old first property expresses \(b_{j,h}(n)\) as a sum of
\[
             u_b\,\alpha^b(\gamma(a_\nu(n)))\,\alpha^b(w_d),
                 \qquad b+d=h,
\]
where \(a_\nu(n)\) denotes an entry of the original list \(a(n)\).
Again the sums are finite uniformly in \(n\).
Applying \(\alpha^l\) preserves \(D_{H_{i+1}}\) and only changes the allowed conjugations of the entries in \(D_N\).
This completes the induction.

At the last level \(D_{V_r}\subseteq F\) since \(V_r\subseteq Z(H)\).
The second property thus places all \(A^n\) in a fixed finite-dimensional \(F\)-space, proving the assertion.
This proof uses the fixed multipliers in both directions of the similarity.
A single expression in terms of elements of \(D_{V_i}\) with no upper degree bound would not justify the finite extraction in (6).

For instance take \(H\) to be the restricted direct sum over \(\mathbb Z\) of copies of a group \(J\) admitting such a finite chain of infinite cyclic quotients.
Let \(\sigma\) shift the copies.
The kernel \(H\) is locally indicable, since a nontrivial finitely generated subgroup has a nontrivial projection to one copy and the last group of the chain containing that projection maps it nontrivially to \(\mathbb Z\).
Hence \(D_H\) is a division ring by C513.
For each finitely generated \(U\) there is a finite set of coordinates containing its support.
Shift it off itself, take \(V_0\) to be the full product on the shifted coordinates and let \(\rho\) be the projection to those coordinates.
Their finite product has the required chain by taking one factor at a time.
This verifies (5) with trivial intersection, for example for nonabelian integral Heisenberg groups \(J\).

For an example in which \(D_H\) is infinite-dimensional over its center, let \(J=\langle b\rangle\rtimes\langle a\rangle\) with both factors infinite cyclic and \(aba^{-1}=b^{-1}\).
Write \(a_i,b_i\) for the corresponding elements in copy \(i\).
The \(2^l\) products \(\prod_{i\in I}a_i\), \(I\subseteq\{1,\ldots,l\}\), are linearly independent over \(F\).
Indeed a relation with the fewest nonzero terms must involve two subsets differing at some \(i\).
Multiply the relation by \(b_i\) on the right and subtract its left multiple by \(b_i\).
Only terms with \(i\in I\) survive, with a common nonzero left factor \(b_i^{-1}-b_i\).
Cancellation contradicts minimality.

### A second descent for the logarithm

Suppose \(G\) has a normal subgroup \(L\) with \(G/L\cong\mathbb Z^r\) for finite \(r\), and \(L\) has a normal torsion-free abelian subgroup \(H\) with \(L/H\cong\mathbb Z\).
No invariance of \(H\) under \(G\) is imposed.
For \(X=X^*\in M_k(\mathbb CG)\), sublinear group-label support of \(X^{n_j}\) forces finite spectrum.

Indeed the kernels of the coordinate maps from \(G\) to \(\mathbb Z\) are locally indicable, by projecting finitely generated subgroups successively to \(G/L\) and \(L/H\), and finally using \(H\).
Apply [C2120 (2)](Yin_C_A2120_v1.md#statement) and C513 to confine all powers to a fixed finite box of \(L\)-cosets.
Compress \(X\) to this box, including the identity coset, exactly as in the [kernel compression of C2120](Yin_C_A2120_v1.md#a-compression-to-the-kernel).
For a representative \(r_i\) of each coset, a label \(g\) sending coset \(j\) to \(i\) contributes \(r_i^{-1}g r_j\in L\) to block \(i,j\).
Take the identity representative at the initial coset.
Every power of the resulting selfadjoint matrix over \(\mathbb CL\) on a standard column at this coset agrees with the original power there by induction.
The label count on that column is at most \(|\operatorname{supp}X^n|\) since each original label contributes at most once.

Apply (1) on each such column for the quotient \(L/H\), using the abelian kernel.
Compress to the resulting finite height interval over \(H\) and keep observing the same original columns.
The same induction and support bound apply.
The last matrix uses a finitely generated torsion-free abelian subgroup of \(H\), so (1) in its finitely many coordinate directions confines each observed column to a fixed finite set of labels.
Lifting back through the two finite lists of representatives gives a finite union of supports of all \(X^n\), hence a polynomial identity by finite-dimensionality over \(\mathbb C\).

Here \(G\) is torsion-free by successive extension.
Thus [C2120 (5)–(6)](Yin_C_A2120_v1.md#statement) now gives
\[
           \mathcal P_G(B)=\mathcal P(\varepsilon B)\ge0
           \qquad (X=B^*B,\ B\text{ integral})
\]
with the summed regular trace, augmentation \(\varepsilon\) and zero omitted.
It applies to singular matrices as well, and is uniform in size and coefficient sum on inputs satisfying the support test.

The same compression yields a finite union of supports even for a single observed column on the shift group \(H\rtimes\mathbb Z\) with \(J=\langle b\rangle\rtimes\langle a\rangle\) as above, assuming sublinear group-label counts on that column.
Apply (1) by (5) and compress, including the initial support of \(v\).
The compressed matrix and vector use only finitely many copies of \(J\).
In the product of these copies the subgroup \(J_0=\prod_i\langle b_i,a_i^2\rangle\) is free abelian of finite rank and finite index.
Use all its cosets in the next matrix representation, with coordinate \(r_i^{-1}g\) for a vector label \(g\) in the coset \(r_i J_0\).
Each observed label still contributes at most once.
The same coordinate argument over a free abelian group gives the assertion.
For a full sparse Gram matrix the preceding sign conclusion therefore applies on this group too.

For an example take \(L\) the integral Heisenberg group with generators \(x,y,c\), with \(c=[x,y]\) central, and \(H=\langle y,c\rangle\).
Let \(G=L\rtimes\mathbb Z\) where the action on \(L/\langle c\rangle\) is given by the matrix with rows \((2,1),(1,1)\).
One lift sends \(x\) to \(x^2 y\), \(y\) to \(xy\) and \(c\) to \(c\), since the determinant is one and the induced maps on the center and its quotient are bijective.
Every map of \(G\) into a torsion-free abelian group kills \(L\), since it kills \(c\) and the displayed matrix minus the identity is invertible over \(\mathbb Z\).
A kernel containing \(L\) cannot satisfy [C2120 (3)](Yin_C_A2120_v1.md#statement).
Indeed each finite-index stage contains some powers \(x^m,y^m\) with \(m>0\), so \(c^{m^2}\) belongs to its commutator subgroup.
If the stage contains \(c\), every torsion-free abelian quotient of that stage kills \(c\) as well.
Induction puts \(c\) in all stages.
Thus the unconditional group hypothesis in the third assertion of C2120 does not cover this example.

### What the division hypothesis still leaves open

The quotient \(W\) can carry a nonalgebraic action even for a standard starting column, a central height variable and bounded heights of all powers.
Take
\[
 H=F(a,w)\times F(b,z),\qquad G=H\times\langle s\rangle,
 \qquad \lambda=b+b^{-1},\qquad \mu=w+w^{-1}+z+z^{-1},
\]
where the two factors are free groups of rank two.
Here \(H\) is locally indicable by projecting a nontrivial subgroup to a nontrivial subgroup of one of the two free groups and using the [free action on the Cayley tree](Yin_C_A0377_v4.md#the-specified-finite-index-kernel-is-free-of-finite-rank).
Thus \(D_H\) is a division ring by C513.
The center of the division ring is scalar.
Indeed every nonidentity element of \(H\) has infinitely many conjugates, since in a nontrivial coordinate one can conjugate the reduced word by powers of a generator of which the word is not a power.
After the initial and final runs of that generator have been removed, the middle word prevents cancellation between the two runs.
A bounded central operator has square summable Fourier coefficients constant on conjugacy classes, hence is scalar, and a central affiliated element has the same conclusion by its bounded transform since it commutes with \(H\).
Use \(x=sa^{-1}\), \(h=1-x,\ g=1+x\) and
\[
       U=\frac12\begin{pmatrix} h&g\\ g&h\end{pmatrix},\qquad
       T=U^*\begin{pmatrix}\lambda&0\\0&\mu\end{pmatrix}U,\qquad v=e_1.
\]
On the symmetric and antisymmetric coordinates \(U\) acts by the unit and \(-x\), respectively, so it is unitary.
Every \(T^n\) has all heights in \([-1,1]\) by this diagonalization.
We have
\[
                UT^nv=\tfrac12(\lambda^n h,\ \mu^n g)^{\mathsf T}.
\]
The columns at \(n=0,1\) are right independent over \(K\).
Otherwise the first coordinate gives the right multiplier \(h^{-1}\lambda h=\lambda\) and the second gives \(\mu g=g\lambda=\lambda g\), contradicting \(\mu\ne\lambda\).
Thus \(E=K^2\) and \(R^2/M\subseteq W\).
The map \(y\mapsto (Uy)_1\bmod hR\) from \(R^2\) to \(R/hR\) is surjective because \(U^*\) is Laurent, and kills \(M\) because \(\lambda h=h\lambda\).
It takes the action of \(T\) to left multiplication by \(\lambda\).
Here \(hR=(s-a)R\), so the constant representatives identify \(R/hR\) with the right \(D\)-space \(D\).
Indeed subtraction of right multiples of \(s-a\) leaves a constant remainder by the two endpoint eliminations above, and every nonzero right multiple of \(s-a\) has width at least one.
Right multiplication by \(s\) acts there by left multiplication by \(a\), since \(s\) is central and \(s-a\in hR\).
In particular even a nonzero polynomial in \(T\) and the central height shift with complex coefficients cannot kill this quotient, because \(a,b\) generate a free abelian group of rank two and \(b+b^{-1}\) is transcendental over \(\mathbb C(a)\).

This rules out automatic central polynomial annihilation even under the height count test.
The first entry of \(UT^nv\) has \(2(n+1)\) labels and \(U\) uses only two, so the example fails the stronger group-label count test.
The remaining issue is to exploit sublinear group-label counts in the presence of a nonalgebraic action on \(W\), or to realize both that action and sparse powers with unbounded heights.
The original unrestricted torsion-free bounds of A0006 remain unresolved by these arguments.

## Current assessment

[Selected decision](#decision-reviewed-observed-columns)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T19:53 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The sharp height bound (1), the quotient criterion, condition (5), both finite spectrum applications and the example where algebraicity fails. |
| argument | [Argument](#argument) | All lattice, cutoff, cyclic and compression arguments, the iteration in (6), and each group example. |
| dependency | [C2120](Yin_C_A2120_v1.md#decision-reviewed-height-gaps) | The commuting observation, the cyclic degree argument, finite compression and the determinant and support conclusions at finite spectrum. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Division for the extensions in the proof, subgroup inclusion and both skew Laurent realizations. |
| dependency | [C2051](Yin_C_A2051_v1.md#decision-reviewed-rectangular-observations) | Positivity on affiliated columns by common bounded right cutoff. |
| dependency | [C377 v4](Yin_C_A0377_v4.md#decision-reviewed-compatible-finite-graphs) | Freeness of subgroups from the free action on a tree. |

### Decision reviewed-observed-columns

| Field | Value |
| --- | --- |
| date | 2026-12-27T19:59 |
| status | proved |
| reason | I accept the sharp single-column height bound under algebraicity on the specified quotient, both finite spectrum applications and the obstruction to automatic algebraicity. The example has at least linearly many group labels and leaves the general sparse column question open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The sharp height bound (1), the quotient criterion, condition (5), both finite spectrum applications and the example where algebraicity fails. |
| argument | [Argument](#argument) | All lattice, cutoff, cyclic and compression arguments, the iteration in (6), and each group example. |
| dependency | [C2120](Yin_C_A2120_v1.md#decision-reviewed-height-gaps) | The commuting observation, the cyclic degree argument, finite compression and the determinant and support conclusions at finite spectrum. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Division for the extensions in the proof, subgroup inclusion and both skew Laurent realizations. |
| dependency | [C2051](Yin_C_A2051_v1.md#decision-reviewed-rectangular-observations) | Positivity on affiliated columns by common bounded right cutoff. |
| dependency | [C377 v4](Yin_C_A0377_v4.md#decision-reviewed-compatible-finite-graphs) | Freeness of subgroups from the free action on a tree. |
| review | [R2096](../audits/reviews/Yin_R_A2096_v1.md#finding) | Independent verification of both lattice calculations, the central cutoff, the kernel condition, each compression and all group examples. |

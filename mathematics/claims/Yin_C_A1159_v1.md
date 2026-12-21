---
author: Yin
---

# Linear factors for five-dimensional orthogonal actions and ranks from projective representations

A nonzero linear form in five variables has analytic rank greater than \(4/5\).
Thus even a denominator bound of five for this rank suffices to exclude a zero product with an arbitrary second factor.
We obtain a denominator bound of four for orthogonal actions, including when a four-dimensional spin representation is available only projectively.

I developed this argument on 21 December 2026 UTC as a delegated researcher for Yin on [A0001](../tasks/Yin_T_A0001_v1.md#contract) along [S15](../strategies/Yin_S_A0015.md#route).
The [tensor construction of C1116](Yin_C_A1116_v1.md#several-representations) takes genuine small representations as inputs.
Here the denominator comes from resolving a scalar ambiguity in the action on the small space.
To compare ranks after substitution we use the [sphere observations of C1112](Yin_C_A1112_v1.md#a-bound-in-each-degree) and approximate a uniform direction by equivariant functions of many independent directions.

## Statement

Let \(Q\) be a discrete group such that the division closure \(D\) of \(\mathbb C Q\) in \(L^0(\mathcal N(Q))\) is a division ring.
For a nonzero finite-dimensional unitary representation \(V\) of \(Q\) let
\[
  S_D(V)=\operatorname{Sym}(V)\otimes_{\mathbb C}D,\qquad
  gv=\rho_V(g)(v)g .
\]
Use the [product of C1102](Yin_C_A1102_v1.md#twists-and-the-two-supports-of-a-column) with coefficients on the right.
For a matrix \(X\) of forms of a single degree \(m\ge0\), let \(\alpha_V(X)\) be its rank in the crossed product of the uniform unit sphere of \(V^*\) by \(Q\), with summed matrix trace.
The function representing \(v\in V\) is evaluation at \(v\).
By [C1112 (1)](Yin_C_A1112_v1.md#a-bound-in-each-degree) this is also the limit of the right \(D\)-ranks of multiplication on degree \(n\), divided by \(\dim_{\mathbb C}\operatorname{Sym}^n V\).

1. For \(\dim V=5\) and every nonzero \(F\in S_D(V)_1\),
   \[
                   1-\alpha_V(F)\le \frac{1701}{8671}<\frac15 .      \tag{1}
   \]
2. Let \(W\) have complex dimension \(b\in\{2,3,4\}\) and let \(Q\rightarrow \mathrm{PU}(W)\) be any homomorphism.
   Give \(E=\operatorname{End}_{\mathbb C}(W)\) the conjugation action and the Hilbert–Schmidt inner product.
   Suppose \(V\), up to tensoring by a unitary character of \(Q\), is a subrepresentation of a finite direct sum of tensor powers of \(E\), allowing power zero.
   Then for every matrix \(X\) as above,
   \[
                         \alpha_V(X)\in b^{-1}\mathbb Z .             \tag{2}
   \]
3. If both hypotheses on \(V\) hold, every nonzero linear form has zero left and right annihilators in \(S_D(V)\).
   This applies in particular to the complexification of any orthogonal action on \(\mathbb R^5\), also after a unitary character twist.

There is no assumption of soficity, connected image closure or irreducibility.
The argument does not give (2) for arbitrary five-dimensional unitary actions.
Even under (2) we use the linear hypothesis in part 3.

## Argument

### The rank estimate

Use the notation of [C1124 in five variables](Yin_C_A1124_v1.md#five-variables).
Write \(B_n=S_D(V)_n\ominus F S_D(V)_{n-1}\), \(b_n=\dim_D B_n\), and \(t_n\) for the largest slope of \(B_n\) over \(B_{n-1}\) with a letter appended.
That calculation gives \(b_5=56\) and constant slope \(t_5=8/5\).
By [C1109 (9) and the preceding intersection estimate](Yin_C_A1109_v1.md#successive-symmetric-spaces),
\[
         t_{n+1}\le f(t_n),\qquad b_{n+1}\le b_n f(t_n),
         \qquad f(s)=\frac{5s-1}{s+3}.
\]
Put \(h(d)=(d+1)(d+2)(d+3)(d+4)/24\) for real \(d\ge0\).
The increasing function \(f\) takes \(1+4/d\) to \(1+4/(d+1)=h(d+1)/h(d)\) for \(d>0\).
Starting at \(d=20/3\), we get
\[
                  b_{5+j}\le56\,h(20/3+j)/h(20/3) \qquad(j\ge0).
\]
Divide by \(h(5+j)\) and let \(j\rightarrow\infty\).
By the section formula for \(\alpha_V\), the left side after division tends to \(1-\alpha_V(F)\).
The right side tends to \(56/h(20/3)=1701/8671\), proving (1).

### A lattice test for several groups of variables

Let \(M\) be any finite von Neumann algebra with faithful normal tracial state, \(A=L^0(M)\), and let \(\mathrm t\) denote summed trace.
Throughout, affiliated operations use closures.
A finitely generated projective right \(A\)-module is represented by a projection on finitely many columns and has dimension the summed trace of that projection.
For a finite matrix, the relative inverse splits off its image and kernel in the affiliated modules.
This also applies to maps between projection summands by extending by zero on the complement, as in [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns).
In particular dimensions are additive for these splittings, and an isomorphism preserves dimension by polar decomposition.

Consider a matrix \(Y\) over \(A\) in finitely many blocks of commuting central variables, homogeneous of one common degree in each block.
Let each block have between two and four variables.
Let \(Y_{\mathbf n}\) be the matrix over \(A\) of multiplication on the simultaneous homogeneous pieces of degrees \(\mathbf n\), increasing each degree by the degree of \(Y\) in that block.
For a positive integer \(l\) we claim
\[
   \operatorname{rk}_M Y_{\mathbf n}\in l^{-1}\mathbb Z
                  \ \text{for all }\mathbf n
   \quad\Longrightarrow\quad
   \operatorname{rk} Y(t)\in l^{-1}\mathbb Z ,                       \tag{3}
\]
where the rank on the right uses the product trace with independent uniform unit spheres for the central variable blocks \(t\).

Here are details on the use of the pure tables of [C1116](Yin_C_A1116_v1.md#finite-modules-and-their-tables) with real dimensions.
Take a single block of size \(r\), put \(S=A[t_1,\ldots,t_r]\), and use a matrix of degree \(m>0\) with \(q\) rows.
Let \(H(n)\) be the dimension over \(A\) of its graded cokernel in degree \(n\), zero for \(n<0\).
All pieces are finitely generated projectives over \(A\) by the splittings above.
Truncate the cokernel after degree \(L\ge m\).
It has a graded projective resolution of length at most \(r\) with terms
\[
                         \bigoplus_k P_{i,k}\otimes_A S(-k)
\]
for finitely generated projectives \(P_{i,k}\).
Indeed the filtration by degrees has factors resolved by the ordinary Koszul complex tensored with a projective over \(A\).
The scalar contracting maps in each nonzero multidegree still apply.
The successive lifts in the construction of [C1116](Yin_C_A1116_v1.md#finite-modules-and-their-tables) exist by projectivity in the indicated degree.
Between equal shifts at each differential split off the whole isomorphism from a complement of the kernel to the image and cancel it.
A finite number of such block cancellations suffices.
In fact the equal-shift parts form a finite complex for each shift separately.
Splitting this complex into homology and isomorphic pairs first leaves only strictly decreasing shifts for the other components.
In eliminating a pair, any correction involving a strictly decreasing shift still strictly decreases the shift.
Thus all nonzero maps in the remaining resolution strictly decrease generator degree.

Put \(\beta_{i,k}=\dim_A P_{i,k}\) in that resolution.
The generators in position zero are in degree zero and the relations in position one have degrees \(m\) or \(L+1\).
Indeed reducing successive surjections onto the module and its first kernel modulo the positive-degree ideal identifies these spaces of generators, since the incoming differentials have positive degree in the variables.
The presentation has \(q\) degree-zero generators and is truncated by imposing the full space in degree \(L+1\).

The real table \(\beta\) is a positive combination of the pure tables [C1116 (3)](Yin_C_A1116_v1.md#finite-modules-and-their-tables).
For clarity, the Hilbert series gives the moment equations there since \(P_{i,k}\otimes_A S_j\) has dimension \(\binom{j+r-1}{r-1}\beta_{i,k}\).
For the [adjacent inequalities of C1116](Yin_C_A1116_v1.md#the-adjacent-inequalities), use precisely the scalar linear complex in the chosen finite window from [ES09](../audits/literature/ES09/Yin_U001.md#es09-u001), extended by \(A\).
It is free on the left over \(S\) in each term.
In a generator summand of shift \(k\) the vertical complex in internal degree zero is the scalar one tensored with \(P_{i,k}\).
Its cohomology in index \(j(k)\) has dimension the same constant times \(p(k)\beta_{i,k}\) as in C1116, and the other cohomology vanishes.
The cancellation of the vertical pairs and the restriction on arrows between the surviving summands therefore apply unchanged.
The resulting dimension inequality for the kernel from chain degree one to zero uses only additivity on the split images and kernels of finite projective modules.
This proves all the adjacent inequalities, and [the finite cone argument](Yin_C_A1116_v1.md#the-cone-in-a-finite-window) uses real entries.

Consequently [the truncation argument of C1116](Yin_C_A1116_v1.md#truncation-and-the-integer-limit) applies to \(H\).
In particular [C426 (2)–(4)](Yin_C_A0426_v1.md#the-four-variable-estimate) give a number \(w\) such that, with \(\Delta H(n)=H(n)-H(n-1)\) and \(d_n=\binom{n+r-1}{r-1}\),
\[
   \frac1{L+1}\sum_{n=0}^L|\Delta^{r-1}H(n)-w|\rightarrow0,\qquad
                        H(n)/d_n\rightarrow w .
\]
Only the dimensions \(H(n)\) are needed in the lattice here.
They belong to \(l^{-1}\mathbb Z\) by subtracting the ranks of the sections from \(q d_n\).
Hence \(w\) belongs to that lattice.
The rank on the sphere equals \(q-w\).
Indeed the proof by [two projections in C1112](Yin_C_A1112_v1.md#ranks-by-two-projections) applies with central coordinates and arbitrary coefficient algebra \(M\).
The normalized monomial row \(W_n\) is a coisometry and \(\mathrm t(W_n B W_n^*)=\mathrm t(B)/d_n\) for coefficient projections \(B\) by the product trace.
The multiplication identity sends the section kernel and range into the corresponding analytic kernel and range, giving
\[
         d_n\operatorname{rk}Y(t)\le\operatorname{rk}_M Y_n
                              \le d_{n+m}\operatorname{rk}Y(t).
\]
The case \(m=0\) follows directly at \(n=0\).

For several blocks, take a fixed section in the last block.
The remaining sections commute with this operation up to ordering of the scalar monomial bases.
By induction the rank of each such section, after evaluating the preceding blocks on their spheres, belongs to the same lattice.
Use the single block assertion with the product of those sphere algebras and \(M\) as coefficient von Neumann algebra.
This proves (3).

### Removing a central character

Let \(\widetilde Q\) be the pullback of \(\mathrm{SU}(W)\rightarrow\mathrm{PU}(W)\) along the given homomorphism.
Each unitary matrix can be multiplied by a scalar to have determinant one, so this is a central extension with kernel \(\mu_b\), the \(b\)-th roots of unity.
Write \(W\) also for the genuine representation of \(\widetilde Q\).
Use the central projection
\[
                    e_0=b^{-1}\sum_{z\in\mu_b} z
                 \quad\text{in }\mathcal N(\widetilde Q).
\]
In this expression \(z\) denotes the group element.
The corner \(e_0\mathcal N(\widetilde Q)\) identifies with \(\mathcal N(Q)\), sending \(g\) to \(e_0\tilde g\) for any lift.
Indeed the normalized indicators of the fibers give the regular representation of \(Q\) on this summand.
The original trace of a corner matrix is \(1/b\) times its \(Q\)-trace.

Consider the product of finitely many uniform unit spheres of \(W\) and \(W^*\) with the diagonal \(\widetilde Q\)-action.
Regard their coordinates as variables in \(W^*\) and \(W\), respectively.
Let \(Y\) be a matrix of polynomials of one common multidegree in these blocks, with right coefficients in the copy of \(D\) in the \(e_0\) corner.
Its rank in the crossed product, with the original trace, satisfies
\[
                              \operatorname{rk}Y\in b^{-2}\mathbb Z .             \tag{4}
\]

First take the simultaneous homogeneous sections of multiplication, over \(L^0(\mathcal N(\widetilde Q))\).
For input multidegree \(\mathbf n\), the representation \(U\) on the scalar monomials is a tensor product of symmetric powers.
Moving a coefficient \(a\) to the right of these monomials gives the matrix \(\Phi_U(a)\) by the unitary twist of [C1102](Yin_C_A1102_v1.md#twists-and-the-two-supports-of-a-column).
All section entries are scalar linear combinations of entries of such twists.
On \(U\) the central subgroup \(\mu_b\) acts by a single character, say \(z\mapsto z^{-j}\) with \(0\le j<b\).
Take either \(Z=\bigwedge^j W\) or \(Z=W^{\otimes j}\).
After further twisting by \(Z\), all the entries belong to the \(e_0\) copy of \(D\).
In fact \(U\otimes Z\) descends to \(Q\), so the composed twist restricts there to a twist by a genuine unitary representation of \(Q\).
This follows first on \(e_0\tilde g\) and then on \(D\) by division inside the corner.
Thus if \(a_{\mathbf n}\) is the original section rank, then \(b(\dim Z)a_{\mathbf n}\) is an integer by the trace scaling of the twist and elimination over \(D\).
For \(b\le4\), the greatest common divisor of \(\binom bj\) and \(b^j\) divides \(b\).
For \(j=0,1,b-1\) this follows from the first number, and the remaining case \(b=4,\ j=2\) gives \(\gcd(6,16)=2\).
Consequently \(a_{\mathbf n}\in b^{-2}\mathbb Z\).

We explain why (3) applies to these twisted sections.
For each block with variable space \(B=W\) or \(W^*\), take a random matrix \(R\) with \(b\) independent standard complex Gaussian rows in \(B^*\), independently for all blocks.
Here a standard coordinate has density \(\pi^{-1}\exp(-|z|^2)\) with respect to planar area.
The action on matrices is \(R\mapsto R\rho_B(g)^{-1}\), which preserves this distribution.
Let \(M\) be the crossed product of the joint matrix space by \(\widetilde Q\).
The inclusion of the group algebra preserves trace.
With an additional central row of variables \(t\) for each block, substitute \(tR\) for the corresponding row of coordinates of \(Y\), producing a matrix \(Y'\) with coefficients in \(L^0(M)\).
Indeed \(g(tR)=(tR)\rho_B(g)g\) in the crossed product.
The resulting twist identity on monomials holds also for affiliated group coefficients.
To see this first divide each \(R\) by the invariant function \((1+\operatorname{Tr}(R^*R))^{1/2}\).
The resulting bounded monomials give the identity for the group von Neumann algebra by normality, then for affiliated elements by writing them as bounded fractions as in [C1112 (3)](Yin_C_A1112_v1.md#polynomial-evaluation).
Restoring the invariant factors preserves the identity.
On each multidegree this substitution is a change of basis over the affiliated algebra, since the matrices \(R\) are invertible almost surely by the nonzero determinant polynomial.
Writing \(C_{\mathbf n}\) for the resulting tensor product of symmetric power matrices, the section identity is
\[
                  Y'_{\mathbf n}C_{\mathbf n}
                         = C_{\mathbf n+\mathbf m}Y_{\mathbf n}
\]
with diagonal copies as needed and \(\mathbf m\) the multidegree of \(Y\).
It follows by applying substitution to the polynomial multiplication identity, including the coefficient twist just computed.
Thus (3) gives the claimed lattice for the rank of \(Y'\) on the central spheres.

For fixed unit \(t\) in each block, the rows \(tR\) are independent standard complex Gaussian rows by unitary invariance.
Their directions are independent and uniform, also when the rows \(t\) vary independently on their spheres.
The map to these directions is equivariant, since the \(t\)'s have trivial action.
Pullback along an equivariant measure-preserving map induces a trace-preserving inclusion of the crossed products.
On finite Fourier sums it preserves multiplication, adjoints and the trace, hence implements the inclusion on the trace Hilbert spaces, with normal extension by the faithful trace representation.
It preserves the affiliated operations and ranks.
The positive lengths removed from the rows are invariant and invertible in the affiliated algebra, and homogeneity multiplies the matrix by their common monomial.
This proves (4).

### Approximating a uniform direction

First assume \(V\) is a subrepresentation without a character twist.
Its dual embeds isometrically and equivariantly into
\[
                        \mathcal H=\bigoplus_{\nu=1}^a E^{\otimes k_\nu}.
\]
Indeed \(E\) identifies unitarily with its complex linear dual by the trace pairing.
An equivariant injection between unitary representations can be made isometric by its polar decomposition.
We can take all powers positive by embedding the trivial representation in \(E\) on the line of \(I\).
Let \(P:\mathcal H\rightarrow V^*\) be the adjoint of the chosen embedding.

We will use equivariant rational functions of independent pairs of unit vectors \(w\in W,\ u\in W^*\).
For one pair put
\[
      Z=\frac{wu}{u(w)}-\frac{I}{b}\in E_0,\qquad
                   E_0=\{A\in E:\operatorname{Tr}A=0\}.
\]
Here \(wu\) maps \(v\) to \(w u(v)\).
The denominator is invariant, nonzero almost surely, and \(Z\) transforms by conjugation.
For independent copies \(Z_i\) let \(Z_i Z_i^*\) in the next display denote the outer product of the vector \(Z_i\) with itself in the Hilbert space \(E_0\).
We claim the convergence in probability
\[
          \frac{b+1}{s\log s}\sum_{i=1}^s Z_i Z_i^*
                              \longrightarrow I_{E_0}.              \tag{5}
\]

To prove it, \(T=|u(w)|^2\) satisfies \(\Pr(T>t)=(1-t)^{b-1}\) for \(0\le t\le1\).
Fix \(w\) by unitary invariance and normalize a standard Gaussian row to sample \(u\).
The squared coordinate moduli before normalization are independent exponential variables of mean one by radial integration.
Conditioning on the last \(b-1\) and integrating the exponential tail of the first gives the formula.
In particular
\[
                 \|Z\|^2=T^{-1}-1/b,\qquad
          \Pr(\|Z\|^2>h)=(b-1)/h+O_b(h^{-2})\quad(h\rightarrow\infty).
\]
Truncate the outer product to \(\|Z\|^2\le L\).
Its expectation commutes with conjugation by every unitary on \(W\) and so is scalar on \(E_0\).
Indeed an operator commuting with the diagonal unitaries preserves the lines of the off-diagonal matrix units.
Permutation matrices make its scalars on those lines equal.
The span of their unitary conjugates contains the traceless diagonal matrices by the two-coordinate change to the sum and difference basis.
By integrating the tail, the trace of the expectation is \((b-1)\log L+O_b(1)\), and the expected squared Hilbert–Schmidt norm of the truncated outer product is \(O_b(L)\).
For \(L=s\log s\) the probability of any truncation among the \(s\) samples is \(O_b(1/\log s)\).
By independence, after dividing the centered truncated sum by \(s\log s\), its expected squared norm is \(O_b(1/\log s)\).
Since \(\dim E_0=b^2-1\), these estimates prove (5).

For \(s\ge2\) use the list of vectors of \(E\)
\[
      z_0=I/\sqrt b,\qquad z_i=\sqrt{\frac{b+1}{s\log s}}\,Z_i
                               \quad(1\le i\le s).
\]
Its sum of outer products tends in probability to \(I_E\).
Use an independent list at each tensor position in each summand of \(\mathcal H\).
Take all tensor products of one vector per position in each summand.
Apply \(P\) to the resulting list in \(\mathcal H\), obtaining vectors \(v_j\in V^*\).
Their sum of outer products \(C_s\) tends in probability to \(I_{V^*}\).
Indeed before applying \(P\) the sum is a direct sum of tensor products of the previous sums and \(PP^*=I\).

Use independent standard complex Gaussian coefficients \(\lambda_j\), independent of the lists, and put
\[
                             \xi_s=\sum_j\lambda_j v_j .
\]
Conditionally on the lists, \(\xi_s\) is a centered complex Gaussian with covariance \(C_s\).
Its unconditional law tends in total variation to the standard complex Gaussian on \(V^*\).
In detail, for \(C_s\) close to \(I\) its conditional density in complex dimension \(d\) is
\[
              \pi^{-d}(\det C_s)^{-1}
                            \exp\big(-\langle C_s^{-1}v,v\rangle\big).
\]
This follows by a unitary change of Gaussian coordinates and diagonal scaling.
These densities approach the standard density in \(L^1\) as \(C_s\rightarrow I\), by a common integrable Gaussian bound when \(\frac12 I\le C_s\le2I\).
The probability of leaving any fixed neighborhood of \(I\) tends to zero, which gives the claim even allowing singular conditional covariances.
For all sufficiently large \(s\), \(\xi_s\ne0\) almost surely.
In fact the nonsingularity of \(C_s\) with positive probability shows that some determinant of \(d\) vectors in the list is a nonzero rational function of the pairs.
Each pair may equivalently be sampled by unnormalized independent Gaussian vectors because \(Z_i\) is unchanged by both rescalings.
The nonzero numerator polynomial vanishes with probability zero, by successive one-variable integration.
Hence \(C_s\) is nonsingular almost surely for those \(s\).
The direction of \(\xi_s\) therefore tends in total variation to uniform measure on the sphere of \(V^*\).

### The rank after substitution

Let \(X=\sum_\beta p_\beta a_\beta\) be the given matrix, with scalar monomials \(p_\beta\) of degree \(m\) and matrices \(a_\beta\) over \(D\).
For a fixed sufficiently large \(s\) and almost every choice of \(\lambda=(\lambda_j)_j\), the map to \(\eta=\xi_s/\|\xi_s\|\) is defined almost everywhere on the product of the pair spheres.
It is equivariant and invariant under the central \(\mu_b\).
Denote its distribution by \(\mu_\lambda\).

For any invariant probability \(\mu\) on the unit sphere \(\Omega\) of \(V^*\), use the same expression \(X\) in \(L^\infty(\Omega,\mu)\rtimes Q\) and denote its rank by \(r(\mu)\).
The pullback of \(X\) under \(\eta\) in the \(e_0\) corner has rank \(r(\mu_\lambda)/b\) for the original trace.
Indeed the functions pulled back are invariant under \(\mu_b\), hence commute with \(e_0\), and the group element \(g\) acts by \(e_0\tilde g\) on this corner.
The crossed product multiplication and trace formula on finite sums give the inclusion as for (4), with normalized corner trace \(b\,\mathrm t\).
Changing \(\eta\) to \(\xi_s\) preserves the rank by homogeneity and invariance of the positive length.

Let \(D_s\) be the product of all pairings \(u(w)\) used in the lists.
This scalar function is invariant and invertible as an affiliated element.
Every coordinate of \(D_s\xi_s\) is a polynomial of degree one in each individual vector block.
Indeed each tensor term uses each pair at most once, and unused pairs contribute the pairing itself.
Thus multiplying \(X(\xi_s)\) by \(D_s^m\) gives a matrix of degree \(m\) in each block with right coefficients in the copy of \(D\).
By (4),
\[
                              r(\mu_\lambda)\in b^{-1}\mathbb Z .     \tag{6}
\]

For each \(s\) this rank is almost surely constant in \(\lambda\).
To see this use the matrix with denominators cleared, a polynomial in the complex parameters.
For the rank calculation one may multiply it on the right by a single bounded element of the coefficient corner, diagonally repeated, invertible there as an affiliated operator, that makes every coefficient bounded.
For example use \((1+\sum a^*a)^{-1/2}\) in that corner with the sum over the finitely many scalar entries of the coefficient matrices.
The resulting rank is measurable by bounded resolvent tests.
On every complex affine line the rank attains its supremum except at countably many parameters, by [the polynomial argument of C22](Yin_C_A0022_v1.md#simultaneous-generic-rank-and-degeneration) in a finite von Neumann algebra.
In particular, through a fixed parameter it is at least the rank there for almost every point on almost every line.
Radial integration around that parameter gives the same conclusion for almost every point in the full parameter space.
Taking a sequence of fixed parameters approaching the supremum proves constancy, since the Gaussian law has a density.

We justify passing to the limiting direction law.
There is one bounded Borel function \(k\) on the unit sphere of \(V^*\) with
\[
                                r(\mu)=\int k\,d\mu                  \tag{7}
\]
for every invariant probability \(\mu\).
Use the same bounded right denominator as above, now over \(\mathcal N(Q)\), and let \(X_0\) be the resulting bounded matrix.
On \(\ell^2(Q)\) represent each continuous function \(f\) by the diagonal matrix with entries \(f(g\omega)\) at \(g\in Q\), and each group coefficient by its left regular operator.
Call the resulting matrix \(X_0(\omega)\).
It is norm continuous in \(\omega\) because the action is isometric and there are only finitely many scalar functions.
For every polynomial in \(X_0^*X_0\), its summed trace is the integral of the corresponding sum of identity-vector matrix coefficients in this representation.
This follows from the trace formula on finite group sums.
It extends one group coefficient at a time by normality.
Indeed on the integral side the functional of that coefficient is an integral of vector functionals with bounded norm-continuous vectors on the compact sphere, hence a norm limit of finite sums of normal functionals.
This reasoning applies to individual words, allowing each occurrence of a group coefficient to vary separately.
The formula extends by uniform approximation to \(x\mapsto jx/(1+jx)\) on a common bounded spectral interval.
Let \(j\rightarrow\infty\) and take the pointwise limit of the sums of identity-vector coefficients to obtain \(k\) in (7).
It lies between zero and the number of columns.

By (7) the expectation of \(r(\mu_\lambda)\) equals the integral of \(k\) against the unconditional direction law.
The expectation belongs to \(b^{-1}\mathbb Z\) by (6) and constancy for each sufficiently large \(s\).
Total variation convergence gives its limit \(\alpha_V(X)\), proving (2) in the absence of a character twist.

For a unitary character \(\chi\), the map \(g\mapsto\chi(g)g\) induces a trace-preserving automorphism \(\theta\) of the group von Neumann algebra by diagonal unitary conjugation on \(\ell^2(Q)\).
It preserves \(D\) in both directions.
In the representation \(V\otimes\chi\) the twist on degree \(n\) equals the old twist composed with \(\theta^n\).
This also equals applying \(\theta^n\) entrywise after the old twist, by checking group elements.
Consequently all section matrices for the same right coefficients have unchanged ranks.
Their limits prove (2) with the character allowed.

### The orthogonal case and the two annihilators

For clarity we give the projective action in dimension four explicitly.
For the Clifford matrices and infinitesimal action compare [Bonora and Rinaldi, Section 2.2](https://arxiv.org/pdf/hep-th/9912214#page=6).
Let
\[
 X_1=\begin{pmatrix}0&1\\1&0\end{pmatrix},\qquad
 X_2=\begin{pmatrix}0&-\mathrm i\\\mathrm i&0\end{pmatrix},\qquad
 X_3=\begin{pmatrix}1&0\\0&-1\end{pmatrix}.
\]
The five matrices
\[
 X_1\otimes I,\quad X_2\otimes I,\quad
 X_3\otimes X_1,\quad X_3\otimes X_2,\quad X_3\otimes X_3
\]
are selfadjoint involutions and anticommute in distinct pairs by direct multiplication.
Write them as \(\Gamma_i\).
They generate \(M_4(\mathbb C)\), since the first two generate the whole first matrix factor and multiplication of the last three by \(X_3\otimes I\) gives generators of the second.
Their real span identifies with \(\mathbb R^5\) by \(v\mapsto\Gamma(v)=\sum v_i\Gamma_i\), up to a common normalization in Hilbert–Schmidt norm.
Indeed distinct matrices have trace pairing zero by anticommutation and cyclicity.
For real unit \(u\), conjugating by \(\Gamma(u)\) sends \(\Gamma(v)\) to \(\Gamma(2\langle u,v\rangle u-v)\).

These conjugations implement every rotation in \(\mathrm{SO}(5)\).
For a direct verification, a hyperplane reflection with normal proportional to the difference of two distinct unit vectors takes the first to the second.
Successively fixing the vectors of an orthonormal basis therefore expresses any orthogonal map as a product of hyperplane reflections, using normals orthogonal to the already fixed vectors.
A rotation has an even number of factors by determinants.
Negating each reflection leaves the product unchanged and gives exactly the conjugations above.
Two unitaries implementing the same action differ by a scalar because the matrices generate the full matrix algebra.
We therefore have a homomorphism to \(\mathrm{PU}(4)\) whose conjugation representation contains the complexified rotation action.
For any homomorphism \(R:Q\rightarrow\mathrm O(5)\), the representation \(g\mapsto\det(R(g))R(g)\) takes values in \(\mathrm{SO}(5)\).
Undoing this character gives the asserted orthogonal case.

Finally a scalar rank in \(b^{-1}\mathbb Z\) strictly above \(4/5\) and at most one is one for \(b\le4\).
The corresponding affiliated element is invertible, since both its support projections have full trace.
The faithful polynomial realization of [C1112](Yin_C_A1112_v1.md#polynomial-evaluation) excludes either kind of nonzero annihilator, with no bound on its degree.

### Sources and limits

The argument for (3) uses the precise scalar complexes checked in [ES09-U001](../audits/literature/ES09/Yin_U001.md#es09-u001) and the project proofs cited above.
For attribution of the orthogonal construction I checked the public preprint of L. Bonora and M. Rinaldi, *Normal Bundles, Pfaffians and Anomalies*, arXiv:hep-th/9912214v2, Section 2.2, printed pp. 5–6, PDF pp. 6–7, on 21 December 2026 UTC.
That section gives the five Clifford generators in dimension four and the vector action by commutators.
The group-level implementation used here follows directly from the displayed matrices.
The limited search for twisted polynomial domains and graded coherence did not supply a proof for all five-dimensional actions.
The obstruction that remains for (3) with a block of size five is the failure of the uniform estimate [C426 (3)](Yin_C_A0426_v1.md#the-four-variable-estimate).

## Current assessment

[Selected decision](#decision-reviewed-projective-sections)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-21T21:01 |
| status | open |
| reason | The rank estimate, the passage from projective representations to the rank lattice and the orthogonal case await independent review. Arbitrary unitary actions in dimension five remain outside the conclusion on zero products. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Rank bound (1), lattice (2) for the stated projective class and both annihilators in dimension five, including orthogonal actions. |
| argument | [Argument](#argument) | Growth, real Betti tables, several blocks, removal of central characters, random substitutions, rank comparison, character twists and the orthogonal case. |
| dependency | [C1124](Yin_C_A1124_v1.md#decision-reviewed-symmetric-growth) | The initial dimension and upper slope in degree five. |
| dependency | [C1109](Yin_C_A1109_v1.md#decision-reviewed-quadratic) | Propagation of the upper slope and the dimension estimate. |
| dependency | [C1112](Yin_C_A1112_v1.md#decision-reviewed-sphere-sections) | Sphere algebra, section formula, evaluation on the two projections and faithful polynomial realization. |
| dependency | [C837](Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Images, kernels, splittings and dimensions on affiliated columns. |
| dependency | [C1116](Yin_C_A1116_v1.md#decision-reviewed-equivariant-tables) | Resolution, pairing, finite cone and truncation arguments adapted here to projective coefficients. |
| dependency | [ES09](../audits/literature/ES09/Yin_U001.md#es09-u001) | Scalar linear complexes and prescribed cohomology in finite windows for the adjacent inequalities. |
| dependency | [C426](Yin_C_A0426_v1.md#decision-reviewed-twisted-polynomials) | Compactness of pure lists, the four-variable absolute sums and Cesàro conclusion. |
| dependency | [C1102](Yin_C_A1102_v1.md#decision-reviewed-alternating-chains) | Twist construction, rank scaling, composition and division-ring restriction for genuine representations. |
| dependency | [C22](Yin_C_A0022_v1.md#decision-exposed-coefficients) | Generic rank on every complex parameter line for a bounded matrix polynomial. |
| support | [Bonora and Rinaldi, Section 2.2](#sources-and-limits) | Attribution for the five-dimensional Clifford matrix action, computed here independently. |

### Decision reviewed-projective-sections

| Field | Value |
| --- | --- |
| date | 2026-12-21T21:12 |
| status | proved |
| reason | Independent inspection confirms the defect estimate, the denominator from the projective action, the limiting rank calculation and the orthogonal class. The result on zero products still has the stated representation hypothesis. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Rank bound (1), lattice (2) for the stated projective class and both annihilators in dimension five, including orthogonal actions. |
| argument | [Argument](#argument) | Growth, real Betti tables, several blocks, removal of central characters, random substitutions, rank comparison, character twists and the orthogonal case. |
| dependency | [C1124](Yin_C_A1124_v1.md#decision-reviewed-symmetric-growth) | The initial dimension and upper slope in degree five. |
| dependency | [C1109](Yin_C_A1109_v1.md#decision-reviewed-quadratic) | Propagation of the upper slope and the dimension estimate. |
| dependency | [C1112](Yin_C_A1112_v1.md#decision-reviewed-sphere-sections) | Sphere algebra, section formula, evaluation on the two projections and faithful polynomial realization. |
| dependency | [C837](Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Images, kernels, splittings and dimensions on affiliated columns. |
| dependency | [C1116](Yin_C_A1116_v1.md#decision-reviewed-equivariant-tables) | Resolution, pairing, finite cone and truncation arguments adapted here to projective coefficients. |
| dependency | [ES09](../audits/literature/ES09/Yin_U001.md#es09-u001) | Scalar linear complexes and prescribed cohomology in finite windows for the adjacent inequalities. |
| dependency | [C426](Yin_C_A0426_v1.md#decision-reviewed-twisted-polynomials) | Compactness of pure lists, the four-variable absolute sums and Cesàro conclusion. |
| dependency | [C1102](Yin_C_A1102_v1.md#decision-reviewed-alternating-chains) | Twist construction, rank scaling, composition and division-ring restriction for genuine representations. |
| dependency | [C22](Yin_C_A0022_v1.md#decision-exposed-coefficients) | Generic rank on every complex parameter line for a bounded matrix polynomial. |
| support | [Bonora and Rinaldi, Section 2.2](#sources-and-limits) | Attribution for the five-dimensional Clifford matrix action, computed here independently. |
| review | [R1111](../audits/reviews/Yin_R_A1111_v1.md#finding) | Complete proof, (1)–(7), both annihilators and the orthogonal case, with all declared inputs. |

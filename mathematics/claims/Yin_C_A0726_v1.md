---
author: Yin
---

# Complex ranks and coordinate images in limits of tracial tuples

A delegated researcher for Yin developed this argument on 16 December 2026 UTC for [A0005](../tasks/Yin_T_A0005_v1.md#contract), [A0007](../tasks/Yin_T_A0007_v4.md#contract) and [A0008](../tasks/Yin_T_A0008_v2.md#contract).
The question is whether integral determinant tests on each tuple suffice for convergence of complex ranks and of the subspaces cut out by finite linear systems when all joint moments converge.
The limit trace can be arbitrary, so we seek a proof with no determinant tests on products of distinct models or on products with the limit.

It suffices to test one linear family with a lower bound proportional to the matrix size.
The number field argument of [C471](Yin_C_A0471_v1.md#decision-reviewed-height-bound), [C475](Yin_C_A0475_v1.md#decision-reviewed-weighted-lattice) and [C476](Yin_C_A0476_v1.md#decision-reviewed-complex-ranks) uses powers of increasing word length.
Here a bidiagonal matrix keeps the word length fixed and confines the loss from changing the metric to the two ends of the system.
A finite sum and lower semicontinuity then separate the desired coefficient embedding from the other embeddings.

## Statement

Let \(x(i)=(x_1(i),\ldots,x_r(i))\) and \(x=(x_1,\ldots,x_r)\) be tuples of bounded operators in possibly different von Neumann algebras with faithful normal tracial states.
Suppose the traces of all words in the tuples and their adjoints converge to those for \(x\).
We require no common bound on the operator norms.
Write \(\operatorname{tr}\) for the trace summed on matrix diagonals, \(\nu\) for the trace of the kernel projection and \(\operatorname{rk}\) for the trace of the projection onto the closure of the range.
For a matrix \(B\) put
\[
  \mathcal P(B)=\int_{(0,\infty)}\log t\,d\mu_{|B|}(t),\qquad
  \mu_{|B|}(E)=\operatorname{tr}\mathbf1_E(|B|).
\]
Thus \(\operatorname{rk}B+\nu(B)\) is the input width and \(\mathcal P(0)=0\).
For finite traces of nonunit mass one can normalize first when convergence includes the empty word and the limiting mass is positive.
The masses are then bounded above and away from zero, so a common lower bound of the form (1) survives normalization with an adjusted constant.
Dimensions and logarithms scale back by the respective masses.

For \(y=(y_1,\ldots,y_r)\) write \(w(y)=(1,y_1,\ldots,y_r,y_1^*,\ldots,y_r^*)\).
Suppose there is a constant \(C\ge0\) such that at \(y=x(i)\) for every \(i\),
\[
 \mathcal P\left(\sum_{j=0}^{2r} A_j\otimes w_j(y)\right)
       \ \ge\ -C k
       \qquad(k\ge1,\ A_j\in M_k(\mathbb Z)).                         \tag{1}
\]
The scalar entries may be arbitrarily large.
This includes the hypothesis of nonnegative logarithms for all integral \(*\)-polynomial matrices.
It also includes a bound \(-C_F k\) for arbitrary integral coefficient matrices at each fixed finite list \(F\) of words, with a different uniform constant for each list.
In fact the following weaker pair of assumptions suffices.

* Assume (1) at \(x\) only.
* For every fixed integral linear matrix as in (1), assume convergence of its rank from \(x(i)\) to \(x\).
  A finite lower bound on its logarithms along the sequence, allowed to depend on this individual matrix, suffices for this second assumption.

Then the following conclusions hold.

1. For every fixed rectangular matrix \(A\) of noncommutative \(*\)-polynomials with complex coefficients,
   \[
                         \operatorname{rk} A(x(i))
                \ \longrightarrow\ \operatorname{rk} A(x).           \tag{2}
   \]
2. Take any finite collection of systems \(A(y)v=0\) as in part 1, each with a coordinate selection \(L\) on the unknowns.
   Let \(\pi(y)\) denote the orthogonal projection onto the **closure** of \(L\ker A(y)\) on the tracial Hilbert spaces.
   Their dimensions and the dimensions of all finite intersections in the same ambient coordinates converge.
   All joint \(*\)-moments of these projections together with the original tuple converge.
   This means traces of conformable products, allowing fixed scalar coordinate matrices.
   The ranks of all fixed polynomial matrices in the enlarged list converge as well.
   In particular all rank distances \(\operatorname{rk}(\pi(y)-\rho(y))\) converge to those for \(x\).

The conclusions are pointwise in the chosen matrices, including their scalar coefficients.
In particular they do not assert \(\operatorname{rk}(x_j(i)-x_j)\to0\) even if all the algebras happen to coincide.

## Argument

### Passage to an arbitrary limit trace

For a fixed polynomial matrix \(A\), the measures of \(A(x(i))^*A(x(i))\) have convergent moments of all orders, with limit moments those of \(A(x)^*A(x)\).
Take \(D>\max(1,\|A(x)\|^2)\).
For every integer \(a\ge0\) the upper limit of the integral of \(t^a\) over \(t>D\) is bounded by
\[
                  D^{-h}\operatorname{tr}((A(x)^*A(x))^{a+h})
                  \quad(h\ge1),
\]
which tends to zero.
Polynomial approximation on \([0,D]\) now gives weak convergence, since the tail of each approximating polynomial tends to zero.
Taking square roots gives weak convergence of the singular value measures and the same tail control for the positive part of the logarithm.
In particular
\[
                 \operatorname{rk}A(x)
                   \le\liminf_i\operatorname{rk}A(x(i))             \tag{3}
\]
by testing with continuous functions increasing to the indicator of the positive half-line.

Apply [C641, (a)](Yin_C_A0641_v1.md#singular-limits) after replacing each singular value \(s\) by \(\min(s,\sqrt D)\).
This preserves all zero masses and changes the logarithms by quantities tending to zero by the tail estimate.
Thus the logarithm at the limit is at least the upper limit of those on the models, and a uniform lower bound for a single matrix implies convergence of its nullities.
This proves the two weaker assumptions from (1) on the sequence.
It also passes nonnegativity for every fixed integral polynomial matrix to the limit when assumed on the sequence.

### Changes of metric

In any finite tracial algebra let \(B\) be square and \(S\) bounded invertible.
As in [C347](Yin_C_A0347_v7.md#pseudodeterminants-under-a-change-of-metric), put
\[
             b(S)=\log\max(1,\|S\|,\|S^{-1}\|).
\]
For \(S\) multiplying on either side one has
\[
 \mathcal P(BS)=\mathcal P(B)+\operatorname{tr}\log|S|+e,
             \qquad |e|\le\nu(B)b(S),                               \tag{4}
\]
and the same estimate holds for \(\mathcal P(SB)\).
For the first identity split \(S\) from \(\ker(BS)\) and its orthogonal complement to \(\ker B\) and its orthogonal complement.
The first diagonal block maps the first kernel bijectively onto the second with both norms bounded by those of \(S,S^{-1}\), respectively.
Its logarithm lies between \(-\nu(B)b(S)\) and \(\nu(B)b(S)\).
The second diagonal block is invertible between the complementary spaces and its logarithm is the total logarithm minus that of the first block by triangularity.
It is exactly this second block that precedes the restriction of \(B\) on its initial support.
For the product use [bounded multiplicativity in finite tracial algebras](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) on the supports after polar identification, with the inherited trace.
This permits \(-\infty\) for the logarithm of \(B\).
Taking adjoints gives the other identity.
The [bounded triangular formula](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) applies to these decompositions by identifying the corresponding summands by their polar partial isometries.
In particular triangular shears have ordinary logarithm zero, and a similarity by \(S\) costs at most \(2\nu(B)b(S)\).

### An estimate over a number field with only linear tests

Fix \(y=x\) satisfying (1).
Let \(K\) be a number field, \(d=[K:\mathbb Q]\), \(O\) its ring of integers and \(\mathfrak a\) a nonzero integral ideal.
Write a square linear matrix with scalar coefficients in \(K\) as
\[
 B=\sum_{\mu=1}^{m} b_\mu U_\mu,\qquad
 U_\mu=E_{u_\mu v_\mu}\otimes w_{j_\mu}(y),\qquad
 \mathfrak a b_\mu\subset O.
\]
Write \(k\) for the matrix size and \(B_\sigma=\sum_\mu\sigma(b_\mu)U_\mu\) for each embedding \(\sigma:K\hookrightarrow\mathbb C\).
With \(M=\max(1,\sum_\mu\|U_\mu\|)\), we claim
\[
 \sum_\sigma\mathcal P(B_\sigma)
       \ \ge\ -k\log[O:\mathfrak a]-kd(2C+\log M).                   \tag{5}
\]
Zero terms are allowed, and for an empty list this is immediate.
As in [C471](Yin_C_A0471_v1.md#powers-retaining-their-full-initial-rank), introduce independent commuting variables \(z_\mu\) and put
\[
        D(z)=\sum_\mu z_\mu U_\mu^*,\qquad T_\sigma(z)=D(z)B_\sigma .
\]
For \(l\ge1\) every rank of \(T_\sigma(z)^l\) is at most \(\operatorname{rk}B_\sigma\).
Equality holds when \(z_\mu=\overline{\sigma(b_\mu)}\), since the product before taking the power is then \(B_\sigma^*B_\sigma\).
By [C128](Yin_C_A0128_v1.md#interpolation-on-the-coordinate-ring), the points of smaller rank lie in a countable union of proper algebraic subsets.
Every such proper subset has Haar measure zero on the torus \(\mathbb T^m\) by the one-variable root bound and Fubini.
Consequently almost everywhere on the torus all the ranks in question agree with \(\operatorname{rk}B_\sigma\), simultaneously for all \(l,\sigma\).
The conjugates used for this specialization do not enter the coefficient field.

Let \(N_l\) have ones immediately above the diagonal and zeros elsewhere.
For \(T=T_\sigma(z)\) put
\[
                 F_l(T)=I_l\otimes T-N_l\otimes I_k .
\]
Its kernel consists of the columns \((v,Tv,\ldots,T^{l-1}v)\) with \(T^l v=0\).
At the points of maximal rank just specified, \(\ker T^l=\ker T\) by inclusion and faithfulness, and likewise for the adjoint powers.
Hence the kernel of \(F_l(T)\) is confined to the first coordinate and that of \(F_l(T)^*\) to the last.
On the initial and final supports one has
\[
     \mathcal P(F_l(T))=\mathcal P(T^l)
                 \ \le\ l\big(\mathcal P(B_\sigma)+k\log M\big).     \tag{6}
\]
For the equality, move the first input to the end and restrict it to \((\ker T)^\perp\).
Restrict the final output to \(\overline{\operatorname{im}T}\).
The first \(l-1\) equations in the other inputs have lower triangular pivot with diagonal \(-I\).
Its logarithm vanishes, and solving these equations with zero right sides gives the Schur complement \(T^l\) between the indicated supports.
The two eliminating shears on the restricted spaces have determinant one, so bounded multiplicativity proves the equality, also for singular \(T\) and with the empty pivot when \(l=1\).

For the inequality in (6), the equal kernels of \(T\) and \(B_\sigma\) and \(T^*T\le M^2 B_\sigma^*B_\sigma\) give \(\mathcal P(T)\le\mathcal P(B_\sigma)+k\log M\).
One can first add \(\epsilon I\) on the common initial projection and then decrease \(\epsilon\) to zero, using monotonicity of the logarithm.
In \(T T^h\) the restriction of \(T\) to the range closure of \(T^h\) has the same rank as \(T\), since all three ranks agree.
It has logarithm at most \(\mathcal P(T)\) by the preceding inequality on adjoints with the orthogonal projection onto that range closure in place of \(D\).
Multiplicativity on the supports gives \(\mathcal P(T^{h+1})\le\mathcal P(T)+\mathcal P(T^h)\), proving (6).

### The size of the kernel in restriction of scalars

Use an integral basis of \(O\).
Let \(R\) be the matrix obtained from \(B\) by replacing \(b_\mu\) by multiplication on \(K\) in that basis, leaving the operator letters unchanged.
It has rational scalar coefficients and size \(kd\).
Let \(H\) have as columns an integral lattice basis of \(\mathfrak a\) in this basis of \(O\), and set \(J=I_k\otimes H\).
Thus \(R J\) has integral scalar coefficients and \(|\det H|=[O:\mathfrak a]\).
Existence of the integral basis and the identity \([O:\mathfrak a^h]=[O:\mathfrak a]^h\) used below are the [number field calculation of C471, (6)](Yin_C_A0471_v1.md#paying-only-for-the-denominator-ideal).
Amplify the matrix coefficients of \(D(z)\) by \(I_d\) in the field coordinate and write \(\widehat D(z)\) for the result.
Consider the size \(2lkd\) matrix
\[
  W_l(z)=
  \begin{pmatrix}
      -N_l\otimes J            & I_l\otimes\widehat D(z)\\
       I_l\otimes R J          & -I_{lkd}
  \end{pmatrix}.                                                    \tag{7}
\]
Its entries are linear in the original letters, including their adjoints.
The scalar coefficients are integral polynomials in \(z\).

For fixed \(l\) evaluate \(z_\mu\) at the commuting permutation shifts in \((\mathbb Z/q)^m\).
After reordering coordinates this is an integral linear test of size \(2lkd q^m\).
Simultaneous Fourier diagonalization and division by \(q^m\) give the lower bound \(-2Clkd\) for the average of \(\mathcal P(W_l(z))\) over the grid of \(q\)-th roots.
For fixed \(l\), the operator norm is uniformly bounded in \(z\) and each Gram moment is continuous on the torus.
Thus the averaged singular value measures converge weakly to their Haar average.
By [C641, (a)](Yin_C_A0641_v1.md#singular-limits),
\[
                 -2Clkd\le\int_{\mathbb T^m}\mathcal P(W_l(z))\,dz. \tag{8}
\]
The integrals of the positive parts are bounded for fixed \(l\), and one can pass to the negative part by monotone convergence with value zero at zero.
This uses only (1) on the original tuple.

Set \(V=\widehat D(z)R\).
The Schur complement of \(-I_{lkd}\) in (7) is
\[
                F_l(V)(I_l\otimes J),
\]
using \(I_{kd}\) in the definition of \(F_l\).
The nullity of \(F_l(V)\) is at most \(kd\) at every \(z\), since a kernel vector is determined by its first input.
Elimination therefore gives this same bound on the nullity of (7).
The two shears used in elimination have norms and inverse norms bounded independently of \(l,z\) on the torus, since their off-diagonal blocks are repeated copies of \(RJ\) and \(\widehat D(z)\).
Their ordinary logarithms vanish.
By (4) they cost only \(O_{K,B,y,\mathfrak a}(1)\) in the omitted-zero logarithm, with all data and bases fixed as \(l\) varies.
By another application of (4), right multiplication by \(I_l\otimes J\) contributes
\[
               lk\log[O:\mathfrak a]+O_{K,B,y,\mathfrak a}(1).
\]
In particular a poorly conditioned ideal basis costs no additional term proportional to \(l\).

Evaluation of the integral basis at all embeddings is an invertible matrix by separability.
It simultaneously diagonalizes all scalar multiplication matrices.
Its repeated copies conjugate \(F_l(V)\) to the direct sum of \(F_l(T_\sigma(z))\) up to a coordinate permutation.
The norm and the inverse norm of the change of basis are independent of \(l,z\).
Using (4) and the same nullity bound, we obtain
\[
 \mathcal P(W_l(z))
       \le \sum_\sigma\mathcal P(F_l(T_\sigma(z)))
                    +lk\log[O:\mathfrak a]+O_{K,B,y,\mathfrak a}(1).
\]
Integrate this inequality and combine (6) and (8).
Divide by \(l\) and let \(l\) tend to infinity **before** varying the field or the coefficients.
This proves (5), including finiteness at each embedding.
The field degree occurs in the error term of (5) only linearly, with no discriminant or basis constant.

### Maximality at independent parameters

Fix a linear matrix \(A(t;y)\) as in (1), with each scalar entry now an integral polynomial in \(n\ge1\) commuting variables \(t\), of total degree at most \(a\).
The matrix may be padded by zero rows or columns to size \(k\).
Put \(r_y(z)=\operatorname{rk} A(z;y)\) for \(z\in\mathbb C^n\).
For \(y=x\) and a tuple \(\alpha\) algebraically independent over \(\mathbb Q\), we have
\[
                        r_x(\alpha)=\sup_z r_x(z).                  \tag{9}
\]
To see this apply the [independent parameter argument of C476](Yin_C_A0476_v1.md#independent-parameters) with (5).
Here are the details governing its constants and scope.

If (9) fails, let \(s=\sup_z r_x(z)\) and choose \(\eta>0\) such that \(r_x(\alpha)\le s-2\eta\).
By C128 the sublevel \(r_x(z)\le s-\eta\) is contained in the zero set of a nonzero complex polynomial.
Its algebraic points are therefore annihilated by one nonzero \(q\in\mathbb Z[t]\).
Indeed the equations for vanishing on those points at the given degree have algebraic entries and a finite row basis.
They have a nonzero algebraic solution since they have a nonzero complex one.
Take the product of the resulting polynomial over the embeddings of its field and clear denominators.

For every algebraic tuple \(\gamma\) with \(q(\gamma)\ne0\),
\[
 \mathcal P(A(\gamma;x))
   \le c_0(1+\log^+\|\gamma\|_\infty)
          -\eta\log^+\frac1{\|\gamma-\alpha\|_\infty},               \tag{10}
\]
where \(\log^+ u=\log\max(1,u)\) and \(c_0\) is independent of \(\gamma\).
Indeed the operator norm is bounded by \(c_1\max(1,\|\gamma\|_\infty)^a\), and on the kernel at \(\alpha\) the norm is at most \(c_2\|\gamma-\alpha\|_\infty\) in the unit neighborhood, for \(c_1,c_2\ge1\).
The spectral space of the new absolute value up to this latter bound has trace at least the old nullity.
Otherwise the old kernel would meet the space strictly above this bound in positive dimension by the projection dimension inequality.
Removing the new kernel leaves more than \(\eta\) units of trace.
Integrate the logarithm there when \(c_2\|\gamma-\alpha\|_\infty<1\) and use the norm bound elsewhere, absorbing \(\eta\log c_2\) into \(c_0\).

For an algebraic tuple \(\beta\) with \(q(\beta)\ne0\), let \(K=\mathbb Q(\beta)\), \(O=\mathcal O_K\), \(d=[K:\mathbb Q]\) and \(\mathfrak b=\{b\in O:b\beta_j\in O\text{ for all }j\}\).
All coefficients of \(A(\beta;x)\) carry \(\mathfrak b^a\) into \(O\).
Apply (5) with this ideal and the fixed list of operator letters and matrix units from \(A\).
It yields
\[
     \sum_\sigma\mathcal P(A(\sigma\beta;x))
           \ge -ka\log[O:\mathfrak b]-kd(2C+\log M).                \tag{11}
\]
In (10) all \(\gamma=\sigma\beta\) qualify since \(q\) has integer coefficients.
By [C472, (1)](Yin_C_A0472_v1.md#decision-reviewed-summed-proximity), we can choose \(\beta\) so that
\[
    \sum_\sigma\log^+\frac1{\|\sigma\beta-\alpha\|_\infty}
       > K_0\left(d+\log[O:\mathfrak b]
                           +\sum_\sigma\log^+\|\sigma\beta\|_\infty\right)
\]
for arbitrarily large \(K_0\).
Taking \(\eta K_0>c_0+ka+k(2C+\log M)\) contradicts the sum of (10) and the lower bound (11).
This proves (9).

### Interpolation and separating a single embedding

Use \(A(t;y)\) as above.
For any \(y\), any \(\alpha\) and each \(h\ge1\),
\[
         h^n r_y(\alpha)\le
              \sum_{u\in\{0,\ldots,h+a-1\}^n}r_y(u).                \tag{12}
\]
Indeed multiply by \(A(t;y)\) on polynomial columns of degree less than \(h\) in each variable, using output degrees less than \(h+a\).
In monomials centered at \(\alpha\), order by total degree and retain just the output coordinates from the input monomial list.
The resulting block triangular matrix has \(h^n\) diagonal blocks \(A(\alpha;y)\).
Its rank is at least the sum of their ranks by successive projection of a kernel column to its first remaining block.
On the other hand, evaluating the full output on the indicated grid is an invertible change of coordinates by univariate interpolation in each variable.
This evaluation factors through the direct sum of the matrices \(A(u;y)\), proving the upper bound.
This is the affine-space instance of [C128](Yin_C_A0128_v1.md#interpolation-on-the-coordinate-ring).

Apply (12) to \(x(i)\) with independent \(\alpha\).
All tests at the grid are fixed integral linear matrices.
Take the upper limit in \(i\) at fixed \(h\), use their rank convergence and then (9) at the limit to obtain
\[
       \limsup_i r_{x(i)}(\alpha)
              \le (1+a/h)^n r_x(\alpha).
\]
Let \(h\) grow and use (3).
This proves convergence at the independent tuple and explains why maximality on the models is unnecessary.

For any fixed complex linear matrix \(B(y)\), let \(E\) be the field generated over \(\mathbb Q\) by all its scalar coefficients, with adjoints already expanded.
Choose a transcendence basis \(\alpha\) of \(E/\mathbb Q\).
Then \(E/\mathbb Q(\alpha)\) is finite separable.
Replace each scalar coefficient by its multiplication matrix on a basis of this extension.
Clearing a common nonzero scalar denominator gives a linear matrix with entries polynomial over \(\mathbb Z\) in \(\alpha\).
The denominator does not vanish at \(\alpha\).
The rank of the resulting matrix converges by the preceding argument, or directly by the integral assumption when the transcendence basis is empty.

By scalar change of basis this rank is
\[
          \sum_{\sigma:E\hookrightarrow\mathbb C,\ \sigma|_{\mathbb Q(\alpha)}
                            =\mathrm{id}}
                       \operatorname{rk} B^\sigma(y),               \tag{13}
\]
where only the displayed scalar coefficients are transformed.
Indeed choose a primitive element and evaluate its power basis at the distinct roots of its minimal polynomial, as in [C476](Yin_C_A0476_v1.md#algebraic-extensions-of-the-parameter-field).
The resulting Vandermonde matrix is invertible and diagonalizes all scalar multiplications simultaneously.
The sum is finite and each summand satisfies (3).
Subtract the lower limits of the other summands from the limit of the sum to bound the upper limit of the identity summand by its value at \(x\).
This gives rank convergence at the original coefficients without equality between distinct conjugate ranks.

Finally every fixed polynomial matrix reduces to a linear one with an additive constant in the rank.
For each occurrence of a word in an output on an input column, introduce the successive suffix products as auxiliary unknowns, starting with the input coordinate.
Each new equation sets one unknown equal to one letter times the preceding unknown.
The resulting auxiliary block is unit triangular and solving these equations gives exactly the original output.
Elimination therefore adds only the number of auxiliary coordinates to the rank.
This proves (2).

### Images of kernels and intersections

For a fixed finite tracial algebra \(\mathcal M\) let \(U=L^0(\mathcal M)\) be its algebra of affiliated operators.
Use closed sums and products as in [Anantharaman and Popa, Theorem 7.2.8, pp. 105–106](../audits/literature/Miy26/Yin_U004.md#miy26-u004).
All module images in this paragraph use right \(U\)-modules of columns.
For a matrix \(Z\) let \(Z^\dagger\) denote its relative inverse, obtained by inverting the absolute value on its support and composing with the adjoint polar partial isometry.
Thus \(Z^\dagger Z\) and \(ZZ^\dagger\) are the initial and final projections.
In particular
\[
  \ker_U Z=(I-Z^\dagger Z)U^n,\qquad
  ZU^n=ZZ^\dagger U^m
\]
for \(m\) rows and \(n\) columns.
These identities follow by multiplying by the relative inverse, and for bounded \(Z\) they give precisely the projections onto its Hilbert kernel and its closed Hilbert image.
This is the [finite system argument of C158](Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems) in the ambient affiliated algebra.

Put \(p=I-A^\dagger A\) and \(\pi=(Lp)(Lp)^\dagger\).
The selected output module is \(LpU^n=\pi U^m\) for \(m\) selected coordinates.
Its dimension is
\[
        \operatorname{tr}\pi=\nu(A)-\nu\left(\begin{pmatrix}A\\L\end{pmatrix}\right), \tag{14}
\]
by restricting \(L\) to \(p\).
For an intersection impose the system for every participating image on its own input and require equality of the selected outputs.
The common outputs are exactly the intersection of the modules, since each preimage can be chosen separately.
For projections \(\pi_j\) this intersection is the module of their meet, by taking the kernel of the column with blocks \(I-\pi_j\).
This use of affiliated columns accounts for possible nonclosed Hilbert images.
Thus (2) and (14) give the asserted dimensions.
For two projections the kernel of their difference is the orthogonal sum of their common range and their common kernel, by splitting a kernel vector into its common projection and the remainder.
Consequently
\[
        \operatorname{rk}(\pi-\rho)
            =\operatorname{tr}\pi+\operatorname{tr}\rho
                              -2\operatorname{tr}(\pi\wedge\rho).
\]
Here the trace of the join equals the sum of the two traces minus the trace of their meet, by restricting \(I-\rho\) to the range of \(\pi\).

In fact rank convergence holds for any fixed expression in the polynomial matrices using sums, products, adjoints and relative inverses.
The graph of each such expression is the coordinate image of a polynomial system over \(U\).
For products introduce intermediate outputs, and for addition impose the sum of the outputs.
Push adjoints to the letters by reversing products and using \((Z^\dagger)^*=(Z^*)^\dagger\).
To express \(v=Z^\dagger u\) use
\[
                    v=Z^*b,\qquad Z^*(Zv-u)=0
\]
with a new unknown \(b\).
The first equation puts \(v\) in the initial module of \(Z\) and the second makes \(Zv=ZZ^\dagger u\).
Conversely these equations hold for the relative inverse with some \(b\) by the image identity for \(Z^*\).
Keeping only the output of the graph gives its image module, so (14) applies to its dimension.
This proves the rank assertion for the enlarged list, including any fixed composition of the indicated projection constructions.

### Joint moments

First suppose the tuples are uniformly bounded.
For a fixed system let \(D>\sup_y\|A(y)\|^2\), including the limit in the supremum.
For \(p(y)=\pi_{\ker A(y)}\) and \(Q_h(y)=(I-A(y)^*A(y)/D)^h\),
\[
                   \|Q_h(y)-p(y)\|_2^2
                      =\operatorname{tr}Q_{2h}(y)-\nu(A(y)).
\]
At fixed \(h\) the right side converges by moment convergence and (2).
It tends to zero at \(x\) as \(h\) grows by spectral calculus.
All the approximants are contractions.
Telescoping each fixed product, using Cauchy–Schwarz on the changed factor and bounding the others in operator norm, gives simultaneous mixed moment convergence for any finite list of kernel projections.
For a selected coordinate image use \(B(y)=L p(y)L^*\), a positive contraction with support \(\pi(y)\).
The same reasoning applies to \(I-(I-B(y))^h\), with squared error \(\operatorname{tr}(I-B(y))^{2h}-\nu(B(y))\).
Now the nullity converges by (14).
This proves mixed moment convergence, as in [C449, (6)](Yin_C_A0449_v1.md#approximation-in-the-marked-topology) and [C454](Yin_C_A0454_v1.md#kernel-subspaces-in-a-sofic-approximation).

To remove the common norm bound choose \(R>\max(1,\max_j\|x_j\|)\) and truncate each \(x_j(i)\) on the right by \(\mathbf1_{[0,R]}(|x_j(i)|)\).
The resulting tuple \(\widetilde x(i)\) differs in each coordinate by rank tending to zero by the tail estimate preceding (3).
The same holds for any fixed polynomial, by telescoping and the rank bounds for sums and products.
This also holds for the coordinate projections.
Indeed the projection onto the kernel of any matrix \(A\) and the corresponding projection for \(A'\) have rank distance at most \(2\operatorname{rk}(A-A')\), since their intersection has codimension at most \(\operatorname{rk}(A-A')\) in each kernel.
Apply this again to \((Lp)^*\) to compare the range projections.
Thus all ranks needed in the bounded argument still converge for the truncated tuples.
There is no need to assert (1) after truncation.

For clarity, any fixed word of length \(b\ge1\) in the original letters, the indicated projections and fixed coordinate matrices has uniformly bounded \(2\)-norm.
Pad the factors to a common matrix size and truncate each factor at \(t^{1/b}\) for \(t\ge1\).
The product of the truncated factors has norm at most \(t\).
Its rank distance from the original product is at most the sum of the traces of the discarded spectral projections, hence at most \(C_b t^{-4}\) by the uniform \(4b\)-th absolute moments of the individual factors.
The spectral space of the original absolute product above \(t\) has at most this trace, since it meets the kernel of the difference trivially.
Integrating the tail against \(2t\,dt\) proves the stated \(2\)-norm bound.
The word and its version on \(\widetilde x(i)\) therefore have traces differing by \(o(1)\), since their difference \(Z\) has rank \(o(1)\) and \(|\operatorname{tr}Z|\le\sqrt{\operatorname{rk}Z}\|Z\|_2\).
First use this for ordinary words, then apply the bounded argument and use it for the enlarged words.
This completes the proof of the two conclusions.

## Uniform control for fixed systems and their rank limits

Fix a common norm bound \(R\), a constant \(C\) in (1), and an expression \(F(y)\) given by a polynomial matrix in \(y\), its adjoints and a finite list of coordinate image projections as above.
Then
\[
 \omega_F(\epsilon):=\sup_y\mu_{|F(y)|}((0,\epsilon])
                   \ \longrightarrow\ 0\qquad(\epsilon\downarrow0), \tag{15}
\]
where the supremum uses all such tuples and traces with these bounds.
To see this take a sequence of putative exceptions with \(\epsilon_i\downarrow0\).
Pass to a subsequence on which the traces of all words converge, by the common norm bound and countability.
The limiting moments are realized in a finite tracial von Neumann algebra.
Indeed they give a positive tracial functional on the free \(*\)-polynomials, with each letter acting on the left and on the right on its GNS space by norm at most \(R\), by the corresponding inequalities on every model.
The left von Neumann algebra has the vector trace, tracial by separate weak continuity and normal by construction.
It is faithful because the commuting right polynomials applied to the trace vector are dense.
By the result just proved, the singular laws of \(F\) converge weakly and the atoms at zero converge separately.
For any \(\delta>0\), the upper limit of the masses in \((0,\epsilon_i]\) is therefore at most the limit law's mass in \((0,\delta]\), using the closed interval \([0,\delta]\).
Letting \(\delta\) decrease to zero gives (15).

For such tuples \(y_i\) let \(Z_i\) be matrices with the same fixed outer dimensions and let \(F^{(a)}\) be fixed expressions of the preceding kind for each \(a\).
Suppose
\[
       \delta_a=\limsup_i\operatorname{rk}(Z_i-F^{(a)}(y_i))
                   \ \longrightarrow\ 0\qquad(a\to\infty).
\]
Then \(\|Z_i\|_2\to0\) implies \(\operatorname{rk}Z_i\to0\).
In fact writing \(F_i=F^{(a)}(y_i)\), one has
\[
 \operatorname{rk}Z_i\le
        2\operatorname{rk}(Z_i-F_i)
       +\omega_{F^{(a)}}(\epsilon)+\epsilon^{-2}\|Z_i\|_2^2.         \tag{16}
\]
The space of \(|F_i|\) strictly above \(\epsilon\) has trace at most the rank of the difference plus the trace of the space of \(|Z_i|\) strictly above \(\epsilon\).
Otherwise it would contain a nonzero vector in the kernel of the difference on which \(Z_i\) has norm at most \(\epsilon\) times the vector norm.
The last trace is bounded by the last term of (16), so adding the small positive mass and using rank subadditivity proves (16).
Take the upper limit in \(i\), then let \(\epsilon\downarrow0\) for the fixed expression, and finally let \(a\) grow.
No uniformity in \(a\) is required.

### Group coefficients and almost commuting projections

For a discrete group \(B\) satisfying the [integral determinant bound](../tasks/Yin_T_A0008_v2.md#original-question), take any tuple of matrices in \(M_N(\mathbb ZB)\), represented by left convolution.
Use the group trace and divide the sum on the \(N\) internal diagonal entries by \(N\).
Every integral polynomial test of outer size \(k\) is then an integral group matrix of size \(kN\) whose logarithm is divided by \(N\).
Thus (1) holds with \(C=0\).
The conclusion applies with changing \(B,N\), and also to joint lists of such matrices over the same \(B\) at each index.
In particular the [models of C458](Yin_C_A0458_v1.md#general-approximations) have the required moment convergence because a word trace counts the proportion of sites fixed with identity coefficient.
Consequently complex rank approximation there needs the determinant bound on each individual coefficient group, with no hypothesis on products of distinct groups.
For a canonical group limit the same argument gives the determinant bound on that limit by lifting integral group matrices to word matrices.
This does not give the bound on every direct power of the limit.

Here is the form useful for [subgroup comparisons with an exact coefficient group](Yin_C_A0459_v1.md#model-projections-and-permutations).
Let \(P\) be a projection in the rank closure of the regular closure of the \(*\)-algebra generated by the limit tuple with complex scalars.
Choose fixed coordinate image projections \(P^{(a)}(x)\) tending to \(P\) in rank.
Indeed one can take the left supports of matrix approximants in the regular closure by [C417, (8)](Yin_C_A0417_v1.md#operations-and-limits), whose proof uses only the relative inverse identities.
Every such support has a finite system by the graph argument above, since adjoining relative inverses generates the regular closure as in [JZ19, Proposition 3.4](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions).
For moment approximations satisfying (1), choose \(P_i=P^{(a(i))}(x(i))\) by increasing \(a(i)\) sufficiently slowly.
More precisely, for stage \(b\) start beyond the index at which all rank distances for pairs up to \(b\) are within \(1/b\) of their limits, choosing strictly increasing starting indices.
Then for each fixed \(a\),
\[
     \lim_i\operatorname{rk}(P_i-P^{(a)}(x(i)))
                   =\operatorname{rk}(P-P^{(a)}(x)).
\]
When the tuples are uniformly bounded, joint moments with these \(P_i\) also converge by approximation, since the squared \(2\)-norm of a difference of projections is at most its rank.
This is the diagonal construction of [C454, (4)](Yin_C_A0454_v1.md#kernel-subspaces-in-a-sofic-approximation).

Suppose now that \(x(i)\) are uniformly bounded, and for each \(i\) a family \(\mathcal V_i\) of unitaries satisfies (1) with a common constant on **each joint tuple** \((x(i),u)\), \(u\in\mathcal V_i\).
Use diagonal amplification of \(u\) on the fixed outer coordinates.
Then
\[
  \sup_{u\in\mathcal V_i}\|[P_i,u]\|_2\longrightarrow0
      \quad\Longrightarrow\quad
  \sup_{u\in\mathcal V_i}\operatorname{rk}[P_i,u]\longrightarrow0.   \tag{17}
\]
Apply (16) with \(F^{(a)}(x(i),u)=[P^{(a)}(x(i)),u]\).
Its rank distance to the actual commutator is at most twice that of the corresponding projections, independently of \(u\).
One can therefore take the supremum in (16) first.
For instance all permutation matrices on the internal sites are permitted for the integral group models above.
No identification of a limiting joint trace with a regular trace on an amalgam is required.

The same assertions apply to countably many original letters if each fixed finite sublist has the stated bounds, with constants allowed to depend on that sublist.
Indeed each system and each argument using (15) at fixed \(a\) involves only finitely many letters.
In (17) require a constant uniform over the adjoined unitaries at each such fixed sublist.
In particular if \(P\) lies in the von Neumann algebra of a sublist on which these unitaries asymptotically commute in \(2\)-norm uniformly for each fixed letter, the premise in (17) follows.
Approximate \(P\) in \(2\)-norm by a fixed polynomial matrix \(Z\) in that sublist, using density of the generated algebra on the trace vector.
Joint moment convergence transfers the approximation error to \(P_i,Z(x(i))\).
The commutator with \(Z(x(i))\) tends uniformly to zero by expansion, including for the adjoint letters by unitarity.
The triangle inequality gives an upper limit at most \(2\|P-Z(x)\|_2\) for the left side in (17), and the approximation error is arbitrary.

### Boundaries and attribution

* Individual lower bounds for every fixed integral matrix, even accompanied by convergence of all integral ranks, cannot replace the bound on the limit in the weaker pair of assumptions.
  Take a real transcendental \(\alpha\), \(x(i)=\alpha+1/i\), \(x=\alpha\) with the scalar trace.
  Every fixed integral \(*\)-polynomial matrix has the same rank at all these points by its minors after replacing the adjoint letter by the letter.
  Its positive singular values thus stay bounded away from zero when present, by convergence in fixed dimension.
  But \(X-\alpha\) has rank one on every model and rank zero at the limit.
* For arbitrary traces even the nonnegative integral bound does not imply equality of conjugate ranks as in [C352](Yin_C_A0352_v1.md#varying-the-archimedean-sizes).
  The scalar tuple \(x=\mathrm i\) gives Gaussian integer matrices for every integral test.
  The product of nonzero eigenvalues of each Gram matrix is a positive integer by the characteristic polynomial, with the empty product equal to one.
  Yet \(X-\mathrm i\) and \(X+\mathrm i\) have different ranks.
  The group-basis conjugation used in C352 is unavailable here.
* No comparison uniform in the coefficients of the output matrix is claimed in (15).
  For \(F_t=tI\) the entire mass is at \(t\) for each \(t>0\), however small.
* Separate control of the two marginals does not suffice in (17).
  In normalized size two take \(P=\operatorname{diag}(1,0)\) and
  \[
       u_t=\begin{pmatrix}\cos t&\sin t\\ \sin t&-\cos t\end{pmatrix}
                 \qquad(0<t<1).
  \]
  Each marginal satisfies all nonnegative integral tests since it is unitarily equivalent to an integer diagonal matrix.
  The commutator has both singular values equal to \(\sin t\), so its \(2\)-norm tends to zero as \(t\downarrow0\) while its normalized rank stays one.

The [source inspection of Jaikin-Zapirain](../audits/literature/JZ19/Yin_U001.md#rank-and-approximation-definitions) records Theorem 1.3, p. 470, for sofic approximations and Theorem 10.1, p. 530, for general approximations with sofic coefficient groups.
The [product tests of C458](Yin_C_A0458_v1.md#statement) have a different hypothesis on the ranks of integral matrices over several tuples.
The proof here uses the number field and simultaneous approximation results cited above, with the linear tests (7) and the finite sum (13) for this extension.
It does not prove (1) for arbitrary hyperlinear approximations, quantization of complex ranks, or permanence of the determinant bound under direct products.

## Current assessment

[Selected decision](#decision-reviewed-tracial-limits)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-16T01:26 |
| status | open |
| reason | Check the extension to arbitrary tracial tuples with a linear loss, including the two ends of the restricted system, removal of uniform norm bounds in the main result and the stronger joint assumptions for uniform rank estimates. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The common lower bound and the weaker pair of assumptions, rectangular matrices, arbitrary tracial limits, intersections and joint moments. |
| argument | [Limits](#passage-to-an-arbitrary-limit-trace) | Moment convergence, tails and (3). |
| argument | [Metric](#changes-of-metric) | Change on a kernel and complementary supports in (4). |
| argument | [Field bound](#an-estimate-over-a-number-field-with-only-linear-tests) | The independent scalar letters and the logarithm on the bidiagonal system. |
| argument | [Restriction](#the-size-of-the-kernel-in-restriction-of-scalars) | Integer matrix (7), grid average, basis costs and the limit in (5). |
| argument | [Maximum](#maximality-at-independent-parameters) | Application to independent variables, the proximity sum (10)–(11) and choice of constants. |
| argument | [Embeddings](#interpolation-and-separating-a-single-embedding) | Integer interpolation, separable basis, finite sum and rectangular linearization. |
| argument | [Systems](#images-of-kernels-and-intersections) | Affiliated modules, rank distances and finite equations involving relative inverses. |
| argument | [Moments](#joint-moments) | Polynomial approximation, truncations and verification for varying operator norms. |
| argument | [Uniform estimates](#uniform-control-for-fixed-systems-and-their-rank-limits) | Equations (15)–(17), arbitrary bounded tuples, approximating projections, group models and limitations. |
| dependency | [C641](Yin_C_A0641_v1.md#singular-limits) | Weak convergence with bounded support and lower bounds for omitted-zero logarithms. |
| dependency | [C347 v7](Yin_C_A0347_v7.md#pseudodeterminants-under-a-change-of-metric) | Metric changes and calculation on the initial and final supports. |
| dependency | [Fuglede and Kadison](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Bounded multiplicativity on the identified corners. |
| dependency | [Haagerup and Schultz](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Bounded triangular determinant. |
| dependency | [C471](Yin_C_A0471_v1.md#paying-only-for-the-denominator-ideal) | Norm of the ideal, integral basis and choice of auxiliary variables. |
| dependency | [C472](Yin_C_A0472_v1.md#decision-reviewed-summed-proximity) | Simultaneous proximity at embeddings in (1). |
| dependency | [C128](Yin_C_A0128_v1.md#interpolation-on-the-coordinate-ring) | Algebraic rank sublevels and finite interpolation. |
| dependency | [C476](Yin_C_A0476_v1.md#independent-parameters) | Contradiction at an independent point and evaluation on conjugates. |
| dependency | [C158 v2](Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems) | Coordinate images by finite equations, verified here for the tracial algebras. |
| dependency | [Anantharaman and Popa](../audits/literature/Miy26/Yin_U004.md#miy26-u004) | The affiliated algebra operations in Theorem 7.2.8. |
| dependency | [C417](Yin_C_A0417_v1.md#operations-and-limits) | Approximating projections in the rank closure. |
| dependency | [C454](Yin_C_A0454_v1.md#kernel-subspaces-in-a-sofic-approximation) | The diagonal construction for projection approximants. |
| dependency | [Jaikin-Zapirain](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions) | Regular expressions and projections in the actual regular closure. |
| dependency | [C458](Yin_C_A0458_v1.md#general-approximations) | Normalization and word traces of general permutation models. |
| support | [C475](Yin_C_A0475_v1.md#decision-reviewed-weighted-lattice) | Comparison with the earlier finite-field estimate. |
| support | [C449](Yin_C_A0449_v1.md#approximation-in-the-marked-topology) | Moment comparison by powers. |
| support | [C459](Yin_C_A0459_v1.md#model-projections-and-permutations) | Application to approximations and the role of the two models. |
| support | [C352](Yin_C_A0352_v1.md#varying-the-archimedean-sizes) | Contrast with the equality of conjugate ranks under the group trace. |

### Decision reviewed-tracial-limits

| Field | Value |
| --- | --- |
| date | 2026-12-16T01:34 |
| status | proved |
| reason | Bidiagonal linear tests keep the kernel dimension bounded during restriction of scalars. The integer grid bounds the sum of ranks at the conjugate evaluations, and lower semicontinuity then suffices for individual convergence. The comparison with C475 concerns finite matrices over number fields. R677 directly verified the part of C641 used here. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The common lower bound and the weaker pair of assumptions, rectangular matrices, arbitrary tracial limits, intersections and joint moments. |
| argument | [Limits](#passage-to-an-arbitrary-limit-trace) | Moment convergence, tails and (3). |
| argument | [Metric](#changes-of-metric) | Change on a kernel and complementary supports in (4). |
| argument | [Field bound](#an-estimate-over-a-number-field-with-only-linear-tests) | The independent scalar letters and the logarithm on the bidiagonal system. |
| argument | [Restriction](#the-size-of-the-kernel-in-restriction-of-scalars) | Integer matrix (7), grid average, basis costs and the limit in (5). |
| argument | [Maximum](#maximality-at-independent-parameters) | Application to independent variables, the proximity sum (10)–(11) and choice of constants. |
| argument | [Embeddings](#interpolation-and-separating-a-single-embedding) | Integer interpolation, separable basis, finite sum and rectangular linearization. |
| argument | [Systems](#images-of-kernels-and-intersections) | Affiliated modules, rank distances and finite equations involving relative inverses. |
| argument | [Moments](#joint-moments) | Polynomial approximation, truncations and verification for varying operator norms. |
| argument | [Uniform estimates](#uniform-control-for-fixed-systems-and-their-rank-limits) | Equations (15)–(17), arbitrary bounded tuples, approximating projections, group models and limitations. |
| dependency | [C641](Yin_C_A0641_v1.md#singular-limits) | Weak convergence with bounded support and lower bounds for omitted-zero logarithms. |
| dependency | [C347 v7](Yin_C_A0347_v7.md#pseudodeterminants-under-a-change-of-metric) | Metric changes and calculation on the initial and final supports. |
| dependency | [Fuglede and Kadison](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Bounded multiplicativity on the identified corners. |
| dependency | [Haagerup and Schultz](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Bounded triangular determinant. |
| dependency | [C471](Yin_C_A0471_v1.md#paying-only-for-the-denominator-ideal) | Norm of the ideal, integral basis and choice of auxiliary variables. |
| dependency | [C472](Yin_C_A0472_v1.md#decision-reviewed-summed-proximity) | Simultaneous proximity at embeddings in (1). |
| dependency | [C128](Yin_C_A0128_v1.md#interpolation-on-the-coordinate-ring) | Algebraic rank sublevels and finite interpolation. |
| dependency | [C476](Yin_C_A0476_v1.md#independent-parameters) | Contradiction at an independent point and evaluation on conjugates. |
| dependency | [C158 v2](Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems) | Coordinate images by finite equations, verified here for the tracial algebras. |
| dependency | [Anantharaman and Popa](../audits/literature/Miy26/Yin_U004.md#miy26-u004) | The affiliated algebra operations in Theorem 7.2.8. |
| dependency | [C417](Yin_C_A0417_v1.md#operations-and-limits) | Approximating projections in the rank closure. |
| dependency | [C454](Yin_C_A0454_v1.md#kernel-subspaces-in-a-sofic-approximation) | The diagonal construction for projection approximants. |
| dependency | [Jaikin-Zapirain](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions) | Regular expressions and projections in the actual regular closure. |
| dependency | [C458](Yin_C_A0458_v1.md#general-approximations) | Normalization and word traces of general permutation models. |
| support | [C475](Yin_C_A0475_v1.md#decision-reviewed-weighted-lattice) | Comparison with the earlier finite-matrix estimate over number fields. |
| support | [C449](Yin_C_A0449_v1.md#approximation-in-the-marked-topology) | Moment comparison by powers. |
| support | [C459](Yin_C_A0459_v1.md#model-projections-and-permutations) | Application to approximations and the role of the two models. |
| support | [C352](Yin_C_A0352_v1.md#varying-the-archimedean-sizes) | Contrast with the equality of conjugate ranks under the group trace. |
| support | [Anantharaman and Popa on GNS](../literature/pdf/AP18.pdf#page=51) | Section 2.6.1 and Remark 2.6.3, also Proposition 2.4.5 on dimensions. |
| support | [Balci and Skandalis](../literature/pdf/BS15.pdf#page=9) | Proposition 4.1 on continuity, Lemma 4.3 and Proposition 4.4 for comparison with algebraic coefficients, and Proposition 4.5 at sofic traces. |
| review | [R677](../audits/reviews/Yin_R_A0677_v1.md#finding) | All conclusions for tracial tuples including (15)–(17), the weaker hypotheses, examples and uses of the cited inputs. |

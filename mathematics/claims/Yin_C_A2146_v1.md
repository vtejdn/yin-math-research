---
author: Yin
---

# Division modulo a kernel and exponential decay of the projection at an exact pair

Let two matrices of exponentially decreasing convolutions compose to zero on a group acting freely on the vertices of a hyperbolic graph of bounded valence.
If the closed image of the first equals the kernel of the second, the **actual orthogonal projection** onto this common space has exponentially decreasing coefficients in square norm.
Neither image has to be closed before taking the closure.
For an arbitrary matrix, even without such an exact pair, division modulo its kernel is bounded from an exponentially weighted space to ordinary square norm.
Every sufficiently small positive weight works.

I obtained the estimates for Yin on 27 December 2026 UTC on [A0001](../tasks/Yin_T_A0001_v1.md#contract), [A0003](../tasks/Yin_T_A0003_v3.md#contract) and [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S99](../strategies/Yin_S_A0099.md#next-discriminating-step-and-decision-conditions), [S13](../strategies/Yin_S_A0013.md#next-discriminating-step-and-decision-conditions) and [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions).
For comparison [C58](Yin_C_A0058_v1.md#statement) uses bounded rationality on free subgroups.
Here we extend the [weighted division method of C2144](Yin_C_A2144_v1.md#statement) to rectangular matrices at every rank.
Only the first block of the limiting optimal operator is used, and it may lose rank from the regularized graphs.
Two separate approximations allow angular cutoffs at an exact pair.

## Statement

### Spaces

Use the [setting of C1162](Yin_C_A1162_v1.md#statement).
A group \(H\) acts on the right, freely on vertices, by automorphisms of a nonempty connected bounded-valence hyperbolic graph \(X\).
Fix \(o\in X\).
Use the regular spaces on \(oH\), identified with \(\ell^2(H)\), and a common normalized unitary two-cocycle, possibly trivial.
Matrices act by twisted left convolution, equivalently they intertwine the right projective translations with these phases.
Write \(\mathrm t\) for the group trace summed on matrix diagonals.
Use Hilbert space norms on vectors and operator norms on operators, both denoted by \(\|\cdot\|\).

For \(z\in X\), set
\[
             \|\xi\|_{t,z}^2
                 =\sum_{y\in oH} e^{2t d(y,z)}\|\xi(y)\|^2
\]
and write \(\mathcal H_{t,z}\) for the space of finite norm with the appropriate number of coordinates.
For equivariant matrices use
\[
               |Y|_t^2
                  =\sum_{[(x,y)]} e^{2t d(x,y)}\|Y_{xy}\|_{\rm HS}^2 .
\]
The sum uses one pair per orbit, well defined because the phases are unitary.
It also allows output rows on all of \(X\), with countably many labels per vertex as in C1162.
For an ordinary matrix on \(oH\) this is the squared norm of its Fourier coefficients weighted by \(e^{t d(o,oh)}\).
Call such a matrix exponentially decreasing if this norm is finite at some positive \(t\).

### The estimates

Take \(A\) of size \(k\)-by-\(n\) with \(|A|_\eta<\infty\) for some \(\eta>0\) and put
\[
                  p=\pi_{\overline{\operatorname{im}A}}
                    =I-\pi_{\ker A^*}.
\]
For every sufficiently small \(t>0\) there is a constant \(C<\infty\) independent of centers such that
\[
 \boxed{\qquad
       \|Yp\|\le C |YA|_t,\qquad
       \|p\xi\|\le C\|A^*\xi\|_{t,z}.\qquad}                       \tag{1}
\]
Here \(Y\) is any equivariant matrix with \(k\) input columns and \(|Y|_t<\infty\), allowing the full output space.
Take \(\xi\in\mathcal H_{t,z}\).
The second estimate controls the distance to the **full** kernel of \(A^*\).
For finite propagation \(r\), a unit vector supported in a ball of radius \(R\) at distance at least \(b>0\) from this kernel satisfies
\[
                         \|A^*\xi\|\ge b C^{-1}e^{-t(R+r)} .
\]
All statements apply also with the roles of \(A,A^*\) reversed.

The following conditions are equivalent.

1. \(p\) is exponentially decreasing.
2. There is a finite matrix \(B\) of exponentially decreasing convolutions with \(\overline{\operatorname{im} B}=\ker A^*\).
3. There is a family of exponentially decreasing columns in \(\ker A^*\), with a common positive exponent, whose right translates span this kernel densely.

For the ordinary untwisted action of a torsion-free group the common exponent in condition 3 can be dropped, requiring just some positive exponent for each column.

When these conditions hold, for every sufficiently small \(t>0\) there are \(0<\beta<t\) and \(C'<\infty\), independent of \(z\), with
\[
                   \|p\xi\|_{\beta,z}\le C'\|A^*\xi\|_{t,z}
                          \qquad(\xi\in\mathcal H_{t,z}).            \tag{2}
\]
In particular without any further hypothesis this holds when \(A^*\) is injective.
For a general matrix (1) shows that the closure in \(\mathcal H_{t,z}\) of \(A^*\mathcal H_{t,z}\) lies in the actual range of \(A^*\) on ordinary square summable columns.
Under the equivalent conditions every element of that closure has its minimum norm preimage in \(\mathcal H_{\beta,z}\).
No closed image assertion at unchanged weight is made.

For the limit \(T\) of the first blocks of regularized optimizers constructed below, there is a factorization \(A=ZT\) with \(T\) exponentially decreasing into the full output space and \(Z\) bounded above and bounded below on \(\overline{\operatorname{im} T}\).
Thus for some \(0<a\le b<\infty\)
\[
       a^2 T^*T\le A^*A\le b^2 T^*T .                               \tag{3}
\]
In particular the omitted-zero logarithms are finite together.
The argument supplies no bound on the constants of (1) as \(t\) tends to zero and does not prove determinant class in general.

## Argument

### The estimate on represented rows with arbitrary centers

Use \(0<t<\eta\) small enough for [C1162 (9)](Yin_C_A1162_v1.md#geodesic-cuts-with-many-centers).
Products \(Y A\) are continuous in the norm \(|Y|_t\), and \(A,A^*\) preserve the vector spaces with weight \(t\).
Indeed the scalar matrix of block norms of \(A\) with the extra factor \(e^{t d(x,y)}\) acts boundedly by [C1162 (4)–(5)](Yin_C_A1162_v1.md#summing-a-kernel-over-orbits) with the remaining exponent \(\eta-t\).
Use the triangle inequality for the weight and apply this majorant to vectors or to each weighted row.
In particular kernels of finite weighted norm at a positive exponent act boundedly.

For \(s>0\) use the surjection
\[
           B_s=[A,e^{-s}I_k],\qquad W_s=X_s B_s
\]
where \(W_s\) is the optimizer of [C1162 (6)–(8)](Yin_C_A1162_v1.md#allowing-every-orbit-in-the-variational-problem) normalized as in [C2144 (5)](Yin_C_A2144_v1.md#a-uniform-estimate-on-rows).
Here the rank is \(k\), and \(|W_s|_t^2\le k\).
The factorization follows since \(W_s\) kills the kernel of \(B_s\), taking \(X_s\) from the last block times \(e^s\).
Write \(\pi_s\) for the closed image projection of \(W_s\).

For every equivariant \(U\) of finite \(|U|_t\) killing \(\ker B_s\), there is a unique \(Z_U\) with
\[
              Z_U\pi_s=Z_U,\qquad Z_U W_s=U,\qquad
                             \|Z_U\|\le K |U|_t                    \tag{4}
\]
for a constant independent of \(s\) and \(U\).
We spell out the passage from [the one-center proof of C2144 (4)–(7)](Yin_C_A2144_v1.md#a-uniform-estimate-on-rows) to the present graph.
Write \(W,\pi,Z\) temporarily for \(W_s,\pi_s,Z_U\).
Rescaling the variational inequality to the bound \(k\) gives
\[
             \mathrm t((W^*W+\rho I)^{-1}U^*U)\le |U|_t^2
                                                     \quad(\rho>0).
\]
Testing one translated row at a time gives its representing vector in \(\operatorname{ran}\pi\), of norm at most the weighted norm of that row at its own center, by the argument of C1162 (8).
Indeed the functional on \(Wv\) defined by pairing the test row with \(v\) has at most that norm by Cauchy–Schwarz with \(W^*W+\rho I\) and passage to the limit.
Uniqueness there gives equivariance, also with the projective phases.
Thus \(Z\) is initially defined rowwise, with \(|Z|_0\le |U|_t\).
The same inequality with an arbitrary single row annihilating the kernel, at any \(z\in X\), gives
\[
                       \|\pi v\|\le\|W^*v\|_{t,z}                   \tag{5}
\]
whenever the right side is finite.

Write \(b_p\) for the kernel square norm with weight \((1+d)^p\), using \(p\) locally as a nonnegative exponent.
The [iteration after C1162 (14)](Yin_C_A1162_v1.md#geodesic-cuts-with-many-centers) bounds every fixed \(b_p(\pi)\) uniformly.
Choose one rectangle \(E,F_1\) and its ramp \(f\) per center \(z\) in a set \(V\) of orbit representatives, padding the bounded lists with empty rectangles.
Use \(V_z(x)=(1+d(x,z))^p\), the spherical pieces \(Q_{im}\) of C1162, their sum \(Q_m\) and the multiplication \(D_{z,R}\) by \(e^{t d(y,z)}\) cut off to the ball of radius \(R\).
Assume \(b_p(Z)<\infty\).

Take the square sum over \(z\in V\) of the ordinary Hilbert–Schmidt norms of
\[
 V_z E Z f W D_{z,R}
       =V_z E U f D_{z,R}+V_z E Z(fW-Wf)D_{z,R}.
\]
The first term costs at most \(C_p |U|_t\) in this norm by the separation of \(E\) from \(f\ne0\).
Indeed if \(d(x,z)=m\), the weight at \(y\) on this term is bounded by \(e^{t d(x,y)+2t B_*-tm}\) and each pair orbit occurs only boundedly often at this \(m\), by C1162 (10).
For the second term insert \(Q_{0m},Q_{1m}\) between \(Z\) and the commutator.
For \(Q_{0m}\) the \(Z\) factor has operator norm at most \(C(1+m)^{p+1}b_p(Z)\) at each center, and the commutator factor has square-summed Hilbert–Schmidt norm at most \(C e^{-tm}|W|_t\).
For \(Q_{1m}\) the first factor has square-summed Hilbert–Schmidt norm at most \(C_p b_p(Z)\), and the second has operator norm at most \(C(1+m)e^{-tm}|W|_t\) at each center.
These are exactly the estimates of C1162 (13), with the two bounds for the left factor valid for any such kernel by the shell inequality and (10).
They are summable after multiplication.
The identities first hold on entries by rowwise summation.
Let \(R\to\infty\) in the squared row norms, verifying the domain condition of (5) for each row.
Thus \(V_z E Z f\pi\) has square-summed Hilbert–Schmidt norm at most \(C_p(|U|_t+b_p(Z))\).

In \(E Z(1-f)\pi F_1 V_z\) insert \(Q_m\) after \(Z\).
At each center \(\|ZQ_m\|\le C(1+m)|Z|_0\) by the shell inequality with one vector on a sphere.
The square-summed Hilbert–Schmidt norm of \(Q_m(1-f)\pi F_1 V_z\) is at most \(C_p(1+m)^{-3}b_{p+3}(\pi)\).
Here use the reversed rectangle to get \(m+d(y,z)\le d(w,y)+2B_*\) on the indicated pairs \(w,y\) with \(d(w,z)=m\), then use (10) of C1162.
This again gives summability.

Adding the two pieces gives the rectangle bound for \(Z=Z\pi\) with the weight at the nearer endpoint.
Using all rectangles and the middle third of each geodesic as in C1162 (14) gives
\[
                   b_{p+1/2}(Z)\le C_p(|U|_t+b_p(Z)).
\]
Indeed each pair orbit at distance \(m\ge6\) supplies at least \(m/6\) distinct terms with the smaller center distance at least \(m/3\).
Iteration from \(|Z|_0\le |U|_t\) bounds every fixed polynomial moment.
Use the shell inequality at exponent two for the operator norm.
This proves (4), with uniqueness by density on the range projection.
All inequalities on the graph used absolute block norms, so the common multiplier requires no change in them.

### First block in the limit

Let \(Z_s\) represent \(B_s\) itself, so \(Z_s X_s=I_k\) since \(B_s\) is onto.
For any \(Y\) as in (1), \(Y Z_s\) represents \(Y B_s\).
Thus
\[
                \|Y Z_s\|\le K |Y B_s|_t .                          \tag{6}
\]
Choose the positive square roots at orbit representatives in the [compactness argument of C1162](Yin_C_A1162_v1.md#allowing-every-orbit-in-the-variational-problem).
Along a sequence \(s\to\infty\) this gives
\[
           W_s=[X_s A,e^{-s}X_s]\longrightarrow [T,J]
\]
in operator norm and weakly in the weighted Hilbert space, by the bound on \(|W_s|_t\) and entry convergence.
Take a further subsequence with \(Z_s\) converging in the weak operator topology to \(Z\), using (4) and separability.
All fixed polynomial moments of this \(Z\) are finite by the preceding estimates and finite subsums.
Since \(Z_s W_s=B_s\), we have \(ZT=A\).
Equation (6) gives
\[
                           \|Y Z\|\le K |Y A|_t .                    \tag{7}
\]
In particular for \(v\) in the input of \(A\)
\[
                     \|Y A v\|\le K |Y A|_t\|T v\|.
\]
We need this comparison also for the difference between \(T\) and an approximating \(Y A\).
The block \(T\) lies in the weighted norm closure of the linear space of these \(Y A\), since each \(X_s\) has finite \(|X_s|_t\) and this closure is weakly closed.
The inequality extends to that closure in place of \(Y A\) by norm continuity.
Choose \(Y_0\) with \(K|T-Y_0 A|_t<1/2\).
It follows that
\[
                    \|Tv\|\le 2\|Y_0\|\|Av\|.
\]
Thus \(Z\) on the closed image of \(T\) maps boundedly and with bounded inverse onto the closed image of \(A\).
This also holds for the zero image, where any positive lower bound works.
It gives (3) and \(\|Yp\|\le C|YA|_t\) by (7).
The comparability of positive singular counting functions up to constant rescaling follows by injection of the smaller low spectral space into the larger one by orthogonal projection, using (3) and equality of kernels as in [C2144](Yin_C_A2144_v1.md#the-logarithm-left-after-the-change-of-rows).
The two logarithms are then finite together by integration near zero.

For a vector \(\xi\) in (1), prescribe one row with adjoint vector \(\xi\) at \(z\), with its projective translates and zeros elsewhere.
The weighted norm of the resulting \(YA\) is \(\|A^*\xi\|_{t,z}\).
The operator norm of \(Yp\) dominates the norm of the adjoint on that output basis vector, namely \(\|p\xi\|\).
This proves (1), including the asserted ball estimate by propagation.
No comparison of the rank of \([T,J]\) with that of the approximating graphs was required.

### An angular estimate without finite propagation

Assume condition 2 and decrease \(\eta>0\) so that both \(|A|_\eta, |B|_\eta\) are finite.
Fix a base vertex \(w\) and abbreviate \(d(x,w)=l(x)\).
Take a visual exponent \(\alpha>0\) as in C1162 (9), \(0<\theta\le\alpha\) with \(3\theta<\eta\), and \(0<t\le\theta/2\) in the range of (1) for both matrices.
Use the metric \(\sigma_w\) from that construction and the cutoffs of [C2144 (11)–(12)](Yin_C_A2144_v1.md#an-exponential-estimate-from-the-angular-cutoffs).
Explicitly, for \(m\ge1\) and \(l(z)=m\), set \(f_z(x)=h(e^{\alpha m}\sigma_w(x,z))\), where \(h\) equals one through one, decreases linearly to zero at two and stays zero.
For \(l(x)\ge m\) a geodesic prefix provides a \(z\) with \(f_z(x)=1\).
If \(f_z(x)\ne0\) then
\[
             l(x)\ge m-c,\qquad d(x,z)\le l(x)-m+2c,
                        \qquad c=\alpha^{-1}\log4 .
\]
Indeed \((x|z)_w\ge m-c\) by the lower metric bound, also valid directly when \(x=z\).
There are boundedly many such \(z\) for each fixed \(x,m\), since their pairwise products at \(w\) are at least \(m-c-\delta\) for the graph product constant \(\delta\).

Let \(D=A^*\) or \(B^*\) and put \(\mu=\theta-t>0\).
For arbitrary square summable \(\zeta\) we claim
\[
 \sum_{l(z)=m}\|[D,f_z]\zeta\|_{t,z}^2
                 \le C_0\sum_y e^{-2\mu|l(y)-m|}\|\zeta(y)\|^2 .     \tag{8}
\]
Indeed with \(r=d(x,y)\) the upper metric bound, the Lipschitz bound and \(0\le f_z\le1\) give
\[
            |f_z(x)-f_z(y)|\le e^{\theta(r+m-l(y))}
\]
using \((x|y)_w\ge l(y)-r\).
A nonzero difference requires \(l(y)\ge m-c-r\) and \(d(x,z)\le l(y)-m+2c+2r\).
Consequently
\[
       e^{t d(x,z)}|f_z(x)-f_z(y)|
              \le C_1 e^{3\theta r}e^{-\mu|l(y)-m|}.
\]
In fact the first bound gives exponent \((\theta+2t)r-\mu(l(y)-m)\) up to a constant, and changing to absolute value costs at most \(2\mu(c+r)\).
For fixed \(x,y,m\) at most boundedly many \(z\) contribute.
Take the square norm over these \(z\) at each \(x\), using the triangle inequality for the sum in \(y\).
The resulting majorant is the scalar kernel \(e^{3\theta d(x,y)}\|D_{xy}\|_{\rm HS}\) applied to \(e^{-\mu|l(y)-m|}\|\zeta(y)\|\), up to a constant.
This kernel is bounded by the remaining exponent \(\eta-3\theta\) and C1162 (5).
This proves (8) by summing in \(x\), first on finite vectors and then by passage to the limit.
The estimate in particular gives continuity from ordinary square norm into each indicated weighted norm for the commutator.

### Using both sides of the common space

Fix \(\xi\in\mathcal H_{t,w}\) and put \(\zeta=p\xi\).
We do not know that \(f_z\zeta\) lies in the domain in (1).
Instead take finite vectors \(h_i\) with \(B h_i\to(I-p)\xi\) in ordinary square norm, possible by the hypothesis and boundedness.
Use \(\xi-B h_i\) as approximants to \(\zeta\).
Their images by \(A^*\) are exactly \(A^*\xi\).
Each approximant belongs to \(\mathcal H_{t,z}\) since changing the center changes the weight by at most a constant.
Apply (1) with \(A\) to \(f_z(\xi-B h_i)\).
Using (8) on the commutator to pass to the limit gives
\[
           \|p f_z\zeta\|\le C
              \big(\|f_z A^*\xi\|_{t,z}+\|[A^*,f_z]\zeta\|_{t,z}\big).
\]
For \(I-p\) use different approximants \(A g_i\to\zeta\) with \(g_i\) finite.
Here \(B^* A g_i=0\).
Applying (1) for \(B\) and using (8) gives
\[
                      \|(I-p) f_z\zeta\|\le C\|[B^*,f_z]\zeta\|_{t,z}.
\]
Square and sum over \(l(z)=m\).
The covered vertices and the orthogonality of the two projections give
\[
  \sum_{l(y)\ge m}\|\zeta(y)\|^2
  \le C_2 e^{-2tm}\|A^*\xi\|_{t,w}^2+
       C_2\sum_y e^{-2\mu|l(y)-m|}\|\zeta(y)\|^2 .                   \tag{9}
\]
The first term used the distance and multiplicity bounds where \(f_z\ne0\).

For an integer \(N\ge1\) multiply by \(e^{2\beta m}\) and sum from \(1\) to \(N\), with \(0<\beta\le t/2\).
Put \(S_N=\sum_y e^{2\beta\min(l(y),N)}\|\zeta(y)\|^2\).
The left side is \((S_N-\|\zeta\|^2)/(1-e^{-2\beta})\).
The first sum on the right is bounded by \(C_3\|A^*\xi\|_{t,w}^2\), and the second by \(C_3 S_N\), uniformly in \(N,\beta\).
For the latter use \(\mu\ge t\) and
\(m\le\min(l(y),N)+|m-l(y)|\).
Choose \(\beta\) with \(C_3(1-e^{-2\beta})<1/2\), absorb and use (1) on \(\|\zeta\|\).
Taking \(N\) to infinity proves (2).
Applying (2) to all identity basis vectors gives condition 1 since \(A^*\) is exponentially decreasing.

### Completing the equivalence

Condition 1 gives condition 2 by taking \(B=I-p\), and condition 2 gives condition 3 by taking the columns at the identity.
Under condition 3 select a countable subfamily \(B_i\) with the same closed span of translates, by separability.
Each column gives a bounded intertwiner by using its translates with the specified phases.
For a common exponent \(u>0\), \(B_i B_i^*\) has finite \(|\cdot|_{u/2}\) by the product estimate at the start of the argument.
Choose positive scalars \(a_i\) so
\(\sum_i a_i |B_i B_i^*|_{u/2}<\infty\).
Then \(B=\sum_i a_i B_i B_i^*\) converges in this weighted norm and in operator norm.
Its kernel is the intersection of the kernels of \(B_i^*\) by positivity, so its closed image is \(\ker A^*\), giving condition 2.
Use the zero matrix if the family is empty.

In the ordinary torsion-free case every finite subfamily has integer rank by [C1165 (1)](Yin_C_A1165_v1.md#statement), using the minimum of the finitely many exponents.
A finite subfamily of largest rank therefore has the whole closed span, since adjoining another column preserves the dimension and the trace is faithful.
This gives a common exponent even with the weaker hypothesis.

Finally for a converging sequence of images in \(\mathcal H_{t,z}\), (1) makes the projected preimages Cauchy in ordinary norm.
They converge to the unique preimage in the orthogonal complement of the kernel by continuity of \(A^*\).
Under the equivalent conditions (2) gives the same conclusion with convergence in \(\mathcal H_{\beta,z}\).

## Current assessment

[Selected decision](#decision-reviewed-exact-pair)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T21:46 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Estimates (1)–(3), the ball bound, the equivalence including the ordinary torsion-free case, the two image closure conclusions and logarithmic comparison. |
| argument | [Argument](#argument) | Many-center and twisted estimates for the representing operator, the weak limit and weighted closure, the angular commutator with infinite propagation, density from the two complementary sides and absorption. |
| dependency | [C1162](Yin_C_A1162_v1.md#decision-reviewed-projection-tests) | Twisted graph setup, shell estimates, optimizer, compactness across orbits, separators and the moment iteration for the output projection. |
| dependency | [C2144](Yin_C_A2144_v1.md#decision-reviewed-weighted-division) | The rescaling, representation of other rows, and angular cutoff method in the finite propagation injective Cayley graph case. |
| dependency | [C1165](Yin_C_A1165_v1.md#decision-reviewed-graph-ranks) | Integral ranks of finite exponentially decreasing lists for untwisted torsion-free groups. |
| support | [C58](Yin_C_A0058_v1.md#statement) | Earlier exponential projection result on free subgroups. |

### Decision reviewed-exact-pair

| Field | Value |
| --- | --- |
| date | 2026-12-27T21:55 |
| status | proved |
| reason | I accept the bounds at arbitrary rank and the criterion for exponential decay of the projection itself. The argument uses two independent approximating sequences in complementary closed images and works on all vertex orbits with the common multiplier. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Estimates (1)–(3), the ball bound, the equivalence including the ordinary torsion-free case, the two image closure conclusions and logarithmic comparison. |
| argument | [Argument](#argument) | Many-center and twisted estimates for the representing operator, the weak limit and weighted closure, the angular commutator with infinite propagation, density from the two complementary sides and absorption. |
| dependency | [C1162](Yin_C_A1162_v1.md#decision-reviewed-projection-tests) | Twisted graph setup, shell estimates, optimizer, compactness across orbits, separators and the moment iteration for the output projection. |
| dependency | [C2144](Yin_C_A2144_v1.md#decision-reviewed-weighted-division) | The rescaling, representation of other rows, and angular cutoff method in the finite propagation injective Cayley graph case. |
| dependency | [C1165](Yin_C_A1165_v1.md#decision-reviewed-graph-ranks) | Integral ranks of finite exponentially decreasing lists for untwisted torsion-free groups. |
| support | [C58](Yin_C_A0058_v1.md#statement) | Earlier exponential projection result on free subgroups. |
| review | [R2115](../audits/reviews/Yin_R_A2115_v1.md#finding) | Independent review of the twisted row estimate, weak limit, commutator estimates, exact pairs and closure statements. |

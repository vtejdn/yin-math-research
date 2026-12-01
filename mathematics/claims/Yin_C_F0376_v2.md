---
author: Yin
---

# Ordinary logarithm at zero for the three-channel alternating sign pencil

<a id="statement"></a>
## Even physical sizes and the full limsup

At every size let \(Z_1,Z_2,Z_3\) be independent real symmetric matrices with zero diagonals and independent uniform signs above the diagonal.
Put \(B_1=E_{23}-E_{32}, B_2=E_{31}-E_{13}, B_3=E_{12}-E_{21}\), \(K_N=N^{-1/2}\sum B_c\otimes Z_c\), and \(H_N=iK_N\).
The channel dimension is three and the energy is the prescribed value zero.
This version continues the [exact rank result](Yin_C_F0376_v1.md#statement) for the same law.
Write \(U_N=(3N)^{-1}\log|\det H_N|\), with \(\log 0=-\infty\).
The free target \(u=\tfrac12\log 2-\tfrac12\) is the logarithmic integral of the semicircle of variance two, the [free law of this pencil](Yin_C_F0356_v5.md#pauli).
The candidate conclusions are \(U_N\to u\) in probability through all even \(N\) and \(U_{2^j}\to u\) almost surely under every coupling across dimensions.
At odd physical sizes \(U_N=-\infty\) identically by skew symmetry, and the all-size almost-sure limsup equals \(u\) under every coupling.
The proof controls products of the bottom values and does not give a polynomial floor for the smallest nonzero singular value.

<a id="argument"></a>
<a id="guards"></a>
## Physical and channel estimates for old blocks

Work in physical-site ordering.
Throughout the construction of each even size \(N\), all principal blocks retain the common normalization \(N^{-1/2}\).
A principal block \(K\) of \(M=N-o(N)\) consecutive physical sites has the native law scaled by \(\sqrt{M/N}\); constants in all the following bounds are unchanged up to absolute factors.
All real vector spaces and orthogonal projections below refer to the real alternating matrix, whose singular values agree with those of \(iK\).
Write \(a_M=M^{-31/32}\).
The covariance of \(iK\) at native normalization is \(\mathcal S(T)=(\operatorname{Tr}T)I-T^\mathsf T\), by contracting the three alternating tensors.
The native positive-height solution is \(mI\), where \(m=(-i\eta-2m)^{-1}\) and \(\Im m>0\), by uniqueness of the positive Dyson solution; its zero-height limit is \(iI/\sqrt2\).
The derivative of the zero-height equation in fixed-point form moved to the left is \(I+\mathcal S/2\), with eigenvalues \(2,1/2,3/2\) on scalars, symmetric traceless matrices and skew matrices respectively.
Thus the root is isolated also among complex matrices.
The [bounded-block theorem](Yin_C_F0374_v1.md#statement) has no actual censoring for the signs at large sizes.
With failure \(O_D(M^{-D})\) it gives, simultaneously for \(C_0 a_M\le t\le1\) (use a fixed \(C_0\ge2\) after rescaling),
\[
 \max_i\|(\mathbf1_{[-t,t]}(iK))_{ii}\|\le Ct,\qquad
 \#\{j:s_j(K)\le t\}\le CMt.                                      \tag{1}
\]
Indeed the projection is bounded above by twice \(t\) times the imaginary resolvent at \(it\); the trace over sites gives the second inequality.
In particular every real unit vector in the \(C_0a_M\) low singular subspace satisfies \(\max_i\|v_i\|^2\le C a_M\).

We first record transversality for the channel of the old kernel.
For a unit channel \(e\) complete it to a real orthonormal triple \(e,a,b\), and write \(W_a=\sum a_jZ_j/\sqrt N\).
On \(e\otimes h\) the squared norm of \(K\) is \(\|W_a h\|^2+\|W_b h\|^2\).
For \(s_a,s_b\) in the free Fock representation, stacking the two creation operators has norm exactly \(\sqrt2\) on every unit vector, and stacking their adjoints has norm at most one by the orthogonality of their ranges of creation.
The reverse triangle inequality gives \((\sqrt2-1)^2\) as a lower bound for \(s_a^2+s_b^2\).
[Anderson, Theorem 2](../literature/pdf/And13--arxiv-v3.pdf) on p. 4 therefore gives the lower bound with any fixed smaller constant for the finite polynomial at each fixed \(a,b\), eventually almost surely in the nested array, hence in marginal probability.
At the common normalization the squared form differs from its native version by the factor \(M/N\to1\).
The independent real signs and zero diagonal meet (1)--(5) on that page; the polynomial is evaluated in the three independent colors before taking these rotations.

There is also a summable dyadic error for this transversality.
Put \(f=\lambda_{\min}(W_a^2+W_b^2)\).
The normalized trace gives \(0\le f\le C\) deterministically since each entry of the normalized rotated matrices is bounded by \(\sqrt{3/M}\).
For a unit minimizing vector \(h\) at the current signs write \(U h=(W_a h,W_b h)\).
Flipping a color sign at \(ij\) changes \(U\) by \(\Delta U\); the positive part of the change in \(f\) is bounded by \(2|\langle Uh,\Delta U h\rangle|+\|\Delta U h\|^2\).
The sum of the squares of the first terms over signs is \(O(M^{-1})\), since for each color they are bounded by \(C M^{-1/2}(|y_i h_j|+|y_j h_i|)\) with \(y=a_cW_a h+b_cW_b h\) and \(\|y\|\le C\).
For the second terms the sum of squares is at most \(CM^{-2}\sum_{i<j}(h_i^2+h_j^2)^2=O(M^{-1})\).
Symmetry under a sign flip and the Efron--Stein inequality give \(\operatorname{Var} f=O(M^{-1})\).
The preceding convergence and boundedness give a fixed positive lower bound for \(\mathbb Ef\) for large \(M\); Chebyshev gives \(O(M^{-1})\) failure for a smaller bound.
A fixed sufficiently fine net of unit channels suffices: for each net channel choose just one orthonormal complement, and use \(\|K\|\le C\) to transfer the lower bound on \(\|K(e\otimes h)\|\) uniformly in real unit \(h\).
The norm bound for the three sign Wigner matrices fails with exponentially small probability by a fixed mesh of the unit sphere and Hoeffding for each real quadratic form.


Consequently there is a fixed \(c_*>0\) such that, with failure \(O(M^{-1})\), every unit vector \(v\) with \(\|K v\|\le c_*\) satisfies
\[
  \sum_i \big(\|v_i\|^2 I-v_i v_i^\mathsf T\big)\ge c_* I .          \tag{2}
\]
Indeed if its projection outside \(e\otimes\mathbb R^M\) has norm \(b\), then \(\|K v\|\ge c\sqrt{1-b^2}-C b\) on the preceding guards.
The quadratic form of (2) at \(e\) is exactly \(b^2\).
Constants can be decreased to enforce both conclusions simultaneously.

<a id="balanced"></a>
## A conditional projection test on up to three remaining directions

Let \(l=2\) or \(3\).
Before exposing a new site, choose \(l\) orthonormal real vectors \(v_1,\ldots,v_l\) from a good old near-zero subspace on which (1) at \(C_0a_M\) and (2) hold.
These can belong to a smaller initial block and be chosen using earlier exposed columns, with the fresh border restricted to that initial block.
Use the first \(l\) new coordinate columns, all three if \(l=3\).
Let \(T\) be their raw \(l\)-by-\(l\) matrix of inner products with the chosen vectors.
For every unit \(d\in\mathbb R^l\), embedded in the first \(l\) channels, the vector \(Td\) is a sum of independent symmetric signs times deterministic vectors in \(\mathbb R^l\).
For a unit output test direction \(b\) their squared projected lengths sum to \(\sum_i\|d\times (\sum_j b_j v_j)_i\|^2\ge c_*\) by (2).
Every coefficient vector has length at most \(C_l M^{-31/64}\) by (1).
The product cosine formula thus bounds the modulus of its characteristic function by \(\exp(-c\|t\|^2)\) for \(\|t\|\le c M^{31/64}\), uniformly in \(d\).
Indeed each cosine argument is then small, and summing its square uses the covariance bound just proved.

At \(\epsilon=M^{-1/8}\) this implies \(\Pr\{\|Td\|\le2\epsilon\mid{\rm past}\}\le C_l\epsilon^l\).
For an explicit smoothing kernel take the product, in \(l\) variables, of \((\sin(x/8)/(x/8))^2\).
It is bounded below on the ball of radius two and its Fourier transform is bounded and compactly supported; applying Fourier inversion after scaling by \(\epsilon\) bounds the probability by \(C_l\epsilon^l\int_{\|t\|\le C_l/\epsilon}\exp(-c\|t\|^2)dt\).
Every entry of \(T\) has a subgaussian tail by Hoeffding, since the total squared coefficients are bounded by one.
Outside an error \(O_D(M^{-D})\) its norm is at most \(\log M\) for large \(M\).
A net of spacing \(\epsilon/(2\log M)\) on the *sphere* of dimension \(l-1\) has size \(O_l((\log M/\epsilon)^{l-1})\), with at most a fixed constant correction to the logarithmic norm bound.
Thus the least singular value of the normalized projected block \(T/\sqrt N\) exceeds \(c\epsilon/\sqrt N\) except with conditional probability \(O(M^{-1/8}\log^2 M)\).
The test concerns a fixed number of predictable vectors at a time; it does not take a net of the entire growing bottom subspace.

<a id="gap"></a>
## Paying for the old bottom product

Put \(h=\lceil N^{1/25}\rceil,\ k=4h,\ n=N-k\).
For even large \(N\), \(n\) is even and positive.
Expose the first \(n\) old sites, then complete sites in deterministic order.
For every prefix of at least \(n\) sites, the operator-norm, physical projection and channel guards above fail with total probability \(O(k/n)\) by a union bound, without conditioning any fresh draw on future guards.
For the initial \(3n\)-by-\(3n\) block \(K_0\) write its singular values in ascending order \(t_1,\ldots,t_{3n}\); let \(p_s\) denote the product of the \(s\) largest singular values of a matrix.
By (1), \(t_{2h+1}\ge C_0a_n\) for large \(N\) on the good event.
Fix a sufficiently large absolute constant \(A\).
Let \(r\) be the largest \(1\le r\le2h\) with \(t_r<N^{-Ah}t_{r+1}\), using \(r=0\) if there is none.
Singular values of a real alternating matrix occur in pairs except for zeros, whose multiplicity has the parity of the total dimension.
Thus \(r\) is even here, \(r<3n\), and \(r>0\) selects a real invariant bottom subspace of dimension \(r\), with no choice inside a tied singular pair.
Every unit vector there has residual at most \(t_r\le CN^{-Ah}\), and meets both guards (1), (2).
The spectral projection, fixed-order Gram--Schmidt choices with zero candidates skipped and orthogonal complements used below give measurable frames.
The product comparison from the largest gap, also for \(r=0\), is
\[
 p_{3n-r}(K_0)\ \ge\ p_{3n-2h}(K_0)
       \min(1,t_{2h+1})^{2h}\exp(-C A h^3\log N).                    \tag{3}
\]
Here each \(t_j\) with \(r<j\le2h\) is bounded below by \(N^{-Ah(2h+1-j)}t_{2h+1}\); no lower bound on the first \(r\) values is used.
If \(r=0\) the initial even determinant already gives (3).

For \(r>0\) first add \(f=\lfloor r/3\rfloor\) full sites.
At each step choose three vectors in the old bottom subspace perpendicular to all previously projected border columns in that subspace.
At most three dimensions were used per earlier step.
The observations of the next new site on these three vectors use just its independent signs to the original \(n\) sites.
The preceding projection test, applied before that draw, boosts the volume of the accumulated projected columns by at least \(N^{-C}\) in each step, by orthogonal Gram--Schmidt.
Links from the newly added site to previously added sites can be kept as ordinary entries; they enter the complementary small corner and do not enter these tests.
When \(r-3f=2\), add the next site and for the comparison retain only its first two new coordinate directions, using the \(l=2\) test on the last old plane.
The actual newly added site is complete, with its third channel and its true sign correlations.
The comparison retains a principal minor omitting only that third channel and does not condition on an unused coordinate or a fictitious independent third direction.

Let \(s\) be the number of retained new directions at this stage, \(s=r\) for remainder zero or two, \(s=r-1\) for remainder one.
Write \(L_b\) for the \(r\)-by-\(s\) matrix of all their projected old-column components and \(L_t\) for the remaining old components.
Except on \(O(h n^{-1/8}\log^2 n)\) probability in predictable tests, \(\operatorname{vol}(L_b)\ge N^{-C h}\) and its least nonzero singular value is at least \(N^{-C' h}\).
For the latter bound each normalized border-column norm is bounded by an absolute constant, and \(\|L_b\|\le C\) on the full prefix norm guards since it is an orthogonal compression; one may equivalently bound its norm by \(C\sqrt h\) and absorb \((C\sqrt h)^{O(h)}\).
For \(s=0\) these comparisons have unit empty volume.

In orthonormal coordinates on the top and bottom of \(K_0\), set the old bottom restriction to zero.
The retained comparison matrix becomes
\[
 \begin{pmatrix}T&0&L_t\\0&0&L_b\\-L_t^\mathsf T&-L_b^\mathsf T&D\end{pmatrix}.
\]
It has precisely \(r-s\) null directions, pure old bottom ones perpendicular to the columns of \(L_b\).
On their orthogonal complement its determinant modulus is \(p_{3n-r}(K_0)\operatorname{vol}(L_b)^2\).
This follows by first making the nonzero part of \(L_b\) square in orthonormal coordinates and expanding in the old bottom rows and columns.
Its complementary inverse norm is at most \(N^{C_1h}(1+t_{r+1}^{-1})\): the bottom equation determines the auxiliary unknown, the top equation uses \(T^{-1}\) once, and the last equation determines the remaining bottom unknown.
All border and internal corner norms are polynomial; the constant \(C_1\) is independent of \(A\).
Restoring the actual bottom of \(K_0\) perturbs the matrix by at most \(t_r\).
On the selected gap the relative perturbation of each positive singular value is at most \(N^{-(A-C_2)h}\); the boundedness of \(t_{r+1}\) is used here.
Choose \(A>C_2+3\), so the product of at most \(3N\) such factors loses at most a factor two.

For an even full prefix write \(D_{\mathrm{even}}=|\det K|\); for an odd full prefix write \(D_{\mathrm{odd}}=p_{3M-1}(K)\) if it has \(M\) sites.
For remainder zero the comparison is exactly on the even full prefix.
For remainder one its actual full prefix is odd; the leading product just controlled is \(D_{\mathrm{odd}}\), and its positivity forces a simple kernel since the odd matrix is alternating.
For remainder two the controlled principal minor is invertible of codimension one in an odd full prefix, so its determinant is bounded above by \(D_{\mathrm{odd}}\) by singular-value compression, which again forces a simple kernel.
This accounts for all three remainders without imposing the distribution of an altered prefix on the next step.
In each case the current full-prefix product is bounded below by \(p_{3n-r}(K_0)N^{-C h}/2\) on the successful comparisons.
Fewer than \(k\) sites have been consumed.

<a id="cubic"></a>
## Consecutive odd and even full prefixes

For a good odd prefix with positive \(D_{\mathrm{odd}}\), use its real unit kernel \(u\) and \(G=K^+\), the inverse on \(u^\perp\) extended by zero.
For an unnormalized real border \(X\) with site blocks \(X_i v=r_i\times v\), \(r_i\in\mathbb R^3\), set \(\ell=X^\mathsf T u\) and \(D=X^\mathsf T G X\).
The opposite convention for all cross products changes only an overall sign of the cubic.
Eliminating \(u^\perp\) by a determinant-one triangular congruence gives the alternating matrix on the old kernel and three new coordinates with blocks \(0,\ell^\mathsf T,-\ell,D\).
Its Pfaffian is \(F=\ell_1D_{23}-\ell_2D_{13}+\ell_3D_{12}\).
For the actual normalized border divide this homogeneous cubic by \(N^{3/2}\).
The Pfaffian congruence or its determinant square gives \(D_{\mathrm{even}}^{\rm next}=D_{\mathrm{odd}}|F/N^{3/2}|^2\).
The signs in the new \(r_i\)'s are all independent conditional on the old matrix.

Delete any \(O(M^{1/2})\) sites.
Equations (1) and (2) give \(\ell\ell^\mathsf T=\sum_i(\|u_i\|^2 I-u_i u_i^\mathsf T)\ge cI\), with total norm lost at most \(C M^{1/2}a_M=o(1)\) on removing these sites.
Thus the restricted map retains \(\ell\ell^\mathsf T\ge cI/2\) on the remaining variables for large \(M\).
By the Cauchy--Binet formula some three columns of this restricted map have determinant of absolute value \(\ge cM^{-3/2}\); their matrix has bounded norm.
At their at most three sites \(A\), any specified unit value of \(\ell_A\) can be realized using \(r_A\) of norm \(O(M^{3/2})\).
Split the remaining sites into nearly equal sets \(B,C\).
The cross block \(G_{BC}\) has at least \(cM\) singular values bounded below by \(c>0\), uniformly in these choices.
Indeed for the projection \(P_B\) on all three channels at the \(B\)-sites, the cross block of \(K\) to its whole complement has squared Hilbert--Schmidt norm \(6|B|(M-|B|)/N\) and bounded operator norm.
Hence the commutator \([K,P_B]\) has at least \(cM\) singular values \(\ge c\).
Put \(J=K+u u^\mathsf T\).
Both replacing \(K\) with \(J\) and replacing \(J^{-1}\) by \(G=J^{-1}-u u^\mathsf T\) change a commutator by rank at most two.
The identity \([J^{-1},P_B]=-J^{-1}[J,P_B]J^{-1}\) and \(\|J\|\le C\) preserve these singular-value lower bounds up to constants and the finite ranks.
The two off-diagonal blocks of the commutator for the skew matrix \(G\) have identical singular values.
Removing \(A\) and the previously deleted sites from its complement costs only \(O(M^{1/2})\) in rank and gives the asserted bound.

If every cubic coefficient on a triple of sites in \(A,B,C\), one site from each, has magnitude \(<M^{-4}\), consider only the part trilinear in these three groups.
For \(r_B,r_C\) in the respective kernels of \(\ell_B,\ell_C\), taking \(\ell_A=e_d\) leaves only the \(d\)-th axial component of \(X_B^\mathsf T G_{BC}X_C-X_C^\mathsf T G_{BC}^\mathsf T X_B\).
Write this bilinear form as \(r_B^\mathsf T L_d r_C\).
The coefficient bound, the size of \(r_A\), and its bounded number of coordinates give operator norm \(O(M^{5/2-4})\) for \(L_d\) on the two kernels.
Each kernel has codimension at most three, so the whole \(L_d\) is within that norm of a matrix of rank at most six, by compressing with the two orthogonal projections.
For \(d=3\), at sites \(i\in B,j\in C\) write \(T=G_{ij}\).
The coefficients of \(r_{i,2}r_{j,1}\), \(r_{i,3}r_{j,1}\), \(r_{i,2}r_{j,3}\), \(r_{i,3}r_{j,2}\), \(r_{i,1}r_{j,3}\) in this bilinear form are respectively \(-T_{33},T_{23},T_{31},-T_{13},-T_{32}\), by the two cross products with the first two channel coordinate vectors.
Cyclic channel permutations give every entry of \(T\) across the three choices of \(d\).
Thus each of the nine channel subblocks of \(G_{BC}\) is, up to sign, a coordinate compression of one \(L_d\), and assembling them approximates \(G_{BC}\) within \(O(M^{-3/2})\) by a matrix of rank at most \(54\).
This contradicts its macroscopic number of large singular values.

Greedily deleting the three used sites gives at least \(cM^{1/2}\) site-disjoint degree-three coefficients of magnitude at least \(M^{-4}\) for the raw cubic.
Every chosen triple is unchanged when powers of a sign are reduced on the cube, since its three sites differ and the total degree is three.
Dividing by \(N^{3/2}\), with \(M\sim N\), the [real multilinear sign theorem](../audits/literature/MNV16/Yin_U001.md#matching-rank) thus bounds the conditional probability of \(|F|/N^{3/2}\le N^{-6}\) by \(M^{-1/4+o(1)}\) on the stated good old matrices.

For an even prefix with positive determinant put \(G=K^{-1}\).
The same commutator proof, now with \(J=K\), gives \(cM\) singular values above \(c\) in \(G_{BC}\) for a balanced split after any \(O(M^{1/2})\) deleted sites.
There is no anchor or kernel constraint for this step.
If all off-site quadratic coefficients of the three axial components of \(X^\mathsf T G X\) on that complement had magnitude less than \(M^{-2}\), all entries of the three cross-panel matrices \(L_1,L_2,L_3\) there would have this bound.
The same coordinate recovery would bound \(\|G_{BC}\|=O(M^{-1})\), a contradiction.
Greedy deletion therefore gives \(cM^{1/2}\) disjoint coefficients; at least one of the three components contains one third of them, chosen before the fresh draw.
The degree-two sign theorem and \(1/N\) quadratic normalization give a true axial component of absolute value \(>N^{-4}\) outside conditional \(N^{-1/4+o(1)}\) failure.
Omit the third new direction complementary to this \(2\)-by-\(2\) skew entry.
Its principal even minor has determinant modulus \(D_{\mathrm{even}}\) times the square of that component by the Schur formula.
Consequently \(D_{\mathrm{odd}}^{\rm next}\ge N^{-8}D_{\mathrm{even}}\) and the true next odd kernel is simple.
Together with the cubic estimate, each further full site therefore costs at most \(N^{-12}\) in product except with conditional probability \(N^{-1/4+o(1)}\) on good, positive incoming histories.
There is no bound on \(G\) in either raw estimate.

<a id="ordinary"></a>
## The finite ordinary product at zero

Use the preceding transfers on each remaining site until the even target size \(N\).
The switch to these transfers after the initial gap construction is measurable in the current history (the initial \(r\) was already fixed before drawing the borders).
For each deterministic transition, charge failures only when its required old guards and preceding comparisons hold; discard the union of original prefix guard failures at its own marginal probabilities.
There are at most \(k\) transitions of each kind; one may implement the predictable switch by summing these conditional bounds over their deterministic time indices.
All exceptional probabilities together are bounded by
\[
  O(k/n)+O(h n^{-1/8}\log^2 n)+k n^{-1/4+o(1)}=O(N^{-c})
\]
for some \(c>0\).
The constants are independent of \(N\), since \(n\sim N\) and \(h=O(N^{1/25})\).
On their complement (3) and the transferred products imply
\[
   \log|\det K_N|\ \ge\ \log p_{3n-2h}(K_0)
    +2h\log\min(1,t_{2h+1})-C h^3\log N-Ck\log N .
 \tag{4}
\]
All additive subtractions here are \(o(N)\), since \(t_{2h+1}\ge C_0a_n\).

For completeness the retained product divided by \(3N\) converges to \(u\) in probability and almost surely along the even dyadic sizes under every coupling.
Fix \(0<d<1\).
The logs clipped below at \(d\) converge to their free value by the [weak singular law and positive-log control](Yin_C_F0186_v4.md#log-statistics); the zero-diagonal signs even have uniformly bounded norm on the exponentially likely guards.
Padding the old principal block by zeros changes rank by at most \(6k\) compared to the full matrix, so its fixed-clip integrals have the same limits by bounded variation on this norm guard.
The omission of \(2h\) clipped logs costs \(O_d(h/N)\).
On the remaining singular values, the excess negative logarithm below \(d\) divided by \(3N\) is at most \((3N)^{-1}\int_{C_0a_n}^d C n t\, dt/t=O(d)\) by (1) and the lower bound on \(t_{2h+1}\).
First take \(N\to\infty\) in marginal probability or along the dyadic sequence and then \(d\downarrow0\).
The free logarithm is finite.
The polynomial failure bound in (4) is summable along dyadic sizes under any coupling, giving the asserted lower limits there and in even marginal probability.
At every size the fixed-clip upper bound for the full \(H_N\) gives the almost-sure unrestricted upper limsup upon sending a countable sequence of clips to zero.
Combining with the dyadic lower bound proves the all-size limsup.

## Current assessment
[Selected decision](#decision-alternating-ordinary-reviewed)

## Assessment history

### Decision ordinary-sign-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T19:08 |
| status | open |
| reason | Comparison across a mesoscopic number of actual physical sites gives a candidate ordinary zero-energy limit through every even size, pending independent whole-proof review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Ordinary zero-energy limit](#statement) | Original zero-diagonal alternating sign pencil, even marginal convergence, dyadic almost-sure convergence and full limsup. |
| argument | [Physical and channel estimates](#argument) | Stable Dyson solution, local spreading and transversality for the low real singular frame. |
| support | [Growing bottom-product comparison](#gap) | All three remainders and true principal-minor and odd-product transfers. |
| support | [Conditional projected frame](#balanced) | Quantitative original-sign estimates for every predictable two- or three-frame. |
| support | [Alternating Pfaffian transfers](#cubic) | Disjoint polynomially large cubic and quadratic coefficients without an upper bound on the old inverse. |
| support | [Ordinary determinant](#ordinary) | Prefix probability budget, retained-product limit and coupling quantifiers. |
| dependency | [Bounded site resolvents](Yin_C_F0374_v1.md#statement) | Projection estimate at the weak scale for native sign matrices, with deterministic prefix rescaling. |
| dependency | [Multilinear sign matching](../audits/literature/MNV16/Yin_U001.md#mnv16-u001) | Real quadratic and cubic statistics of the actual fresh independent border. |

### Decision alternating-ordinary-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-01T19:13 |
| status | proved |
| reason | Bordering the odd and even physical prefixes controls the retained singular product and proves the ordinary even-size limit at zero. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Ordinary logarithm at zero](#statement) | Original real zero-diagonal sign law, all-even convergence in probability, dyadic almost-sure convergence and full-sequence almost-sure upper limit. |
| argument | [Physical prefix proof](#argument) | Bottom-product initialization, quantitative projected small balls and actual alternating borders. |
| support | [Ordinary limit](#ordinary) | Exceptional probabilities, normalization by three times the physical size and the odd-dimensional obstruction. |
| review | [Independent whole-proof review](../audits/reviews/Yin_R_F0382_v2.md#alternating-ordinary-whole-proof) | Both parity transfers, original fresh variables, retained product and exact coupling conclusions. |

---
author: Yin
---

# A joint determinant with transposed pairs and symmetric or alternating factors

<a id="statement"></a>
## A fixed rank comparison using fewer perturbations

For [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) use [the joint comparison](Yin_C_F0628_v1.md#statement), including the injective \(Q(s)\), (L-off), (D-trunc) and arbitrary coupling across sizes.
Use its realization, flag, completed inverse, normalizations, level conventions and ordinary construction with [common matrix units](Yin_C_F0628_v1.md#units) as in [the joint cutoff](Yin_C_F0632_v1.md#statement).
In particular \(M_z\) is the numerator, the finite evaluation is \(R=D_{\rm out}-C Q^\dagger B\), and \(\mu\) is the Brown probability with normalized free output trace and affiliated inverse.
Write \(m\) for the output order, \(p_a\) for the order of the single-copy strict tuple of nonconstant type \(a\), \(m_a\) for its multiplicity and \(M=\sum_a m_a\).
Allow any off-diagonal extensions inside the flag.

Take the same physical exclusion \(E\) of dimension \(o(n)\) on every channel, enlarged as specified below.
It can depend on the sample and auxiliary randomness but is independent of the level.
For each nonconstant type let \(D_a^0\) be the free square of [the polynomial expansion](Yin_C_F0628_v1.md#polynomial), on the remaining \(p_a\) channels of sites, in common level-independent orthonormal coordinates in every copy.
Here “free” describes the coordinates outside the exclusions.
Use \(Z\) for the corresponding compression of the inverse of the changed completed matrix \(A_0=U_M N_z V_M\).

Partition the nonconstant types into singletons and unordered pairs.
Impose on each singleton either no constraint or
\[
                    (D_a^0)^{\mathsf T}=\tau_a D_a^0,\qquad
                                 \tau_a\in\{1,-1\}.
\]
For a pair \(a,c\) use the same order and the relation
\[
                            D_c^0=(D_a^0)^{\mathsf T}.                \tag{1}
\]
The two multiplicities need not be equal.
Require the order of each alternating square to be even.
These identities are assumed in the chosen coordinates on all regular levels, allowing restriction of the assertion to the sizes on which they hold.
Use a fixed pattern.
No identity is imposed on the rest of the pencil or on \(Z\).

Use common perturbations \(\mathcal D(F)=\bigoplus_a I_{m_a}\otimes F_a\) with the **same linear constraints** as on the \(D_a^0\), including (1).
Set
\[
               K_j^\circ(Z)=\max_{\substack{\|F_a\|\le1,\quad
                              \operatorname{rank}F_a\le j\\
                                   F\ {\rm constrained}}}
                              |\det(I+\mathcal D(F)Z)| .
\]
There is an initial enlargement \(E\) for which, after any further allowed common enlargement respecting the constraints, the following holds for a fixed \(b\).
For \(M>0\) one may take \(b=2M(d_0-1)\) with \(d_0\) from [the fixed singular index](Yin_C_F0639_v1.md#statement).
With real \(c_n\) common to all disks and sheets, almost surely
\[
           \frac{\log|\det(R-z)|+\log K_b^\circ(Z)}{n}-c_n
                                   \longrightarrow m U_\mu(z) .       \tag{2}
\]
The convergence is in every finite local \(L^v\), \(v\ge1\), in planar area with maximum absolute error over sheets.
In particular \(\log K_b^\circ(Z)=o(n)\) in area on bounded disks almost surely suffices for weak convergence of the eigenvalue probabilities to \(\mu\).
For the empty list take the maximum to be one.
For a size restriction, all convergence assertions are along those sizes on the given paths.

One way to arrange the constraints is to have \(W_j^{\mathsf T}=\sigma_j W_j\) on the ordinary submatrix for fixed signs, with the corresponding signed transpose relations on the channel coefficients, taking \(\sigma_0=1\) on the drift.
The choice of sites may follow a deterministic diagonal unitary conjugation of the arrays.
One may include all exceptional diagonal sites for negative signs if their number is \(o(n)\) almost surely.
Take \(E\) conjugation invariant by adding its conjugate, use real orthonormal coordinates on the complement, and if necessary discard one more real site direction there to make its dimension even.
These operations preserve the dimension bound.

<a id="argument"></a>
## The coefficient norm on the constrained variables

Keep the notation \(P(Y),G(W),d=2b_0 u\) of the polynomial expansion, where \(b_0\) counts all the strict factors and \(u=o(n)\) is its exceptional dimension parameter.
In particular, for invertible arguments,
\[
                 P(Y)=\prod_a(\det Y^{(a)})^{m_a}
                                     G\big(((Y^{(a)})^{-1})_a\big),     \tag{3}
\]
where the argument is the tuple of inverses.
Here \(P(D^0)=\det A_0\).
The degree of \(G\) in all matrix entries together is at most \(d=o(n)\), with expression degree \(O(d)\) over the level field in its coefficients.
Along a line of rank one in a single type its degree and the degree of \(P\) are at most \(m_a\).
More generally along changes of ranks \(r_a\) in individual types the degrees are at most \(\sum_a m_a r_a\), by their expansions in products of minors.
All these facts hold before restricting the variables.

Constrained tuples are closed under componentwise inversion on their invertible locus.
That locus is dense in the constraint space since it contains an invertible tuple, using even orders for alternating squares.
Thus
\[
           B_\circ=\max_{W\ {\rm constrained},\ \|W^{(a)}\|\le1}
                                                    |G(W)|
\]
is positive at regular levels with \(\det A_0\ne0\).
Indeed if it vanished, restriction to the linear space and then (3) and density would give \(P(D^0)=0\), even if some \(D_a^0\) were singular.
The indicated maximum is a norm on the space of restricted polynomials.
This space and its norm are fixed over the levels.
Apply [the algebraic norm estimate](Yin_C_F0506_v1.md#statement) there, giving \(n^{-1}\log B_\circ=b_n+o(1)\) in the local norms of (2) for scalars \(b_n\) common to the disks and sheets.
There is no claim that this norm is comparable up to bounded factors to its unrestricted version.

<a id="coordinates"></a>
## Singular coordinates respecting transposition

Unitary changes on both sides of a free square preserve these estimates and \(B_\circ\) if paired with the transposed changes in reverse order on the other member of a pair.
Use unitary congruences for the symmetric and alternating singletons.
In fact the inverse variables change by the inverse two-sided transformations, still preserving all the constraints and norms, and each determinant changes at most by a phase.
These changes can be chosen at each level after applying the norm estimate.

For a pair use singular bases on the first member so the second has the same diagonal.
For a symmetric singleton take a nonnegative diagonal and for an alternating one use blocks \(\sigma J\) with
\[
                       J=\begin{pmatrix}0&1\\-1&0\end{pmatrix}
\]
and \(\sigma\ge0\).
These classical forms are stated by [Youla, 1961, p. 694, equations (1)–(3)](../audits/literature/You61/Yin_U001.md#you61-u001).
We cite those statements for attribution and give the argument here.
To verify these last two choices, for a matrix \(D\) with \(D^{\mathsf T}=\tau D\), the conjugate-linear map \(x\mapsto D\bar x\) squares to \(\tau D D^*\).
It preserves each eigenspace of \(D D^*\), and on the eigenspace for \(\sigma^2>0\) division by \(\sigma\) gives an antiunitary.
Indeed \(\|D\bar x\|^2=x^*D D^*x\).
When its square is identity, its fixed real space spans by taking the real and imaginary parts with respect to the involution.
Inner products there are real and a real orthonormal basis gives the desired block.
For square minus identity take a unit vector and the negative of its image, which is orthogonal to it by antiunitarity and the square identity.
Their span and its orthogonal complement are invariant.
Iteration gives the alternating blocks, and the zero eigenspace has even dimension in this case.
The map vanishes there by the norm identity.

Use one index per scalar singular coordinate except for an alternating block, where an index covers both coordinates.
In a pair one index covers the corresponding coordinate in both types.
The weight \(h_i\) of an index is the number of scalar coordinates it covers including multiplicities, thus \(m_a\), \(2m_a\) or \(m_a+m_c\).
For each type set aside the last
\[
               l_a=u_a+\lceil400 p_a^2\log n\rceil
\]
scalar axes as in [the ordinary products](Yin_C_F0627_v1.md#ordinary), rounding up to whole indices and using the maximum for paired types.
This changes only \(o(n)\) axes.
Use \(\Sigma=\prod_{i\ {\rm remaining}}\sigma_i^{h_i}\), where \(\sigma_i\) is the singular value of the index.
On regular compact sets almost surely outside vanishing area, \(\Sigma>0\), and sums of any \(o(n)\) positive singular logarithms as well as any \(o(n)\) negative singular logarithms on the remaining indices are \(o(n)\).
Consequently the rounding costs \(o(n)\) on the logarithm and the limiting ordinary product is unchanged.

<a id="comparison"></a>
## The maximum at a sublinear rank

Choose a common width \(r=o(n)\) large enough for the equal-width requirements of the joint comparison and for at least \(2(3d+\sum_a(l_a+1))\) axes per type.
For example one may take the sum of those two lower bounds plus \(\lceil\sqrt n\rceil\).
We show on the retained sets
\[
      \log\max_{\substack{F\ {\rm constrained}\\
                        \|F_a\|\le1,\ \operatorname{rank}F_a\le r}}
                   |P(D^0+F)|=\log B_\circ+\log\Sigma+o(n).          \tag{4}
\]

First take the compatible singular bases of \(D^0+F\) and denote the singular values by \(\beta_i\), ordered within each orbit of types.
For \(G\) use the tuple of scalar diagonal variables times the inverses of the unit blocks of the indicated form.
On unit circles this has norm at most one on each component and respects the constraints, including the sign of \(J^{-1}\).
Every coefficient of the restricted polynomial is bounded by \(B_\circ\).
The degree in the variable on index \(i\) is at most \(h_i\) by the rank bound.
There are at most \(\binom{C n+d}{d}=\exp(o(n))\) monomials for a fixed sufficiently large integer \(C\).
Equation (3) thus bounds each term in the expression for \(P\) by
\[
                   B_\circ\prod_i\beta_i^{h_i-\alpha_i},\qquad
                  0\le\alpha_i\le h_i,\quad\sum_i\alpha_i\le d .
\]
This polynomial identity also holds at zero singular entries with \(0^0=1\).
Repeat the exponents on the underlying scalar indices, distributing \(\alpha_i\) as deletions of that many copies of a factor.
For each type compare the first \(r\) scalar singular values with one plus the corresponding singular values of \(D_a^0\).
For a scalar position \(j>r\) use the upper bound by the \((j-r)\)-th singular value of \(D_a^0\), by restriction to the kernel of \(F_a\).
All those comparison factors are among the remaining indices of \(\Sigma\).
The initial \(r\) positions cost \(\exp(o(n))\), and the later positions drop only \(O(r+d)\) factors in total.
The tail bounds above now give the upper estimate, as in [the unrestricted upper bound](Yin_C_F0628_v1.md#upper).

For the reverse use the compatible singular bases of \(D^0\).
Start with a maximizing tuple for \(B_\circ\).
Multiply each component on both sides by the same variable diagonal matrix, constant within each index, and use the same variables on paired types.
This preserves all constraints and gives degree at most \(2d\) for the value of \(G\).
By [the Boolean support inequality (6)](Yin_C_F0628_v1.md#lower) retain a tuple \(W_0\) supported on squares of at most \(2d\) indices in total with value in modulus at least \(B_\circ\exp(-o(n))\).
Include also all set-aside indices in the support list.
Outside this list add the actual inverse blocks of \(D^0\) multiplied by \(1-x_i\) on each index \(i\).
The value of \(G\) has degree at most \(d\) in these variables and equals \(G(W_0)\) at all ones.
Apply the same inequality again, enlarging the list by at most \(d\) indices to a set \(S\).
With the original inverses inserted on \(S^c\) the modulus remains at least \(B_\circ\exp(-o(n))\).
These choices charge by whole indices.
On any one type \(S\) covers at most \(2(3d+\sum_a(l_a+1))\) scalar axes.

On \(S\) take as \(J_0\) the tuple with the respective unit inverse blocks, and replace the restricted \(W_0\) by \(J_0+t(W_0-J_0)\).
This is a constrained tuple and the resulting polynomial in \(t\) has degree at most \(d\).
Its modulus somewhere on \(|t|=1/4\) is at least its modulus at one divided by \((d+1)4^d\), by the coefficient estimates on that circle.
The restricted singular values are between \(1/2\) and \(3/2\).
Invert the resulting tuple to get \(Y\), equal to \(D^0\) on \(S^c\) and of norm at most two on \(S\).
Thus (3) and the upper tail bound on the removed factors give \(|P(Y)|\ge B_\circ\Sigma\exp(-o(n))\).

The differences \(F=Y-D^0\) have the required ranks.
To impose the norm bound use their compatible singular coordinates, retaining the zero blocks.
Vary the nonzero singular parameters in the polynomial \(P(D^0+F)\), holding \(D^0\) fixed in these coordinates.
Its degree in each such variable is at most \(h_i\).
The evaluation at the actual parameters is at most the maximum in (4) times
\[
                     \prod_{i:\,s_i>0}(1+h_i)\max(1,s_i)^{h_i},
\]
where \(s_i\) are the singular parameters of \(F\).
This follows by bounding the coefficients on unit circles, which preserve the ranks and constraints.
The product is \(\exp(o(n))\), since \(F\) is supported on \(S\) in the preceding coordinates and its singular values there are at most two plus those of the corresponding restriction of \(D^0\).
This proves (4).

By the determinant identity the logarithm on the left of (4) is \(\log|\det A_0|+\log K_r^\circ(Z)\).
Use [the joint potential calculation](Yin_C_F0628_v1.md#joint), replacing the unrestricted coefficient norm by \(B_\circ\).
The same free diagonal products enter and its additive constant uses \(b_n\) from this restricted norm.
This gives (2) at width \(r\) first in area on regular compact sets.
For any of these widths the maximum multiplied by \(|\det A_0|\) is the norm of the determinant polynomial restricted to the indicated compact set of perturbations, with level expression degree \(O(n)\).
It is nonzero over the field by the zero perturbation.
The same [centered bounds and convergence criterion](Yin_C_F0506_v1.md#limit) apply on all the disks and sheets, giving (2) in the stated local powers at this width.

<a id="cutoff"></a>
## Reducing ranks within the constrained class

Use \(b_h(Z)=\inf_P s_h^\downarrow(P Z P^{-1})\) as in the joint cutoff, with similarities acting on the multiplicity spaces.
If \(b_h(Z)<H\) and \(H\ge1\), then
\[
              K_j^\circ(Z)
                 \le (6H)^{M j}K_{\min(j,2M(h-1))}^\circ(Z).          \tag{5}
\]
To see this use [the rank reduction](Yin_C_F0632_v1.md#rank) up to the projection of the perturbation.
The similarities commute with the constrained perturbations too.
Write \(P Z P^{-1}=A+U V^*\), with \(\|A\|\le H\) and at most \(h-1\) columns in \(U,V\).
For \(|t|=1/(2H)\) set \(D=\mathcal D(tF)\) and
\[
                        X=(I+D A)^{-1} D U=D(U-A X).
\]
The two determinant factors are \(\det(I+D A)\) and \(\det(I+V^* X)\).

In each type \(a\) let \(L_a\) be the span in one copy of all columns of \(U-A X\) in its \(m_a\) copies.
For an unconstrained type project \(F_a\) on the right to \(L_a\).
For a symmetric or alternating type let \(P_a\) project orthogonally to \(L_a+\overline{F_a L_a}\).
Use \(F'_a=P_a^{\mathsf T} F_a P_a\).
It agrees with \(F_a\) on \(L_a\), since \(P_a^{\mathsf T}\) projects onto the conjugate subspace.
For a pair \(a,c\) use the two orthogonal projections
\[
     P_a\ \text{onto }L_a+\overline{F_c L_c},\qquad
     P_c\ \text{onto }L_c+\overline{F_a L_a}.
\]
Take \(F'_a=P_c^{\mathsf T}F_a P_a\) and \(F'_c=(F'_a)^{\mathsf T}\).
Again both agree on the required spaces, and all new matrices have norm at most one and rank at most \(\min(j,2M(h-1))\).
Thus \(X=\mathcal D(tF')(U-A X)\) as well.
The second determinant factor is unchanged, and the first lies in modulus between \(2^{-Mj}\) and \((3/2)^{Mj}\) for either choice.
The original polynomial in \(t\) has degree at most \(Mj\).
Passing from the circle to \(t=1\) costs at most \((2H)^{Mj}\) by the maximum principle on its reversed polynomial.
This proves (5).

For large \(j\le r\) take \(h=\lfloor j/(4M)\rfloor\) in (5), using [the bound (2) for the singular indices](Yin_C_F0632_v1.md#statement).
This reduces the rank at least by half down to \(L_n=\lceil C_*\log n\rceil\) with \(C_*\) sufficiently large.
As in [the dyadic sum for the logarithmic cutoff](Yin_C_F0632_v1.md#assembly) the total logarithmic cost is
\[
                  O(r\log(e n/r)+C_n m_n)=o(n).
\]
Indeed halving the ranks gives the summable weights \(2^{-k}(1+k)\) below \(r\) in the first logarithm and below a fixed multiple of \(m_n\) in the other one.
Enlarge \(E\) from the start by the level-independent space for [the fixed index \(d_0\)](Yin_C_F0639_v1.md#statement) and take all further allowed common enlargements.
Both singular index estimates persist by restriction.
One final application of (5) at \(h=d_0\) from \(L_n\) costs \(O(L_n(1+n/(\log n)^6))=o(n)\).
By monotonicity and the same centered norm argument this replaces the width \(r\) in (2) by \(b\).
Finally, convergence of \(\log K_b^\circ(Z)/n\) to zero in area implies convergence to zero in local \(L^1\) by tightness of the centered quantities and then uniform integrability.
The weak conclusion follows by the same centered potential argument as for the original joint comparison.

## Current assessment

[Selected decision](#decision-constrained-reviewed)

## Assessment history

### Decision constrained-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T19:14 |
| status | open |
| reason | The common determinant expansion on a linear space closed under inversion and a two-sided projection propose a fixed rank comparison for transposed pairs and both signs. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Constrained determinant](#statement) | Paired, symmetric, alternating and unrestricted perturbations in one comparison, with a fixed rank. |
| argument | [Coefficient norm](#argument) | Whole proof, from the restricted polynomial identity to the potential comparison. |
| support | [Singular coordinates](#coordinates) | Simultaneous changes respecting the transpose relations and the ordinary products. |
| support | [Sublinear ranks](#comparison) | Both bounds for the restricted supremum and passage to the logarithmic potential. |
| support | [Fixed ranks](#cutoff) | Compression on both sides of each constrained perturbation and rank estimates. |
| support | [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Full-sequence weak convergence using the Moore–Penrose convention. |
| dependency | [the joint comparison](Yin_C_F0628_v1.md#statement) | Arrays, ordinary spaces, level field, realization and completed matrix. |
| dependency | [common matrix units](Yin_C_F0628_v1.md#units) | Common coordinate choice for the estimates over multiplicity similarities. |
| dependency | [the bound (2) for the singular indices](Yin_C_F0632_v1.md#statement) | Estimate (2) down to logarithmic rank and stability under further common compressions. |
| dependency | [the polynomial expansion](Yin_C_F0628_v1.md#polynomial) | Complementary minor identity, expression degrees and rank-one degrees before imposing the constraints. |
| dependency | [the fixed index \(d_0\)](Yin_C_F0639_v1.md#statement) | Fixed singular index with further level-independent exclusions. |
| dependency | [the algebraic norm estimate](Yin_C_F0506_v1.md#statement) | Centering of the coefficient norm over all level sheets. |
| dependency | [the ordinary products](Yin_C_F0627_v1.md#ordinary) | Ordinary product limits and both logarithmic tail estimates. |
| dependency | [the unrestricted upper bound](Yin_C_F0628_v1.md#upper) | Comparison with singular values after a change of sublinear rank. |
| dependency | [the Boolean support inequality (6)](Yin_C_F0628_v1.md#lower) | Sparse Boolean restrictions and removal of the bound on the size of the perturbation. |
| dependency | [the joint potential calculation](Yin_C_F0628_v1.md#joint) | Free diagonal subtraction, normalization and the weak convergence criterion. |
| dependency | [centered bounds and convergence criterion](Yin_C_F0506_v1.md#limit) | Local integrability from the algebraic norm bounds and convergence in area. |
| dependency | [the rank reduction](Yin_C_F0632_v1.md#rank) | Similarity reduction followed by preservation of the action on the required columns. |
| dependency | [the dyadic sum for the logarithmic cutoff](Yin_C_F0632_v1.md#assembly) | Summing all rank reductions above the logarithmic cutoff. |

### Decision constrained-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T19:26 |
| status | proved |
| reason | The independent review verifies the restricted polynomial norms, the two-sided rank reduction and the potential criterion. The classical unitary congruence statements are also identified directly in the retained 1961 publication, printed page 694, equations (1)–(3). The proof of the two forms here is unchanged. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Constrained determinant](#statement) | Paired, symmetric, alternating and unrestricted perturbations in one comparison, with a fixed rank. |
| argument | [Coefficient norm](#argument) | Whole proof, from the restricted polynomial identity to the potential comparison. |
| support | [Singular coordinates](#coordinates) | Simultaneous changes respecting the transpose relations and the ordinary products. |
| support | [Sublinear ranks](#comparison) | Both bounds for the restricted supremum and passage to the logarithmic potential. |
| support | [Fixed ranks](#cutoff) | Compression on both sides of each constrained perturbation and rank estimates. |
| support | [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Full-sequence weak convergence using the Moore–Penrose convention. |
| dependency | [the joint comparison](Yin_C_F0628_v1.md#statement) | Arrays, ordinary spaces, level field, realization and completed matrix. |
| dependency | [common matrix units](Yin_C_F0628_v1.md#units) | Common coordinate choice for the estimates over multiplicity similarities. |
| dependency | [the bound (2) for the singular indices](Yin_C_F0632_v1.md#statement) | Estimate (2) down to logarithmic rank and stability under further common compressions. |
| dependency | [the polynomial expansion](Yin_C_F0628_v1.md#polynomial) | Complementary minor identity, expression degrees and rank-one degrees before imposing the constraints. |
| dependency | [the fixed index \(d_0\)](Yin_C_F0639_v1.md#statement) | Fixed singular index with further level-independent exclusions. |
| dependency | [the algebraic norm estimate](Yin_C_F0506_v1.md#statement) | Centering of the coefficient norm over all level sheets. |
| dependency | [the ordinary products](Yin_C_F0627_v1.md#ordinary) | Ordinary product limits and both logarithmic tail estimates. |
| dependency | [the unrestricted upper bound](Yin_C_F0628_v1.md#upper) | Comparison with singular values after a change of sublinear rank. |
| dependency | [the Boolean support inequality (6)](Yin_C_F0628_v1.md#lower) | Sparse Boolean restrictions and removal of the bound on the size of the perturbation. |
| dependency | [the joint potential calculation](Yin_C_F0628_v1.md#joint) | Free diagonal subtraction, normalization and the weak convergence criterion. |
| dependency | [centered bounds and convergence criterion](Yin_C_F0506_v1.md#limit) | Local integrability from the algebraic norm bounds and convergence in area. |
| dependency | [the rank reduction](Yin_C_F0632_v1.md#rank) | Similarity reduction followed by preservation of the action on the required columns. |
| support | [You61, p. 694, equations (1)–(3)](../audits/literature/You61/Yin_U001.md#you61-u001) | Attribution only for the classical complex symmetric and alternating congruence forms proved locally. |
| dependency | [the dyadic sum for the logarithmic cutoff](Yin_C_F0632_v1.md#assembly) | Summing all rank reductions above the logarithmic cutoff. |
| review | [Independent review](../audits/reviews/Yin_R_F0655_v1.md#finding) | Independent review of the common determinant comparison with symmetric, alternating and transposed perturbations. |

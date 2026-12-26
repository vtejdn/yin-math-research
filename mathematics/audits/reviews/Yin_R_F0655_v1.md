---
author: Yin
---

# Independent review of the determinant comparison with transpose constraints

## Finding

At 2026-12-26T19:24 UTC an isolated Codex reviewer for Yin checked the full statement and argument of [Yin_C_F0651_v1](../../claims/Yin_C_F0651_v1.md#statement) as fixed in the [candidate decision](../../claims/Yin_C_F0651_v1.md#decision-constrained-candidate).
The reviewer had no role in proof development and received the candidate, its specified mathematical inputs and the review instructions without development discussion, author defenses or prior review findings.
I checked the established inputs at the interfaces below, including the scope of the two singular index estimates.
I did not repeat the underlying probabilistic proofs or review Task completion.

**Verdict.** The proof establishes (2) with \(b=2M(d_0-1)\) for \(M>0\), the empty-list convention and the stated sufficient condition for weak convergence.
I found no mathematical gap requiring repair.
The identities on the compressed squares must hold in level-independent coordinates for the chosen enlargements.
The result does not guarantee such identities for an arbitrary array or bound the remaining fixed-rank maximum by \(\exp(o(n))\).
When the hypotheses select only certain sizes, the assertion follows along those sizes on the given paths.

### The restricted polynomial and its singular coordinates

The upper triangular basis changes used to obtain common matrix units leave the diagonal tuples unchanged.
The difference between completed and uncompleted pencils vanishes on compression on both sides because the physical exclusion contains the channel images of both kernels.
Thus the free squares are exactly the diagonal compressions used in the ordinary product estimate.
In the expansion with common square variables, triangularity away from the exceptional axes forces every downward step to meet such an axis.
Balance in each copy then bounds the number of upward steps by \(2u(b_0-1)\).
This leaves at most \(2b_0u\) free rows and at most that many entries carrying level dependence, even with nonsplit extensions.
In each minor, taking more columns from a change than its rank gives zero.
This proves the claimed directional degree bounds before imposing the linear relations.

Inversion preserves each transpose relation, including the alternating sign.
Identity blocks and \(J\) blocks give an invertible witness, so the invertible tuples are dense in the constraint space.
Vanishing of the restricted \(G\) on the contraction balls would imply vanishing on that linear space by scaling and hence vanishing of \(P(D^0)\) by (3) and continuity.
This contradicts invertibility of \(A_0\) at regular points outside a finite set and works even for singular \(D^0\).
The restriction of polynomials of degree at most \(d\) is a fixed finite-dimensional space at each size and sample.
The algebraic norm estimate gives an \(L^v\) error of order \(O_v((d+1)/n)\) for \(n^{-1}\log B_\circ-b_n\) on each disk, taking the maximum over sheets.

For \(D_a\mapsto U D_a V\), the paired change is \(D_c\mapsto V^{\mathsf T} D_c U^{\mathsf T}\), and the inverse variables transform in reverse order with inverse factors.
These changes preserve the restricted balls and affect determinants only by phases.
For \(D^{\mathsf T}=\tau D\), the map \(T x=D\bar x\) satisfies \(T^2=\tau DD^*\) and \(\|Tx\|^2=x^*DD^*x\).
On a positive singular space the normalized antiunitary has either a spanning real fixed space or orthogonal pairs \(e,-Te/\sigma\) giving the specified \(J\).
The alternating null space is even by subtraction.
Pointwise choice of these bases comes after the level-independent norm estimate.
For the signed-array example a common deterministic diagonal unitary preserves the entry hypotheses and conjugates the Moore–Penrose evaluation unitarily.
Adding the conjugate exclusion, exceptional sites and at most one real direction costs \(o(n)\) dimensions.
In real complementary coordinates transpose then commutes with compression, and the channel signs give the asserted relations.

### Comparison at sublinear rank

Rounding the set-aside tails removes only \(o(n)\) additional scalar axes from the original high indices.
Both logarithmic tails on those indices are controlled.
In the upper bound, a single inverse variable on the unit circles multiplies a rank-two block for an alternating index or two rank-one blocks for a pair.
Consequently its degree is bounded by the determinant exponent \(2m_a\) or \(m_a+m_c\), respectively.
No equality of multiplicities is needed.
After clearing inverses there are no negative exponents, so the term estimate extends to zero singular values.
The number of monomials is \(\exp(o(n))\) since \(d=o(n)\).
The first \(r\) singular values per type cost \(o(n)\) in positive logarithms using \(1+\sigma_j\).
For \(j>r\) the rank inequality gives \(\beta_j\le \sigma_{j-r}\), with \(j-r\) on the retained list.
Counting scalar factors with multiplicities, at most \(Mr+d\) retained factors are missing.
Their negative logarithms give only \(o(n)\), even if the scalar cutoff splits a double singular value.

For the lower bound the common diagonal mask on both sides preserves transposition and at most doubles the total degree.
Boolean restriction first keeps at most \(2d\) whole indices, then at most \(d\) more when inserting the actual inverse blocks outside the enlarged list.
The second bound uses values of a polynomial on the Boolean cube, so it incurs no factor proportional to the inserted reciprocals.
The support in one type occupies at most \(2(3d+\sum_a(l_a+1))\) scalar axes.
The interpolation from the unit inverse blocks, including \(J^{-1}=-J\), changes them in norm by at most \(1/2\) on the circle of radius \(1/4\).
Coefficient bounds there cost at most \((d+1)4^d\), and inversion costs at most \((3/2)^{Mr}\) in the lower determinant bound.
Omitted high factors cost only their positive logarithms.
Finally the nonzero singular parameters of the resulting perturbation can vary on unit circles preserving ranks and all constraints.
The individual degree bounds and \(\log^+(2+\sigma)\le\log 3+\log^+\sigma\) on the support give a further cost of \(\exp(o(n))\).
This verifies both sides of (4).

### Rank reduction

The multiplicity similarities commute with every common perturbation even when two types share transposed variables.
The strict inequality for the infimum permits choosing a similarity and splitting off at most \(h-1\) columns.
For the columns of \(U-AX\) we have \(\dim L_a\le m_a(h-1)\).
For an unrestricted singleton, projecting on the right onto \(L_a\) suffices.
For an orthogonal projection \(P_a\), its transpose projects onto the conjugate range.
Hence the constrained singleton congruence fixes the required action and costs rank at most \(2m_a(h-1)\).
For a pair, \(P_c^{\mathsf T}\) fixes \(F_a L_a\) and \(P_a^{\mathsf T}\) fixes \(F_c L_c\).
The two products are transposes with rank at most \((m_a+m_c)(h-1)\).
All compressions preserve the contraction bound and never increase the original rank.

On the small circle both products with \(A\) have norm at most \(1/2\), so the equation defining \(X\) has a unique solution for either perturbation.
The second determinant is identical, and at most \(Mj\) nonzero eigenvalues of either product give the ratio bound \(3^{Mj}\) for the first.
The compressed choice may depend on the circle point because the reversed polynomial estimate is applied to the original fixed perturbation.
This costs \((2H)^{Mj}\) and gives (5).

Use the ordinary schedule and initial enlargement of the fixed-index estimate on its auxiliary probability space.
Further common compressions intertwine the similarities for each choice of their multiplicity matrices, so both singular index estimates persist.
At \(j>L_n\), taking \(C_*\) large ensures \(\lfloor j/(4M)\rfloor\ge C_0\log n\) and reduces the rank at least by half.
Taking \(H\) twice the exponential of the corresponding log bound ensures strictness.
Dyadic summation costs \(O(r\log(en/r)+C_n m_n)=o(n)\), and the last step at \(d_0\) costs \(O(\log n+n/(\log n)^5)=o(n)\).
These bounds hold on the intersection of the retained sets on every regular compact, without selecting a common similarity across indices or assuming independence between sizes.

### Potentials and limits

The rectangular determinant identity gives the maximum in (4) as \(|\det A_0|K_r^\circ(Z)\).
The Schur complement of \(Q+F_0\) in \(N_z\) is \(R-z\) since the two projections remove the \(F_0^*\) part of its inverse.
Subtracting the finite and free flag identities cancels both basis determinants and gives
\[
 c_n=b_n+q\,l(Q(s))-\sum_{i\ {\rm constant}}p_i l(M_i(s))
                              -n^{-1}\log|\det(Q+F_0)|.
\]
Here \(b_n\) centers the restricted norm, and the constant sum counts copies.
The empty list gives the original comparison with maximum one.

At either width the determinant restricted to the compact perturbation set is a vector of functions with level expression degree \(O(n)\).
Taking its supremum norm on the space of restrictions handles even rank sets with empty interior.
The zero perturbation gives a nonzero vector over the field.
The centered exponential estimates therefore hold also for \(n^{-1}\log K_j^\circ\) by subtracting \(n^{-1}\log|\det A_0|\).
Regular compact exhaustion gives convergence in area, which bounds the centering constants of the convergent combinations and yields all finite local powers.
In particular vanishing in area of the normalized log maximum gives local \(L^1\) vanishing.
Taking distributional Laplacians in (2) then gives vague convergence with weights \(1/(mn)\), since the constants disappear and the limit potential carries the factor \(m\).
Full mass of the Brown probability gives weak convergence.

### Source scope

Both singleton unitary congruence forms are proved directly in the candidate.
I found no precise external reference for these forms in the supplied passages and did not verify their bibliographic attribution.
For source completeness, check precise locators for the symmetric and skew-symmetric forms, with Autonne–Takagi and Youla as search leads.
This bibliographic follow-up leaves no unresolved mathematical premise in the proof.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0651_v1.md#statement) | All hypotheses, size restrictions, signed realization, fixed rank, convergence modes and sufficient weak criterion. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0651_v1.md#argument) | Entire proof from restricted polynomial nonvanishing and centering through the weak conclusion. |
| [Finding](#finding) | [Coordinates](../../claims/Yin_C_F0651_v1.md#coordinates) | Inversion, compatible bases, weights and rounding of ordinary tails. |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_F0651_v1.md#comparison) | Both bounds in (4), norm reduction and passage to the potential. |
| [Finding](#finding) | [Cutoff](../../claims/Yin_C_F0651_v1.md#cutoff) | Constrained compression, (5), both rank ranges and convergence. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Moore–Penrose question, output normalization and scope of the sufficient criterion. |
| [Finding](#finding) | [Joint setup](../../claims/Yin_C_F0628_v1.md#statement) | Arrays, flag, completed inverse, prescribed spaces and widths. |
| [Finding](#finding) | [Matrix units](../../claims/Yin_C_F0628_v1.md#units) | Simultaneous copy actions and unchanged diagonal tuples. |
| [Finding](#finding) | [Expansion](../../claims/Yin_C_F0628_v1.md#polynomial) | Complementary minors, expression degree and directional ranks. |
| [Finding](#finding) | [Upper estimate](../../claims/Yin_C_F0628_v1.md#upper) | Singular index shift and omitted factors. |
| [Finding](#finding) | [Lower estimate](../../claims/Yin_C_F0628_v1.md#lower) | Boolean inequality (6) and singular-parameter estimates. |
| [Finding](#finding) | [Joint potential](../../claims/Yin_C_F0628_v1.md#joint) | Determinant identity, additive constant and restricted norm argument. |
| [Finding](#finding) | [Ordinary products](../../claims/Yin_C_F0627_v1.md#ordinary) | Retained products, both logarithmic tails and valid compression scope. |
| [Finding](#finding) | [Free subtraction](../../claims/Yin_C_F0627_v1.md#assembly) | Signs, channel factors and the completed finite determinant. |
| [Finding](#finding) | [Algebraic norms](../../claims/Yin_C_F0506_v1.md#statement) | Level-independent norm spaces, expression degrees and common centering. |
| [Finding](#finding) | [Limit criterion](../../claims/Yin_C_F0506_v1.md#limit) | Convergence in area and centered exponential bounds on all sheets. |
| [Finding](#finding) | [Singular indices](../../claims/Yin_C_F0632_v1.md#statement) | Range of (2), common similarities and further projections. |
| [Finding](#finding) | [Rank argument](../../claims/Yin_C_F0632_v1.md#rank) | Determinant factors, preserved action and reversed polynomial estimate. |
| [Finding](#finding) | [Summation](../../claims/Yin_C_F0632_v1.md#assembly) | Total cost down to logarithmic rank. |
| [Finding](#finding) | [Fixed index](../../claims/Yin_C_F0639_v1.md#statement) | Auxiliary enlargement, fixed \(d_0\), all sheets and stability under compression. |

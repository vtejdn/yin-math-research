---
author: Yin
---

# Independent review of matrix multiplication at the sites of a smallest fractional kernel

## Finding

At 2026-12-26T07:48 UTC I completed the mathematical check of [C1921 v1, initial decision of 2026-12-26T07:47 UTC](../../claims/Yin_C_A1921_v1.md#decision-initial) for Yin.
I was an isolated agent outside the development of the proof.
I examined the whole statement and argument, the [A0001 contract](../../tasks/Yin_T_A0001_v1.md#contract) and the mathematical inputs without development discussions, drafts, strategy records or prior verdicts on C1921.
I formed my findings before checking the selected decisions and review coverage of its three direct dependencies.
I find (1), (2a) and the minimal degree assertion correct with their stated quantifiers.

### Minimality and the two changes of variables

I checked the [size argument of C892](../../claims/Yin_C_A0892_v1.md#the-size-of-the-witness) and the [finite support argument of C910](../../claims/Yin_C_A0910_v1.md#finite-support-syzygies) in the regular representation.
If the integral part of the rank is \(k\), deleting a column leaves rank \(k\), since the smaller rank is integral and drops by at most one.
If more than \(k+1\) columns were present, keeping only the \(k\) independent increments before the last column would give a smaller matrix of the original rank.
Applying this also to the adjoint gives the square size and \(0<a<1\).
On a closed image with fewer than \(n\) group-ring generators, the loss of dimension under \(B\) is an integer bounded by \(a\), hence zero.
This applies after every invertible group-ring change of input since the kernel transforms isomorphically and the matrix retains its sizes.

For \(n\ge2\) a nonzero annihilating row has rank one by faithfulness and minimality.
Its finite support solutions generate a closed module of integer dimension \(k'\le n-1\) by successive unit increments.
The module meets the full kernel trivially by the preceding image test, so \(k'+a\le n-1\).
Compression to a finite set \(F\) gives ordinary kernel dimension at most \(k'|F|\) by the diagonal trace.
The output supported on \(KF\) must then have dimension at least \(2|F|\).
This verifies both applications of the expansion bound, even for rows obtained after further changes of variables.

For each transformed kernel \(E\), the corner \(EpE\) has zero nullity for every scalar rank-one \(p\).
The compact family of such \(p\) admits a common small spectral cutoff by continuous majorants of the projections near zero and a finite subcover.
The spectral spaces of \(ECE\) below \(L\delta\) and \(EpE\) above \(\delta\) have zero intersection by the quadratic form comparison.
The dimension formula in the corner therefore bounds the first trace by \(\epsilon\).
The determinant constraint bounds the bottom of \(ECE\) by \(L^{1-n}\) from below, leaving the positive coefficient \(a-n\epsilon\) of \(\log L\) in the lower bound for \(f\).
Near a minimum the positive lower bound gives an integrable bound \(C_0(1+u)^{-2}\) on the norm of the differentiated resolvent.
Cyclicity gives the derivative in the claim and tests the range projection of \(D_R E\) against all traceless Hermitian matrices.
Its identity coefficient is thus \(aI_n/n\) with the summed matrix trace.
In (2) the input lies in \(\operatorname{ran}P\) after \(F_S^{-1}\), and \(F_T\operatorname{ran}P\) is killed by \(I-P_2\).
The two bounded outside factors and the invertibility of the scalar maps on the field give the required direction of the estimate.

### Expansion and the Hilbert–Schmidt estimate

The family of Fourier coefficients is closed under adjoints, and a proper reducing splitting would put both pieces of the range in forbidden coordinate spaces.
Thus products applied to the range of \(p\) span the whole fiber.
In a nonzero corner \(e_i\mathcal A_{g_i}p\) the two squared moduli of a nonzero element are scalar on the two minimal projections, with the same positive norm.
This justifies the partial isometries, the common rank \(m\) and the one-dimensional unitary corners at \(p\).
Multiplication and adjoints give the subgroup \(H\).
The shifts in \(J^*P_1J\) give \(g_i^{-1}g g_j=h\), exactly the order in (3).
On inputs supported on \(H\), the left coset pieces of a row have disjoint output supports because \(P'\) preserves \(\ell^2(H)^n\).
Right translation then proves separate annihilation everywhere.
Some piece is nonzero and its translate gives (4).

For \(\|V\|_2=1\) the two squared norms before subtracting the common corner are both \(a/n\).
The remaining corners are orthogonal in Hilbert–Schmidt norm, so failure of the lower bound gives both approximate intertwining relations.
On the \(g\)-diagonal, multiplying the errors as prescribed cancels \(V(x)^*L_gV(g^{-1}x)\).
The sum of trace norms is controlled by the two error norms times \(\|V\|_2\) by the Hilbert–Schmidt product inequality and Cauchy–Schwarz.
For a product with labels \(g,h\) the second error is evaluated at \(g^{-1}x\), giving the final argument \(h^{-1}g^{-1}x\).
This verifies (5) for each fixed product and linear combination without uniformity in the word.
Every limit of the total mass matrices commutes with the irreducible family and has trace one.
Consequently the compressed mass tends to \(m/n\), while tracing the compressed errors for the unitaries yields asymptotic invariance in \(\ell^1\).
The positive level sets of the maximum over \(K\) are the unions of the left translates of the level sets of \(f\).
Integration of (4) forces \(\|f\|_1\le\sum_{h\in K}\|f-f(h^{-1}\,\cdot)\|_1\), a contradiction.
Finally the edge equation \(t_i=g s_j\) propagates along each tree, with consistency exactly when the left products on closed walks are trivial.

### Least projective degree

Associativity gives the multiplier identity and determinants give the coboundary for \(\sigma^m\).
Splitting all rows and translating back preserves the full kernel since each piece kills it and the translated pieces recover the original equations.
On \(H\) the site unitary gives \(U_x^*U_hU_y=\sigma(h,y)I_m\) for \(x=hy\).
Thus the new projection is \(R\otimes I_m\) and the identity block of \(R\) has trace \(a/m\).
In the kernel equations \(U_y=\sigma(h,y)U_h^*U_x\).
The quantifier over every \(v\) can be taken separately at each \(x\), so testing \(w=U_x v\) on a basis gives exactly the twisted equations with kernel projection \(R\).
There is no loss from stacking these tests.
Using any projective representation of degree \(l\) with the same multiplier in the ordinary matrix gives the same twist on conjugating the input and output, hence nullity \(la/m\) also over \(G\) by right cosets.
For \(l<m\) its width \(q=dl\) is below \(n\).
Keeping only rows increasing the rank tests matrices of total size at most \(2q<2n\) until full rank or exhaustion, since each retained increment is then one.
Equality of ranks for nested kernels gives equality of the kernels by faithfulness.
This rules out \(0<la/m<1\) regardless of the initial row count.
The representation on \(p\) attains \(m\), including the degree-one consequence for a coboundary.

### Finite rank with a common change of variables

Passing from the kernel to the quotient by that kernel identifies the ordinary rank in (2a) independently of the choice of orthogonal representatives.
The common \(S\) induces isomorphisms on both sides.
I checked the [row argument of C1899](../../claims/Yin_C_A1899_v1.md#counting-the-nonzero-rows) at the scope used here.
That statement assumes a countable group and scalar fields.
The present proof supplies the needed extension directly.
Along distinct sites any translates of unit vectors in one fixed finite-dimensional space converge weakly to zero, by finite support approximation for each vector of a basis.
This works on any discrete group and contradicts containment of the normalized rows in the finite-dimensional adjoint range.
The argument applies to \(M_W P\) and to the translated evaluations at \(s^{-1}x\) in each finite relation.
Vanishing at one output site for every input implies a convolution relation at every site by right translation with the coefficients held fixed.
Taking a finite basis therefore gives a single finite exceptional set for (7).

Minimal support makes every coefficient map injective, so each \(C_s\) has full row rank and a right inverse that transfers decay to \(L\).
Minimal dimension gives irreducibility on rows outside finite sets, also after replacing \(x\) by \(sy\).
A nonzero intertwiner between two row spaces has invariant kernel and image off finitely many sites and hence is invertible.
Its equation \(L(sy)D=D L(ty)\) puts \(st^{-1}\) in \(J_0\).
In the induction on row spaces, intersection with a previous direct sum is either zero or the whole incoming space.
In the latter case the coordinate projections intertwine on the common cofinite set and have nonzero components only in that same part.
Thus a scalar basis change separates the parts into disjoint column sets.
Multiplication there by \(t^{-1}\) puts the relation in \(J_0\) and preserves its nonvanishing by invertibility.

For \(n\ge2\) the second expansion test excludes finite index of any nontrivial cyclic subgroup in \(J_0\), since the finitely many coset intervals would grow by a bounded additive amount.
Torsion freedom makes the two tails of an \(h\)-orbit escape finite sets.
Off the exceptional orbits the last nonzero coordinate in a Jordan block of conjugation cannot decay in both directions.
Only finitely many right cosets of \(\langle h\rangle\) remain.
Taking more right coset representatives than that number works because right multiplication by \(x\) preserves their distinctness and only finitely many exceptions must be removed.
For \(n=1\), two distinct labels give constant tails on each orbit and only finitely many exceptional orbits.
In both cases (8) now gives a fixed nonzero row \(c\) killing \(W\) off finitely many sites.
Zeroing those sites changes the operator by finite rank and puts the image of \(M_WP\) in \(\ker c\otimes\ell^2(G)\).
Injectivity of \(I-P\) on this proper coordinate subspace gives finite rank of \(M_WP\).
The row argument gives finite support because the full kernel evaluates onto the whole fiber at each site by right translation and the coordinate intersection test.
Finite support gives the converse immediately.

### Sources and limits

The selected decisions for C892, C910 and C1899 and the bindings of [R849](Yin_R_A0849_v1.md#review-bindings), [R867](Yin_R_A0867_v1.md#review-bindings) and [R1863](Yin_R_A1863_v1.md#review-bindings) cover the cited original arguments within their own hypotheses.
I found no missing substantive external input.
The diagonal comparisons concern complementary projections and the full kernel, using \(B^*B\) for the positive matrix when needed.
The sparse cycle and triangle comparisons impose no identification of the two minimality conditions.
The single output row example is a finite sum of translated entries killing \(P\), so (1) gives no corresponding bound by the norm of an arbitrary such sum.
The proposed estimate using \(\|ZP\|_{\rm HS}\), its relation to the unrestricted tensors and A0001 remain open here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1921 initial decision](../../claims/Yin_C_A1921_v1.md#decision-initial) | Fixed selection of 2026-12-26T07:47 UTC. |
| [Finding](#finding) | [C1921 statement](../../claims/Yin_C_A1921_v1.md#statement) | All hypotheses, (1) with independent changes, labelled entries, (2a) including size one, and the least multiplier degree. |
| [Finding](#finding) | [C1921 argument](../../claims/Yin_C_A1921_v1.md#argument) | Whole proof including balance, expansion, transported mass, twisted kernel equations, finite row relations, cofinite conjugacy and limits of the test. |
| [Finding](#finding) | [C892](../../claims/Yin_C_A0892_v1.md#decision-reviewed-minimal-fractional-matrix) | Size, kernel trace, thinner images and proper scalar subspaces under all input changes. |
| [Finding](#finding) | [C910](../../claims/Yin_C_A0910_v1.md#decision-reviewed-finite-rows) | Expansion (3) for every nonzero annihilating row of a minimal matrix of size at least two, used in both subgroups. |
| [Finding](#finding) | [C1899](../../claims/Yin_C_A1899_v1.md#decision-reviewed-diagonal-lifts) | Row evaluation, translates of finite-dimensional spaces, scalar tails and the scope of comparison with (9). |

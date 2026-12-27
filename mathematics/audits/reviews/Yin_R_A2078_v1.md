---
author: Yin
---

# Finite strong inner inverses and power ranks in a nonregular representation

## Finding

At 2026-12-27T17:54 UTC I independently reviewed the [initial decision of C2109 v1](../../claims/Yin_C_A2109_v1.md#decision-initial) dated 2026-12-27T17:50 UTC, including its whole statement, argument and direct inputs.
Yin is the record author.
I was a separate review agent with no part in developing the proof.
I read the fixed mathematics, the [A0003 v3 contract](../../tasks/Yin_T_A0003_v3.md#contract) and the necessary sources in isolation from development discussions, drafts, strategy records and prior verdicts on the proposal.
I formed my mathematical judgment before checking the dependency decisions and the coverage of their selected reviews.

**Mathematical result.**
The argument proves the statement, including the simultaneous finite identities with the estimate (2), the two linear systems, the prescribed ranks, product regularity and the failure of every rational all-order choice in the constructed example.
One may change the marking for each prescribed finite collection of finitely generated infinite-index subgroups.
The trace on the whole free group differs from the regular trace.
The result therefore leaves the deletion problem for the regular representation in A0003 open.

### Finite choices and the two linear systems

For \(P_0=Q_0=1\), moving \(Q_1\) past \(P_{j-1}\) gives \(vP_j=P_{j-1}v\) and \(P_jw=wP_{j-1}\), since \(Q_1v=v\) and \(wQ_1=w\).
These are Bergman's two relations (3).
In the reverse direction, inversion reverses products and the idempotents of an inverse monoid commute, giving all four conditions even when \(w\ne v^*\).

Regularity and the proper matrix involutions give kernel and image splittings by relative inverses.
The same projections over affiliated columns compute their dimensions, including on projective summands after padding.
Restriction of \(v\) to \(I_i\) gives the rank difference as \(\dim(K\cap I_i)\).
These differences decrease to zero by nesting and summability.
Equality of adjacent ranks identifies the nested kernels by faithfulness, and taking preimages propagates equality.

At step \(n\), applying \(v^{n-1-i}\) to a relation modulo \(I_n\) with first occupied position \(v^iT\) kills all later positions.
The restriction to \(v^iT\) is injective into \(B\), and the image of the term in the relation lies in \(B\cap I_n=0\).
Thus the retraction \(f\) exists on the indicated direct sum and extends to \(V\) by splitting.
In \(\Pi\) only the term indexed by \(i\) survives on \(v^iT\), where it is the identity.
The two end terms in the commutation with \(v\) vanish by \(fv^n=0\) and \(vg_{n-1}=0\).
The backward shift has coordinate idempotents for all powers, and the complementary kernel is \(K\cap I_n\) because \(\Pi\) fixes \(B\) and kills \(I_n\).
The previous chains contribute zero to \(I_n\), so the residual dimension is computed with the original ranks.

On the remaining summand, \(K\subset I_N\) gives \(\ker v^j\subset I_1\) for \(j\le N\) by lifting \(v^{j-1}x\) through \(v^j\).
The list defining \(Z_j\) on \(\ker v^j\) is an isomorphism onto \(K^j\) by successively lifting its last coordinate and correcting in \(\ker v^{j-1}\).
This permits \(Y\subset Z_N\) with \(V=I_1\oplus Y\).
Since \(Q\) preserves the \(Z_i\) for \(i\le N\), the map \(w\) sends \(Z_{j-1}\) onto \(Z_j\) with \(wv\) fixing \(Z_j\).
Iteration of \(x=(1-Q)x+vwx\) gives the kernel inclusion in (3).
For the opposite inclusion, \(w^i v^i\) fixes \(Y\) for \(i<j\) and \(wY=0\).
Thus \(P_j,Q_j\) are the stated projections.
The first projection \(1-g\) preserves \(I_j\) and fixes every \(v^iY\) for \(i<j\), while \(Q\) preserves \(Z_j\) and fixes \(\ker v^j\).
This verifies both commutations, including \(j=N\).

For \(L\ge N\), only the common residual summand contributes to the difference.
There \(1-vw_N\) has rank the codimension of \(I_1\), and \(1-w_Lv\) has rank \(\dim K\), equal because the map is square.
The decomposition of \(w_L-w_N\) into two products therefore gives the factor two in (2).
Rank convergence follows from completeness as in C977, since rank Cauchy implies measure Cauchy and a measure limit preserves each eventual closed rank bound.
Subadditivity and the product inequality pass each fixed polynomial identity to this limit.
This also covers a zero remainder or stabilization at finite order.

In the uniform realization argument, after padding, the borders and the finitely many group coefficients are independent complex coordinates.
The unknown enters only by sums and products of copies of its realization, with no conjugation of the parameters.
Each bordered rank condition is therefore a polynomial matrix sublevel in the full affine space, by C128.
Schur elimination identifies it with the equation on the domain of the chosen pivot.
After the descending intersections stabilize, an actual solution of sufficiently high order supplies a legal pivot and satisfies every equation.
The converse uses one realization repeatedly.
This uses neither closedness of the domain of inversion nor compactness of the coefficients.

For (3a), \(gp_0=p_0\) and \(p_0g=g\) give the retraction, and the remaining equations express invariance of \(I_j\).
Then \(cv=1-g,\ vc=q_1,\ gc=0\), so \(c\) takes \(I_{l+1}\) into \(I_l\).
It follows successively that \(B_j\) preserves all \(I_l\), kills precisely \(\ker v^j\), maps into \(Z_j\) and fixes \(Z_j\).
Its decreasing images and increasing kernels give \(B_iB_j=B_{\max(i,j)}=B_jB_i\).
Any \(Q\) satisfying the first two conditions of (3b) fixes \(I_1\) and maps into it.
Thus \(w=cQ\) has \(vw=Q\) and \(w^jv^j=B_j\) at every order, since each application of \(Q\) in this product acts on \(I_1\).
Commuting through order \(N\) yields \(B_{i+1}w=wB_i\) for \(0\le i\le N\).
Iteration gives \(B_jw^j=w^j\) and \(B_{j+1}w^j=w^jB_1\), which with \(v^j B_{j+1}=B_1v^j\) gives the remaining identities.
Conversely (1) gives \(g=1-wv,\ Q=vw\), with \(cQ=(1-g)w=w\).

The differences of consecutive \(B_i\) and the final \(B_N\) split the identity into pairwise annihilating idempotents preserving \(I_1\).
Compressing \(q_1\) separately by these idempotents gives a projection fixing \(I_1\) and commuting through \(N\).
Refinement changes it only on \(B_NV\) and vanishes on \(B_N I_1\), of dimension \(\operatorname{rk} v^{N+1}\) by the kernel of \(B_N\).
This proves the second rank bound and convergence.
The same polynomial sublevel argument applies with these fixed rational coefficients, each realized at its own order.

### The prescribed ranks and the coefficient ring

Writing \(d_j=r_j-r_{j+1}\) gives \(d_j=\sum_{i\ge j}\delta_i\).
Summing these nonnegative terms again proves (4), including total mass one at \(j=0\).
Finite support of the \(\delta_i\) would force \(d_j=0\) eventually.
The hypotheses also imply \(0<r_1<1\).
The sign of \(c_i\) is \((-1)^{i-1}\), and the factors for earlier nodes give the bound \(4^{-i(i-1)/2}\) times a fixed convergent product.
Consequently \(k\) is bounded above and \(k\ge |b^*a|=1\).
Interpolation of the powers \(t^{n-1-l}\) gives exactly the moments in (5).
It follows that \(pq=e/k^2,\ pqp=p/k^2\) on each finite size, so the displayed inverse really recovers \(e\).

The Vandermonde basis gives one chain of length \(n\), including the zero map at \(n=1\).
The rank contribution before weighting is \((n-j)_+/n\).
The infinite summand contributes one when present.
On a finite size \(m\), \(e v^lH^{-l} e\) equals \(e\) for \(l<m\) and vanishes thereafter.
Hence \(u_np\) is the individual corner projection, also zero at missing sizes.
The line \(\ker v\) lies in every nonzero chain image, so \(p\) preserves the images and (3a) gives \(c=v^\dagger\).
This explains why the one-sided identities survive without (1).

I checked the division ring argument with coefficients in the stated arbitrary \(F\).
The left and right common multiples of central polynomials in C778 use dimension over the division ring on the corresponding side.
A nonzero polynomial has a nonzero complex coordinate in the finite span of its coefficients, so vanishes only on a Lebesgue null set in the open region.
Finite denominator clearings give the same conclusion for nonzero fractions.
The spectral projections and polar parts of the coefficients needed at each use generate a separable tracial subalgebra, so the fiber argument of C132 applies with these real parameters.
Almost everywhere nonzero values are units over \(F\), giving affiliated units by the kernel and cokernel test.
This also gives injectivity for \(F(H)\).

Direct multiplication gives \(W_1V_1=q\), \(W_1^*=k^{-2}pV_1\) and \(V_1^*=W_1 k^2p\).
The coefficients of the four corner products in order \(00,10,01,11\) are \(m_+,m_-,k^{-2}m_-,m_+\), with the order of the \(F\)-coefficients unchanged.
Adjoining the inverse of \(k^{-2}p\) in its corner is legitimate.
For the passage from \(n+1\) to \(n\), every old weight has multiplier \(\lambda_i/(\lambda_i-s)\) of constant term one, while the last weight has order \(n\) in \(s\).
The fixed alternating signs turn the absolute values into rational functions on each region.
Thus the contribution of the last node has zero constant term beyond the finite pole orders of the functions involved.
The series for \(k\) has invertible constant term.
For an ordinary inverse defined at size \(n\), the series at \(n+1\) is invertible with the prescribed inverse constant term, even over the noncommutative coefficient division ring.

It follows that any defined nonzero value sufficiently far out persists, including through formally inserted missing sizes.
An expression using inverses on supports agrees eventually with an ordinary expression by induction, replacing an eventually zero inverse by zero and otherwise inverting on a nonvanishing tail.
Finite or cofinite support therefore holds at every stage.
The selectors give the required support \(d\) algebraically and \(x+1-d\) is a unit.
This proves regularity of \(E\) inside the division closure, and (7) and the inversion rule preserve adjoints.
A nonzero corner coefficient has unnormalized rank one at its size.
Elimination with a fixed nonvanishing pivot on a tail proves eventual constancy of each corner matrix rank by induction.

For \(S\), multiplication closes by the corner pairings and \(pSp=E\).
After changing bases over \(F(H)\), elimination of \(-pI_h\) in the enlarged matrix restores the diagonal part plus \(BC\).
Eliminating \(I_d\) first gives the sign \(-pI_h-C_1B_1\).
The two rectangular relative inverses are obtained from Gram matrices over \(E\).
The row and column operations leave \(L'\) supported orthogonally to the initial space of \(B_2\) and final space of \(C_2\), respectively.
The other block coordinates already separate the remaining supports.
Adding the three inverses in reversed positions and undoing the operations gives an inner inverse, also when a block is empty.
After returning to the diagonal with \(-pI_h\), the old diagonal block of this inner inverse works for \(T\).
Thus the ring is regular, contains the generators and inverts every ambient unit it contains.

The two eliminations add ranks \(h\) and \(nd\) before normalization.
Consequently the finite-size rank is \(nd+b\) eventually, with an integer correction \(a_n\) at finitely many present sizes.
If \(d_\infty\) denotes the rank on the extra summand, taken as zero when absent, the total rank is
\[
 d(1-\mu_\infty)+b(1-r_1)+\sum_n a_n\delta_{n-1}+\mu_\infty d_\infty .
\]
This proves (6) with a single countable group independent of \(F\), even for sparse sequences and nonzero limiting rank.

### The marking, the free product and the extra group

The Cayley inverse is legal for each bounded selfadjoint \(X_i\).
The factors of \(T_0\) and \(\eta\) are units by the Haar laws of the individual cyclic generators.
Since \(X_0^{-1}X_1=T_0^{-1}S_0T_0\), the indicated powers recover every unshifted term.
Subtraction at \(i=2\) recovers \(\eta\), and division then recovers \(H,p,q,h_\infty\), giving one rational formula for \(v\).
Conversely these generators and \(X_0,X_1,\eta\) suffice for all seven unitaries.
For \(K\times J\) and \(F(h,k)\times J\), the normal kernel \(J\) satisfies the torsion-free complex strong Atiyah hypothesis and the quotient is locally indicable.
Thus Proposition 6.5 of JZLA20 applies.
Its division ring conclusion inside the regular closure agrees with the actual division closure since a relative inverse of an ambient unit is its ordinary inverse.
The chosen division subring \(F\) is stable under adjoints by its generators.
Trace-preserving normal inclusions preserve the support projections and affiliated inverses, so the first vertex calculation is valid in its own generated algebra.

At \(\eta=0\) the maximal syllable pattern excludes contributions from shorter words.
The one-variable coefficient lists for distinct nonzero exponents are independent by the Laurent polynomial test, and finite coordinate restrictions retaining full rank give the same independence for their tensors.
In the first nonzero homogeneous part, the words with two occurrences of the second variable enclosing \(i\) copies of the first concatenate uniquely even for \(i=0\).
The longest positive word in \(\alpha,\beta\) verifies polynomial independence of the two symmetrized generators.
The convergent expansion near \(z+z^{-1}=0\) is consequently nonzero on a set of positive measure.
This embeds the group algebra at the unshifted tuple with integral matrix ranks from \(K\).
The specialization to \(\eta=0\) occurs on the \(z'\)-circle, and all Cayley denominators for both signs are invertible on it.
C12 v2 applied to the bounded Laurent border therefore gives the rank inequality in the asserted direction.

In the tracial free product the two optional end letters from \(M_2\) give two full \(\ell^2(F(h,k))\) factors around the reduced middle tensors.
Conjugation by \(h\) permutes their paired indices in infinite orbits, leaving no nonzero invariant vector on this complement.
Inside \(L^2(M_2)\) invariance under the whole free group leaves only the identity coefficient.
This proves factoriality.
After adjoining \(J\), centering simple tensors for \(E_J\) centers their first factors.
Alternating centered products have zero expectation by scalar freeness, and separate normality and expansion of matrix entries give freeness over the amplified edge algebra.

Each product removed by a Schur border adds one identity pivot, with the old kernel recovered by bounded coordinate deletion.
The graph rows add another identity block.
For their stacked matrix, the projection onto the span \(W\) of solutions of finite \(J\)-support commutes with the right actions.
The kernel and range of the restriction to \(B\) have dimensions over \(M\) bounded above by \(|B|\dim W\) and \(|SB|\operatorname{rk}L\), respectively.
Their sum is \(|B|d\).
Amenability and \(W\subseteq\ker L\) give equality of the spaces.
The support of \(V_0^*PV_0\) projects onto the closure of the range of \(V_0^*P\), so the slices of the finite solutions span that space densely.
A finite right basis over the division ring \(D_J\) can be selected from these group-ring columns.
The projection onto its range belongs to the matrix ring over \(D_J\), lies under \(Q\) by translation, and fixes all slices by the affiliated column identities evaluated at the trace vector.
This proves equality, including \(Q=0\).

For (8), faithfulness gives \(P\le Q\), and the common kernel of the two restricted rows on the full space is \(P+1-Q\), with full expected support.
I checked the full-support argument of C7 v13 for this possibly diffuse base.
For the two kernel projections with meet \(e\), adjoining \(h_t=1_{[0,t)}(E_J(e))\) by joins to both gives a meet with expectation at least \(t/2\).
The trace identity of BBL21 applies there after normalizing the matrix trace.
The two boundary shifts vanish since each annihilates the enlarged meet and its expectation is invertible.
The enlarged join is full, so the trace of the original join's complement is at most the trace of \(h_t\), tending to zero.
This yields (8) after subtracting the complementary space.
For any other edge projection the rank of the stack is at most the sum of the two ranks, which gives the required maximum.
The edge and second vertex give integral ranks, and the first vertex contributes ranks in (6).

The join of the two initial supports in \(Q\) equals \(Q-P\).
Equation (8) forces their meet to vanish by the dimension formula.
Thus the block row \(W'=[b_1,b_2]\) is injective on the range of \(B'=\operatorname{diag}(b_1,b_2)\).
The product \(W'((W')^*W'+I-B')^{-1}(W')^*\) is a selfadjoint idempotent fixing \(W'\) and taking values in its range on affiliated columns, so it projects onto the join.
Subtracting it from \(Q\) gives the asserted formula for \(P\) over \(D(J)\).
The same reasoning applies to coordinate deletion.
For the rational border the kernel on affiliated columns consists precisely of \((L_0^{-1}Cx,x)\) with \(Ax=0\).
Its last coordinate is injective there, which suffices for the Gram inverse even if this graph map is unbounded on Hilbert space.
Recovering the kernel projection gives \(A^\dagger\) by the displayed formula, and subtracting the pivot rank gives the same rank group.
This proves \(D(J)=R(J)\), also for trivial \(J\).

For a finite marking I checked the two C131 arguments directly.
The tensor \(v_0\otimes w_0\) acts by \(\xi\mapsto v_0\tau(w_0\xi)\), so a commutator gives \(v_0G_j\otimes w_0-v_0\otimes G_jw_0\).
Balancing and multiplying on the outer sides by \(s^{-1},t^{-1}\) gives \(1\otimes u=u\otimes1\).
Over the regular ring \(D(J)\) the dominion criterion applies.
Conversely an affine pencil gives \(\eta=s\alpha L^{-1}\) and \(z_*=L^{-1}\beta t\) with bounded entries by simultaneous denominator clearing.
The two sums from the commutators contract to \(sP_\Omega b-aP_\Omega t\) because \(\eta L=s\alpha,\ Lz_*=\beta t\).
These are the same \(s,t\) used in both fractions.
For the regular group criterion, JZ19 Proposition 6.1 supplies the tensor equality for the entire star-regular closure, and clearing the finitely many tensor factors as in C131 v1 gives witnesses for each such entry.

With \(J\) trivial, (8) compares nullities by maximizing over the same complex projections in both representations.
Every first vertex rank at a fixed projection can only increase.
The unshifted algebraic free product embeds by the direct sum of centered tensor spaces, and its ranks are integral by the attained maximum.
Thus each nonzero group-ring scalar has rank one before and after the shift.
A regular trace on the whole group would give the regular tracial representation by the trace Hilbert space identification, contradicting \(0<r_1<1\) for the rational scalar since \(F_9\) is locally indicable.

Centering the first-factor letters preserves the projected group word in \(h,k\), and only identity words in those two letters have nonzero trace.
For the change of marking, the minimum cycle set in the finite coset graphs of C1331 is empty since otherwise every basis element permutes a nonempty finite invariant set in infinite transitive coset actions.
This bounds the runs of the chosen letter.
In C1974 the separated lengths \(D_i>K\), \(|D_i-D_j|>K\) keep adjacent substituted middle letters separated, including opposite signs by reducedness.
The resulting projection is injective on each listed subgroup and is the ordinary two-letter projection in a changed basis.
Precomposition preserves the algebras and transports the formula by the inverse automorphism.
Cyclic subgroups of nonidentity elements in any finite ball meet the infinite-index requirement.

### The monomial obstruction and the regular group implication

The independent central groups of C2090 are solvable, torsion-free and locally indicable by their successive projections to the shift, array and center.
The cyclic version in C2098 retains these properties with a single infinite cyclic central layer.
Proposition 6.5 with kernel \(J\) thus applies again to \(J\times L_I\), and amenability is preserved.
The shift subgroup is infinite cyclic with the regular trace, so substituting \(u\) preserves the actual inverse gates.

A positive monomial section gives \(a=f_0C=D_0e_0\).
Shrinking to its initial and final projections retains \(a\), and leaves the other two crossed blocks of the same degree.
The triangular multipliers with off-diagonal entries \(-ca^\dagger,-a^\dagger b\) commute with the entire last group.
They split (9) on both copies.
After pivoting on \(a u^j\), the second block is the stated commutator difference times \(a u^j\).
It vanishes off \(I\) and contributes the full rank of \(a\) on \(I\), since a nontrivial independent central generator has infinite order.

For the remainder, the Schur pivots of the original realization are unchanged and have the same full ranks.
Multiplying on the right by a common denominator \((1+\sum_i a_i^*a_i)^{-1/2}\) for the finitely many affiliated coefficients preserves rank.
On each finite quotient window only finitely many added central coordinates occur, and specialization to one gives the smaller matrix with the same representatives.
C12 v2 gives the correct inequality on the window, and the compressed kernel and range bounds give \(|B|r\le\operatorname{rk}T_B\le|SB|r\).
The Følner limit proves nondecrease even for an infinite enlargement of the index set.
Hence nested cuts differing at a detected index strictly increase the total rank.
After reversing the variable if necessary, infinitely many detected indices would give uncountably many ranks in the single countable group (6).

For a putative all-order inverse, C143 applies to the resolvent pivot since its value at zero is the identity.
On affiliated columns the decreasing idempotents satisfy \(v^jP_{j+1}=P_1v^j\) and \(Q_{j+1}v^j=v^jQ_1\).
Thus \(v^j E_j=F_jv^j\), with inverse \(w^j\) between the images.
Writing \(s_j=\operatorname{rk}v^j\), the idempotent \((1-P_1)Q_j\) has image \(\ker v\cap I_j\), of dimension \(s_j-s_{j+1}\).
Subtracting the next gives \(s_j-2s_{j+1}+s_{j+2}\).
The resolvent products terminate because \(v^{j+1}E_j=F_jv^{j+1}=0\), and for \(i<j\) one has \(P_1v^i E_j=v^iE_j,\ F_jv^i Q_1=F_jv^i\).
The degree \(j\) terms survive since \(P_{j+1}E_j=F_jQ_{j+1}=0\).
Passing to the orthogonal projections onto the images of \(E_j\) and \(F_j^*\) preserves the section rank, since the latter projection has kernel \(\ker F_j\).
This works also for \(j=0\).
The resulting infinitely many positive second differences contradict finiteness of detection, excluding every rational solution of (3b) for every rational solution of (3a).
Diagonal replication multiplies the summed ranks by the size.

For an actual finitely generated torsion-free group, a nonstabilizing input and the stated uniform bound would instead supply a rational all-order pair.
C2098 (4) would then exclude the rational kernel projection on a suitable product.
The projection belongs to the matrix ring over the star-regular closure, so C131 v1 gives both fractions and the commutator equation for the same entry outside the division closure.
This last implication remains conditional.

### Sources and limits of the review

I checked the direct source identifications and found no unresolved source issue for these uses.
I compared Bergman's [Lemma 1](../../literature/pdf/Ber18--author-final.pdf#page=2) and [Lemma 2 and Definition 3](../../literature/pdf/Ber18--author-final.pdf#page=5) with (1), and the [revised Nielsen–Šter Theorem 4.8 and (4.9)](../../literature/pdf/NS18--author.pdf#page=14) with the finite-order comparison.
The latter gives the indicated finite families of relations, with (2) proved locally in C2109.
I also checked the cited [JZ19 regularity statements](../literature/JZ19/Yin_U001.md#regular-closure-definitions), [dominion and epimorphism criteria](../literature/JZ19/Yin_U001.md#epic-rank-linearization) and [JZLA20 Proposition 6.5](../../literature/pdf/JZLA20--arxiv-v4.pdf#page=31) against their source texts.
For C7 I checked [BBL21, arXiv v2, Theorems 3.2 and 3.5](../../literature/pdf/BBL21--arxiv-v2.pdf#page=6) and the [trace calculation](../literature/BBL21/Yin_U001.md#trace-calculation-in-the-preprint).
The kernel of \((X_i-b_i)\beta_i^{-1/2}\) has the trace of \(\ker(X_i-b_i)\) by polar decomposition of \(\beta_i^{1/2}\pi_{\ker(X_i-b_i)}\).
Summing Theorem 3.2(iv) using (v) gives the trace identity despite the misprints in the intervening remark.
I accept the external theorems at the checked hypotheses without claiming a fresh audit of their complete proofs.

I checked the selected Claim decisions and their review bindings at the cited versions.
Both C131 decisions select self-reviews, and I independently checked the uses detailed above.
The other direct Claim dependencies select independent reviews covering the indicated original passages.
The changes to represented algebras and tracial coefficients are covered by this finding.
C149 supplies the earlier use of descending rank sublevels, and C2101 supplies the comparison \(\operatorname{rk}((th)^j)=\theta^j\) under its commuting independent translate hypotheses.
This comparison makes no existence assertion about every \(\theta\) in a regular group algebra.
The finding concerns only C2109 v1 and makes no Task completion decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Initial decision](../../claims/Yin_C_A2109_v1.md#decision-initial) | Fixed v1 proposal of 2026-12-27T17:50 UTC and the full set of inputs below. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2109_v1.md#statement) | All quantifiers, (1)–(2), uniform realizations, both linear systems, prescribed ranks, representation, trace restrictions, all allowed products and monomial tests. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2109_v1.md#argument) | Whole proof through (9), all changes of coefficient algebra and trace, and the final conditional implication for regular groups. |
| [Finding](#finding) | [Ber18](../literature/Ber18/Yin_U001.md#ber18-u001) | Strong inner inverse definition and equivalent monoid relations. |
| [Finding](#finding) | [JZ19](../literature/JZ19/Yin_U001.md#regular-closure-definitions) | Matrix regularity, support projections, relative inverses and star-regular closure. |
| [Finding](#finding) | [C977](../../claims/Yin_C_A0977_v1.md#decision-reviewed-internal-free-ranks) | Completeness and continuity in rank on affiliated matrices. |
| [Finding](#finding) | [C131 v2](../../claims/Yin_C_A0131_v2.md#decision-division-closure-criterion) | Realization, scalar Gram inversion and construction of the simultaneous fraction witnesses on the trace Hilbert space. |
| [Finding](#finding) | [C128](../../claims/Yin_C_A0128_v1.md#decision-rank-strata-at-fixed-support) | Zariski closed sublevels for bounded polynomial matrices on the full parameter space. |
| [Finding](#finding) | [C778](../../claims/Yin_C_A0778_v1.md#decision-reviewed-central-comparison) | Central polynomial domains, common multiples on both sides and Laurent expansions of fractions. |
| [Finding](#finding) | [C132](../../claims/Yin_C_A0132_v1.md#decision-maximal-fiber) | Fiberwise affiliated operations and the kernel and cokernel test for units, with the local separable reduction. |
| [Finding](#finding) | [JZLA20](../literature/JZLA20/Yin_U001.md#atiyah-proof) | Proposition 6.5 for the locally indicable quotients at the two vertices and in the test groups. |
| [Finding](#finding) | [C126](../../claims/Yin_C_A0126_v1.md#decision-nonregular-half-kernel) | Cayley expansion by syllable pattern, adapted to the seven unshifted letters. |
| [Finding](#finding) | [C12 v2](../../claims/Yin_C_A0012_v2.md#decision-reviewed-generic-rank) | Integrated maximal rank for the Cayley border and the finite central windows. |
| [Finding](#finding) | [C1299](../../claims/Yin_C_A1299_v1.md#decision-reviewed-simultaneous-inclusions) | Normal trace-preserving inclusions and tracial free product construction. |
| [Finding](#finding) | [C1330](../../claims/Yin_C_A1330_v1.md#decision-reviewed-faithful-algebras) | Free product linearization, rank comparison and faithful algebraic tensor decomposition. |
| [Finding](#finding) | [C142](../../claims/Yin_C_A0142_v1.md#decision-free-amalgam-atoms) | Expected support, Gram projection and recovery through graph coordinates. |
| [Finding](#finding) | [C119](../../claims/Yin_C_A0119_v1.md#decision-coamenable-cyclic-edge) | Compression dimensions and localization of solutions, checked with arbitrary tracial first factor. |
| [Finding](#finding) | [C7 v13](../../claims/Yin_C_A0007_v13.md#decision-vertex-graph-ranks) | Free projection identity, spectral cut for full expected support and maximization in (8). |
| [Finding](#finding) | [C131 v1](../../claims/Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Balancing, regular dominion, unrestricted criterion and the same-entry implication in the regular representation. |
| [Finding](#finding) | [C1974](../../claims/Yin_C_A1974_v1.md#decision-reviewed-repeated-kernels) | Two surviving free letters and simultaneous change of marking. |
| [Finding](#finding) | [C1331](../../claims/Yin_C_A1331_v1.md#decision-reviewed-prescribed-subgroups) | Finite coset graphs and the uniform bound on runs for the listed subgroups. |
| [Finding](#finding) | [C2090](../../claims/Yin_C_A2090_v1.md#decision-reviewed-universal-deletion) | Independent central extensions, shift, commutators and common quotient. |
| [Finding](#finding) | [C2098](../../claims/Yin_C_A2098_v1.md#decision-reviewed-monomial-sections) | Monomial sections, both kinds of center, triangular elimination, remainder comparison, all-order pair and conditional regular-group consequence. |
| [Finding](#finding) | [C143](../../claims/Yin_C_A0143_v1.md#decision-analytic-laurent-specialization) | Countable exceptional set for the affiliated resolvent pivot. |
| [Finding](#finding) | [NS18](../literature/NS18/Yin_U001.md#ns18-u001) | Comparison with the revised finite power relations only. |
| [Finding](#finding) | [C149](../../claims/Yin_C_A0149_v1.md#vanishing-order-and-the-rank-of-a-bordered-matrix) | Precedent for using stabilization of closed rank conditions independently of the pivot domain. |
| [Finding](#finding) | [C2101](../../claims/Yin_C_A2101_v1.md#a-sequence-of-rank-residues-on-the-product) | Comparison with the Bernoulli power ranks and the differing product outcome at the hypotheses of (2). |

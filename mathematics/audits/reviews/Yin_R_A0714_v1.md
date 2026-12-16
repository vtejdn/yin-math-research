---
author: Yin
---

# Independent review of the positive integral tests in C762 v1

## Finding

At 2026-12-16T07:39 UTC I independently reviewed for Yin the [complete C762 v1 proposal](../../claims/Yin_C_A0762_v1.md#decision-initial) at Git blob `9669917ac89c0a3d1eb4879864edff9ad415da37`.
I worked in a separate agent context and took no part in development or repair.
I formed and reported my initial findings from the fixed proposal, the relevant portions of [A0006 v2](../../tasks/Yin_T_A0006_v2.md#upgraded-lower-bound-questions) and [A0008 v2](../../tasks/Yin_T_A0008_v2.md#original-question), the rules, the necessary mathematical inputs and the Lück–Reich statement.
I then compared the independent findings on those inputs and completed the source checks.
I received no development dialogue, drafts, defenses or prior verdict on this proposal.

**The proof establishes (1), (2) and the simultaneous approximation with all the stated quantifiers.**
The group \(P\) is fixed before \(m,N,r,\delta\), and the same is true of \(J\).
The trace is summed over matrix diagonals before dividing by \(t\).
Each test is boundedly invertible in the regular representation, so the omitted-zero convention has no further effect.

### Dimensions, primes and the real approximation

The construction in C757 includes every prime and every exponent past its threshold.
The central quotient identifying the \(z_i\) is injective on each factor, and both HNN embeddings keep that generator of infinite order.
For \(d=200\) and fixed \(a=2m+4\), \(p>\sqrt N\) puts \(q=p^a\) beyond the required threshold uniformly for large \(N\).
The grid has \(s\ge q/(8d)\) and \(2d(s-1)<q-1\).
In the product of the two arrays, subtraction of the line constant leaves one marked correction per row in distinct columns.
The inverse of the omitted face word conjugated by the inverse row letter is \(z\).
Right multiplication of the surviving entry \((z-1)X\) by \(-X^{-1}\) therefore gives \(1-z\) on every diagonal.
Multiplication matrices multiply both outer and inner sizes by \(a\), with at most one group label in each resulting entry.
This gives \(b_p/n_p\le(8d)^d p^{-a}\).

The middle binomial coefficient has logarithm at least \(N\log 2-\log(N+1)\).
The factorial valuation difference is at most one per prime power, so the primes at most \(\sqrt N\) cost at most \(\sqrt N\log N\), and the larger primes occur at most once.
The interval is nonempty before and after the exclusion, since removing divisors of \(R\) costs at most \(\log R\).
Thus the maximum \(t\) before exclusion is defined, bounded by \(aN^{(d+1)a}\) and independent of the modulus and the spectral lower bound.
Matching truncations of the repeated diagonal products retain the full \(t\)-square identity factor.
The ceiling costs at most a factor two, giving
\[
  w/t\le 2(8d)^d N^{1-a/2}=2(8d)^d N^{-m-1}.
\]
Even after a second loss of \(\log R\) in \(\log(Q/R)\), the linear coefficient is at least \(\log 2-1/4>1/3\) before the sublinear terms.

When \(h\ge1\) the identity gives excess at most \(4N^{-m}\), including \(\delta=1\).
Otherwise the paired rounding errors cost at most \(LR\) off the constant and at most \(LR\) at the constant.
The correction fixes \(Y(1)=Q\) and gives \(Y\equiv Q\bmod R\).
Uniformly down to \(\sqrt\delta=e^{-N/4}\), the relative error is at most \(2Le^{-N/12}=o_m(N^{-m})\).
This preserves (4) and symmetry.
The spectral measure of \(z\) is Haar probability measure because the trace vanishes on each nonconstant monomial.
Outside the indicated arc the extra cosine term divided by \(\sqrt\delta\) is bounded by \(e^{-N^2/4+N/4}\).
The arc has normalized length \(N^{-m-1}/\pi\) and excess at most \(\log4+N/2\).
This gives (5) with no loss at either endpoint.

### Integral lifting and spectral comparison

Modulo each retained prime the polynomial \(z^LY\) vanishes at one, so division by \(1-z\) and shifting back give the asserted support bound.
The multiplier on the first factor makes \((Q/p)U_pV_p\equiv YI_t\bmod p\).
The other blocks vanish after multiplication by \(Q\) and reduction at \(p\).
Square-freeness therefore makes \(W\) integral coefficientwise.
The choice of lifts is possible by coprimality and gives \(QW\equiv QI_t\bmod R\), so \(W\equiv I_t\bmod R\), also vacuously for \(R=1\).

The numbers of entries are polynomial in \(N\), with at most \(2L+1\) labels per lifted first-factor entry and one per second-factor entry.
The bounds \(Rp,p\) on coefficients and the summed norm bound for \(Y/Q\) control \(W\) independently of the size of \(Q\).
Since \(c\le N^m\|U\Delta\|_{\ell^1}^2+R\), multiplication and adjoints give the stated polynomial cost and the congruence for \(K\).
Weighted Cauchy–Schwarz applied to \(fx=Wx+U\Delta Vx\) bounds \(\|fx\|^2\) by \((1+N^{-m})\langle Kx,x\rangle\).
The lower bound in (4) squared supplies a factor \((1+N^{-m})^2\delta\), sufficient for \(K\ge\delta I_t\).

The difference \(W-fI_t\) factors through \(w\) coordinates.
Its adjoint has the same rank by polar decomposition, and \(V^*V\) also has rank at most \(w\).
Expansion gives the \(3w\) bound.
Restricting the difference of the two positive operators to the first upper spectral subspace loses at most \(3w\) in dimension on passage to its kernel.
There a nonzero vector has quadratic form strictly above the threshold times its squared norm for both operators.
Projection onto the second upper space is injective there, so polar decomposition gives the trace inequality even without closed range.
Reversing the roles and integrating uses \(\log x-\log\delta=\int_\delta^B \mathbf 1_{\{u<x\}}\,du/u\) on the common spectral interval.
Here \(f^2\le4\) and \(\log(B/\delta)=O_m(N)\).
This proves (6) after division by \(t\), with the lower sign in (1) supplied by positivity.

### Scalar tests and the two moduli

The product law in \(B_v\) adds the cross term \(cy'\) to the first coordinate.
Thus the squares and commutators are central of order at most two.
The character pairing is nondegenerate since multiplication by a nonzero parameter is onto and \(\lambda\ne0\).
Translation by a point of sign minus one kills each nontrivial character sum over every field used for the matrix units.
Conjugation by \(u_i\) shifts \(\beta\) by \(\alpha i\), freely and transitively at fixed \(\alpha\ne0\).
Consequently two matrix units multiply to zero unless the systems and inner indices match.
Over the rationals the adjoint reverses the indices and each diagonal unit has trace \(b^{-2}\).
By cyclicity, off-diagonal matrix units have trace zero.
The product trace on the image is therefore the normalized matrix trace with group trace times \((b-1)t\lfloor b/t\rfloor/b^2\).

The choice \(tN^{m+1}\le b<2tN^{m+1}\) gives \(\log b=O_m(\log N)\) before the lifting modulus is chosen.
Thus \(R=rb^2\le e^{N/8}\) eventually, including \(r\) even.
The congruence modulo \(R\) clears the denominators \(b^2\) and leaves divisibility by \(r\) in \(\Phi(K-I_t)\).
The copies have coefficient norm cost at most \(b^2\|K-I_t\|_{\ell^1}\) in total.
The complement carries the identity and loses at most \((b^{-1}+t/b)N/2\le N^{-m}\) in the excess.
This proves (1) for the scalar with a common enlarged constant \(C_m\).
Right cosets preserve the regular action in copies and the trace at the identity, and inclusion preserves the coefficient norm.
Choosing the lower endpoint gives (2) for every polynomially bounded \(r\) eventually.
For \(r=2\) we have \(-\mathcal P_J(y)=N/2+O_m(N^{-m})\) while the logarithm of one plus the coefficient norm is \(O_m(\log N)\).

### One overgroup for every field and power

The finite stages of \(L_0^j\) have form \(P^j\times B'\), allowing repeated finite factors.
The regular representation of \(B'\) is faithful on its group algebra by the identity column, in every characteristic.
It embeds the stage ring in matrices over \(F[P^j]\).
A proposed inverse pair and its reverse defect are supported in one stage, which proves stable finiteness at all sizes.

In odd characteristic the \(b-1\) nontrivial systems contribute \((b-1)b^2\) linearly independent matrix units.
Each of the \(b\) central projections at \(\alpha=0\) cuts out a copy of the additive group algebra, since the products with distinct \(u_i\) have disjoint support and obey the additive law.
Its \(b\) binary characters split it over the original field.
The dimensions sum to \(b^3\), and tensoring the decompositions gives split matrix factors for \(F[B']\).
It is Noetherian by finite dimension, and the matrix units decompose arbitrary modules into direct sums of projective columns or rows.

In characteristic two the trivial group starts the induction.
For each nontrivial finite 2-group a central involution gives a square-zero kernel ideal generated by \(u-1\).
If the quotient augmentation ideal has zero \(n\)-th power then the original has zero \(2n\)-th power.
The augmentation has its scalar section, also after adjoining central Laurent variables.
The conjugating matrix of C757 is the identity modulo a nilpotent ideal, so reduction is injective on the corresponding \(K_0\).
The natural Laurent summands of C747 give the same injectivity in every negative degree.
This proves (8) integrally using regular-ring vanishing in the split case and for the field.

Now \(P^j\in\mathcal C\), and \(F[B']\) is a unital \(F\)-algebra commuting with that group.
C747(ii) applies with \(\Lambda=\mathbb Q\) for each field of positive characteristic.
A negative class descends by representing its Laurent image by finitely many idempotents and applying the natural retraction at their common stage.
This proves C750(1) on every power of \(L_0\).
The finite multiplication tables and the cross commutations are enumerable, so the recursive case of C750 supplies one two-generated finitely presented overgroup for all these fields.
For characteristic zero the finitely generated field of a putative defect embeds in \(\mathbb C\).
A left-invertible matrix there has closed range and a polar isometry with initial and final projections of equal finite trace, hence full range.

The projection of a finite subgroup to \(P^j\) is trivial, and finite support confines it to a finite product of the \(B_v\).
In C750(6) a finite subgroup maps trivially to the quotient with successive free quotients.
It is therefore still in a restricted product of input groups.
At the second HNN step it lies in the kernel over the torsion-free quotient and fixes a vertex by the center of the finite orbit hull on the tree without inversions.
The kernel vertex stabilizers are conjugates of the preceding group.
Both cyclic shifts in the finite presentation construction of C745 have infinite order in the corresponding quotients.
Finite subgroups lie in the bases, so taking these extensions, subgroups and finite products keeps the exponent and class bounds and the 2-group condition.
The embedded \(B_v\) force unbounded orders.

### Simultaneous limits and scope

For \(x\ge\delta>0\) with \(\delta\le1\), the difference \(x/\delta-(1+x-\delta)\) equals \((x-\delta)(1-\delta)/\delta\).
Also \((1+\delta)x/\delta-(1+x)=x/\delta-1\ge0\).
The two trace estimates follow in the functional calculus of the single positive scalar.
For any fixed modulus the allowed interval eventually contains each fixed positive target up to one, and the lower endpoint gives the approximation to zero with residue one.

For bounded operators the intersection of the two lower singular subspaces at \(s/2\) bounds the tail of the sum at \(s\) by the sum of the two tails.
Integration against \(ds/(1+s)\) gives the factor two in C761.
Left and right group translations preserve \(\ell\), integer multiplication costs at most the absolute multiplier, and \(\ell\le\|\cdot\|_2\) by the probability trace.
Subtracting the approximation to zero yields zero residues, and integer multiples and finite translated sums give arbitrary rational group polynomials.
A fixed integral residue representative times the approximation to zero restores its residue at arbitrarily small cost.
At stage \(i\) only a finite union of labels occurs in the prescribed prime-power reductions.
The coefficientwise congruences are compatible and eventually imply each fixed precision at each prime.
Real Fourier coefficients allow rational approximation of \(T\delta_1\) in Hilbert norm.
The two errors below \(1/i\) give total error below \(4/i\), with no uniform bound required on the intermediate finite sums.

The examples separate \(\mathrm{SF}_+^\infty\) from \(D\) and exclude the stated logarithmic lower bound on \(J\).
They leave individual determinant-class failure, bounded-cost divergence and \(\mathrm{EF}^\infty\) for these groups undecided.
Simultaneous density gives no test of exact zeros for a fixed rational expression.
This review makes no Task completion assessment.

### Reused evidence and source completeness

I checked the relationships and applicable bindings of [R420](Yin_R_A0420_v1.md#scalar-determinant-loss), [R649](Yin_R_A0649_v1.md#finding), [R696](Yin_R_A0696_v1.md#finding), [R697](Yin_R_A0697_v1.md#finding), [R698](Yin_R_A0698_v1.md#finding), [R701](Yin_R_A0701_v1.md#finding), [R704](Yin_R_A0704_v1.md#finding), [R706](Yin_R_A0706_v1.md#finding), [R707](Yin_R_A0707_v1.md#finding), [R708](Yin_R_A0708_v1.md#finding), [R709](Yin_R_A0709_v1.md#finding) and [R713](Yin_R_A0713_v1.md#finding).
Restoring the initial selectors and omitting later decisions in memory reproduced the recorded proposal blobs of C478, C698, C745, C747, C750, C753–C757 and C761.
I checked the tree argument of C746 directly on blob `ffc299568786a642e23042bd977fc63285b6c714`, also inspected in R701.
I reuse independent coverage only for the unchanged inputs at the scopes below, including the field construction and characteristic-zero attribution in R704 and R707.
C698 supplies a comparison, and the binary matrix units of C478 and the positive comparison of C761 are precedents for the calculations checked here.

I checked [Lück and Reich, Handbook, §2.2.1, pp. 708–709](../../literature/pdf/LR05.pdf#page=6).
The vanishing for the regular coefficient ring itself is stated immediately after Conjecture 1 and needs no conjecture on a group ring.
I accept it at statement and applicability level for the rings above.
For attribution I checked [Webb, author's text of 23 February 2016, Proposition 6.3.3(3), p. 92](../../literature/pdf/Web16--author.pdf#page=99) for augmentation nilpotence and [Hungerford, II, Theorem 5.2 and Corollary 5.4, pp. 93–94](../../literature/pdf/Hun74.pdf#page=119) for the central involution.
[Webb, Theorem 1.2.1, p. 6](../../literature/pdf/Web16--author.pdf#page=13) and [Corollary 2.1.5(1), p. 17](../../literature/pdf/Web16--author.pdf#page=24) give semisimplicity when the group order is invertible.
The explicit split factors over every odd-characteristic field follow here from the binary characters.
I also checked [Stacks Project, Commutative Algebra, version ed88ff78, Lemma 15.4(1), p. 30](../../literature/pdf/The26b--algebra-20261002.pdf#page=30) for the pairwise comaximal ideals of \(\mathbb Z\) at each finite stage.
I found no unresolved substantive source or mathematical dependency within this scope.
I did not re-audit the general external proofs or assess priority.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Proposal](../../claims/Yin_C_A0762_v1.md#decision-initial) | Complete initial statement, arguments, qualifications and declared inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0762_v1.md#statement) | Fixed groups, all fields and powers, all parameters in (1), the polynomial cost and (2). |
| [Finding](#finding) | [Sizes](../../claims/Yin_C_A0762_v1.md#rectangular-factorizations-with-controlled-sizes) | Uniform grid, label bounds, common size, prime exclusion and (3). |
| [Finding](#finding) | [Rounding](../../claims/Yin_C_A0762_v1.md#approximating-a-small-positive-scalar-away-from-the-trivial-character) | Endpoint cases, both moduli, Haar integral and (4)–(5). |
| [Finding](#finding) | [Integral comparison](../../claims/Yin_C_A0762_v1.md#integral-matrices-and-the-logarithmic-comparison) | Lifts, congruences, summed coefficient norm, positivity and (6). |
| [Finding](#finding) | [Matrix units](../../claims/Yin_C_A0762_v1.md#matrix-units-from-groups-of-exponent-four) | Characters, all corners, trace, enlarged modulus, (7) and scalar tests. |
| [Finding](#finding) | [Embedding](../../claims/Yin_C_A0762_v1.md#a-single-finite-presentation-and-all-the-stable-finiteness-tests) | All stages, (8), all characteristics and powers, finite presentation and finite subgroups. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_A0762_v1.md#simultaneous-limits) | Statement and argument for all prescribed completed coefficients and bounded real Fourier targets. |
| [Finding](#finding) | [C757](../../claims/Yin_C_A0757_v1.md#statement) | One torsion-free diffuse group with a central infinite cyclic subgroup, class membership and stable finiteness on powers. |
| [Finding](#finding) | [C757 factors](../../claims/Yin_C_A0757_v1.md#the-common-center-before-embedding) | All admissible prime and exponent pairs in one quotient. |
| [Finding](#finding) | [C757 embeddings](../../claims/Yin_C_A0757_v1.md#keeping-the-center-through-both-hnn-extensions) | Centrality and order retained through both embeddings. |
| [Finding](#finding) | [C753](../../claims/Yin_C_A0753_v1.md#the-group-and-the-rectangular-factorization) | Individual labels and signed column operations in (9). |
| [Finding](#finding) | [C754](../../claims/Yin_C_A0754_v1.md#the-matrix-tests-for-any-such-system-of-lines) | Grid, restricted scalars and all three dimensions. |
| [Finding](#finding) | [C755](../../claims/Yin_C_A0755_v1.md#a-regular-incidence-system-of-large-girth) | Admissible parameters, grid size and width ratio. |
| [Finding](#finding) | [C756](../../claims/Yin_C_A0756_v1.md#one-central-generator-for-all-the-faces) | Infinite order, signs and common diagonal element. |
| [Finding](#finding) | [C478](../../claims/Yin_C_A0478_v1.md#one-involution-for-all-primes) | Binomial estimate with small primes removed. |
| [Finding](#finding) | [C478 characters](../../claims/Yin_C_A0478_v1.md#a-scalar-with-a-polynomial-coefficient-bound) | Binary orbit and matrix unit precedent. |
| [Finding](#finding) | [C761](../../claims/Yin_C_A0761_v1.md#simultaneous-approximation-by-integral-scalars) | Sum, translation, integer and Hilbert norm estimates and diagonal sequence. |
| [Finding](#finding) | [C761 comparison](../../claims/Yin_C_A0761_v1.md#the-positive-matrix-and-the-logarithmic-comparison) | Rank and positive trace comparison as precedent. |
| [Finding](#finding) | [C698](../../claims/Yin_C_A0698_v1.md#cost-of-a-single-approximation-in-rank) | Spectral subspace comparison only. |
| [Finding](#finding) | [C750](../../claims/Yin_C_A0750_v1.md#statement) | Embedding assertion with the rational negative-group hypothesis. |
| [Finding](#finding) | [C750 first step](../../claims/Yin_C_A0750_v1.md#the-first-quotient-and-its-presentation) | Restricted product kernel and quotient in (6). |
| [Finding](#finding) | [C750 second step](../../claims/Yin_C_A0750_v1.md#the-second-extension-and-the-simultaneous-tests) | Recursive case, HNN group, periodic shifts and all-power transfer. |
| [Finding](#finding) | [C747](../../claims/Yin_C_A0747_v1.md#statement) | Class closure and part (ii) for the finite-stage coefficient algebras. |
| [Finding](#finding) | [C747 descent](../../claims/Yin_C_A0747_v1.md#closure-of-the-relative-theorem) | Natural Laurent summands and finite descent after rationalization. |
| [Finding](#finding) | [C757 reduction](../../claims/Yin_C_A0757_v1.md#the-projective-class-groups) | Split nilpotent ideal, conjugation and injectivity in negative degrees. |
| [Finding](#finding) | [C755 fields](../../claims/Yin_C_A0755_v1.md#simultaneous-tests) | Characteristic-zero field and polar isometry argument. |
| [Finding](#finding) | [C746](../../claims/Yin_C_A0746_v1.md#the-hnn-extension-and-its-kernel) | Finite subgroups in kernel vertex stabilizers. |
| [Finding](#finding) | [C745 shifts](../../claims/Yin_C_A0745_v1.md#a-finite-cyclic-action-and-two-commutators) | Infinite cyclic acting group. |
| [Finding](#finding) | [C745 presentation](../../claims/Yin_C_A0745_v1.md#finite-presentation) | Finite products, subgroups and the final shift. |
| [Finding](#finding) | [LR05](../../literature/pdf/LR05.pdf#page=6) | Regularity and negative vanishing on pp. 708–709. |
| [Finding](#finding) | [Web16](../../literature/pdf/Web16--author.pdf#page=99) | Proposition 6.3.3(3) for finite 2-groups in characteristic two. |
| [Finding](#finding) | [Hun74](../../literature/pdf/Hun74.pdf#page=119) | II.5.2 and II.5.4 applied to finite 2-groups and their centers. |
| [Finding](#finding) | [The26b](../../literature/pdf/The26b--algebra-20261002.pdf#page=30) | Lemma 15.4(1) for the integer congruences. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#upgraded-lower-bound-questions) | Trace, omitted zero, coefficient norm and lower-bound scope only. |
| [Finding](#finding) | [A0008 v2](../../tasks/Yin_T_A0008_v2.md#original-question) | Completed rings, determinant, stable finiteness and evaluation scope only. |

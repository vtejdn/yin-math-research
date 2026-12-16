---
author: Yin
---

# Independent review of the counterexample in branch (2) of A0008

## Finding

At 2026-12-16T05:46 UTC I independently reviewed for Yin the entire [C753 v1 proposal](../../claims/Yin_C_A0753_v1.md#decision-initial) at Git blob `e66cda45cae6bcefb4f7803abb45f166abbc097c` against [A0008 v2](../../tasks/Yin_T_A0008_v2.md#contract) at Git blob `4941a252699d38b77bb4cdcef6cce6cad80a0da7`.
I worked in a separate agent context and took no part in development.
I formed my first findings from the fixed proposal, the relevant contract, the applicable rules and the necessary mathematical and source inputs before consulting the earlier independent reviews of the supporting arguments.
I received no proposer discussion, working drafts, author defenses or prior verdict on this proposal.

The proof establishes the full statement of C753 v1 and meets the counterexample alternative of [branch (2)](../../tasks/Yin_T_A0008_v2.md#completion-criteria).
For any prescribed prime \(p\) the construction gives one finitely generated discrete group \(W\) with \(\mathrm{SF}_+^\infty(W)\), an integral square matrix with finite strictly negative logarithm, and failure of the inverse requirement of \(\mathrm{EF}_p(W)\).
Thus \(D(W)\) and \(D^\infty(W)\) both fail, as does \(\mathrm{EF}^\infty(W)\).
The group may depend on \(p\), whereas its stable finiteness tests range over all primes, matrix sizes and finite positive powers.
I found no unresolved mathematical dependency in this scope.

### From finite lines to the integral module

With \(q\ge4096\) we have \(\lfloor q/6\rfloor\ge q/7\) and \(n/m\ge q/343>8\).
The first component of \(d_t\) is one, so equality of directions forces equality of \(t\), and on each line a prescribed first coordinate picks out exactly one point.
Thus the marked lines are distinct, including those of slope zero.
The interpolation denominators are nonzero and the values on the grid are the required coordinate vectors.
Each product \(f_b f_{b'}\) restricts to a polynomial of degree at most \(6(s-1)<q-1\) on every line.
The constant sums to zero, and the root bound for \(X^j-1\) gives the scaling in (4) for \(0<j<q-1\).

The entries of \(N_r\) are \(-r,1,-r^2,r\) in row order.
The coefficient substitutions defining \(A_u,B_v\) work also in characteristic two.
Since \(v_u w_u=0\), the nonconstant terms of (5) square to zero.
Both cross terms in (6) vanish, one by \(N_u^2=0\) and the other by \(N_v^2=0\).
The common factor is on the left, so it cancels in \(L^{-1}R\).
Every label is congruent to the identity modulo \(T\).
In reduction modulo \(T^r\) the successive coefficients at levels \(1,\ldots,r-1\) give additive matrix subquotients of characteristic \(p\), and a sufficiently large \(r\) distinguishes any two different polynomial matrices.

In (7) the formal indices distinguish the edges even when some matrix labels coincide.
At a maximal label \(g\) of degree \(j\) and an occupied point \(z\), the \(L,R\) coefficients are precisely the row sums and the negatives of the column sums.
If they vanish, an occupied column forces two occupied rows and each such row has two distinct occupied columns.
These statements use only addition in the coefficient group, including modulo composite integers.
Two distinct \(w_v\)'s span \(k^2\), so the occupied tensors span \(k^4\).
The leading matrix \(H\ne0\) of \(g\) therefore detects an occupied tensor, giving \(H(N_u\otimes N_v)\ne0\) by the nonzero row \(v_u\otimes v_v\).

For this pair the symbol \(e^X_{i,u}\) fixes \(u\) and the line fixes \(v-u\), hence \(v\).
At the same point the output label determines \(g\) uniquely.
At any other point on the line, (6) forces the input label to have coefficient \(-c'H(N_u\otimes N_v)\ne0\) at degree \(j+1\).
This excludes every competing term.
The surviving coefficient is the original nonzero coefficient, with no scalar multiplication by a field entry.
Since \(g=(gL_{z,u})L_{z,u}^{-1}\), its output degree is at least \(j-1\).
This proves (8) over all the stated rings, including the case \(j=0\).

The omitted free summand maps injectively into \(M\), since a relation there would give a kernel element for (7) on the full module.
Reducing \(b x=\partial c\) modulo \(b\) forces \(c\in b F_0\), and cancellation in the free abelian edge group proves torsion-freeness.
More generally, in the saturation calculation the reduced boundary is supported through degree \(e\).
The reduced chain is zero or supported through degree \(e+1\) by (8).
Removing the divisible higher terms as in the proof leaves \(b(x-\partial c_1)\) supported through \(e+2\), hence the same bound on \(x-\partial c_1\).
There are finitely many labels of bounded degree and finitely many symbols.
Thus \(P_e\) is a subgroup of a finitely generated torsion-free abelian group and is itself finitely generated and free.
The quotient \(P_{e+1}/P_e\) is finitely generated, and saturation makes it torsion-free.
Splitting these inclusions successively gives a basis of the union since every representative has finite support.

For the word problem the integral bound \(e+1\) is necessary for any preimage of a nonzero edge sum of degree \(e\).
The finite enlarged system over all invertible polynomial matrices through that bound includes every output label, with zeros prescribed off the target support.
Right multiplication by a label in \(B\) stays in the same \(gB\), so the equations split over these cosets.
Restriction to \(B\) preserves the target without requiring an algorithm for subgroup membership.
The unit determinant test over \(k[T]\) means a nonzero constant determinant, and integer diagonalization decides the system by divisibility and zero-row tests.
The module generators and the matrix generators generate \(G\) by conjugation, and evaluation of a word uses just polynomial products and this edge test.
Translating the lamp at the identity generates all the lamps, and the word problem in \(G\) suffices to collect the finitely many sites in a word in \(W\).

### The factorization and stable finiteness

In the semidirect product, \(L X=R\) makes the additive part of \(\lambda\xi\rho^{-1}\) exactly \(\bar e^L+L\bar e^X-\bar e^R\).
At an omission the element \(h_{b,u}\) equals the corresponding omitted boundary multiplied in \(M\) by \(-L_{b,u}^{-1}\).
These are separate unit multiples of free module generators, hence linearly independent over the integers.
For fixed \(u,v\) in the product \(DJ\), subtracting the constant \(\xi_{i,u}\) on each whole line costs zero by (4).
The grid weights leave only \(b=b'=c\) at an omission, with \(v=u+b_0\).
Translation of \(u\) by \(b_0\) permutes each block of columns.
The surviving entry is \((h_{b,u}-1)\xi_{i_b,u}\), so right multiplication after the permutation gives (1) with width \(m\).

For finite \(D\) the action of \(R[D]\) by left multiplication on the free right \(R\)-module is faithful because the image of the identity vector recovers the element.
Stable finiteness therefore passes from \(R\) to such rings, and separation of the support of a reverse defect in a finite quotient gives it for \(R[B^j]\).
For the kernel of \(R[G^j]\to R[B^j]\), conjugation preserves the augmentation ideal \(I\) of \(R[M^j]\).
Its extended ideal has \(r\)-th power equal to the direct sum of \(I^r\) over coset representatives.
The formal expansion is injective on each finite Laurent sum by a monomial shift and inverse polynomial translation, also for noncommutative \(R\) because the variables are central.
Each product of \(r\) augmentation terms has no degree below \(r\).
The idempotent defect therefore vanishes entrywise in every matrix size.

For the regular lamp representation the coefficient from the second factor at column \(x\) uses \((hx)^{-1}\), as follows by transporting both configurations by \((ghx)^{-1}\).
The lamp labels commute with coefficients in \(R'\).
Column \(1\) distinguishes the different \(g\)'s, and taking all translated sites involved there prevents any identification within a coefficient.
A fixed configuration of support \(F\) changes the lamp-free matrix only in rows \(F S_0^{-1}\), with finitely many columns in each.
Both normalized matrices in the proposal become the identity after erasing lamps, so their representations equal the identity off a common finite block.
Their product is the identity by \(A_1A_2=I_d\) and \(A_2^0 A_1^0=I_d\).
Stable finiteness of \(R'[K]\) follows from that of the unital subring \(R'\) of \(R'[G]\) and finiteness of \(K\).
The reverse identity on the block yields \(\Phi(A_2 A_1)=I_d\), and separation completes the argument.
At each replacement of one factor the previous group ring is \(R'[G]\) with all other factors in \(R'\).
This verifies the induction at the same arbitrary power \(j\), without any restriction on the characteristic.

### Both tests on the same group

Restriction of scalars is multiplicative and sends prime-field entries to scalar blocks.
Hence \(U_0V_0-Y\) is divisible by \(p\) coefficientwise.
Multiplying (10) on the left by the lower shear with entry \(-U_0/p\) and on the right by the upper shear with entry \(-V_0/p\) gives \(\operatorname{diag}(p I_{am},-Y/p)\).
The order of the product is essential.

In either group the canonical trace of \(h_i^r\) vanishes for every nonzero integer \(r\).
Consequently the spectral measure of \(h_i\) is Haar probability on the circle, without an atom at one.
Faithfulness of the trace and normality give injectivity and dense range for \(1-h_i\).
The integral is finite by linear vanishing at the endpoint, and the double-angle calculation gives zero after including the factor two in the chord length.
All diagonal operators and shears are thus injective with dense range.
Conjugation by \(\delta_g\mapsto\delta_{g^{-1}}\) converts left multiplication into right multiplication by the inverse label, preserves composition and fixes the trace vector.
The triangular formula applies also to the lower shear by exchanging the two summands.
Both shears have logarithm zero, so the summed matrix trace gives \(am\log p-an\log p\) in both groups.
In particular the very same \(A\) lies in \(M_{a(m+n)}(\mathbb ZW)\), with no kernel contribution.

In \(W\), conjugating \(t\) by \(h_i\) moves it to the distinct site \(h_i\), giving the ratio \(y_i\) of order \(l\).
The two terms of \(D_0t-tD_0\) factor through \(m\) columns each.
The left and right multipliers in the proposal give exactly \(1-y_i\) on the diagonal.
Since \(p\nmid l\), evaluation at one proves the asserted divisibility by \(1-X\).
Multiplying on the right by the diagonal of the quotients preserves the width \(2m\).
After restriction of scalars the correction \(cN_i\) restores the identity modulo \(p\).
Each \(N_i/l\) is self-adjoint and idempotent with identity coefficient \(1/l\).
By polar decomposition the projection onto the closure of the range of \(U_1\) has trace at most \(2am\), so the same bound holds for \(U_1 V_1\).
The range of the sum is contained in the closure of the sum of the two ranges, whose trace is at most the sum of their traces by applying the same argument to the addition map.
Hence the rank is at most \(a(2m+n/l)<an\) since \(2m<n/4\) and \(l\ge2\).
The nonzero kernel projection is annihilated by \(S\), excluding even an affiliated left inverse.
This contradicts the first requirement of \(\mathrm{EF}_p(W)\) already at power one, irrespective of the rational zero comparison.

### Sources and limits

I checked Hungerford's *Algebra*, GTM 73, printed pages 73, 76, 281 and 339.
Theorem II.1.6 covers subgroups of finite rank free abelian groups, and II.2.1 gives freeness in the finitely generated torsion-free case.
Corollary V.5.9 ensures the search over monic polynomials terminates, since normalization by the leading coefficient preserves irreducibility.
Proposition VII.2.11 and its Euclidean-domain remark give the diagonal reduction for positive rank over the integers, with a zero matrix decided directly.
I checked Lück's arXiv:1901.00827v2, pages 21–24, including the trace, weak isomorphisms, Definition 14.14 and Theorem 14.18(1)–(2).
I use the spectral distribution on the nonnegative axis as in the cited source unit, with the atom at zero omitted from the logarithm.
I accept these external results at the stated interfaces without a full review of their original proofs.

For attribution I checked the OpenAI preprint of 23 September 2026, Lemma 2.2 and Proposition 2.3 on pages 5–6, and Mghirbi and Douglas, arXiv:2611.36189v1, (4.6)–(4.9) on pages 11–12.
The former deletes points from the ambient set and keeps full lines, while the latter removes a mark in a line sum.
The rank-two coset graphs in [Grave de Peralta and Valentiner-Branth, §4.3, p. 19](https://arxiv.org/pdf/2401.05197v3#page=19) supply a comparison only.
No geometric, group embedding or expansion theorem from these papers is required.

I checked the arrangements and bindings of [R557](Yin_R_A0557_v1.md#finding), [R406](Yin_R_A0406_v1.md#finding), [R695 v2](Yin_R_A0695_v2.md#finding), [R652](Yin_R_A0652_v1.md#finding) and [R690](Yin_R_A0690_v1.md#finding).
Reselecting the initial decision and omitting the later decision in memory reproduced the recorded proposal hashes for all five supporting Claims.
The overlapping checks concern grid interpolation, scalar restriction and elimination, separated powers, regular lamps and the cyclic averaging projection, respectively.
The earlier arguments do not certify the new labels, the omitted boundaries, the weakly invertible target in (10) or the new width bounds.
I checked these and the full assembly directly above.

Both groups have torsion since \(L_{d_t,u}\) is the identity plus a nonzero square-zero term in characteristic \(p\), hence has order \(p\).
The construction leaves the torsion-free restriction, \(\mathrm{EF}_p(G)\), the implication from \(\mathrm{EF}^\infty\) to \(D\) and hyperlinearity undecided.
This review makes no finding on branch (1) or completion of the full Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C753 v1 proposal](../../claims/Yin_C_A0753_v1.md#decision-initial) | Fixed proposal, declared arguments, dependencies and comparisons. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0753_v1.md#statement) | Both groups, all primes, ring and power quantifiers, effectiveness, (1)–(3) and scope. |
| [Finding](#finding) | [Lines and marks](../../claims/Yin_C_A0753_v1.md#a-finite-set-of-lines-and-marks) | All directions, grid, degrees, line sums and sizes. |
| [Finding](#finding) | [Labels](../../claims/Yin_C_A0753_v1.md#polynomial-matrices-on-the-labels) | Nilpotence, (5)–(6), residual finite p-groups. |
| [Finding](#finding) | [Degree](../../claims/Yin_C_A0753_v1.md#a-degree-bound-for-the-integral-relations) | All coefficients in (7)–(8), collisions and degree bounds. |
| [Finding](#finding) | [Module](../../claims/Yin_C_A0753_v1.md#omitting-the-marked-relations) | Free summand in the domain, omitted images, saturation, basis and decidability. |
| [Finding](#finding) | [Factorization](../../claims/Yin_C_A0753_v1.md#the-group-and-the-rectangular-factorization) | Semidirect product, word problem, independence, (9) and width. |
| [Finding](#finding) | [Stable finiteness](../../claims/Yin_C_A0753_v1.md#stable-finiteness-of-both-groups) | Both groups at all powers over every stably finite unital ring, finite generation and lamp word problem. |
| [Finding](#finding) | [Logarithm](../../claims/Yin_C_A0753_v1.md#the-integral-logarithm) | Integral lifts, (10), weak isomorphisms and the exact trace in both groups. |
| [Finding](#finding) | [Inverse test](../../claims/Yin_C_A0753_v1.md#failure-of-the-inverse-test-on-the-wreath-product) | Same wreath product, width, projections, congruence, rank and failure of evaluation faithfulness. |
| [Finding](#finding) | [Sources](../../claims/Yin_C_A0753_v1.md#sources-and-scope) | Attribution and actual logical inputs. |
| [Finding](#finding) | [Hun74](../../literature/pdf/Hun74.pdf#page=307) | V.5.9 on irreducible polynomials in each degree. |
| [Finding](#finding) | [Hun74](../../literature/pdf/Hun74.pdf#page=99) | II.1.6 on finite rank subgroups. |
| [Finding](#finding) | [Hun74](../../literature/pdf/Hun74.pdf#page=102) | II.2.1 on finitely generated abelian groups. |
| [Finding](#finding) | [Hun74](../../literature/pdf/Hun74.pdf#page=365) | VII.2.11 on diagonalization over the integers. |
| [Finding](#finding) | [Luc22](../literature/Luc22/Yin_U001.md#luc22-kernel-removed-determinant) | Logarithmic integral over positive singular values, omitted zero and the exact product and triangular hypotheses. |
| [Finding](#finding) | [Luc22 original](../../literature/pdf/Luc22.pdf#page=24) | Appendix 14, pp. 21–24 of arXiv v2. |
| [Finding](#finding) | [C701 v1](../../claims/Yin_C_A0701_v1.md#statement) | Restricted regular wreath product with finite lamps. |
| [Finding](#finding) | [C744 v2](../../claims/Yin_C_A0744_v2.md#separated-powers) | Augmentation powers for a free abelian kernel and idempotent defect. |
| [Finding](#finding) | [C739 v1](../../claims/Yin_C_A0739_v1.md#integral-tests-in-the-lamps) | Cyclic ratio and averaging projection. |
| [Finding](#finding) | [C464 v1](../../claims/Yin_C_A0464_v1.md#integral-elimination) | Scalar restriction and ordered elimination only. |
| [Finding](#finding) | [C607 v1](../../claims/Yin_C_A0607_v1.md#lines-and-distinct-marks) | Comparison of directions. |
| [Finding](#finding) | [C607 v1](../../claims/Yin_C_A0607_v1.md#interpolation-and-the-common-binomial) | Grid polynomials and line sums. |
| [Finding](#finding) | [Ope26a](../literature/Ope26a/Yin_U001.md#finite-field-simplex-and-line-sums) | Earlier pairing and full lines, checked on pp. 5–6. |
| [Finding](#finding) | [MD26b](../literature/MD26b/Yin_U002.md#the-base-its-blocks-and-the-field) | Rectangles, interpolation and field restriction, checked on pp. 11–12. |
| [Finding](#finding) | [A0008 v2](../../tasks/Yin_T_A0008_v2.md#contract) | The entire counterexample alternative of branch (2) only. |
| [Finding](#finding) | [Question](../../tasks/Yin_T_A0008_v2.md#original-question) | Precise trace, logarithm, stable finiteness and evaluation quantifiers used by that alternative. |
| [Finding](#finding) | [Completion criteria](../../tasks/Yin_T_A0008_v2.md#completion-criteria) | Stable finiteness across powers, the evaluation decision and a negative integral test on one and the same group. |
